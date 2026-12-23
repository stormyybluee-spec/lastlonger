"""Build a Desk round's page data from the court's final file (version 5.4, from Round 26 on).

Usage: python3 -I tools/build_round.py <round number>      (run from the research root)

Reads roundNN/FINAL_RNN.md and writes roundNN/rNN_data.json (for renderRound), roundNN/prereg.json
and roundNN/DRAFT_RNN_FINAL.md (a readable copy). Checks banned characters and the price diet (PLAN 8.6).

FINAL file format (sections in this order, each starting with "## <n>."):
## 0. Lead
Title: <title>

<paragraph>

<paragraph>
## 1. Tables
### <table id> | <nav label> | <table title>
| col | col |
|---|---|
| cell | cell |
## 3. Cards
### Group: <group id> | <nav label> | <eyebrow> | <title> | <intro>
### RNN-1
- h: H0
- s: confirmed
- c: 70
- q: <question>
- a:
  1. <paragraph>
- v:
  - g: <governance>
  - b: <business>
  - p: <ordinary person>
## 4. Predictions
PNN-01. <short title>
- Event: <event>
- Resolve date: YYYY-MM-DD
- Resolution: <rule>
- Desk probability: NN percent
- Market: NN% YES (<venue, date>) or none found
- Lane: <lane id>
## 5. End
"""
import json, os, re, sys

N = int(sys.argv[1])
R = f"round{N}"
src = open(os.path.join(R, f"FINAL_R{N}.md"), encoding="utf-8").read()


def section(n):
    m = re.search(rf"^## {n}\..*?$(.*?)(?=^## \d+\.)", src, re.S | re.M)
    return m.group(1) if m else ""


def table(block):
    rows = [[x.strip() for x in l.strip().strip("|").split("|")] for l in block.splitlines() if l.startswith("|") and not re.match(r"^\|[\s:|-]+\|?$", l)]
    return rows[0], rows[1:]


lines = [l.strip() for l in section(0).strip().split("\n\n") if l.strip()]
lead = {"title": lines[0].removeprefix("Title: "), "paras": lines[1:]}

extra = []
for m in re.finditer(r"^### (.+?)\n(.*?)(?=^### |\Z)", section(1), re.S | re.M):
    tid, nav, title = [x.strip() for x in m.group(1).split("|", 2)]
    cols, rows = table(m.group(2))
    extra.append({"id": tid, "nav": nav, "eyebrow": f"Round {N} data", "title": title, "cols": cols, "rows": rows})

groups, cards = [], []
for blk in re.split(r"^(?=### )", section(3), flags=re.M):
    head = blk.split("\n", 1)[0]
    if head.startswith("### Group:"):
        gid, nav, eyebrow, title, intro = [x.strip() for x in head[len("### Group:"):].split("|", 4)]
        groups.append({"id": gid, "nav": nav, "eyebrow": eyebrow, "title": title, "intro": intro, "items": []})
    elif re.match(rf"^### R{N}-\d+\s*$", head):
        body = blk
        get = lambda k: re.search(rf"^- {k}: (.*)$", body, re.M).group(1).strip()
        a = [re.sub(r"^\s+\d+\. ", "", l) for l in body.split("- a:")[1].split("- v:")[0].splitlines() if re.match(r"^\s+\d+\. ", l)]
        v = {k: re.search(rf"^\s+- {k}: (.*)$", body, re.M).group(1).strip() for k in ("g", "b", "p")}
        it = {"id": head[4:].strip(), "mod": False, "h": get("h"), "s": get("s"), "c": int(get("c")), "q": get("q"), "a": a, "v": v}
        groups[-1]["items"].append(it)
        cards.append(it)

preds = []
for m in re.finditer(rf"^(P{N}-\d+)\. (.*?)\n(.*?)(?=^P{N}-\d+\.|\Z)", section(4), re.S | re.M):
    body = m.group(3)
    g = lambda k: (re.search(rf"^- {k}: (.*)$", body, re.M) or [None, ""])[1].strip()
    mk = re.search(r"([\d.]+)% YES", g("Market"))
    preds.append({"id": m.group(1), "event": g("Event"), "date": g("Resolve date"),
                  "desk": int(re.search(r"(\d+) percent", g("Desk probability")).group(1)),
                  "market": float(mk.group(1)) if mk else None, "market_source": g("Market") if mk else None,
                  "resolution_rule": g("Resolution"), "lane": g("Lane"), "status": "open"})
    assert re.match(r"^\d{4}-\d{2}-\d{2}$", preds[-1]["date"]), preds[-1]["id"]
if preds:
    extra.append({"id": f"r{N}-t-prereg", "nav": "New predictions", "eyebrow": f"Round {N} data", "title": "New predictions, written down before the results",
                  "cols": ["Event", "Date", "Desk", "Market", "Resolution rule"],
                  "rows": [[p["event"], p["date"], str(p["desk"]), (p["market_source"] if p["market"] is not None else "none"), p["resolution_rule"]] for p in preds]})

data = {"lead": lead, "groups": groups, "extra": extra}
json.dump(data, open(os.path.join(R, f"r{N}_data.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump(preds, open(os.path.join(R, "prereg.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

PRICE = re.compile(r"(?:US\$|\$|RM ?|€|£|¥)\s?\d|\d+(?:\.\d+)? ?(?:a barrel|per barrel|an ounce|per ounce)|\d[\d,.]*(?: (?:billion|trillion|million))? (?:dollars|euros|ringgit|reais)\b")
txt = json.dumps(data, ensure_ascii=False)
bad = [c for c in ("\u2014", "\u2013", ";") if c in txt]
diet = []
for it in cards:
    seen = len(PRICE.findall(" ".join([it["h"], it["q"], it["a"][0]])))
    tot = len(PRICE.findall(json.dumps({k: it[k] for k in ("h", "q", "a", "v")}, ensure_ascii=False)))
    if seen > 2 or tot > 5:
        diet.append((it["id"], seen, tot))
L = [f"# Round {N} final (readable copy)", "", "## " + lead["title"], ""] + lead["paras"]
for gr in groups:
    L += ["", f"## {gr['title']}", "", gr["intro"]]
    for it in gr["items"]:
        L += ["", f"### {it['id']} [{it['s']}, {it['c']}] {it['q']}", ""] + it["a"] + ["", f"- Governance: {it['v']['g']}", f"- Business: {it['v']['b']}", f"- Ordinary person: {it['v']['p']}"]
for e in extra:
    L += ["", f"## {e['title']}", "", "| " + " | ".join(e["cols"]) + " |", "|" + "---|" * len(e["cols"])] + ["| " + " | ".join(map(str, r)) + " |" for r in e["rows"]]
open(os.path.join(R, f"DRAFT_R{N}_FINAL.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"round {N}: groups {len(groups)}, items {len(cards)}, tables {len(extra)}, predictions {len(preds)}, banned {bad}, price diet over {diet}")
