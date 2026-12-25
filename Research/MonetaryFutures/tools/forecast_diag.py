#!/usr/bin/env python3
"""Diagnose the Desk's forecast record (PLAN 8.9.6, version 6.1 trial, REQ-025).

Usage: python3 -I tools/forecast_diag.py <root> [--out <file.md>] [--date YYYY-MM-DD]

Reads every round*/prereg.json and, when present, vault/beliefs.json (blind numbers and
dated updates, R-BLIND-FIRST and R-BELIEF-RECORD, proposed). Prints, and writes with --out:
- the record: counts, Brier score, the climate baseline, skill, what honest odds would score
- calibration by bucket and Murphy's split (reliability, resolution, uncertainty)
- lean toward yes, the middle range by kind of question, the edges
- the costliest misses and how many were thresholds on a number
- themes where errors lean one way (flags for the creative seat)
- blends with markets on head-to-head items
- a held-out recalibration score (a shadow only: R-CALIBRATION bars use before 150 scored)
- blind numbers against the Desk, and first against latest numbers, once any are scored
Every number is computed here, none is typed by hand.
"""
import glob
import json
import math
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

THRESHOLD = re.compile(r"\b(at least|or more|or less|below|above|higher than|lower than|stronger than|"
                       r"weaker than|settles?|reaches|exceeds?|closes)\b", re.I)
KINDS = [  # first match wins
    ("Market levels", r"\b(brent|wti|settles|spread|yield|bitcoin|gold future|cme|yuan|per us dollar|index)\b"),
    ("Data releases", r"\b(cpi|pce|gdp|tic|housing starts|labor share|borrowing estimate|cofer|swift|gold demand|take rate|"
                      r"exports|imports|profits|deficit|holdings|payrolls|lobbying|balance of payments|primary income)\b"),
    ("Central bank decisions", r"\b(fomc|ecb|bank of japan|lagarde|policy rate|deposit facility|target range|raises|hikes)\b"),
    ("Votes and laws", r"\b(senate|assembly|49\.3|bill|budget|finance law|promulgated)\b"),
    ("Rating actions", r"\b(s&p|moody's|moody|fitch)\b"),
]
THEMES = {
    "Central bank gold": r"\bgold\b",
    "The Fed": r"\b(fomc|the fed|federal reserve)\b",
    "France": r"\b(france|french|oat|49\.3|plf|lfi|insee)\b",
    "Treasury holdings (TIC)": r"\btic\b",
    "China": r"\b(china|chinese|yuan|mofcom|pboc)\b",
    "Oil": r"\b(opec|brent|oil)\b",
    "Japan": r"\b(japan|yen|bank of japan)\b",
    "Inflation data": r"\b(cpi|pce)\b",
    "Russia": r"\b(russia|russian|rouble)\b",
}


def lg(p):
    p = min(max(p, 0.005), 0.995)
    return math.log(p / (1 - p))


def sg(x):
    return 1 / (1 + math.exp(-x))


def brier(rows, key):
    return sum((key(r) - r["outcome"]) ** 2 for r in rows) / len(rows) if rows else float("nan")


def kind(e):
    e = e.lower()
    for name, pat in KINDS:
        if re.search(pat, e):
            return name
    return "Other events"


def numeric_threshold(e):
    return bool(THRESHOLD.search(e)) and bool(re.search(r"\d", re.sub(r"\b(19|20)\d\d\b|\b\d{1,2} (january|february|march|april|may|june|july|august|september|october|november|december)\b", "", e, flags=re.I)))


def registered_on(root, f, pid):
    """Date the item first appeared in its prereg file, from git history, or None."""
    try:
        out = subprocess.run(["git", "-C", str(root), "log", "--reverse", "--format=%as", "-S", f'"{pid}"', "--", f],
                             capture_output=True, text=True, timeout=60).stdout.split()
        return out[0] if out else None
    except Exception:
        return None


