#!/usr/bin/env python3
"""Check blind estimate files and the belief registry (PLAN 8.9.2, version 6.1, REQ-025, in force since REQ-026).

Usage:
  python3 -I tools/check_beliefs.py <blind file> --blind [--root <repo root>]
  python3 -I tools/check_beliefs.py vault/beliefs.json [--root <repo root>]

A blind file is {"made": "YYYY-MM-DD", "by": "...", "items": [...]}. Each item has
id, p (whole number 1 to 99), comparison_class, base_rate, distribution (null or an
object with central, spread, threshold, chance and method), adjustments (list of
{why, factor}), failure_paths (list of {path, chance}, needed when p is 75 or more
or 25 or less), against, moves_it (list of {what, when}), sources (links) and exposure.

The belief registry (vault/beliefs.json) is {"version": 1, "items": {id: {"blind": [...],
"updates": [...], "state": {...}}}}. Registered predictions are never edited: a later
number is a dated row here (R-BELIEF-RECORD).

The checker never prints the Desk's own numbers, so a blind estimator can run it.
Exit 1 when any FAIL is found.
"""
import glob
import json
import re
import sys
from datetime import date
from pathlib import Path

THRESHOLD = re.compile(r"\b(at least|or more|or less|below|above|higher than|lower than|stronger than|"
                       r"weaker than|settles?|reaches|exceeds?|under|over)\b", re.I)


def style(t):
    bad = []
    if re.search("[\u2013\u2014]", t):
        bad.append("long dash")
    if ";" in t:
        bad.append("semicolon")
    own = re.sub(r'"[^"]*"|\u201c[^\u201d]*\u201d', " ", t)
    m = re.search(r"\b(he|she|his|her|hers|him|himself|herself)\b", own, re.I)
    if m:
        bad.append(f"gendered pronoun '{m.group(0)}'")
    return bad


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)


def is_date(s):
    try:
        date.fromisoformat(s)
        return True
    except Exception:
        return False


def prereg(root):
    out = {}
    for f in sorted(glob.glob(str(root / "round*" / "prereg.json"))):
        for p in json.loads(Path(f).read_text(encoding="utf-8")):
            out[p["id"]] = p
    return out


def whole(p):
    return isinstance(p, int) and not isinstance(p, bool) and 1 <= p <= 99


def check_blind(data, preds, fails, warns):
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        fails.append("a blind file is an object with 'made', 'by' and an 'items' list")
        return
    if not is_date(str(data.get("made", ""))):
        fails.append("'made' should be a date like 2026-12-25")
    if not str(data.get("by", "")).strip():
        fails.append("'by' is empty")
    seen = set()
    for n, it in enumerate(data["items"], 1):
        w = f"item {n} ({it.get('id', 'no id') if isinstance(it, dict) else '?'})"
        if not isinstance(it, dict):
            fails.append(f"{w}: not an object")
            continue
        pid = it.get("id")
        if pid in seen:
            fails.append(f"{w}: id used twice")
        seen.add(pid)
        if pid not in preds:
            fails.append(f"{w}: no registered prediction has this id")
        elif "outcome" in preds[pid]:
            fails.append(f"{w}: this prediction is already scored")
        if not whole(it.get("p")):
            fails.append(f"{w}: p must be a whole number from 1 to 99")
        for k in ("comparison_class", "base_rate", "against", "exposure"):
            if not isinstance(it.get(k), str) or not it[k].strip():
                fails.append(f"{w}: '{k}' is missing or empty")
        if not isinstance(it.get("adjustments"), list):
            fails.append(f"{w}: 'adjustments' should be a list (it may be empty)")
        else:
            for a in it["adjustments"]:
                if not (isinstance(a, dict) and str(a.get("why", "")).strip() and isinstance(a.get("factor"), (int, float))):
                    fails.append(f"{w}: each adjustment needs 'why' and a number 'factor'")
                    break
        mv = it.get("moves_it")
        if not (isinstance(mv, list) and mv and all(isinstance(x, dict) and str(x.get("what", "")).strip() and str(x.get("when", "")).strip() for x in mv)):
            fails.append(f"{w}: 'moves_it' needs at least one {{what, when}}")
        src = it.get("sources")
        if not (isinstance(src, list) and src and all(isinstance(s, str) and re.match(r"https?://", s) for s in src)):
            fails.append(f"{w}: 'sources' needs at least one link")
        p = it.get("p")
        if whole(p) and (p >= 75 or p <= 25):
            fp = it.get("failure_paths")
            if not (isinstance(fp, list) and fp and all(isinstance(x, dict) and str(x.get("path", "")).strip() and isinstance(x.get("chance"), (int, float)) for x in fp)):
                fails.append(f"{w}: a call at 75 or more, or 25 or less, needs 'failure_paths' with a chance for each (R-EDGE-CHECK)")
        dist = it.get("distribution")
        if dist is not None:
            if not (isinstance(dist, dict) and all(k in dist for k in ("central", "spread", "threshold", "chance", "method"))):
                fails.append(f"{w}: 'distribution' needs central, spread, threshold, chance and method, or null")
        elif pid in preds and THRESHOLD.search(preds[pid]["event"]) and re.search(r"\d", preds[pid]["event"]):
            warns.append(f"{w}: looks like a threshold on a number but has no 'distribution' (R-DISTRIBUTION)")
        for s in strings(it):
            for b in style(s):
                fails.append(f"{w}: {b}")
                break


