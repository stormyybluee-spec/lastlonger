# The Vault (Intelligence stack, background store)

Built 2027-01-02. Files: https://neetmonetary.netlify.app/ai/vault/prices.csv (one row per price reading: venue, session, settle or intraday, source), https://neetmonetary.netlify.app/ai/vault/decisions.jsonl (each Desk decision with the rule ids and plan version it relied on), https://neetmonetary.netlify.app/ai/vault/rules.json (each rule with its start date and changes). Owner requests and pasted transcripts are kept in the private repo, not here.


Built by tools/build_vault.py. Do not edit by hand. Ask the Vault with `python3 -I tools/ask_vault.py . "your question"`.

## What is stored

| kind | count |
|---|---|
| blocked_source | 59 |
| claim | 3618 |
| dataset | 220 |
| decision | 171 |
| lead | 45 |
| plan_version | 4 |
| prediction | 230 |
| price | 349 |
| reading | 126 |
| request | 39 |
| review | 188 |
| round | 45 |
| rule | 50 |
| source | 15 |
| links | 6101 |

## Open carry-over from owner requests (what was asked but not yet done)

- REQ-002 (2026-11-16, Each of the seven questions becomes its own deeper chapter): Round 19 draft, review and publish / Round 22 the lever / Epilogue revision grading the owner's four points
- REQ-006 (2026-12-11, Lioness S1 AI Mode conversation: oil, market plumbing, briefing tiers): Four leads in PLAN 5.8 still to verify: 23/5 US stock trading, relabelled Malaysian crude mirror-data test, supply-shock base rates, off-hours oil volume / No fact from the conversation went to the Desk
- REQ-008 (2026-12-23, Plain answers, the open items, an X post, and a rule for blocked sites): P5-48 SWIFT yuan share: waiting on owner for the September 2026 tracker file (BLK-001) / Price-diet slimming of 37 older cards: waiting on owner yes or no / Gallery preview picture: waiting on owner yes or no
- REQ-010 (2026-12-23, Curiosity questions from the whole evidence stack): No question researched yet: the owner chooses which to run / Facts marked memory, to verify in the readers files were not fetched
- REQ-031 (2026-12-27, Plan how the stack can spot a coming break early, with an expert map and a math map): Copies of the film's script are not used, because unofficial copies are not legal open sources. The studio's own copy refused the machine (BLK-032), so the real record is read instead / The BIS credit gap figure, ABX index prices and credit default swap prices: the BIS portal was busy (BLK-035), and the two price series were never free / The texts of fetched papers, because many are publisher copies. Each fetch is kept with its hash so the quotes can be checked again / 91 people who did not meet the entry rule, listed with the reason in engine/EXPERTS.md. Only one self-taught claim could be backed by a source / Six method papers moved from KEEP to DROP because only in-sample evidence or an abstract could be read / Pages that refused the machine: BLK-036 to BLK-043, four of them on the browse list for the owner / The quarterly BIS credit gap and the debt service ratio: the BIS data service was not tried again in Phase 4 (BLK-035), so the yearly gap from the Macrohistory database stood in for it / 23 of the 51 methods wait for Phase 4 batch 2, because they need daily market prices, more code, settled prediction markets or the BIS data / The UK gilt crisis of 2022 and the US bank failures of 2023 are not yet in the test, because they were not recessions and come after the long history data end in 2020 / The raw data files of the Phase 4 test are not stored in the repository. Their addresses and hashes are, with every forecast the test made

## Waiting on the owner: sources a tool could not open (PLAN 8.7)

