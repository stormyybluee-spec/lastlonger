#!/usr/bin/env python3
"""Reach test: which primary data sources can the machine open directly?

Usage: python3 -I tools/reach_test.py <research_root> [--only <id,id>]

Reads engine/reach_targets.json. For each target runs plain curl once (its default identity, a
20-second limit, no retries, no mirrors, no faked identity: PLAN section 8.7) and sorts the
answer into:
  ok        the data came back (HTTP 200 and a body that is not a bot wall)
  blocked   refused (401, 403, 429, a bot or login wall)
  address   the address or query is wrong (400, 404, 410): fix the row, not a block
  limited   answered, but a daily cap or a missing free key stopped the data
  down      timeout, network or server error (5xx), or a reset at this machine's network layer
            (do not retry a network refusal: record it, PLAN 8.7 and the proxy notes)
Writes vault/reach.json (latest result per target, with the date) and prints a table.
The scorekeeper re-runs it once a quarter, so the map stays true.
"""
import json, subprocess, sys, datetime, tempfile, os, re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(sys.argv[1])
only = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
T = json.loads((root / "engine/reach_targets.json").read_text())["targets"]
if only:
    T = [t for t in T if t["id"] in only]
WALL = re.compile(r"just a moment|cf-chl|attention required|access denied|request blocked|are you a robot|captcha|enable javascript and cookies|bot detection|forbidden|for security reasons|can ?not be accessed", re.I)


def probe(t):
    fd, tmp = tempfile.mkstemp(); os.close(fd)
    cmd = ["curl", "-sS", "-g", "-L", "-m", "20", "-o", tmp, "-w", "%{http_code} %{size_download} %{time_total}"]
    for h in t.get("headers", []):
        cmd += ["-H", h]
    cmd.append(t["url"])
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        code, size, secs = (p.stdout.split() + ["0", "0", "0"])[:3]
        raw = open(tmp, "rb").read(3000)
        try:
            body = raw.decode("utf-8")
        except UnicodeDecodeError as e:  # a character cut at the 3,000-byte mark, or a Shift-JIS (cp932) file such as the MOF CSV
            body = raw[:e.start].decode("utf-8") if e.start >= len(raw) - 3 else raw.decode("cp932", "replace")
        err = p.stderr.strip()[:160]
    except Exception as e:
        code, size, secs, body, err = "0", "0", "0", "", str(e)[:160]
    finally:
        os.unlink(tmp)
    code = int(code) if code.isdigit() else 0
    if code == 200 and re.search(r"REQUEST_NOT_PROCESSED|threshold|rate limit", body[:600], re.I):
        res = "limited"
    elif code == 200 and not (WALL.search(body[:3000]) and int(size) < 60000):
        res = "ok"
    elif code in (401, 403, 412, 429) or (code == 200 and WALL.search(body[:3000])):
        res = "blocked"
    elif code in (400, 404, 405, 410, 422):
        res = "address"
    else:
        res = "down"
    return {"id": t["id"], "area": t["area"], "name": t["name"], "url": t["url"], "http": code, "bytes": int(float(size or 0)),
            "seconds": round(float(secs or 0), 1), "result": res, "note": (err or body[:100].replace("\n", " ")) if res != "ok" else body[:90].replace("\n", " ")}


with ThreadPoolExecutor(max_workers=8) as ex:
    R = list(ex.map(probe, T))

today = datetime.date.today().isoformat()
out = root / "vault/reach.json"
old = json.loads(out.read_text()) if out.exists() else {"results": {}}
for r in R:
    r["tested"] = today
    old["results"][r["id"]] = r
old["_about"] = "Latest reach test per primary source, written by tools/reach_test.py. ok = the machine can read it directly. blocked = use the owner's browser route (PLAN 8.7). address = the row's address needs fixing."
out.write_text(json.dumps(old, indent=1, ensure_ascii=False))
from collections import Counter
print(Counter(r["result"] for r in R))
for r in sorted(R, key=lambda r: (r["result"], r["area"])):
    print(f'{r["result"]:8} {r["http"]:3} {r["bytes"]:>9} {r["seconds"]:>5}s  {r["id"]:18} {r["note"][:70]}')
