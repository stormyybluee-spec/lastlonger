# Round 35 answers: the fault line round (Phase 7)

Written 2026-12-30 by the Desk for REQ-032. Round 35 is the first Full round with the Fault Line seat and the methods in use. It covers seven lines, registers 21 predictions with windows, and writes odds per quarter for each line. General education, not advice.

## 1. The owner's question

The owner asked, in short, whether the maths and theory side now gives the digging side the right thesis, key words and data points, so that the Desk makes predictions that can be scored, and said the 2008 case was a fair start.

The answer is yes, and it is now written down where it can be checked. engine/faultlines/DIGMAP.json joins the two sides:

1. 13 theories (TD-01 to TD-13), each with the idea in plain words, the form a thesis must take, the signature to look for, the data that tests it and search keys with operators, in English, Japanese and Chinese.
2. 7 lines, each with a thesis, the theories that can test it and a list of 39 data points to dig, each marked have, need, browse (for the browsing chat) or blocked.
3. 21 predictions, each tagged with the theories that produced it. When they resolve, python3 -I tools/dig_map.py score grades each theory by its Brier score, so the Desk learns which ideas work and which do not.

The 2008 case stays as the test bed: four theories rest on it (the rollover clock, the run on promises to pay, the leverage spiral and contagion through links). Each lane file in round35/lanes shows the thesis, the methods and the dig list for its line.

## 2. The court: blind numbers first, then the Desk

Three blind estimators wrote numbers before seeing the Desk's view or any market. The pool is the mean of their log odds. The Desk moved a number only with a reason it could write down.

