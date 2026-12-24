#!/usr/bin/env python3
"""Early-YES sweep: find open predictions that the Desk's own later work already shows as settled.

Usage: python3 -I tools/early_yes.py <research_root> [--top 3] [--min 3]

Why: the scorekeeper looks at a prediction only when its date arrives. A YES can happen weeks
earlier and sit unscored even when a later round wrote the fact down (P5-61: Fitch moved France's
outlook on 30 October 2026, the Desk recorded it in Round 24, the item stayed open until 24 December).

How: for each open prediction, take its key words (names, places, numbers, and the subject words
of the event). Read every Markdown file of later rounds, sentence by sentence. Score a sentence by
how many key words it holds, plus 2 for a "happened" verb (moved, raised, met, signed ...). Sentences
that only restate a prediction (an id like P5-61, "desk 7", "if", "will", "odds") are skipped.
Print the best sentences for a person to check. This only finds leads. A lead becomes a score only
after the resolution rule's own source is read (PLAN 4.6 and 6, scorekeeper card).
"""
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1])
TOP = int(sys.argv[sys.argv.index("--top") + 1]) if "--top" in sys.argv else 3
MIN = int(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 5
RESTATE = re.compile(r"\bP\d+-\d+\b|\bdesk \d+|resolution rule|\brule:|\bby 31 december\b|\bwill\b|\bwould\b|\bif\b|\bodds\b|\bpredict", re.I)
STOP = set("""a an the of to in on at by for from with and or not no yes is are be was were will would can could its it this that
these those any all one two first last more less than above below over under after before until between within into out per
than desk round market rule source sources counts count says said official officially least most new any each other
same only also still under about around share week weeks month months year years day days end start q1 q2 q3 q4 h1 h2
dec december nov november oct october jan january 2026 2027 percent pct bn billion million""".split())
HAPPENED = re.compile(r"\b(moved|move[sd]?|raised|raises|cut|cuts|lowered|held|holds|met|meet|meets|signed|announced|launched|"
                      r"published|adopted|passed|took place|happened|confirmed|issued|filed|tabled|used|invoked|reached|"
                      r"hit|crossed|fell|rose|downgraded|upgraded|revised|affirmed|removed|fired|resigned|approved|agreed|"
                      r"released|completed|swapped|exchanged|promulgated|enacted)\b", re.I)


def keywords(event):
    words = re.findall(r"[A-Za-z][A-Za-z'&.\-]+|\d[\d.,]*%?", event)
    keys = []
    for w in words:
        lw = w.lower().strip(".'-")
        if lw in STOP:
            continue
        if w[0].isdigit() and len(w) < 3 and "%" not in w:
            continue  # date pieces such as 02 or 31 match everything
        if not w[0].isdigit() and len(lw) < 3 and not (len(w) == 2 and w.isupper() and w != "US") and lw != "xi":
            continue
        if lw.endswith("'s"):
            lw = lw[:-2]
        keys.append(lw)
    return list(dict.fromkeys(keys))


def round_of(pid):
    m = re.match(r"P(\d+)-", pid)
    return int(m.group(1)) if m else 0


preds = []
for f in sorted(root.glob("round*/prereg.json")):
    for p in json.load(open(f, encoding="utf-8")) or []:
        if p.get("outcome") is None and p.get("status") not in ("void", "scored"):
            preds.append(p)

docs = []
for d in sorted(root.glob("round*")):
    m = re.match(r"round(\d+)$", d.name)
    if not m:
        continue
    n = int(m.group(1))
    for f in d.rglob("*.md"):
        text = f.read_text(encoding="utf-8", errors="replace")
        for i, sent in enumerate(re.split(r"(?<=[.!?])\s+|\n+", text)):
            if 30 < len(sent) < 700:
                docs.append((n, f.relative_to(root).as_posix(), sent.strip()))

found = 0
for p in sorted(preds, key=lambda x: x["date"]):
    keys = keywords(p["event"])
    if not keys:
        continue
    r0 = round_of(p["id"])
    hits = []
    for n, path, sent in docs:
        if n <= r0:
            continue
        if RESTATE.search(sent) or not HAPPENED.search(sent):
            continue
        low = sent.lower()
        k = sum(1 for w in keys if re.search(r"(?<![a-z0-9])" + re.escape(w) + r"(?![a-z0-9])", low))
        if k < 2:
            continue
        score = k + 2
        if score >= MIN:
            hits.append((score, n, path, sent))
    if hits:
        found += 1
        hits.sort(key=lambda h: (-h[0], -h[1]))
        print(f"\n{p['id']} (due {p['date']}, desk {p['desk']}): {p['event']}")
        print(f"  key words: {', '.join(keys[:10])}")
        seen = set()
        shown = 0
        for score, n, path, sent in hits:
            if sent in seen:
                continue
            seen.add(sent)
            print(f"  [{score}] {path}: {sent[:260]}")
            shown += 1
            if shown >= TOP:
                break
print(f"\n{len(preds)} open predictions, {found} with leads to check (min score {MIN}).")
