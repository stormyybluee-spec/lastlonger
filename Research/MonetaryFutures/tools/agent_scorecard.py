#!/usr/bin/env python3
"""Agent scorecard: how the Desk's agents actually searched, read and failed.

Usage: python3 -I tools/agent_scorecard.py <research_root> <session_log_dir_or_file> [--out <json>]
       [--since <ISO time>] [--until <ISO time>] [--main-only]
--since and --until keep only tool calls made inside that time window (to compare before and after a change).

Reads Claude Code session logs (the main .jsonl and subagents/*.jsonl with their .meta.json).
Counts, per agent and in total:
- web searches, with the query features that expert searchers use (exact quotes, site:, filetype:,
  intitle:/inurl:, date bounds, OR, minus, a non-English script, a number in the query)
- page fetches and command-line downloads (curl, wget, a browser script), with the result:
  ok, blocked (403, bot wall, login wall), not found, timeout or other error
- the kind of source reached: primary record (government, central bank, statistics office,
  international body, exchange, filing system, official data API) or secondary (news, blogs,
  encyclopedias, aggregators)
- agents stopped by a usage or rate limit
- effort and token cost (rule R-EFFORT-LOG): steps per effort level, thinking time and thinking tokens, tokens written,
  re-read and cached, for the main loop and the helpers, and which helpers sat in a checking seat (R-CHECKER-SEAT).
  Models are labelled A (the main loop's model), B, C and so on. Model names are not printed or stored.
  Cost is counted in output-token equivalents (an output token 1, a fresh input token 0.2, a cache write 0.4 for the
  one-hour cache or 0.25 for the five-minute cache, a cache read 0.01: the list-price ratios, which are about the same
  for every model) and in dollars at --usd-per-mtok-out (default 20, the main model's list price per million output
  tokens in December 2026). Helpers on a cheaper model are overstated, so the helper dollar figure is an upper bound.
Writes nothing but the optional --out file. Owner text and personal data are not copied out:
the report holds counts and domain names only.
"""
import json, re, sys, collections
from pathlib import Path
from urllib.parse import urlparse

args = [a for a in sys.argv[1:]]
root = Path(args[0])
src = Path(args[1])
out = args[args.index("--out") + 1] if "--out" in args else None
since = args[args.index("--since") + 1] if "--since" in args else ""
until = args[args.index("--until") + 1] if "--until" in args else "9999"
main_only = "--main-only" in args
RATE = float(args[args.index("--usd-per-mtok-out") + 1]) if "--usd-per-mtok-out" in args else 20.0
LEVELS = ["low", "medium", "high", "xhigh", "max"]
WEIGHT = {"out": 1.0, "in": 0.2, "w1h": 0.4, "w5m": 0.25, "read": 0.01}
CHECKING = re.compile(r"verif|red.?team|cold.?read|reader|estimator|court|check|exam|blind|judge|review|audit|grader|critic", re.I)
DISCONFIRM = re.compile(r"\b(denied|deny|denies|false|fake|myth|debunk\w*|wrong|refut\w*|not true|postponed|cancel+ed|delayed|"
                        r"rejected|failed|hoax|retract\w*|correction|fact.?check\w*|no evidence|disputed|unconfirmed|or not)\b", re.I)
PRIMARY_SEEK = re.compile(r"\b(pdf|data|table|statistics|release|filing|api|csv|press release|readout|statement|journal officiel|"
                          r"federal register|gazette|minutes|transcript|decision|order|report)\b|site:[a-z0-9.-]*(\.gov|\.int|\.org|europa\.eu|gouv\.fr|\.go\.)", re.I)

PRIMARY_SUFFIX = (".gov", ".gov.my", ".gov.cn", ".gov.uk", ".go.jp", ".gouv.fr", ".gov.sg", ".gob", ".gc.ca",
                  ".europa.eu", ".int", ".mil", ".gov.au", ".govt.nz", ".bund.de", ".admin.ch", ".gov.in")
