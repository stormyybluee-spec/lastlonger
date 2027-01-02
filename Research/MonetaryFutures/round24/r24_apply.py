"""Apply Round 24 court output: calendar edits to site/index.html, and Vault decisions, re-checks and price rows from DEBATE_R24.md.
Usage: python3 -I round24/r24_apply.py (from the research root)"""
import re, json, csv, sys
t = open("round24/DESK_EDITS_FINAL.md", encoding="utf-8").read()
pairs = re.findall(r"^- old: `(.*?)`\n- new: `(.*?)`$", t, re.M | re.S)
h = open("site/index.html", encoding="utf-8").read()
for o, n in pairs:
    if h.count(o) != 1: sys.exit(f"anchor count {h.count(o)}: {o[:80]}")
    h = h.replace(o, n)
for o, n in pairs:
    assert n in h
open("site/index.html", "w", encoding="utf-8").write(h)
print("calendar edits", len(pairs))
d = open("round24/DEBATE_R24.md", encoding="utf-8").read()
objs = [json.loads(l) for l in re.findall(r"^\s*(\{.*\})\s*$", d, re.M)]
dec = [o for o in objs if str(o.get("id", "")).startswith("D-24")]
rec = [o for o in objs if "rechecked" in o]
px = [o for o in objs if str(o.get("id", "")).startswith("P24-")]
have = {json.loads(l)["id"] for l in open("vault/decisions.jsonl")}
with open("vault/decisions.jsonl", "a") as f:
    for o in dec:
        if o["id"] not in have: f.write(json.dumps(o, ensure_ascii=False) + "\n")
with open("vault/rechecks.jsonl", "a") as f:
    for o in rec: f.write(json.dumps(o, ensure_ascii=False) + "\n")
print("decisions", len(dec), "rechecks", len(rec), "price objects", len(px))
