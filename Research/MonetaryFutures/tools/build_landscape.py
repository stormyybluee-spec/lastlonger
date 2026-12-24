#!/usr/bin/env python3
"""Build the Landscape page (version 2) from landscape/STORY_2026Q4.md.

    python3 -I tools/build_landscape.py .            # build site/landscape.json and run the number trace
    python3 -I tools/build_landscape.py . --report   # also print every traced number

What it does
1. Parses the story source (syntax in the comment at the top of the story file).
2. Traces numbers: every number in a block must appear in the Desk sources that the block cites.
   {R32-1} is a Desk card, {R32} a whole round (its cards, tables and its REPORT paragraph),
   {DESK} the REPORT's opening sections, {STACK} the prediction ledger and the quarter totals.
   A block with a number and no citation fails. Years and calendar dates are not traced.
3. Writes site/landscape.json (version 2). The October 2026 Landscape is kept as site/landscape_v1.json.
Exit code 1 if any number cannot be traced, so a build cannot ship an untraced figure.
"""
import glob
import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".").resolve()
REPORT_ALL = "--report" in sys.argv
SRC = root / "landscape" / "STORY_2026Q4.md"
OUT = root / "site" / "landscape.json"

# ---------------------------------------------------------------- parse
REF = re.compile(r"\{([A-Za-z0-9 ,.\-]+)\}")


def refs_of(text):
    out = []
    for m in REF.finditer(text):
        out += [x.strip() for x in m.group(1).split(",") if x.strip()]
    return out


