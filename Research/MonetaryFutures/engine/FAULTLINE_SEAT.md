# The Fault Line seat (plan version 7.0 proposal, Phase 5 of REQ-031)

Status: PROPOSED. The seat's tools exist and its first pressure scan ran as a dry run on 30 December 2026 (engine/faultlines/). Nothing here is in force. The new rules in section 8 need the owner's yes after the Phase 7 pilot (Phase 6). The role card goes into engine/ROLES.md and PLAN section 8.11 in Phase 6.

## 1. What the seat is for

A fault line is where pressure builds before an earthquake. This seat looks for them in money, debt and markets. The case file (engine/CASE_2008.md) found that the people who saw 2008 coming did not have a better mood reading. They read the loan files, knew when the teaser rates reset, and checked who would take the loss. The seat copies that habit:

- find where debts or promises are stretched (the pipes)
- find the dated trigger that can make them snap (the clock)
- find who is paid not to look, who loses and who catches the fall (the other side)
- compare all of that with the price the market puts on it

The seat does not predict the date of a crash from mood or charts. A line with no dated trigger stays a watch, not a fault line.

## 2. Who runs it and when

- The main loop's model, on the strong tier, at high effort or above. It is a checking seat in the sense of R-CHECKER-SEAT.
- Every Full round: the full seat, with odds for each quarter, blind numbers first, and registered predictions.
- Every Desk round: a pressure scan. It refreshes the board, the clocks and the tripwires. It writes no new odds and registers nothing.
- Budget for a pressure scan: about 40 records and no helpers. The first scan used 39 records.
- Blind estimator helpers run only in a Full round, under the approved Phase 7 plan.

## 3. Work order

The order matters. Prices come after the blind numbers, so the market cannot anchor them (R-BLIND-FIRST).

