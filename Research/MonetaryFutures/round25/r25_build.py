"""Build Round 25 (Standard tier): r25_data.json, prereg.json and DRAFT_R25.md from lane R25A sections 1, 3 and 4.
Usage: python3 -I round25/r25_build.py   (run from the research root)
Checks: banned characters and the price diet (PLAN 8.6)."""
import json, os, re

here = os.path.dirname(os.path.abspath(__file__))
FINAL = os.path.join(here, "FINAL_R25.md")  # court output, same section format as the lane, wins when present
lane = open(FINAL if os.path.exists(FINAL) else os.path.join(here, "lanes", "R25A-ai.md"), encoding="utf-8").read()
FIX = {}  # card id -> list of (old, new) edits after the verifier
if os.path.exists(os.path.join(here, "r25_fixes.json")):
    FIX = json.load(open(os.path.join(here, "r25_fixes.json"), encoding="utf-8"))


def section(n):
    m = re.search(rf"^## {n}\..*?$(.*?)(?=^## \d+\.)", lane, re.S | re.M)
    return m.group(1)


cards = []
parts = re.split(r"^### (R25-\d+)\s*$", section(3), flags=re.M)
for cid, body in zip(parts[1::2], parts[2::2]):
    get = lambda k: re.search(rf"^- {k}: (.*)$", body, re.M).group(1).strip()
    a = [re.sub(r"^\s+\d+\. ", "", l) for l in body.split("- a:")[1].split("- v:")[0].splitlines() if re.match(r"^\s+\d+\. ", l)]
    v = {k: re.search(rf"^\s+- {k}: (.*)$", body, re.M).group(1).strip() for k in ("g", "b", "p")}
    it = {"id": cid, "mod": False, "h": get("h"), "s": get("s"), "c": int(get("c")), "q": get("q"), "a": a, "v": v}
    for old, new in FIX.get(cid, []):
        s = json.dumps(it, ensure_ascii=False)
        o, n = json.dumps(old, ensure_ascii=False)[1:-1], json.dumps(new, ensure_ascii=False)[1:-1]
        assert s.count(o) == 1, (cid, old[:60], s.count(o))
        it = json.loads(s.replace(o, n))
    cards.append(it)

grades = []
for l in section(1).splitlines():
    p = [x.strip() for x in l.split("|")]
    if len(p) > 5 and p[1].startswith("SRC-"):
        grades.append(["The posts (Deepshard founder)" if p[1] == "SRC-008A" else "The article (Elad Gil)", p[2], p[3], p[4]])

preds = []
for m in re.finditer(r"^P25A-(\d+)\. (.*?)\n(.*?)(?=^P25A-\d+\.|\Z)", section(4), re.S | re.M):
    body = m.group(3)
    g = lambda k: (re.search(rf"^- {k}: (.*)$", body, re.M) or [None, ""])[1].strip()
    desk = int(re.search(r"(\d+) percent", g("Desk probability")).group(1))
    mk = re.search(r"([\d.]+)% YES", g("Market"))
    date = g("Resolve date") or {"1": "2027-02-28", "2": "2027-04-15", "3": "2027-06-30", "4": "2027-03-31"}[m.group(1)]
    preds.append({"id": f"P25-0{m.group(1)}", "event": g("Event"), "date": date, "desk": desk,
                  "market": float(mk.group(1)) if mk else None, "market_source": g("Market") if mk else None,
                  "resolution_rule": g("Resolution"), "lane": "R25A", "status": "open"})

LEAD = re.search(r"^## 0\. Lead\s*$(.*?)(?=^## )", lane, re.S | re.M)
lead = {"title": "Is Nvidia dying, and can money buy work? An X post and an AI article, checked",
        "paras": [
            "The owner shared two things from X: posts by the founder of a small chip company, Deepshard, saying \"Nvidia slowly dies\" and custom AI chips are coming, and a long article by investor Elad Gil, \"AI 10X acceleration in 2027\", which he calls musings, many probably wrong. Both are kept whole in the Vault (sources SRC-008A and SRC-008B). Each claim was checked and graded, the same way as the G20 speeches.",
            "The short answer: Nvidia is not dying. Its data-centre sales more than doubled in a year. But chips made by the big tech firms for themselves are growing faster, from a smaller base. The article's dated facts mostly hold. Its biggest claims, that every person now has a nation-state's hacking power and that open AI models are two to three quarters behind, go further than the evidence.",
            "For the Desk's central question, the main point is this: AI work is bought in dollars, and its price falls by most of its value each year. That makes compute a cost, like electricity, not a new kind of money. For Malaysia, cheap power is not the whole story: Johor leads Southeast Asia in data centres although its power is not the cheapest, and the government plans to bill unused reserved power in full."]}