def check_registry(data, preds, fails, warns):
    if not (isinstance(data, dict) and isinstance(data.get("items"), dict)):
        fails.append("the registry is an object with 'version' and an 'items' map")
        return
    for pid, rec in data["items"].items():
        w = pid
        if pid not in preds:
            fails.append(f"{w}: no registered prediction has this id")
            continue
        for b in rec.get("blind", []):
            if not (is_date(str(b.get("date", ""))) and whole(b.get("p")) and str(b.get("by", "")).strip() and str(b.get("file", "")).strip()):
                fails.append(f"{w}: a blind row needs date, p (1 to 99), by and file")
        last = ""
        for u in rec.get("updates", []):
            d = str(u.get("date", ""))
            if not (is_date(d) and whole(u.get("p")) and str(u.get("why", "")).strip()):
                fails.append(f"{w}: an update needs date, p (1 to 99) and why")
                continue
            if d < last:
                fails.append(f"{w}: updates are not in date order")
            last = d
            if d > preds[pid]["date"]:
                fails.append(f"{w}: an update dated after the due date")
            if "outcome" in preds[pid] and d > preds[pid].get("scored_on", "9999"):
                fails.append(f"{w}: an update dated after the item was scored")
        st = rec.get("state")
        if st is not None:
            for k in ("for", "against", "open"):
                if not isinstance(st.get(k), list):
                    fails.append(f"{w}: state '{k}' should be a list")
            if st.get("next_review") and not is_date(st["next_review"]):
                fails.append(f"{w}: state next_review is not a date")
        for s in strings(rec):
            for b in style(s):
                fails.append(f"{w}: {b}")
                break


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    path = Path(args[0])
    root = Path(args[args.index("--root") + 1]) if "--root" in args else Path(__file__).resolve().parent.parent
    fails, warns = [], []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    preds = prereg(root)
    if "--blind" in args:
        check_blind(data, preds, fails, warns)
        n = len(data.get("items", [])) if isinstance(data, dict) else 0
    else:
        check_registry(data, preds, fails, warns)
        n = len(data.get("items", {})) if isinstance(data, dict) else 0
    for w in warns:
        print("WARN", w)
    for f in fails:
        print("FAIL", f)
    print(f"{path.name}: {n} items, {len(fails)} FAIL, {len(warns)} WARN")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
