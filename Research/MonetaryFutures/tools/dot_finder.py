#!/usr/bin/env python3
"""The dot-finder: links between themes that others may miss (PLAN 8.11, proposal step 3).

Usage: python3 -I tools/dot_finder.py <research_root> --round 38 --freeze 2026-12-31 [--dir <folder of X timeline tab CSVs>]

Three machines, all on the Desk's own records (Rounds 20 to N-1), with the X headline timeline used only to measure
attention (R-NARRATIVE-BASELINE):
1. Bridges: checked claims and cards that touch two or more themes whose pairing is rare in the Desk's records.
2. Shared inputs: keywords (a metal, a lane, a market, a grid part) that appear in the records of three or more themes,
   so one shock there spreads.
3. Quiet but real, loud but empty: for each keyword, its share of the Desk's records against its share of headlines.
   Quiet but real means the records move while the headlines stay flat (a candidate for an early call). Loud but empty
   means the headlines shout while the records stay still (a candidate for "this will fade").
Writes roundN/DOTS_R<N>.json and DOTS_R<N>.md: candidates with the Desk ids behind each. They are leads, not findings.
"""
import csv, json, math, re, sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from itertools import combinations
from pathlib import Path

args = sys.argv[1:]
root = Path(args[0])
N = int(args[args.index("--round") + 1])
FREEZE = args[args.index("--freeze") + 1]
DIR = Path(args[args.index("--dir") + 1]) if "--dir" in args else Path("/mnt/project-files/x-timeline/tabs")
T = json.loads((root / "engine/storyline_themes.json").read_text(encoding="utf-8"))["themes"]


ODDS = re.compile(r"\b\d{1,3} in 100\b|\bodds\b|\bchance\b|\bchances\b|\bprobabilit|\bKalshi\b|\bPolymarket\b|\bprediction market|"
                  r"\bmarkets? (price|prices|priced|put|gave|give)\b|\bpriced (at|for) (about |around )?\d|\bBrier\b|"
                  r"\bDesk (says|said|thinks|expects|estimates|put|gave|gives|puts|sets|rates|keeps|moves|cuts|raises)\b|\bP\d{1,2}-\d{2,4}\b", re.I)


def noodds(text):
    """Drop every sentence that carries a Desk number, a market price or odds, so the dots stay blind."""
    sents = re.split(r"(?<=[.!?])\s+", " ".join(str(text).split()))
    return " ".join(x for x in sents if not ODDS.search(x)).strip()


def rx(words):
    caps = sorted({re.escape(w) for w in words if w.isupper() and len(w) <= 4}, key=len, reverse=True)
    rest = sorted({re.escape(w) for w in words if not (w.isupper() and len(w) <= 4)}, key=len, reverse=True)
    pats = []
    if caps:
        pats.append("(?-i:" + "|".join(caps) + ")")
    if rest:
        pats.append("|".join(rest))
    return re.compile(r"(?<![A-Za-z0-9])(" + "|".join(pats) + r")(?![A-Za-z0-9])(?!-\d)", re.I)


KW = {t["t"]: rx(t["keywords"]) for t in T}
ALL = rx(sorted({k for t in T for k in t["keywords"]}))
GENERIC = {"china", "trump", "us", "fed", "tariff", "tariffs", "ai", "exports", "energy", "inflation", "war", "eu", "japan", "russia",
           "iran", "election", "congress", "military", "strike", "strikes", "sanctions", "summit", "bank", "banks", "oil", "chips", "chip"}


def tables(text):
    res, cur = [], None
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cur is None:
                cur = (cells, [])
            elif not set("".join(cells)) <= set("-: "):
                cur[1].append(cells)
        elif cur is not None:
            res.append(cur)
            cur = None
    if cur is not None:
        res.append(cur)
    return res


items = []
for f in sorted(root.glob("round*/lanes/*.md")):
    m = re.match(r"round(\d+)$", f.parent.parent.name)
    if not m or not 20 <= int(m.group(1)) < N:
        continue
    for head, rows in tables(f.read_text(encoding="utf-8")):
        h = [x.lower() for x in head]
        if not h or h[0] != "id":
            continue
        kc = next((i for i, x in enumerate(h) if "claim" in x), None)
        ks = next((i for i, x in enumerate(h) if "status" in x), None)
        for r in rows:
            if re.match(r"R\d+[A-Z]-\d+$", r[0]) and kc is not None and kc < len(r):
                st = r[ks] if ks is not None and ks < len(r) else ""
                if re.search(r"refuted", st, re.I):
                    continue
                items.append({"id": r[0], "round": int(m.group(1)), "text": r[kc], "status": st})
for f in sorted(root.glob("round*/r*_data.json")):
    m = re.match(r"round(\d+)$", f.parent.name)
    if not m or not 20 <= int(m.group(1)) < N:
        continue
    for g in json.loads(f.read_text(encoding="utf-8")).get("groups", []):
        for it in g.get("items", []):
            a = it.get("a") or []
            items.append({"id": it.get("id", "?"), "round": int(m.group(1)), "text": str(it.get("q", "")) + " " + " ".join(map(str, a if isinstance(a, list) else [a])), "status": it.get("s", "")})
rf = root / "vault/data/readings.csv"
if rf.exists():
    for r in csv.DictReader(rf.open(encoding="utf-8")):
        items.append({"id": r["id"], "round": 37, "text": " ".join([r.get("series", ""), r.get("note", "")]), "status": r.get("status", "")})

