#!/usr/bin/env python3
"""Round gate (PLAN 8.8.9, rule R-ROUND-GATE): a round closes only when every check passes or carries a written waiver.

Usage: python3 -I tools/round_gate.py <research_root> --round N [--logs PATH ...] [--record] [--dist DIR]

Why: the effort level changes how long the agent thinks before each step and how many checks it runs on its own
(measured on 24 December 2026: about 9 seconds of thinking a step at max, 1.6 at high). The gate moves the checks out
of the agent's head into a tool, so no check can be skipped at any effort level.

Reads round<N>/ROUND.json, the round's files, the Plan, the Vault and the request index. With Claude Code session logs
(found under ~/.claude/projects when --logs is not given) it measures the round's searches, helper agents and effort
with tools/agent_scorecard.py for the round's time window. --record stores those measurements and the result in
ROUND.json, so the gate can run later without the logs. --dist also scans a built site folder for the owner's words.
Exit code 0 when every check passes or is waived, or when the round is in report mode. Otherwise 1.

ROUND.json fields
  round, request (the REQ id), started and ended (UTC, like 2026-12-25T01:00:00Z)
  gate: "required" (from Round 30) or "report" (earlier rounds: show what the gate would catch, never block)
  search_budget: the number of web searches planned for the round
  local_languages: languages of actors who do not publish in English (an empty list when there are none)
  resolution_pass: one line saying when the tools/early_yes.py leads were checked and what was scored
  disagree_none_found: only when fewer than two reasoned market disagreements exist (R-DISAGREE). Say why
  tier: "light", "standard" or "full" (standard when absent). Light rounds skip the creative and curiosity checks
  waivers: [{"check": "<check id>", "reason": "..."}]. A waiver is shown next to the failed check, never hidden
  measured, gate_result: written by --record
"""
import json, re, sys, html, hashlib, datetime, subprocess, tempfile
from pathlib import Path

args = sys.argv[1:]
if not args or "--round" not in args:
    sys.exit(__doc__)
root = Path(args[0]).resolve()
N = int(args[args.index("--round") + 1])
RECORD = "--record" in args
DIST = Path(args[args.index("--dist") + 1]) if "--dist" in args else None
LOGS = [Path(args[k + 1]) for k, a in enumerate(args) if a == "--logs"]
LEVELS = ["low", "medium", "high", "xhigh", "max"]
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
UTC = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?Z$")

rdir = root / f"round{N}"
mf = rdir / "ROUND.json"
if not mf.exists():
    sys.exit(f"round_gate: round{N}/ROUND.json not found. Write it when the round starts (PLAN 8.8.9).")
M = json.loads(mf.read_text(encoding="utf-8"))
results = []


def res(cid, ok, detail, na=False):
    results.append([cid, "N/A" if na else ("PASS" if ok else "FAIL"), detail])


def tables(text):
    """Markdown tables in a file, as (header cells, rows of cells)."""
    out, cur = [], None
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cur is None:
                cur = (cells, [])
            elif not set("".join(cells)) <= set("-: "):
                cur[1].append(cells)
        elif cur is not None:
            out.append(cur)
            cur = None
    if cur is not None:
        out.append(cur)
    return out


def run(*cmd):
    return subprocess.run([sys.executable, "-I", *map(str, cmd)], capture_output=True, text=True, cwd=root)


# ---------- 1. manifest
need = ["round", "request", "started", "ended", "gate", "search_budget", "local_languages", "resolution_pass"]
miss = [k for k in need if k not in M]
bad = []
if M.get("round") != N:
    bad.append("round number does not match")
if M.get("gate") not in ("required", "report"):
    bad.append('gate must be "required" or "report"')
for k in ("started", "ended"):
    if k in M and not UTC.match(str(M[k] or "")):
        bad.append(f"{k} must be a UTC time like 2026-12-25T01:00:00Z (set ended when the round closes)")
res("manifest", not miss and not bad, ("missing: " + ", ".join(miss) + ". " if miss else "") + (". ".join(bad) if bad else "all fields present" if not miss else ""))

