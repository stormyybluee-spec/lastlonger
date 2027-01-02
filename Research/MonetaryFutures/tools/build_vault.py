"""Build the Vault: check it, link it, sweep it for rule changes, and write its index.

Usage: python3 -I tools/build_vault.py <research_root> [--date YYYY-MM-DD]

The Vault (vault/) is the background store of the Intelligence stack (PLAN 8.6, version 5.3).
It keeps what the reading pages leave out:
  vault/requests/      every owner request, verbatim, plus index.json (asks, where it landed, what was left out)
  vault/sources/       every pasted source (transcripts, chats), whole, with a hash, plus index.json
  vault/prices/observations.csv   every price reading with venue, session and kind (PLAN 4.8 Lens 4)
  vault/decisions.jsonl           every court decision with the rules and plan version it relied on
  vault/rules.json                every rule with the version and date it began and each later change
  vault/rechecks.jsonl            re-checks done after a rule change (clears a sweep flag)
  vault/leads.jsonl               leads from X waiting for a round to read their record (PLAN 5.10). Leads, never evidence
  vault/data/readings.csv         every number read from an official dataset, with its record file, tier and depth (REQ-039)
  engine/data_catalog.json        the datasets the Desk should read (REQ-037, REQ-038). Each becomes a dataset node
This script reads those, plus claims.json and every round's prereg.json, and writes:
  vault/graph.json     nodes and typed links between them (tools/ask_vault.py reads this)
  vault/INDEX.md       counts, open carry-over items, the rule-change sweep, the price diet check, latest prices
It exits with code 1 if a check fails (a broken link, a bad price row, a changed source file).
"""
import csv, json, re, sys, hashlib, pathlib, datetime

args = sys.argv[1:]
root = pathlib.Path(args[0])
TODAY = args[args.index("--date") + 1] if "--date" in args else datetime.date.today().isoformat()
V = root / "vault"
errors, warnings = [], []
nodes, edges = {}, []


def node(nid, kind, text, file="", **extra):
    nodes[nid] = {"id": nid, "type": kind, "text": text, "file": file, **extra}


def link(a, rel, b):
    edges.append({"from": a, "rel": rel, "to": b})


def round_of(path):
    m = re.match(r"(round\d+)", path)
    return m.group(1) if m else None


# rounds
for d in sorted(root.glob("round*")):
    if not d.is_dir():
        continue
    title = d.name
    for pat in ("FRAME_R*.md", "DEBATE_R*.md", "*.md"):
        fs = sorted(d.glob(pat))
        if fs:
            first = fs[0].read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
            title = first or title
            break
    node(d.name, "round", title, str(d.relative_to(root)))
for pv in ("plan-5.2", "plan-5.3"):
    node(pv, "round", "Plan upgrade to version " + pv[5:], "PLAN.md")
# long-form pages built through the same flow as rounds (REQ-023): decisions can name them as their round
for lid, title, rel in (("landscape-2", "Landscape version 2: the whole 2026 Q4 evidence stack told as one story (replaced by version 3, kept in the archive)", "landscape/archive/STORY_2026Q4_v2.md"),
                        ("landscape-3", "Landscape version 3: the 2026 Q4 evidence in three views (government, business, retail) on the same twelve themes", "landscape/STORY_2026Q4_GOV.md")):
    if (root / rel).exists():
        node(lid, "round", title, rel)