| id | event | A | B | C | pool | market | Desk | why the Desk moved |
|---|---|---|---|---|---|---|---|---|
| P35-01 | The ICE BofA CCC and lower US high yield option-adjusted spread closes at 15.00 percentage points or more on any day from 4 January to 30 June 2027. | 40 | 26 | 40 | 35.0 | none | 35 | kept the pool |
| P35-02 | Any nontraded business development company or private credit interval or tender offer fund with net assets of 5 billion dollars and up pays out... | 86 | 95 | 95 | 92.9 | none | 94 | Search reports show proration at OCIC (about 30 percent paid in Q3 2026) and BCRED (about 9 percent asked in Q4 against 5). Two blind numbers already sat at 95 |
| P35-03 | The private credit line breaks in 2027: its break, as defined for FL-01, happens between 1 January and 31 December 2027. | 25 | 13 | 22 | 19.4 | none | 22 | Leg (d) was added before registration (CR-35-03), so the event is wider than the one the blind estimators priced |
| P35-04 | SOFR is 15 basis points or more above the interest rate on reserve balances (IORB) on at least one business day from 1 April to 30 September 2027. | 13 | 11 | 20 | 14.3 | none | 16 | The window covers the likely debt limit deal (Kalshi 37 to 40 by 1 July, 60 to 63 by 1 October) and the 30 June clearing deadline. In 2025 the cash refill after the deal pushed SOFR 15 or more over IORB on 8 days |
| P35-05 | The Federal Reserve's standing repo operations take in 25 billion dollars or more of Treasury collateral on at least one day from 1 January to 31... | 17 | 22 | 26 | 21.4 | none | 21 | kept the pool |
| P35-06 | The Treasury plumbing line breaks in 2027: its break, as defined for FL-02, happens between 1 January and 31 December 2027. | 7 | 7 | 9 | 7.6 | none | 8 | kept the pool |
| P35-07 | The 30-year Japanese government bond yield closes above 4.30 percent on any business day from 4 January to 31 March 2027. | 35 | 42 | 22 | 32.4 | none | 36 | Since 2023 about half of 62-day windows held a rise this large, and a March rise by the Bank of Japan is priced at about 72 percent. Momentum faded in the fourth quarter, so the Desk moves only part of the way |
| P35-08 | Japan's Ministry of Finance buys yen in the currency market (yen-buying intervention) on any day from 1 January to 30 June 2027. | 58 | 58 | 52 | 56.0 | none | 56 | kept the pool |
| P35-09 | The Japan rates and yen line breaks in 2027: its break, as defined for FL-03, happens between 1 January and 31 December 2027. | 31 | 29 | 21 | 26.8 | none | 27 | kept the pool |
| P35-10 | In China's official data for January 2027, new home prices fall from the month before in 50 or more of the 70 large and midsize cities. | 50 | 43 | 42 | 45.0 | none | 45 | kept the pool |
| P35-11 | China's 2027 government work report sets the quota of new special local government bonds above 4.4 trillion yuan. | 40 | 25 | 45 | 36.2 | none | 40 | An expert expects a slight rise and the December work conference asked for a more active budget, against a flat quota in 2025 and 2026 |
| P35-12 | The China property and local government debt line breaks in 2027: its break, as defined for FL-04, happens between 1 January and 31 December 2027. | 8 | 20 | 10 | 11.8 | none | 12 | kept the pool |
| P35-13 | The delinquency rate on US commercial real estate loans excluding farmland at all commercial banks is 1.60 percent or more for the first quarter... | 9 | 5 | 5 | 6.1 | none | 6 | kept the pool |
| P35-14 | Trepp's delinquency rate for office loans in US commercial mortgage bonds (CMBS) is 12.00 percent or more for March 2027. | 43 | 43 | 43 | 43.0 | none | 43 | kept the pool |
| P35-15 | The commercial property line breaks in 2027: its break, as defined for FL-05, happens between 1 January and 31 December 2027 (for part a, any... | 12 | 9 | 7 | 9.1 | none | 9 | kept the pool |
| P35-16 | The Nasdaq Composite closes at 22,079.91 or lower (20 percent below its record close of 27,599.89 on 6 October 2026) on any day from 4 January to... | 35 | 42 | 42 | 39.6 | none | 40 | kept the pool |
| P35-17 | CoreWeave files for bankruptcy, or misses a payment of interest or principal on its bonds or loans beyond the grace period, between 1 January and... | 13 | 8 | 9 | 9.8 | 18.5 | 13 | Markets price 14 (bankruptcy by the end of 2027) to 18.5 (default before 2028). Long shots on thin markets run high, so the Desk goes only part of the way from the blind 9.8 |
| P35-18 | The AI build-out line breaks in 2027: its break, as defined for FL-06, happens between 1 January and 31 December 2027. | 26 | 22 | 32 | 26.5 | none | 27 | kept the pool |
| P35-19 | Bitcoin closes below 40,000 dollars on any day from 1 January to 31 March 2027. | 45 | 50 | 50 | 48.3 | none | 48 | kept the pool |
| P35-20 | Strategy Inc. holds fewer bitcoin in its first disclosure of holdings dated on or after 31 March 2027 than in its disclosure for 31 December 2026... | 25 | 9 | 20 | 16.8 | none | 22 | Blind estimator B's base rate (no quarter with a lower count) missed the 2026 sales reported in May, July and August. A cash reserve of about 4.5 billion dollars still makes a sale in the first quarter less likely than not |
| P35-21 | The crypto leverage line breaks in 2027: its break, as defined for FL-07, happens between 1 January and 31 December 2027. | 8 | 6 | 5 | 6.2 | none | 6 | kept the pool |

## 3. Odds per quarter for each line

Chance that the line breaks in each quarter, given that it has not broken before (whole numbers). The blind row is the pool of three estimators. The Desk row moves only FL-01, for leg (d). The quarter numbers are whole numbers, so their total for 2027 can differ from the registered yearly number by up to 1 point (FL-07 adds up to 6.8 against 6 registered for P35-21). The registered yearly number is the one scored.

| line | row | 2027Q1 | 2027Q2 | 2027Q3 | 2027Q4 | 2028Q1 | 2028Q2 | 2028Q3 | 2028Q4 | 2027 | 2 years |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FL-01 Private credit and loans to weak firms | blind pool | 6 | 6 | 5 | 5 | 4 | 4 | 4 | 4 | 20.3 | 32.3 |
| FL-01 Private credit and loans to weak firms | Desk | 7 | 6 | 6 | 5 | 5 | 5 | 5 | 5 | 21.9 | 36.4 |
| FL-02 US Treasury market plumbing | blind pool | 2 | 1 | 2 | 3 | 2 | 1 | 2 | 2 | 7.8 | 14.1 |
| FL-02 US Treasury market plumbing | Desk | 2 | 1 | 2 | 3 | 2 | 1 | 2 | 2 | 7.8 | 14.1 |
| FL-03 Japan rates and the yen | blind pool | 8 | 8 | 7 | 7 | 7 | 6 | 7 | 6 | 26.8 | 44.1 |
| FL-03 Japan rates and the yen | Desk | 8 | 8 | 7 | 7 | 7 | 6 | 7 | 6 | 26.8 | 44.1 |
| FL-04 China property and local government debt | blind pool | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 11.5 | 21.6 |
| FL-04 China property and local government debt | Desk | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 11.5 | 21.6 |
| FL-05 Commercial property debts coming due | blind pool | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 8.7 | 15.8 |
| FL-05 Commercial property debts coming due | Desk | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 8.7 | 15.8 |
| FL-06 The money behind the AI build-out | blind pool | 8 | 8 | 7 | 7 | 6 | 6 | 6 | 6 | 26.8 | 42.8 |
| FL-06 The money behind the AI build-out | Desk | 8 | 8 | 7 | 7 | 6 | 6 | 6 | 6 | 26.8 | 42.8 |
| FL-07 Crypto leverage | blind pool | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 6.8 | 14.1 |
| FL-07 Crypto leverage | Desk | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 6.8 | 14.1 |

## 4. The S4 ruling

S4, a disorderly reset of the money system, stays at 15 for the near horizon. A line break as defined here is a local event (a fund that stops payouts, a 7 percent yen jump, a 30 percent fall in the Nasdaq). It is not a reset of the system. No fast gauge has crossed, and the case file's idea that gauges should move S4 is still untested. The court will look again when a line breaks or a fast gauge crosses.

## 5. Tripwires

Each line's tripwires are in the full seat file (engine/faultlines/FULL_2026-12-30.json) and on the site's tripwire table. The ones that would start a Full round: SOFR 25 basis points over IORB on any day, a large fund that stops payouts, a dollar above 165 yen or a 5 percent yen rise in a week, a public bond failure by a financing vehicle, a bank failure of 10 billion dollars or more, a CoreWeave default market above 35, and USDT or USDC below 0.98.

## 6. The surprisingly popular trial (MM-292, logged only)

Each blind estimator also guessed the other two's average. The tool prints the lean. It never moves a number.

- P35-01: actual mean 35.3 against guessed 34.7, 0.7 points, lean up
- P35-02: actual mean 92.0 against guessed 89.0, 3.0 points, lean up
- P35-03: actual mean 20.0 against guessed 21.0, -1.0 points, lean down
- P35-04: actual mean 14.7 against guessed 17.7, -3.0 points, lean down
- P35-05: actual mean 21.7 against guessed 25.0, -3.3 points, lean down
- P35-06: actual mean 7.7 against guessed 7.7, 0.0 points, lean none
- P35-07: actual mean 33.0 against guessed 34.7, -1.7 points, lean down
- P35-08: actual mean 56.0 against guessed 55.0, 1.0 points, lean up
- P35-09: actual mean 27.0 against guessed 26.7, 0.3 points, lean none
- P35-10: actual mean 45.0 against guessed 47.3, -2.3 points, lean down
- P35-11: actual mean 36.7 against guessed 39.3, -2.7 points, lean down
- P35-12: actual mean 12.7 against guessed 11.3, 1.3 points, lean up
- P35-13: actual mean 6.3 against guessed 8.7, -2.3 points, lean down
- P35-14: actual mean 43.0 against guessed 46.0, -3.0 points, lean down
- P35-15: actual mean 9.3 against guessed 9.7, -0.3 points, lean none
- P35-16: actual mean 39.7 against guessed 37.7, 2.0 points, lean up
- P35-17: actual mean 10.0 against guessed 12.0, -2.0 points, lean down
- P35-18: actual mean 26.7 against guessed 27.3, -0.7 points, lean down
- P35-19: actual mean 48.3 against guessed 47.0, 1.3 points, lean up
- P35-20: actual mean 18.0 against guessed 21.0, -3.0 points, lean down
- P35-21: actual mean 6.3 against guessed 7.0, -0.7 points, lean down

## 7. Pass C2 and the court's answers

Pass C2 ran after the court had registered its numbers, because the lanes were written after the court. The Plan puts C2 before the court. So the court answered each challenge with a dated row in the belief record (R-BELIEF-RECORD) and left the registered numbers as they are: the registered numbers are the ones scored. Four beliefs moved: P35-02 from 94 to 96, P35-05 from 21 to 16, P35-13 from 6 to 9 and P35-20 from 22 to 19.

| item | target | answer | what changed |
|---|---|---|---|
| CR-35-31 | R35E-04 | rebutted | claim R35E-04 gives October and November |
| CR-35-32 | R35A-04 | upheld | nothing |
| CR-35-33 | P35-02 | tested-found | belief P35-02 94 to 96, new claim R35A-11 |
| CR-35-34 | P35-03 | parked | nothing |
| CR-35-35 | P35-20 | tested-found | new claim R35G-12 |
| CR-35-36 | R35G-04 | upheld | belief P35-20 22 to 19 |
| CR-35-37 | R35G-06 | upheld | claim R35G-06 reworded |
| CR-35-38 | R35B-11 | rebutted | new claim R35B-12 |
| CR-35-39 | P35-05 | upheld | belief P35-05 21 to 16, new claim R35B-13 |
| CR-35-40 | P35-17 | upheld | court ruling on P35-17 (below) |
| CR-35-41 | R35D-01 | tested-found | claim R35D-01 cites all three releases |
| CR-35-42 | P35-08 | rebutted | new claim R35C-12 |
| CR-35-43 | P35-07 | rebutted | new claim R35C-13 |
| CR-35-44 | P35-15 | rebutted | new claim R35E-08 |
| CR-35-45 | P35-13 | upheld | belief P35-13 6 to 9, lane text fixed, new claim R35E-09 |
| CR-35-46 | R35F-05 | parked | nothing |

Ruling on P35-17 (CR-35-40): the event text decides. A rating firm's default call is a source that a named event happened, a court filing or a missed payment beyond the grace period, not an event of its own. A swap of notes for less with no missed payment and no filing does not count. The blind estimators priced the same text.

Correction on P35-20 (CR-35-36): the court moved P35-20 above the blind pool because the 2026 sales seemed to break blind estimator B's base rate of no quarter with a lower count. News reports show the count was 847,363 in late June and 847,666 on 28 September, so the third quarter ended higher despite the sales. The reason was weaker than written. The belief record now says 19.

## 8. Measured at once

- Fault lines with a dated clock confirmed by a record inside the horizon: 3 of 7 (FL-02, FL-03, FL-07), listed. The other 4 stay on watch until a record confirms a date.
- Tail gaps found: 6 (engine/faultlines/FULL_2026-12-30.json). The largest open one is in FL-06: markets price a default before 2028 at 12.5 to 28.5 for other AI computing borrowers, and if two or more of them borrowed 5 billion dollars or more, the Desk's 27 for the line may be low. Which of them did is now a dig item.
- Predictions registered: 21, each with a window, a resolution rule and the methods that made it. 11 near the edges carry failure paths that add up.
- After 30 resolve, the Desk will measure resolution (target above 0.125), reliability (near 0.012), the share of calls near the edges, and false alarms per warning.

Information, not instruction.

## Update, 31 December 2026 (REQ-033, SRC-033A, D-35-06)

A browsing Claude chat read pass 3 of the browse list in the owner's browser. The answers above are kept as written on 30 December. What changed:
- FL-07, crypto leverage: Strategy's own ledger shows 6,948 coins sold in 2026, 6,916 of them from 30 June to 10 August, not 5,226 in July and August (R35G-04). The quarter-end count still rose, so P35-20's reasoning stands. The ledger showed 855,000 coins at its 21 December entry, and the baseline for P35-20 is fixed after Strategy's first disclosure of 2027 (R35G-14). Strategy's shares fell 59.89 percent in 52 weeks (R35G-15).
- FL-06, the AI build-out: CoreWeave's own report shows about 10,572 million dollars of debt due within 12 months of 30 September 2026. Its debt note has no table by year, so the secondary 10.974 billion for 2027 is not confirmed (R35F-05). P35-17 stays at 13.
- FL-05, commercial property: the trade report itself gives Trepp's office rate of 11.87 percent for November (R35E-04). MBA puts 2027 maturities at 652 billion dollars (R35E-10).
- FL-04, China: the IMF puts the debt of financing vehicles at 50.9 percent of GDP in 2025 (R35D-11). The BIS credit gap is minus 7.685 in mid 2026, and the debt service ratio rose to 19.0 (R35D-12).
- FL-02, Treasury plumbing: the SEC's own page keeps 30 June 2027 for repo clearing (R35B-09).
- FL-01, private credit: OCIC's and OTIC's fourth quarter offers close on 31 December 2026 and pay on 29 January 2027 (R35A-12). Their results are on pass 4, where the owner allowed EDGAR for this row only (D-BRW-03).

Information, not instruction.
