#!/usr/bin/env python3
"""Check the math and physics map and write its tables (plan version 7.0, Phase 3).

The map is engine/mathmap/items.jsonl: every result on the main prize lists for 2006 to 2026, plus the
method papers that matter for forecasting and crisis warning. Each item ends KEEP (it goes to the
Phase 4 time machine test) or DROP with a reason. The map is in engine/ and is not published. The
method library that Phase 4 builds from the KEEP items goes on the public site (decision D-FL-02).

Usage:
  python3 -I tools/check_mathmap.py .                 check only
  python3 -I tools/check_mathmap.py . --render        check, then rewrite the tables in engine/MATHMAP_2006-2026.md
  python3 -I tools/check_mathmap.py . --texts DIR     also check every quote against the text copies in DIR
                                                      (files named <src>.txt, kept outside the repository)

Checks: the three questions answered, KEEP only with a Phase 4 test, a reason for every verdict, sources in
engine/mathmap/records/INDEX.json fetched with HTTP 200, a quote from the paper for every method item,
no duplicates, prize years inside 2006 to 2026, and the house style (no em-dash, en-dash, semicolon,
gendered pronoun or AI model name, no Riemann hypothesis claim).
"""
import collections, json, pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".").resolve()
args = sys.argv[2:] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else sys.argv[1:]
RENDER = "--render" in args
TEXTS = pathlib.Path(args[args.index("--texts") + 1]) if "--texts" in args else None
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


rec_path = root / "engine" / "mathmap" / "records" / "INDEX.json"
recs = {r["src"]: r for r in json.loads(rec_path.read_text(encoding="utf-8"))} if rec_path.exists() else {}
if not recs:
    errs.append("engine/mathmap/records/INDEX.json is missing or empty")


def src_ok(where, s, q=None):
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
        elif quote_found(s, q) is False:
            errs.append(f"{where}: quote not found word for word in {s}: {q[:70]}")
    return True


path = root / "engine" / "mathmap" / "items.jsonl"
rows = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()] if path.exists() else []
if not rows:
    errs.append("engine/mathmap/items.jsonl is missing or empty")
ids, keys = set(), set()
for o in rows:
    w = f"{o.get('id', '?')} ({o.get('list', '?')} {o.get('year', '?')}, {str(o.get('who', '?'))[:40]})"
    walk(w, o)
    for k in ("id", "kind", "list", "year", "who", "result", "q1", "q2", "q3", "verdict", "reason", "phase4", "sources"):
        if k not in o:
            errs.append(f"{w}: missing key {k}")
    if not re.match(r"^MM-\d{3}$", o.get("id", "")):
        errs.append(f"{w}: id must look like MM-001")
    if o.get("id") in ids:
        errs.append(f"{w}: duplicate id")
    ids.add(o.get("id"))
    key = (o.get("kind"), o.get("list"), str(o.get("year")), (o.get("who") or "").lower())
    if key in keys:
        errs.append(f"{w}: duplicate item")
    keys.add(key)
    if o.get("kind") not in ("prize", "method"):
        errs.append(f"{w}: kind must be prize or method")
    if o.get("kind") == "prize" and not (2006 <= int(o.get("year") or 0) <= 2026):
        errs.append(f"{w}: prize year outside 2006 to 2026")
    if o.get("verdict") not in ("KEEP", "DROP"):
        errs.append(f"{w}: verdict must be KEEP or DROP")
    if not (o.get("reason") or "").strip():
        errs.append(f"{w}: reason is empty")
    for k in ("q1", "q2", "q3"):
        if not (o.get(k) or "").strip():
            errs.append(f"{w}: {k} is empty")
    if o.get("verdict") == "KEEP":
        if not (o.get("phase4") or "").strip():
            errs.append(f"{w}: KEEP needs a Phase 4 test")
        if (o.get("q2") or "").lower().startswith("no"):
            errs.append(f"{w}: KEEP but q2 says the data is not free")
        if (o.get("q1") or "").lower().startswith("no"):
            errs.append(f"{w}: KEEP but q1 says it cannot change a probability")
    nq = 0
    for j, s in enumerate(o.get("sources") or []):
        if src_ok(f"{w} sources[{j}]", s.get("src"), s.get("quote")) and s.get("quote"):
            nq += 1
    if not o.get("sources"):
        errs.append(f"{w}: no sources")
    if o.get("kind") == "method" and nq == 0:
        errs.append(f"{w}: a method item needs an exact quote from the paper")
    if o.get("citation_quote"):
        srcs = [s.get("src") for s in o.get("sources") or []]
        if TEXTS is not None and not any(quote_found(s, o["citation_quote"]) for s in srcs):
            errs.append(f"{w}: citation_quote not found word for word in its sources")