def time_avg(root, r, rows, start):
    """GJP-style time-averaged Brier: each number holds from its date to the next, until the scoring date."""
    end = date.fromisoformat(r.get("scored_on") or r["date"])
    pts = [(date.fromisoformat(start), r["desk"] / 100)] + [(date.fromisoformat(u["date"]), u["p"] / 100) for u in rows]
    pts = [x for x in sorted(pts) if x[0] <= end]
    total = days = 0
    for i, (d, p) in enumerate(pts):
        nxt = pts[i + 1][0] if i + 1 < len(pts) else end
        n = max((nxt - d).days, 0) + (1 if i + 1 == len(pts) else 0)
        total += n * (p - r["outcome"]) ** 2
        days += n
    return total / days if days else None


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    root = Path(args[0])
    today = args[args.index("--date") + 1] if "--date" in args else date.today().isoformat()
    items = []
    for f in sorted(glob.glob(str(root / "round*" / "prereg.json"))):
        for it in json.loads(Path(f).read_text(encoding="utf-8")):
            it["_file"] = str(Path(f).relative_to(root))
            items.append(it)
    sc = [i for i in items if "outcome" in i]
    op = [i for i in items if "outcome" not in i]
    N = len(sc)
    D = lambda r: r["desk"] / 100
    obar = sum(r["outcome"] for r in sc) / N
    unc = obar * (1 - obar)
    honest = sum(D(r) * (1 - D(r)) for r in sc) / N
    hh = [r for r in sc if isinstance(r.get("market"), (int, float))]
    M = lambda r: r["market"] / 100
    L = [f"# The Desk's forecast record, diagnosed ({today})", "",
         "Built by `tools/forecast_diag.py` from every `round*/prereg.json`" + (" and `vault/beliefs.json`" if (root / "vault" / "beliefs.json").exists() else "") +
         ". Every number below is computed, none is typed by hand. Brier score: 0 is perfect, and always saying 50 scores 0.25.", "",
         "## The record in one table", "", "| Measure | Value |", "|---|---|",
         f"| Predictions registered | {len(items)} |", f"| Scored | {N} |",
         f"| Open | {len(op)}, of which {sum(1 for i in op if 20 <= i['desk'] < 80)} between 20 and 79 in 100 |",
         f"| Desk Brier score | {brier(sc, D):.3f} |",
         f"| Share of scored items that happened | {obar:.3f} |",
         f"| Brier score of always saying that share (the climate baseline) | {unc:.3f} |",
         f"| Skill against that baseline (1 minus the ratio) | {1 - brier(sc, D) / unc:.2f} |",
         f"| Head to head with markets on the {len(hh)} items with a price | Desk {brier(hh, D):.3f}, markets {brier(hh, M):.3f} |",
         f"| What the Desk's own odds would score if they were exactly honest | {honest:.3f}. " +
         ("The real score is better, so the Desk is a little underconfident overall |" if brier(sc, D) < honest else "The real score is worse, so the Desk is a little overconfident overall |"), ""]

    bins = [(0, 10), (10, 20), (20, 40), (40, 60), (60, 80), (80, 90), (90, 101)]
    rel = res = 0
    L += ["## Calibration by bucket", "", "| Desk chance | Items | Average Desk chance | Share that happened | Brier |", "|---|---|---|---|---|"]
    for lo, hi in bins:
        g = [r for r in sc if lo <= r["desk"] < hi]
        if not g:
            continue
        f = sum(D(r) for r in g) / len(g)
        o = sum(r["outcome"] for r in g) / len(g)
        rel += len(g) * (f - o) ** 2
        res += len(g) * (o - obar) ** 2
        L.append(f"| {lo} to {hi - 1 if hi < 101 else 100} | {len(g)} | {100 * f:.1f} | {100 * o:.1f} | {brier(g, D):.3f} |")
    rel /= N
    res /= N
    L += ["", f"Murphy's split (binned as above): reliability {rel:.3f} (how far each bucket's odds sit from what happened, small is good), "
              f"resolution {res:.3f} (how well the buckets separate what happens from what does not, large is good), uncertainty {unc:.3f} "
              f"(fixed by the questions). Reliability minus resolution plus uncertainty gives {rel - res + unc:.3f}, close to the true {brier(sc, D):.3f} (binning loses a little).", ""]

    mean_desk = sum(r["desk"] for r in sc) / N
    L += ["## Lean toward yes", "",
          f"AI forecasters often lean toward yes (Schoenegger and others 2024). The Desk's average chance on scored items is {mean_desk:.1f} in 100, "
          f"and {100 * obar:.1f}% of them happened, so " + ("there is no lean toward yes." if mean_desk <= 100 * obar + 2 else "the Desk leans toward yes.") +
          f" On all {len(items)} registered items the average is {sum(r['desk'] for r in items) / len(items):.1f}.", ""]

    mid = [r for r in sc if 20 <= r["desk"] < 80]
    edge = [r for r in sc if not 20 <= r["desk"] < 80]
    L += ["## The middle range", "",
          f"Near-certain calls (under 20, or 80 and above): {len(edge)} items, Brier {brier(edge, D):.3f}. Middle calls (20 to 79): {len(mid)} items, Brier {brier(mid, D):.3f}, "
          f"against {sum(D(r) * (1 - D(r)) for r in mid) / max(1, len(mid)):.3f} if those odds were exactly honest.", "",
          "| Kind of question (middle range) | Items | Brier | What honest odds would score |", "|---|---|---|---|"]
    byk = defaultdict(list)
    for r in mid:
        byk[kind(r["event"])].append(r)
    for k in sorted(byk, key=lambda x: -len(byk[x])):
        g = byk[k]
        L.append(f"| {k} | {len(g)} | {brier(g, D):.3f} | {sum(D(r) * (1 - D(r)) for r in g) / len(g):.3f} |")
    hi80 = [r for r in sc if r["desk"] >= 80]
    lo20 = [r for r in sc if r["desk"] <= 20]
    p_all = math.prod(D(r) for r in hi80) if hi80 else float("nan")
    L += ["", "## The edges", "",
          f"Calls at 80 or above: {len(hi80)}, of which {sum(r['outcome'] for r in hi80)} happened. If each of those odds were exactly right, "
          f"all of them happening had a chance of {100 * p_all:.0f} in 100. Calls at 20 or below: {len(lo20)}, of which {sum(r['outcome'] for r in lo20)} happened"
          + (f" ({', '.join(r['id'] for r in lo20 if r['outcome'])})." if any(r["outcome"] for r in lo20) else "."), ""]

    for r in sc:
        r["_se"] = (D(r) - r["outcome"]) ** 2
    tot = sum(r["_se"] for r in sc)
    top = sorted(sc, key=lambda r: -r["_se"])[:10]
    nthr = sum(1 for r in top if numeric_threshold(r["event"]))
    L += ["## The costliest misses", "",
          f"The ten costliest items carry {100 * sum(r['_se'] for r in top) / tot:.0f}% of all squared error. {nthr} of the ten are thresholds on a number "
          "(a data release or a market level), where a written distribution (proposed R-DISTRIBUTION) gives the starting point.", "",
          "| Item | Desk | Market | Happened | Squared error | Threshold on a number | Question |", "|---|---|---|---|---|---|---|"]
    for r in top:
        L.append(f"| {r['id']} | {r['desk']} | {r.get('market') if r.get('market') is not None else 'none'} | {'yes' if r['outcome'] else 'no'} | {r['_se']:.2f} | "
                 f"{'yes' if numeric_threshold(r['event']) else 'no'} | {r['event'][:110]} |")
    L.append("")

    L += ["## Themes where errors lean one way", "",
          "Signed error is what happened minus the Desk's chance. A theme with three or more items whose average signed error is 0.20 or more either way is flagged for the creative seat as a possible wrong frame. Small samples prove nothing on their own.", "",
          "| Theme | Items | Average signed error | Brier | Flag |", "|---|---|---|---|---|"]
    for t, pat in THEMES.items():
        g = [r for r in sc if re.search(pat, r["event"], re.I)]
        if len(g) < 2:
            continue
        lean = sum(r["outcome"] - D(r) for r in g) / len(g)
        flag = "flag" if len(g) >= 3 and abs(lean) >= 0.2 else ""
        L.append(f"| {t} | {len(g)} | {lean:+.2f} | {brier(g, D):.3f} | {flag} |")
    L.append("")

    if hh:
        L += ["## Blending with markets (head-to-head items)", "",
              f"On the {len(hh)} scored items with a market price: Desk {brier(hh, D):.4f}, market {brier(hh, M):.4f}, "
              f"plain average {brier(hh, lambda r: (D(r) + M(r)) / 2):.4f}, average of log odds {brier(hh, lambda r: sg((lg(D(r)) + lg(M(r))) / 2)):.4f}. "
              "The Desk saw the market before it wrote these numbers, so this is not a blind test. R-BLIND-FIRST (proposed) records the blind number to make one.", ""]

    def fit(rows):
        best = None
        for k in range(50, 401):
            a = k / 100
            s = sum((sg(a * lg(D(r))) - r["outcome"]) ** 2 for r in rows)
            if best is None or s < best[1]:
                best = (a, s)
        return best[0]
    a_all = fit(sc)
    loo = [(sg(fit(sc[:i] + sc[i + 1:]) * lg(D(r))) - r["outcome"]) ** 2 for i, r in enumerate(sc)]
    L += ["## Shadow recalibration (not used before 150 scored items, R-CALIBRATION)", "",
          f"Fitted on all {N} items, the best stretch of the log odds is {a_all:.2f} (above 1 pushes odds toward the edges). Tested fairly, fitting on all but one item "
          f"and scoring the one left out, the stretched odds score {sum(loo) / len(loo):.4f} against {brier(sc, D):.4f} for the Desk's own numbers. "
          + ("The gain is too small to act on." if brier(sc, D) - sum(loo) / len(loo) < 0.005 else "The gain is large enough to report to the owner at 150 scored items."), ""]

    bf = root / "vault" / "beliefs.json"
    if bf.exists():
        reg = json.loads(bf.read_text(encoding="utf-8")).get("items", {})
        byid = {r["id"]: r for r in items}
        nb = sum(1 for v in reg.values() if v.get("blind"))
        nu = sum(1 for v in reg.values() if v.get("updates"))
        L += ["## Blind numbers and updates (proposed R-BLIND-FIRST and R-BELIEF-RECORD)", "",
              f"The belief registry holds {len(reg)} items: {nb} with a blind number, {nu} with dated updates."]
        bl = [(byid[k], v["blind"][-1]["p"] / 100) for k, v in reg.items() if v.get("blind") and k in byid and "outcome" in byid[k]]
        if bl:
            rows = [r for r, _ in bl]
            L.append(f"Scored items with a blind number: {len(bl)}. Blind {sum((p - r['outcome']) ** 2 for r, p in bl) / len(bl):.3f} against the Desk {brier(rows, D):.3f} on the same items.")
        else:
            L.append("No item with a blind number is scored yet.")
        up = [(byid[k], v["updates"]) for k, v in reg.items() if v.get("updates") and k in byid and "outcome" in byid[k]]
        if up:
            first = sum((D(r) - r["outcome"]) ** 2 for r, _ in up) / len(up)
            last = sum((u[-1]["p"] / 100 - r["outcome"]) ** 2 for r, u in up) / len(up)
            ta = [time_avg(root, r, u, registered_on(root, r["_file"], r["id"]) or u[0]["date"]) for r, u in up]
            ta = [x for x in ta if x is not None]
            L.append(f"Scored items with updates: {len(up)}. First number {first:.3f}, latest number {last:.3f}" +
                     (f", time-averaged {sum(ta) / len(ta):.3f}." if ta else "."))
        else:
            L.append("No item with an update is scored yet.")
        L.append("")
    text = "\n".join(L) + "\n"
    if "--out" in args:
        Path(args[args.index("--out") + 1]).write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