- BLK-009 (waiting on owner): China's original customs figures for crude oil from Malaysia (the ASNB part was read on 24 Dec 2026, SRC-009). Ask: After about 20 January 2027, open China customs (english.customs.gov.cn or stats.customs.gov.cn in a browser without an ad blocker) and send crude oil imports from Malaysia for December 2026, in tonnes
- BLK-030 (waiting on the 31 January 2027 deadline (D-20-03, D-20-04)): The IEA Oil Market Report of December 2026: the world supply and demand balance for the first quarter of 2027. Ask: If any news report or free IEA page quotes the December 2026 report's world balance for the first quarter of 2027, send that sentence. The table itself is for subscribers, so do not try to get around it. P20-20 is void if no source shows the figure by 31 January 2027 (D-20-03)
- BLK-038 (waiting on owner): The long-run US stock data (monthly prices, dividends, earnings and consumer prices from 1871) at the data site linked from the Yale data page. Ask: Only if Phase 4 still cannot reach it: download the monthly data file from the Yale page or the data site and share it
- BLK-045 (waiting: a fuller, slower pull in a later batch): Kalshi's public list of settled markets, for Fed decisions, CPI and GDP. Ask: None. A slower pull with fewer requests a minute can fix this in a later batch
- BLK-047 (waiting on owner: read again after Strategy's first disclosure of 2027): Strategy's own page of bitcoin purchases and holdings, with the date and size of each purchase or sale. Ask: None needed now. The browsing chat reads the page (browse list, pass 3)
- BLK-048 (waiting on owner: Trepp's own report, and December 2026): A trade news story on Trepp's report of delinquent loans in commercial mortgage bonds for November 2026, office loans included. Ask: None needed now. The browsing chat reads Trepp's own report (browse list, pass 3)
- BLK-050 (waiting on owner: results after the offers close. EDGAR allowed for this item only (owner, 31 Dec 2026, D-BRW-03)): Final results of the fourth quarter 2026 tender offers at large nontraded private credit funds: Blue Owl Credit Income Corp (OCIC), Blue Owl Technology Income Corp (OTIC) and Ares Strategic Income Fund (ASIF). Ask: Optional: say whether the browsing chat may open the SEC's filing pages (EDGAR) in your browser. Until then it uses the funds' own pages and press releases
- BLK-051 (waiting on owner: the table by year in Item 2 of the same report): CoreWeave's quarterly report for the quarter ended 30 September 2026: the debt note by facility and the payments due by year. Ask: None needed now. The browsing chat reads the report from the company's own investor pages (browse list, pass 3)

## Leads waiting for a round (vault/leads.jsonl, PLAN 5.10)

Leads from posts on X, not evidence. Nothing here is a Desk finding. A round reads the record first, and only what the record says can enter the stack.

45 leads, 26 waiting: 6 FIT candidates (sent to the collection manager), 5 OPEN, 15 SIDE. 3 probed by the curiosity seat (CQ-002 in CU-006, CQ-033 in CU-004, CQ-041 in CU-005, see vault/curiosity.json). Records the waiting FIT candidates point to:

- CQ-001 (Pipes): FRED M1SL, M2SL and GDP. Fed H.6 release note on the 2020 change. BEA nominal GDP for Q3 2026.
- CQ-009 (Gold): A public mining cost model (for example Cambridge or MacroMicro). Daily fees, transaction count and hash rate from public chain data.
- CQ-016 (Owners): National Association of Realtors, Profile of Home Buyers and Sellers 2007 and 2025.
- CQ-018 (Rails): GENIUS Act text, the effective date section. Treasury and OCC final rules in the Federal Register.
- CQ-024 (Owners): Full interview video or transcript (host named Sean). Musk's original statement.
- CQ-039 (Debt): US Treasury daily par yield curve, 31 December 2026.

## Rule-change sweep: decisions to re-check

A flag means a rule this decision relied on has changed since, or a new rule now covers the same ground. Re-check the decision under today's rules, then add a line to vault/rechecks.jsonl to clear the flag.

None.

## Price diet check (PLAN 8.6: at most two prices or money figures in the visible part of a Desk card, five in the whole card)

Cards made before version 5.3 are listed so they can be slimmed when next touched.

- round2/r2_data.json item Q2: 6 visible, 13 in the whole card
- round2/r2_data.json item M1: 6 visible, 11 in the whole card
- round2/r2_data.json item M2: 6 visible, 13 in the whole card
- round2/r2_data.json item Q4: 2 visible, 12 in the whole card
- round2/r2_data.json item Q5: 3 visible, 3 in the whole card
- round2/r2_data.json item M10: 4 visible, 6 in the whole card
- round2/r2_data.json item M11: 13 visible, 20 in the whole card
- round2/r2_data.json item Q8: 6 visible, 9 in the whole card
- round2/r2_data.json item M14: 6 visible, 10 in the whole card
- round2/r2_data.json item M17: 3 visible, 4 in the whole card
- round20/r20_data.json item R20-4: 3 visible, 3 in the whole card
- round20/r20_data.json item R20-5: 5 visible, 12 in the whole card
- round20/r20_data.json item R20-6: 7 visible, 13 in the whole card
- round20/r20_data.json item R20-7: 10 visible, 19 in the whole card
- round20/r20_data.json item R20-8: 3 visible, 8 in the whole card
- round20/r20_data.json item R20-11: 4 visible, 8 in the whole card
- round20/r20_data.json item R20-12: 8 visible, 9 in the whole card
- round20/r20_data.json item R20-13: 7 visible, 12 in the whole card
- round20/r20_data.json item R20-15: 4 visible, 5 in the whole card
- round23/r23_data.json item R23-12: 3 visible, 7 in the whole card
- round3/r3_data.json item R3-1: 6 visible, 14 in the whole card
- round3/r3_data.json item R3-9: 7 visible, 13 in the whole card
- round3/r3_data.json item R3-3: 5 visible, 9 in the whole card
- round3/r3_data.json item R3-8: 6 visible, 6 in the whole card
- round3/r3_data.json item R3-11: 2 visible, 13 in the whole card
- round4/r4_data.json item R4-2: 3 visible, 9 in the whole card
- round4/r4_data.json item R4-12: 6 visible, 8 in the whole card
- round4/r4_data.json item R4-6: 3 visible, 3 in the whole card
- round4/r4_data.json item R4-7: 1 visible, 12 in the whole card
- round4/r4_data.json item R4-9: 3 visible, 5 in the whole card
- round5/r5_data.json item R5-4: 9 visible, 12 in the whole card
- round5/r5_data.json item R5-1: 9 visible, 12 in the whole card
- round5/r5_data.json item R5-5: 8 visible, 14 in the whole card
- round5/r5_data.json item R5-6: 4 visible, 13 in the whole card
- round5/r5_data.json item R5-14: 0 visible, 10 in the whole card
- round5/r5_data.json item R5-17: 5 visible, 10 in the whole card
- round5/r5_data.json item R5-18: 0 visible, 9 in the whole card

## Official data readings (vault/data/readings.csv, REQ-039)

126 readings from 36 of the 220 catalog datasets (32 of 68 Tier 1). 87 read, 22 computed, 16 second-hand, 1 lead. A second-hand reading comes from a report that quotes the record, and a lead waits for its record to be read.

| dataset | series | value | for | status | tier, depth | id |
|---|---|---|---|---|---|---|
| FIN-02 | Treasury futures, leveraged funds net position, six contracts, face value | -893.3 billion dollars (minus = net short) | 2026-12-28 | computed | T0 D3 | D37-001 |
| FIN-02 | Treasury futures, asset managers net position, six contracts, face value | 1201.3 billion dollars | 2026-12-28 | computed | T0 D3 | D37-002 |
| FIN-02 | 10-year Treasury note futures, leveraged funds net | -2696935 contracts | 2026-12-28 | read | T0 D3 | D37-003 |
| FIN-02 | 10-year Treasury note futures, asset managers net | 3256758 contracts | 2026-12-28 | read | T0 D3 | D37-004 |
| FIN-02 | E-mini S&P 500 futures, leveraged funds net | -435924 contracts | 2026-12-28 | read | T0 D3 | D37-005 |
| FIN-02 | E-mini S&P 500 futures, asset managers net | 939191 contracts | 2026-12-28 | read | T0 D3 | D37-006 |
| FIN-02 | Euro FX futures, leveraged funds net | -84354 contracts | 2026-12-28 | read | T0 D3 | D37-007 |
| FIN-02 | Japanese yen futures, leveraged funds net | -40599 contracts | 2026-12-28 | read | T0 D3 | D37-008 |
| FIN-02 | 3-month SOFR futures, leveraged funds net | -1954962 contracts | 2026-12-28 | read | T0 D3 | D37-009 |
| FIN-02 | CME bitcoin futures, leveraged funds net | -4845 contracts | 2026-12-28 | read | T0 D3 | D37-010 |
| FIN-01 | WTI crude (NYMEX) futures, managed money net | -853 contracts | 2026-12-28 | read | T0 D3 | D37-011 |
| FIN-01 | Henry Hub natural gas (NYMEX) futures, managed money net | -226762 contracts | 2026-12-28 | read | T0 D3 | D37-012 |
| FIN-01 | Gold (COMEX) futures, managed money net | 104473 contracts | 2026-12-28 | read | T0 D3 | D37-013 |
| FIN-01 | Silver (COMEX) futures, managed money net | -3827 contracts | 2026-12-28 | read | T0 D3 | D37-014 |
| FIN-01 | Platinum (NYMEX) futures, managed money net | -9282 contracts | 2026-12-28 | read | T0 D3 | D37-015 |
| FIN-01 | Copper (COMEX) futures, managed money net | 29568 contracts | 2026-12-28 | read | T0 D3 | D37-016 |
| FIN-01 | Corn (CBOT) futures, managed money net | -249304 contracts | 2026-12-28 | read | T0 D3 | D37-017 |
| FIN-01 | Soybeans (CBOT) futures, managed money net | 108365 contracts | 2026-12-28 | read | T0 D3 | D37-018 |
| FIN-01 | WTI crude (NYMEX) futures, producers and merchants net | 395202 contracts | 2026-12-28 | read | T0 D3 | D37-019 |
| FIN-13 | SOFR (secured overnight financing rate) | 4.2 percent | 2026-12-30 | read | T3 D3 | D37-020 |
| FIN-13 | DVP repo transaction volume, total (preliminary) | 3.233 trillion dollars | 2026-12-30 | read | T0 D3 | D37-021 |
| FIN-13 | Tri-party repo transaction volume, total (preliminary) | 2.455 trillion dollars | 2026-12-29 | read | T0 D3 | D37-022 |
| FIN-13 | Money market funds' repo cleared through FICC | 1.06 trillion dollars | 2026-11-30 | read | T0 D3 | D37-023 |
| FIN-14 | Qualifying hedge funds, gross assets | 13.869 trillion dollars | 2026-09-30 | read | T0 D3 | D37-024 |
| FIN-14 | Qualifying hedge funds, net assets | 5.573 trillion dollars | 2026-09-30 | read | T0 D3 | D37-025 |
| FIN-14 | Qualifying hedge funds, repo borrowing | 3.246 trillion dollars | 2026-09-30 | read | T0 D3 | D37-026 |
| FIN-14 | Qualifying hedge funds, long Treasury exposure | 2.345 trillion dollars | 2026-09-30 | read | T0 D3 | D37-027 |
| FIN-14 | Qualifying hedge funds, short Treasury exposure | 1.477 trillion dollars | 2026-09-30 | read | T0 D3 | D37-028 |
| FIN-14 | Relative value funds, leverage (gross asset weighted) | 24.683 times | 2026-09-30 | read | T0 D3 | D37-029 |
| FIN-54 | FICC sponsored repo volume | 1.053 trillion dollars | 2026-10-05 | read | T0 D3 | D37-030 |
| FIN-29 | Japanese residents' net purchases of foreign long-term bonds, one week | -13617 100 million yen (minus = net sale) | 2026-12-13 to 2026-12-19 | read | T0 D3 | D37-031 |
| FIN-29 | Japanese residents' net purchases of foreign long-term bonds, 2026 to 19 December | -58049 100 million yen | 2026-01-01 to 2026-12-19 (50 weeks) | computed | T0 D3 | D37-032 |
| FIN-29 | Foreign investors' net purchases of Japanese long-term bonds, 27 September to 19 December 2026 | 95092 100 million yen | 2026-09-27 to 2026-12-19 (12 weeks) | computed | T0 D3 | D37-033 |
| FIN-29 | Foreign investors' net purchases of Japanese short-term bills, 2026 to 19 December | -219345 100 million yen | 2026-01-01 to 2026-12-19 (50 weeks) | computed | T0 D3 | D37-034 |
| FIN-48 | Taiwan central bank net foreign exchange purchases, 2026 Q2 | -44.46 100 million US dollars (minus = net dollar sale) | 2026 Q2 | read | T0 D3 | D37-035 |
| FIN-48 | Taiwan central bank net foreign exchange purchases, 2026 Q1 | -125.93 100 million US dollars (minus = net dollar sale) | 2026 Q1 | read | T0 D3 | D37-036 |
| FIN-48 | Taiwan central bank net foreign exchange purchases, 2025 Q4 | -68.48 100 million US dollars (minus = net dollar sale) | 2025 Q4 | read | T0 D3 | D37-037 |
| FIN-48 | Taiwan central bank net foreign exchange purchases, 2025 Q3 | +12.87 100 million US dollars (minus = net dollar sale) | 2025 Q3 | read | T0 D3 | D37-038 |
| FIN-48 | Taiwan central bank net dollar purchases, 2025 | 77 100 million US dollars (about 0.8% of GDP) | 2025 | read | T2 D2 | D37-039 |
| GEO-16 | Foreign Terrorist Organization designation notices in the Federal Register, 2026 | 8 notices | 2026-01-01 to 2026-12-31 | read | T1 D3 | D37-040 |
| GEO-02 | US travel advisory for Cuba | Level 3: Reconsider travel advisory level | 2026-12-28 | read | T2 D3 | D37-041 |
| GEO-02 | US travel advisories for Greenland and Denmark | Level 2: Exercise increased caution advisory level | 2026-11-23 | read | T2 D3 | D37-042 |
| GEO-02 | US travel advisories for Iran and Iraq | Level 4: Do not travel advisory level | 2026-10-23 | read | T2 D3 | D37-043 |
| GEO-17 | US aircraft carriers in the Arabian Sea | 2 carriers (Bush CVN-77 and Roosevelt CVN-71) | 2026-12-28 | second-hand | T4 D1 | D37-044 |
| GEO-06 | Iran's uranium enriched up to 60%, IAEA estimate | 440.9 kilograms (estimate as of 13 June 2025) | 2025-06-13 | read | T2 D3 | D37-045 |
| LOG-03 | JMIC threat level for the Strait of Hormuz | severe threat level | 2026-12-27 | second-hand | T4 D1 | D37-046 |
| GEO-05 | PLA aircraft sorties detected around Taiwan in one day | 7 sorties (with 6 PLAN ships, 5 sorties across the median line) | 2026-12-28 06:00 to 2026-12-29 06:00 (UTC+8) | second-hand | T4 D1 | D37-047 |
| GEO-04 | China navigation warning: no-entry military task in the Bohai Strait and northern Yellow Sea | 2 weeks duration (16:00 on 27 December 2026 to 16:00 on 10 January 2027) | 2026-12-27 to 2027-01-10 | second-hand | T4 D1 | D37-048 |
| GEO-03 | FAA advisory NOTAM for Venezuela (Maiquetia FIR), the newest one found | KICZ A0011/26 notice (caution at all altitudes) | 2026-01-04 to 2026-02-02 | read | T1 D3 | D37-049 |
| ENE-22 | US commercial crude oil stocks, excluding SPR | 428269 thousand barrels | week ending 2026-12-25 | read | T0 D3 | D37-050 |
| ENE-07 | US Strategic Petroleum Reserve stocks | 255741 thousand barrels | week ending 2026-12-25 | read | T0 D3 | D37-051 |
| ENE-22 | US distillate fuel oil stocks | 119384 thousand barrels | week ending 2026-12-25 | read | T0 D3 | D37-052 |
| ENE-02 | US Lower 48 electricity demand, calendar year 2026 | 4411.5 terawatt hours | 2026 | computed | T0 D3 | D37-053 |
| ENE-02 | US Lower 48 electricity demand, highest day of 2026 | 15.29 terawatt hours | 2026-07-02 | computed | T0 D3 | D37-054 |
| ENE-08 | OPEC crude oil production, secondary sources | 27.663 million barrels a day (up 0.447 on October) | 2026-11 | second-hand | T4 D1 | D37-055 |
| ENE-19 | Aramco Arab Light official selling price to Asia, January 2027 loadings | -8.00 dollars a barrel against Oman/Dubai | 2027-01 | lead | T4 D1 | D37-056 |
| ENE-19 | Aramco Arab Light official selling price to Asia, October 2026 loadings | -2.00 dollars a barrel against Oman/Dubai | 2026-10 | second-hand | T3 D1 | D37-057 |
| MFG-16 | DRC cobalt export quota, 2026 | 96600 tonnes (87,000 base and 9,600 strategic) | 2026 | second-hand | T4 D1 | D37-058 |
| MFG-16 | Indonesia nickel ore production plan (RKAB), 2027 | 225 to 250 million tonnes | 2027 | second-hand | T4 D1 | D37-059 |
| ITA-11 | Section 1260H list notice of June 2026 | FR 2026-11571 Federal Register notice (dated 5 June, published 10 June 2026) | 2026-06-10 | read | T1 D3 | D37-060 |
| ITA-11 | 1260H removal: WuXi AppTec | removed delisting notice FR 2026-22840 | 2026-11-10 | read | T1 D3 | D37-061 |
| ITA-11 | 1260H removal: Novogene | removed delisting notice FR 2026-25537 | 2026-12-16 | read | T1 D3 | D37-062 |
| ITA-11 | 1260H removal: ChangXin Memory Technologies (CXMT) | removed delisting notice FR 2026-26493 | 2026-12-29 | read | T1 D3 | D37-063 |
| ITA-01 | TSMC revenue, November 2026 | 561.91 billion New Taiwan dollars (up 63.5% on a year, down 4.3% on October) | 2026-11 | read | T0 D3 | D37-064 |
| ITA-03 | Taiwan export orders, November 2026 | 130976 million US dollars (up 79.4% on a year) | 2026-11 | read | T0 D3 | D37-065 |
| ITA-02 | Korea exports, December 2026 | 141.3 billion US dollars (up 103.3% on a year) | 2026-12 | second-hand | T4 D1 | D37-066 |
| ITA-02 | Korea exports, calendar year 2026 | 1193.1 billion US dollars (up 68.2%) | 2026 | second-hand | T4 D1 | D37-067 |
| ITA-02 | Korea exports, 1 to 20 December 2026 | 78.86 billion US dollars (up 83.5% on a year) | 2026-12-01 to 2026-12-20 | second-hand | T4 D1 | D37-068 |
| RUL-12 | Federal Register public inspection list for 4 January 2027 | 47 documents (40 notices, 4 proposed rules and 3 rules, none a presidential document) | filed 2026-12-30 and 2026-12-31 | read | T1 D3 | D37-069 |
| LOG-09 | Newest CBP CSMS message found | CSMS # 70574932 message (Harmonized System Update 2628, 340 tariff records) | 2026-12-02 | read | T2 D3 | D37-070 |
| FIN-45 | Bank of Japan policy rate guideline after the 17 and 18 December 2026 meeting | around 1.5 percent (uncollateralized overnight call rate, 7-2 vote) | from 2026-12-21 | read | T1 D3 | D37-071 |
| FIN-45 | BoJ Summary of Opinions, December 2026 meeting: reasons to hold named by members | 2 of the opinions opinions arguing to keep the rate | 2026-12-18 (meeting) | read | T2 D3 | D37-072 |
| FIN-55 | Banks tightening standards for business loans to large and middle-market firms (net) | 1.7 percent of banks | October 2026 survey | read | T0 D3 | D37-073 |
| RET-05 | US import price index, all imports | 154.9 index (up 9.7% on a year) | 2026-11 | read | T0 D3 | D37-074 |
| FIN-24 | US household debt, total | 19.105 trillion dollars (up 334 billion in the quarter) | 2026 Q3 | read | T0 D2 | D37-075 |
| FIN-24 | Mortgage balances moving into serious delinquency (90 days or more), annualised | 1.60 percent of balances (1.28 a year earlier) | 2026 Q3 | read | T0 D2 | D37-076 |
| FOO-01 | US corn ending stocks, 2026/27 marketing year | 1858 million bushels (November 1,758, trade average 1,785) | 2026/27 | read | T2 D3 | D37-077 |
| FOO-01 | US soybean ending stocks, 2026/27 marketing year | 300 million bushels (unchanged) | 2026/27 | read | T2 D3 | D37-078 |
| FIN-43 | PBOC USD/CNY midpoint against the Reuters estimate | 6.6998 yuan per dollar (196 pips weaker than the estimate of 6.6802) | 2026-12-30 | second-hand | T3 D1 | D37-079 |
| FOO-11 | US beef plants with China customs registrations extended | 425 plants (five-year extension, plus 77 new registrations from 15 May 2026) | 2026-05 | second-hand | T4 D1 | D37-080 |
| ITA-07 | EU entities added to China's export control entity list | 14 entities | 2026-07-24 | second-hand | T4 D1 | D37-081 |
| LOG-01 | Strait of Hormuz ship transits a day, average of 1 to 27 December 2026 | 3.0 ships a day (all types) | 2026-12-01 to 2026-12-27 | computed | T0 D3 | D37-082 |
| LOG-01 | Strait of Hormuz tanker transits a day, average of 1 to 27 December 2026 | 0.8 tankers a day | 2026-12-01 to 2026-12-27 | computed | T0 D3 | D37-083 |
| LOG-01 | Strait of Hormuz ship transits a day, average of February 2026 | 78.2 ships a day (all types) | 2026-02 | computed | T0 D3 | D37-084 |
| LOG-01 | Bab el-Mandeb Strait ship transits a day, average of 1 to 27 December 2026 | 27.9 ships a day (all types) | 2026-12-01 to 2026-12-27 | computed | T0 D3 | D37-085 |
| LOG-01 | Suez Canal ship transits a day, average of 1 to 27 December 2026 | 44.1 ships a day (all types) | 2026-12-01 to 2026-12-27 | computed | T0 D3 | D37-086 |
| LOG-01 | Cape of Good Hope ship transits a day, average of 1 to 27 December 2026 | 70.0 ships a day (all types) | 2026-12-01 to 2026-12-27 | computed | T0 D3 | D37-087 |
| LOG-01 | Malacca Strait ship transits a day, average of 1 to 27 December 2026 | 218.4 ships a day (all types) | 2026-12-01 to 2026-12-27 | computed | T0 D3 | D37-088 |
| LOG-01 | Taiwan Strait ship transits a day, average of 1 to 27 December 2026 | 218.7 ships a day (all types) | 2026-12-01 to 2026-12-27 | computed | T0 D3 | D37-089 |
| LOG-01 | Bohai Strait ship transits a day, average of 1 to 27 December 2026 | 149.4 ships a day (all types) | 2026-12-01 to 2026-12-27 | computed | T0 D3 | D37-090 |
| LOG-01 | Panama Canal ship transits a day, average of 1 to 27 December 2026 | 28.3 ships a day (all types) | 2026-12-01 to 2026-12-27 | computed | T0 D3 | D37-091 |
| FIN-43 | USD/CNY central parity rate (the PBoC's daily fixing), 30 December 2026 | 6.6998 yuan per dollar | 2026-12-30 | read | T3 D3 | D37-092 |
| FIN-43 | USD/CNY central parity rate (the PBoC's daily fixing), 31 December 2026 | 6.6988 yuan per dollar | 2026-12-31 | read | T3 D3 | D37-093 |
| FIN-43 | Change in the USD/CNY central parity rate over 2026 | -4.69 percent (yuan per dollar, 7.0288 on 2025-12-31 to 6.6988 on 2026-12-31) | 2026 | computed | T3 D3 | D37-094 |
| LOG-03 | JMIC threat level for the Strait of Hormuz | severe threat level (JMIC scale: low, moderate, substantial, severe, critical) | 2026-12-31 | read | T2 D3 | D37-095 |
| LOG-03 | JMIC threat level for Bab el-Mandeb and the southern Red Sea | substantial threat level (JMIC scale: low, moderate, substantial, severe, critical) | 2026-12-31 | read | T2 D3 | D37-096 |
| LOG-03 | Vessels struck in the Strait of Hormuz since 1 December 2026 | 22 vessels | 2026-12-01 to 2026-12-31 | read | T2 D3 | D37-097 |
| LOG-03 | US-facilitated transits of the Strait of Hormuz, 27 to 30 December 2026 | 157 transits (about 39 a day) | 2026-12-27 to 2026-12-30 | read | T0 D2 | D37-098 |
| LOG-03 | Strait of Hormuz historical average transits, JMIC's 2025 baseline | 138 vessels a day (about) | 2025 | read | T0 D2 | D37-099 |
| LOG-03 | US-facilitated Hormuz transits against JMIC's 2025 baseline, 27 to 30 December 2026 | -71.6 percent (157 over 4 days is 39.25 a day, against about 138) | 2026-12-27 to 2026-12-30 | computed | T0 D2 | D37-100 |
| LOG-03 | Non-facilitated cargo vessels above 1,000 deadweight tons through the Strait of Hormuz, 24 to 30 December 2026 | 0 transits on each of the 7 days | 2026-12-24 to 2026-12-30 | read | T0 D2 | D37-101 |
| LOG-03 | Commercial vessels at anchor east of the Strait of Hormuz (Fujairah, Khor Fakkan, Sohar and Musandam), 31 December 2026 | 184 vessels (about) | 2026-12-31 | read | T0 D2 | D37-102 |
| LOG-03 | Bab el-Mandeb vessel transits, 27 to 30 December 2026 | 97 transits (about 24 a day, cargo-carrying vessels above 1,000 deadweight tons) | 2026-12-27 to 2026-12-30 | read | T0 D2 | D37-103 |
| LOG-03 | Commercial vessels redirected by the US naval blockade, CENTCOM figures of 22 December 2026 as given by JMIC | 175 vessels | 2026-12-22 | read | T2 D2 | D37-104 |
| ENE-08 | OPEC crude oil production, secondary sources | 27.663 million barrels a day (up 0.447 on October) | 2026-11 | read | T0 D3 | D37-105 |
| ENE-08 | Saudi Arabia crude oil production, secondary sources | 9.502 million barrels a day (up 0.308 on October) | 2026-11 | read | T0 D3 | D37-106 |
| ENE-08 | Iran crude oil production, secondary sources | 1.869 million barrels a day (down 0.038 on October) | 2026-11 | read | T0 D3 | D37-107 |
| ENE-08 | Iraq crude oil production, secondary sources | 4.638 million barrels a day (up 0.090 on October) | 2026-11 | read | T0 D3 | D37-108 |
| ENE-08 | Kuwait crude oil production, secondary sources | 2.061 million barrels a day (up 0.062 on October) | 2026-11 | read | T0 D3 | D37-109 |
| ENE-08 | UAE crude oil production, secondary sources | 4.029 million barrels a day (up 0.021 on October) | 2026-11 | read | T0 D3 | D37-110 |
| ENE-08 | DoC crude oil production (OPEC and its ten partners), secondary sources | 41.450 million barrels a day (up 0.115 on October) | 2026-11 | read | T0 D3 | D37-111 |
| ENE-08 | Demand for DoC crude in 2027, OPEC's forecast | 43.9 million barrels a day (up 1.8 on 2026) | 2027 | read | T2 D3 | D37-112 |
| ENE-19 | Aramco Arab Light official selling price to Asia, January 2027 loadings | -8.00 dollars a barrel against the Oman/Dubai average | 2027-01 | second-hand | T3 D1 | D37-113 |
| ENE-19 | Aramco Arab Light official selling price to Asia, December 2026 loadings | -7.00 dollars a barrel against the Oman/Dubai average | 2026-12 | second-hand | T3 D1 | D37-114 |
| ITA-01 | Hon Hai (2317) consolidated revenue, November 2026 | 1260.80 billion New Taiwan dollars (up 49.33% on a year, down 3.41% on October) | 2026-11 | read | T0 D3 | D37-115 |
| ITA-01 | Quanta (2382) consolidated revenue, November 2026 | 370.24 billion New Taiwan dollars (up 91.88% on a year, up 4.81% on October) | 2026-11 | read | T0 D3 | D37-116 |
| ITA-01 | Wistron (3231) consolidated revenue, November 2026 | 560.87 billion New Taiwan dollars (up 99.86% on a year, up 39.30% on October) | 2026-11 | read | T0 D3 | D37-117 |
| ITA-01 | Wiwynn (6669) consolidated revenue, November 2026 | 171.57 billion New Taiwan dollars (up 77.08% on a year, up 3.89% on October) | 2026-11 | read | T0 D3 | D37-118 |
| ITA-01 | MediaTek (2454) consolidated revenue, November 2026 | 71.51 billion New Taiwan dollars (up 52.47% on a year, up 29.94% on October) | 2026-11 | read | T0 D3 | D37-119 |
| ITA-01 | ASE Technology (3711) consolidated revenue, November 2026 | 95.03 billion New Taiwan dollars (up 61.56% on a year, up 7.23% on October) | 2026-11 | read | T0 D3 | D37-120 |
| ITA-01 | TSMC (2330) consolidated revenue, November 2026, as filed on MOPS | 561.91 billion New Taiwan dollars (up 63.52% on a year, down 4.25% on October) | 2026-11 | read | T0 D3 | D37-121 |
| ITA-01 | Combined November 2026 revenue of the six firms on the browse list (Hon Hai, Quanta, Wistron, Wiwynn, MediaTek, ASE) | 2530.01 billion New Taiwan dollars (up 66.4% on a year) | 2026-11 | computed | T0 D3 | D37-122 |
| FOO-11 | US beef plant registrations in China's register of overseas food makers, state valid | 702 registrations (category 0101 beef products, country USA) | as searched 2027-01-02 | read | T1 D3 | D37-123 |
| FOO-11 | US beef plant registrations with imports suspended (暂停进口) | 41 registrations | as searched 2027-01-02 | read | T1 D3 | D37-124 |
| FOO-11 | Earliest expiry date among valid US beef plant registrations | 2027-01-10 date (2 registrations) | as searched 2027-01-02 | computed | T1 D3 | D37-125 |
| FOO-11 | US beef plant registrations dated 15 May 2026 | 77 registrations (all valid, expiring 2031-05-15) | 2026-05-15 | computed | T1 D3 | D37-126 |

## Latest reading per instrument

| instrument | value | kind | venue | as of | status | id |
|---|---|---|---|---|---|---|
| Asian spot LNG (Northeast Asia) | 27 USD/MMBtu | assessment | Reuters industry survey | 2026-12-04 | conflicting | P24-023 |
| Bank Negara international reserves | 132.0 USD billion | fix | BNM Open Data, balance sheet dashboard | 2026-12-15 | single | S9-002 |
| Bank reserve balances at the Fed | 2919.5 USD billion | fix | Federal Reserve H.4.1 | 2026-12-16 | single | P28-016 |
| Bill share of marketable debt held by the public | 23.4 percent | fix | Treasury Monthly Statement of the Public Debt table 1 | 2026-11-30 | single | P28-035 |
| Brent crude | 91.98 USD per barrel | close | ICE Futures Europe | 2026-11-20 | confirmed | P20-005 |
| Brent futures | 90.56 USD/bbl | intraday | ICE Futures Europe | 2026-12-23 | single | P24-054 |
| Brent monthly average in ringgit | 390.0 MYR/bbl | monthly_avg | DOSM (source series not named) | 2026-11 | single | P24-022 |
| Brent spot (Europe Brent FOB) | 83.33 USD/bbl | assessment | EIA spot price via FRED | 2026-12-15 | single | P24-038 |
| Brent spot monthly average | 95.66 USD/bbl | monthly_avg | EIA spot price via FRED | 2026-11 | single | P24-021 |
| China customs imports of crude oil (HS 2709) from Malaysia (partner code 122), November 2026, value | 255617191 USD | monthly_avg | China General Administration of Customs, statistics query platform | 2026-11-30 | confirmed | S9-014 |
| China customs imports of crude oil (HS 27090000) from Malaysia (partner code 122), November 2026, quantity | 0.3044 million tonnes | monthly_avg | China General Administration of Customs, statistics query platform | 2026-11-30 | confirmed | S9-015 |
| CoreWeave (CRWV), share price | 53.82 USD per share | close | Nasdaq (Stooq quote page) | 2026-12-30 | single | S33-003 |
| Data-centre power tariff Indonesia | 60 USD per MWh | assessment | Wood Mackenzie assessment | 2025 | single | P25-024 |
| Data-centre power tariff Malaysia | 133 USD per MWh | assessment | Wood Mackenzie assessment | 2025 | single | P25-022 |
| Data-centre power tariff Philippines | 154 USD per MWh | assessment | Wood Mackenzie assessment | 2025 | single | P25-027 |
| Data-centre power tariff Singapore | 178 USD per MWh | assessment | Wood Mackenzie assessment | 2025 | single | P25-023 |
| Data-centre power tariff Thailand | 108 USD per MWh | assessment | Wood Mackenzie assessment | 2025 | single | P25-025 |
| Data-centre power tariff Vietnam | 74 USD per MWh | assessment | Wood Mackenzie assessment | 2025 | single | P25-026 |
| Diesel market price (average) | 4.88 MYR per litre | retail_avg | Fuel retail Malaysia | 2026-11 | single | P27-171 |
| Diesel subsidised price (BUDI Diesel) | 2.10 MYR per litre | retail_avg | Fuel retail Malaysia | 2026-11 | confirmed | P27-170 |
| Dollar stablecoin supply (all) | 278.2 USD billion | fix | DefiLlama stablecoins | 2026-12-24 | confirmed | P28-106 |
| Dollar stablecoin supply (all) 2025 high | 305.2 USD billion | fix | DefiLlama stablecoins | 2025-12-21 | single | P28-105 |
| Dollar stablecoin supply (all) 2026 high | 312.3 USD billion | fix | DefiLlama stablecoins | 2026-05-17 | single | P28-104 |
| Dubai crude | 83.87 USD/bbl | assessment | OilMonster index (assessment source not named) | 2026-12-18 | single | P24-045 |
| EPF average savings age 25 to 29 | 16505 MYR | monthly_avg | EPF member data | 2023-12-31 | single | P27-158 |
| EPF median savings age 25 to 29 | 9642 MYR | monthly_avg | EPF member data | 2023-12-31 | single | P27-121 |
| EPF median savings age 30 to 34 | 15572 MYR | monthly_avg | EPF member data | 2023-12-31 | single | P27-123 |
| EPF median savings age under 25 | 3372 MYR | monthly_avg | EPF member data | 2023-12-31 | single | P27-122 |
| Effective federal funds rate | 4.14 percent | fix | Federal Reserve Bank of New York | 2026-12-22 | single | P28-023 |
| Fed Treasury bills held outright | 602.5 USD billion | fix | Federal Reserve H.4.1 | 2026-12-23 | single | S34-005 |
| Fed gross Treasury bill purchases in 2026 | 372.3 USD billion | fix | New York Fed operation results | 2026-12-21 | single | P28-018 |
| Fed overnight reverse repo (domestic ON RRP) | 0.262 USD billion | fix | Federal Reserve Bank of New York via FRED RRPONTSYD | 2026-12-22 | confirmed | P28-014 |
| Fed reverse repo with foreign official accounts | 330.7 USD billion | fix | Federal Reserve H.4.1 | 2026-12-16 | single | P28-015 |
| Fed total assets | 6758063 USD million | fix | Federal Reserve H.4.1 | 2026-12-23 | single | S34-004 |
| Gold LBMA PM price | 3581.75 USD per troy ounce | fix | LBMA | 2026-12-23 | confirmed | S9-011 |
| Gold futures | 3639.30 USD per troy ounce | intraday | COMEX | 2026-12-21 | single | P26-002 |
| Gold spot | 3625.57 USD per troy ounce | intraday | OTC spot | 2026-12-21 | single | P26-001 |
| Hawaii average residential electricity price, October 2026 (preliminary) | 49.68 US cents per kWh | retail_avg | EIA Electric Power Monthly, Table 5.6.A | 2026-10-31 | single | S30-006 |
| Henry Hub natural gas spot | 3.29 USD/MMBtu | assessment | EIA spot price via FRED | 2026-12-15 | single | P24-039 |
| ICE BofA MOVE index | 84.3 index points | close | Yahoo Finance | 2026-12-23 | single | P26-013 |
| Interest on reserve balances (IORB) | 4.15 percent | fix | Federal Reserve Board | 2026-12-22 | confirmed | P28-022 |
| JKM LNG | 20.7 to 20.9 USD/MMBtu | assessment | JOGMEC summary of JKM | 2026-12-18 | single | P24-046 |
| Kalshi Fed hikes 25bp at the January 2027 meeting | 0.87 probability YES | intraday | Kalshi | 2026-12-23 | single | P24-082 |
| Kalshi Fed hikes more than 25bp at the January 2027 meeting | 0.02 probability YES | intraday | Kalshi | 2026-12-23 | single | P24-083 |
| Kalshi Fed maintains rate at the January 2027 meeting | 0.13 probability YES | intraday | Kalshi | 2026-12-23 | single | P24-086 |
| Kalshi Hormuz 7-day average above 60 before 2027-07-01 | 0.155 probability YES | intraday | Kalshi | 2026-12-23 | single | P26-005 |
| Kalshi Hormuz 7-day average above 60 before 2028-01-01 | 0.295 probability YES | intraday | Kalshi | 2026-12-23 | single | P26-004 |
| Kalshi government shutdown in 2027 | 0.57 probability YES | intraday | Kalshi | 2026-12-23 | single | P28-044 |
| Kalshi: US defaults before 2029 | 11 percent chance | assessment | Kalshi KXDEFAULT | 2026-12-24 | single | S9-007 |
| Kalshi: debt limit raised by law before 1 July 2027 | 35 percent chance | assessment | Kalshi KXDEBTLIMITINCREASE | 2026-12-24 | single | S9-006 |
| Malaysia spot power price 2024 | 43 USD per MWh | assessment | Wood Mackenzie assessment | 2024 | single | P25-028 |
| Malaysia weighted average lifting price (crude and condensate) | 102.70 USD/bbl | assessment | DOSM petroleum statistics | 2026-Q3 | single | P27-009 |
| Marketable Treasury bills outstanding | 7608.6 USD billion | fix | Treasury Monthly Statement of the Public Debt table 1 | 2026-11-30 | single | P28-034 |
| Median monthly salary and wage age 20 to 24 | 1931 MYR per month | monthly_avg | DOSM Salaries and Wages Survey | 2025 | single | P27-128 |
| Median monthly salary and wage age 25 to 29 | 2285 MYR per month | monthly_avg | DOSM Salaries and Wages Survey | 2025 | single | P27-126 |
| Median monthly salary and wage age 30 to 34 | 2884 MYR per month | monthly_avg | DOSM Salaries and Wages Survey | 2025 | single | P27-154 |
| Median monthly salary and wage age all ages | 2793 MYR per month | monthly_avg | DOSM Salaries and Wages Survey | 2024 | single | P27-157 |
| Median monthly salary and wage all ages | 2940 MYR per month | monthly_avg | DOSM Salaries and Wages Survey | 2025 | confirmed | P27-129 |
| ON RRP offering rate | 4.00 percent | fix | Federal Reserve FOMC directive | 2026-12-22 | confirmed | P28-024 |
| Polymarket China invades Taiwan by 2027-06-30 | 0.043 probability YES | intraday | Polymarket | 2026-12-23 | single | P26-011 |
| Polymarket CoreWeave default before 2028 | 0.195 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-011 |
| Polymarket Fed decision in January 2027 25bp increase | 0.875 probability YES | intraday | Polymarket | 2026-12-23 | confirmed | P24-084 |
| Polymarket Fed decision in January 2027 50bp or more increase | 0.0095 probability YES | intraday | Polymarket | 2026-12-23 | single | P24-085 |
| Polymarket Fed decision in January 2027 no change | 0.115 probability YES | intraday | Polymarket | 2026-12-23 | confirmed | P24-087 |
| Polymarket Hormuz traffic returns to normal by 2027-03-31 | 0.07 probability YES | intraday | Polymarket | 2026-12-23 | single | P24-079 |
| Polymarket Hormuz traffic returns to normal by 2027-06-30 | 0.155 probability YES | intraday | Polymarket | 2026-12-23 | single | P26-007 |
| Polymarket Hormuz traffic returns to normal by 2027-12-31 | 0.285 probability YES | intraday | Polymarket | 2026-12-23 | single | P26-006 |
| Polymarket Lambda default before 2028 | 0.195 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-012 |
| Polymarket Lisa Cook out as Fed governor by 2027-06-30 | 0.165 probability YES | intraday | Polymarket | 2026-12-23 | single | P26-008 |
| Polymarket NVIDIA Q4 FY2027 Data Center revenue above 119B | 0.956 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-004 |
| Polymarket NVIDIA Q4 FY2027 Data Center revenue above 121B | 0.865 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-002 |
| Polymarket NVIDIA Q4 FY2027 Data Center revenue above 123B | 0.755 probability YES | intraday | Polymarket | 2026-12-23 | confirmed | P25-033 |
| Polymarket NVIDIA Q4 FY2027 Data Center revenue above 125B | 0.595 probability YES | intraday | Polymarket | 2026-12-23 | confirmed | P25-032 |
| Polymarket NVIDIA Q4 FY2027 Data Center revenue above 127B | 0.455 probability YES | intraday | Polymarket | 2026-12-23 | confirmed | P25-034 |
| Polymarket NVIDIA largest company by market cap on 31 Dec 2026 | 0.0075 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-010 |
| Polymarket Nscale default before 2028 | 0.285 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-014 |
| Polymarket OpenAI Broadcom chip serves a public model before 2028 | 0.805 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-009 |
| Polymarket OpenAI default before 2028 | 0.085 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-013 |
| Polymarket Russia x Ukraine ceasefire by 2026-12-31 | 0.042 probability YES | intraday | Polymarket | 2026-12-23 | single | P24-075 |
| Polymarket Russia x Ukraine ceasefire by 2027-03-31 | 0.155 probability YES | intraday | Polymarket | 2026-12-23 | single | P24-076 |
| Polymarket Turkey rejoins F-35 program by 2027-06-30 | 0.36 probability YES | intraday | Polymarket | 2026-12-23 | single | P24-080 |
| Polymarket US announces end of Iranian blockade by 2026-12-31 | 0.017 probability YES | intraday | Polymarket | 2026-12-23 | single | P24-078 |
| Polymarket US lifts CAATSA sanctions on Turkey by 2026-12-31 | 0.055 probability YES | intraday | Polymarket | 2026-12-23 | single | P24-081 |
| Polymarket US recession by end of 2027 | 0.305 probability YES | intraday | Polymarket | 2026-12-23 | single | P26-010 |
| Polymarket US-China-Russia nuclear deal by 2027-06-30 | 0.1065 probability YES | intraday | Polymarket | 2026-12-23 | single | P24-077 |
| Polymarket Warsh out as Fed chair by 2027-06-30 | 0.065 probability YES | intraday | Polymarket | 2026-12-23 | single | P26-009 |
| Polymarket government shutdown by 20 Mar 2027 | 0.315 probability YES | intraday | Polymarket | 2026-12-23 | single | P28-046 |
| Polymarket government shutdown by 31 Dec 2027 | 0.535 probability YES | intraday | Polymarket | 2026-12-23 | confirmed | P28-045 |
| Polymarket open-source model ranked first on Arena by 30 Jun 2027 | 0.07 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-006 |
| Polymarket open-source model ranked first on Arena by 31 Dec 2027 | 0.185 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-007 |
| Polymarket open-source model ranked first on Arena by 31 Mar 2027 | 0.05 probability YES | intraday | Polymarket | 2026-12-23 | single | P25-008 |
| RBOB gasoline futures | 2.5033 USD/gal | settle | NYMEX (CME Group) | 2026-12-22 | single | P24-053 |
| RON95 market price (unsubsidised average) | 3.94 MYR per litre | retail_avg | Fuel retail Malaysia | 2026-11 | single | P27-169 |
| RON95 subsidised pump price (BUDI95) | 1.99 MYR per litre | retail_avg | Fuel retail Malaysia | 2026-11 | confirmed | P27-168 |
| Regulated gas price for power (Tier 1) | 34.14 MYR/MMBtu | assessment | Energy Commission (Suruhanjaya Tenaga) tariff adjustment | 2025-H1 | single | P27-012 |
| Room under the debt limit | 437.7 USD billion | fix | Treasury Daily Treasury Statement table IIIC | 2026-12-21 | single | P28-003 |
| SOFR | 4.17 percent | fix | Federal Reserve Bank of New York | 2026-12-22 | confirmed | P28-021 |
| SOFR minus IORB | 13 basis points | fix | New York Fed and Fed Board | 2026-11-30 | single | P28-026 |
| SWIFT yuan share of global payments by value, August 2026 | 3.26 percent | monthly_avg | SWIFT Global Currency Tracker, September 2026 edition | 2026-08-31 | single | S9-008 |
| Standing repo facility rate | 4.25 percent | fix | Federal Reserve FOMC directive | 2026-12-22 | single | P28-025 |
| Standing repo facility use | 22.354 USD billion | fix | Federal Reserve Bank of New York via FRED RPONTSYD | 2026-12-01 | single | P28-103 |
| Strategy Inc. (MSTR), share price | 62.42 USD per share | close | Nasdaq (Stooq quote page) | 2026-12-30 | single | S33-001 |
| Swift share of payments outside the euro area, Chinese yuan, October 2026 | 2.08 percent | monthly_avg | Swift Global Currency Tracker (November 2026 edition) | 2026-10-31 | single | S30-004 |
| Swift share of payments outside the euro area, US dollar, October 2026 | 60.64 percent | monthly_avg | Swift Global Currency Tracker (November 2026 edition) | 2026-10-31 | single | S30-003 |
| Swift share of world payments by value, Chinese yuan, October 2026 | 2.95 percent | monthly_avg | Swift Global Currency Tracker (November 2026 edition) | 2026-10-31 | single | S30-002 |
| Swift share of world payments by value, US dollar, October 2026 | 51.30 percent | monthly_avg | Swift Global Currency Tracker (November 2026 edition) | 2026-10-31 | single | S30-001 |
| TNB shares | 14.56 MYR per share | close | Bursa Malaysia | 2026-07-21 | single | P27-015 |
| TNB shares (off-market) | 12.46 MYR per share | close | Bursa Malaysia off-market (Bloomberg data) | 2025-12-04 | single | P27-016 |
| TTF natural gas | 22.5 USD/MMBtu | assessment | JOGMEC summary of TTF | 2026-12-18 | single | P24-047 |
| Tether US Treasury bills direct and indirect | 132.4 USD billion | assessment | Tether Q3 2026 attestation (BDO) | 2026-09-30 | single | P28-042 |
| Tether tokens issued | 183.47 USD billion | assessment | Tether Q3 2026 attestation (BDO) | 2026-09-30 | single | P28-041 |
| Tokenized US Treasury funds | 15.31 USD billion | fix | rwa.xyz | 2026-12-23 | single | P28-043 |
| Total public debt outstanding | 40899.0 USD billion | fix | Treasury Debt to the Penny | 2026-12-29 | single | S34-003 |
| Treasury 1 month minus 3 month par yield | 68 basis points | close | US Treasury via FRED DGS1MO and DGS3MO | 2023-05-26 | single | P28-033 |
| Treasury General Account | 924.4 USD billion | fix | Federal Reserve H.4.1 | 2026-12-16 | single | P28-011 |
| Treasury General Account closing balance | 916.2 USD billion | fix | Treasury Daily Treasury Statement | 2026-12-21 | single | P28-009 |
| Treasury par yield 1 month | 4.35 percent | close | US Treasury daily par yield curve | 2026-12-23 | confirmed | P28-111 |
| Treasury par yield 1 month minus 3 months | 22 basis points | close | US Treasury daily par yield curve | 2025-09-05 | single | P28-109 |
| Treasury par yield 10 years | 5.02 percent | close | US Treasury daily par yield curve | 2026-12-22 | single | P28-032 |
| Treasury par yield 3 months | 4.45 percent | close | US Treasury daily par yield curve | 2026-12-22 | single | P28-030 |
| Treasury par yield 6 months | 4.65 percent | close | US Treasury daily par yield curve | 2026-12-22 | single | P28-031 |
| US average residential electricity price, October 2026 (preliminary) | 18.64 US cents per kWh | retail_avg | EIA Electric Power Monthly, Table 5.6.A | 2026-10-31 | single | S30-005 |
| US debt subject to limit | 40666251 USD million | fix | Treasury Daily Treasury Statement table IIIC | 2026-12-21 | single | P28-002 |
| US on-highway diesel retail | 4.786 USD/gal | retail_avg | EIA Gasoline and Diesel Fuel Update | 2026-12-21 | single | P24-064 |
| US regular gasoline retail | 3.324 USD/gal | retail_avg | EIA Gasoline and Diesel Fuel Update | 2026-12-21 | single | P24-063 |
| US statutory debt limit | 41103996 USD million | fix | Treasury Daily Treasury Statement table IIIC | 2026-12-21 | confirmed | P28-001 |
| USD/BRL | 5.7925 BRL per USD | fix | Federal Reserve H.10 via FRED | 2026-12-15 | single | P24-074 |
| USD/JPY | 161.90 JPY per USD | close | Yahoo Finance | 2026-12-23 | single | P26-012 |
| USD/MYR | 4.1845 MYR per USD | close | Bernama interbank quote | 2026-12-21 | confirmed | P24-073 |
| USDC supply | 69.0 USD billion | fix | DefiLlama stablecoins | 2026-12-23 | single | P28-038 |
| USDT lowest daily price in 90 days | 0.99819 USD | close | CoinGecko aggregate | 2026-10-30 | single | P28-040 |
| USDT price | 0.99897 USD | close | CoinGecko aggregate | 2026-12-23 | single | P28-039 |
| USDT supply | 169.7 USD billion | fix | DefiLlama stablecoins | 2026-12-23 | single | P28-037 |
| Utah average residential electricity price, October 2026 (preliminary) | 12.78 US cents per kWh | retail_avg | EIA Electric Power Monthly, Table 5.6.A | 2026-10-31 | single | S30-007 |
| VanEck BDC Income ETF (BIZD), share price | 11.68 USD per share | close | NYSE Arca (Stooq quote page) | 2026-12-30 | single | S33-002 |
| WTI crude | 83.21 USD per barrel | close | NYMEX | 2026-11-20 | confirmed | P20-006 |
| WTI futures | 81.48 USD/bbl | intraday | NYMEX (CME Group) | 2026-12-23 | single | P24-055 |
| WTI spot (Cushing) | 79.19 USD/bbl | assessment | EIA spot price via FRED | 2026-12-14 | single | P24-034 |