def cell(s, n=0):
    s = (s or "").replace("|", "/").replace("\n", " ").strip()
    return s if not n or len(s) <= n else s[: n - 3].rstrip() + "..."


def render():
    by = sorted(rows, key=lambda o: o["id"])
    c = collections.Counter((o["list"], o["verdict"]) for o in rows if o["kind"] == "prize")
    lists = sorted({o["list"] for o in rows if o["kind"] == "prize"})
    L = ["<!-- tables start: written by tools/check_mathmap.py --render, do not edit by hand -->", "",
         "## Counts", "", "| List | Items | KEEP | DROP |", "|---|---|---|---|"]
    for li in lists:
        L.append(f"| {li} | {c[(li, 'KEEP')] + c[(li, 'DROP')]} | {c[(li, 'KEEP')]} | {c[(li, 'DROP')]} |")
    mk = sum(1 for o in rows if o["kind"] == "method" and o["verdict"] == "KEEP")
    md_ = sum(1 for o in rows if o["kind"] == "method" and o["verdict"] == "DROP")
    L += [f"| Method papers | {mk + md_} | {mk} | {md_} |",
          f"| All | {len(rows)} | {sum(1 for o in rows if o['verdict'] == 'KEEP')} | {sum(1 for o in rows if o['verdict'] == 'DROP')} |", ""]
    L += ["## KEEP: what goes to the Phase 4 time machine test", ""]
    for o in [o for o in by if o["verdict"] == "KEEP"]:
        L += [f"### {o['id']} {cell(o['list'])}, {o['year']}: {cell(o['who'], 120)}", "",
              f"- What it is: {cell(o.get('result'))}",
              f"- Changes a Desk probability? {cell(o.get('q1'))}",
              f"- Free, legal data? {cell(o.get('q2'))}",
              f"- Works out of sample? {cell(o.get('q3'))}",
              f"- Phase 4 test: {cell(o.get('phase4'))}",
              f"- Sources: {', '.join(s.get('src', '') for s in o.get('sources') or [])}", ""]
    L += ["## DROP: method papers, with the reason", "", "| ID | Group | Year | Authors | What it is | Reason |", "|---|---|---|---|---|---|"]
    L += [f"| {o['id']} | {cell(o['list'])} | {o['year']} | {cell(o['who'], 80)} | {cell(o.get('result'), 160)} | {cell(o['reason'], 160)} |"
          for o in by if o["kind"] == "method" and o["verdict"] == "DROP"]
    for li in lists:
        L += ["", f"## {li}: every item", "", "| ID | Year | Laureates | What it is | Verdict | Reason |", "|---|---|---|---|---|---|"]
        L += [f"| {o['id']} | {o['year']} | {cell(o['who'], 90)} | {cell(o.get('result'), 170)} | {o['verdict']} | {cell(o['reason'], 150)} |"
              for o in sorted([o for o in rows if o["kind"] == "prize" and o["list"] == li], key=lambda o: (int(o["year"]), o["id"]))]
    L += ["", "<!-- tables end -->", ""]
    md = root / "engine" / "MATHMAP_2006-2026.md"
    head = md.read_text(encoding="utf-8").split("<!-- tables start")[0] if md.exists() else "# The math and physics map, 2006 to 2026\n\n"
    md.write_text(head.rstrip() + "\n\n" + "\n".join(L), encoding="utf-8")
    return md


kc = sum(1 for o in rows if o.get("verdict") == "KEEP")
print(f"math map: {len(rows)} items ({kc} KEEP, {len(rows) - kc} DROP), {len(recs)} records, "
      f"quotes {'checked against ' + str(TEXTS) if TEXTS else 'not checked (no --texts)'}")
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
