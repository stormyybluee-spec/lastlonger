#!/usr/bin/env python3
"""Check the curiosity seat's log (PLAN 8.10, version 6.2, REQ-026).

Usage: python3 -I tools/check_curiosity.py vault/curiosity.json [--round N] [--root <repo root>]

The log is {"version": 1, "runs": [...]}. A run has id, round (a round number, "pilot", or "desk" for a
Desk-wide run with no round open, such as one on leads from X, PLAN 8.10.5), date, by,
checkpoints and probes.
A checkpoint has at, stage, top (what the watch scored), woke (keys probed), and may have not_woken
(list of {key, why}) and routed (list of {key, record, when, why}) for plain record reads sent to the
collection manager.
A probe has id (CU-001 style), key, signals (list of {type, points, evidence}), score, stake, learnable,
questions (2 to 4 of {op F1 to F8, q}, one marked "disconfirming": true), lateral, actions (list of
{kind search|read|api, what, result new|nothing new|refused, link}), stop (answered|two empty|budget)
and ending (FIT|SIDE|OPEN|DROP) with the fields that ending needs:
  FIT   finding, sources, where (a belief update or a lane claim that cites the probe id)
  SIDE  finding, sources, why_not_stack
  OPEN  next
  DROP  reason
A probe may also carry side_notes (list of {finding, sources, why_not_stack}): sourced finds that do not
answer its question. They are listed with the side notes and never used for odds.
Limits: score is the sum of the points and at least 3, at most 4 searches and 4 reads or data calls a
probe, at most 3 probes a run, and no step after two "nothing new" or "refused" steps in a row.
With --round N only that round's runs are checked, and each needs two checkpoints or more.
Exit 1 when any FAIL is found.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

POINTS = {"SURPRISE": (1, 2), "CONFLICT": (2,), "GAP": (1,), "DUE_SOON": (1,), "FRAGILE": (1,),
          "BRIDGE": (1,), "STALL": (1,), "MARKET_GAP": (1,)}
OPS = {f"F{i}" for i in range(1, 9)}
ENDINGS = {"FIT": ("finding", "sources", "where"), "SIDE": ("finding", "sources", "why_not_stack"),
           "OPEN": ("next",), "DROP": ("reason",)}
MODELS = re.compile(r"\b(claude|gpt|chatgpt|gemini|opus|sonnet|haiku|llama|mistral|grok|deepseek)\b", re.I)


def style(t):
    bad = []
    if re.search("[\u2013\u2014]", t):
        bad.append("long dash")
    if ";" in t:
        bad.append("semicolon")
    own = re.sub(r'"[^"]*"|\u201c[^\u201d]*\u201d', " ", t)
    m = re.search(r"\b(he|she|his|her|hers|him|himself|herself)\b", own, re.I)
    if m:
        bad.append(f"gendered pronoun '{m.group(0)}'")
    if MODELS.search(own) and not own.startswith("http"):
        bad.append(f"model name '{MODELS.search(own).group(0)}'")
    return bad


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)


def is_date(s):
    try:
        date.fromisoformat(str(s)[:10])
        return True
    except ValueError:
        return False


def text(x, n=12):
    return isinstance(x, str) and len(x.strip()) >= n


def check_probe(p, run_keys, beliefs, root, fails, warns):
    w = p.get("id", "?")
    if not re.fullmatch(r"CU-\d{3}", str(p.get("id", ""))):
        fails.append(f"{w}: id should look like CU-001")
    if not text(p.get("key"), 2):
        fails.append(f"{w}: no key (the prediction, card or line it is about)")
    sig = p.get("signals")
    if not (isinstance(sig, list) and sig):
        fails.append(f"{w}: no signals")
        sig = []
    total, types = 0, set()
    for s in sig:
        t, pts = s.get("type"), s.get("points")
        if t not in POINTS:
            fails.append(f"{w}: unknown signal '{t}'")
            continue
        if pts not in POINTS[t]:
            fails.append(f"{w}: {t} is worth {' or '.join(map(str, POINTS[t]))} points, not {pts}")
        if not text(s.get("evidence")):
            fails.append(f"{w}: signal {t} needs its evidence")
        total += pts if isinstance(pts, int) else 0
        types.add(t)
    if "DUE_SOON" in types and "GAP" not in types:
        fails.append(f"{w}: DUE_SOON counts only with a GAP")
    if p.get("score") != total:
        fails.append(f"{w}: score {p.get('score')} is not the sum of the points ({total})")
    if total < 3:
        fails.append(f"{w}: score {total} is below the wake score of 3")
    for g in ("stake", "learnable"):
        if not text(p.get(g), 25):
            fails.append(f"{w}: the {g} gate is not written")
    qs = p.get("questions") or []
    if not 2 <= len(qs) <= 4:
        fails.append(f"{w}: write 2 to 4 questions before searching (found {len(qs)})")
    if any(q.get("op") not in OPS for q in qs):
        fails.append(f"{w}: each question names an operator F1 to F8")
    if any(not text(q.get("q"), 20) for q in qs):
        fails.append(f"{w}: a question is empty or too short")
    if not any(q.get("disconfirming") is True for q in qs):
        fails.append(f"{w}: no question is marked as one that could prove the Desk wrong")
    if not text(p.get("lateral"), 8):
        fails.append(f"{w}: name the other field the probe looked in")
    acts = p.get("actions") or []
    ns = sum(1 for a in acts if a.get("kind") == "search")
    nr = sum(1 for a in acts if a.get("kind") in ("read", "api"))
    if any(a.get("kind") not in ("search", "read", "api") for a in acts):
        fails.append(f"{w}: an action kind is not search, read or api")
    if ns > 4 or nr > 4:
        fails.append(f"{w}: over budget ({ns} searches, {nr} reads, at most 4 of each)")
    empty = 0
    for i, a in enumerate(acts):
        r = a.get("result")
        if r not in ("new", "nothing new", "refused"):
            fails.append(f"{w}: action {i + 1} result should be new, nothing new or refused")
        if not text(a.get("what"), 8):
            fails.append(f"{w}: action {i + 1} does not say what it did")
        if r == "new" and not str(a.get("link", "")).startswith("http"):
            fails.append(f"{w}: action {i + 1} found something new but has no link")
        if empty >= 2:
            fails.append(f"{w}: action {i + 1} came after two empty steps in a row (the probe should have stopped)")
            break
        empty = empty + 1 if r in ("nothing new", "refused") else 0
    stop = p.get("stop")
    if stop not in ("answered", "two empty", "budget"):
        fails.append(f"{w}: stop should be answered, two empty or budget")
    elif stop == "two empty" and empty < 2:
        fails.append(f"{w}: stop says two empty, but the last two steps were not both empty")
    elif stop == "budget" and ns < 4 and nr < 4:
        fails.append(f"{w}: stop says budget, but the budget was not used")
    elif stop == "answered" and not any(a.get("result") == "new" for a in acts):
        fails.append(f"{w}: stop says answered, but no step found anything new")
    end = p.get("ending")
    if end not in ENDINGS:
        fails.append(f"{w}: ending should be FIT, SIDE, OPEN or DROP")
        return
    for f in ENDINGS[end]:
        v = p.get(f)
        ok = (isinstance(v, list) and v and all(str(u).startswith("http") for u in v)) if f == "sources" else text(v)
        if not ok:
            fails.append(f"{w}: a {end} ending needs '{f}'")
    if end == "FIT" and text(p.get("where")):
        where = p["where"]
        if "beliefs.json" in where:
            rec = beliefs.get(p.get("key"), {})
            cited = [u for u in rec.get("updates", []) if w in str(u.get("why", "")) + " ".join(map(str, u.get("sources", [])))]
            cited += [s for k in ("for", "against", "open") for s in (rec.get("state") or {}).get(k, []) if w in str(s)]
            if not cited:
                fails.append(f"{w}: FIT says it went to vault/beliefs.json, but no update or state line for {p.get('key')} cites {w}")
        else:
            m = re.search(r"(round\d+/[\w./-]+\.md)", where)
            if not m:
                fails.append(f"{w}: FIT 'where' names neither vault/beliefs.json nor a round file")
            elif not (root / m.group(1)).exists() or w not in (root / m.group(1)).read_text(encoding="utf-8"):
                fails.append(f"{w}: FIT names {m.group(1)}, which does not exist or does not cite {w}")
    for i, sn in enumerate(p.get("side_notes") or []):
        if not (text(sn.get("finding")) and text(sn.get("why_not_stack")) and isinstance(sn.get("sources"), list)
                and sn["sources"] and all(str(u).startswith("http") for u in sn["sources"])):
            fails.append(f"{w}: side note {i + 1} needs finding, sources and why_not_stack")
    if p.get("key") not in run_keys:
        warns.append(f"{w}: no checkpoint in its run lists {p.get('key')} as woken")


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    path = Path(args[0])
    root = Path(args[args.index("--root") + 1]) if "--root" in args else Path(__file__).resolve().parent.parent
    rnd = args[args.index("--round") + 1] if "--round" in args else None
    fails, warns = [], []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    try:
        beliefs = json.loads((root / "vault" / "beliefs.json").read_text(encoding="utf-8")).get("items", {})
    except (OSError, ValueError):
        beliefs = {}
    runs = data.get("runs") if isinstance(data, dict) else None
    if data.get("version") != 1 or not isinstance(runs, list):
        print("FAIL the log is an object with version 1 and a 'runs' list")
        return 1
    if rnd is not None:
        runs = [r for r in runs if str(r.get("round")) == str(rnd)]
        if not runs:
            fails.append(f"no run is logged for round {rnd}")
    ids = set()
    nprobes = 0
    for r in runs:
        w = r.get("id", "?")
        if not (isinstance(r.get("round"), int) or r.get("round") in ("pilot", "desk")):
            fails.append(f"{w}: round should be a round number, \"pilot\" or \"desk\"")
        if not is_date(r.get("date", "")):
            fails.append(f"{w}: date is missing")
        if not text(r.get("by"), 4):
            fails.append(f"{w}: say who ran the seat")
        cps = r.get("checkpoints") or []
        if not cps:
            fails.append(f"{w}: no checkpoint is logged")
        if rnd is not None and len(cps) < 2:
            fails.append(f"{w}: a round needs two checkpoints or more (found {len(cps)})")
        woke = set()
        for i, c in enumerate(cps):
            if not (is_date(c.get("at", "")) and text(c.get("stage"), 3) and isinstance(c.get("top"), list)):
                fails.append(f"{w}: checkpoint {i + 1} needs at, stage and top")
            woke.update(c.get("woke") or [])
            for n in c.get("not_woken") or []:
                if not (text(n.get("key"), 2) and text(n.get("why"))):
                    fails.append(f"{w}: checkpoint {i + 1} has a not_woken row without key or why")
            for n in c.get("routed") or []:
                if not all(text(n.get(f), 2) for f in ("key", "record", "when", "why")):
                    fails.append(f"{w}: checkpoint {i + 1} has a routed row without key, record, when or why")
        probes = r.get("probes") or []
        if len(probes) > 3:
            fails.append(f"{w}: {len(probes)} probes, the limit is 3 a round")
        for p in probes:
            if p.get("id") in ids:
                fails.append(f"{p.get('id')}: the id is used twice")
            ids.add(p.get("id"))
            check_probe(p, woke, beliefs, root, fails, warns)
        missing = woke - {p.get("key") for p in probes}
        if missing:
            fails.append(f"{w}: woken but never probed: {', '.join(sorted(missing))}")
        nprobes += len(probes)
        for s in strings(r):
            for b in style(s):
                fails.append(f"{w}: {b} in '{s[:60]}'")
                break
    for x in warns:
        print("WARN", x)
    for f in fails:
        print("FAIL", f)
    print(f"{path.name}: {len(runs)} runs, {nprobes} probes, {len(fails)} FAIL, {len(warns)} WARN")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
