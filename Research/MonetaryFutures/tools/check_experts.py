#!/usr/bin/env python3
"""Check the Desk's expert map and write its tables (plan version 7.0, Phase 2).

The expert map is private. It lives in the Vault (vault/experts.jsonl) and no builder copies it to
the site or the AI pack (the owner's choice of 27 December 2026, decision D-FL-02). Do not add it
to tools/build_ai_pack.py or to the Vault graph.

Usage:
  python3 -I tools/check_experts.py .                 check only
  python3 -I tools/check_experts.py . --render        check, then rewrite the tables in engine/EXPERTS.md
  python3 -I tools/check_experts.py . --texts DIR     also check every quote against the text copies in DIR
                                                      (files named <src>.txt, kept outside the repository)

Checks:
- the entry rule: a method, and for tiers A and B the evidence, the failures, what to borrow and a key work
- tiers and their caps (A 30, B 100, C 170, total 300) and the reading each tier needs
- fields F1 to F6
- every source id is in engine/experts/records/INDEX.json and was fetched (HTTP 200)
- early callers have dated calls with an outcome, the dissent radar has a dated source, self-taught has a source
- house style: no em-dash, en-dash, semicolon, gendered pronoun or AI model name, no Riemann hypothesis claim (D-32-02)
"""
import json, pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".").resolve()
args = sys.argv[2:] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else sys.argv[1:]
RENDER = "--render" in args
TEXTS = pathlib.Path(args[args.index("--texts") + 1]) if "--texts" in args else None
CAPS = {"A": 30, "B": 100, "C": 170}
TOTAL_CAP = 300
FIELDS = {"F1": "Forecasting science and judgment", "F2": "Crowds, prediction markets and hidden knowledge",
          "F3": "Crisis and bubble research and financial history", "F4": "Quantitative finance and risk",
          "F5": "Complexity and statistical physics", "F6": "Machine and AI forecasting"}
OUTCOMES = ("hit", "miss", "false alarm", "early", "partly", "open")
AI = re.compile(r"\b(GPT|ChatGPT|Claude|Gemini|Llama|LLaMA|Mistral|Mixtral|Grok|DeepSeek|Qwen|o1|o3|o4|Sonnet|Opus|Haiku|Copilot|Bard|PaLM|Gopher|Chinchilla|GraphCast|TimeGPT|TimesFM|Chronos|Moirai|Lag-Llama)\b")
PRON = re.compile(r"\b(he|she|his|her|him|hers|himself|herself)\b", re.I)

errs, warns = [], []


def base(s):
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u00ad", ""), ("\u00a0", " "),
                 ("\ufb01", "fi"), ("\ufb02", "fl"), ("\ufb00", "ff"), ("\ufb03", "ffi"), ("\ufb04", "ffl")):
        s = s.replace(a, b)
    # web pages put a space before a comma or after a bracket where a link ends or starts
    s = re.sub(r"\s+([,.:!?)\]])", r"\1", s)
    return re.sub(r"([(\[])\s+", r"\1", s)


def n1(s):
    return re.sub(r"\s+", " ", re.sub(r"-\s+(?=[a-z])", "", base(s))).strip().lower()


def n2(s):
    return re.sub(r"\s+", " ", re.sub(r"-\s+(?=[a-z])", "-", base(s))).strip().lower()


_txt = {}


def quote_found(src, q):
    if TEXTS is None:
        return None
    p = TEXTS / f"{src}.txt"
    if not p.exists():
        return False
    if src not in _txt:
        t = p.read_text(encoding="utf-8", errors="ignore")
        _txt[src] = (n1(t), n2(t))
    a, b = _txt[src]
    return n1(q) in a or n2(q) in b


def style(where, s, url=False):
    if not isinstance(s, str) or not s:
        return
    if "\u2014" in s or "\u2013" in s:
        errs.append(f"{where}: em-dash or en-dash")
    if url:
        return
    if ";" in s:
        errs.append(f"{where}: semicolon")
    m = PRON.search(s)
    if m:
        errs.append(f"{where}: gendered pronoun '{m.group(0)}'")
    m = AI.search(s)
    if m:
        errs.append(f"{where}: AI model name '{m.group(0)}' (D-32-01)")
    if re.search(r"(?i)riemann hypothesis", s):
        errs.append(f"{where}: Riemann hypothesis mention (D-32-02)")


def walk(where, o):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (dict, list)):
                walk(f"{where}.{k}", v)
            else:
                style(f"{where}.{k}", v, url=k in ("url", "final_url"))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, (dict, list)):
                walk(f"{where}[{i}]", v)
            else:
                style(f"{where}[{i}]", v)


rec_path = root / "engine" / "experts" / "records" / "INDEX.json"
recs = {r["src"]: r for r in json.loads(rec_path.read_text(encoding="utf-8"))} if rec_path.exists() else {}
if not recs:
    errs.append("engine/experts/records/INDEX.json is missing or empty")


