#!/usr/bin/env python3
"""The map from theories and tested methods to the data to dig (REQ-032, plan version 7.0 Phase 7).

The owner asked that the math and theory side of the Desk tell the digging side which thesis to
test, which data points to find and which search words to use, so that predictions get scored.
engine/faultlines/DIGMAP.json holds that map:
  - theories (TD-01 and up): the idea, its basis (method cards MM-xxx, lenses L1 to L5, cases),
    how far it is tested, the thesis it lets the Desk write, the pattern in the data that would
    show it, the data points, the search keys, and the kind of dated prediction it makes
  - lines (FL-01 and up): the thesis, the theories that apply, the dig list (each item has, need,
    browse or blocked) and the predictions, each tagged in prereg.json with the theories behind it

Usage, from the MonetaryFutures folder:
  python3 -I tools/dig_map.py check   the map is complete, ids exist, tags match prereg.json, house style
  python3 -I tools/dig_map.py page    write engine/faultlines/DIGMAP.md, the readable map
  python3 -I tools/dig_map.py todo    the dig items not yet on record (need, browse, blocked)
  python3 -I tools/dig_map.py score   Brier score by theory, from scored predictions that carry tags

Information, not instruction.
"""
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAP = ROOT / "engine/faultlines/DIGMAP.json"
PAGE = ROOT / "engine/faultlines/DIGMAP.md"
STATUSES = ("have", "need", "browse", "blocked")
SPECIAL = {"CASE_2008": "the 2008 case file (engine/CASE_2008.md)", "CASE_2022_GILTS": "the UK gilt case of 2022, described in the methods scorecard",
           "S4": "the Desk's scenario S4, a disorderly reset"}
LENSES = {f"L{i}" for i in range(1, 6)}
THEORY_FIELDS = ("id", "name", "idea", "basis", "tested", "thesis_form", "signature", "data", "keys", "yields")
STYLE_BAD = re.compile(r"[\u2013\u2014\x3b]")
PRON = re.compile(r"\b(he|she|his|her|him|hers|himself|herself)\b", re.I)
AI_NAMES = re.compile(r"\b(GPT|ChatGPT|Claude|Gemini|Llama|LLaMA|Mistral|Mixtral|Grok|DeepSeek|Qwen|Sonnet|Opus|Haiku|Copilot|Bard|PaLM)\b")


def load_map():
    return json.loads(MAP.read_text(encoding="utf-8"))


def predictions():
    out = {}
    for f in sorted(ROOT.glob("round*/prereg.json")):
        for p in json.loads(f.read_text(encoding="utf-8")):
            out[p["id"]] = p
    return out


def method_ids():
    ids = {p.stem.replace("M-", "MM-") for p in (ROOT / "engine/methods").glob("M-*.md")}
    mm = ROOT / "engine/mathmap/items.jsonl"
    if mm.exists():
        ids |= {json.loads(l)["id"] for l in mm.read_text(encoding="utf-8").splitlines() if l.strip()}
    return ids


