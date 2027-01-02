"""One-off: apply the plan upgrade to version 5.4 (2026-12-23, blocked sources) to PLAN.md, engine/ROLES.md and engine/SOURCES.md.
Each anchor must occur exactly once, new text is checked after apply, banned characters stop the run.
Usage: python3 -I tools/upgrade_v54.py <research_root>"""
import pathlib, sys
root = pathlib.Path(sys.argv[1])
fail = []

def edit(path, pairs):
    p = root / path
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if s.count(old) != 1:
            fail.append(f"{path}: anchor found {s.count(old)} times: {old[:60]!r}")
            continue
        s = s.replace(old, new)
    for _, new in pairs:
        if new not in s:
            fail.append(f"{path}: new text missing: {new[:60]!r}")
    return p, s

HEAD_OLD = "Version 5.3. Last updated 2026-12-23. "
HEAD_NEW = ("Version 5.4. Last updated 2026-12-23. Version 5.4 adds a rule for blocked sources (section 8.7): when a site or a PDF refuses an AI tool, "
            "try a real browser, then a browser on the owner's computer, then ask the owner for the file, and keep a waiting list in the Vault. "
            "The full list of what changed from version 5.3 is in the round log under \"Plan upgrade to version 5.4\". "
            "Earlier versions, kept for the record: ") + HEAD_OLD

RULE_OLD = "   - General research, not personal financial advice.\n"
RULE_NEW = RULE_OLD + ("   - A blocked site or PDF is never guessed. Try a real browser, then the owner's computer, then ask the owner for the file (section 8.7). "
                       "A search summary of a blocked file is not the file.\n")

S87 = """## 8.7 Blocked sources: when a site or a PDF refuses the AI (version 5.4, 2026-12-23)
Why (the owner's request of 2026-12-23, REQ-008, kept whole in `vault/requests/REQ-008.md`): some sites and PDF files refuse AI tools, so items stay open or get filled from weaker sources. The owner asked that, when this happens, the work is done in a real browser on the Claude desktop app, which can open the site and the PDF.

What was measured (2026-12-23): the SWIFT payment tracker, its PDF files and an X post all answered "403, forbidden" to the fetch tool and to the browser inside the cloud machine. The fetch tool and the cloud machine use addresses that many sites block. A browser on the owner's own computer uses the owner's connection and sign-ins, so it usually opens what the cloud cannot.

The steps, in order. Stop at the first that works.
1. The fetch tool. If it answers 403, a login wall, a bot check or an empty page, go to step 2.
2. The real browser in the machine the session runs on (Chromium with Playwright is installed in cloud sessions). Try once. A cloud address is often blocked too.
3. A browser on the owner's computer. In the Claude desktop app this is the built-in browser. A cloud session can use it only when the owner has linked their computer (Remote Control). If it is linked, open the page there and read it, or download the PDF and read it. If not, go to step 4. Do not wait or loop.
4. Ask the owner. Name the exact address, what to look for (for example "the yuan share in the September 2026 edition"), and what it is needed for. The owner opens it and attaches the file or pastes the text. Store what they send in `vault/sources/` like any other source.
Meanwhile, log the item in `vault/blocked.jsonl` (address, what, needed for, tries, status, what to ask). `tools/build_vault.py` lists open items in `vault/INDEX.md` under "Waiting on the owner", so the next round sees them first.

Rules:
- Never guess what a blocked page says. A search summary or a third-party dashboard that quotes a blocked file is a lower-tier source. Use it only if labelled as such, and never to score a prediction whose rule names the original.
- Do not use tricks to get around a site's block (mirror sites, scraping services, faked identities) unless the owner says so for that site. A browser the owner controls is not a trick.
- If a figure is not public at all (sold only by a price agency, for example), say so and close the item as "not public", with the reason.
- A blocked item that matters for a prediction keeps the prediction open, never scored on a guess.

---

## 9. Continuous mode"""

LOG = """
### Plan upgrade to version 5.4 (2026-12-23): blocked sources
The owner's request (REQ-008): when a site or a PDF fails to open because it blocks AI tools, open it in the Claude desktop browser instead of leaving the task open.
What changed from version 5.3:
| Area | Version 5.3 | Version 5.4 |
|---|---|---|
| Blocked site or PDF | The item stayed open or was filled from a weaker source | Four steps: fetch tool, real browser, the owner's computer, then ask the owner with the exact address and what to look for (section 8.7) |
| Waiting list | None | `vault/blocked.jsonl`, shown in `vault/INDEX.md` under "Waiting on the owner" |
| Rules | 24 in `vault/rules.json` | 25: R-BLOCKED-SOURCE added |
| Quick start rules (section 0) | | One line added: a blocked page is never guessed |
First entries: the SWIFT tracker for the yuan share (prediction P5-48, waiting on the owner), the X post the owner shared (waiting on the owner), and Malaysian Tapis and Kimanis prices (closed as not public: price agencies sell them, and Tapis is now quoted as a difference to Dated Brent).
Limit, stated plainly: this cloud session has no linked computer, so step 3 was not available on 2026-12-23. The owner can link one through Remote Control in the Claude desktop app, or run the work in a session on their own computer.
"""

ROLES_OLD = "## Standing lane: World events (every Desk round, version 5.2)"
ROLES_NEW = """## Duty added in version 5.4 (blocked sources, PLAN section 8.7)
- Every lane: when a page or PDF answers 403, a login wall or a bot check, follow the four steps in PLAN 8.7 (fetch tool, real browser, the owner's computer if linked, then ask the owner). Write the item to `vault/blocked.jsonl` with the exact address and what to look for. Never fill it from a guess, and never score a prediction on a summary of a blocked file.

""" + ROLES_OLD

SRC_OLD = "| Speeches, summit videos and interviews (version 5.3)"
SRC_NEW = ("| Dashboards and summaries that quote a blocked file (version 5.4) | The site owner, often a consultancy or a blog | A number said to come from a primary file the Desk could not open | "
           "Round 24: three sites gave three different yuan shares for the same SWIFT tracker months | Mixed-up editions and measures | Which edition and measure they read | 2026-12-23 |\n") + SRC_OLD

p1, s1 = edit("PLAN.md", [(HEAD_OLD, HEAD_NEW), (RULE_OLD, RULE_NEW), ("---\n\n## 9. Continuous mode", S87)])
s1 = s1.rstrip("\n") + "\n" + LOG
p2, s2 = edit("engine/ROLES.md", [(ROLES_OLD, ROLES_NEW), ("# Engine role cards (version 5.3, 2026-12-23. Version 5.0 cards unchanged, 5.2 and 5.3 duties added below)",
                                                           "# Engine role cards (version 5.4, 2026-12-23. Version 5.0 cards unchanged, 5.2, 5.3 and 5.4 duties added below)")])
p3, s3 = edit("engine/SOURCES.md", [(SRC_OLD, SRC_NEW)])
for name, text in (("PLAN", HEAD_NEW + RULE_NEW + S87 + LOG), ("ROLES", ROLES_NEW), ("SOURCES", SRC_NEW)):
    for ch, lab in (("\u2014", "em-dash"), ("\u2013", "en-dash"), (";", "semicolon")):
        if ch in text:
            fail.append(f"{name}: {lab}")
if fail:
    sys.exit("FAILED, nothing written:\n  " + "\n  ".join(fail))
for p, s in ((p1, s1), (p2, s2), (p3, s3)):
    p.write_text(s, encoding="utf-8")
print("version 5.4 applied")
