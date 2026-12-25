# Handoff: finish the blocked list in a Claude chat with a browser (2026-12-24)

Use this when you open the Monetary Futures Desk artifact in a Claude chat that can browse websites on your computer (the Claude desktop app with Claude in Chrome or its built-in browser).

Artifact: https://claude.ai/artifact/2QJg4KuARQPAhm6FRbKmLq
Repository: stormyybluee-spec/lastlonger, branch claude/agent-financial-futures-framework-5s5jlr, folder Research/MonetaryFutures.

## How the work flows back

A Claude chat can browse, but it cannot change the repository. So the chat does the reading and writes one "return note". You then paste that note into a Claude Code session on this repository (this one, or a new one), which stores it in the Vault, scores what is due, rebuilds the site and updates the artifact.

Important: the chat should NOT republish or edit the artifact. The next build from the repository would overwrite its changes.

If you use Claude Code in the desktop app with the repository open, it can browse and write in one go. Then skip the return note and use Block 2 alone.

---

## Block 1: paste this as the first message of the Claude chat

You are helping the Monetary Futures research desk. Its sites block automated readers, so please open each page below in my browser, read it, and write a return note. Do not edit or republish the Monetary Futures Desk artifact. Plain English, no em-dashes, no semicolons. Every number needs the page address, the date on the page and the date you read it. If a page will not open or the figure is not there, say so plainly. Never guess a number.

Read in this order (the first three have deadlines):

1. BLK-006, Bank Negara (bnm.gov.my). Open the statements of international reserves as at 30 November 2026 and 15 December 2026. Copy the reserves in US dollars and the sentence that gives the cover of short-term external debt (for example "0.9 times"), with its footnote. Then the Quarterly Bulletin Q3 2026 annex tables on short-term external debt, and the insight article "Rebuilding retirement savings and financial safety nets in Malaysia": any table of 2020 to 2022 EPF withdrawals by age or income.
2. BLK-009, China customs (stats.customs.gov.cn, English or Chinese query). Crude oil imports from Malaysia, December 2026, in tonnes, when published (expected around 20 January 2027). Also ASNB (asnb.com.my): for each fund, who may hold it (all Malaysians or Bumiputera only).
3. BLK-007, Kalshi (kalshi.com, search "debt limit"). The market on when the US debt limit is raised or suspended, and any US default market. Copy each date bucket with its Yes price, and the time you read it.
4. BLK-001, SWIFT RMB Tracker document centre (swift.com, search "RMB Tracker"). The September 2026 edition: the yuan's share of world payments by value, and the yuan's rank.
5. BLK-004, Gartner newsroom (gartner.com/en/newsroom). The release of 12 November 2026 on worldwide AI spending: the table of yearly totals for 2025, 2026 and 2027.
6. BLK-005, CME Group press releases (cmegroup.com). Did GPU compute futures start trading on 5 October 2026? The launch release and any first volume figures.
7. BLK-008, Business Today Malaysia (businesstoday.com.my): "Gig workers retirement gap remains key concern" (8 July 2026), the count and EPF balances of gig workers. "Can Malaysians really pay for their housing" (1 November 2026), the Khazanah Research Institute house price to income ratio by state.
8. BLK-010, IMF Annual Reports 1998, 1999 and 2000 (imf.org): the table of currency shares of official foreign exchange reserves. Also check that lbma.org.uk "precious metal prices" opens and shows the gold PM price.

Return note format, one section per item:

    BLK-0xx  <short name>
    Opened: yes or no (what happened if no)
    Page: <address>   Page date: <date>   Read: <date and time, with time zone>
    Figures: <each number with its unit, copied exactly>
    Quote: <the sentence the number comes from>
    Notes: <anything odd, such as a revised figure or a missing table>

At the end, list anything you could not find, then stop. Not financial advice.

---

## Block 2: paste this into Claude Code with the return note

Continue the Monetary Futures research desk. Repository stormyybluee-spec/lastlonger, branch claude/agent-financial-futures-framework-5s5jlr, folder Research/MonetaryFutures. Read HANDOFF.md, PLAN.md sections 0, 8.6 and 8.7, then run `python3 -I tools/build_vault.py .`.

Below is a return note from a browsing chat. Store it word for word in vault/sources/ and as a request in vault/requests/ first. Then for each item: add price rows to vault/prices/observations.csv, close or update its line in vault/blocked.jsonl, score any prediction it settles with tools/score_prereg.py, and fix any Desk card it contradicts through a short court ruling. Then rebuild (build_ledger, build_vault, build_site, build_ai_pack with --dist), commit, push, update the Monetary Futures Desk artifact and send me the Netlify zip.

<paste the return note here>

---

## Where things stand (25 December 2026)

