#!/usr/bin/env python3
"""The signal seat: attention in the X headline timeline, theme by theme (PLAN 8.11, R-NARRATIVE-BASELINE).

The X headline timeline is a record of the public narrative: what news accounts said and when. It is never
evidence. This tool counts it. Its published output holds counts only, never headline text.

Usage:
  python3 -I tools/x_signal.py <research_root> --round 38 --freeze 2026-12-31 [--dir <folder of tab CSVs>] [--digest <folder>]
      writes roundN/signal/SIGNAL_R<N>.json and SIGNAL_R<N>.md (counts only). With --digest, also writes one
      private file per theme with sample headlines for the experts. Keep that folder out of the repository.
  python3 -I tools/x_signal.py --search "regex" [--dir <folder>] [--freeze 2026-12-31] [--show 5]
      the originality test (R-ORIGINAL): how often a pattern appears in the timeline up to the freeze, by month
      and account, with a few sample rows printed to the screen only.

Attention: for each account and week, the share of the account's posts that carry the theme. A theme's
attention in a week is the average of those shares over accounts with 5 or more posts that week, so a busy
account does not drown the rest. A jump is a week more than two standard deviations above the theme's
earlier weeks (at least four of them). A spread event is a keyword used by three or more accounts within
48 hours. New words are words first seen in the last four weeks before the freeze and used 8 times or more.
The default folder is the project's copy of the timeline tabs.
"""
import csv, json, re, sys, statistics
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

args = sys.argv[1:]


def opt(name, default=None):
    return args[args.index(name) + 1] if name in args else default


DIR = Path(opt("--dir", "/mnt/project-files/x-timeline/tabs"))
FREEZE = opt("--freeze", "2026-12-31")
END = datetime.fromisoformat(FREEZE) + timedelta(days=1)  # UTC, the end of the freeze day


def load():
    rows = []
    for f in sorted(DIR.glob("*.csv")):
        if f.stem == "calendar":
            continue
        for r in csv.DictReader(f.open(encoding="utf-8")):
            try:
                t = datetime.fromisoformat(r["Posted (MYT)"]) - timedelta(hours=8)  # MYT is UTC+8
            except (ValueError, KeyError):
                continue
            if t >= END:
                continue
            rows.append({"t": t, "acct": r.get("Account", f.stem), "text": r.get("Post text", "") or ""})
    rows.sort(key=lambda r: r["t"])
    return rows


if "--search" in args:
    pat = re.compile(opt("--search"), re.I)
    show = int(opt("--show", "5"))
    rows = load()
    hits = [r for r in rows if pat.search(r["text"])]
    print(f"pattern {pat.pattern!r}: {len(hits)} of {len(rows)} rows up to {FREEZE}")
    if hits:
        print("first", hits[0]["t"].date(), "last", hits[-1]["t"].date())
        print("by month:", dict(Counter(r["t"].strftime("%Y-%m") for r in hits)))
        print("by account:", dict(Counter(r["acct"] for r in hits).most_common()))
        for r in hits[-show:]:
            print(f"  {r['t']:%Y-%m-%d %H:%M} UTC {r['acct']}: {r['text'][:200]}")
    sys.exit(0)

root = Path(args[0])
N = int(opt("--round"))
T = json.loads((root / "engine/storyline_themes.json").read_text(encoding="utf-8"))["themes"]


def rx(words):
    """Whole-word matcher: short all-capital acronyms match with case, the rest without."""
    caps = sorted({re.escape(w) for w in words if w.isupper() and len(w) <= 4}, key=len, reverse=True)
    rest = sorted({re.escape(w) for w in words if not (w.isupper() and len(w) <= 4)}, key=len, reverse=True)
    pats = []
    if caps:
        pats.append("(?-i:" + "|".join(caps) + ")")
    if rest:
        pats.append("|".join(rest))
    return re.compile(r"(?<![A-Za-z0-9])(" + "|".join(pats) + r")(?![A-Za-z0-9])(?!-\d)", re.I)


KW = {t["t"]: rx(t["keywords"]) for t in T}
rows = load()
for r in rows:
    r["week"] = (r["t"] - timedelta(days=r["t"].weekday())).strftime("%Y-%m-%d")
    r["themes"] = {}
    for t in T:
        ks = {m.group(1).lower() for m in KW[t["t"]].finditer(r["text"])}
        if ks:
            r["themes"][t["t"]] = ks
weeks = sorted({r["week"] for r in rows})
by_aw = defaultdict(list)
for r in rows:
    by_aw[(r["acct"], r["week"])].append(r)
accts = sorted({r["acct"] for r in rows})

res = {"round": N, "freeze": FREEZE, "rows": len(rows), "accounts": {a: sum(1 for r in rows if r["acct"] == a) for a in accts},
       "weeks": weeks, "note": "Counts only. The X headline timeline is a record of the public narrative, never evidence (R-NARRATIVE-BASELINE).",
       "themes": {}}
md = [f"# Signal seat, Round {N}: attention in the X headline timeline up to {FREEZE}\n",
      f"{len(rows)} rows from {len(accts)} accounts. Counts only, never evidence (R-NARRATIVE-BASELINE). Attention is the average over accounts "
      "of the share of each account's posts that week that carry the theme, so a busy account does not drown the rest.\n",
      "| theme | rows | accounts | attention, first 4 weeks | attention, last 4 weeks | change | jump weeks | spread events | top keywords |",
      "|---|---|---|---|---|---|---|---|---|"]
recent_cut = (END - timedelta(days=28)).strftime("%Y-%m-%d")
seen_before = Counter()
for r in rows:
    if r["week"] < recent_cut:
        seen_before.update(set(re.findall(r"[a-z][a-z'-]{3,}", r["text"].lower())))
