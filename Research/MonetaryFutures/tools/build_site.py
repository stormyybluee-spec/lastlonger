"""Inject the latest data files into site/index.html between their markers.

Usage: python3 -I tools/build_site.py <research_root>
Each block is optional: a missing file leaves the block as null or {}.
LEARN and ODDS merge every matching file so new rounds only add files.
"""
import json, sys, pathlib, subprocess, datetime, re

root = pathlib.Path(sys.argv[1])
# the quarter log is rebuilt on every site build, so new work lands in its quarter by itself
subprocess.run([sys.executable, "-I", str(root / "tools" / "build_quarters.py"), str(root)], check=True)
# the Landscape story is parsed and every number in it is traced to a Desk card; one untraced number stops the build
subprocess.run([sys.executable, "-I", str(root / "tools" / "build_landscape.py"), str(root)], check=True)
page = root / "site" / "index.html"
s = page.read_text()

def load(rel):
    f = root / rel
    return json.loads(f.read_text()) if f.exists() else None

def merged(rels):
    out = {}
    for r in rels:
        d = load(r)
        if d: out.update(d)
    return out

blocks = [
    ("ROUND2_DATA", "R2", load("round2/r2_data.json")),
    ("ROUND3_DATA", "R3", load("round3/r3_data.json")),
    ("DECODE_DATA", "DC", (lambda d, w: (d and w and d.update(groups=[g for g in d["groups"] if g["id"] != w["id"]] + [w])) or d)(load("round3/dc_data.json"), load("round3/wif_group.json"))),
    ("ROUND4_DATA", "R4", load("round4/r4_data.json")),
    ("ROUND5_DATA", "R5", load("round5/r5_data.json")),
    ("ROUND20_DATA", "R20", load("round20/r20_data.json")),
    ("ROUND21_DATA", "R21", load("round21/r21_data.json")),
    ("ROUND23_DATA", "R23", load("round23/r23_data.json")),
    ("ROUND24_DATA", "R24", load("round24/r24_data.json")),
    ("ROUND25_DATA", "R25", load("round25/r25_data.json")),
    ("ROUND26_DATA", "R26", load("round26/r26_data.json")),
    ("ROUND27_DATA", "R27", load("round27/r27_data.json")),
    ("ROUND28_DATA", "R28", load("round28/r28_data.json")),
    ("ROUND29_DATA", "R29", load("round29/r29_data.json")),
    ("ROUND30_DATA", "R30", load("round30/r30_data.json")),
    ("ROUND31_DATA", "R31", load("round31/r31_data.json")),
    ("ROUND32_DATA", "R32", load("round32/r32_data.json")),
    ("ROUND33_DATA", "R33", load("round33/r33_data.json")),
    ("ROUND34_DATA", "R34", load("round34/r34_data.json")),
    ("ROUND35_DATA", "R35", load("round35/r35_data.json")),
    ("ROUND36_DATA", "R36", load("round36/r36_data.json")),
    ("LEARN_DATA", "LEARN", merged(["site/learn101.json", "site/r3_learn.json", "site/dc_learn.json", "site/r4_learn.json", "site/r5_learn.json"])),
    # every site/*_odds.json is merged, so a new round only adds its own file (the round gate checks plausible cards have one)
    ("ODDS_DATA", "ODDS", merged(sorted(str(p.relative_to(root)) for p in (root / "site").glob("*_odds.json")))),
    ("RULEBOOK_DATA", "RULEBOOK", load("site/rulebook.json")),
    ("LANDSCAPE_DATA", "LANDSCAPE", load("site/landscape.json")),
    ("LANDSCAPE_V1_DATA", "LANDSCAPE_V1", load("site/landscape_v1.json")),
    ("QUARTERS_DATA", "QUARTERS", load("quarters.json")),
    # the curiosity seat's runs (PLAN 8.10): side notes, finds added to the stack and open questions, shown under Evidence
    ("CURIOSITY_DATA", "CURIOSITY", load("vault/curiosity.json")),
]
for marker, name, data in blocks:
    a, b = f"/* {marker}_START */", f"/* {marker}_END */"
    i, j = s.index(a), s.index(b)
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    s = s[:i] + a + f"\nconst {name} = {js};\n" + s[j:]
    print(f"{name}: {'set' if data else 'empty'}")
# the Landscape's own stylesheet and engine are kept as files and copied in whole
for marker, rel in (("LANDSCAPE_CSS", "site/landscape.css"), ("LANDSCAPE_ENGINE", "site/landscape_engine.js")):
    body = (root / rel).read_text(encoding="utf-8").rstrip()
    low = body.lower()
    if "</style" in low or "</script" in low or "_START */" in body or "_END */" in body:
        sys.exit(f"{rel}: holds a closing tag or a build marker, which would break the page")
    a, b = f"/* {marker}_START */", f"/* {marker}_END */"
    i, j = s.index(a), s.index(b)
    s = s[:i] + a + "\n" + body + "\n" + s[j:]
    print(f"{marker}: {len(body)} characters")
page.write_text(s)

# The six header figures are typed by hand, so the build warns when they fall behind.
# The header once kept November figures for a month after the Fed moved (REQ-027).
today = datetime.datetime.now(datetime.timezone.utc).date()
m = re.search(r"Facts as of <b>(\d{4}-\d{2}-\d{2})</b>", s)
if m:
    asof = datetime.date.fromisoformat(m.group(1))
    if (today - asof).days > 21:
        print(f"WARNING header: facts as of {asof}, {(today - asof).days} days old. Refresh the six figures from the Desk's newest cards")
    n = re.search(r"Next refresh <b>FOMC (\d{2})-(\d{2})</b>", s)
    if n:
        due = datetime.date(asof.year, int(n.group(1)), int(n.group(2)))
        if due < asof:
            due = due.replace(year=due.year + 1)
        if today > due:
            print(f"WARNING header: the next refresh date ({due}) has passed")
odds = ((load("quarters.json") or {}).get("odds_now") or {}).get("H0", {})
for label, key in (("Dollar road, 2028", "S1"), ("Reset risk, 2028", "S4")):
    h = re.search(re.escape(label) + r"</dt><dd>(\d+)%</dd>", s)
    if h and key in odds and int(h.group(1)) != odds[key]:
        print(f"WARNING header: {label} shows {h.group(1)}% but the Desk's odds are {odds[key]}% (round3/scen.json)")