- Plan version 6.0 ("deep collection", 24 December 2026, REQ-015): section 8.8 lists the old and new stack side by side. Three new agents (Collection manager, Language lane, Archivist), seven upgraded, eleven kept. 14 new rules. Tools: tools/reach_test.py (which primary sources open directly, vault/reach.json), tools/agent_scorecard.py (how agents searched, per round), tools/early_yes.py (open predictions already settled). Agent review: engine/scorecards/AGENTS_2026-12-24.md. Last rounds: 26 (the Desk audits itself), 27 (Malaysia), 28 (the 2027 debt limit and stablecoin law). Rounds 19 and 22 are reserved for Level 3 chapters.
- Round 29 (24 December 2026, REQ-016): fourteen untapped questions on who pays for a universal income, answered from records (round29/QUESTIONS_R29.md). The Fed rebuilt its wealth data on 18 December, so the top 1% share is 29.0%, not a record 32.5%: 8 claims refuted by revision, the Round 2 and Round 21 cards corrected. 8 new predictions (P29-01 to P29-08). P21-05 is settled NO (46.8%) and is scored on 31 January 2027.
- Round gate (24 December 2026, REQ-018): tools/round_gate.py runs 21 checks that do not depend on the effort level (PLAN 8.8.9). On Round 29, checked after the round, it passed 16, failed 3 (the search targets already recorded as missed) and found four claim labels that broke the claim rules, fixed the same day.
- Round 30 (24 December 2026, REQ-019): an X post and a chatbot reply on Senator Warren as Banking chair, checked against the Senate's records (round30/QUESTIONS_R30.md). The first round closed under the round gate in required mode. 13 beliefs graded (8 true, 4 partly true, 1 unverified). 7 new predictions (P30-01 to P30-07). P30-02, the Senate's committee resolution naming Warren, is due 31 January 2027.
- Odds audit (24 December 2026, REQ-020): every plausible Desk card now has a Show the odds panel (106 in all). New rounds add site/r<N>_odds.json, and the round gate fails a plausible card without one.
- Round 31 (24 December 2026, REQ-020): the money clubs and their size, 16 questions and 11 comic views on the G7 printers, China and Russia (round31/QUESTIONS_R31.md). Millionaires by country in US dollars from UBS (Canada is not in its table). No Malaysia framing from now on (D-31-02). Leaks and forums: count office holders and public lists only, name no private person (D-31-04). 10 new predictions (P31-01 to P31-10). P31-02 (China's December gold) is read around 7 January 2027.
- Round 32 (24 December 2026, REQ-021): two video transcripts, China's surplus and the year's breakthroughs, checked claim by claim (round32/QUESTIONS_R32.md). 17 cards in four groups and 14 new predictions (P32-01 to P32-14). Two naming rules held: no AI model names in the Desk's own files and saved records (the METR pages are kept outside the repo, D-32-01, while the owner's pasted transcripts stay verbatim and unpublished), and Desk text names neither the author nor the critics of the Riemann proof claim (D-32-02). Three refused sites logged: BLK-013 (IMF pages), BLK-014 (bls.gov, FRED used instead) and BLK-015 (Japan's foreign ministry file). Due soon from this round: P32-04 and P32-09 on 31 December, P32-03 on 10 January, P32-01, P32-02 and P32-13 around 14 January.
- Round 33 (24 December 2026, REQ-022 first part): the money clubs, deeper. 16 questions on who owns the printers, who holds US debt out of sight, Russia's and China's buffers and debts, and who owns the big companies (round33/QUESTIONS_R33.md). 16 cards in four groups and 14 new predictions (P33-01 to P33-14). Russia's fund figures come from the Finance Ministry's own data file (D-33-04). Two refused sites logged: BLK-016 (the World Economic Forum) and BLK-017 (the Bank of Russia's method note). Due soon from this round: P33-01, P33-04 and P33-05 on 31 December, P33-10 on 14 January, P33-06, P33-09, P33-11 and P33-14 around 20 January, P33-02 on 22 January and P33-03 on 4 February. Round 34 (the second part of REQ-022, an interview on blockchains, energy as money and AI) follows.
- Round 34 (24 December 2026, REQ-022 second part): the Stornetta interview, checked claim by claim. 17 questions on the chain of records, Bitcoin as money, energy money, jobs and deepfakes (round34/QUESTIONS_R34.md). 15 cards in four groups and 13 new predictions (P34-01 to P34-13). Scanned tables are checked against their own totals (D-34-01). Twelve refused or failed sites logged (BLK-018 to BLK-029), four of them read from an official twin (D-34-02). Due soon from this round: P34-01, P34-03 and P34-04 on 1 January 2027 (Kalshi's year-end rules), P34-08 around May 2027 and P34-05 on 1 July 2027.
- Landscape version 2 (24 December 2026, REQ-023, replaced by version 3): the whole 2026 Q4 evidence stack retold as one story in 13 parts (now landscape/archive/STORY_2026Q4_v2.md), in the look of your two videos: a pixel desktop on top, a white page over a moving pond below. Every number is traced to a Desk card by tools/build_landscape.py, which stops the build on any number it cannot find. To change the story, edit the .md file and rebuild. The October Landscape is kept as an archive under the story.
- Landscape version 3 (25 December 2026, REQ-024): the Landscape in three views, Government, Business and Retail, chosen with one toggle at the top (landscape/STORY_2026Q4_GOV.md, _BIZ.md and _RET.md). Each view has an intro and twelve sections on the same twelve themes, about 76,200 words in all, and every number is traced to a Desk card or round by tools/build_landscape.py, which also stops the build on a long dash, a semicolon or a gendered pronoun outside quotation marks. To change a view, edit its .md file and rebuild. The Retail view reports evidence and gives no advice (D-LS3-04). Version 2 is kept in landscape/archive/ and its links open the same theme in the views.
- Plan version 6.1 (25 December 2026, REQ-025, a trial): sharper odds and a creative seat (PLAN section 8.9). The Desk's diagnosis is in engine/scorecards/FORECAST_2026-12-25.md (rebuild it with python3 -I tools/forecast_diag.py . --out <file>). The odds protocol: a blind number before any market price, a distribution for every threshold on a number, a belief record with small dated updates in vault/beliefs.json (check it with python3 -I tools/check_beliefs.py vault/beliefs.json), and failure paths for calls at 75 or above or 25 or below. The Creative seat (engine/ROLES.md, Version 6.1) writes questions and leads before collection (C1) and tests sources by their own logic before the court (C2), checked by python3 -I tools/check_creative.py. Its outputs stay provocations until a lane finds a record or the court upholds the logic. Pilot 1 (engine/pilots/2026-12-25/PILOT_RESULTS.md): 38 creative items, 9 of 11 tested found a record or were upheld, ten Landscape lines corrected, 20 blind numbers, 9 trial updates. Queued for the next Desk round: the dates on card R30-11, the gold-share odds on card R4-12, BEA's third-quarter profits table (P21-03) and China's December customs table (P32-13). The six rules (R-BLIND-FIRST, R-DISTRIBUTION, R-BELIEF-RECORD, R-EDGE-CHECK, R-CREATIVE-SEAT, R-SHADOW-RECAL) are proposed, not in force.
- Scenario odds for end 2028: dollar extension 76, neutral gold layer 8, energy or compute money 1, disorderly reset 15. Rule 4.4a (how the Desk decides which future came true) is in force since 24 December 2026 (D-26-16).
- Due soon: 24 predictions fell due on 31 December 2026. 9 were already settled and scored on 24 December (engine/scorecards/RESOLUTION_2026-12-24.md, Brier now 0.131 on 70). 15 are still open, each with its reading on 24 December in that file. P20-20 needs the IEA's Q1 2027 row read in the owner's browser (iea.org refuses the machine). P21-06 is already scored YES. P27-01 resolves on 31 January 2027 from China's customs figure: November was 0.3044 Mt (read in the owner's browser), December appears on stats.customs.gov.cn around 20 January (code 27090000, partner Malaysia 122). Round 28 rules start counting from 1 January 2027.
- Every round from now (version 6.0): run python3 -I tools/early_yes.py . and score what the rule's own source already settled, run the agent scorecard for the round's window, and follow the search protocol in Plan 8.8.3 (a record query, a local-language query, a disconfirming query, then copy the exact words a claim rests on). Rule R-DISAGREE (adopted 24 December 2026, REQ-017): in a round with market-priced events, look for at least two predictions where the Desk has a written reason to differ from the market by 10 points or more, fill why_differ, or write "none found". Open each round with round<N>/ROUND.json and close it with python3 -I tools/round_gate.py . --round N --record (R-ROUND-GATE, from Round 30: the site build stops while a check fails, unless the failure is waived in writing). Helpers that check work run on the main loop's model at high effort or above (R-CHECKER-SEAT). Copy the gate's Effort line into the log entry (R-EFFORT-LOG).
- Quarter log (REQ-014): the Quarter page beside Landscape files every request and update under its quarter. It rebuilds itself on every site build. Every new PLAN log entry needs a dated heading and a "Summary:" line in plain words, and every request goes into vault/requests/index.json.
- Still waiting on your yes or no: the six proposed version 6.1 rules (PLAN 8.9.4), slim the 37 older Desk cards that break the price limit, and add a preview picture for the site.
- Next research the Desk suggests: the 1913 to 1970 history pass and a truly blind re-run of the odds (Round 26), and nothing on Malaysia while the owner's pause holds (D-31-02).

Rules I always want: plain English for 18-year-old readers with English as a second language, no em-dashes and no semicolons, neutral words on every leader, people and faith, every fact dated and sourced, not financial advice. Store my requests word for word before summarizing them.