# ---------- 2. request
idx = json.loads((root / "vault/requests/index.json").read_text(encoding="utf-8"))
req = next((r for r in idx if r.get("id") == M.get("request")), None)
ok = bool(req) and (root / "vault/requests" / f"{M.get('request')}.md").exists() and f"round{N}" in (req or {}).get("rounds", [])
res("request", ok, f"{M.get('request')} stored and linked to round{N}" if ok else f"{M.get('request')} missing from vault/requests, or its rounds list lacks round{N}")

# ---------- 3. records
ix = rdir / "records" / "INDEX.json"
if not ix.exists():
    res("records", False, "records/INDEX.json missing: keep a dated copy and a checksum of every record the round used")
else:
    rows = json.loads(ix.read_text(encoding="utf-8"))
    probs = []
    for r in rows:
        f = rdir / "records" / r["file"]
        if not f.exists():
            probs.append(r["file"] + " missing")
        elif hashlib.sha256(f.read_bytes()).hexdigest() != r.get("sha256"):
            probs.append(r["file"] + " changed")
    res("records", bool(rows) and not probs, f"{len(rows)} record files, checksums " + ("all match" if not probs else "wrong: " + ", ".join(probs[:5])))

# ---------- 4. verify (8.8.8: checked items that are not a clean match under 30%)
vf = rdir / f"VERIFY_R{N}.md"
if not vf.exists():
    res("verify", False, f"{vf.name} missing: every printed number is recomputed from the record")
else:
    clean = prob = other = 0
    for head, rows in tables(vf.read_text(encoding="utf-8")):
        h = [x.lower() for x in head]
        if not h or h[0] != "check" or "result" not in h:
            continue
        k = h.index("result")
        for r in rows:
            v = r[k] if k < len(r) else ""
            if re.match(r"\s*match", v, re.I):
                clean += 1
            elif not v.strip() or re.search(r"mismatch|does not match|not a match|differ|wrong|error|off by|corrected|fixed", v, re.I):
                prob += 1
            else:
                other += 1
    n = clean + prob + other
    share = prob / max(clean + prob, 1)
    res("verify", n >= 10 and share < 0.30,
        f"{n} checks: {clean} clean matches, {prob} not clean ({100 * share:.0f}%, target under 30%), {other} computed values. At least 10 checks needed")

# ---------- 5. red team (PLAN 4: nine voices, every finding answered)
ANSWERED = re.compile(r"\s*(fixed|partly fixed|kept|no change|not adopted|rejected|answered|withdrawn|merged)", re.I)
rf = rdir / f"REDTEAM_R{N}.md"
if not rf.exists():
    res("redteam", False, f"{rf.name} missing")
else:
    found, voices, unanswered = 0, set(), []
    for head, rows in tables(rf.read_text(encoding="utf-8")):
        h = [x.lower() for x in head]
        if not h or h[0] != "finding":
            continue
        kv = h.index("voice") if "voice" in h else None
        ks = h.index("status") if "status" in h else len(h) - 1
        for r in rows:
            if not re.match(r"RT-\d+", r[0]):
                continue
            found += 1
            if kv is not None and kv < len(r):
                voices.add(r[kv].lower())
            st = r[ks] if ks < len(r) else ""
            if not ANSWERED.match(st) or re.search(r"\b(open|todo|to do|pending|later)\b", st, re.I):
                unanswered.append(r[0])
    res("redteam", found > 0 and len(voices) >= 9 and not unanswered,
        f"{found} findings from {len(voices)} voices (nine needed), unanswered: {', '.join(unanswered) or 'none'}")

# ---------- 6. claims (R-DEPTH, 8.8.8 T0 claims with no URL 0, claims on a primary record 50% or more)
BUCKET = re.compile(r"refuted|speculative|plausible|confirmed|unverified", re.I)
claims = []
for f in sorted((rdir / "lanes").glob("*.md")) if (rdir / "lanes").exists() else []:
    for head, rows in tables(f.read_text(encoding="utf-8")):
        h = [x.lower() for x in head]
        if not h or h[0] != "id":
            continue
        pick = lambda *names: next((i for i, x in enumerate(h) if any(n in x for n in names)), None)
        kt, ks, kd = pick("tier"), pick("status"), pick("depth")
        ku = pick("url") if pick("url") is not None else pick("source")
        for r in rows:
            if re.match(rf"R{N}[A-Z]-\d+$", r[0]):
                g = lambda k: r[k] if k is not None and k < len(r) else ""
                claims.append({"id": r[0], "tier": g(kt), "status": g(ks), "src": g(ku), "depth": g(kd)})
