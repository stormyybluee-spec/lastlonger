"""Ask the Vault before doing new research (PLAN 8.6, rule R-VAULT-FIRST).

Usage:
  python3 -I tools/ask_vault.py <research_root> "words to look for"     best matches, each with its links
  python3 -I tools/ask_vault.py <research_root> --id P23-01              one item and everything linked to it
  python3 -I tools/ask_vault.py <research_root> --text "exact phrase"    search the full stored text
                                                                        (requests, sources, lanes, debates)
Run tools/build_vault.py first so vault/graph.json is fresh.
"""
import json, re, sys, pathlib

args = sys.argv[1:]
root = pathlib.Path(args[0])
g = json.loads((root / "vault" / "graph.json").read_text(encoding="utf-8"))
nodes = {n["id"]: n for n in g["nodes"]}
out_links, in_links = {}, {}
for e in g["edges"]:
    out_links.setdefault(e["from"], []).append((e["rel"], e["to"]))
    in_links.setdefault(e["to"], []).append((e["rel"], e["from"]))


def short(n, w=150):
    t = n["text"].replace("\n", " ")
    return t if len(t) <= w else t[:w - 3] + "..."


def show(nid, depth=1):
    n = nodes[nid]
    meta = ", ".join(f"{k} {n[k]}" for k in ("date", "as_of", "status", "since") if n.get(k))
    print(f"[{n['type']}] {nid}  ({meta})  {n['file']}")
    print(f"    {short(n, 300)}")
    if depth:
        for rel, to in out_links.get(nid, []):
            if to in nodes:
                print(f"    -> {rel} {to}: {short(nodes[to], 100)}")
        for rel, fr in in_links.get(nid, [])[:12]:
            if fr in nodes:
                print(f"    <- {fr} {rel} this: {short(nodes[fr], 100)}")
        more = len(in_links.get(nid, [])) - 12
        if more > 0:
            print(f"    ... and {more} more items link here")


if "--id" in args:
    nid = args[args.index("--id") + 1]
    show(nid) if nid in nodes else print(f"No item with id {nid}")
elif "--text" in args:
    phrase = args[args.index("--text") + 1].lower()
    files = sorted((root / "vault").glob("requests/*.md")) + sorted((root / "vault").glob("sources/*.md")) \
        + sorted(root.glob("round*/lanes/*.md")) + sorted(root.glob("round*/DEBATE_R*.md")) + [root / "PLAN.md"]
    hits = 0
    for f in files:
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if phrase in line.lower():
                print(f"{f.relative_to(root)}:{i}: {line.strip()[:200]}")
                hits += 1
                if hits >= 60:
                    print("... stopped at 60 hits, narrow the phrase")
                    sys.exit(0)
    print(f"{hits} hits") if hits else print("No hits")
else:
    words = [w for w in re.findall(r"[a-z0-9$.%]+", " ".join(args[1:]).lower()) if len(w) > 1]
    scored = []
    for n in nodes.values():
        t = (n["id"] + " " + n["text"]).lower()
        s = sum(t.count(w) for w in words) + 2 * sum(1 for w in words if w in t)
        if s:
            scored.append((s, n.get("date") or n.get("as_of") or "", n["id"]))
    scored.sort(reverse=True)
    if not scored:
        print("Nothing in the Vault matches. Then it is new work: record it in the Vault when done.")
    for s, _, nid in scored[:10]:
        show(nid)
        print()