1. Board. `python3 -I tools/fault_scan.py . fetch --raw DIR` downloads the current series with a record of each fetch. `python3 -I tools/fault_scan.py . board --base DIR1 --raw DIR2` builds engine/faultlines/BOARD_<date>.json and .md. All self-checks must pass (18 today, including the check that the curve formula gives back the file's own yields).
2. Pipes. Primary records for households, companies, banks, other lenders, governments and crypto. Each pipe names who is stretched, by how much, and its source.
3. Clock. Dated triggers: debts coming due, rate resets, refinancing needs, legal deadlines, policy meetings, redemption windows. Each date carries a kind and a source, and says whether a record confirms it. An estimate (for example, when the debt limit binds at the past year's pace) is kept, marked not confirmed, and explained.
4. Other side. Three lists: paid to look away, takes the loss, the backstop.
5. Gauges. Methods in use from the library first (engine/scorecards/METHODS.md). Methods on trial, the case file's thresholds and raw readings are labelled as such and never feed a number alone. Slow and fast gauges are kept apart and never averaged.
6. Blind numbers (Full round only). Each estimator writes odds for each of the next 8 quarters before seeing market prices, the Desk's numbers or the other estimators. In the trial (section 5) each also guesses the others' average.
7. Price check. Prediction markets, option prices and credit spreads, against the Desk's number. Two lists: the cheapest tails (the market says very unlikely, the evidence says much likelier) and the fears the evidence does not support (R-TAIL-GAP).
8. Consensus heat. Official words, the forecasters' lean (MM-290), the Fed's survey of market contacts, and the dissent radar: experts with a dated view and a record of calls, cited by id only (section 7).
9. Case file checks. Disclosure watch (new reporting that can expose hidden risk), the relief-rally rule (one good month does not cancel a fast gauge that has crossed) and the field check (primary filings and local data, not summaries).
10. Output. Write engine/faultlines/FL_<date>.json, run `python3 -I tools/check_faultlines.py engine/faultlines/FL_<date>.json --root .` until it says OK, then `python3 -I tools/fault_scan.py . page engine/faultlines/FL_<date>.json` for the readable page.
11. Court (Full round only). The round's court decides which lines are listed, the odds that stand and any change to the scenario numbers. Tripwires go to the Sentinel tables only after the court.

## 4. The file

One JSON file per run, checked by tools/check_faultlines.py.

Top level: id, kind (pressure scan or full), date, board, horizon_quarters, quarters, lines, dissent_radar, records, costs, notes. A full run adds tail_gaps.

Each line: id, name, crack (plain words), status (listed, watch, candidate, dropped), rank, why_rank, pipes, clock, other_side, gauges, price_check, consensus (official_words, heat, dissent), evidence_for, evidence_against, wrong_if, tripwires (indicator, now, trigger, starts), gaps, odds, predictions.

The checker fails a file when:
- a field is missing, or the quarters are not the 8 after the scan date
- a source is not a record of the file, a gauge on the named board or a Desk card
- a clock date is not a real date, has no kind or source, or does not say whether a record confirms it
- a listed line has no confirmed date inside the horizon (R-CLOCK)
- a pressure scan carries odds or predictions (R-BLIND-FIRST)
- a full run lacks blind and Desk odds for each quarter as whole numbers from 0 to 99, predictions for a listed line, or a reason for each tail gap
- a dissenter is named by anything but an id, a name from the private expert map appears, or an email address appears
- the text has a dash, a semicolon, a gendered pronoun or an AI model name, or lacks "Information, not instruction."

## 5. How numbers are made in a Full round

- Odds over a window: `python3 -I tools/hazard.py window h1 h2 ...` turns odds for each quarter into the chance the break first comes in each quarter and the chance it has come by the end of each quarter.
- Base rates: `python3 -I tools/hazard.py rate K M Q`. For S4 (a disorderly reset) the base rate is 6 of 28 two-year windows since 1971, about 3.0 percent a quarter. A base rate is the starting point, not the answer.
- Pooling: `python3 -I tools/hazard.py combine p1 p2 ...` gives the mean in log odds. The extremizing step of MM-290 was tested on the Survey of Professional Forecasters only, so the seat uses a factor of 1 (no extremizing) for its own helpers until a factor is tested on them.
- Scoring: `python3 -I tools/hazard.py score ...` gives a Brier score for each live quarter. Being early costs points and a false alarm costs its window chance squared (R-FALSE-ALARM).
- The surprisingly popular trial (MM-292): each blind estimator also guesses the others' average. `combine --others` logs which way the surprise leans. It never moves a number. The math map rated MM-292 a design for future Desk surveys. A preregistered 2020 study, read on a single retry for BLK-043, found the method slightly better than other ways of pooling forecasts of future events only when the forecasters were tested experts. The trial therefore runs, is logged and is scored, and nothing more.

## 6. The link to the scenario numbers

- The gauges feed S4 (a disorderly reset, 15 today) only through a round's court.
- The case file's two-step idea is a hypothesis, never tested: slow gauges raise S4 a little and start a clock watch, and a fast gauge, once crossed, sets a dated window. On 30 December 2026 one slow gauge was on (T2, home prices against rents) and no fast gauge had crossed. Under the hypothesis that means a clock watch, not a dated window. S4 was not changed.
- Signs on a single line (for example, bitcoin's fall or the jump in the lowest rated bond spread) are not case file gauges. The court weighs them as evidence for that line.

## 7. Privacy and style

- D-FL-02: the expert map is private. Files the seat commits name dissenters by id only (EX-001 style). Names, views and quotes go to engine/experts/, which git ignores. The checker fails on any name from vault/experts.jsonl. The proposal's line that put the expert map in the AI pack is replaced by D-FL-02.
- Method authors who are also in the private map are cited by paper title and MM id, not by name, in tools and seat files.
- No personal data in requests to outside services. Services that ask automated clients for contact details (for example, the SEC's filing service) are not used unless the owner decides.
- Blocked sources follow R-BLOCKED-SOURCE: no tricks around a block, log it in vault/blocked.jsonl, never treat a summary as the record.
- House style: plain English, no dashes, no semicolons, they or names for people, neutral words for leaders, firms and nations. Every output ends with "Information, not instruction."

## 8. Proposed rules (Phase 6, not in force)

| Rule | Text | Support built in Phase 5 |
|---|---|---|
| R-AS-OF | A test of a method on the past uses only data as known then, runs as code, and names the data dates. | tools/method_trial.py (Phase 4) |
| R-METHOD-BAR | A method is used only after a test written in advance, on years it never saw, beats a simple benchmark by the set margin. Every method tried is counted. | engine/scorecards/METHODS.md, the joint luck check across 30 tries |
| R-CLOCK | A prediction about a break names its trigger and its window, with odds for each quarter, so being early is scored and not hidden. | check_faultlines.py: a listed line needs a confirmed date. hazard.py window and score |
| R-TAIL-GAP | Every Full round lists the biggest gaps in the tails between the Desk's odds and the market's, each with a reason. | check_faultlines.py: a full run's tail gaps need reasons |
| R-DISSENT-RECORD | A dissenting expert's view reaches the court with their record, hits and false alarms both, never on fame alone. | the dissent field: ids, early callers, fresh views and the count of past calls by outcome |
| R-FALSE-ALARM | Warnings are scored like predictions, so crying wolf costs points. | hazard.py score |

## 9. What the dry run showed (30 December 2026)

The first pressure scan (engine/faultlines/FL_2026-12-30.json and SCAN_2026-12-30.md) made 39 fetches: 34 answered (two of them the single retries of two busy pages, and one an old search that a better one replaced), 2 were busy on the first try, and 3 were cut off at one share price site (BLK-046). Ranked by where a Full round should look first:

1. US Treasury market plumbing: the debt limit binds around late February or March 2027, with almost no reverse repo buffer for the refill after a deal, and hedge fund leverage at its highest since the data began in 2013.
2. Crypto leverage: already breaking inside crypto (bitcoin fell 47 percent in the six weeks to 4 December), with a narrow pipe to the wider system.
3. Private credit: defaults at the upper end of their short history, the lowest rated bond spread near a three-year high, bank loans to nonbank lenders up 19 percent, and fading attention.
4. Japan rates and the yen: 30-year yields near their series record, the yen near its weakest of the year, rate rises still expected, and not on the Fed survey's list of top risks.
5. The money behind the AI build-out: large and priced by markets, but the most watched risk of all and no confirmed date.
6. Commercial property: little pressure read today, and the maturity totals were not read.
7. China property and local government debt: unread today.

Lessons for the seat:
- The clock is the slowest part. Four of seven lines had no date confirmed by a record.
- The tested gauges cover the US business cycle. Five of seven lines have no tested gauge, so the next method trials should test line gauges (for example, the lowest rated bond spread for private credit, and the repo spread for the Treasury market).
- The private expert map is silent on Japan, China property and commercial property, because it was built to find methods.
- Building the board found a real bug in the Phase 4 test (the curve file's missing value code). It was fixed, batch 1 was rerun, and only trial B2 changed (engine/methods/TRIAL_PLAN.md, section 11).

## 10. Limits

- A pressure scan's rank is judgment, not odds.
- Some prediction markets are thin (the debt limit markets trade hundreds of contracts) and long shots are often overpriced.
- The case file is one episode. The two-step idea and the rank rule are untested.
- The expert map favours people known for past early calls, so the dissent record counts false alarms as well as hits.
- FRED's ICE bond spread series cover only the last three years, so their percentiles are short.

## 11. Phase 7 (needs the owner's yes)

One Full round on these lines, with blind estimators, odds for each quarter, registered predictions with windows, and the surprisingly popular trial. Before it, the seat should close the gaps the dry run listed: a confirmed date for private credit, AI and commercial property, line gauges, China's official data, and dated views for the silent lines.

What is measured: at once, the lines with a dated clock, the tail gaps found and the predictions registered. After 30 of the new predictions resolve, resolution above 0.125 with reliability near 0.012, the score on calls near the edges, and false alarms per warning.

Sources: engine/CASE_2008.md, engine/PROPOSAL_2026-12-27_FAULTLINES.md, engine/scorecards/METHODS.md, engine/MATHMAP_2006-2026.md, engine/methods/TRIAL_PLAN.md, engine/faultlines/.

Information, not instruction.
