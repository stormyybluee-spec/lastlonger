#!/usr/bin/env python3
"""Check a creative seat file (PLAN 8.9.3, version 6.1, REQ-025, in force since REQ-026).

Usage: python3 -I tools/check_creative.py <file> [--root <repo root>]

The file is a JSON list of items, or an object with an "items" list. Checks:
- every field present and of the right type, ids unique, values from the allowed lists
- operator from the decks in engine/ROLES.md (O1 to O14, L1 to L5)
- text at most 60 words, house style (no long dashes, no semicolons, no gendered
  pronouns outside quotation marks, no AI model names)
- variety: no two items share operator and target, no near repeats inside the file
  (FAIL) or against earlier creative files (WARN)
- pass C1 quotas: at most 30 items, every operator family, at least one lens,
  at least 3 provocations
- a tested item that needs a source carries a link in its result
Exit 1 when any FAIL is found.
"""
import glob
import json
import re
import sys
from pathlib import Path

FIELDS = {"id": str, "pass": str, "kind": str, "operator": str, "target": str, "text": str,
          "po": bool, "if_true": str, "test": str, "needs_source": bool, "value": str,
          "status": str, "result": str}
PASSES = {"C1", "C2"}
KINDS = {"question", "reframe", "alternative", "lead", "challenge"}
STATUS = {"open", "tested-found", "tested-not-found", "upheld", "rebutted", "parked"}
FAMILY = {**{f"O{i}": "contradiction" for i in (1, 2, 3)}, **{f"O{i}": "resource" for i in (4, 5)},
          **{f"O{i}": "reversal" for i in (6, 7, 8)}, **{f"O{i}": "structure" for i in (9, 10, 11)},
          **{f"O{i}": "outside" for i in (12, 13, 14)}, **{f"L{i}": "lens" for i in range(1, 6)}}
STOP = set("""that this with from have will what when which their there they them then than into about
would could should other only also more most some such these those were been being does done each
over under after before while where because through between against within without whose very just
much many make makes made like same need needs""".split())
MODEL_NAMES = re.compile(r"\b(GPT|ChatGPT|Claude|Gemini|Llama|Grok|DeepSeek|Qwen|Mistral|Kimi)\b")


def words(t):
    return {w for w in re.findall(r"[a-z]{4,}", t.lower()) if w not in STOP}