if not claims:
    res("claims", False, "no claim tables found in lanes/ (header row starting with id)")
else:
    nob = [c["id"] for c in claims if not BUCKET.search(c["status"])]
    nourl = [c["id"] for c in claims if c["tier"].startswith("T0") and not re.search(r"https?://", c["src"])]
    shallow = [c["id"] for c in claims if re.match(r"T[01]", c["tier"]) and not re.match(r"\s*D[23]", c["depth"])]
    deep = sum(1 for c in claims if re.match(r"\s*D[23]", c["depth"]))
    share = deep / len(claims)
    res("claims", not nob and not nourl and not shallow and share >= 0.5,
        f"{len(claims)} claims. No status: {len(nob)}. T0 with no URL: {len(nourl)}. T0 or T1 below depth D2: {len(shallow)}"
        f"{(' (' + ', '.join((nob + nourl + shallow)[:6]) + ')') if nob or nourl or shallow else ''}. At depth D2 or D3: {100 * share:.0f}% (target 50%)")

# ---------- 7. predictions and 8. R-DISAGREE
pf = rdir / "prereg.json"
P = json.loads(pf.read_text(encoding="utf-8")) if pf.exists() else None
if P is None:
    res("predictions", False, "prereg.json missing (a round with nothing to predict needs a waiver)")
    res("disagree", True, "no predictions", na=True)
else:
    probs, ids = [], set()
    for p in P:
        pid = str(p.get("id", "?"))
        lack = [k for k in ("id", "event", "date", "desk", "market", "market_source", "resolution_rule", "lane", "status") if k not in p]
        if lack:
            probs.append(f"{pid} lacks {'/'.join(lack)}")
        if not pid.startswith(f"P{N}-") or pid in ids:
            probs.append(f"{pid} id")
        ids.add(pid)
        if not isinstance(p.get("desk"), (int, float)) or not 0 <= p["desk"] <= 100:
            probs.append(f"{pid} desk")
        if not re.match(r"\d{4}-\d\d-\d\d$", str(p.get("date", ""))):
            probs.append(f"{pid} date")
        if p.get("status") not in ("open", "scored", "void", "withdrawn"):
            probs.append(f"{pid} status")
    res("predictions", bool(P) and not probs, f"{len(P)} predictions, " + ("problems: " + ", ".join(probs[:6]) if probs else "every field present"))
    priced = [p for p in P if isinstance(p.get("market"), (int, float))]
    if not priced:
        res("disagree", True, "no market-priced events this round", na=True)
    else:
        gaps = [p for p in priced if abs(p["desk"] - p["market"]) >= 10]
        bare = [p["id"] for p in gaps if len(str(p.get("why_differ", "")).strip()) < 20]
        reasoned = len(gaps) - len(bare)
        none_found = str(M.get("disagree_none_found", "")).strip()
        res("disagree", not bare and (reasoned >= 2 or bool(none_found)),
            f"{len(priced)} market-priced, {reasoned} reasoned gaps of 10 points or more, "
            + (f"gaps with no why_differ: {', '.join(bare)}. " if bare else "")
            + ("none-found note written" if none_found else "need two, or a disagree_none_found note"))

# ---------- 9. resolution pass (8.8.8: settled predictions left open after a round 0)
ey = run(root / "tools/early_yes.py", root)
m = re.search(r"(\d+) open predictions, (\d+) with leads", ey.stdout)
note = str(M.get("resolution_pass", "")).strip()
res("resolution", bool(note), (f"early_yes: {m.group(1)} open predictions, {m.group(2)} with leads. " if m else "")
    + ("Pass written in ROUND.json" if note else "Check the leads, score what is settled, write one line in resolution_pass"))

# ---------- 10. cards (price diet as in tools/build_vault.py, house style) and 11. wiring
vsrc = (root / "tools/build_vault.py").read_text(encoding="utf-8")
pm = re.search(r'^PRICE = re\.compile\(r"(.*)"\)\s*$', vsrc, re.M)
df = rdir / f"r{N}_data.json"
if not pm:
    res("cards", False, "could not read the PRICE rule from tools/build_vault.py")
