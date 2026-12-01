"""Apply the Round 21 court (DEBATE_R21.md section 3) to r21_data.json, apply DESK_EDITS_FINAL.md to
site/index.html, and verify after apply. Exit 1 on any failure. Writes in place only when every step passes.

Usage: python3 -I round21/r20_apply_court.py [--remove ID ...]
  --remove  item ids (R20-n), table ids (r21-t-...) or "table:first cell" rows to delete (from section 4)."""
import json, re, sys, os

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = lambda *a: os.path.join(root, *a)
data_path, html_path = p("round21", "r21_data.json"), p("site", "index.html")
debate = open(p("round21", "DEBATE_R21.md"), encoding="utf-8").read()
sec = debate[debate.index("## 3."):]
m = re.search(r"\n## 4\.", sec)
sec = sec[:m.start()] if m else sec
s4 = debate[debate.index("## 4."):] if "## 4." in debate else ""
rm = re.search(r"### Removals\n(.*?)(?=\n### |\n## |\Z)", s4, re.S)
removals = []
for line in (rm.group(1).splitlines() if rm else []):
    line = line.strip().lstrip("-* ").strip("`")
    m1 = re.match(r"item (R21-\d+)", line)
    m2 = re.match(r"table (r21-t-[\w-]+)", line)
    m3 = re.match(r"row (r21-t-[\w-]+): (.+)", line)
    if m3: removals.append(m3.group(1) + ":" + m3.group(2).strip().strip("`"))
    elif m1: removals.append(m1.group(1))
    elif m2: removals.append(m2.group(1))
print("removals parsed:", removals)

d = json.load(open(data_path, encoding="utf-8"))
fail, news = [], []
esc = lambda s: json.dumps(s, ensure_ascii=False)[1:-1]

# 1. E edits: exact replacement inside JSON string values
edits = [(e.group(1), e.group(2), e.group(3)) for e in re.finditer(
    r"\*\*(E\d+)\*\*[^\n]*\n- old: `(.*?)`\n- new: `(.*?)`", sec, re.S)]
for eid, old, new in edits:
    s = json.dumps(d, ensure_ascii=False)
    n = s.count(esc(old))
    if n != 1:
        fail.append(f"{eid}: old text found {n} times")
        continue
    d = json.loads(s.replace(esc(old), esc(new)))
    news.append((eid, new))

# 3. removals
for rid in removals:
    hit = False
    for grp in d["groups"]:
        k = [i for i, it in enumerate(grp["items"]) if it["id"] == rid]
        if k:
            del grp["items"][k[0]]; hit = True
    if rid in [t["id"] for t in d["extra"]]:
        d["extra"] = [t for t in d["extra"] if t["id"] != rid]; hit = True
    if ":" in rid and rid.startswith("r21-t-"):
        tid, cell = rid.split(":", 1)
        t = next(x for x in d["extra"] if x["id"] == tid)
        before = len(t["rows"])
        t["rows"] = [row for row in t["rows"] if str(row[0]) != cell]
        hit = len(t["rows"]) == before - 1
    if not hit:
        fail.append(f"remove {rid}: not found exactly")

# 2. N blocks
blocks = [(e.group(1), e.group(2), json.loads(e.group(3))) for e in re.finditer(
    r"\*\*(N\d+)\*\* \|([^\n]*)\n```json\n(.*?)\n```", sec, re.S)]
for nid, how, blk in blocks:
    how = how.lower()
    g = re.search(r"add to group (r21-[\w-]+)", how)
    r = re.search(r"add (?:a )?rows? to (?:the )?table (r21-t-[\w-]+)", how)
    after = re.search(r"after (?:item )?(r21-\d+)", how)
    if r:
        t = next((x for x in d["extra"] if x["id"] == r.group(1)), None)
        if t is None:
            fail.append(f"{nid}: no table {r.group(1)}"); continue
        rows = blk if blk and isinstance(blk[0], list) else [blk]
        t["rows"].extend(rows)
    elif g:
        grp = next((x for x in d["groups"] if x["id"] == g.group(1)), None)
        if grp is None:
            fail.append(f"{nid}: no group {g.group(1)}"); continue
        if after:
            k = next(i for i, it in enumerate(grp["items"]) if it["id"].lower() == after.group(1))
            grp["items"].insert(k + 1, blk)
        else:
            grp["items"].append(blk)
    elif "add table" in how:
        d["extra"].append(blk)
    elif "add group" in how:
        d["groups"].append(blk)
    else:
        fail.append(f"{nid}: cannot read target '{how.strip()}'"); continue
    news.append((nid, json.dumps(blk, ensure_ascii=False)[:60]))

# verify after apply
s = json.dumps(d, ensure_ascii=False)
for eid, new in news:
    if eid.startswith("E") and new and esc(new) not in s:
        fail.append(f"{eid}: new text missing after apply")

# 4. front page edits
html = open(html_path, encoding="utf-8").read()
desk = open(p("round21", "DESK_EDITS_FINAL.md"), encoding="utf-8").read()
dedits = re.findall(r"\*\*(D\d+)\*\*[^\n]*\n- old: `(.*?)`\n- new: `(.*?)`", desk, re.S)
for did, old, new in dedits:
    n = html.count(old)
    if n != 1:
        fail.append(f"{did}: old text found {n} times in index.html"); continue
    html = html.replace(old, new)
for did, old, new in dedits:
    if new and new not in html:
        fail.append(f"{did}: new text missing after apply")

bad = [c for c in ("—", "–", ";") if c in json.dumps(d, ensure_ascii=False).replace("&amp;", "").replace("&nbsp;", "")]
if bad:
    fail.append(f"banned characters in data: {bad}")

print(f"E edits {len([e for e in edits])}, N blocks {len(blocks)}, removals {len(removals)}, desk edits {len(dedits)}")
if fail:
    print("FAILURES:\n  " + "\n  ".join(fail))
    sys.exit(1)
json.dump(d, open(data_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(html_path, "w", encoding="utf-8").write(html)
print("applied and verified")
