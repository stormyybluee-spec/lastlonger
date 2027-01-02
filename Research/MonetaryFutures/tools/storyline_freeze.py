#!/usr/bin/env python3
"""Freeze the inputs of a storyline issue (PLAN 8.11, step 1 of the quarter-end run).

Usage: python3 -I tools/storyline_freeze.py <research_root> --round 38 --freeze 2026-12-31

Writes, in roundN/freeze/:
- FREEZE_T<nn>_<slug>.md, one pack per theme of engine/storyline_themes.json: the Desk cards and
  checked claims that match the theme's keywords, the readings of official datasets, the Desk's open
  questions in words only, Landscape paragraphs, and the dated calendar items of the theme
- FREEZE_SHARED.md, a shorter pack for the blind seats, who price every theme
- CALENDAR.md, the dated calendar items from the Desk's open questions, month by month
- freeze_index.json, what went into each pack, with counts

No Desk odds and no market prices go into a pack: sentences that carry odds, chances, or a prediction
market's price are dropped, and open questions are listed without their numbers (R-BLIND-FIRST).
Items dated after the freeze date are left out, except readings of data for periods up to the
freeze that were read in the two days after it, which are marked.
"""
import csv, json, re, sys
from pathlib import Path

args = sys.argv[1:]
root = Path(args[0])
N = int(args[args.index("--round") + 1])
FREEZE = args[args.index("--freeze") + 1]
out = root / f"round{N}" / "freeze"
out.mkdir(parents=True, exist_ok=True)
T = json.loads((root / "engine/storyline_themes.json").read_text(encoding="utf-8"))["themes"]

ODDS = re.compile(r"\b\d{1,3} in 100\b|\bodds\b|\bchance\b|\bchances\b|\bprobabilit|\bDesk (gives|puts|sets|rates|keeps|moves|cuts|raises)\b|"
                  r"\bKalshi\b|\bPolymarket\b|\bprediction market|\bmarkets? (price|prices|priced|put|gave|give)\b|\bbet\b|\bbetting\b|"
                  r"\blikely \(\d|\b\d{1,2} ?(percent|%) (likely|chance)|\bS[1-4] (at|to|from) \d|\bforecast record\b|\bBrier\b|"
                  r"\bDesk (says|said|thinks|expects|estimates|put|gave)\b|\bP\d{1,2}-\d{2,4}\b|\bscenario odds\b|"
                  r"\bpriced (at|in at|for) (about |around |roughly )?\d|\b\d{1,3} ?(percent|%) (priced|implied)\b", re.I)


def rx(words):
    """Whole-word matcher: short all-capital acronyms match with case, the rest without."""
    caps = sorted({re.escape(w) for w in words if w.isupper() and len(w) <= 4}, key=len, reverse=True)
    rest = sorted({re.escape(w) for w in words if not (w.isupper() and len(w) <= 4)}, key=len, reverse=True)
    pats = []
    if caps:
        pats.append("(?-i:" + "|".join(caps) + ")")
    if rest:
        pats.append("|".join(rest))
    return re.compile(r"(?<![A-Za-z0-9])(" + "|".join(pats) + r")(?![A-Za-z0-9])(?!-\d)", re.I)


KW = {t["t"]: rx(t["keywords"]) for t in T}


def score(t, text):
    return len({m.group(1).lower() for m in KW[t].finditer(text)})


def scrub(text):
    """Drop sentences that carry odds, chances or market prices."""
    sents = re.split(r"(?<=[.!?])\s+", " ".join(str(text).split()))
    return " ".join(s for s in sents if not ODDS.search(s)).strip()


def trim(text, n=110):
    w = text.split()
    return text if len(w) <= n else " ".join(w[:n]) + " ..."


def tables(text):
    res, cur = [], None
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cur is None:
                cur = (cells, [])
            elif not set("".join(cells)) <= set("-: "):
                cur[1].append(cells)
        elif cur is not None:
            res.append(cur)
            cur = None
    if cur is not None:
        res.append(cur)
    return res


# round dates from the PLAN log headings
plan = (root / "PLAN.md").read_text(encoding="utf-8")
rdate = {int(m.group(1)): m.group(2) for m in re.finditer(r"^### Round (\d+) \((\d{4}-\d\d-\d\d)", plan, re.M)}

# ---------- cards
cards = []
for f in sorted(root.glob("round*/r*_data.json")):
    m = re.match(r"round(\d+)$", f.parent.name)
    if not m or int(m.group(1)) < 20 or int(m.group(1)) >= N:
        continue
    rn = int(m.group(1))
    d = json.loads(f.read_text(encoding="utf-8"))
    for g in d.get("groups", []):
        for it in g.get("items", []):
            a = it.get("a") or []
            body = scrub(" ".join(str(x) for x in (a if isinstance(a, list) else [a])))
            q = scrub(it.get("q", ""))
            if not (q or body):
                continue
            cards.append({"id": it.get("id", "?"), "round": rn, "date": rdate.get(rn, ""), "status": it.get("s", ""), "q": q, "a": body})

