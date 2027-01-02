# Round 37: the first data sweep of the audit's gaps (REQ-039)

Written 2027-01-02 by the Desk. The data audit of 2 January 2027 (engine/DATA_AUDIT_2027-01-02.md) listed the official datasets the Desk had never read from the record, in nine clusters. The owner asked the Desk to go ahead with the search for that data (REQ-039). This round read clusters A to D first, then the parts of E, F, G and I that this machine can reach, plus the new Tier 1 datasets of the audit's section 12. Light tier: main loop only, no new predictions, no Desk cards. General education, not advice.

## What the round did

1. Tested the 17 hosts the owner allowed on 2 January and 18 new targets from this machine (the reach map, vault/reach.json).
2. Read 53 records: 31 straight from the publishers' own APIs and files (CFTC, OFR, Japan's Ministry of Finance, EIA, the Federal Register and govinfo, the Bank of Japan, FRED, DTCC) and 22 through a web reader (central banks, ministries, company releases and, where nothing else could be reached, news reports). Each is kept whole in round37/records with a checksum.
3. Wrote 81 readings into a new table, vault/data/readings.csv, one row per number, each naming its dataset, its record file and the cell or words it came from (D-37-01). The Vault now holds a node for each of the 220 catalog datasets, linked to its readings.
4. Recomputed every number from its record a second time (VERIFY_R37.md, 30 checks) and attacked the round from 11 points of view (REDTEAM_R37.md, 23 findings).
5. Scored one old prediction whose record is now out (P5-42, No) and re-checked the 40 older decisions that the new browser fallback rule had flagged (all hold).

## What the records show (selected, each with its date)

