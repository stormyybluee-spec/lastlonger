#!/usr/bin/env python3
"""Watch mode for the curiosity seat (PLAN 8.10.1, version 6.2, REQ-026).

Usage: python3 -I tools/curiosity_watch.py <root> [--round N] [--today YYYY-MM-DD] [--top K] [--json FILE]

Scores every open prediction from the Desk's own files with the wake signals of PLAN 8.10.2 that a script can see:
  SURPRISE    the blind number sits 15 points or more from the Desk's current number (2), or 10 to 14 points (1)
  CONFLICT    the blind number and the market price at registration differ by 20 points or more (2)
  MARKET_GAP  the Desk's registered number differs from that market price by 15 points or more with no why_differ (1)
  GAP         a note in the belief record says a record is still unread, or an open note asks to read or measure one (1)
A market whose note says it prices a different or related event (a bound or a proxy) gives no CONFLICT or
MARKET_GAP points, and a gap explained in the market note counts as explained (lessons of the 25 December pilot).
  DUE_SOON    added to a GAP when the item is due within 30 days (1)
The Desk's current number is its latest dated belief update, else the registered number. The seat adds the signals a
script cannot see (FRAGILE, BRIDGE, STALL, a record that contradicts a published line) and writes both gates itself.
Candidates at 3 points or more are listed as "wake". Items probed or routed to the collection manager in the
last 14 days are shown but not woken again.
With --round N it also lists bridge hints: rare names that appear in two or more of the round's lane files.
It never searches and never edits a file, except the --json output.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

GAP_RX = re.compile(r"until the Desk reads|not yet read|has not read|still unread|unread|not in the Desk's records|^(Read|Measure|Check|Find) ", re.I)
PROXY_RX = re.compile(r"lower bound|upper bound|proxy|different event|related event", re.I)
STOP = set("""The This That These Those There Their They What When Where Which While With Without From Into Over Under
After Before Between Desk Round Lane Card Cards Answer Answers Question Questions Source Sources Claim Claims Table
Plan Section Note Notes Key Findings Status Today January February March April May June July August September
October November December Monday Tuesday Wednesday Thursday Friday Saturday Sunday United States Information""".split())


def args_get(flag, default=None):
    a = sys.argv
    return a[a.index(flag) + 1] if flag in a and a.index(flag) + 1 < len(a) else default


def load(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("--"):
        sys.exit(__doc__)
    root = Path(sys.argv[1]).resolve()
    today = date.fromisoformat(args_get("--today", date.today().isoformat()))
    top = int(args_get("--top", "12"))
    rnd = args_get("--round")
    preds = {}
    for f in sorted(root.glob("round*/prereg.json")):
        for p in load(f, []):
            preds[p["id"]] = p
    B = load(root / "vault/beliefs.json", {}).get("items", {})
    runs = load(root / "vault/curiosity.json", {}).get("runs", [])
    recent = {}
    for r in runs:
        try:
            d = date.fromisoformat(str(r.get("date", "")))
        except ValueError:
            continue
        if d >= today - timedelta(days=14):
            for pr in r.get("probes", []):
                recent[pr.get("key")] = f"{pr.get('id')} on {d.isoformat()}, ended {pr.get('ending')}"
            for c in r.get("checkpoints", []):
                for x in c.get("routed", []):
                    recent.setdefault(x.get("key"), f"routed to the collection manager on {d.isoformat()}: {x.get('record', '')[:70]}")

    rows, backlog = [], 0
    for pid, p in preds.items():
        if p.get("status") != "open":
            continue
        try:
            due = date.fromisoformat(str(p["date"]))
        except ValueError:
            continue
        if due < today:
            continue
        days = (due - today).days
        rec = B.get(pid, {})
        if not rec and days <= 120:
            backlog += 1
        ups = sorted(rec.get("updates", []), key=lambda u: str(u.get("date", "")))
        desk = ups[-1]["p"] if ups else p.get("desk")
        blinds = sorted(rec.get("blind", []), key=lambda b: str(b.get("date", "")))
        blind = blinds[-1]["p"] if blinds else None
        mkt = p.get("market") if isinstance(p.get("market"), (int, float)) else None
        msrc = str(p.get("market_source") or "")
        proxy = bool(PROXY_RX.search(msrc))
        why = str(p.get("why_differ") or "").strip() or (msrc if re.search(r"explained", msrc, re.I) else "")
        reg = p.get("desk")
        notes = list((rec.get("state") or {}).get("open", [])) + ([str(ups[-1].get("why", ""))] if ups else [])
        sig = []
        if isinstance(blind, (int, float)) and isinstance(desk, (int, float)):
            g = abs(blind - desk)
            if g >= 15:
                sig.append(["SURPRISE", 2, f"blind {blind:g} against the Desk's {desk:g}"])
            elif g >= 10:
                sig.append(["SURPRISE", 1, f"blind {blind:g} against the Desk's {desk:g}"])
        if isinstance(blind, (int, float)) and mkt is not None and abs(blind - mkt) >= 20 and not proxy:
            sig.append(["CONFLICT", 2, f"blind {blind:g} against the market's {mkt:g} at registration"])
        if mkt is not None and isinstance(reg, (int, float)) and abs(reg - mkt) >= 15 and len(why) < 20 and not proxy:
            sig.append(["MARKET_GAP", 1, f"Desk {reg:g} against the market's {mkt:g} at registration, no why_differ"])
        gaps = [t for t in notes if GAP_RX.search(t)]
        if gaps:
            sig.append(["GAP", 1, re.sub(r"\s+", " ", gaps[0])[:160]])
            if days <= 30:
                sig.append(["DUE_SOON", 1, f"due {due.isoformat()}, in {days} days"])
        score = sum(s[1] for s in sig)
        if score:
            rows.append({"key": pid, "score": score, "signals": sig, "due": due.isoformat(), "desk": desk,
                         "event": str(p.get("event", ""))[:140], "recent": recent.get(pid)})
    rows.sort(key=lambda r: (-r["score"], r["due"]))
    wake = [r for r in rows if r["score"] >= 3 and not r["recent"]]
    watch = [r for r in rows if r["score"] < 3 and not r["recent"]]
    held = [r for r in rows if r["recent"]]

    bridges = []
    if rnd:
        lanes = sorted((root / f"round{rnd}" / "lanes").glob("*.md"))
        every = Counter()
        for f in root.glob("round*/lanes/*.md"):
            every.update(set(re.findall(r"\b(?:[A-Z][a-z]+(?: [A-Z][a-z]+){1,3}|[A-Z]{3,6})\b", f.read_text(encoding="utf-8", errors="ignore"))))
        nfiles = max(1, sum(1 for _ in root.glob("round*/lanes/*.md")))
        where = defaultdict(set)
        for f in lanes:
            for t in set(re.findall(r"\b(?:[A-Z][a-z]+(?: [A-Z][a-z]+){1,3}|[A-Z]{3,6})\b", f.read_text(encoding="utf-8", errors="ignore"))):
                if t.split()[0] not in STOP and every[t] / nfiles < 0.05:
                    where[t].add(f.stem)
        bridges = sorted(([t, sorted(v)] for t, v in where.items() if len(v) >= 2), key=lambda x: (-len(x[1]), x[0]))[:15]

    print(f"Curiosity watch, {today.isoformat()}: {sum(1 for p in preds.values() if p.get('status') == 'open')} open predictions, "
          f"{len(B)} belief records, {backlog} open items due within 120 days with no record (for the collection manager).")
    print(f"Wake candidates, 3 points or more: {len(wake)}. The seat writes the stake and learnable gates before it probes.")
    for r in wake[:top]:
        print(f"  {r['key']:8} {r['score']}  due {r['due']}  Desk {r['desk']}  | " + " | ".join(f"{s[0]} {s[1]}: {s[2]}" for s in r["signals"]))
    print(f"Watching, 1 or 2 points: {len(watch)}")
    for r in watch[:top]:
        print(f"  {r['key']:8} {r['score']}  due {r['due']}  | " + " | ".join(f"{s[0]} {s[1]}" for s in r["signals"]))
    if held:
        print(f"Probed or routed in the last 14 days, not woken again: {len(held)}")
        for r in held[:top]:
            print(f"  {r['key']:8} {r['score']}  {r['recent']}")
    if rnd:
        print(f"Bridge hints in round {rnd} (rare names in two or more lanes, 1 point each if the seat judges them real): {len(bridges)}")
        for t, v in bridges:
            print(f"  {t}: {', '.join(v)}")
    out = args_get("--json")
    if out:
        Path(out).write_text(json.dumps({"date": today.isoformat(), "backlog": backlog, "wake": wake, "watch": watch,
                                         "held": held, "bridges": bridges}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