PRIMARY_DOMAINS = {
    "federalreserve.gov", "newyorkfed.org", "stlouisfed.org", "fred.stlouisfed.org", "treasury.gov", "fiscaldata.treasury.gov",
    "treasurydirect.gov", "bnm.gov.my", "ecb.europa.eu", "bankofengland.co.uk", "boj.or.jp", "pbc.gov.cn", "safe.gov.cn",
    "bis.org", "imf.org", "data.imf.org", "worldbank.org", "oecd.org", "un.org", "comtrade.un.org", "wto.org", "iea.org",
    "sec.gov", "cftc.gov", "fdic.gov", "occ.gov", "bls.gov", "bea.gov", "census.gov", "cbo.gov", "gao.gov", "congress.gov",
    "dosm.gov.my", "open.dosm.gov.my", "kwsp.gov.my", "asnb.com.my", "mof.gov.my", "customs.gov.cn", "stats.customs.gov.cn",
    "cmegroup.com", "theice.com", "ice.com", "kalshi.com", "polymarket.com", "lbma.org.uk", "gold.org", "swift.com",
    "db.nomics.world", "api.db.nomics.world", "eia.gov", "opec.org", "mas.gov.sg", "rba.gov.au", "snb.ch", "riksbank.se",
    "federalregister.gov", "govinfo.gov", "whitehouse.gov", "state.gov", "ustr.gov", "commerce.gov", "bursamalaysia.com",
    "courtlistener.com", "supremecourt.gov", "uscourts.gov", "legislation.gov.uk", "eur-lex.europa.eu", "elysee.fr",
    "assemblee-nationale.fr", "senat.fr", "legifrance.gouv.fr", "insee.fr", "banque-france.fr", "mof.go.jp", "stat.go.jp",
    "ec.europa.eu", "consilium.europa.eu", "g20.org", "statista.com_x",
    "cbr.ru", "bankofcanada.ca",  # Bank of Russia and Bank of Canada (added in Round 31)
}
NEWS = {"reuters.com", "bloomberg.com", "ft.com", "wsj.com", "cnbc.com", "apnews.com", "nytimes.com", "washingtonpost.com",
        "theguardian.com", "bbc.com", "bbc.co.uk", "economist.com", "axios.com", "politico.com", "thehill.com", "cnn.com",
        "foxbusiness.com", "marketwatch.com", "barrons.com", "nikkei.com", "asia.nikkei.com", "scmp.com", "aljazeera.com",
        "thestar.com.my", "nst.com.my", "malaymail.com", "theedgemalaysia.com", "freemalaysiatoday.com", "bernama.com",
        "malaysiakini.com", "businesstoday.com.my", "thesun.my", "english.news.cn", "xinhuanet.com", "globaltimes.cn",
        "caixinglobal.com", "yahoo.com", "finance.yahoo.com", "investing.com", "fortune.com", "forbes.com", "businessinsider.com",
        "coindesk.com", "theblock.co", "decrypt.co", "cointelegraph.com", "lemonde.fr", "france24.com", "japantimes.co.jp",
        "straitstimes.com", "channelnewsasia.com", "kyivindependent.com", "tass.com", "rt.com", "spglobal.com", "argusmedia.com",
        "oilprice.com", "kpler.com", "lloydslist.com", "tradewindsnews.com", "semafor.com", "bnnbloomberg.ca", "upi.com"}
PRIMARY_EXTRA = ("fed.org", "frbsf.org", ".gov.hk", ".gob.ar", ".gov.br", ".go.kr", ".gov.tw", ".gov.za", "gov.uk",
                 "unctad.org", "asean.org", "amro-asia.org", "adb.org", "afdb.org", "everycrsreport.com", "law.cornell.edu",
                 "presidency.ucsb.edu", "federalreservehistory.org", "archives.gov", "fraser.stlouisfed.org", "q4cdn.com",
                 "nato.int", "iaea.org", "ilo.org", "wipo.int", "uspto.gov", "lens.org", "opensanctions.org", "ofac.treasury.gov",
                 "fsb.org", "iosco.org", "fatf-gafi.org", "pboc.gov.cn", "stats.gov.cn", "customs.go.jp", "kemenkeu.go.id",
                 "bot.or.th", "bsp.gov.ph", "sbv.gov.vn", "petronas.com", "aramco.com", "tether.to", "circle.com")