def src_ok(where, s, q=None, need_q=False):
    r = recs.get(s)
    if not r:
        errs.append(f"{where}: source {s} is not in the records index")
        return False
    if r.get("http") != 200:
        errs.append(f"{where}: source {s} was not fetched (HTTP {r.get('http')})")
        return False
    if q:
        if len(q.split()) < 8:
            errs.append(f"{where}: quote shorter than 8 words")
        else:
            f = quote_found(s, q)
            if f is False:
                errs.append(f"{where}: quote not found word for word in {s}: {q[:70]}")
    elif need_q:
        errs.append(f"{where}: needs an exact quote from {s}")
    return True


path = root / "vault" / "experts.jsonl"
rows = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()] if path.exists() else []
if not rows:
    errs.append("vault/experts.jsonl is missing or empty. The map is private and kept out of git while the repository is public (D-FL-02): ask the owner for the copy sent on 27 December 2026")
ids, names = set(), set()
for o in rows:
    w = f"{o.get('id', '?')} ({o.get('name', '?')})"
    walk(w, o)
    for k in ("id", "name", "tier", "fields", "early_caller", "self_taught", "role", "method", "evidence", "failures",
              "borrow", "current_view", "current_view_date", "calls", "key_work", "read", "sources", "notes"):
        if k not in o:
            errs.append(f"{w}: missing key {k}")
    if not re.match(r"^EX-\d{3}$", o.get("id", "")):
        errs.append(f"{w}: id must look like EX-001")
    if o.get("id") in ids:
        errs.append(f"{w}: duplicate id")
    ids.add(o.get("id"))
    nm = (o.get("name") or "").strip().lower()
    if nm in names:
        errs.append(f"{w}: duplicate name")
    names.add(nm)
    t = o.get("tier")
    if t not in CAPS:
        errs.append(f"{w}: tier must be A, B or C")
    fs = o.get("fields") or []
    if not fs or any(f not in FIELDS for f in fs):
        errs.append(f"{w}: fields must be a non-empty list of F1 to F6")
    if not (o.get("method") or "").strip():
        errs.append(f"{w}: method is empty")
    if t in ("A", "B"):
        for k in ("evidence", "failures", "borrow"):
            if not (o.get(k) or "").strip():
                errs.append(f"{w}: {k} is empty (needed for tier {t})")
        kw = o.get("key_work") or {}
        if not (kw.get("title") and kw.get("url")):
            errs.append(f"{w}: key_work needs a title and url for tier {t}")
    if t == "A" and o.get("read") != "full":
        errs.append(f"{w}: tier A needs read = full")
    if t == "B" and o.get("read") not in ("full", "main"):
        errs.append(f"{w}: tier B needs read = full or main")
    nq = 0
    for j, s in enumerate(o.get("sources") or []):
        if src_ok(f"{w} sources[{j}]", s.get("src"), s.get("quote")) and s.get("quote"):
            nq += 1
    if not o.get("sources"):
        errs.append(f"{w}: no sources")
    if t in ("A", "B") and nq == 0:
        errs.append(f"{w}: tier {t} needs a source with an exact quote")
    if o.get("self_taught"):
        if not (o.get("self_taught_evidence") and o.get("self_taught_src")):
            errs.append(f"{w}: self_taught needs self_taught_evidence and self_taught_src")
        else:
            src_ok(f"{w} self_taught_src", o["self_taught_src"])
    if o.get("current_view"):
        if not (o.get("current_view_date") and o.get("current_view_src")):
            errs.append(f"{w}: current_view needs a date and a source")
        else:
            src_ok(f"{w} current_view_src", o["current_view_src"], o.get("current_view_quote"))
            if not str(o["current_view_date"]).startswith(("2025", "2026")):
                warns.append(f"{w}: current_view_date {o['current_view_date']} is before 2025")
    if o.get("early_caller") and not o.get("calls"):
        errs.append(f"{w}: early_caller needs calls")
    for j, c in enumerate(o.get("calls") or []):
        cw = f"{w} calls[{j}]"
        for k in ("date", "call", "outcome", "src"):
            if k not in c:
                errs.append(f"{cw}: missing {k}")
        if c.get("outcome") not in OUTCOMES:
            errs.append(f"{cw}: outcome must be one of {', '.join(OUTCOMES)}")
        if not re.match(r"^\d{4}(-\d{2})?(-\d{2})?$", str(c.get("date", ""))):
            errs.append(f"{cw}: date must be YYYY, YYYY-MM or YYYY-MM-DD")
        src_ok(cw, c.get("src"), c.get("quote"))