# the six figures at the top of the page, refreshed from Desk records between rounds (REQ-027)
node("page-header", "round", "The six header figures at the top of the page, refreshed from the Desk's newest cards and Vault price records", "site/index.html")
# the Desk browse list: a Sheet a browsing chat fills in with the pages the machine cannot open (REQ-028)
node("page-browse", "round", "The Desk browse list: a Sheet that a Claude chat with a real browser fills in with the pages the Desk's machine cannot open (PLAN 8.7)", "vault/blocked.jsonl")
# the X evidence capture: a Sheet a browsing chat fills with posts the owner sends from X. Its curiosity lines are leads (REQ-034)
node("page-xev", "round", "The X evidence capture: a Sheet that a Claude chat with a real browser fills with posts the owner sends from X. Its curiosity lines are read in as leads, never as evidence (PLAN 5.10)", "vault/leads.jsonl")
# plan version 7.0 is proposed and not in force (REQ-031). Its phases run one at a time on the owner's yes, so their decisions name it
node("plan-7.0", "plan_version", "Plan version 7.0, proposed and not in force: seven phases on spotting a coming break early. Phase 1, the 2008 case file, ran on the owner's yes of 27 December 2026 (REQ-031, PLAN.md round log)", "PLAN.md")

# requests
reqs = json.loads((V / "requests" / "index.json").read_text(encoding="utf-8"))
for r in reqs:
    f = V / "requests" / (r["id"] + ".md")
    if not f.exists():
        errors.append(f"request file missing: {f}")
    node(r["id"], "request", r["title"] + ". Asks: " + " / ".join(r["asks"]) + ". Left out: " + " / ".join(r["left_out"]),
         str(f.relative_to(root)), date=r["date"], status=r["status"], left_out=r["left_out"])
    for rd in r["rounds"]:
        link(r["id"], "fed", rd)

# sources (with integrity check)
for s in json.loads((V / "sources" / "index.json").read_text(encoding="utf-8")):
    f = root / s["file"]
    if not f.exists():
        errors.append(f"source file missing: {s['file']}")
        continue
    body = f.read_text(encoding="utf-8").split("\n---\n\n", 1)[1].rstrip("\n")
    if hashlib.sha256(body.encode()).hexdigest()[:16] != s["sha256_16"]:
        errors.append(f"source changed since it was stored (hash mismatch): {s['file']}")
    node(s["id"], "source", s["title"] + " " + s["link"], s["file"], date=s["received"][:10])
    link(s["request"], "contains", s["id"])

# rules
rules = {r["id"]: r for r in json.loads((V / "rules.json").read_text(encoding="utf-8"))}
for r in rules.values():
    hist = " / ".join(f"{c['version']} {c['date']}: {c['what']}" for c in r["changes"])
    node(r["id"], "rule", r["name"] + (". Changed: " + hist if hist else ""), r["where"],
         since=r["introduced"]["date"], version=r["introduced"]["version"], status=r["status"])

# claims and predictions
claims = json.loads((root / "claims.json").read_text(encoding="utf-8"))["claims"]
for c in claims:
    nid = c["id"] if c["id"] not in nodes else c["id"] + "@" + c["file"]
    node(nid, "claim", c["claim"], c["file"], status=c["status"], as_of=c["as_of"])
    rd = round_of(c["file"])
    if rd:
        link(nid, "in", rd)
for f in sorted(root.glob("round*/prereg.json")):
    for p in json.loads(f.read_text(encoding="utf-8")):
        node(p["id"], "prediction", p["event"], str(f.relative_to(root)), date=p["date"], status=p.get("status", ""))
        link(p["id"], "in", f.parent.name)