RESEARCH = ("nber.org", "repec.org", "ssrn.com", "cepr.org", "doi.org", "dataverse", ".edu", ".ac.uk", "macrohistory.net",
            "eh.net", "arxiv.org", "jstor.org", "sciencedirect.com", "springer.com", "wiley.com", "tandfonline.com",
            "oup.com", "cambridge.org", "typeset.io", "semanticscholar.org", "researchgate.net", "econlib.org", "voxeu.org")
THINKTANK = ("piie.com", "brookings.edu", "cato.org", "mises.org", "bruegel.org", "cfr.org", "csis.org", "atlanticcouncil.org",
             "bipartisanpolicy.org", "crfb.org", "taxfoundation.org", "aei.org", "heritage.org", "rand.org", "chathamhouse.org",
             "iiss.org", "lowyinstitute.org", "isis.org.my", "carnegieendowment.org", "pewresearch.org", "urban.org",
             "epi.org", "americanprogress.org", "manhattan.institute", "hoover.org", "omfif.org", "wilsoncenter.org")
AGGREGATOR = ("tradingeconomics.com", "ourworldindata.org", "stockanalysis.com", "coingecko.com", "llama.fi", "defillama.com",
              "kitco.com", "coferdata.com", "macrotrends.net", "investing.com", "finance.yahoo.com", "statista.com",
              "ceicdata.com", "countryeconomy.com", "worldometers.info", "bullionstar.com", "goldprice.org", "x-rates.com",
              "theglobaleconomy.com", "companiesmarketcap.com", "morningstar.com", "fxstreet.com", "coinmarketcap.com")
NONENG_SCRIPT = re.compile(r"[\u0400-\u04ff\u0600-\u06ff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")
NONENG_WORDS = re.compile(r"\b(kerajaan|harga|minyak|gaji|pendapatan|belanjawan|eksport|import|rizab|caruman|pengeluaran|"
                          r"projet de loi|budget de l'état|censure|motion de|loi de finances|banque|tageskurs|haushalt|"
                          r"zentralbank|presupuesto|banco central)\b", re.I)


def dom(u):
    try:
        h = urlparse(u if "//" in u else "http://" + u).hostname or ""
    except Exception:
        return ""
    return h.lower().removeprefix("www.")


def _hit(h, names):
    return any(h == n.lstrip(".") or h.endswith(n if n.startswith(".") else "." + n) or (n.startswith(".") is False and n in h and "." not in n) for n in names)


def kind(h):
    """Kind of source by domain. A lower bound: unknown official sites fall in 'other'."""
    if not h:
        return "unknown"
    if "wikipedia.org" in h:
        return "encyclopedia"
    if h.startswith(("investor.", "ir.", "investors.")) or h.endswith("fed.org"):  # company filings pages, regional Fed banks
        return "primary"
    if h in PRIMARY_DOMAINS or any(h.endswith("." + d) for d in PRIMARY_DOMAINS) or h.endswith(PRIMARY_SUFFIX) or _hit(h, PRIMARY_EXTRA):
        return "primary"
    if h in NEWS or any(h.endswith("." + d) for d in NEWS):
        return "news"
    if _hit(h, THINKTANK):
        return "think tank"
    if _hit(h, RESEARCH):
        return "research"
    if _hit(h, AGGREGATOR):
        return "aggregator"
    return "other"


def qfeatures(q):
    f = set()
    if re.search(r'"[^"]{3,}"', q): f.add("exact quotes")
    if re.search(r"\bsite:", q): f.add("site:")
    if re.search(r"\b(filetype|ext):", q): f.add("filetype:")
    if re.search(r"\b(intitle|allintitle|inurl|allinurl|intext):", q): f.add("intitle/inurl")
    if re.search(r"\b(before|after):\d{4}", q): f.add("date bound")
    if re.search(r"\sOR\s|\|", q): f.add("OR")
    if re.search(r"(^|\s)-[a-zA-Z\"]", q): f.add("minus")
    if NONENG_SCRIPT.search(q) or NONENG_WORDS.search(q): f.add("non-English")
    if re.search(r"\d", q): f.add("has a number")
    if re.search(r"\b(19|20)\d\d\b", q): f.add("has a year")
    if DISCONFIRM.search(q): f.add("disconfirming")
    if PRIMARY_SEEK.search(q): f.add("primary-seeking")
    return f


