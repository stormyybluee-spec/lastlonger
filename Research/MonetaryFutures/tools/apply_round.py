#!/usr/bin/env python3
"""Apply a round's court output to the Vault.

Usage: python3 -I tools/apply_round.py <N> [--dry]

Reads roundN/DEBATE_RN.md and the lane files roundN/lanes/*.md.
- Section "(a)" code block: JSON decision lines -> vault/decisions.jsonl
- Section "(b)" code block: JSON re-check lines -> vault/rechecks.jsonl
- Every ```csv block with the Vault price header, in the lanes first and
  then in the debate file -> vault/prices/observations.csv. A later row
  with the same id replaces an earlier one (so the court wins).
Rows and lines already in the Vault (same id, or same text for re-checks)
are skipped, so the tool can be run twice. Blocked items stay manual.
"""
import csv, io, json, re, sys
from pathlib import Path

HEADER = "id,instrument,value,unit,venue,contract,session,kind,observed_at_utc,as_of,source_url,source_date,quoted_by,round,confirms,status,note"
KINDS = {"assessment", "claim", "close", "fix", "intraday", "monthly_avg", "retail_avg", "settle"}
STATUS = {"claim-confirmed", "claim-contradicted", "claim-unverified", "confirmed", "conflicting", "single"}


def section_block(text, tag):
    """First fenced block after a heading that contains (tag)."""
    m = re.search(r"^###[^\n]*\(" + tag + r"\)[^\n]*\n(.*?)(?=^### |\Z)", text, re.S | re.M)
    if not m:
        return []
    b = re.search(r"```[a-z]*\n(.*?)```", m.group(1), re.S)
    return [l for l in b.group(1).splitlines() if l.strip().startswith("{")] if b else []


def csv_rows(text):
    out = []
    for b in re.findall(r"```csv\n(.*?)```", text, re.S):
        lines = b.strip().splitlines()
        if not lines or lines[0].strip() != HEADER:
            continue
        out += list(csv.DictReader(io.StringIO("\n".join(lines))))
    return out


def main():
    n = sys.argv[1]
    dry = "--dry" in sys.argv
    root = Path(".")
    rd = root / f"round{n}"
    debate = (rd / f"DEBATE_R{n}.md").read_text()
    lanes = sorted((rd / "lanes").glob("*.md")) if (rd / "lanes").exists() else []

    # decisions
    dpath = root / "vault/decisions.jsonl"
    have = {json.loads(l)["id"] for l in dpath.read_text().splitlines() if l.strip()}
    new_d = [json.loads(l) for l in section_block(debate, "a")]
    add_d = [d for d in new_d if d["id"] not in have]
    # Inputs that are not Vault nodes (review ids, lane sections) move into the "why" text.
    gpath = root / "vault/graph.json"
    if gpath.exists():
        ids = {x["id"] for x in json.loads(gpath.read_text())["nodes"]} | have | {d["id"] for d in new_d}
        for d in add_d:
            bad_in = [x for x in d.get("inputs", []) if x not in ids]
            if bad_in:
                d["inputs"] = [x for x in d["inputs"] if x in ids]
                d["why"] = d["why"].rstrip(".") + ". Also read: " + ", ".join(bad_in) + " (round files, not Vault nodes)"

    # rechecks
    rpath = root / "vault/rechecks.jsonl"
    rtext = rpath.read_text()
    new_r = [json.loads(l) for l in section_block(debate, "b")]
    add_r = [r for r in new_r if json.dumps(r, ensure_ascii=False) not in rtext]

    # prices
    ppath = root / "vault/prices/observations.csv"
    old = list(csv.DictReader(io.StringIO(ppath.read_text())))
    have_p = {r["id"] for r in old}
    rows = {}
    for f in lanes:
        for r in csv_rows(f.read_text()):
            rows[r["id"]] = r
    for r in csv_rows(debate):
        rows[r["id"]] = r
    add_p = [r for r in rows.values() if r["id"] not in have_p]
    bad = [r["id"] for r in add_p if r["status"] not in STATUS or r["kind"] not in KINDS]

    print(f"round {n}: decisions +{len(add_d)} of {len(new_d)}, rechecks +{len(add_r)} of {len(new_r)}, prices +{len(add_p)} of {len(rows)}, bad status or kind {bad}")
    if dry or bad:
        return 1 if bad else 0
    with dpath.open("a") as fh:
        for d in add_d:
            fh.write(json.dumps(d, ensure_ascii=False) + "\n")
    with rpath.open("a") as fh:
        for r in add_r:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    if add_p:
        with ppath.open("a", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=HEADER.split(","))
            for r in add_p:
                w.writerow({k: (r.get(k) or "") for k in HEADER.split(",")})
    return 0


if __name__ == "__main__":
    sys.exit(main())