def expert_names():
    """The private expert map's names, through the Fault Line checker, so both tools test the same list."""
    spec = importlib.util.spec_from_file_location("check_faultlines", ROOT / "tools/check_faultlines.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.expert_names(ROOT)


def strings(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)
    elif isinstance(o, str):
        yield o


def cmd_check():
    d = load_map()
    errs, warns = [], []
    mids = method_ids()
    tids = []
    for t in d.get("theories", []):
        miss = [k for k in THEORY_FIELDS if k not in t]
        if miss:
            errs.append(f"{t.get('id', '?')}: missing {', '.join(miss)}")
            continue
        if not re.match(r"^TD-\d\d$", t["id"]) or t["id"] in tids:
            errs.append(f"{t['id']}: id must be TD-nn and unique")
        tids.append(t["id"])
        for b in t["basis"]:
            if not (b in mids or b in LENSES or b in SPECIAL):
                errs.append(f"{t['id']}: basis {b} is not a method card, a math map item, a lens or a named case")
        if not t["data"]:
            errs.append(f"{t['id']}: names no data to dig")
        if t["id"] != "TD-13" and not any(re.search(r'site:|filetype:|intitle:|"[^"]{3,}"', k) for k in t["keys"]):
            warns.append(f"{t['id']}: no search key with an operator")
    tset = set(tids)
    for s in d.get("scoring", []):
        if s.get("id") not in mids:
            errs.append(f"scoring tool {s.get('id')} is not a method card or a math map item")
    P = predictions()
    seen_dig = set()
    for lid, ln in d.get("lines", {}).items():
        for k in ("thesis", "methods", "dig", "predictions"):
            if k not in ln or not ln[k]:
                errs.append(f"{lid}: {k} missing or empty")
        for m in ln.get("methods", []):
            if m not in tset:
                errs.append(f"{lid}: method {m} is not a theory of the map")
        for it in ln.get("dig", []):
            if not re.match(r"^D-\d\d-\d\d$", str(it.get("id"))) or it["id"] in seen_dig:
                errs.append(f"{lid}: dig item id {it.get('id')} must be D-nn-nn and unique")
            seen_dig.add(it.get("id"))
            if it.get("status") not in STATUSES:
                errs.append(f"{it.get('id')}: status must be one of {', '.join(STATUSES)}")
            for m in it.get("for", []):
                if m not in tset:
                    errs.append(f"{it.get('id')}: for {m} is not a theory of the map")
        for pid in ln.get("predictions", []):
            p = P.get(pid)
            if p is None:
                warns.append(f"{lid}: {pid} is not registered yet")
                continue
            if p.get("line") and p["line"] != lid:
                errs.append(f"{pid}: prereg.json gives line {p['line']}, the map gives {lid}")
            if not p.get("methods"):
                errs.append(f"{pid}: registered without method tags")
    for pid, p in P.items():
        for m in p.get("methods") or []:
            if m not in tset:
                errs.append(f"{pid}: method tag {m} is not a theory of the map")
    text = "\n".join(strings(d))
    for name in sorted(expert_names()):
        if re.search(r"\b" + re.escape(name) + r"\b", text):
            errs.append(f"a name from the private expert map appears in the map ({name[:2]}...), D-FL-02")
    for label, rx in (("dash or semicolon", STYLE_BAD), ("gendered pronoun", PRON), ("AI model name", AI_NAMES)):
        for m in rx.finditer(text):
            errs.append(f"{label}: {text[max(0, m.start() - 40):m.end() + 40]!r}")
    if "Information, not instruction" not in d.get("notes", ""):
        errs.append("notes must end with the disclaimer")
    nd = sum(len(ln.get("dig", [])) for ln in d.get("lines", {}).values())
    tagged = sum(1 for p in P.values() if p.get("methods"))
    print(f"{MAP.relative_to(ROOT)}: {len(tids)} theories, {len(d.get('lines', {}))} lines, {nd} dig items, {tagged} registered predictions with method tags")
    for w in warns:
        print("note:", w)
    for e in errs:
        print("FAIL:", e)
    print("OK" if not errs else f"{len(errs)} problems")
    return 1 if errs else 0


def cell(s):
    return str(s).replace("|", "/").replace("\n", " ")


def cmd_page():
    d = load_map()
    P = predictions()
    out = ["# The dig map: from theories and tested methods to the data to collect", "",
           f"Made {d['made']} for {d['request']} (plan version 7.0, Phase 7). Written by `tools/dig_map.py page` from `engine/faultlines/DIGMAP.json`. Do not edit by hand.", "",
           d["what_this_is"], "", "## How to use it on any new line", "",
           "1. Write the crack in plain words and pick the theories below whose idea fits it.",
           "2. Each theory names the data points to dig and the search keys. Collect them, or put them on the Desk browse list when the Desk's tools cannot reach them.",
           "3. Each theory names the kind of dated prediction it makes. Register those predictions with the theory ids in their `methods` field.",
           "4. When the predictions resolve, `python3 -I tools/dig_map.py score` shows which theories earned their place.", "",
           "## Theories", ""]
    for t in d["theories"]:
        out += [f"### {t['id']} {t['name']}", "", t["idea"], "",
                f"- Basis: {', '.join(SPECIAL.get(b, b) for b in t['basis'])}. Tested: {t['tested']}.",
                f"- Thesis it lets the Desk write: {t['thesis_form']}",
                f"- Pattern in the data: {t['signature']}",
                f"- Data to dig: {'. '.join(t['data'])}."]
        if t["keys"]:
            out += ["- Search keys: " + ", ".join(f"`{k}`" for k in t["keys"])]
        out += [f"- Predictions it makes: {t['yields']}", ""]
    out += ["## Scoring and combining", "", "| id | use | status |", "|---|---|---|"]
    out += [f"| {s['id']} | {cell(s['use'])} | {s['status']} |" for s in d["scoring"]]
    out += ["", "## The seven lines", ""]
    for lid, ln in d["lines"].items():
        out += [f"### {lid}", "", f"Thesis: {ln['thesis']}", "", f"Theories: {', '.join(ln['methods'])}", "",
                "| dig item | what | where | status | theories | note |", "|---|---|---|---|---|---|"]
        out += [f"| {i['id']} | {cell(i['what'])} | {cell(i['where'])} | {i['status']} | {', '.join(i['for'])} | {cell(i.get('note', ''))} |" for i in ln["dig"]]
        out += ["", "| prediction | due | theories | event |", "|---|---|---|---|"]
        for pid in ln["predictions"]:
            p = P.get(pid, {})
            out += [f"| {pid} | {p.get('date', 'not registered')} | {', '.join(p.get('methods') or [])} | {cell(p.get('event', ''))} |"]
        out += [""]
    out += [d["notes"], ""]
    PAGE.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {PAGE.relative_to(ROOT)}")
    return 0


def cmd_todo():
    d = load_map()
    rows = [(lid, i) for lid, ln in d["lines"].items() for i in ln["dig"] if i["status"] != "have"]
    print("| line | dig item | what | where | status | note |")
    print("|---|---|---|---|---|---|")
    for lid, i in rows:
        print(f"| {lid} | {i['id']} | {cell(i['what'])} | {cell(i['where'])} | {i['status']} | {cell(i.get('note', ''))} |")
    print(f"{len(rows)} items not yet on record")
    return 0


def cmd_score():
    d = load_map()
    names = {t["id"]: t["name"] for t in d["theories"]}
    by = {}
    for p in predictions().values():
        if p.get("outcome") is None or not p.get("methods") or not isinstance(p.get("desk"), (int, float)):
            continue
        b = (p["desk"] / 100 - p["outcome"]) ** 2
        for m in p["methods"]:
            by.setdefault(m, []).append(b)
    print("| theory | name | scored | mean Brier |")
    print("|---|---|---|---|")
    for m in sorted(names):
        s = by.get(m, [])
        print(f"| {m} | {names[m]} | {len(s)} | {sum(s) / len(s):.3f} |" if s else f"| {m} | {names[m]} | 0 | none yet |")
    print("A lower Brier score is better. 0.25 is what a constant 50 percent earns. Read with care until a theory has 30 scored predictions.")
    return 0


if __name__ == "__main__":
    cmds = {"check": cmd_check, "page": cmd_page, "todo": cmd_todo, "score": cmd_score}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    sys.exit(cmds[sys.argv[1]]())