for t in T:
    tn = t["t"]
    hits = [r for r in rows if tn in r["themes"]]
    att = []
    for w in weeks:
        shares = []
        for a in accts:
            lst = by_aw.get((a, w), [])
            if len(lst) >= 5:
                shares.append(sum(1 for r in lst if tn in r["themes"]) / len(lst))
        att.append(round(statistics.mean(shares), 4) if shares else None)
    jumps = []
    for i, v in enumerate(att):
        prior = [x for x in att[:i] if x is not None]
        if v is not None and len(prior) >= 4:
            mu, sd = statistics.mean(prior), statistics.pstdev(prior)
            if sd > 0 and v > mu + 2 * sd:
                jumps.append(weeks[i])
    kwc = Counter(k for r in hits for k in r["themes"][tn])
    spread = 0
    spread_kw = Counter()
    for k in [k for k, _ in kwc.most_common(25)]:
        ts = [(r["t"], r["acct"]) for r in hits if k in r["themes"][tn]]
        i = 0
        while i < len(ts):
            j = i
            accs = set()
            while j < len(ts) and ts[j][0] - ts[i][0] <= timedelta(hours=48):
                accs.add(ts[j][1])
                j += 1
            if len(accs) >= 3:
                spread += 1
                spread_kw[k] += 1
                i = j
            else:
                i += 1
    neww = Counter()
    for r in hits:
        if r["week"] >= recent_cut:
            for w in set(re.findall(r"[a-z][a-z'-]{3,}", r["text"].lower())):
                if seen_before[w] == 0:
                    neww[w] += 1
    new_words = [w for w, c in neww.most_common(40) if c >= 8][:15]
    first = [x for x in att[:4] if x is not None]
    last = [x for x in att[-4:] if x is not None]
    f4 = round(statistics.mean(first), 4) if first else None
    l4 = round(statistics.mean(last), 4) if last else None
    ch = round(l4 / f4, 2) if f4 and l4 else None
    res["themes"][str(tn)] = {"name": t["name"], "rows": len(hits), "accounts": dict(Counter(r["acct"] for r in hits).most_common()),
                              "attention_by_week": dict(zip(weeks, att)), "first4": f4, "last4": l4, "change": ch, "jumps": jumps,
                              "spread_events": spread, "spread_keywords": dict(spread_kw.most_common(10)),
                              "top_keywords": dict(kwc.most_common(15)), "new_words": new_words,
                              "by_month": dict(Counter(r["t"].strftime("%Y-%m") for r in hits))}
    md.append(f"| {tn} {t['name']} | {len(hits)} | {len(res['themes'][str(tn)]['accounts'])} | {f4} | {l4} | {ch} | {', '.join(jumps) or 'none'} | {spread} | "
              + ", ".join(f"{k} {v}" for k, v in kwc.most_common(6)) + " |")
out = root / f"round{N}" / "signal"
out.mkdir(parents=True, exist_ok=True)
(out / f"SIGNAL_R{N}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
md.append("\nNew words in the last four weeks (first seen then, used 8 times or more), by theme:\n")
for t in T:
    nw = res["themes"][str(t["t"])]["new_words"]
    md.append(f"- {t['t']} {t['name']}: {', '.join(nw) or 'none'}")
(out / f"SIGNAL_R{N}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(f"signal: {len(rows)} rows, {len(weeks)} weeks, written to {out}")
for t in T:
    v = res["themes"][str(t["t"])]
    print(t["t"], t["slug"], v["rows"], "first4", v["first4"], "last4", v["last4"], "jumps", v["jumps"], "spread", v["spread_events"])

NOODDS = re.compile(r"\bodds\b|\bchances?\b|\bprobabilit|\bKalshi\b|\bPolymarket\b|\bprediction market|\bimplied\b|\bpriced (in|at|for)\b|"
                    r"\bbet(s|ting)?\b|\btraders (see|put|now see|price)\b|\b\d{1,3} ?% (chance|likely|odds)\b", re.I)
dg = opt("--digest")
if dg:
    dgp = Path(dg)
    dgp.mkdir(parents=True, exist_ok=True)
    for t in T:
        tn = t["t"]
        hits = [r for r in rows if tn in r["themes"]]
        # the digest stays blind: no rows from a betting venue's own account and no row that quotes odds or a price for an outcome
        blind = [r for r in hits if "kalshi" not in r["acct"].lower() and not NOODDS.search(r["text"])]
        # rank by how many theme keywords a row carries, then spread across the weeks
        per_week = defaultdict(list)
        for r in blind:
            per_week[r["week"]].append(r)
        pick = []
        for w in weeks:
            lst = sorted(per_week.get(w, []), key=lambda r: -len(r["themes"][tn]))
            pick += lst[:6]
        lines = [f"# What the public was told: theme {tn}, {t['name']} (X headline timeline, up to {FREEZE})\n",
                 "PRIVATE. Never evidence, never copied into the repository (R-NARRATIVE-BASELINE). Use it to learn what the narrative said "
                 "and when, and to test whether an insight is already in it. Up to six rows a week, those that carry the most theme keywords.\n",
                 f"Rows on this theme: {len(hits)}. By month: {dict(Counter(r['t'].strftime('%Y-%m') for r in hits))}.\n"]
        for r in pick:
            lines.append(f"- {r['t']:%Y-%m-%d} {r['acct']}: {' '.join(r['text'].split())[:240]}")
        (dgp / f"T{tn:02d}_{t['slug']}_headlines.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("digests written to", dgp)