def result_class(text, is_error):
    t = (text or "")[:4000].lower()
    if re.search(r"\b403\b|forbidden|access denied|bot|captcha|cloudflare|are you a robot|request blocked|blocked by|not allowed|unable to access|refus", t):
        return "blocked"
    if re.search(r"\b404\b|not found", t) and len(t) < 1500:
        return "not found"
    if re.search(r"timed? ?out|timeout|etimedout", t):
        return "timeout"
    if is_error:
        return "error"
    if len(t.strip()) < 40:
        return "empty"
    return "ok"


def load(path):
    rows = []
    for line in open(path, encoding="utf-8", errors="replace"):
        try:
            rows.append(json.loads(line))
        except Exception:
            pass
    return rows


def blocks(msg):
    c = msg.get("content") if isinstance(msg, dict) else None
    return c if isinstance(c, list) else []


def analyse(path, label, meta=None):
    rows = load(path)
    uses, results = {}, {}
    limit_hits = 0
    for r in rows:
        m = r.get("message") or {}
        ts = r.get("timestamp") or ""
        for b in blocks(m):
            if b.get("type") == "tool_use":
                if ts and not (since <= ts < until):
                    continue
                uses[b["id"]] = (b.get("name"), b.get("input") or {})
            elif b.get("type") == "tool_result":
                c = b.get("content")
                txt = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict)) if isinstance(c, list) else ""
                results[b.get("tool_use_id")] = (txt, bool(b.get("is_error")))
                if re.search(r"usage limit|rate limit|rate_limit|overloaded", txt[:600], re.I):
                    limit_hits += 1
    steps = {}
    for r in rows:
        m = r.get("message") or {}
        ts = r.get("timestamp") or ""
        if r.get("type") != "assistant" or not m.get("usage") or not ts or not (since <= ts < until) or m.get("model") == "<synthetic>":
            continue  # placeholder messages the app writes itself carry no model and no effort
        st = steps.setdefault(m.get("id") or r.get("uuid"), {"effort": r.get("effort") or "unset",
                              "model": r.get("requestedModel") or m.get("model") or "", "think_ms": 0})
        st["think_ms"] = max(st["think_ms"], r.get("thinkingDurationMs") or 0)
        st["u"] = m["usage"]
    a = {"label": label, "meta": meta or {}, "tools": collections.Counter(), "searches": [], "fetches": [], "downloads": [],
         "limit_hits": limit_hits, "steps": list(steps.values())}
    for tid, (name, inp) in uses.items():
        a["tools"][name] += 1
        txt, err = results.get(tid, ("", False))
        if name == "WebSearch":
            a["searches"].append({"q": inp.get("query", ""), "f": sorted(qfeatures(inp.get("query", ""))),
                                  "allowed": bool(inp.get("allowed_domains")), "ok": not err})
        elif name == "WebFetch":
            u = inp.get("url", "")
            a["fetches"].append({"d": dom(u), "k": kind(dom(u)), "r": result_class(txt, err)})
        elif name == "Agent" and (inp.get("subagent_type") == "web-fetch"):
            for u in re.findall(r"https?://[^\s)\"'>]+", inp.get("prompt", ""))[:3]:
                a["fetches"].append({"d": dom(u), "k": kind(dom(u)), "r": result_class(txt, err), "via": "web-fetch agent"})
        elif name == "Bash":
            cmd = inp.get("command", "")
            if re.search(r"\bcurl\b|\bwget\b|playwright|requests\.get|urllib\.request", cmd):
                urls = re.findall(r"https?://[^\s'\"\\)]+", cmd)
                if urls:
                    a["downloads"].append({"d": dom(urls[0]), "k": kind(dom(urls[0])), "r": result_class(txt, err),
                                           "browser": "playwright" in cmd or "chromium" in cmd})
    return a


targets = []
if src.is_dir():
    main = src.with_suffix(".jsonl") if src.with_suffix(".jsonl").exists() else None
    if main:
        targets.append((main, "orchestrator (main session)", {}))
    for f in ([] if main_only else sorted((src / "subagents").glob("*.jsonl"))):
        mf = f.with_suffix(".meta.json")
        meta = json.loads(mf.read_text()) if mf.exists() else {}
        targets.append((f, meta.get("description", f.stem), meta))
