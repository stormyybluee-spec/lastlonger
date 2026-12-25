#!/usr/bin/env python3
"""Build the Landscape page (version 3) from the three view files in landscape/.

    python3 -I tools/build_landscape.py .            # build site/landscape.json and run the number trace
    python3 -I tools/build_landscape.py . --report   # also print every traced number

What it does
1. Parses the three view files (REQ-024): STORY_2026Q4_GOV.md, STORY_2026Q4_BIZ.md and STORY_2026Q4_RET.md.
   Each holds a short intro (id ls3-<view>-00) and 12 sections on the same 12 themes, so the page can
   switch views and keep the reader's place. Syntax is in the comment at the top of the Government file.
2. Traces numbers: every number in a block must appear in the Desk sources that the block cites.
   {R32-1} is a Desk card. {R32} is a whole round: its cards, tables, REPORT paragraph and the round's
   confirmed and plausible claims in claims.json (refuted, speculative and unverified claims are left out).
   {DESK} is the REPORT's opening answer, {STACK} the prediction ledger and the quarter totals.
   A block with a number and no citation fails. Years and calendar dates are not traced.
3. Writes site/landscape.json (version 3). The October 2026 Landscape is kept as site/landscape_v1.json.
   A missing section is reported (the page shows it as being written) but does not stop the build.
Exit code 1 if any number cannot be traced, so a build cannot ship an untraced figure.
"""
import glob
import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".").resolve()
REPORT_ALL = "--report" in sys.argv
OUT = root / "site" / "landscape.json"
VIEWS = [  # the owner's reading order (REQ-024)
    ("gov", "STORY_2026Q4_GOV.md"),
    ("biz", "STORY_2026Q4_BIZ.md"),
    ("ret", "STORY_2026Q4_RET.md"),
]
# names for the toggle while a view's file is still being written (the file's own front matter wins)
VIEW_META = {
    "gov": {"name": "Government", "short": "states, central banks and treasuries"},
    "biz": {"name": "Business", "short": "companies, banks and investors"},
    "ret": {"name": "Retail", "short": "households, savers and workers"},
}
THEMES = [("ENERGY", "energy"), ("DEBT", "stairs"), ("PIPES", "flow"), ("GOLD", "diamond"), ("RAILS", "wave"), ("FACTORY", "mountains"),
          ("MACHINES", "rings"), ("OWNERS", "bloom"), ("CLUBS", "planet"), ("EDGES", "earth"), ("SCORE", "target"), ("PATH", "stars")]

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
    # each round's own findings in the claims ledger, confirmed and plausible only (REQ-024, D-LS3-02)
    led = json.load(open(root / "claims.json", encoding="utf-8"))["claims"]
    extra = {}
    for c in led:
        if not usable(c.get("status", "")):
            continue
        f = str(c.get("file", "")).replace("\\", "/")
        m = re.match(r"round(\d+)/", f)
        if not m:
            continue
        keys = ["R" + m.group(1)] + (["DC"] if f.startswith("round3/decode") else [])
        for k in keys:
            extra.setdefault(k, []).append(c.get("claim", ""))
    for k, v in extra.items():
        round_text[k] = round_text.get(k, "") + " " + " ".join(v)
    round_text["R1"] = round_text.get("R1", "") + " " + desk
    return cards, round_text, rep, desk, stack, facts


def usable(status):
    s = str(status).strip().lower()
    # confirmed, plausible or a sum worked out from them. Refuted, speculative, unverified, memory and model figures stay out
    return (s.startswith(("confirmed", "plausible", "verified", "single", "partly", "true", "computed", "derived", "arithmetic", "fetched"))
            or s in ("v", "p", "c") or s.startswith(("v ", "p ", "c ")))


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
        # house style: they/them or a name, never a gendered pronoun in the Desk's own words (REQ-024).
        # Quoted words are someone else's, so text inside quotation marks is skipped.
        own = re.sub(r'\\"[^"\\]*\\"|\u201c[^\u201d]*\u201d', " ", t)
        m = re.search(r"\b(he|she|his|her|hers|him|himself|herself)\b", own, re.I)
        if m:
            bad.append(f"gendered pronoun '{m.group(0)}' in: {own[max(0, m.start() - 60):m.start() + 40]}")
    return bad


