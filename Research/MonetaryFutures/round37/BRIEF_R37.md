# Round 37: the first data sweep of the audit's gaps (REQ-039)

Written 2027-01-02 by the Desk. The data audit of 2 January 2027 (engine/DATA_AUDIT_2027-01-02.md) listed the official datasets the Desk had never read from the record, in nine clusters. The owner asked the Desk to go ahead with the search for that data (REQ-039). This round read clusters A to D first, then the parts of E, F, G and I that this machine can reach, plus the new Tier 1 datasets of the audit's section 12. Light tier: main loop only, no new predictions, no Desk cards. General education, not advice.

## What the round did

1. Tested the 17 hosts the owner allowed on 2 January and 18 new targets from this machine (the reach map, vault/reach.json).
2. Read 53 records: 31 straight from the publishers' own APIs and files (CFTC, OFR, Japan's Ministry of Finance, EIA, the Federal Register and govinfo, the Bank of Japan, FRED, DTCC) and 22 through a web reader (central banks, ministries, company releases and, where nothing else could be reached, news reports). Each is kept whole in round37/records with a checksum.
3. Wrote 81 readings into a new table, vault/data/readings.csv, one row per number, each naming its dataset, its record file and the cell or words it came from (D-37-01). The Vault now holds a node for each of the 220 catalog datasets, linked to its readings.
4. Recomputed every number from its record a second time (VERIFY_R37.md, 30 checks) and attacked the round from 11 points of view (REDTEAM_R37.md, 23 findings).
5. Scored one old prediction whose record is now out (P5-42, No) and re-checked the 40 older decisions that the new browser fallback rule had flagged (all hold).
6. Second pass, the same day: tested the seven hosts the owner then allowed and read four records from them (13 more readings, section below).
7. Browse pass, the same day: read the five pages of browse list pass 5 in the owner's browser (32 more readings, section below).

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

Second-hand, waiting for their records (T4, plausible): Korea's 2026 exports of 1,193.1 billion dollars (up 68.2%), OPEC's November output, the Hormuz threat level "severe", the PLA count of 29 December, a Chinese sea warning for the Bohai Strait, the yuan's midpoint gap to the Reuters estimate on 30 December (the midpoint itself is now read from CFETS), China's beef plant registrations and MOFCOM's export control list. Aramco's January 2027 selling price to Asia is a lead only.

## How to read the positioning numbers

- Net position: contracts bought (long) minus contracts sold (short). A minus sign means net short.
- Managed money and leveraged funds: hedge funds and other trading firms, in the CFTC's two reports. Asset managers: pension funds, insurers and mutual funds.
- Face value: the amount of bonds the contracts stand for (100,000 dollars a contract for most Treasury futures, 200,000 for the 2-year note).
- Rank 7 of 100: where the latest reading sits among the last 156 weekly reports. 0 is the most short and 100 the most long.
- A record short in Treasury futures does not by itself mean a bet on falling bond prices. A fund can buy a Treasury bond with a repo loan and sell the matching future, to earn the small gap between the two prices (the basis trade). The OFR's data read in the same round show hedge funds with 3.246 trillion dollars of repo borrowing, 2.345 trillion of long Treasury exposure and 1.477 trillion short in 2026 Q3. The records do not show which trades a fund holds, so the Desk reports the positions and both readings, not an intent.
- Repo: a loan against bonds, usually overnight. DVP and tri-party are two ways to settle it, and sponsored repo is repo that a bank clears through FICC for a client. SOFR is the average rate on overnight repo backed by Treasuries.
- RKAB: Indonesia's yearly mining work plan and budget, which sets how much ore companies may mine. An official selling price is the monthly price Saudi Aramco sets for its crude, as a premium or discount to a benchmark.

## Second pass: the seven newly allowed sites (2 January 2027)

After the first pass, the owner allowed seven more hosts: the Federal Reserve Board, two ArcGIS hosts that serve IMF PortWatch's data, Taiwan's central bank, UKMTO, China's foreign exchange trading system (CFETS) and China's customs register. All seven opened. The Desk read four records from them and added 13 readings (D37-082 to D37-094), so the round now holds 94 readings from 58 records (D-37-05).