else:
    targets.append((src, src.stem, {}))

agents = [analyse(p, l, m) for p, l, m in targets]

# ---------- totals
T = collections.Counter()
feat = collections.Counter()
fetch_r = collections.Counter(); fetch_k = collections.Counter(); dl_r = collections.Counter(); dl_k = collections.Counter()
blocked_dom = collections.Counter(); ok_dom = collections.Counter()
per_agent = []
for a in agents:
    s = a["searches"]
    for q in s:
        for x in q["f"]:
            feat[x] += 1
    for f in a["fetches"]:
        fetch_r[f["r"]] += 1; fetch_k[f["k"]] += 1
        (blocked_dom if f["r"] == "blocked" else ok_dom)[f["d"]] += 1
    for f in a["downloads"]:
        dl_r[f["r"]] += 1; dl_k[f["k"]] += 1
        (blocked_dom if f["r"] == "blocked" else ok_dom)[f["d"]] += 1
    T["agents"] += 1; T["searches"] += len(s); T["fetches"] += len(a["fetches"]); T["downloads"] += len(a["downloads"])
    T["limit_hits"] += a["limit_hits"]
    adv = sum(1 for q in s if set(q["f"]) & {"site:", "filetype:", "intitle/inurl", "date bound", "OR", "minus"})
    per_agent.append({"agent": a["label"][:70], "model": a["meta"].get("model", ""), "finished": a["meta"].get("finished"),
                      "searches": len(s), "with_operator": adv, "with_quotes": sum(1 for q in s if "exact quotes" in q["f"]),
                      "non_english": sum(1 for q in s if "non-English" in q["f"]),
                      "fetches": len(a["fetches"]), "fetch_blocked": sum(1 for f in a["fetches"] if f["r"] == "blocked"),
                      "fetch_primary": sum(1 for f in a["fetches"] if f["k"] == "primary"),
                      "downloads": len(a["downloads"]), "limit_hits": a["limit_hits"]})

# ---------- effort and cost (R-EFFORT-LOG, R-CHECKER-SEAT)
def tokens(steps):
    t = collections.Counter()
    for st in steps:
        u = st["u"]
        cc = u.get("cache_creation") or {}
        w1, w5 = cc.get("ephemeral_1h_input_tokens"), cc.get("ephemeral_5m_input_tokens")
        if w1 is None and w5 is None:
            w1, w5 = u.get("cache_creation_input_tokens") or 0, 0
        t["steps"] += 1
        t["out"] += u.get("output_tokens") or 0
        t["thinking"] += (u.get("output_tokens_details") or {}).get("thinking_tokens") or 0
        t["in"] += u.get("input_tokens") or 0
        t["read"] += u.get("cache_read_input_tokens") or 0
        t["w1h"] += w1 or 0
        t["w5m"] += w5 or 0
        t["think_ms"] += st["think_ms"]
    out = dict(t)
    out["units"] = round(sum(WEIGHT[k] * t[k] for k in WEIGHT))
    return out


def top_effort(steps):
    c = collections.Counter(st["effort"] for st in steps)
    return c.most_common(1)[0][0] if c else "none"


main_steps = agents[0]["steps"] if agents else []
order = [m for m, _ in collections.Counter(st["model"] for st in main_steps).most_common()]
for a in agents[1:]:
    for st in a["steps"]:
        if st["model"] not in order:
            order.append(st["model"])
letter = {m: "ABCDEFGHIJ"[i] if i < 10 else "Z" for i, m in enumerate(order)}
helpers = []
for a in agents[1:]:
    if not a["steps"]:
        continue
    models = collections.Counter(letter[st["model"]] for st in a["steps"])
    helpers.append({"agent": a["label"][:70], "model": models.most_common(1)[0][0], "same_model_as_main": set(models) == {"A"},
                    "effort": top_effort(a["steps"]), "steps": len(a["steps"]),
                    "checking": bool(CHECKING.search(a["label"] or ""))})