# prices
KINDS = {"settle", "close", "intraday", "fix", "assessment", "monthly_avg", "retail_avg", "claim"}
STATUS = {"single", "confirmed", "conflicting", "claim-unverified", "claim-confirmed", "claim-contradicted"}
prices = list(csv.DictReader(open(V / "prices" / "observations.csv", encoding="utf-8")))
ids = {p["id"] for p in prices}
for p in prices:
    where = f"price {p['id']}"
    for k in ("id", "instrument", "value", "unit", "kind", "as_of", "round", "status"):
        if not p.get(k):
            errors.append(f"{where}: empty {k}")
    if p["kind"] not in KINDS:
        errors.append(f"{where}: kind '{p['kind']}' not one of {sorted(KINDS)}")
    if p["status"] not in STATUS:
        errors.append(f"{where}: status '{p['status']}' not one of {sorted(STATUS)}")
    if p["kind"] != "claim" and p["kind"] != "assessment" and not p["venue"]:
        errors.append(f"{where}: a market reading needs a venue")
    if p["kind"] != "assessment" and not p["source_url"]:
        warnings.append(f"{where}: no source URL")
    if p["confirms"] and p["confirms"] not in ids:
        errors.append(f"{where}: confirms unknown id {p['confirms']}")
    node(p["id"], "price", f"{p['instrument']} {p['value']} {p['unit']}, {p['kind']}, {p['venue']} {p['session']}, as of {p['as_of']}. {p['note']}",
         "vault/prices/observations.csv", as_of=p["as_of"], status=p["status"])
    link(p["id"], "in", "round" + p["round"])
    if p["confirms"]:
        link(p["id"], "confirms", p["confirms"])

# datasets (engine/data_catalog.json) and the official data readings taken from them (vault/data/readings.csv, REQ-039)
cf = root / "engine" / "data_catalog.json"
catalog = json.loads(cf.read_text(encoding="utf-8"))["datasets"] if cf.exists() else []
for c in catalog:
    if c["id"] in nodes:
        errors.append(f"dataset {c['id']}: id already used by another node")
    node(c["id"], "dataset", f"{c['name']} ({c['publisher']}, tier {c['tier']}, {c['cadence']}). {c['shows']}", "engine/data_catalog.json", tier=c["tier"])
RKEYS = ("id", "dataset", "series", "value", "unit", "period", "released", "publisher", "source_url", "record", "cell", "how", "tier", "depth", "status", "round")
RSTATUS = {"read", "computed", "second-hand", "lead"}
rf = V / "data" / "readings.csv"
readings = list(csv.DictReader(open(rf, encoding="utf-8"))) if rf.exists() else []
for x in readings:
    where = f"reading {x['id']}"
    for k in RKEYS:
        if not x.get(k):
            errors.append(f"{where}: empty {k}")
    if x["dataset"] not in {c["id"] for c in catalog}:
        errors.append(f"{where}: dataset {x['dataset']} is not in engine/data_catalog.json")
    if x["status"] not in RSTATUS:
        errors.append(f"{where}: status '{x['status']}' not one of {sorted(RSTATUS)}")
    if not (root / x["record"]).exists():
        errors.append(f"{where}: record file {x['record']} missing")
    if re.match(r"T[01]", x["tier"]) and x["depth"] not in ("D2", "D3"):
        errors.append(f"{where}: a T0 or T1 reading needs depth D2 or D3 (R-DEPTH)")
    if x["status"] in ("second-hand", "lead") and re.match(r"T[012]", x["tier"]):
        errors.append(f"{where}: a second-hand reading or a lead is tiered T3 or below until its record is read")
    node(x["id"], "reading", f"{x['series']}: {x['value']} {x['unit']}, for {x['period']} ({x['publisher']}, released {x['released']}, {x['status']}, {x['tier']} {x['depth']}). {x['note']}",
         "vault/data/readings.csv", date=x["released"], status=x["status"], url=x["source_url"])
    link(x["id"], "reads", x["dataset"])
    link(x["id"], "in", "round" + x["round"])

# rounds reserved in the plan but not yet run (PLAN.md section 10)
for r, why in (("round19", "Level 3 chapter, the gate"), ("round22", "Level 3 chapter, the lever")):
    if r not in nodes:
        node(r, "round", f"Reserved, not yet run: {why}", "PLAN.md", status="reserved")

