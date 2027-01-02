#!/usr/bin/env python3
"""Build the quarter log: what came in and what went out, quarter by quarter.

Usage: python3 -I tools/build_quarters.py <research_root>

Reads (nothing is written by hand):
- PLAN.md log headings "### <title> (YYYY-MM-DD ...)" after section "## 9" or the first "### Round 0"
  -> outputs (rounds, plan upgrades, rule changes, carry-overs)
- vault/requests/index.json -> inputs (the owner's requests, titles only, never the verbatim text)
- round*/prereg.json -> predictions scored in the quarter (Brier) and predictions due next quarter
- round3/scen.json -> scenario odds now, and earlier odds from its "history" list
Writes quarters.json at the root. tools/build_site.py injects it into the site (QUARTERS_DATA).
A new log entry, request or score lands in its quarter on the next build. Nothing else to do.
"""
import json, re, sys, datetime
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")


def qkey(d):
    y, m = int(d[:4]), int(d[5:7])
    return f"{y}-Q{(m - 1) // 3 + 1}"


def qlabel(k):
    y, q = k.split("-Q")
    months = ["January to March", "April to June", "July to September", "October to December"][int(q) - 1]
    return f"{y} Q{q}", f"{months} {y}"


def next_q(k):
    y, q = int(k[:4]), int(k[-1])
    return f"{y + (q == 4)}-Q{1 if q == 4 else q + 1}"


def first_sentence(t, n=260):
    t = re.sub(r"`|\*\*", "", t).strip()
    m = re.match(r"(.+?\.)(\s|$)", t)
    s = m.group(1) if m else t
    return s if len(s) <= n else s[: n - 3].rsplit(" ", 1)[0] + "..."


notes_f = root / "vault/quarter_notes.json"
notes = json.loads(notes_f.read_text(encoding="utf-8")) if notes_f.exists() else {}
HOSTS = {2, 3, 4, 5, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36}  # rounds with a block on the Desk page (r<N>host)

# ---------- outputs from the PLAN log
plan = (root / "PLAN.md").read_text(encoding="utf-8")
start = plan.find("### Round 0 (")
log = plan[start:] if start >= 0 else ""
outs = []
for m in re.finditer(r"^### (.+?) \((\d{4}-\d{2}-\d{2})(?: to (\d{4}-\d{2}-\d{2}))?\)([^\n]*)\n(.*?)(?=^### |^## |\Z)", log, re.S | re.M):
    name, d1, d2, tail, body = m.group(1), m.group(2), m.group(3), m.group(4).strip(" :"), m.group(5)
    title = (name + (": " + tail if tail else "")).strip()
    kind = "Round" if name.startswith("Round") else "Rule change" if "Level 1" in name or "upgrade" in name.lower() or name.startswith("Version") else "Update"
    area = "Rulebook" if re.search(r"\bL\d\.\d|Rulebook|Level [234]\b|chapter", title) and "Landscape" not in tail else "Desk" if "Desk" in tail else "Landscape" if "Landscape" in tail else "Rulebook" if ("Fundamentals" in tail or "Rulebook" in tail or "Level 3" in tail or "chapter" in tail.lower()) else ""
    if not area:
        area = "Desk" if kind == "Round" else "Plan"
    fm = re.search(r"^(?:Summary|Findings on the page): (.+)$", body, re.M)
    note = next((v for kk, v in notes.items() if not kk.startswith("_") and title.startswith(kk)), None)
    summary = note or (first_sentence(fm.group(1)) if fm else first_sentence(body.strip().split("\n")[0]) if body.strip() else "")
    summary = re.sub(r" ?\((?:Round \d+[^)]*|verbatim[^)]*|Case \d[^)]*|REQ-\d+[^)]*)\)", "", summary).strip()
    summary = summary[:1].upper() + summary[1:]
    rn = re.match(r"Round (\d+)", name)
    rno = int(rn.group(1)) if rn else None
    link = f"#r{rno}host" if rno in HOSTS else "#desk" if area == "Desk" else "#rulebook" if area == "Rulebook" else "#landscape" if area == "Landscape" else "#plan"
    outs.append({"date": d1, "end": d2 or d1, "kind": kind, "area": area, "title": re.sub(r"\s*\((Intelligence tab|Standard tier)[^)]*\)\s*$", "", title),
                 "summary": summary, "round": rno, "link": link})

# ---------- inputs from the request index (titles only)
reqs = json.loads((root / "vault/requests/index.json").read_text(encoding="utf-8"))
ins = [{"date": r["date"], "id": r["id"], "title": r["title"], "status": r.get("status", ""), "landed": r.get("landed", "")} for r in reqs]

# ---------- predictions
preds = []
for f in sorted(root.glob("round*/prereg.json")):
    for it in json.loads(f.read_text(encoding="utf-8")) or []:
        preds.append(it)


def brier(items):
    s = [((it["desk"] / 100) - it["outcome"]) ** 2 for it in items]
    return round(sum(s) / len(s), 3) if s else None


scen = json.loads((root / "round3/scen.json").read_text(encoding="utf-8"))

# ---------- quarters from the first activity to the quarter after the last one
dates = [o["date"] for o in outs] + [i["date"] for i in ins]
first, last = qkey(min(dates)), qkey(max(dates))
keys, k = [], first
while True:
    keys.append(k)
    if k == last:
        break
    k = next_q(k)
keys.append(next_q(last))  # the coming quarter, for what is due

Q = []
for k in keys:
    lab, span = qlabel(k)
    o = [x for x in outs if qkey(x["date"]) == k]
    i = [x for x in ins if qkey(x["date"]) == k]
    # a prediction scored early (before its date) counts in the quarter it was scored (scored_on, or today if missing)
    today = datetime.date.today().isoformat()
    scored = [p for p in preds if p.get("outcome") is not None and p.get("date") and qkey(min(p["date"][:10], (p.get("scored_on") or today)[:10])) == k]
    due = [p for p in preds if p.get("outcome") is None and p.get("status") != "void" and p.get("date") and qkey(p["date"][:10]) == next_q(k)]
    due_here = [p for p in preds if p.get("outcome") is None and p.get("status") != "void" and p.get("date") and qkey(p["date"][:10]) == k]
    Q.append({
        "key": k, "label": lab, "span": span, "coming": k == keys[-1],
        "inputs": sorted(i, key=lambda x: x["date"]),
        "outputs": sorted(o, key=lambda x: (x["date"], x["round"] or 0)),
        "rounds": sorted({x["round"] for x in o if x["round"] is not None}),
        "scored": {"n": len(scored), "brier": brier(scored), "yes": sum(1 for p in scored if p["outcome"] == 1)},
        "open_in_quarter": [{"id": p["id"], "date": p["date"], "desk": p["desk"], "event": p["event"]} for p in sorted(due_here, key=lambda p: p["date"])],
        "due_next": len(due),
    })

out = {"built_from": "PLAN.md log, vault/requests/index.json, round*/prereg.json, round3/scen.json",
       "odds_now": {h: scen[h] for h in ("H0", "H1", "H2")},
       "odds_history": scen.get("history", []),
       "brier_all": brier([p for p in preds if p.get("outcome") is not None]),
       "scored_all": sum(1 for p in preds if p.get("outcome") is not None),
       "quarters": Q}
(root / "quarters.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("quarters:", ", ".join(f"{q['label']} ({len(q['inputs'])} in, {len(q['outputs'])} out, {q['scored']['n']} scored, {len(q['open_in_quarter'])} open)" for q in Q))