def parse(path):
    raw = path.read_text(encoding="utf-8")
    raw = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
    fm, body = {}, raw
    m = re.match(r"---\n(.*?)\n---\n", raw, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip()
        body = raw[m.end():]
    chapters, ch = [], None
    for part in re.split(r"\n(?=## )", "\n" + body):
        part = part.strip("\n")
        if not part.startswith("## "):
            continue
        head, *rest = part.split("\n")
        cid, title = [x.strip() for x in head[3:].split("|", 1)]
        ch = {"id": cid, "num": f"{len(chapters):02d}", "title": title, "blocks": []}
        lines = rest
        while lines and re.match(r"^(kicker|label|art|rounds):", lines[0]):
            k, v = lines.pop(0).split(":", 1)
            ch[k] = [x.strip() for x in v.split(",")] if k == "rounds" else v.strip()
        for blk in re.split(r"\n\s*\n", "\n".join(lines).strip()):
            blk = blk.strip()
            if blk:
                ch["blocks"].append(block(blk))
        chapters.append(ch)
    return fm, chapters


def items(lines):
    return [ln[2:].strip() for ln in lines if ln.startswith("- ")]


def block(blk):
    lines = blk.split("\n")
    first = lines[0]
    if first.startswith("### "):
        return {"type": "h", "text": first[4:].strip()}
    if first.startswith("> "):
        return {"type": "pull", "text": " ".join(x.lstrip("> ").strip() for x in lines)}
    if first.startswith("!comic "):
        label, text = first[7:].split("|", 1)
        return {"type": "comic", "label": label.strip(), "text": " ".join([text.strip()] + [x.strip() for x in lines[1:]])}
    if first.startswith("!fig "):
        key, title, caption = [x.strip() for x in first[5:].split("|", 2)]
        rows = []
        for it in items(lines[1:]):
            lab, val = [x.strip() for x in it.rsplit("|", 1)]
            rows.append({"label": lab, "value": float(val), "show": val})
        return {"type": "fig", "key": key, "title": title, "caption": caption, "rows": rows}
    if first.startswith("!split "):
        title, caption = [x.strip() for x in first[7:].split("|", 1)]
        rows = []
        for it in items(lines[1:]):
            lab, vals = [x.strip() for x in it.split("|", 1)]
            rows.append({"label": lab, "values": [float(v) for v in vals.split("/")]})
        return {"type": "split", "title": title, "caption": caption, "series": ["Dollar road (S1)", "Neutral layer (S2)", "Energy or compute (S3)", "Disorderly reset (S4)"], "rows": rows}
    if first.startswith("!facts "):
        out = []
        for it in items(lines[1:]):
            n, t = [x.strip() for x in it.split("|", 1)]
            out.append({"n": n, "t": t})
        return {"type": "facts", "label": first[7:].strip(), "items": out}
    if first.startswith("!dates "):
        out = []
        for it in items(lines[1:]):
            d, t = [x.strip() for x in it.split("|", 1)]
            out.append({"d": d, "t": t})
        return {"type": "dates", "label": first[7:].strip(), "items": out}
    if first.startswith("!list "):
        return {"type": "list", "label": first[6:].strip(), "items": items(lines[1:])}
    if first.strip() == "!tips":
        return {"type": "tips", "items": items(lines[1:])}
    return {"type": "p", "text": " ".join(x.strip() for x in lines)}


# ---------------------------------------------------------------- sources
def card_text(it):
    v = it.get("v") or {}
    return " ".join([it.get("q", ""), " ".join(it.get("a", [])), v.get("g", ""), v.get("b", ""), v.get("p", "")])


def load_sources():
    page = (root / "site" / "index.html").read_text(encoding="utf-8")
    rounds = {}
    for name in ["R2", "DC", "R3", "R4", "R5"]:
        m = re.search(r"\nconst " + name + r" = (\{.*?\});\n", page)
        if m:
            rounds[name] = json.loads(m.group(1))
    for f in sorted(glob.glob(str(root / "round*" / "r*_data.json"))):
        n = re.search(r"round(\d+)/r\1_data\.json$", f.replace("\\", "/"))
        if n:
            rounds["R" + n.group(1)] = json.load(open(f, encoding="utf-8"))
    cards, round_text = {}, {}
    for rk, R in rounds.items():
        parts = [" ".join(R.get("lead", {}).get("paras", []))]
        for g in R.get("groups", []):
            for it in g.get("items", []):
                t = card_text(it)
                cards[it["id"]] = (rk, t)
                parts.append(t)
        for e in R.get("extra", []) or []:
            parts.append(json.dumps(e, ensure_ascii=False))
        round_text[rk] = " ".join(parts)
    report = (root / "REPORT.md").read_text(encoding="utf-8")
    rep = {}
    for m in re.finditer(r"\n## Round (\d+) in one paragraph[^\n]*\n(.*?)(?=\n## )", report, re.S):
        rep["R" + m.group(1)] = m.group(2)
    m = re.search(r"\n## Plan version 6\.0 in one paragraph[^\n]*\n(.*?)(?=\n## )", report, re.S)
    plan6 = m.group(1) if m else ""
    desk = re.search(r"## The answer in one paragraph\n(.*?)\n## Round 2 in one paragraph", report, re.S).group(1)
    # the prediction ledger and quarter totals
    preds = {}
    for f in sorted(glob.glob(str(root / "round*" / "prereg.json"))):
        for p in json.load(open(f, encoding="utf-8")):
            preds[p["id"]] = p
    q = json.load(open(root / "quarters.json", encoding="utf-8"))
    scored = sum(1 for p in preds.values() if p.get("status") == "scored")
    stack = plan6 + " " + (f"{len(preds)} predictions registered, {scored} scored, {len(preds) - scored} open. "
             f"Quarter totals: {q['scored_all']} scored, Brier {q['brier_all']}. Odds now: {json.dumps(q['odds_now'])}. "
             + " ".join(f"{p['id']} desk {p['desk']} market {p.get('market')}: {p['event']}" for p in preds.values() if p.get("status") != "scored"))
    facts = {"registered": len(preds), "scored": scored, "open": len(preds) - scored, "brier": q["brier_all"], "odds": q["odds_now"]}
    return cards, round_text, rep, desk, stack, facts


# ---------------------------------------------------------------- trace
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
DATE_RE = re.compile(rf"\b\d{{1,2}}(?: and \d{{1,2}})? (?:{MONTHS})(?: \d{{4}})?\b|\b(?:{MONTHS}) \d{{4}}\b|\bmid[ -]\d{{4}}\b|\b(?:early|late|mid) \d{{4}}\b")
NUM_RE = re.compile(r"(?<![A-Za-z\d.])\d[\d,]*(?:\.\d+)?")


def nums(text):
    text = REF.sub(" ", text)
    text = DATE_RE.sub(" ", text)
    text = re.sub(r"\bin 100\b", " ", text)  # odds written as "8 in 100"
    text = re.sub(r"\bPart \d+\b", " ", text)  # a pointer to another part of this page
    out = []
    for m in NUM_RE.finditer(text):
        tok = m.group(0).rstrip(".,")
        prev = text[max(0, m.start() - 1):m.start()]
        if prev and (prev.isalpha() or prev in "-/"):
            continue  # S1, G7, M2, R32-1, 401(k) style tokens
        val = tok.replace(",", "")
        try:
            f = float(val)
        except ValueError:
            continue
        if 1000 <= f <= 2100 and re.fullmatch(r"\d{4}", val):
            continue  # a year
        out.append((tok, f))
    return out


def src_nums(text):
    vals = set()
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", text):
        v = m.group(0).rstrip(".,").replace(",", "")
        try:
            vals.add(round(float(v), 6))
        except ValueError:
            pass
    return vals


def trace(chapters, cards, round_text, rep, desk, stack):
    cache, fails, traced = {}, [], 0

    def pool(ref):
        if ref in cache:
            return cache[ref]
        if ref == "DESK":
            t = desk
        elif ref == "STACK":
            t = stack
        elif ref in cards:
            t = cards[ref][1]
        elif re.fullmatch(r"R\d+|DC", ref):
            t = round_text.get(ref, "") + " " + rep.get(ref, "")
            if not t.strip():
                raise KeyError(ref)
        else:
            raise KeyError(ref)
        cache[ref] = src_nums(t)
        return cache[ref]

    def check(where, text, extra_refs=()):
        nonlocal traced
        rs = refs_of(text) + list(extra_refs)
        for r in rs:
            try:
                pool(r)
            except KeyError:
                fails.append(f"{where}: unknown citation {{{r}}}")
        ns = nums(text)
        if ns and not rs:
            fails.append(f"{where}: numbers {', '.join(t for t, _ in ns)} with no citation: {text[:90]}")
            return
        allv = set()
        for r in rs:
            try:
                allv |= pool(r)
            except KeyError:
                pass
        for tok, f in ns:
            ok = round(f, 6) in allv or round(f * 100, 6) in allv and f < 1  # 0.25 written as 25% elsewhere
            if ok:
                traced += 1
                if REPORT_ALL:
                    print(f"  ok {where}: {tok}")
            else:
                fails.append(f"{where}: {tok} not found in {', '.join(rs)}: {text[:100]}")

    for c in chapters:
        for i, b in enumerate(c["blocks"]):
            w = f"{c['id']} block {i} ({b['type']})"
            t = b["type"]
            if t in ("p", "pull", "comic", "h"):
                check(w, b.get("text", ""))
            elif t == "fig":
                br = refs_of(b["caption"])
                check(w + " caption", b["caption"])
                for r in b["rows"]:
                    check(w + " row " + r["label"], r["label"] + " " + r["show"], br)
            elif t == "split":
                br = refs_of(b["caption"])
                for r in b["rows"]:
                    check(w + " row " + r["label"], " ".join(f"{v:g}" for v in r["values"]), br)
            elif t == "facts":
                for it in b["items"]:
                    check(w, it["n"] + " " + it["t"])
            elif t == "dates":
                for it in b["items"]:
                    check(w, it["t"])
            elif t in ("list", "tips"):
                for it in b["items"]:
                    check(w, it)
    return traced, fails


# ---------------------------------------------------------------- style
def style(chapters, fm):
    bad = []
    texts = [fm.get("title", ""), fm.get("subtitle", ""), fm.get("covers", "")]
    for c in chapters:
        texts += [c["title"], c.get("kicker", "")]
        for b in c["blocks"]:
            texts.append(json.dumps(b, ensure_ascii=False))
    for t in texts:
        for ch, name in (("\u2014", "em dash"), ("\u2013", "en dash"), (";", "semicolon")):
            if ch in t:
                bad.append(f"{name} in: {t[:90]}")
    return bad


def main():
    fm, chapters = parse(SRC)
    cards, round_text, rep, desk, stack, facts = load_sources()
    traced, fails = trace(chapters, cards, round_text, rep, desk, stack)
    fails += style(chapters, fm)
    words = sum(len(REF.sub("", json.dumps(b, ensure_ascii=False)).split()) for c in chapters for b in c["blocks"])
    data = {
        "version": 2,
        "title": fm.get("title", "Landscape"),
        "subtitle": fm.get("subtitle", ""),
        "asOf": fm.get("asOf", ""),
        "covers": fm.get("covers", ""),
        "source": "landscape/STORY_2026Q4.md",
        "stack": facts,
        "words": words,
        "traced": traced,
        "chapters": chapters,
        "archive": {"file": "site/landscape_v1.json", "label": "The October 2026 Landscape (14 chapters, Rounds 1 to 5 and Round 10)"},
    }
    if not fails:  # a story with an untraced number never reaches the page
        OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"landscape v2: {len(chapters)} parts, about {words} words, {traced} numbers traced, {len(fails)} problems")
    for f in fails:
        print("  FAIL", f)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