def overlap(a, b):
    a, b = words(a), words(b)
    return len(a & b) / len(a | b) if a and b else 0.0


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
    m = MODEL_NAMES.search(t)
    if m:
        bad.append(f"AI model name '{m.group(0)}' (D-32-01)")
    return bad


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
    items = data.get("items") if isinstance(data, dict) else data
    if not isinstance(items, list) or not items:
        print("FAIL the file holds no list of items")
        return 1
    ids = set()
    for n, it in enumerate(items, 1):
        where = f"item {n} ({it.get('id', 'no id')})" if isinstance(it, dict) else f"item {n}"
        if not isinstance(it, dict):
            fails.append(f"{where}: not an object")
            continue
        for k, typ in FIELDS.items():
            if k not in it:
                fails.append(f"{where}: missing field '{k}'")
            elif not isinstance(it[k], typ):
                fails.append(f"{where}: field '{k}' should be {typ.__name__}")
        if not all(isinstance(it.get(k), FIELDS[k]) for k in FIELDS):
            continue
        if not re.fullmatch(r"CR-[A-Z0-9]+-\d{2,3}", it["id"]):
            fails.append(f"{where}: id should look like CR-35-01 or CR-P1-01")
        if it["id"] in ids:
            fails.append(f"{where}: id used twice")
        ids.add(it["id"])
        if it["pass"] not in PASSES:
            fails.append(f"{where}: pass '{it['pass']}' not C1 or C2")
        if it["kind"] not in KINDS:
            fails.append(f"{where}: kind '{it['kind']}' not one of {sorted(KINDS)}")
        if it["status"] not in STATUS:
            fails.append(f"{where}: status '{it['status']}' not one of {sorted(STATUS)}")
        if it["operator"] not in FAMILY:
            fails.append(f"{where}: operator '{it['operator']}' not in the decks (O1 to O14, L1 to L5)")
        if len(it["text"].split()) > 60:
            fails.append(f"{where}: text has {len(it['text'].split())} words, the limit is 60")
        for k in ("text", "if_true", "test", "value", "target"):
            if not it[k].strip():
                fails.append(f"{where}: field '{k}' is empty")
        for k in FIELDS:
            if isinstance(it.get(k), str):
                for b in style(it[k]):
                    fails.append(f"{where}: {b} in '{k}'")
        if it["operator"] == "O7" and not it["po"]:
            fails.append(f"{where}: a provocation (O7) must carry \"po\": true")
        tested = it["status"] in ("tested-found", "tested-not-found", "upheld", "rebutted")
        if tested and it["needs_source"] and not re.search(r"https?://", it["result"]):
            fails.append(f"{where}: tested and needs a source, but the result has no link")
        if it["status"] == "parked" and not it["result"].strip():
            fails.append(f"{where}: parked without a reason in 'result'")

    good = [it for it in items if isinstance(it, dict) and all(isinstance(it.get(k), FIELDS[k]) for k in FIELDS)]
    pairs = {}
    for it in good:
        key = (it["operator"], it["target"].strip().lower())
        if key in pairs:
            fails.append(f"{it['id']}: same operator and target as {pairs[key]}")
        pairs[key] = it["id"]
    for i, a in enumerate(good):
        for b in good[i + 1:]:
            s = overlap(a["text"], b["text"])
            if s >= 0.6:
                fails.append(f"{a['id']} and {b['id']}: near repeat (word overlap {s:.2f})")
            elif s >= 0.45:
                warns.append(f"{a['id']} and {b['id']}: similar (word overlap {s:.2f})")
    earlier = []
    for f in sorted(set(glob.glob(str(root / "round*" / "CREATIVE_*.json")) +
                        glob.glob(str(root / "engine" / "pilots" / "*" / "CREATIVE_*.json")))):
        if Path(f).resolve() == path.resolve():
            continue
        try:
            d = json.loads(Path(f).read_text(encoding="utf-8"))
            earlier += [(Path(f).name, x) for x in (d.get("items") if isinstance(d, dict) else d) if isinstance(x, dict)]
        except Exception:
            warns.append(f"could not read earlier creative file {f}")
    for it in good:
        for name, old in earlier:
            s = overlap(it["text"], old.get("text", ""))
            if s >= 0.6:
                warns.append(f"{it['id']}: repeats {old.get('id')} in {name} (word overlap {s:.2f})")

    c1 = [it for it in good if it["pass"] == "C1"]
    if c1:
        if len(c1) > 30:
            fails.append(f"pass C1 has {len(c1)} items, the limit is 30")
        fams = {FAMILY.get(it["operator"]) for it in c1}
        for fam in ("contradiction", "resource", "reversal", "structure", "outside", "lens"):
            if fam not in fams:
                fails.append(f"pass C1 uses no operator from the {fam} family")
        npo = sum(1 for it in c1 if it["po"])
        if npo < 3:
            fails.append(f"pass C1 has {npo} provocations, at least 3 are needed")
    c2 = [it for it in good if it["pass"] == "C2"]
    if c2 and not any(it["kind"] == "challenge" for it in c2):
        warns.append("pass C2 has no item of kind 'challenge'")

    for w in warns:
        print("WARN", w)
    for f in fails:
        print("FAIL", f)
    kinds = {k: sum(1 for it in good if it["kind"] == k) for k in sorted(KINDS)}
    print(f"{path.name}: {len(items)} items ({len(c1)} in C1, {len(c2)} in C2), kinds {kinds}, "
          f"{sum(1 for it in good if it['po'])} provocations, {len(fails)} FAIL, {len(warns)} WARN")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