elif not df.exists():
    res("cards", False, f"{df.name} missing (a round with no Desk cards needs a waiver)")
else:
    PRICE = re.compile(pm.group(1))
    D = json.loads(df.read_text(encoding="utf-8"))
    items = [it for g in D.get("groups", []) for it in g.get("items", [])]
    diet = []
    for it in items:
        a = it.get("a") or [""]
        seen = len(PRICE.findall(" ".join([str(it.get("h", "")), str(it.get("q", "")), str(a[0])])))
        total = len(PRICE.findall(json.dumps({k: it.get(k) for k in ("h", "q", "a", "v")}, ensure_ascii=False)))
        if seen > 2 or total > 5:  # the same limits as tools/build_vault.py (PLAN 8.6)
            diet.append(it.get("id", "?"))

    def strings(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k not in ("url", "href", "src", "link"):
                    yield from strings(v)
        elif isinstance(o, list):
            for v in o:
                yield from strings(v)
        elif isinstance(o, str) and not o.startswith("http"):
            yield o

    styled = [s[:50] for s in strings(D) if re.search("[\u2014\u2013;]", s)]
    # every plausible card needs a Show the odds panel: an entry in any site/*_odds.json (REQ-020)
    odds = {}
    for f in sorted((root / "site").glob("*_odds.json")):
        try:
            odds.update(json.loads(f.read_text(encoding="utf-8")))
        except ValueError:
            pass
    of = root / "site" / f"r{N}_odds.json"
    if of.exists():
        styled += [s[:50] for s in strings(json.loads(of.read_text(encoding="utf-8"))) if re.search("[\u2014\u2013;]", s)]
    no_odds = [it.get("id", "?") for it in items if it.get("s") == "plausible" and it.get("id") not in odds]
    res("cards", bool(items) and not diet and not styled and not no_odds,
        f"{len(items)} cards. Over the price diet: {', '.join(diet) or 'none'}. Text with an em dash, en dash or semicolon: "
        + (f"{len(styled)} (first: {styled[0]!r})" if styled else "none")
        + f". Plausible cards with no Show the odds panel: {', '.join(no_odds) or 'none'}")
bs = (root / "tools/build_site.py").read_text(encoding="utf-8")
ih = (root / "site/index.html").read_text(encoding="utf-8")
hm = re.search(r"HOSTS\s*=\s*\{([^}]*)\}", (root / "tools/build_quarters.py").read_text(encoding="utf-8"))
hosts = {int(x) for x in re.findall(r"\d+", hm.group(1))} if hm else set()
wire = {"build_site.py loads the cards": f"round{N}/r{N}_data.json" in bs, "index.html has the block": f'id="r{N}host"' in ih,
        "the quarter page links the block": N in hosts}
res("wiring", all(wire.values()), "missing: " + ", ".join(k for k, v in wire.items() if not v) if not all(wire.values())
    else "cards loaded, block on the Desk page, linked from the quarter page")

# ---------- 12. Plan log entry and 13. effort log (R-EFFORT-LOG)
plan = (root / "PLAN.md").read_text(encoding="utf-8").splitlines()
heads = [i for i, l in enumerate(plan) if re.match(rf"### Round {N} \(\d{{4}}-\d\d-\d\d\)", l)]
entry = []
if heads:
    i = heads[-1]
    j = next((k for k in range(i + 1, len(plan)) if plan[k].startswith("### ") or plan[k].startswith("## ")), len(plan))
    entry = plan[i:j]
res("plan-log", any(l.startswith("Summary:") for l in entry),
    "dated entry with a Summary line" if entry else f'no "### Round {N} (YYYY-MM-DD)" entry in PLAN.md section 10')

# ---------- 13b. the version 6.1 rules (in force since 25 December 2026, REQ-026) and the curiosity seat (PLAN 8.9.8, 8.10)
ADOPT = "2026-12-25T11:51:54Z"  # the owner's yes. Rounds opened before it are shown as N/A
NEWCHECKS = ["blind-first", "distribution", "edge-check", "belief-records", "belief-reviews", "creative", "shadow-recal", "curiosity"]
if str(M.get("started", "")) < ADOPT:
    for c in NEWCHECKS:
        res(c, True, "round opened before the curiosity seat (R-CURIOSITY) took force on 25 December 2026" if c == "curiosity"
            else "round opened before the version 6.1 rules were adopted on 25 December 2026", na=True)
else:
    def days(a, b):
        return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days

    bf = root / "vault/beliefs.json"
    B = json.loads(bf.read_text(encoding="utf-8")).get("items", {}) if bf.exists() else {}
    end = str(M.get("ended") or NOW)[:10]
    Ps = P or []
    allp = {}
    for f in sorted(root.glob("round*/prereg.json")):
        for q in json.loads(f.read_text(encoding="utf-8")):
            allp[q["id"]] = q
    tier = str(M.get("tier", "standard")).lower()

    # R-BLIND-FIRST: a blind row for every new prediction, dated by the round's end, from a blind file that passes its checker
    missing, late, files, bad, blind_items = [], [], set(), [], {}
    for p in Ps:
        rows = B.get(p["id"], {}).get("blind", [])
        if not rows:
            missing.append(p["id"])
            continue
        if min(str(r.get("date", "9999")) for r in rows) > end:
            late.append(p["id"])
        files |= {str(r.get("file", "")) for r in rows if r.get("file")}
    for f in sorted(files):
        fp = root / f
        if not fp.exists():
            bad.append(f"{f} missing")
            continue
        if run(root / "tools/check_beliefs.py", fp, "--blind", "--root", root).returncode != 0:
            bad.append(f"{f} fails tools/check_beliefs.py")
        try:
            for it in json.loads(fp.read_text(encoding="utf-8")).get("items", []):
                blind_items[it.get("id")] = it
        except (ValueError, AttributeError):
            bad.append(f"{f} unreadable")
    res("blind-first", bool(Ps) and not missing and not late and not bad,
        f"{len(Ps)} predictions" + (f", no blind row: {', '.join(missing[:8])}" if missing else "")
        + (f", blind row dated after the round: {', '.join(late[:8])}" if late else "") + (f", {'. '.join(bad[:4])}" if bad else "")
        + ("" if missing or late or bad else ", each with a blind number written first"), na=not Ps)

    # R-DISTRIBUTION: a threshold on a number carries a distribution in prereg.json or in its blind file
    THR = re.compile(r"\b(at least|or more|or less|below|above|higher than|lower than|stronger than|weaker than|settles?|reaches|exceeds?|under|over)\b", re.I)  # as in tools/check_beliefs.py
    need = [p for p in Ps if THR.search(str(p.get("event", ""))) and re.search(r"\d", str(p.get("event", "")))]
    nodist = [p["id"] for p in need if not (isinstance(p.get("distribution"), dict) or isinstance(blind_items.get(p["id"], {}).get("distribution"), dict))]
    res("distribution", not nodist,
        (f"{len(need)} thresholds on a number, " + (f"no distribution: {', '.join(nodist[:8])}" if nodist else "each with a distribution")) if need
        else "no threshold on a number this round", na=not need)

    # R-EDGE-CHECK: a final number at 75 or above, or 25 or below, lists failure paths whose chances add up to the miss chance
    edge = [p for p in Ps if isinstance(p.get("desk"), (int, float)) and (p["desk"] >= 75 or p["desk"] <= 25)]
    eprob = []
    for p in edge:
        fl = p.get("failure_paths")
        if not (isinstance(fl, list) and fl and all(isinstance(x, dict) and str(x.get("path", "")).strip() and isinstance(x.get("chance"), (int, float)) for x in fl)):
            eprob.append(f"{p['id']} has no failure_paths")
            continue
        want = 100 - p["desk"] if p["desk"] >= 75 else p["desk"]
        got = sum(x["chance"] for x in fl)
        if abs(got - want) > 5:
            eprob.append(f"{p['id']} paths add to {got:g}, its number implies {want:g}")
    res("edge-check", not eprob, (f"{len(edge)} calls at 75 or above or 25 or below, " + ("problems: " + ", ".join(eprob[:6]) if eprob else "each with failure paths that add up")) if edge
        else "no call near the edges this round", na=not edge)

    # R-BELIEF-RECORD: the round's predictions due within 120 days have a record, and no open record is more than 7 days past its review
    soon = [p for p in Ps if p.get("status") == "open" and days(end, str(p["date"])) <= 120]
    norec = [p["id"] for p in soon if not isinstance(B.get(p["id"], {}).get("state"), dict)]
    backlog = [q["id"] for q in allp.values() if q.get("status") == "open" and 0 <= days(end, str(q["date"])) <= 120 and q["id"] not in B]
    res("belief-records", not norec, f"{len(soon)} of this round's predictions are due within 120 days"
        + (f", no belief record: {', '.join(norec[:8])}" if norec else ", each with a belief record")
        + f". Desk-wide, {len(backlog)} open predictions due within 120 days still have no record, cleared at their next review", na=not soon)
    overdue = []
    for pid, rec in B.items():
        q, nr = allp.get(pid), (rec.get("state") or {}).get("next_review")
        if q and q.get("status") == "open" and str(q["date"]) >= end and nr and re.match(r"\d{4}-\d\d-\d\d$", nr) and days(nr, end) > 7:
            overdue.append(f"{pid} (due for review {nr})")
    res("belief-reviews", not overdue, f"{len(B)} belief records, " + (f"{len(overdue)} more than 7 days past their review: {', '.join(overdue[:8])}" if overdue else "none more than 7 days past its review"))

    # R-CREATIVE-SEAT: C1 and C2 in Standard and Full rounds, checked, and a "Creative seat:" line in the log entry
    cf = rdir / f"CREATIVE_R{N}.json"
    if tier == "light":
        res("creative", True, "Light round: the Creative seat is not required", na=True)
    elif not cf.exists():
        res("creative", False, f"{cf.name} missing (pass C1 before collection, pass C2 before the court)")
    else:
        cc = run(root / "tools/check_creative.py", cf)
        cm = re.search(r"\((\d+) in C1, (\d+) in C2\)", cc.stdout)
        logged = any(l.startswith("Creative seat:") for l in entry)
        okc = cc.returncode == 0 and bool(cm) and int(cm.group(1)) > 0 and int(cm.group(2)) > 0 and logged
        res("creative", okc, (f"{cm.group(1)} items in C1, {cm.group(2)} in C2" if cm else "no item count")
            + (", tools/check_creative.py passes" if cc.returncode == 0 else ", tools/check_creative.py fails")
            + ("" if logged else ', no "Creative seat:" line in the log entry'))

    # R-SHADOW-RECAL: a forecast diagnosis dated inside the round, with its shadow recalibration
    sd = str(M.get("started", ""))[:10]
    diag = [f.name for f in (root / "engine/scorecards").glob("FORECAST_*.md")
            if sd <= f.stem[9:] <= end and "shadow" in f.read_text(encoding="utf-8").lower()]
    res("shadow-recal", bool(diag), ", ".join(diag) if diag else "run python3 -I tools/forecast_diag.py . --out engine/scorecards/FORECAST_<date>.md during the round")

    # R-CURIOSITY (version 6.2): a curiosity run for the round, at least two checkpoints, and a clean check
    cu = root / "vault/curiosity.json"
    runs = [r for r in json.loads(cu.read_text(encoding="utf-8")).get("runs", []) if str(r.get("round")) == str(N)] if cu.exists() else []
    if tier == "light":
        res("curiosity", True, "Light round: the curiosity seat is not required", na=True)
    elif not runs:
        res("curiosity", False, "no run for this round in vault/curiosity.json (observe at each checkpoint, probe only when the trigger fires)")
    else:
        ck = run(root / "tools/check_curiosity.py", cu, "--round", N)
        cps = sum(len(r.get("checkpoints", [])) for r in runs)
        prb = sum(len(r.get("probes", [])) for r in runs)
        last = (ck.stdout.strip().splitlines() or [""])[-1][:200]
        res("curiosity", ck.returncode == 0 and cps >= 2, f"{cps} checkpoints, {prb} probes, " + ("tools/check_curiosity.py passes" if ck.returncode == 0 else "tools/check_curiosity.py fails: " + last))

# ---------- 14. Vault (0 re-check flags, 0 warnings)
vb = run(root / "tools/build_vault.py", root)
vm = re.search(r"(\d+) re-check flags, (\d+) price-diet warnings, (\d+) warnings", vb.stdout)
res("vault", bool(vm) and vm.group(1) == "0" and vm.group(3) == "0", vm.group(0) if vm else "tools/build_vault.py gave no summary: " + vb.stderr[-200:])

# ---------- 15. privacy: the owner's words stay in vault/requests (PLAN 8.6)
reqs = {M.get("request")} | {r["id"] for r in idx if f"round{N}" in (r.get("rounds") or [])}
frags = []
for rid in sorted(x for x in reqs if x):
    f = root / "vault/requests" / f"{rid}.md"
    if not f.exists():
        continue
    parts = f.read_text(encoding="utf-8").split("\n---\n", 1)
    body = "\n".join(l for l in (parts[1] if len(parts) > 1 else "").splitlines() if l.strip() != "---")
    for piece in re.split(r"[\n.!?]+", body):
        t = " ".join(piece.lower().split())
        if len(t) >= 40:
            frags.append((rid, t))
pub = [root / x for x in ("PLAN.md", "REPORT.md", "claims.json", "engine/AI_BRIEF.md", "site/index.html")] + [df]
if DIST:
    pub += [p for p in DIST.rglob("*") if p.suffix in (".html", ".md", ".txt", ".json", ".csv", ".xml")]
leaks = set()
for p in pub:
    if not p.exists():
        continue
    raw = p.read_text(encoding="utf-8", errors="replace")
    if p.suffix == ".json":
        try:
            raw = json.dumps(json.loads(raw), ensure_ascii=False)
        except ValueError:
            pass
    text = " ".join(html.unescape(raw).lower().split())
    for rid, t in frags:
        if t in text:
            leaks.add(f"{rid} in {p.name}")
res("privacy", not leaks, f"{len(frags)} sentences of the owner's words checked against {len([p for p in pub if p.exists()])} published files: "
    + (", ".join(sorted(leaks)) if leaks else "none found"))


# ---------- 16 to 21. searches, helpers and effort, measured from the session logs
def find_logs():
    if LOGS:
        return LOGS
    start = datetime.datetime.fromisoformat(M["started"].replace("Z", "+00:00")).timestamp()
    out = []
    for f in (Path.home() / ".claude" / "projects").glob("*/*.jsonl"):
        if f.stat().st_mtime >= start:
            d = f.with_suffix("")
            out.append(d if d.is_dir() else f)
    return out


def measure():
    if not UTC.match(str(M.get("started", ""))):
        return None
    got = None
    for s in find_logs():
        with tempfile.TemporaryDirectory() as td:
            o = Path(td) / "sc.json"
            run(root / "tools/agent_scorecard.py", root, s, "--since", M["started"], "--until", M.get("ended") or "9999", "--out", o)
            if not o.exists():
                continue
            r = json.loads(o.read_text(encoding="utf-8"))
        ec = r["effort_cost"]
        if not r["searches"] and not r["fetches"] and not r["downloads"] and not ec["main"].get("steps") and not ec["helper_list"]:
            continue
        got = got or {"at": NOW, "window": [M["started"], M.get("ended") or "open"], "searches": 0, "operators": 0,
                      "disconfirming": 0, "non_english": 0, "primary": 0, "reached": 0, "helpers": [], "effort": [], "effort_lines": []}
        n = r["searches"]
        got["searches"] += n
        got["operators"] += sum(p["with_operator"] for p in r["per_agent"])
        got["disconfirming"] += round(r["query_features_pct"].get("disconfirming", 0) * n / 100)
        got["non_english"] += sum(p["non_english"] for p in r["per_agent"])
        got["primary"] += r["fetch_kind"].get("primary", 0) + r["download_kind"].get("primary", 0)
        got["reached"] += r["fetches"] + r["downloads"]
        got["helpers"] += [{k: h[k] for k in ("agent", "same_model_as_main", "effort", "steps", "checking")} for h in ec["helper_list"]]
        got["effort"].append({k: ec[k] for k in ("main", "helpers", "usd", "shares_pct")})
        got["effort_lines"].append(ec["effort_line"])
    return got


live = measure()
meas, how = live, "measured from the session log"
if meas is None and M.get("measured"):
    meas, how = M["measured"], f"stored by --record on {M['measured'].get('at', '?')[:10]}"
SEARCH_IDS = ("searches.operators", "searches.disconfirming", "searches.languages", "searches.primary", "searches.budget", "helpers.checker-seats")
if meas is None:
    for cid in SEARCH_IDS:
        res(cid, False, "no session log for the round's window and nothing stored. Run the gate with --record in the session that ran the round")
    res("effort-log", False, "no measurement to log")
else:
    n = meas["searches"]
    langs = M.get("local_languages") or []
    if n:
        res("searches.operators", meas["operators"] / n >= 0.25, f"{meas['operators']} of {n} searches used an operator ({100 * meas['operators'] / n:.1f}%, target 25%), {how}")
        res("searches.disconfirming", meas["disconfirming"] / n >= 0.10, f"{meas['disconfirming']} of {n} searches looked for disconfirmation ({100 * meas['disconfirming'] / n:.1f}%, target 10%)")
        if langs:
            res("searches.languages", meas["non_english"] >= len(langs), f"{meas['non_english']} searches not in English for {len(langs)} declared languages "
                f"({', '.join(langs)}). The gate checks at least one each. The Plan's target is one in three of that requirement's queries")
        else:
            res("searches.languages", True, "no actor outside English declared", na=True)
    else:
        for cid in ("searches.operators", "searches.disconfirming", "searches.languages"):
            res(cid, True, "no web searches in the round's window", na=True)
    budget = M.get("search_budget")
    res("searches.budget", isinstance(budget, int) and n <= budget, f"{n} searches against a budget of {budget}")
    if meas["reached"]:
        res("searches.primary", meas["primary"] / meas["reached"] >= 0.65,
            f"{meas['primary']} of {meas['reached']} fetches and downloads reached a primary record ({100 * meas['primary'] / meas['reached']:.0f}%, target 65%)")
    else:
        res("searches.primary", True, "no fetches or downloads", na=True)

    def low(h):
        return h["effort"] not in LEVELS or LEVELS.index(h["effort"]) < LEVELS.index("high")
    seats = [h for h in meas["helpers"] if h["checking"]]
    wrong = [h["agent"] for h in seats if not h["same_model_as_main"] or low(h)]
    if seats:
        res("helpers.checker-seats", not wrong, f"{len(seats)} helpers in checking seats, on another model or below high effort: {', '.join(wrong) or 'none'} (R-CHECKER-SEAT)")
    else:
        res("helpers.checker-seats", True, f"{len(meas['helpers'])} helpers, none in a checking seat", na=True)
    res("effort-log", any(l.startswith("Effort:") for l in entry), "Effort line in the log entry" if any(l.startswith("Effort:") for l in entry)
        else "add the Effort line printed below to the log entry")

# ---------- waivers, report, record
waived = {w.get("check"): w.get("reason", "").strip() for w in M.get("waivers", []) if w.get("reason", "").strip()}
for r in results:
    if r[1] == "FAIL" and r[0] in waived:
        r[1], r[2] = "WAIVED", r[2] + f". Waiver: {waived[r[0]]}"
mode = M.get("gate")
print(f"Round gate, Round {N} ({'required: a failed check blocks the site build' if mode == 'required' else 'report mode: shows what the gate would catch, never blocks'})")
for cid, st, detail in results:
    print(f"{st:6} {cid:24} {detail}")
count = {s: sum(1 for r in results if r[1] == s) for s in ("PASS", "FAIL", "WAIVED", "N/A")}
print(f"Result: {count['PASS']} passed, {count['FAIL']} failed, {count['WAIVED']} waived, {count['N/A']} not applicable.")
if meas:
    for line in meas.get("effort_lines", []):
        print("For the log entry:", line)
if RECORD:
    if live:
        M["measured"] = live
    M["gate_result"] = {"at": NOW, "mode": mode, "passed": count["PASS"], "failed": [r[0] for r in results if r[1] == "FAIL"],
                        "waived": [r[0] for r in results if r[1] == "WAIVED"], "not_applicable": [r[0] for r in results if r[1] == "N/A"]}
    mf.write_text(json.dumps(M, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Recorded in round{N}/ROUND.json.")
sys.exit(1 if mode == "required" and count["FAIL"] else 0)