for it in items:
    it["themes"] = {t["t"] for t in T if len({m.group(1).lower() for m in KW[t["t"]].finditer(it["text"])}) >= 2}
    it["kw"] = {m.group(1).lower() for m in ALL.finditer(it["text"])}

# 1. bridges
pair = Counter()
for it in items:
    for a, b in combinations(sorted(it["themes"]), 2):
        pair[(a, b)] += 1
bridges = []
for it in items:
    th = sorted(it["themes"] - {13})
    if len(th) < 2:
        continue
    s = sum(1 / math.log(2 + pair[(a, b)]) for a, b in combinations(th, 2))
    bridges.append((round(s, 3), it))
bridges.sort(key=lambda x: (-x[0], -x[1]["round"]))
seen, top_bridges = set(), []
for s, it in bridges:
    key = tuple(sorted(it["themes"] - {13}))
    if key in seen:
        continue
    seen.add(key)
    top_bridges.append({"id": it["id"], "round": it["round"], "themes": sorted(it["themes"]), "score": s, "text": noodds(it["text"])[:300]})
    if len(top_bridges) >= 15:
        break

# 2. shared inputs
kw_themes = defaultdict(set)
kw_ids = defaultdict(list)
for it in items:
    for k in it["kw"]:
        for t in it["themes"]:
            kw_themes[k].add(t)
        kw_ids[k].append(it["id"])
shared = sorted(((k, v) for k, v in kw_themes.items() if len(v - {13}) >= 3 and k not in GENERIC), key=lambda kv: (-len(kv[1]), -len(kw_ids[kv[0]])))[:15]
shared_out = [{"keyword": k, "themes": sorted(v), "records": len(kw_ids[k]), "ids": sorted(set(kw_ids[k]), key=lambda x: x)[-6:]} for k, v in shared]

# 3. quiet but real, loud but empty
END = datetime.fromisoformat(FREEZE) + timedelta(days=1)
hl = Counter()
nrows = 0
for f in sorted(DIR.glob("*.csv")):
    if f.stem == "calendar":
        continue
    for r in csv.DictReader(f.open(encoding="utf-8")):
        try:
            t = datetime.fromisoformat(r["Posted (MYT)"]) - timedelta(hours=8)
        except (ValueError, KeyError):
            continue
        if t >= END:
            continue
        nrows += 1
        hl.update({m.group(1).lower() for m in ALL.finditer(r.get("Post text", "") or "")})
recent = [it for it in items if it["round"] >= 30]
rec = Counter(k for it in recent for k in it["kw"])
nrec = max(len(recent), 1)
qr, le = [], []
for k in set(rec) | set(hl):
    if k in GENERIC:
        continue
    rs, hs = rec[k] / nrec, hl[k] / max(nrows, 1)
    if rec[k] >= 6 and hl[k] <= 0.15 * rec[k] * nrows / nrec:
        qr.append({"keyword": k, "records": rec[k], "headlines": hl[k], "ratio": round(rs / max(hs, 1e-6), 1),
                   "ids": sorted({it["id"] for it in recent if k in it["kw"]})[-6:]})
    if hl[k] >= 60 and rec[k] <= 2:
        le.append({"keyword": k, "records": rec[k], "headlines": hl[k]})
qr.sort(key=lambda x: (-x["records"], x["keyword"]))
le.sort(key=lambda x: (-x["headlines"], x["keyword"]))
res = {"round": N, "freeze": FREEZE, "records_read": len(items), "headline_rows": nrows,
       "note": "Leads, not findings. Built from the Desk's records. The X headline timeline is counted only (R-NARRATIVE-BASELINE).",
       "bridges": top_bridges, "shared_inputs": shared_out, "quiet_but_real": qr[:12], "loud_but_empty": le[:12]}
(root / f"round{N}" / f"DOTS_R{N}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
name = {t["t"]: t["name"] for t in T}
md = [f"# Dot-finder, Round {N} (frozen {FREEZE})\n",
      f"Leads, not findings. {len(items)} Desk records from Rounds 20 to {N - 1}, and {nrows} headline rows counted (never read as evidence).\n",
      "## 1. Bridges: records that join themes that rarely meet\n"]
for b in top_bridges:
    md.append(f"- {b['id']} (Round {b['round']}, themes {', '.join(str(x) for x in b['themes'])}): {b['text']}")
md.append("\n## 2. Shared inputs: one shock, three or more themes\n")
for s in shared_out:
    md.append(f"- {s['keyword']}: themes {', '.join(str(x) for x in s['themes'])}, in {s['records']} records (latest {', '.join(s['ids'])})")
md.append("\n## 3. Quiet but real: the records move, the headlines stay flat\n")
for q in qr[:12]:
    md.append(f"- {q['keyword']}: {q['records']} records in Rounds 30 to {N - 1}, {q['headlines']} headline rows (latest {', '.join(q['ids'])})")
md.append("\n## 4. Loud but empty: the headlines shout, the records stay still\n")
for q in le[:12]:
    md.append(f"- {q['keyword']}: {q['headlines']} headline rows, {q['records']} records in Rounds 30 to {N - 1}")
(root / f"round{N}" / f"DOTS_R{N}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(f"dots: {len(top_bridges)} bridges, {len(shared_out)} shared inputs, {len(qr[:12])} quiet but real, {len(le[:12])} loud but empty")