# decisions
decisions = [json.loads(l) for l in (V / "decisions.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
for d in decisions:
    node(d["id"], "decision", d["decision"] + ". Why: " + d["why"], "vault/decisions.jsonl", date=d["date"], plan_version=d["plan_version"])
    rnd = str(d["round"]) if str(d["round"]).startswith(("round", "plan-", "landscape-", "page-")) else "round" + str(d["round"])
    if rnd.startswith("plan-") and rnd not in nodes:
        node(rnd, "plan_version", f"Plan upgrade to version {rnd[5:]} (PLAN.md round log)", "PLAN.md")
    link(d["id"], "in", rnd)
    for r in d["rules"]:
        if r not in rules:
            errors.append(f"decision {d['id']}: unknown rule {r}")
        link(d["id"], "relied_on", r)
    for i in d["inputs"]:
        if re.match(r"(VF|RT)[A-Z0-9]*-[A-Z]?\d+$", i):  # review items are only unique inside their round
            rid = f"{rnd}/{i}"
            if rid not in nodes:
                txt = ""
                for f in sorted((root / rnd).glob("VERIFY*.md")) + sorted((root / rnd).glob("REDTEAM*.md")):
                    m = re.search(r"^\|\s*" + re.escape(i) + r"\s*\|(.*)$", f.read_text(encoding="utf-8"), re.M)
                    if m:
                        txt, src = m.group(1)[:400], str(f.relative_to(root))
                        break
                node(rid, "review", txt or f"review item {i}", src if txt else rnd)
                link(rid, "in", rnd)
            i = rid
        link(d["id"], "used", i)

# blocked sources (PLAN 8.7)
if (V / "blocked.jsonl").exists():
    for l in (V / "blocked.jsonl").read_text(encoding="utf-8").splitlines():
        if l.strip():
            b = json.loads(l)
            node(b["id"], "blocked_source", b["what"] + ". " + b.get("secondary", ""), "vault/blocked.jsonl", status=b["status"], url=b["url"])
            if b.get("request"):
                link(b["request"], "waits_on", b["id"])

# leads from X (PLAN 5.10, REQ-034): questions to ask a record, never evidence. A round reads the record before anything enters the stack
LEAD_SORTS = {"FIT candidate", "SIDE", "OPEN"}
LEAD_STATUS = {"queued", "probed", "read", "closed"}
LEAD_FIELDS = ("id", "post", "post_link", "signal", "says", "question", "deck", "record", "sort", "theme", "status", "route", "added", "source", "request", "decision")
leads = []
if (V / "leads.jsonl").exists():
    for i, l in enumerate((V / "leads.jsonl").read_text(encoding="utf-8").splitlines(), 1):
        if not l.strip():
            continue
        q = json.loads(l)
        miss = [k for k in LEAD_FIELDS if not q.get(k)]
        if miss:
            errors.append(f"lead line {i} ({q.get('id', '?')}) lacks {', '.join(miss)}")
            continue
        if q["sort"] not in LEAD_SORTS or q["status"] not in LEAD_STATUS:
            errors.append(f"lead {q['id']}: sort must be one of {sorted(LEAD_SORTS)} and status one of {sorted(LEAD_STATUS)}")
        if q["id"] in nodes:
            errors.append(f"lead id {q['id']} is already used by another node")
        leads.append(q)
        if q["status"] == "probed" and not (q.get("run") and q.get("probe") and q.get("outcome")):
            errors.append(f"lead {q['id']}: a probed lead names its run, probe and outcome (vault/curiosity.json)")
        node(q["id"], "lead", f"Lead, not evidence ({q['sort']}, {q['theme']}, from {q['post']} on X): {q['says']} Question: {q['question']} Record to read: {q['record']}"
             + (f" Probed in {q['run']} ({q['probe']}): {q['outcome']}" if q.get("probe") else ""),
             "vault/leads.jsonl", status=q["status"], date=q["added"], url=q["post_link"])
        link(q["source"], "contains", q["id"])

# plan versions named by requests or decisions
for e in edges:
    for end in (e["from"], e["to"]):
        if str(end).startswith("plan-") and end not in nodes:
            node(end, "plan_version", f"Plan upgrade to version {end[5:]} (PLAN.md round log)", "PLAN.md")

# dangling links
for e in edges:
    for end in (e["from"], e["to"]):
        if end not in nodes:
            warnings.append(f"link to unknown node {end} ({e['from']} {e['rel']} {e['to']})")

# rule-change sweep
done = set()
rc = V / "rechecks.jsonl"
if rc.exists():
    for l in rc.read_text(encoding="utf-8").splitlines():
        if l.strip():
            x = json.loads(l)
            done.add((x["decision"], x["rule"], x["change_date"]))
flags = []
for d in decisions:
    for rid, r in rules.items():
        if r["status"].startswith("proposed"):  # not in force until the owner says yes, so it cannot change a ruling
            continue
        relied = rid in d["rules"]
        if relied:
            for c in r["changes"]:
                if c["date"] > d["date"] and (d["id"], rid, c["date"]) not in done:
                    flags.append((d, rid, c["date"], f"rule changed in version {c['version']}: {c['what']}"))
        elif r["introduced"]["date"] > d["date"] and set(r["scope"]) & set(d["scope"]) \
                and (d["id"], rid, r["introduced"]["date"]) not in done:
            flags.append((d, rid, r["introduced"]["date"], f"new rule since the decision ({r['name']}), same scope"))

# price diet on the Desk data files
PRICE = re.compile(r"(?:US\$|\$|RM ?|€|£|¥)\s?\d|\d+(?:\.\d+)? ?(?:a barrel|per barrel|an ounce|per ounce)|\d[\d,.]*(?: (?:billion|trillion|million))? (?:dollars|euros|ringgit|reais)\b")
diet = []
for f in sorted(root.glob("round*/r*_data.json")):
    data = json.loads(f.read_text(encoding="utf-8"))
    for g in data.get("groups", []):
        for it in g.get("items", []):
            a = it.get("a") or [""]
            seen = len(PRICE.findall(" ".join([str(it.get("h", "")), str(it.get("q", "")), str(a[0])])))
            total = len(PRICE.findall(json.dumps({k: it.get(k) for k in ("h", "q", "a", "v")}, ensure_ascii=False)))
            if seen > 2 or total > 5:
                diet.append((str(f.relative_to(root)), it.get("id", "?"), seen, total))

# write graph and index
(V / "graph.json").write_text(json.dumps({"built": TODAY, "nodes": list(nodes.values()), "edges": edges}, indent=0, ensure_ascii=False), encoding="utf-8")
count = {}
for n in nodes.values():
    count[n["type"]] = count.get(n["type"], 0) + 1
L = [f"# The Vault: index (built {TODAY})", "",
     "Built by tools/build_vault.py. Do not edit by hand. Ask the Vault with `python3 -I tools/ask_vault.py . \"your question\"`.", "",
     "## What is stored", "", "| kind | count |", "|---|---|"]
L += [f"| {k} | {v} |" for k, v in sorted(count.items())]
L += [f"| links | {len(edges)} |", "", "## Open carry-over from owner requests (what was asked but not yet done)", ""]
for r in reqs:
    if r["status"] != "done" and r["left_out"]:
        L.append(f"- {r['id']} ({r['date']}, {r['title']}): " + " / ".join(r["left_out"]))
bf = V / "blocked.jsonl"
blocked = [json.loads(l) for l in bf.read_text(encoding="utf-8").splitlines() if l.strip()] if bf.exists() else []
L += ["", "## Waiting on the owner: sources a tool could not open (PLAN 8.7)", ""]
L += [f"- {b['id']} ({b['status']}): {b['what']}. Ask: {b['ask_owner']}" for b in blocked if b["status"].startswith("waiting")] or ["None."]
L += ["", "## Leads waiting for a round (vault/leads.jsonl, PLAN 5.10)", "",
      "Leads from posts on X, not evidence. Nothing here is a Desk finding. A round reads the record first, and only what the record says can enter the stack.", ""]
if leads:
    waiting = [q for q in leads if q["status"] == "queued"]
    by = {k: sum(1 for q in waiting if q["sort"] == k) for k in ("FIT candidate", "OPEN", "SIDE")}
    probed = [q for q in leads if q["status"] == "probed"]
    L.append(f"{len(leads)} leads, {len(waiting)} waiting: {by['FIT candidate']} FIT candidates (sent to the collection manager), {by['OPEN']} OPEN, {by['SIDE']} SIDE. "
             f"{len(probed)} probed by the curiosity seat ({', '.join(q['id'] + ' in ' + q['probe'] for q in probed) or 'none'}, see vault/curiosity.json). Records the waiting FIT candidates point to:")
    L.append("")
    L += [f"- {q['id']} ({q['theme']}): {q['record']}" for q in waiting if q["sort"] == "FIT candidate"]
else:
    L.append("None.")
L += ["", "## Rule-change sweep: decisions to re-check", "",
      "A flag means a rule this decision relied on has changed since, or a new rule now covers the same ground. "
      "Re-check the decision under today's rules, then add a line to vault/rechecks.jsonl to clear the flag.", ""]
if flags:
    L += ["| decision | made | rule | since | why flagged |", "|---|---|---|---|---|"]
    L += [f"| {d['id']} | {d['date']} (plan {d['plan_version']}) | {rid} | {cd} | {why} |" for d, rid, cd, why in flags]
else:
    L.append("None.")
L += ["", "## Price diet check (PLAN 8.6: at most two prices or money figures in the visible part of a Desk card, five in the whole card)", "",
      "Cards made before version 5.3 are listed so they can be slimmed when next touched.", ""]
L += [f"- {f} item {i}: {a} visible, {b} in the whole card" for f, i, a, b in diet] or ["All Desk cards pass."]
if readings:
    swept = sorted({x["dataset"] for x in readings})
    t1 = [c["id"] for c in catalog if c["tier"] == 1]
    L += ["", "## Official data readings (vault/data/readings.csv, REQ-039)", "",
          f"{len(readings)} readings from {len(swept)} of the {len(catalog)} catalog datasets ({sum(1 for c in t1 if c in swept)} of {len(t1)} Tier 1). "
          + ", ".join(f"{sum(1 for x in readings if x['status'] == s)} {s}" for s in ("read", "computed", "second-hand", "lead"))
          + ". A second-hand reading comes from a report that quotes the record, and a lead waits for its record to be read.", "",
          "| dataset | series | value | for | status | tier, depth | id |", "|---|---|---|---|---|---|---|"]
    L += [f"| {x['dataset']} | {x['series']} | {x['value']} {x['unit']} | {x['period']} | {x['status']} | {x['tier']} {x['depth']} | {x['id']} |" for x in readings]
L += ["", "## Latest reading per instrument", "", "| instrument | value | kind | venue | as of | status | id |", "|---|---|---|---|---|---|---|"]
latest = {}
for p in prices:
    if p["kind"] == "claim":
        continue
    if p["instrument"] not in latest or p["as_of"] >= latest[p["instrument"]]["as_of"]:
        latest[p["instrument"]] = p
L += [f"| {p['instrument']} | {p['value']} {p['unit']} | {p['kind']} | {p['venue']} | {p['as_of']} | {p['status']} | {p['id']} |" for p in sorted(latest.values(), key=lambda x: x["instrument"])]
if warnings:
    L += ["", "## Warnings", ""] + [f"- {w}" for w in warnings]
(V / "INDEX.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"vault: {len(nodes)} nodes, {len(edges)} links, {len(flags)} re-check flags, {len(diet)} price-diet warnings, {len(warnings)} warnings")
if errors:
    print("ERRORS:\n" + "\n".join(errors))
    sys.exit(1)