Positioning (track A, all from the CFTC, the OFR and Japan's Ministry of Finance):
- In the CFTC report for 28 December 2026, leveraged funds were net short Treasury futures worth 893.3 billion dollars of bonds across six contracts, against 774.3 billion at the end of September. Asset managers were net long 1,201.3 billion. In 10-year note futures alone, leveraged funds were the most short in the last 156 reports.
- The same report shows leveraged funds net short the euro (the most in 156 reports), the yen (40,599 contracts, from 644 three weeks earlier) and E-mini S&P 500 futures (435,924 contracts, from 228,878).
- Managed money was about flat in WTI crude (853 contracts short, from 79,592 long at the end of September) and net short corn (249,304 contracts, from 381,220 long). Oil producers and merchants were near their most long in 156 reports.
- SOFR was 4.20% on 30 December 2026, a year-end date, against 3.71% a year earlier. Hedge funds filing Form PF had 3.246 trillion dollars of repo borrowing in 2026 Q3.
- Japanese residents sold, net, 5.8 trillion yen of foreign long-term bonds from 1 January to 19 December 2026, after buying 12.1 trillion in 2025. In the 12 weeks from 27 September, foreign investors bought 9.5 trillion yen of Japanese long-term bonds, against 3.7 trillion in the same weeks of 2025.
- Taiwan's central bank sold, net, 12.6 billion US dollars in 2026 Q1 and 4.4 billion in Q2 (its own table, updated 31 December 2026).

Footprints, energy and chips (tracks B to D):
- The State Department published 8 Foreign Terrorist Organization designation notices in the Federal Register in 2026, the last on 21 December.
- The US travel advisory for Cuba was set at Level 3 on 28 December 2026.
- The IAEA's report of 13 November 2026 estimates 440.9 kilograms of uranium enriched up to 60% in Iran (as of 13 June 2025) and says the agency lost continuity of knowledge more than a year ago.
- The US Strategic Petroleum Reserve held 255.7 million barrels in the week to 25 December 2026, 17.7 million less than five weeks earlier. The weekly table does not say why.
- US Lower 48 electricity demand was 4,411.5 terawatt hours in 2026, 2.6% more than in 2025 (EIA-930).
- The Defense Department removed WuXi AppTec, Novogene and CXMT from its 1260H list of Chinese military companies between November and December 2026. Each notice says the removal complies with a court order or decision, and each is "without prejudice to relisting".
- TSMC's November 2026 revenue was 561.91 billion NT dollars, 63.5% more than a year earlier. Taiwan's export orders were 130.98 billion US dollars in November, up 79.4%.

Rules, calendars and households (track E):
- The Bank of Japan raised its policy rate to around 1.5% on 18 December 2026 by 7 votes to 2. Two opinions in its summary argued to wait, one of them citing "concerns over the risk of stagnation in AI infrastructure investment in the United States following the midterm elections". The summary does not say who wrote which opinion.
- US import prices were 9.7% higher in November 2026 than a year earlier (BLS through FRED). Prices of imports from China were 4.9% higher.
- Money owed by US households was 19.105 trillion dollars in 2026 Q3. Mortgage balances moving into serious delinquency rose to 1.60% a year, from 1.28% a year earlier.
- USDA raised its estimate of US corn ending stocks for 2026/27 to 1,858 million bushels, from 1,758.

Second-hand, waiting for their records (T4, plausible): Korea's 2026 exports of 1,193.1 billion dollars (up 68.2%), OPEC's November output, the Hormuz threat level "severe", the PLA count of 29 December, a Chinese sea warning for the Bohai Strait, the yuan's midpoint of 6.6998 on 30 December, China's beef plant registrations and MOFCOM's export control list. Aramco's January 2027 selling price to Asia is a lead only.

## How to read the positioning numbers

- Net position: contracts bought (long) minus contracts sold (short). A minus sign means net short.
- Managed money and leveraged funds: hedge funds and other trading firms, in the CFTC's two reports. Asset managers: pension funds, insurers and mutual funds.
- Face value: the amount of bonds the contracts stand for (100,000 dollars a contract for most Treasury futures, 200,000 for the 2-year note).
- Rank 7 of 100: where the latest reading sits among the last 156 weekly reports. 0 is the most short and 100 the most long.
- A record short in Treasury futures does not by itself mean a bet on falling bond prices. A fund can buy a Treasury bond with a repo loan and sell the matching future, to earn the small gap between the two prices (the basis trade). The OFR's data read in the same round show hedge funds with 3.246 trillion dollars of repo borrowing, 2.345 trillion of long Treasury exposure and 1.477 trillion short in 2026 Q3. The records do not show which trades a fund holds, so the Desk reports the positions and both readings, not an intent.
- Repo: a loan against bonds, usually overnight. DVP and tri-party are two ways to settle it, and sponsored repo is repo that a bank clears through FICC for a client. SOFR is the average rate on overnight repo backed by Treasuries.
- RKAB: Indonesia's yearly mining work plan and budget, which sets how much ore companies may mine. An official selling price is the monthly price Saudi Aramco sets for its crude, as a premium or discount to a benchmark.

## What could not be read, and why

- Refused by the site: MOPS, Taiwan's filing system (a security refusal page), www.opec.org (HTTP 403) and a bot check on www.cftc.gov (the CFTC's data API was used). These go to the owner's browser as browse list pass 5 (BLK-055 to BLK-057).
- Needs a free key: the EIA API and the Census trade API. A key would be the owner's own sign-up (D-37-03). The EIA data used here came from EIA's own pages.
- Not on this machine's allowed list: the Federal Reserve Board (the loan survey came through FRED), IMF PortWatch's data (hosted on arcgis.com), Taiwan's central bank and defense ministry, Korea's trade ministry and customs service, China's trade register and fixing page, UKMTO, and the Census Bureau's business survey.
- Stale copies rejected: the DSCA arms sales list (newest item January 2026) and the FAA's Venezuela notice (expired February 2026).

## Where everything is

- vault/data/readings.csv: the 81 readings. vault/INDEX.md lists them.
- round37/lanes: five claim tables (R37A positioning 39 rows, R37B footprints 10, R37C chokepoints and energy 10, R37D AI and chips 9, R37E rules, calendars, households and China's quiet levers 13).
- round37/records and INDEX.json: 53 records with checksums. tools/sweep_compute.py recomputes every derived number.
- VERIFY_R37.md, REDTEAM_R37.md, decisions D-37-01 to D-37-04, and 40 re-check lines in vault/rechecks.jsonl.

## Next sweep

- Read the records behind the 15 second-hand readings once their hosts open or in the owner's browser.
- Dates that matter next: the EIA weekly report on 6 January 2027, the CFTC reports each week, China's customs data for December in mid-January (P32-01, P32-02, P32-13), the Bank of Japan on 22 January (P33-02), and the Ministry of Finance's intervention release at the end of January (P5-41).