def main():
    cards, round_text, rep, desk, stack, facts = load_sources()
    views, fails, traced, missing, words_all = [], [], 0, [], 0
    meta = {}
    for vid, fn in VIEWS:
        path = root / "landscape" / fn
        if not path.exists():
            missing.append(f"{vid}: whole view")
            views.append({"id": vid, "name": VIEW_META[vid]["name"], "short": VIEW_META[vid]["short"], "about": "",
                          "words": 0, "ready": False, "intro": None, "chapters": []})
            continue
        fm, chs = parse(path)
        if vid == "gov":
            meta = fm
        intro, secs = None, []
        for c in chs:
            m = re.fullmatch(r"ls3-(gov|biz|ret)-(\d\d)", c["id"])
            if not m or m.group(1) != vid:
                fails.append(f"{vid}: bad section id {c['id']}")
                continue
            n = int(m.group(2))
            if n == 0:
                intro = c
                continue
            c["num"] = m.group(2)
            lab, art = THEMES[n - 1] if 1 <= n <= 12 else ("?", "?")
            if c.get("label") != lab or c.get("art") != art:
                fails.append(f"{c['id']}: theme {n:02d} needs label {lab} and art {art}")
            secs.append(c)
        nums_seen = [int(c["num"]) for c in secs]
        if nums_seen != sorted(nums_seen) or len(set(nums_seen)) != len(nums_seen):
            fails.append(f"{vid}: sections out of order or repeated: {nums_seen}")
        missing += [f"ls3-{vid}-{n:02d}" for n in range(1, 13) if n not in nums_seen]
        t, f = trace(([intro] if intro else []) + secs, cards, round_text, rep, desk, stack)
        traced += t
        fails += f
        fails += style(([intro] if intro else []) + secs, fm)
        w = sum(len(REF.sub("", json.dumps(b, ensure_ascii=False)).split()) for c in secs for b in c["blocks"])
        wi = sum(len(REF.sub("", json.dumps(b, ensure_ascii=False)).split()) for b in (intro["blocks"] if intro else []))
        words_all += w + wi
        views.append({"id": vid, "name": fm.get("name", VIEW_META[vid]["name"]), "short": fm.get("short", VIEW_META[vid]["short"]),
                      "about": fm.get("about", ""), "words": w + wi, "ready": True, "intro": intro, "chapters": secs})
    data = {
        "version": 3,
        "title": meta.get("title", "Landscape"),
        "subtitle": meta.get("subtitle", ""),
        "asOf": meta.get("asOf", ""),
        "covers": meta.get("covers", ""),
        "source": ["landscape/" + fn for _, fn in VIEWS],
        "stack": facts,
        "words": words_all,
        "traced": traced,
        "complete": not missing,
        "missing": missing,
        "themes": [{"num": f"{i + 1:02d}", "label": l, "art": a} for i, (l, a) in enumerate(THEMES)],
        "views": views,
        "archive": {"file": "site/landscape_v1.json", "label": "The October 2026 Landscape (14 chapters, Rounds 1 to 5 and Round 10)"},
    }
    if not fails:  # a story with an untraced number never reaches the page
        OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    per = ", ".join(f"{v['id']} {len(v['chapters'])} sections {v['words']} words" for v in views if v["ready"])
    print(f"landscape v3: {per}. Total about {words_all} words, {traced} numbers traced, {len(fails)} problems")
    if missing:
        print(f"  still being written ({len(missing)}): " + " ".join(missing[:40]))
    for f in fails:
        print("  FAIL", f)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