# ---------- claims from lane tables
claims = []
for f in sorted(root.glob("round*/lanes/*.md")):
    m = re.match(r"round(\d+)$", f.parent.parent.name)
    if not m or int(m.group(1)) < 20 or int(m.group(1)) >= N:
        continue
    rn = int(m.group(1))
    for head, rows in tables(f.read_text(encoding="utf-8")):
        h = [x.lower() for x in head]
        if not h or h[0] != "id":
            continue
        pick = lambda *names: next((i for i, x in enumerate(h) if any(n in x for n in names)), None)
        kc, ks, ku, kd, ka = pick("claim"), pick("status"), pick("url", "source"), pick("source date"), pick("as-of", "as of")
        for r in rows:
            if not re.match(r"R\d+[A-Z]-\d+$", r[0]):
                continue
            g = lambda k: r[k] if k is not None and k < len(r) else ""
            text = scrub(g(kc))
            if not text:
                continue
            url = re.search(r"https?://[^\s)|]+", g(ku))
            claims.append({"id": r[0], "round": rn, "claim": text, "status": g(ks), "url": url.group(0) if url else "",
                           "source_date": g(kd), "as_of": g(ka), "file": str(f.relative_to(root))})

# ---------- readings of official datasets
cat = {d["id"]: d for d in json.loads((root / "engine/data_catalog.json").read_text(encoding="utf-8"))["datasets"]}
readings = []
rf = root / "vault/data/readings.csv"
if rf.exists():
    for row in csv.DictReader(rf.open(encoding="utf-8")):
        readings.append(row)

# ---------- the Desk's open questions, words only
openq = []
cal = {}
for f in sorted(root.glob("round*/prereg.json")):
    for p in json.loads(f.read_text(encoding="utf-8")):
        if p.get("status") != "open" or "outcome" in p or str(p.get("date", "")) <= FREEZE:
            continue
        openq.append({"id": p["id"], "event": scrub(p.get("event", "")) or p.get("event", ""), "date": str(p.get("date", ""))[:10]})
        for c in p.get("calendar", []) or []:
            mm = re.match(r"\s*(\d{4}-\d\d-\d\d)\s+(.+)", str(c))
            if mm and FREEZE < mm.group(1) <= "2027-12-31":
                key = (mm.group(1), " ".join(mm.group(2).lower().split()))
                what = re.sub(r"\s*\([^)]*\)", lambda g: "" if ODDS.search(g.group(0)) else g.group(0), mm.group(2).strip())
                if ODDS.search(what):
                    what = re.split(r"[,(]", what)[0].strip()
                cal.setdefault(key, {"date": mm.group(1), "what": what, "from": []})["from"].append(p["id"])

# ---------- Landscape paragraphs
land = []
for f in sorted((root / "landscape").glob("STORY_*Q*_*.md")):
    view = f.stem.split("_")[-1].lower()
    text = f.read_text(encoding="utf-8")
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"^---.*?---", " ", text, flags=re.S)
    for para in re.split(r"\n\s*\n", text):
        p = para.strip()
        if not p or p.startswith(("#", "!", "|")) or re.match(r"^[a-z]+: ", p):
            continue
        p = scrub(p.lstrip("> "))
        if len(p.split()) >= 25:
            land.append({"view": view, "text": p})


def pick_top(items, t, key, n, min_score=2):
    scored = [(score(t, key(x)), x) for x in items]
    scored = [(s, x) for s, x in scored if s >= min_score]
    scored.sort(key=lambda sx: (-sx[0], -sx[1].get("round", 0)))
    return [x for s, x in scored[:n]]


index = {"round": N, "freeze": FREEZE, "themes": {}}
shared = [f"# Shared facts pack, storyline issue (Round {N}), frozen {FREEZE}\n",
          "For the blind seats. The Desk's checked facts, theme by theme, without any odds, chances or market prices. "
          "Each line names its Desk id and, where there is one, its source. Dates are the record's dates. Nothing here is dated after the freeze, "
          "except readings marked \"read after the freeze\", which are data for periods up to the freeze read on 1 or 2 January 2027.\n"]