data = {"lead": lead,
        "groups": [{"id": "r25-ai", "nav": "AI chips and money", "eyebrow": "Round 25, lane R25A",
                    "title": "An X post and an AI article, read with salt",
                    "intro": "A founder praising his own chip and an investor's forecasts are claims by interested parties. The cards below say which parts hold.",
                    "items": cards}],
        "extra": [
            {"id": "r25-t-grades", "nav": "Claims checked", "eyebrow": "Round 25 data", "title": "What the post and the article said, and what other sources show",
             "cols": ["Source", "Claim", "Grade", "What other sources show"], "rows": grades},
            {"id": "r25-t-prereg", "nav": "New predictions", "eyebrow": "Round 25 data", "title": "New predictions, written down before the results",
             "cols": ["Event", "Date", "Desk", "Market", "Resolution rule"],
             "rows": [[p["event"], p["date"], str(p["desk"]), (f"{p['market']:g} (Polymarket)" if p["market"] is not None else "none"), p["resolution_rule"]] for p in preds]}]}

if LEAD:
    lines = [l.strip() for l in LEAD.group(1).strip().split("\n\n") if l.strip()]
    lead = {"title": lines[0].removeprefix("Title: "), "paras": lines[1:]}
    data["lead"] = lead
SEAT = re.search(r"^## 2b\. Seat table\s*$(.*?)(?=^## )", lane, re.S | re.M)
if SEAT:
    rows = [[x.strip() for x in l.strip().strip("|").split("|")] for l in SEAT.group(1).splitlines() if l.startswith("|") and "---" not in l]
    data["extra"].insert(1, {"id": "r25-t-seat", "nav": "Who gains", "eyebrow": "Round 25 data", "title": "Who gains and who pays as custom AI chips and data centres grow", "cols": rows[0], "rows": rows[1:]})
json.dump(data, open(os.path.join(here, "r25_data.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump(preds, open(os.path.join(here, "prereg.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

PRICE = re.compile(r"(?:US\$|\$|RM ?|€|£|¥)\s?\d|\d+(?:\.\d+)? ?(?:a barrel|per barrel|an ounce|per ounce)|\d[\d,.]*(?: (?:billion|trillion|million))? (?:dollars|euros|ringgit|reais)\b")
txt = json.dumps(data, ensure_ascii=False)
bad = [c for c in ("\u2014", "\u2013", ";") if c in txt]
diet = []
for it in cards:
    seen = len(PRICE.findall(" ".join([it["h"], it["q"], it["a"][0]])))
    tot = len(PRICE.findall(json.dumps({k: it[k] for k in ("h", "q", "a", "v")}, ensure_ascii=False)))
    if seen > 2 or tot > 5:
        diet.append((it["id"], seen, tot))
L = ["# Round 25 draft (readable copy)", "", "## " + lead["title"], ""] + lead["paras"]
for it in cards:
    L += ["", f"### {it['id']} [{it['s']}, {it['c']}] {it['q']}", ""] + it["a"] + ["", f"- Governance: {it['v']['g']}", f"- Business: {it['v']['b']}", f"- Ordinary person: {it['v']['p']}"]
for e in data["extra"]:
    L += ["", f"## {e['title']}", "", "| " + " | ".join(e["cols"]) + " |", "|" + "---|" * len(e["cols"])] + ["| " + " | ".join(map(str, r)) + " |" for r in e["rows"]]
open(os.path.join(here, "DRAFT_R25.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"items {len(cards)}, claims {len(grades)}, predictions {len(preds)}, banned {bad}, price diet over {diet}")