count = {t: sum(1 for o in rows if o.get("tier") == t) for t in CAPS}
for t, cap in CAPS.items():
    if count[t] > cap:
        errs.append(f"tier {t} has {count[t]} entries, above its cap of {cap}")
if len(rows) > TOTAL_CAP:
    errs.append(f"{len(rows)} entries, above the cap of {TOTAL_CAP}")


def cell(s, n=0):
    s = (s or "").replace("|", "/").replace("\n", " ").strip()
    return s if not n or len(s) <= n else s[: n - 3].rstrip() + "..."


def render():
    by = sorted(rows, key=lambda o: o["id"])
    L = ["<!-- tables start: written by tools/check_experts.py --render, do not edit by hand -->", ""]
    L += ["## Counts", "",
          f"- Entries: {len(rows)} (tier A {count['A']}, tier B {count['B']}, tier C {count['C']})",
          "- By field: " + ", ".join(f"{f} {sum(1 for o in rows if f in o['fields'])}" for f in FIELDS),
          f"- Early callers with dated calls: {sum(1 for o in rows if o.get('early_caller'))}",
          f"- Self-taught, with a source: {sum(1 for o in rows if o.get('self_taught'))}",
          f"- Dissent radar, a dated view from 2025 or 2026: {sum(1 for o in rows if o.get('current_view'))}", ""]
    for t, title in (("A", "Tier A: the key work read in full"), ("B", "Tier B: the main result and method read")):
        L += [f"## {title}", ""]
        for o in [o for o in by if o["tier"] == t]:
            kw = o.get("key_work") or {}
            L += [f"### {o['id']} {o['name']}" + (f" ({o['handle']})" if o.get("handle") else ""), "",
                  f"- Fields: {', '.join(o['fields'])}. Role: {cell(o.get('role'))}" + (". Self-taught" if o.get("self_taught") else "") + (". Early caller" if o.get("early_caller") else ""),
                  f"- Method: {cell(o.get('method'))}",
                  f"- Evidence: {cell(o.get('evidence'))}",
                  f"- Failures and limits: {cell(o.get('failures'))}",
                  f"- The Desk can borrow: {cell(o.get('borrow'))}",
                  f"- Key work: {cell(kw.get('title'))} ({kw.get('year', '')}), {kw.get('url', '')}"]
            if o.get("current_view"):
                L.append(f"- Current view ({o.get('current_view_date')}): {cell(o['current_view'])}")
            L.append("")
    L += ["## Tier C: listed for later", "", "| ID | Name | Fields | Method |", "|---|---|---|---|"]
    L += [f"| {o['id']} | {cell(o['name'])} | {', '.join(o['fields'])} | {cell(o.get('method'), 160)} |" for o in by if o["tier"] == "C"]
    L += ["", "## Early callers: every dated call with its outcome", "", "| ID | Name | Date | Call | Outcome | Source |", "|---|---|---|---|---|---|"]
    for o in by:
        for c in sorted(o.get("calls") or [], key=lambda c: str(c.get("date"))):
            L.append(f"| {o['id']} | {cell(o['name'])} | {c.get('date')} | {cell(c.get('call'), 180)} | {c.get('outcome')} | {c.get('src')} |")
    L += ["", "## Dissent radar: dated public views from 2025 and 2026 that differ from the consensus", "",
          "| ID | Name | Date | View | Source |", "|---|---|---|---|---|"]
    for o in sorted([o for o in rows if o.get("current_view")], key=lambda o: str(o.get("current_view_date")), reverse=True):
        L.append(f"| {o['id']} | {cell(o['name'])} | {o.get('current_view_date')} | {cell(o['current_view'], 220)} | {o.get('current_view_src')} |")
    L += ["", "## Self-taught, with the source of the claim", "", "| ID | Name | Evidence | Source |", "|---|---|---|---|"]
    L += [f"| {o['id']} | {cell(o['name'])} | {cell(o.get('self_taught_evidence'), 200)} | {o.get('self_taught_src')} |" for o in by if o.get("self_taught")]
    L += ["", "<!-- tables end -->", ""]
    md = root / "engine" / "EXPERTS.md"
    head = md.read_text(encoding="utf-8").split("<!-- tables start")[0] if md.exists() else "# The expert map\n\n"
    md.write_text(head.rstrip() + "\n\n" + "\n".join(L), encoding="utf-8")
    return md


print(f"expert map: {len(rows)} entries (A {count['A']}, B {count['B']}, C {count['C']}), "
      f"{len(recs)} records, quotes {'checked against ' + str(TEXTS) if TEXTS else 'not checked (no --texts)'}")
for w in warns:
    print("warning:", w)
for e in errs[:60]:
    print("problem:", e)
if len(errs) > 60:
    print(f"... and {len(errs) - 60} more problems")
if errs:
    sys.exit(1)
if RENDER:
    print("tables written to", render().relative_to(root))
print("OK")