for t in T:
    tn = t["t"]
    minsc = 1 if tn in (2, 3, 6, 8, 10, 12) else 2
    cs = pick_top(cards, tn, lambda x: x["q"] + " " + x["q"] + " " + x["a"], 30, minsc)
    cl = pick_top(claims, tn, lambda x: x["claim"], 70, minsc)
    rd = [r for r in readings if score(tn, " ".join([r.get("series", ""), cat.get(r.get("dataset", ""), {}).get("name", ""), r.get("note", "")])) >= 1]
    oq = pick_top(openq, tn, lambda x: x["event"], 25, 1)
    ld = pick_top(land, tn, lambda x: x["text"], 9, max(minsc, 2))
    cl_items = [c for c in cal.values() if score(tn, c["what"]) >= 1]
    lines = [f"# Freeze pack, theme {tn}: {t['name']} (Round {N}, storyline issue, frozen {FREEZE})\n",
             "What the Desk knows, from its own dated records. No odds, no chances and no market prices are in this pack, so your numbers stay blind. "
             "The model you run on was trained on data up to June 2026, so for anything after that, rely on this pack and on records you read yourself, never on memory. "
             "Every item gives its Desk id. Claims give their source link. Check a source before you build on it.\n",
             f"## 1. Desk cards ({len(cs)})\n"]
    for c in cs:
        lines.append(f"- **{c['id']}** (Round {c['round']}, {c['date']}, {c['status']}). {c['q']} {trim(c['a'], 120)}")
    lines.append(f"\n## 2. Checked claims ({len(cl)})\n")
    for c in cl:
        lines.append(f"- **{c['id']}** [{c['status']}] {trim(c['claim'], 80)} (source date {c['source_date'] or 'n/a'}, as of {c['as_of'] or 'n/a'}) {c['url']}")
    lines.append(f"\n## 3. Readings of official datasets ({len(rd)})\n")
    for r in rd:
        flag = " (read after the freeze)" if r.get("read", r.get("date", "")) > FREEZE else ""
        lines.append(f"- **{r.get('id')}** {r.get('series', '')}: {r.get('value', '')} {r.get('unit', '')}, for {r.get('period', '')} ({r.get('publisher', '')}). Status {r.get('status', '')}. Record {r.get('record', '')}{flag}")
    lines.append(f"\n## 4. The Desk's open questions in this theme, words only ({len(oq)})\n")
    lines.append("These are already registered. Do not repeat one as a new call. You may build on them.\n")
    for q in oq:
        lines.append(f"- {q['id']} (due {q['date']}): {q['event']}")
    lines.append(f"\n## 5. Landscape paragraphs, 2026 Q4 ({len(ld)})\n")
    for p in ld:
        lines.append(f"- ({p['view']} view) {trim(p['text'], 120)}")
    lines.append(f"\n## 6. Dated events in 2027 from the Desk's records ({len(cl_items)})\n")
    for c in sorted(cl_items, key=lambda x: x["date"]):
        lines.append(f"- {c['date']}: {c['what']} (from {', '.join(sorted(set(c['from']))[:3])})")
    fname = f"FREEZE_T{tn:02d}_{t['slug']}.md"
    (out / fname).write_text("\n".join(lines) + "\n", encoding="utf-8")
    index["themes"][str(tn)] = {"file": fname, "cards": len(cs), "claims": len(cl), "readings": len(rd), "open_questions": len(oq), "landscape": len(ld), "calendar": len(cl_items)}
    shared.append(f"\n## Theme {tn}: {t['name']}\n")
    for c in cs[:8]:
        shared.append(f"- {c['id']} ({c['date']}): {c['q']} {trim(c['a'], 60)}")
    for c in cl[:10]:
        shared.append(f"- {c['id']} [{c['status']}] {trim(c['claim'], 50)} {c['url']}")
    for r in rd[:6]:
        shared.append(f"- {r.get('id')} {r.get('series', '')}: {r.get('value', '')} {r.get('unit', '')}, for {r.get('period', '')} ({r.get('publisher', '')})")

(out / "FREEZE_SHARED.md").write_text("\n".join(shared) + "\n", encoding="utf-8")
cl_lines = [f"# Calendar of dated events in 2027, from the Desk's records (frozen {FREEZE})\n",
            "Each item is a date written into a registered Desk question's calendar. Experts add the forcing events of their own theme from primary sources.\n"]
month = ""
for c in sorted(cal.values(), key=lambda x: x["date"]):
    if c["date"][:7] != month:
        month = c["date"][:7]
        cl_lines.append(f"\n## {month}\n")
    tags = [str(t["t"]) for t in T if score(t["t"], c["what"]) >= 1]
    cl_lines.append(f"- {c['date']}: {c['what']} (themes {', '.join(tags) or 'none'})")
(out / "CALENDAR.md").write_text("\n".join(cl_lines) + "\n", encoding="utf-8")
index["totals"] = {"cards": len(cards), "claims": len(claims), "readings": len(readings), "open_questions": len(openq), "landscape_paragraphs": len(land), "calendar": len(cal)}
(out / "freeze_index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"freeze: {len(T)} packs, {len(cards)} cards, {len(claims)} claims, {len(readings)} readings, {len(openq)} open questions, "
      f"{len(land)} Landscape paragraphs, {len(cal)} calendar items")
for k, v in index["themes"].items():
    print(k, v)
