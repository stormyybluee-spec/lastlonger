#!/usr/bin/env python3
"""Data audit: which critical datasets does the Desk read from the record, see second-hand, or never touch?

Usage: python3 -I tools/data_audit.py <research_root> [--out engine/scorecards/DATA_AUDIT_<date>.json]
(keep DATA_AUDIT in the output name: the scan skips those files, so a saved result never counts as a mention)

Reads engine/data_catalog.json (REQ-037, second pass REQ-038). For each dataset it scans the Desk's own files:
  work files   rounds, claims.json, landscape, vault (not graph.json, not the owner's requests), REPORT, HANDOFF
  plan files   PLAN.md and engine/ (not the catalog, the reach map or the audit itself)
  reach map    engine/reach_targets.json and vault/reach.json
Saved copies under round*/records/ are skipped (their own words and links are not the Desk's reads),
except each folder's INDEX.json, which lists the records a round actually saved.
and sorts it into:
  record       a work file cites a link on the dataset's own site (urls_rx)
  second-hand  work files name it (names_rx) but never link its own site
  plans only   only PLAN.md or engine/ name it (for example the expert prompts of REQ-036)
  never        nowhere
A name match is a keyword guess: read the files before calling a dataset covered.
Re-run once a quarter with the reach test, so the map stays true.
"""
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1])
out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else None
cat = json.loads((root / "engine/data_catalog.json").read_text(encoding="utf-8"))["datasets"]
URL = re.compile(r"https?://[^\s\)\]\}\"'<>|,]+")
SKIP = {"vault/graph.json", "engine/data_catalog.json", "engine/reach_targets.json", "vault/reach.json"}
work, plan, reach = [], [], []
for p in sorted(root.rglob("*")):
    if not p.is_file() or p.suffix not in (".md", ".json", ".jsonl", ".csv", ".txt", ".py"):
        continue
    rel = p.relative_to(root).as_posix()
    if rel.startswith(("site/", "tools/")) or "/DATA_AUDIT" in rel or rel.startswith("engine/DATA_AUDIT"):
        continue
    if rel.startswith("vault/requests/"):
        continue  # the owner's own words, not the Desk's reads
    if "/records/" in rel and not rel.endswith("INDEX.json"):
        continue  # saved copies of outside documents and market listings: their words and links are not the Desk's reads
    t = p.read_text(encoding="utf-8", errors="ignore")
    if rel in ("engine/reach_targets.json", "vault/reach.json"):
        reach.append((rel, t, URL.findall(t)))
    elif rel in SKIP:
        continue
    elif rel == "PLAN.md" or rel.startswith("engine/"):
        plan.append((rel, t, URL.findall(t)))
    else:
        work.append((rel, t, URL.findall(t)))
rows = []
for d in cat:
    nr = re.compile(d["names_rx"], re.I)
    ur = re.compile(d["urls_rx"], re.I)
    url_files = sorted({rel for rel, t, us in work if any(ur.search(u) for u in us)})
    url_hits = sum(sum(1 for u in us if ur.search(u)) for rel, t, us in work)
    name_files = sorted({rel for rel, t, us in work if nr.search(t)})
    plan_files = sorted({rel for rel, t, us in plan if nr.search(t) or any(ur.search(u) for u in us)})
    in_reach = any(any(ur.search(u) for u in us) for rel, t, us in reach)
    status = "record" if url_hits else "second-hand" if name_files else "plans only" if plan_files else "never"
    rows.append({"id": d["id"], "theme": d["theme"], "tier": d["tier"], "name": d["name"], "status": status,
                 "record_links": url_hits, "record_files": url_files[:8], "name_files": len(name_files),
                 "name_examples": name_files[:6], "plan_files": plan_files[:6], "reach_tested": in_reach,
                 "added": d.get("added", ""), "found_by": d.get("found_by", [])})
order = {"record": 0, "second-hand": 1, "plans only": 2, "never": 3}
from collections import Counter
print("status by tier")
for tier in (1, 2, 3):
    c = Counter(r["status"] for r in rows if r["tier"] == tier)
    print(f"  tier {tier}: " + ", ".join(f"{k} {c.get(k, 0)}" for k in order))
print("status by theme")
for th in sorted({r["theme"] for r in rows}):
    c = Counter(r["status"] for r in rows if r["theme"] == th)
    print(f"  {th}: " + ", ".join(f"{k} {c.get(k, 0)}" for k in order))
if any(r["added"] for r in rows):
    print("second pass (entries with an 'added' field)")
    for tier in (1, 2, 3):
        c = Counter(r["status"] for r in rows if r["tier"] == tier and r["added"])
        print(f"  tier {tier}: " + ", ".join(f"{k} {c.get(k, 0)}" for k in order))
for r in sorted(rows, key=lambda r: (r["tier"], order[r["status"]], r["id"])):
    print(f'{r["id"]:7} t{r["tier"]} {r["status"]:11} links={r["record_links"]:<4} namefiles={r["name_files"]:<4} reach={"y" if r["reach_tested"] else "-"} {r["name"][:70]}')
if out:
    out.write_text(json.dumps({"catalog": "engine/data_catalog.json", "rows": rows}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
