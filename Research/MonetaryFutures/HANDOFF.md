# Handoff: carry this work into a new Claude session (2026-12-23)

Paste the block below as the first message of the new session (the Claude desktop app with Claude Code, or any session that can open this repository and has a browser).

---

Continue the Monetary Futures research desk.

Repository: stormyybluee-spec/lastlonger, branch claude/agent-financial-futures-framework-5s5jlr, folder Research/MonetaryFutures.

Start here, in this order:
1. Read PLAN.md section 0 (quick start) and section 8.6 (the Vault) and 8.7 (blocked sources).
2. Run `python3 -I tools/build_vault.py .` and read vault/INDEX.md, especially "Waiting on the owner" and "Open carry-over".
3. Ask the Vault before new research: `python3 -I tools/ask_vault.py . "<question>"`.

Open work, first things first:
- BLK-002: read the X post https://x.com/iamgingertrash/status/2134149318164537851 and the article it points to, in the browser on my computer, then say what the Desk should update. Store the text in vault/sources/ first (request REQ-008).
- BLK-001: open the SWIFT RMB Tracker document centre in the browser, find the September 2026 edition, read the headline yuan share of world payments by value, and score prediction P5-48 with tools/score_prereg.py (yes if 3.0% or more).
- Waiting on my yes or no: slim the 37 older Desk cards that break the price limit (two prices in the visible part, five in a card), and add a preview picture for the site.

Rules I always want: plain English for 18-year-old readers with English as a second language, no em-dashes and no semicolons, neutral words on every leader and country, every fact dated and sourced, not financial advice. Store my requests word for word in vault/requests/ before summarizing them. Commit and push to the branch above when done. The site is published as the Monetary Futures Desk artifact, and a zip of the site goes to me for Netlify.

---

Where things stand: Plan version 5.4. Last Desk round: Round 24 (the G20 summit in Miami). Rounds 19 and 22 are reserved for Level 3 chapters.