mt = tokens(main_steps)
ht = tokens([st for a in agents[1:] for st in a["steps"]])
allu = (mt.get("units", 0) + ht.get("units", 0)) or 1
ec = {
    "main": dict(mt, by_effort=dict(collections.Counter(st["effort"] for st in main_steps)), model="A"),
    "helpers": dict(ht, agents=len(helpers), by_effort=dict(collections.Counter(st["effort"] for a in agents[1:] for st in a["steps"]))),
    "helper_list": helpers,
    "checking_seat_problems": [h["agent"] for h in helpers if h["checking"] and (not h["same_model_as_main"] or
                               (h["effort"] in LEVELS and LEVELS.index(h["effort"]) < LEVELS.index("high")))],
    "usd_per_mtok_out": RATE,
    "usd": {"main": round(mt.get("units", 0) * RATE / 1e6, 1), "helpers_upper_bound": round(ht.get("units", 0) * RATE / 1e6, 1)},
    "shares_pct": {k: round(100 * WEIGHT[k2] * (mt.get(k2, 0) + ht.get(k2, 0)) / allu) for k, k2 in
                   (("writing", "out"), ("re_reading", "read"), ("cache_writes_1h", "w1h"), ("cache_writes_5m", "w5m"), ("fresh_input", "in"))},
}
lv = ", ".join(f"{k} on {v} steps" for k, v in sorted(ec["main"]["by_effort"].items(), key=lambda kv: LEVELS.index(kv[0]) if kv[0] in LEVELS else 9)) or "no steps"
hl = (f"{len(helpers)} helpers ({sum(h['same_model_as_main'] for h in helpers)} on the main loop's model, "
      f"{sum(h['checking'] for h in helpers)} in checking seats)") if helpers else "no helpers"
think = round(100 * mt.get("thinking", 0) / max(mt.get("out", 0), 1))
ec["effort_line"] = (f"Effort: main loop {lv} (thinking {mt.get('think_ms', 0) / 1000 / max(mt.get('steps', 0), 1):.1f} s a step, "
                     f"{think}% of {mt.get('out', 0) / 1e6:.2f}M written tokens were thinking), {hl}. Token cost about "
                     f"{ec['usd']['main'] + ec['usd']['helpers_upper_bound']:.0f} dollars at the main model's list rate: writing {ec['shares_pct']['writing']}%, "
                     f"re-reading the conversation {ec['shares_pct']['re_reading']}%, cache writes {ec['shares_pct']['cache_writes_1h'] + ec['shares_pct']['cache_writes_5m']}%.")

nS = max(T["searches"], 1)
report = {
    "agents": T["agents"], "searches": T["searches"], "fetches": T["fetches"], "downloads": T["downloads"], "limit_hits": T["limit_hits"],
    "query_features_pct": {k: round(100 * v / nS, 1) for k, v in feat.most_common()},
    "any_operator_pct": round(100 * sum(p["with_operator"] for p in per_agent) / nS, 1),
    "words_per_query_median": sorted(len(q["q"].split()) for a in agents for q in a["searches"])[T["searches"] // 2] if T["searches"] else None,
    "window": [since or "start", until if until != "9999" else "end"],
    "fetch_result": dict(fetch_r), "fetch_kind": dict(fetch_k), "download_result": dict(dl_r), "download_kind": dict(dl_k),
    "blocked_domains": blocked_dom.most_common(25), "top_ok_domains": ok_dom.most_common(25),
    "per_agent": sorted(per_agent, key=lambda p: -p["searches"]),
    "effort_cost": ec,
}
if out:
    Path(out).write_text(json.dumps(report, indent=1, ensure_ascii=False))
print(json.dumps({k: v for k, v in report.items() if k not in ("per_agent", "effort_cost")}, indent=1, ensure_ascii=False))
print("effort and cost:", json.dumps({k: v for k, v in ec.items() if k not in ("helper_list", "effort_line")}, ensure_ascii=False))
if ec["checking_seat_problems"]:
    print("checking seats on a different model or below high effort (R-CHECKER-SEAT):", ec["checking_seat_problems"])
print(ec["effort_line"])
print("agents with most searches:")
for p in report["per_agent"][:12]:
    print(" ", p)
