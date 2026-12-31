#!/usr/bin/env python3
"""Turn the open items of vault/blocked.jsonl into rows for the Desk browse list.

The Desk browse list is a Sheet (a claude.ai artifact of the Sheets type) that a
Claude chat with a real browser fills in (PLAN 8.7, decision D-BRW-01). Its cells
live on the Claude Docs server, so this tool cannot write them. It prints the
cells as JSON, and a Claude session sends them with the Claude Docs connector.

Usage:
  python3 -I tools/browse_rows.py .                     print the cells as JSON
  python3 -I tools/browse_rows.py . --first-row 20      the same, for a later pass that starts at row 20
  python3 -I tools/browse_rows.py . --pass 3 --first-row 25   only the items of one pass (browse.pass)
  python3 -I tools/browse_rows.py . --check             check the browse fields only

Filled rows stay on the Sheet as the record of what was read. A later pass adds
its rows below the last pass (decision D-BRW-02).

Each open item ("waiting ...") needs a "browse" field with priority, status,
read, start (Markdown links), needed and tried. "tried" fills column M, Tried
before: who already tried the page, when, and what happened, so a later pass
does not repeat a try that failed the same way (REQ-032). An open item that
needs no browser (the Desk's own machine can fetch it later) carries
"browse_skip" with the reason instead. The style check refuses em-dashes,
en-dashes and semicolons, because the owner bans them.
"""
import json, pathlib, re, sys

SHEET_URL = "https://claude.ai/artifact/RbbJ9XQtpWB4H4RxRHN2KF"
NOTE = ("Pages the Desk's machine cannot open. Read each one in your own browser and fill the yellow cells: "
        "Status, Figures, Quote, Page address, Page date, Read at and Notes. The rules are on the sheet How to fill this in.")
HEADER = ["ID", "Priority", "Status", "What to read", "Start page", "Needed for",
          "Figures", "Quote", "Page address", "Page date", "Read at", "Notes", "Tried before"]
STATUS = [("Open", "gray"), ("Done", "green"), ("Could not open", "red"),
          ("Not public", "orange"), ("Not out yet", "blue")]
RULES = [
    "How to fill this in",
    None,
    "1. Who this is for: a Claude chat (or the owner) with a real browser, such as the built-in browser of the Claude desktop app or Claude in Chrome. These sites refuse the Desk's own machine.",
    "2. Start with BLK-030: it is due on 31 December 2026. Rows marked Not out yet wait for their date.",
    "3. Read public pages only. Do not sign in, pay, start a trial or accept new terms. If a page asks for any of these, set Status to Could not open and say what it asked in Notes.",
    "4. Do not use mirror sites, scraping services or other tricks to get past a block. If a page does not open, set Status to Could not open and say what happened.",
    "5. Copy numbers exactly as the page shows them, with their units. Put the sentence or table row each number comes from in Quote.",
    "6. Page address is the page you actually read. Page date is the date printed on it. Read at is when you read it: date, time and time zone.",
    "7. Never guess, and never fill a cell from memory or from a search summary. A blank cell is better than a guess. If a figure is sold only to paying clients, set Status to Not public.",
    "8. Bilderberg list (BLK-012): copy the count of participants, and the names and posts of current public office holders only. Do not copy the names of private persons.",
    "9. Only fill the yellow cells and Status. Do not change ID, Priority, What to read, Start page or Needed for.",
    "10. Do not edit the Monetary Futures Desk artifact. The Desk rebuilds it from its repository, which would undo any change.",
    "11. With the Claude Docs connector, write into this Sheet through the connector (call its guide with topic.sheets first). Without it, type into the cells in the browser, or write a return note in the chat for the owner to paste into Claude Code.",
    "12. When you finish, tell the owner: The browse list is filled. Claude Code then reads this Sheet, stores it word for word in the Desk's Vault, closes the items it settles and scores any prediction they decide.",
    "13. Plain English. No em-dashes and no semicolons. This is research, not financial advice.",
    "14. Second pass (from 25 December 2026): rows 4 to 18 are done and already read by the Desk. Work only the rows from row 20 down. For BLK-030, look for a news report or a free IEA page that quotes the December report's figure for the first quarter of 2027.",
    "15. Third pass (from 30 December 2026): work rows 20 to 23 (pass 2, never worked) and rows 25 to 40 (pass 3). Column M, Tried before, says who already tried each page, when, and what happened. Read it before you open a page, and do not repeat a try that failed the same way. Do not open the SEC's filing pages (EDGAR) unless the owner says so. If a page fails, set Status to Could not open and say what happened in Notes. The Desk then adds it to Tried before.",
    "16. Fourth pass (from 31 December 2026): rows 4 to 40 are done and read by the Desk. Work only rows 42 to 47 (pass 4), each when the date in its Priority has come. Read column M, Tried before, first. The owner allowed the SEC's filing pages (EDGAR) for BLK-050 only, on 31 December 2026, for the funds' tender result filings. Every other row stays off EDGAR.",
]
LINK = re.compile(r"\[[^\]]+\]\((https?://[^)\s]+)\)")


def load(root):
    rows = [json.loads(l) for l in (root / "vault" / "blocked.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    return [r for r in rows if r["status"].startswith("waiting") and not r.get("browse_skip")]


def check(items):
    bad = []
    for r in items:
        b = r.get("browse")
        if not b:
            bad.append(f"{r['id']}: open but has no browse field")
            continue
        for k in ("priority", "status", "read", "start", "needed", "tried"):
            if not b.get(k):
                bad.append(f"{r['id']}: browse.{k} is empty")
        for k, v in b.items():
            if isinstance(v, str) and re.search("[\u2013\u2014;]", v):
                bad.append(f"{r['id']}: browse.{k} has a dash or a semicolon")
        if not LINK.search(b.get("start", "")):
            bad.append(f"{r['id']}: browse.start has no Markdown link")
        if b.get("status") not in [s for s, _ in STATUS]:
            bad.append(f"{r['id']}: browse.status is not one of the dropdown options")
    for line in [NOTE] + HEADER + [x for x in RULES if x]:
        if re.search("[\u2013\u2014;]", line):
            bad.append(f"fixed text has a dash or a semicolon: {line[:60]}")
    return bad


def cells(items, first_row=4):
    items = sorted(items, key=lambda r: (r["browse"]["priority"], r["id"]))
    rows = [[r["id"], r["browse"]["priority"], r["browse"]["status"], r["browse"]["read"],
             {"markdown": r["browse"]["start"]}, r["browse"]["needed"], None, None, None, None, None, None,
             r["browse"]["tried"]]
            for r in items]
    return {"sheet_url": SHEET_URL, "note": NOTE, "header": HEADER, "rows": rows,
            "first_row": first_row, "last_row": first_row - 1 + len(rows),
            "status_options": [{"label": s, "color": {"kind": "standard", "hue": h, "shade": 200}} for s, h in STATUS],
            "rules": [[x] for x in RULES]}


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    items = load(root)
    bad = check(items)
    if bad:
        print("\n".join(bad))
        sys.exit(1)
    if "--check" in sys.argv:
        print(f"browse list: {len(items)} open items, all with browse fields, style clean")
        return
    first = int(sys.argv[sys.argv.index("--first-row") + 1]) if "--first-row" in sys.argv else 4
    if "--pass" in sys.argv:
        n = int(sys.argv[sys.argv.index("--pass") + 1])
        items = [r for r in items if r["browse"].get("pass") == n]
    print(json.dumps(cells(items, first), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
