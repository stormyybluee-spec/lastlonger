#!/usr/bin/env python3
"""Check a storyline expert's calls file and blind file before the court (PLAN 8.11, R-ENDINGS, R-CHAIN).

Usage: python3 -I tools/story_blindcheck.py <CALLS_Tnn.json> <BLIND_Tnn.json>

The calls are not registered yet, so this builds a throwaway root with a draft prereg.json holding only these
calls, then runs tools/check_beliefs.py --blind on the blind file against it. It also checks the calls file:
seven calls with the ids and kinds of the brief (round38/BRIEF_R38.md section 4), dates, fields, the twist's chain
math, three endings whose blind numbers add up to 100, and the house style. Prints PASS or the problems.
"""
import json, re, subprocess, sys, tempfile
from datetime import date
from pathlib import Path

here = Path(__file__).resolve().parent
calls_f, blind_f = Path(sys.argv[1]), Path(sys.argv[2])
C = json.loads(calls_f.read_text(encoding="utf-8"))
B = json.loads(blind_f.read_text(encoding="utf-8"))
t = int(C.get("theme", 0))
fails = []
calls = C.get("calls", [])
KIND = {1: "waypoint", 2: "h6", 3: "h6", 4: "twist", 5: "ending", 6: "ending", 7: "ending"}
ids = [f"P38-{t}{s:02d}" for s in range(1, 8)]
got = [c.get("id") for c in calls]
if got != ids:
    fails.append(f"ids should be {', '.join(ids)} in that order, got {', '.join(map(str, got))}")
for s, c in enumerate(calls, 1):
    w = c.get("id", f"call {s}")
    for k in ("event", "resolution_rule", "resolution_source_url", "date", "driver", "kind"):
        if not str(c.get(k, "")).strip():
            fails.append(f"{w}: '{k}' missing")
    if c.get("kind") != KIND.get(s):
        fails.append(f"{w}: kind should be {KIND.get(s)}")
    if c.get("driver") not in ("decider", "crowd"):
        fails.append(f"{w}: driver must be decider or crowd")
    try:
        d = date.fromisoformat(str(c.get("date")))
        if s == 1 and d != date(2027, 3, 31):
            fails.append(f"{w}: the waypoint is due 2027-03-31")
        if s in (2, 3) and not date(2027, 1, 3) <= d <= date(2027, 6, 30):
            fails.append(f"{w}: a 6-month call is due by 2027-06-30")
        if s == 4 and not date(2027, 1, 3) <= d <= date(2027, 12, 31):
            fails.append(f"{w}: the twist is due by 2027-12-31")
        if s >= 5 and d != date(2027, 12, 31):
            fails.append(f"{w}: an ending is due 2027-12-31")
    except ValueError:
        fails.append(f"{w}: date is not YYYY-MM-DD")
    if not re.match(r"https?://", str(c.get("resolution_source_url", ""))):
        fails.append(f"{w}: resolution_source_url needs a link")
    if s >= 5 and c.get("ending") != "ABC"[s - 5]:
        fails.append(f"{w}: ending should be {'ABC'[s - 5]}")
    if s == 4:
        ch = c.get("chain") or []
        if not (isinstance(ch, list) and len(ch) >= 2 and all(isinstance(x, dict) and str(x.get("link", "")).strip() and isinstance(x.get("p"), (int, float)) for x in ch)):
            fails.append(f"{w}: the twist needs a chain of two or more links, each with a number p")
        else:
            prod = 100.0
            for x in ch:
                prod *= x["p"] / 100
            cp = c.get("chain_product")
            if not isinstance(cp, (int, float)) or abs(cp - prod) > 1:
                fails.append(f"{w}: chain_product should be {prod:.1f} (the links multiply to that)")
        o = c.get("original")
        if not (isinstance(o, dict) and isinstance(o.get("x_hits"), int)):
            fails.append(f"{w}: 'original' needs x_hits (the x_signal count) and the other tests")
for s in (json.dumps(C, ensure_ascii=False), json.dumps(B, ensure_ascii=False)):
    if re.search("[\u2013\u2014]", s):
        fails.append("a long dash is in a file")
    if ";" in s:
        fails.append("a semicolon is in a file")
bp = {it.get("id"): it.get("p") for it in B.get("items", []) if isinstance(it, dict)}
if sorted(bp) != sorted(ids):
    fails.append(f"the blind file should hold exactly the seven ids, it holds {', '.join(sorted(map(str, bp)))}")
ends = [bp.get(i) for i in ids[4:]]
if all(isinstance(x, int) for x in ends) and sum(ends) != 100:
    fails.append(f"the three endings' blind numbers add up to {sum(ends)}, not 100")
with tempfile.TemporaryDirectory() as tmp:
    rd = Path(tmp) / "round38"
    rd.mkdir()
    (rd / "prereg.json").write_text(json.dumps([{"id": c.get("id"), "event": c.get("event", ""), "date": c.get("date", ""), "status": "open"} for c in calls]), encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(here / "check_beliefs.py"), str(blind_f), "--blind", "--root", tmp], capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    if r.returncode != 0:
        fails.append("tools/check_beliefs.py --blind fails:\n" + out)
    elif out:
        print(out)
if fails:
    print("FAIL")
    for f in fails:
        print("-", f)
    sys.exit(1)
print("PASS")