- Ship traffic (IMF PortWatch, data to 27 December 2026, updated 29 December). About 3.0 ships a day passed through the Strait of Hormuz from 1 to 27 December 2026, and 0.8 tankers a day. In February 2026 the count was 78.2 ships a day, and in the same days of December 2025 it was 54.8. The count fell in March 2026 and has stayed between 2.7 and 12.9 a day in each month since. PortWatch counts ships from their location signals, so a ship with its signal off is missed. UKMTO gave a smaller fall, about 80 percent below pre-war levels for 10 to 16 December (Round 24). Both figures are shown, and the Desk does not choose between them (VF-33).
- Other chokepoints, 1 to 27 December 2026 against the same days of 2025: Bab el-Mandeb 27.9 ships a day (31.9), the Suez Canal 44.1 (40.7), the Cape of Good Hope 70.0 (83.9), the Malacca Strait 218.4 (242.2), the Taiwan Strait 218.7 (215.9), the Bohai Strait 149.4 (161.3) and the Panama Canal 28.3 (32.0). PortWatch's data for the days after 27 December, when China's no-entry warning for the Bohai Strait began, was not out yet.
- The yuan fixing (CFETS's own table). The central rate was 6.6998 yuan per dollar on 30 December 2026, the same figure as in the news report behind R37E-11, and 6.6988 on 31 December, the strongest of 2026. Over 2026 it fell 4.69% from 7.0288, so by this measure the yuan rose about 4.9% against the dollar. How far the fixing sat from traders' estimates is still second-hand.
- The Fed's own H.4.1 release of 31 December 2026 shows repo with foreign official accounts (the FIMA facility) at 0 for the week ended 30 December, as FRED does, so the No score for P5-42 now rests on the Fed's own table as well (VF-37).
- Taiwan's central bank page, saved as a file, matches the four quarterly figures read in the first pass (VF-38).

Plain words: a chokepoint is a narrow sea passage that many ships must use. AIS is the radio signal in which a ship sends its position, and PortWatch counts ships from it. The central parity, or fixing, is the rate the People's Bank of China sets each morning, around which the yuan may trade within a band.

Not read in the second pass: UKMTO's alerts and weekly reports load through scripts that a Cloudflare check refuses, and China's customs register runs its search through scrambled code. Both go to the owner's browser (BLK-058, BLK-059). PortWatch's own search page timed out in the reach test, but its data service opened.

## Browse pass: five pages in the owner's browser (2 January 2027)

After the second pass, the owner asked the Desk to use their browser for the pages this machine cannot read. The Desk read all five rows of browse list pass 5 in the owner's Chrome the same morning and added 32 readings (D37-095 to D37-126) from 5 records, so the round now holds 126 readings from 63 records (D-37-06). No sign-in, payment or new terms were used.

- Hormuz and the Red Sea (JMIC's advisory of 31 December 2026, published by UKMTO). JMIC rates the Strait of Hormuz severe, the second highest of its five levels, and Bab el-Mandeb and the southern Red Sea substantial. It counts 22 vessels struck in the strait in December and 262 confirmed incidents in the region since 1 March. US-facilitated transits were 157 over 27 to 30 December, about 39 a day, against JMIC's 2025 baseline of about 138 a day, so about 72 percent fewer. S&P's count of other cargo ships above 1,000 deadweight tons was zero on each day from 24 to 30 December, and about 184 commercial ships waited at anchor east of the strait on 31 December. Bab el-Mandeb had 97 transits over the same four days, about 24 a day against a 2023 baseline of about 61.
- Three Hormuz measures side by side: JMIC's escorted count (about 72 percent below its baseline), PortWatch's signal-based count (96.5 percent below its own 2025 average of 85.5 a day) and UKMTO's "about 80 percent" for 10 to 16 December. They count other ships against other baselines, so the Desk shows all three and does not pick one (VF-45).
- OPEC's own tables (December report, 14 December 2026). OPEC's crude output by secondary sources was 27.663 million barrels a day in November 2026, up 0.447 on October, after a low of 19.993 in the second quarter. Saudi Arabia (9.502), Iraq (4.638) and the UAE (4.029) produced more than their 2025 averages, while Iran (1.869, 43 percent below 2025) and Kuwait (2.061) produced less. OPEC and its partners (the DoC) produced 41.45. OPEC's forecast of the demand for their crude in 2027 is 43.9, which is 2.45 more than November's output. The news report behind R37C-06 had the same November figures (VF-49).
- Aramco's selling prices (through Argaam, second-hand). Aramco set Arab Light to Asia at 8.00 dollars below the Oman/Dubai average for January 2027 loadings, 1.00 lower than for December, and cut every Asia grade by the same 1.00. Aramco posts no public price table, so the reading stays second-hand.
- Taiwan's AI hardware firms (MOPS, November 2026). Revenue rose on a year at all six firms on the list: Wistron up 99.9 percent, Quanta 91.9, Wiwynn 77.1, ASE 61.6, MediaTek 52.5 and Hon Hai 49.3. Together they made 2,530 billion New Taiwan dollars, up 66.4 percent. MediaTek's note says its revenue from data center AI chips rose sharply for the first time. TSMC's row on MOPS matches TSMC's own release.
- China's register of US beef plants (GACC, searched 2 January 2027). 702 US beef registrations are valid, 41 have imports suspended and 1 is cancelled. The first valid ones expire on 10 January 2027, and 40 expire during 2027. 77 were registered on 15 May 2026, the same number as in the news report behind R37E-12, and none in 2025. The register shows no extension dates, so the report's 425 extensions cannot be checked.
- An AI chat answer that the owner shared on the same Taiwanese firms had 3 wrong figures when checked against MOPS (VF-55). The Desk uses the record.

Plain words: JMIC is the Joint Maritime Information Center, a naval information office that rates threats to shipping. NCAGS is the US Navy's naval cooperation and guidance for shipping, which counts the ships it helps through. Deadweight tons measure how much a ship can carry. The DoC is the Declaration of Cooperation, OPEC's 12 members plus 10 partners such as Russia. An official selling price is the price Aramco sets each month for its crude, written as a gap to a benchmark price.

Kept private: the JMIC and OPEC PDFs and the register's row list sit in the project's private folder, not in the public repo, because of the publishers' terms (RT-34, RT-38).

## What could not be read, and why

- Refused by the site: MOPS, Taiwan's filing system (a security refusal page), www.opec.org (HTTP 403) and a bot check on www.cftc.gov (the CFTC's data API was used). MOPS and OPEC's report were then read in the owner's browser (browse pass above). Aramco posts no public price table, so its prices come through Argaam and stay second-hand.
- Needs a free key: the EIA API and the Census trade API. A key would be the owner's own sign-up (D-37-03). The EIA data used here came from EIA's own pages.
- Not on this machine's allowed list: Taiwan's defense ministry, Korea's trade ministry and customs service, and the Census Bureau's business survey. The Federal Reserve Board, PortWatch's data, Taiwan's central bank, UKMTO, the yuan fixing page and China's customs register were allowed later on 2 January 2027 (second pass above).
- Open but not readable from this machine: UKMTO's alert data (a Cloudflare check on its scripts) and China's customs register (a search run through scrambled code). Both were read in the owner's browser (browse pass above).
- Stale copies rejected: the DSCA arms sales list (newest item January 2026) and the FAA's Venezuela notice (expired February 2026).

## Where everything is

- vault/data/readings.csv: the 126 readings (81 from the first pass, 13 from the second, 32 from the browse pass). vault/INDEX.md lists them.
- round37/lanes: five claim tables (R37A positioning 39 rows, R37B footprints 14, R37C chokepoints and energy 36, R37D AI and chips 17, R37E rules, calendars, households and China's quiet levers 20).
- round37/records and INDEX.json: 63 records with checksums. tools/sweep_compute.py recomputes every derived number.
- VERIFY_R37.md (59 checks), REDTEAM_R37.md (42 findings), decisions D-37-01 to D-37-06, and 40 re-check lines in vault/rechecks.jsonl.

## Next sweep

- Read the records behind the 17 second-hand readings and leads once their hosts open or in the owner's browser. Aramco's prices stay second-hand unless Aramco publishes its own table.
- JMIC's next update, for Hormuz and Bab el-Mandeb counts after 30 December, and whether the two valid US beef registrations that expire on 10 January 2027 are renewed.
- PortWatch's next weekly update, a week after 29 December, will show the first days of China's Bohai Strait warning and whether Hormuz traffic moved.
- Dates that matter next: the EIA weekly report on 6 January 2027, the CFTC reports each week, China's customs data for December in mid-January (P32-01, P32-02, P32-13), the Bank of Japan on 22 January (P33-02), and the Ministry of Finance's intervention release at the end of January (P5-41).
