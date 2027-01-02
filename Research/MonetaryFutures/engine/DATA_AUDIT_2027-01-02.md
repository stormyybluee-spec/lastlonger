# Data audit (2 January 2027): the critical official data the Desk has not read yet (REQ-037, second pass REQ-038, first sweep REQ-039)

Plain English for readers aged 18 and up, with English as a second language. Every fact is dated and sourced. Not financial advice. The owner's messages are stored word for word in vault/requests/REQ-037.md and REQ-038.md (the second pass, section 12). The catalog is engine/data_catalog.json and the scan is tools/data_audit.py.

## The short answer

No. The Desk reads the money plumbing well: the Fed's weekly balance sheet, Treasury cash and debt, 175 FRED series, the main BLS and BEA releases, central banks in Asia and Europe, and prediction markets. But it has almost no data on who is positioned how, almost none on the physical footprints that come before a decider moves, and thin industry data for most of the twelve industries.

Of 172 critical datasets checked, the Desk reads 42 from their own source, sees 70 only through news or other reports, names 26 only in its plans, and has never touched 34. Among the 56 that matter most (Tier 1), 38 have never been read from their own source, and 8 more are read only in part. The owner's example is exact: the CFTC's Commitments of Traders report opened from the Desk's machine on 24 December 2026 (reach map, vault/reach.json), yet no round has ever read it.

No list can be complete. This one is the best map of the gaps so far, and the scan re-checks it each quarter.

Second pass (REQ-038, the owner's triple check). Three more passes (by decider, by the owner's Greenland, Iran, Venezuela and Cuba example against China's position, and by what professional desks read) found 48 more datasets that are more discreet than the first list: 12 Tier 1, 35 Tier 2 and 1 Tier 3. After hand checks, none of the 12 new Tier 1 datasets is read from its own source, and 25 of the 48 have never been touched. The new finds fell from 33 to 7 and then 8, so the search is converging. Section 12 has the details.

First data sweep (REQ-039, Round 37, 2 January 2027). The Desk then read the gaps it could reach: 94 numbers from 58 records (13 of them in a second pass the same day, after the owner allowed seven more sites), touching 36 datasets. 26 were read from the record itself (22 of them Tier 1) and 10 only through reports. Counting earlier rounds, about 40 of the 68 Tier 1 datasets have now been read from their own source at least once, against about 18 before the sweep (the scan's count, checked by hand in section 13). Section 13 has the details.

## 1. What the owner asked (paraphrased, the full message is in vault/requests/REQ-037.md)

- While the X headline timeline finishes, move the storyline proposal forward.
- Say whether the Desk has uncovered all the data points it needs, beyond the FRED series and the reports it already records.
- Find the critical official data the Desk has overlooked, at the highest level, with the Commitments of Traders report as the example of the kind meant.

This audit is the first input step (Step A) of the storyline proposal, engine/PROPOSAL_2027-01-02_FORECAST.md. It does not start the first storyline issue. That still waits for the owner's go.

## 2. How the audit was done

1. Listed every link the Desk has cited: 12,920 different links on 2,406 sites, 175 FRED series, and the 42 endpoints on the reach map (tested 24 December 2026).
2. Wrote a catalog of 172 critical datasets in 15 groups: the twelve industries, geopolitics, rules and the money behind deciders, and labour and data quality. For each one: who publishes it, when, what it shows that headlines do not, where the storyline layer would use it, and how the Desk can reach it. Tier 1 (56 datasets) changes forecasts most. Tier 2 (89) adds depth. Tier 3 (27) is useful context. The tier is a judgment.
3. A new tool, tools/data_audit.py, scans the Desk's own files and sorts each dataset into four groups:
   - Read from the record: a round cites a link on the dataset's own site.
   - Seen second-hand: rounds name it, but only through news or other reports.
   - Plans only: only the plan or the storyline proposal names it.
   - Never: no file names it.
4. Checked every Tier 1 result by hand, fixed false matches (for example the word "firms" matching NASA's FIRMS fire data), skipped saved copies of outside documents, and ran the scan again.
5. Checked the key facts on the web, and read one Commitments of Traders table as a worked example (section 4).

Limits: a name match is a keyword guess. Some datasets counted as read were read once, months ago. The catalog leans on US sources because the Desk's money questions do, with the main Asian, European and Russian sources added where they matter.

## 3. Results

| Tier | Datasets | Read from the record | Seen second-hand | Plans only | Never |
|---|---|---|---|---|---|
| Tier 1 | 56 | 18 | 23 | 4 | 11 |
| Tier 2 | 89 | 20 | 37 | 16 | 16 |
| Tier 3 | 27 | 4 | 10 | 6 | 7 |
| All | 172 | 42 | 70 | 26 | 34 |

| Group | Datasets | Read from the record | Seen second-hand | Plans only | Never |
|---|---|---|---|---|---|
| Financial services, money and markets | 41 | 10 | 24 | 1 | 6 |
| Retail and e-commerce | 9 | 0 | 7 | 1 | 1 |
| Healthcare | 11 | 1 | 5 | 2 | 3 |
| Construction and real estate | 5 | 3 | 0 | 1 | 1 |
| Energy | 16 | 4 | 5 | 3 | 4 |
| Cars and mobility | 7 | 2 | 2 | 3 | 0 |
| IT and AI | 10 | 3 | 3 | 1 | 3 |
| Food and farming | 10 | 0 | 3 | 6 | 1 |
| Manufacturing and defence industry | 12 | 5 | 4 | 1 | 2 |
| Telecoms | 4 | 0 | 1 | 2 | 1 |
| Logistics and shipping | 8 | 2 | 4 | 1 | 1 |
| Travel | 5 | 0 | 2 | 3 | 0 |
| Geopolitics | 14 | 6 | 3 | 0 | 5 |
| Rules and the money behind deciders | 11 | 5 | 3 | 1 | 2 |
| Labour, migration and data quality | 9 | 1 | 4 | 0 | 4 |

What the Desk already reads well, so no round repeats the work: the Fed's H.4.1, H.8, H.6 and Z.1 releases, New York Fed reference rates, the Treasury's daily cash balance, debt totals, yield curve, foreign holders (TIC) and auction results, 175 FRED series, the BLS jobs and CPI releases, BEA GDP and PCE, IMF and BIS data, prediction markets (Kalshi and Polymarket), central banks from Canada to Japan, Malaysia, China and Russia, China's statistics bureau, Russia's finance ministry, US export controls, Section 232 tariffs, USTR deal texts, PJM's capacity auction and GAO decisions.

## 4. The owner's example: the Commitments of Traders report

What it is. Every Friday at 15:30 New York time the CFTC publishes who holds futures and options, as of the Tuesday before. The legacy report splits traders into commercial and non-commercial. The disaggregated report splits commodity traders into producers, swap dealers, managed money and others. The Traders in Financial Futures report (TFF) splits rate, currency, stock index and bitcoin futures into dealers, asset managers, leveraged funds and others. A monthly Bank Participation Report shows how much of each market big banks hold.

Status on the Desk. The reach map opened the CFTC's data service on 24 December 2026. Three round files mention the legacy report and seven mention TFF. Round 10 lists the CFTC series as "not pulled" (round10/lanes/R10A-data-footprints.md), and Round 35 says the yen table was "not read this round" (round35/lanes/R35C-japan-yen.md). Round 35's dig list also marks CFTC TFF as "have" (item D-02-05 in round35/lanes/R35B-treasury-plumbing.md), but no row in that lane cites a CFTC table, so the mark is wrong. No round has read a COT table.

Worked example (a demonstration, not a Desk claim yet). TFF, futures only, positions as of Tuesday 16 December 2026 ([CFTC](https://www.cftc.gov/files/dea/cotarchives/2026/futures/financial_lf121626.htm)), read on 1 January 2027:

| Contract (face value each) | Leveraged funds, net | Asset managers, net | Leveraged funds' shorts as a share of open interest |
|---|---|---|---|
| 2-year note (200,000 dollars) | minus 1,257,905 contracts, about 251.6 billion dollars | plus 1,691,431 contracts, about 338.3 billion dollars | 43.0% |
| 5-year note (100,000 dollars) | minus 2,318,215, about 231.8 billion | plus 3,227,918, about 322.8 billion | 43.5% |
| 10-year note (100,000 dollars) | minus 2,539,222, about 253.9 billion | plus 3,194,654, about 319.5 billion | 50.7% |
| Ultra 10-year (100,000 dollars) | minus 411,164, about 41.1 billion | plus 863,738, about 86.4 billion | 20.5% |
| Treasury bond (100,000 dollars) | minus 140,211, about 14.0 billion | plus 306,844, about 30.7 billion | 20.8% |
| Ultra bond (100,000 dollars) | minus 908,600, about 90.9 billion | plus 1,051,648, about 105.2 billion | 40.1% |
| Six contracts together | about 883 billion dollars net short | about 1.2 trillion dollars net long | |

What it shows. Leveraged funds, mostly hedge funds, were net short about 883 billion dollars of Treasury futures in face value, while asset managers were net long about 1.2 trillion. That is the footprint of the basis trade: funds buy cash Treasuries, sell futures against them, and borrow in repo to pay for it. A blog post by the Office of Financial Research on 19 August 2026 is titled "Hedge Funds' Cash Treasury Holdings Reach $2 Trillion" ([OFR](https://www.financialresearch.gov/the-ofr-blog/2026/08/19/hedge-funds-cash-treasury-holdings/), title only, not yet read by the Desk). If the trade has to unwind fast, funds sell cash Treasuries into dealers at the same moment, as in March 2020. None of the Desk's files gives this number.

In yen futures on the same date, leveraged funds were net short 27,749 contracts (about 347 billion yen) and asset managers net short 32,872, a read on the yen carry trade.

Checks. For every contract, the printed longs plus spreads and the printed shorts plus spreads both equal the printed open interest, so the copied rows are whole. Face value is not risk: a 2-year note moves much less than an ultra bond when yields change, so a round should convert these to 10-year equivalents before any card uses them. The numbers were copied through a web reader, so a round must read the CFTC data service directly before registering anything.

How the storyline layer would use it: the crowd lens (who is crowded), the high-impact long-shot list (a fast unwind), and weekly waypoints (the change since last week).

## 5. The 38 Tier 1 gaps, in eight clusters

Clusters are in order of value to the storyline layer: how many of the thirteen themes each one sharpens, how early it speaks, and whether it shows a decider's costly move. "Today" is the Desk's status from the scan.

### A. Positioning: who is already betting, and how much

A forecast that ignores positioning cannot tell a crowded trade from a safe one. These show the size of bets before they unwind.

| ID | Dataset | Today | What it shows that headlines do not | How to reach it |
|---|---|---|---|---|
| FIN-01 | Commitments of Traders, legacy and disaggregated (commodities) (CFTC, weekly, Friday 15:30 New York for Tuesday positions) | seen second-hand | Who holds oil, gas, metal and grain futures, split into producers, swap dealers, managed money and others. Shows crowded bets before they unwind | cloud API (publicreporting.cftc.gov), host must be allowed |
| FIN-02 | Traders in Financial Futures (TFF) (CFTC, weekly, with the COT) | seen second-hand | Asset managers, leveraged funds and dealers in Treasury, SOFR, stock index, currency and bitcoin futures. The leveraged-fund Treasury short is the footprint of the basis trade | cloud API (publicreporting.cftc.gov), host must be allowed |
| FIN-14 | OFR Hedge Fund Monitor (Form PF aggregates) (Office of Financial Research, from SEC Form PF, quarterly) | seen second-hand | Hedge fund leverage, repo borrowing and Treasury futures shorts: the size of the basis trade | cloud page, host must be allowed |
| FIN-13 | OFR repo market data (DVP, GCF, tri-party) and the Short-term Funding Monitor (Office of Financial Research, daily) | seen second-hand | Repo volumes and rates by segment and tenor, where funding stress shows first | cloud API (data.financialresearch.gov), host must be allowed |
| FIN-29 | Japan MOF weekly international transactions in securities (Japan Ministry of Finance, weekly, Thursday) | seen second-hand | Whether Japanese money is leaving or coming home (foreign bonds and stocks), and foreign buying of JGBs. The largest creditor nation's flows | cloud page (mof.go.jp), host must be allowed |

### B. Footprints: costly moves that come before a decider acts

Governments warn airlines, close sea areas, pull embassy staff and sign arms deals before they act. In a notice reported on 22 November 2025, the FAA warned airlines of a potentially hazardous situation over Venezuela and several airlines cancelled flights (Al Jazeera, 22 Nov 2025). The Desk's record R24A-30 dates the US capture of Maduro in Caracas to 3 January 2026, about six weeks later. None of these notice lists is on the Desk.

| ID | Dataset | Today | What it shows that headlines do not | How to reach it |
|---|---|---|---|---|
| GEO-03 | Airspace warnings and NOTAMs (FAA, EASA) (FAA, EASA, as issued) | never | Closures and warnings over Venezuela, Iran and other zones, often days before military action | cloud page, host must be allowed |
| GEO-04 | Navigational warnings (NGA NAVAREA and HYDROPAC, China MSA) (US National Geospatial-Intelligence Agency, China Maritime Safety Administration, daily) | never | Sea areas closed for live fire, missile tests and exercises | cloud page, host must be allowed |
| GEO-02 | State Department travel advisories and embassy departures (State Department, as issued) | never | Ordered departures of embassy staff often come before strikes or unrest | cloud page, host must be allowed |
| GEO-05 | Military activity tallies (Taiwan MND daily PLA report, Japan scrambles) (Taiwan Ministry of National Defense, Japan Joint Staff, daily, quarterly) | never | Pressure levels around Taiwan and Japan, counted the same way every day | cloud page, host must be allowed |
| LOG-03 | Maritime security advisories (UKMTO, JMIC, MARAD) (UK Maritime Trade Operations, Joint Maritime Information Center, US Maritime Administration, as issued) | seen second-hand | Attacks, seizures and GPS jamming in the Red Sea, Hormuz, Black Sea and the Caribbean, before insurers reprice | cloud page, host must be allowed |
| GEO-06 | IAEA reports on Iran (International Atomic Energy Agency, quarterly Board reports) | never | Enriched uranium stock, inspector access after the 2025 strikes | cloud page, host must be allowed |
| MFG-08 | DSCA arms sale notifications (Defense Security Cooperation Agency, as issued) | seen second-hand | Who the US arms and with what, a costly signal of intent (Taiwan, Gulf, Europe) | cloud page, host must be allowed |
| MFG-09 | Defense contract announcements and federal spending (USAspending) (Department of Defense, Treasury, daily) | seen second-hand | Where defence and other federal money actually goes: munitions, ships, missile defence | cloud API (USAspending), host must be allowed |

### C. Chokepoints and physical flows

Physical counts settle arguments that words cannot. News reports on the 2026 Hormuz closure gave daily ship counts without naming a source (Al Jazeera, 27 Aug 2026). PortWatch publishes such counts openly, so the Desk can count for itself.

| ID | Dataset | Today | What it shows that headlines do not | How to reach it |
|---|---|---|---|---|
| LOG-01 | IMF PortWatch (port calls and chokepoint transits) (IMF with the University of Oxford, daily data, weekly updates) | seen second-hand | Ship transits through Hormuz, Bab el-Mandeb, Suez, Panama, Malacca and others from satellite ship tracking, free | cloud API (ArcGIS), host must be allowed |
| ENE-08 | OPEC Monthly Oil Market Report (secondary-source output) (OPEC, monthly) | seen second-hand | Each member's output by independent estimates, so who is cheating on quota or adding barrels | cloud page, host must be allowed |
| ENE-02 | EIA-930 hourly electric grid monitor (Energy Information Administration, hourly) | never | Power demand by region, the cleanest public read of data centre load in Texas, Virginia and the PJM area | cloud API (api.eia.gov), host must be allowed |

### D. AI and chips: the earliest hard reads

Taiwan's monthly revenue filings and Korea's 10-day export counts arrive weeks before company results. They are the fastest test of any AI spending story.

| ID | Dataset | Today | What it shows that headlines do not | How to reach it |
|---|---|---|---|---|
| ITA-01 | Taiwan monthly revenue filings (TSMC, Hon Hai, Quanta, Wistron, Wiwynn) (Taiwan Stock Exchange MOPS, monthly, by the 10th) | never | AI chip and server demand a month before earnings, from legally required filings | cloud page, host must be allowed |
| ITA-02 | Korea first 10 and 20 day exports (chips) (Korea Customs Service, every 10 days) | never | The earliest hard read on world chip demand each month | cloud page, host must be allowed |
| ITA-03 | Taiwan exports and export orders (Taiwan Ministry of Finance, Ministry of Economic Affairs, monthly) | seen second-hand | AI hardware orders and shipments, by product and destination | cloud page, host must be allowed |
| ITA-05 | US trade by product code (HS 8471, 8473, 8542) (Census Bureau (USA Trade Online), USITC DataWeb, monthly) | never | AI server and chip imports by source country, which exploded in 2025 from Mexico and Taiwan | cloud API (api.census.gov), host must be allowed |
| RET-04 | Census Business Trends and Outlook Survey (BTOS) (Census Bureau, every two weeks) | seen second-hand | Share of firms using AI, and firms' price and demand expectations, from a large official survey | cloud page, host must be allowed |

### E. Rule price and the hidden made visible

The owner's fourth message treats rules as a cost for the powerful. These records put numbers on that cost: who pays whom to lobby, who met the White House rules office about a draft rule, and what penalties firms actually paid.

| ID | Dataset | Today | What it shows that headlines do not | How to reach it |
|---|---|---|---|---|
| RUL-02 | FARA filings (foreign governments' paid agents in the US) (Justice Department, ongoing) | seen second-hand | Which foreign governments pay whom to lobby Washington, and for what | cloud page, host must be allowed |
| RUL-05 | Regulatory pipeline (OIRA review list and meeting log, Unified Agenda) (OMB Office of Information and Regulatory Affairs, daily, agenda twice a year) | plans only | Which rules are about to land and who met OIRA to change them | cloud page, host must be allowed |
| RUL-08 | Violation Tracker (corporate penalties database) (Good Jobs First (non-profit), ongoing, since 2000) | never | More than half a million penalty records by firm and agency: base rates for the rule price | cloud page, host must be allowed |

### F. Deciders' own calendars and written plans

Many decisions are announced on a known date, in writing. Forecasting the deciders (the owner's third message) starts with their own documents.

| ID | Dataset | Today | What it shows that headlines do not | How to reach it |
|---|---|---|---|---|
| FIN-09 | Quarterly Refunding (statement, borrowing estimates, TBAC charge and financing tables) (Treasury and the Treasury Borrowing Advisory Committee, quarterly, early Feb, May, Aug, Nov) | seen second-hand | How the Treasury will finance the deficit: bill share, coupon sizes, buybacks. The Treasury's own decision, in writing, with dealer advice | cloud page, host must be allowed |
| HEA-01 | Medicare Advantage Advance Notice and Rate Announcement (CMS, Advance Notice late Jan or early Feb, final rate early April) | seen second-hand | Payment rates for the next year for private Medicare plans, which move insurers' profits more than any headline | cloud page, host must be allowed |
| HEA-02 | Medicare drug price negotiation (selected drugs and negotiated prices) (CMS, selected list by 1 February, prices by 30 November) | plans only | Which top drugs get price cuts and by how much | cloud page, host must be allowed |
| HEA-03 | Pharma tariff and pricing deals (Section 232 pharma, most-favoured-nation deals, TrumpRx) (White House, Commerce, HHS, as issued) | seen second-hand | Which drugmakers traded price cuts or US plants for tariff relief, a textbook case of rules as a bargaining chip | cloud page, host must be allowed |
| FOO-01 | WASDE (world supply and demand estimates) (USDA, monthly) | plans only | Grain, oilseed and meat balances for the US and the world | cloud page, host must be allowed |
| FOO-02 | USDA export sales and daily flash sales (USDA Foreign Agricultural Service, weekly (Thursday) and daily) | seen second-hand | Whether China buys the US soybeans promised in the 2025 deal, sale by sale | cloud page, host must be allowed |
| ITA-07 | China's counter-moves (MOFCOM export controls, unreliable entity list, SAMR probes) (MOFCOM, SAMR, as issued) | seen second-hand | Beijing's answer to US chip rules: mineral licences, probes of US chip firms | cloud page, host must be allowed (Chinese sites) |

### G. Households and jobs under the headline

Headline jobs and inflation numbers hide who is under strain. These show delinquency by loan type, layoffs filed in advance, labour supply and who pays tariffs.

| ID | Dataset | Today | What it shows that headlines do not | How to reach it |
|---|---|---|---|---|
| FIN-24 | NY Fed Household Debt and Credit Report (Federal Reserve Bank of New York, quarterly) | seen second-hand | Delinquency on cards, car loans, student loans and mortgages, by age and income area | cloud page, host must be allowed |
| LAB-01 | BLS benchmark revision and QCEW (Bureau of Labor Statistics, quarterly QCEW, preliminary benchmark each August or September) | seen second-hand | The real job count from tax records. The preliminary benchmark cut March 2025 jobs by 911,000 (BLS, 9 Sep 2025), and March 2026 jobs by 79,000 (BLS, 28 Aug 2026) | cloud API (BLS), host must be allowed |
| LAB-02 | WARN layoff notices (State labour departments, daily to weekly) | never | Layoffs filed 60 days before they happen, firm by firm | cloud page |
| LAB-03 | Immigration enforcement data (CBP encounters, ICE detention and removals) (CBP, ICE, DHS, monthly) | seen second-hand | Labour supply in building, farming and hotels, and a decider's follow-through | cloud page, host must be allowed |
| RET-05 | BLS import and export price indexes (Bureau of Labor Statistics, monthly) | seen second-hand | Whether foreign sellers cut prices to absorb tariffs or US buyers pay them | cloud API (BLS), host must be allowed |
| TRV-02 | International arrivals to the US (NTTO I-94) and Canadian return trips (Commerce NTTO, Statistics Canada, monthly) | plans only | How politics moves travel, for example Canadian trips to the US during the 2025 tariff dispute | cloud page, host must be allowed |

### H. Data quality

Several official series got weaker or stopped in 2025 (section 7). A call that rests on a broken series needs to say so.

| ID | Dataset | Today | What it shows that headlines do not | How to reach it |
|---|---|---|---|---|
| LAB-07 | Official data quality notes (shutdown gaps, sample cuts, imputation shares, ended series) (BLS, Census, USDA, NOAA, as issued) | seen second-hand | Which official numbers are weaker than they look. BLS published no October 2025 CPI and has no October 2025 household survey because of the shutdown. NOAA retired its billion-dollar disaster database and USDA ended its household food security report in 2025 | cloud page, host must be allowed |

### Read only in part (8 Tier 1 datasets)

| ID | Dataset | What is missing |
|---|---|---|
| FIN-10 | Daily Treasury Statement detail: customs duties and tax deposits | In part: the TGA line is read, the daily customs duties line is not |
| FIN-16 | FINRA margin statistics (customer margin debt) | Read once (Round 9), not tracked since |
| FIN-34 | China SAFE bank FX settlement and the state banks' footprints | In part: SAFE reserve pages are read, the FX settlement tables are not |
| MFG-05 | USGS Mineral Commodity Summaries and the critical minerals list | In part: two 2026 mineral chapters (cobalt, gold) |
| MFG-07 | US government equity stakes and state deals (golden share, Office of Strategic Capital, Defense Production Act) | In part: news and scattered pages, no list of the stakes |
| RUL-01 | Lobbying disclosures (LD-2 quarterly, LD-203 contributions) | Read once (Round 21), not tracked since |
| RUL-07 | Enforcement records (SEC, DOJ, OFAC, BIS penalties, EU competition and DMA fines, SAMR fines) | In part: single cases, no totals by regulator |
| CAR-05 | China rare earth and magnet exports by country | Blocked: China's customs statistics refuse the Desk's machine and the owner's Chrome, so only news tallies |

## 6. Tier 2 datasets the Desk has never touched

EIA weekly natural gas storage report (ENE-01), EIA-860M monthly generator inventory (ENE-03), EU gas storage (GIE AGSI+) and pipeline flows (ENTSOG) (ENE-12), Bank Participation Report (FIN-03), LME Commitments of Traders and large position banding (FIN-05), Senior Credit Officer Opinion Survey (SCOOS) (FIN-23), NY Fed Survey of Consumer Expectations (FIN-26), BoJ Tankan survey (FIN-31), USDA Food Price Outlook (FOO-04), FDA drug shortages database (HEA-08), CDC wastewater, FluView and measles counts (HEA-09), Weekly jobless claims by state, including federal workers (LAB-04), Fed Beige Book (LAB-05), Quarterly Financial Report (profits by industry) (MFG-03), Chicago Fed Advance Retail Trade Summary (CARTS) (RET-02), Undersea cable licences and cable damage incidents (TEL-03).

The full list, with every status, is in the appendix.

## 7. Official data that got weaker or stopped

Before a call rests on an official series, the red team checks the agency's notices for gaps, method changes and ends. Known cases:

- BLS published no October 2025 CPI because of the shutdown ([BLS CPI notice](https://www.bls.gov/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi.htm)). The household survey was not collected for October 2025: "There are no CPS estimates for October 2025" ([BLS CPS notice](https://www.bls.gov/cps/methods/2025-federal-government-shutdown-impact-cps.htm), read 1 Jan 2027). So there is no October 2025 unemployment rate.
- Job counts move a lot at benchmark time: the preliminary benchmark cut March 2025 payrolls by 911,000 ([BLS, 9 Sep 2025](https://www.bls.gov/news.release/archives/prebmk_09092025.htm)), and March 2026 payrolls by 79,000 ([BLS, 28 Aug 2026](https://www.bls.gov/news.release/archives/prebmk_08282026.htm), read 1 Jan 2027).
- The CFTC stopped publishing COT during the 2025 shutdown and cleared the backlog with the report of 23 January 2026 (CFTC schedule reported by [Mondo Visione, 18 Nov 2025](https://mondovisione.com/media-and-resources/news/cftc-to-resume-publishing-cot-reports-wednesday-the-agency-also-announced-a-c-20251118/)).
- NOAA retired its billion-dollar disaster database in 2025 ([CBS News](https://www.cbsnews.com/news/noaa-ending-billion-dollar-disasters-database)). Insurers and the Desk lose a long-run cost series.
- USDA ended its annual household food security report in 2025 ([EJI](https://eji.org/news/usda-report-on-hunger-in-the-u-s-is-terminated/)).

## 8. First releases to watch, January to March 2027

Usual timing only. Confirm each date on the agency's own calendar before using it as a waypoint.

| When (usual timing) | Release | Cluster |
|---|---|---|
| Every Friday, 15:30 New York | CFTC Commitments of Traders (holiday weeks shift) | A |
| Every Thursday | Japan MOF weekly securities flows, USDA export sales, EIA gas storage, Fed H.4.1 | A, F, C |
| Every day | OFAC actions, FAA notices, navigational warnings, Taiwan's daily PLA report, DoD contracts | B |
| By the 10th of each month | Taiwan monthly revenue filings (TSMC and the server makers) | D |
| About the 11th and 21st, and the 1st | Korea's 10-day and 20-day exports, then the full month | D |
| Mid-month | OPEC Monthly Oil Market Report, WASDE, FINRA margin statistics | C, F, A |
| 20 January 2027 | Lobbying reports for October to December 2026 are due (20 days after the quarter ends) | E |
| Late January | USGS Mineral Commodity Summaries 2027 | F |
| Late January or early February | CMS 2028 Medicare Advantage Advance Notice (the 2027 notice came on 26 Jan 2026, [CMS](https://www.cms.gov/newsroom/fact-sheets/2027-Medicare-advantage-part-d-advance-notice)) | F |
| By 1 February | CMS list of drugs picked for the next round of Medicare price negotiation | F |
| Early February | Treasury Quarterly Refunding, NY Fed Household Debt and Credit Report for the fourth quarter, BLS final benchmark with the January jobs report | F, G |
| Late February to early March | IAEA quarterly report on Iran before the March Board meeting | B |
| End of March | USTR National Trade Estimate | F |

## 9. How it plugs into the storyline layer

- Step A of the proposal gets a data sweep: at each freeze date, pull every Tier 1 dataset the Desk can reach, store each value with its date, source and table cell in the Vault, and add each endpoint to the reach map (engine/reach_targets.json).
- Lenses: positioning feeds the crowd lens. Footprints feed the game theory lens and the escalation ladders. Chokepoints feed the flows lens and the physical limits lens. Rule price data feeds the politics of survival lens and the rule price formula of idea 4.6.
- Waypoints: the monthly waypoints use monthly releases (Taiwan revenue, Korea exports, WASDE, export sales, margin debt).
- One new gate check for storyline calls: a call about a market shows at least one positioning read (COT or similar) and, where one exists, one physical read.
- One new check for every round: a dig-list item marked "have" must point to a ledger row that cites the source. Round 35 marked CFTC TFF as "have" with no such row (section 4).
- tools/data_audit.py runs each quarter with the reach test, so the map of gaps stays true.

## 10. Access

- This project's cloud machine refused the CFTC, FRED, Treasury Fiscal Data, Japan's MOF, PortWatch and USDA's export sales site on 2 January 2027 (network setting). The reach map was built on an earlier machine where 32 of 42 sources opened. So no data sweep can run from here until the owner allows those sites.
- Owner's Chrome: LBMA, IEA, LME, and Chinese and Russian sites that refuse tools (PLAN 8.7).
- EDGAR (13F, Form 4, quarterly filings): needs the owner's yes. The desk rule since 31 December 2026 allows EDGAR for BLK-050 only.
- ACLED: needs a free registration, so the owner's yes.
- Private sources (Trepp, Kpler, Vortexa, Drewry): free summaries only, no paid access.

## 11. What the owner decides

1. Allow the data sites on this machine (a card in the Desk's chat lists them).
2. Whether EDGAR may be used for 13F holdings, Form 4 insider trades and quarterly capital spending.
3. Go for a first data sweep round: read clusters A to D first, add each source to the reach map and the Vault, then B, E, F and G, before the storyline's first issue.

## 12. Second pass: a triple check for more discreet data (REQ-038)

The owner asked on 2 January 2027 (paraphrased, the full message is in vault/requests/REQ-038.md): are you sure these are the only data points? Triple check, one last time, for data that is more discreet, more advanced and more important than this list.

### The short answer

No list of data can ever be complete, and this one is not either. But three new passes, each starting from a different place, found 48 more datasets, and the passes converged: the first pass found 33 new ones, the second 7 and the third 8, and only 1 of those last 15 is Tier 1. The most important new finds are the written steps governments take before they act, and the quiet flows behind markets: documents shown a day before they are published, terrorist and reward lists, carrier moves, customs instructions, the Pentagon's list of Chinese military companies, China's plant registrations and its daily yuan fixing, the Bank of Japan's vote hints, Saudi Arabia's monthly oil prices, Taiwan's hidden dollar flows, mineral export quotas, and the public prints of big swap and option trades. The Desk reads none of these 12 from its own source today.

### How the second pass was done

1. By decider. For each main decider, list the official traces it must leave before or while it acts: filings, lists, orders, budgets, letters and disclosures. Deciders covered: the White House, Treasury, Commerce, the Pentagon, the State Department, the Energy Department, Homeland Security and CMS in the US, and the governments or central banks of China, Japan, Saudi Arabia, India, Taiwan, Korea, Switzerland, Cuba, Greenland and Denmark, the DRC, Indonesia and Zimbabwe.
2. By the owner's example. Walk the owner's chain (US moves on Greenland, Iran, Venezuela and Cuba, and China's position, as a contest over bargaining chips) and ask, for each link, which record would have shown the move early.
3. By how professional desks work. Compare the list with what macro funds, commodity traders and intelligence analysts read each week, and check which of those the Desk already reads.

Each new dataset went into the same catalog (engine/data_catalog.json), with an "added" field, the passes that found it, and an "edge" line on why it is ahead of the headlines. The same scan (tools/data_audit.py) then ran over the Desk's files again, and the 172 results of the first pass did not change. The key facts in each description were checked on the web on 2 January 2027 (sources at the end of this section). Three pages were opened in full through the web reader: House Document 119-124 on govinfo, the SEC's Treasury clearing page and a Focus Taiwan report. The other facts come from search results that name the official record, so each one should be opened at its source before it enters the Vault.

| Pass | Datasets it surfaced | New | Already found by an earlier pass |
|---|---|---|---|
| 1. By decider | 33 | 33 | 0 |
| 2. The owner's example | 22 | 7 | 15 |
| 3. Professional desks | 24 | 8 | 16 |
| All | | 48 | |

Where the Desk stands on the 48 (scan of 2 January 2027, after the hand checks below):

| Tier | Datasets | Read from the record | Seen second-hand | Plans only | Never |
|---|---|---|---|---|---|
| 1 | 12 | 0 | 5 | 1 | 6 |
| 2 | 35 | 3 | 7 | 7 | 18 |
| 3 | 1 | 0 | 0 | 0 | 1 |
| All | 48 | 3 | 12 | 8 | 25 |

The 3 counted as read are each read only in part (see the table below).

### The 12 new Tier 1 datasets

Each one is a costly or official step that shows up before the headline, or a flow the headlines never show. Sweep cluster means where it joins the first data sweep of section 11.

1. **FIN-48. Taiwan dollar flows: central bank intervention disclosures and life insurers' hedging.** The central bank reported net dollar purchases of 7.69 billion dollars for 2025 (Focus Taiwan, 28 March 2026). Taiwan's life insurers hold large foreign bond portfolios, and Bloomberg reported on 27 January 2026 that they had cut their currency hedging to the lowest level since at least 2020. Why it is ahead: When these insurers hedge, sell or bring money home, the Taiwan dollar and US credit markets move, and the US Treasury watches Taiwan's intervention in its currency report. Desk today: seen second-hand. Sweep cluster: A (positioning).
2. **FIN-52. Swap and option trade prints (DTCC public price dissemination).** Large swap and over-the-counter option trades in rates, currencies, credit and commodities are printed publicly without names. Why it is ahead: Big blocks, such as large oil or Treasury options, show what large players pay to bet or protect, before it shows up in positioning reports. Desk today: never. Sweep cluster: A (positioning).
3. **GEO-16. State Department designation lists and reward offers (terrorist organisations, state sponsors of terrorism, Cuba Restricted List, Rewards for Justice and narcotics rewards).** Who the US formally brands as a terrorist group or sponsor, and how much it offers for an arrest. The reward for Maduro was doubled to 50 million dollars on 7 August 2025 (Al Jazeera, 8 August 2025), and the Cartel de los Soles designation took effect on 24 November 2025 (Federal Register), both before the operation of 3 January 2026. Why it is ahead: Each label opens new legal tools for the military and Treasury, so it is a written step up the ladder that comes before action. Desk today: never. Sweep cluster: B (footprints).
4. **GEO-17. Navy carrier and amphibious group positions (USNI News Fleet and Marine Tracker, Navy releases).** Where each aircraft carrier and amphibious group is, week by week. The Pentagon ordered the USS Gerald R. Ford to US Southern Command on 24 October 2025 (USNI News), about ten weeks before the operation of 3 January 2026. Why it is ahead: Moving a carrier takes it from other missions and costs money, so it is a costly signal that is hard to fake. Desk today: never. Sweep cluster: B (footprints).
5. **ENE-19. Saudi Aramco official selling prices and OPEC+ compensation plans.** Aramco's price for each crude grade and region for the next month, and the OPEC+ tables of extra cuts owed by members that pumped too much. Why it is ahead: The price change for Asia is Riyadh's own read of demand. The compensation tables show which members must cut and when, so real supply can be checked against the headline quota. Desk today: seen second-hand. The Desk looked for Petronas' selling prices for Malaysian crude in December 2026 (vault/blocked.jsonl) but has never read Aramco's. Sweep cluster: C (chokepoints).
6. **MFG-16. Mineral export quotas and bans in producer countries (DRC cobalt, Indonesia nickel, Zimbabwe lithium).** Producer countries now ration their minerals. The DRC replaced its cobalt export ban with quotas in October 2025 (ARECOMS Decision 004/2025, IEA policy database). Indonesia said it would cut its 2026 nickel ore quota to about 250 million tonnes, and late approvals halted some mining in January 2026 (Argus, Jakarta Post, 4 January 2026). Zimbabwe brought its ban on lithium concentrate exports forward to February 2026 (Al Jazeera, 25 February 2026). Why it is ahead: These decisions set cobalt, nickel and lithium prices and China's input costs months before trade data shows it. Desk today: plans only. Sweep cluster: C (chokepoints).
7. **ITA-11. Pentagon Section 1260H list of Chinese military companies.** Firms the Pentagon says work with China's military. The June 2026 update added 65 entities, including Alibaba, Baidu and BYD (WilmerHale, 11 June 2026, TechCrunch, 8 June 2026), and law firms counted 188 listed companies after the 2026 updates (HSF Kramer). A ban on direct Pentagon contracts with listed firms took effect on 30 June 2026 (Federal News Network, July 2026). Why it is ahead: Being listed costs a firm US defence work and can scare off US partners, so the list moves Chinese tech and car stocks and shapes Beijing's counter-moves. Desk today: never. Sweep cluster: D (AI and chips).
8. **LOG-09. CBP Cargo Systems Messaging Service (CSMS) and the tariff schedule's chapter 99 codes.** The exact customs instructions that put a tariff into force: which product codes, which start date, which exemptions and how importers claim refunds. The chapter 99 codes carry every special duty. Why it is ahead: Headlines give the rate. CSMS gives the codes, dates and carve-outs that decide what is actually paid and collected. Desk today: seen second-hand. Sweep cluster: E (rule price).
9. **FIN-45. BoJ Summary of Opinions.** Unnamed views from each board member, published about a week after the meeting. It shows how many members lean toward the next hike before the vote. Why it is ahead: Counting hawkish and dovish lines gives the likely vote split at the next meeting, which moves the yen and JGB yields. Desk today: never. Sweep cluster: F (deciders' calendars).
10. **RUL-12. Federal Register public inspection (documents shown before they are published).** Executive orders, proclamations, tariff and sanctions notices and agency rules are filed here for public view before their official publication date, usually the business day before and sometimes several days before. Why it is ahead: The full text is public before the publication day. Watching it turns a surprise into a head start of a day or more. Desk today: never. Sweep cluster: F (deciders' calendars).
11. **FIN-43. PBoC daily yuan fixing against market estimates (CFETS).** The central rate the PBoC sets each morning. When the fixing is stronger or weaker than traders' model estimates (Reuters polls), Beijing is steering the yuan on purpose. Why it is ahead: The gap between the fixing and the estimate is Beijing's daily message on the currency, often around trade talks. Desk today: seen second-hand. Sweep cluster: I (China's quiet levers, a new cluster).
12. **FOO-11. China customs registrations for US food exporters (GACC).** Whether a US meat, dairy or seafood plant may ship to China. China let registrations for most US beef plants lapse in March 2025, and US beef sales to China fell (USDA FAS alert, Reuters, March 2025). Why it is ahead: A quiet lapse or renewal is a bargaining move that needs no announcement, and it shows up in this list first. Desk today: seen second-hand. Named in 16 files, mostly as China's customs agency in general. The registration list itself has not been read. Sweep cluster: I (China's quiet levers, a new cluster).

### Already read: the plumbing sets checked in pass 3

Pass 3 also checked the sets professional desks watch most closely in the money plumbing. The Desk already reads these from their own sources, so they are not gaps. The number is how many of the Desk's work files link the source.

- Treasury International Capital data (foreign holdings of Treasuries by country): 30 files.
- The Fed's weekly H.4.1 balance sheet, which also shows foreign official custody holdings, the FIMA repo line and central bank swap lines: 19 files.
- Japan's Ministry of Finance intervention records: 14 files.
- IMF currency composition of reserves (COFER): 2 files.
- Treasury's Exchange Stabilization Fund monthly statements (the Argentina swap line): 7 files.
- World Gold Council data, which includes central bank gold holdings compiled from IMF and national sources: 21 files.

### Two plain gaps the first list missed

The third pass also found two gaps that are not discreet at all: the EIA Weekly Petroleum Status Report (ENE-22) and the Fed's Senior Loan Officer Opinion Survey (FIN-55). The storyline proposal's expert prompts name both, but no round has read either. They are added as Tier 2.

### The other 36 new datasets (Tier 2 and Tier 3)

Found by: 1 = by decider, 2 = the owner's example, 3 = professional desks.

| ID | Tier | Dataset | Why it matters | Desk today | Found by |
|---|---|---|---|---|---|
| ENE-17 | 2 | DOE emergency orders that keep power plants running (Federal Power Act section 202(c)) | Orders that force power plants, mostly coal, to keep running past their planned closing date. DOE has renewed its order for the Campbell coal plant in Michigan again and again, into 2026 (order 202-26-16). Each order shows how tight the grid is in the government's own view, and who may end up paying. | never | 1 |
| ENE-18 | 2 | State lenders' commitments (DOE Loan Programs Office, EXIM, DFC) | Loans, guarantees and letters of interest for mines, plants and grids at home and abroad. EXIM sent a letter of interest for up to 120 million dollars for the Tanbreez rare earth project in Greenland (Reuters and the company's release, June 2025). Where Washington puts its own money shows which projects and countries it is backing before the deals are final. | read from the record. In part: one DFC release (the first investment of the US-Ukraine reconstruction fund) is read. EXIM and the DOE Loan Programs Office are not | 1, 2 |
| ENE-20 | 2 | Retail power prices and utility rate cases (EIA Electric Power Monthly, state utility commissions) | What households and firms pay for electricity by state, and the price rises utilities ask regulators for, months before bills change. Data centre demand reaches household bills through rate cases and capacity charges, so power prices can become a political issue before official inflation data shows it. | read from the record. In part: retail prices by state are read (EIA Electric Power Monthly table 5.6.A). Utility rate cases are not | 1 |
| ENE-21 | 2 | EIA company-level crude imports | Which US refiner imported which crude from which country each month. It shows, for example, when Venezuelan crude reaches US refineries under licence, and which firms change suppliers after tariffs or sanctions. | never | 2 |
| ENE-22 | 2 | EIA Weekly Petroleum Status Report | US crude and fuel stocks, refinery runs, imports, exports and implied demand. It is the fastest official read on US oil balances. | plans only. Named in the storyline proposal's expert prompts, never read in a round | 3 |
| FIN-42 | 2 | FinCEN special measures (section 311 and the FEND Off Fentanyl Act orders) | Orders that cut named foreign banks off from US dollar payments. In June 2025 FinCEN named three Mexican institutions (CIBanco, Intercam and Vector) under its new fentanyl power, the first use of that power (FinCEN and Treasury releases). It hits a country's banks without a tariff or a vote, so it shows how far Washington will push a government it is pressing. | seen second-hand | 1 |
| FIN-44 | 2 | China government bond quotas, issuance and land sale income (Ministry of Finance) | How much Beijing lets itself and local governments borrow (special treasury bonds and local special bonds), how fast they issue, and the land sale income that pays for local governments. Faster issuance is the first hard sign of stimulus, weeks before the growth data. | seen second-hand | 1 |
| FIN-46 | 2 | GPIF (Japan's public pension fund) allocation and results | How the world's largest pension fund splits money between Japanese and foreign bonds and stocks, and how close it is to its targets. A change in its target mix, or a large rebalance, moves yen and foreign bond demand for years. | never | 1, 3 |
| FIN-47 | 2 | RBI intervention and forward book (RBI Bulletin) | How many dollars the RBI bought or sold in spot and forward markets each month, and its outstanding forward position. A large short forward book is future pressure on the rupee and on India's reserves that the headline reserve number hides. | never | 1, 3 |
| FIN-49 | 2 | Bank of Korea intervention disclosures and National Pension Service currency hedging | The Bank of Korea publishes its net dollar buying or selling after the fact. The National Pension Service decides how much of its foreign assets to hedge and uses a currency swap line with the central bank. Pension hedging and the swap line decide how many dollars leave Korea at a time, which sets the won. | never | 1, 3 |
| FIN-50 | 2 | SNB intervention totals and weekly sight deposits | The Swiss National Bank's currency purchases or sales each quarter, and weekly sight deposits that hint at intervention in between. They show how hard the SNB leans against a strong franc, a safe-haven gauge. | never | 1, 3 |
| FIN-51 | 2 | Gold moving between countries (Swiss customs gold trade by country, Hong Kong gold exports to China) | Where gold bars go each month from the world's main refining hub. Swiss gold exports to the US fell 99 percent in August 2025 after the tariff shock, while exports to China rose 353 percent (Kitco, 19 September 2025). The flows show who is really buying gold, and in which country, weeks before the quarterly demand reports. | never | 2, 3 |
| FIN-53 | 2 | ICE Futures Europe Commitments of Traders and EU weekly position reports | Who holds Brent, gasoil, European gas (TTF) and other European contracts, split much like the CFTC report. Brent is the world's main oil price, so the US report alone misses much of the oil bet. | never | 3 |
| FIN-54 | 2 | FICC sponsored repo volumes (DTCC) | How much repo flows through FICC's sponsored service, the pipe many hedge funds use for Treasury trades. The SEC's clearing rule applies to cash Treasury trades from 31 December 2026 and to repo from 30 June 2027 (SEC page, reviewed 2 December 2026). A sudden fall in sponsored volumes can be an early sign that hedge funds are cutting leveraged Treasury trades. | seen second-hand | 3 |
| FIN-55 | 2 | Senior Loan Officer Opinion Survey (SLOOS) | Whether banks are tightening or easing loan standards, and seeing more or less loan demand, by loan type. Tighter lending standards usually come before slower borrowing and hiring. | plans only. Named in the storyline proposal's expert prompts and the 2008 case study, never read in a round | 3 |
| FOO-12 | 2 | China state reserve purchases and auctions (Sinograin, National Food and Strategic Reserves Administration) | When Beijing's reserves buy or sell soybeans, corn, wheat, pork or metals. Reserve buying of US soybeans, or sales that make room for them, shows whether China is keeping a trade deal before the monthly customs data. | plans only | 1, 2 |
| FOO-13 | 2 | USDA attache reports (GAIN) | Reports from US agricultural staff in embassies on crops, stocks, rules and trade, often with local numbers not published in English elsewhere. Reports from China, Brazil and India often show a policy or crop change before the official data. | never | 3 |
| GEO-15 | 2 | War Powers reports to Congress (48-hour letters and the June and December consolidated reports) | The President's letter after sending forces into hostilities, with the legal basis, place and scope, plus consolidated reports that list where US forces are deployed. The letter of 5 January 2026 reported the strikes in Venezuela on 3 January 2026 (House Document 119-124). A dated, signed record of each escalation step and of where forces sit, in the government's own words. | never. Hand check: the links the scan found are other congressional documents (House Document 110-49 and Senate Document 117-9), not War Powers reports | 1, 2 |
| GEO-18 | 2 | Cuba's power and visitor gauges (Union Electrica daily shortfall notes, ONEI visitor arrivals) | The state power company posts the expected gap between power demand and supply each day, and the statistics office reports visitor arrivals each month. Together they measure the pressure on Cuba's economy, which decides how much a deal, or more pressure, is worth to each side. | never | 1, 2 |
| GEO-19 | 2 | Greenland and Denmark records (mineral licences, Greenland government decisions, Danish Arctic defence packages) | Who holds licences for rare earths, uranium and other metals in Greenland, the Greenland government's decisions, and Denmark's Arctic defence spending packages. Licences, vetoes and defence money are the real moves behind the Greenland headlines, and each is dated and public. | never | 1, 2 |
| GEO-20 | 2 | UN Security Council documents and sanctions committee lists | Letters, draft resolutions, vetoes, sanctions lists and expert panel reports. UN sanctions on Iran returned through the snapback process on 28 September 2025 (NPR, 28 September 2025). Letters to the Council often state a government's legal case before it acts, and sanctions lists bind every UN member, China included. | never | 1, 2 |
| GEO-21 | 2 | Tanker and airlift flights (public flight-tracking data) | Air refuelling tankers and heavy transport planes broadcast their positions, and public sites map them. A surge of tankers or transport planes toward a region is a costly move that is hard to hide. | seen second-hand | 2 |
| GEO-22 | 2 | Night lights from space (NASA Black Marble) | Night light levels over cities, ports and factories, from satellite. It checks blackouts, for example in Cuba, and activity where official numbers are missing or late. | plans only | 2, 3 |
| HEA-12 | 2 | Medicare Advantage Star Ratings and risk adjustment audits (RADV) | Star Ratings decide bonus payments to health insurers. CMS said on 21 May 2025 that it would audit every eligible Medicare Advantage contract each payment year (CMS press release). Both move insurer profits more than most headlines, and their dates are known in advance. | plans only | 1 |
| ITA-12 | 2 | China's quiet tools against single firms (Cyberspace Administration summons, security reviews, customs checks) | Security interviews, reviews and customs checks aimed at named foreign firms. The Cyberspace Administration summoned Nvidia on 31 July 2025 over its H20 chip (People's Daily, 31 July 2025). These moves need no law or list, so they are Beijing's fastest and cheapest bargaining chips. | never | 1, 2 |
| ITA-13 | 2 | Chipmaking tool and chip trade by origin (HS 8486 and 8542) | How many chipmaking machines China imports from the Netherlands and Japan each month, and its chip imports. Buying surges come before new export controls, and the Dutch and Japanese mirror data still work when China's customs site is hard to reach. | plans only | 2, 3 |
| ITA-14 | 2 | Southeast Asia server and chip trade (Malaysia, Thailand, Vietnam) | Monthly trade in servers (HS 8471) and chips (HS 8542) from the countries that now assemble many AI servers. It shows where AI hardware is going and can reveal unusual routes before US data does. | read from the record. In part: DOSM is read often for Malaysia's GDP, wages and trade totals, but not the monthly server and chip lines | 3 |
| LOG-10 | 2 | UFLPA Entity List (forced labour import bans) | Companies whose goods are presumed made with forced labour and are stopped at the US border. Additions often hit Chinese suppliers of batteries, solar parts, aluminium, textiles and food. One line on the list can cut a supplier out of US trade with no tariff and no trial. | never | 1 |
| LOG-11 | 2 | Mirror trade checks (both sides of the same trade) | What one country says it exported compared with what the partner says it imported. Traders told Reuters in November 2025 that surging Chinese imports labelled as Indonesian crude were rebranded Iranian oil (Reuters via Pakistan Today, 21 November 2025), a gap that mirror checks can test. Gaps reveal rerouting and relabelling without any leak. | seen second-hand | 2, 3 |
| LOG-12 | 2 | War-risk insurance listed areas (Lloyd's Market Association Joint War Committee) | The list of sea areas where ships need extra war-risk cover. Insurers change it only when they see real risk, so each change is a dated, costly signal that raises shipping costs on that route. | seen second-hand | 2, 3 |
| MFG-13 | 2 | Pentagon budget justification books and reprogramming actions | The line-by-line budget, including how many missiles, shells, ships and aircraft each service plans to buy each year, and the requests to move money between accounts during the year. A jump in munitions quantities or an urgent money transfer is a costly written signal of what the military expects to need. | never | 1, 2 |
| MFG-14 | 2 | Contract notices before awards (SAM.gov pre-solicitations, sources sought, special notices) | What agencies plan to buy before they buy it: market research notices, draft requirements and notices of intent to award without competition. Plans show up months before a contract announcement, for example for munitions, border work or energy. | never | 1, 3 |
| MFG-15 | 2 | National Defense Stockpile plans (DLA Strategic Materials Annual Materials Plan) | Which materials the US plans to buy into, or sell from, its strategic stockpile each fiscal year, with maximum quantities. A new buy line for a metal China controls is a written sign of a supply fear before any crisis. | never | 1, 2 |
| RUL-13 | 2 | National emergency declarations and yearly continuations | Every new national emergency and each yearly notice that keeps an old one in force. Most US sanctions programmes rest on one. The legal base appears before, or together with, the first order that uses it, and it names the country or problem. | seen second-hand | 1 |
| RUL-14 | 2 | Section 232 inclusion requests (adding steel and aluminium products to the tariff list) | Firms ask Commerce to add products that contain steel or aluminium to the Section 232 tariffs. Each window can end with a new list of taxed products (Federal Register, 2 May and 17 September 2025). The requests are public before the decision, so the next products to be taxed can be seen in advance. | plans only | 1 |
| TEL-05 | 3 | Device filings before launch (FCC equipment authorisations and experimental licences, USPTO trademarks) | New phones, chips, satellites and radios need FCC approval before sale, firms test under experimental licences, and trademark filings often name a product before launch. Product plans show up in filings weeks or months before launch events. | never | 3 |

### What changes

- The first data sweep (section 11, decision 3) gains the 12 new Tier 1 datasets: cluster A (positioning) gets FIN-52 and FIN-48, B (footprints) gets GEO-16 and GEO-17, C (chokepoints) gets MFG-16 and ENE-19, D (AI and chips) gets ITA-11, E (rule price) gets LOG-09, F (deciders' calendars) gets RUL-12 and FIN-45, and a new cluster I, China's quiet levers, gets FOO-11 and FIN-43, with ITA-12 and FOO-12 from Tier 2.
- The footprint sets (GEO-15, GEO-16, GEO-17, GEO-21, MFG-13, MFG-14 and MFG-15) feed the escalation ladders of the storyline proposal (idea 4.6). China's quiet levers and the state lenders (ENE-18) feed the leverage map.
- Access: most second-pass sources are public pages. Chinese sites (customs registrations, CFETS, the finance ministry, the cyberspace regulator and the state reserves) go through the owner's browser, with the Gemini fallback of PLAN 8.7 step 3b when a page will not open. The host request for this machine now also lists www.federalregister.gov, www.govinfo.gov, www.eia.gov, www.boj.or.jp and pddata.dtcc.com.
- Nothing here needs a new decision from the owner beyond section 11.

### Sources checked for the second pass (2 January 2027)

- govinfo, House Document 119-124, War Powers letter of 5 January 2026 on the strikes in Venezuela of 3 January 2026: https://www.govinfo.gov/content/pkg/CDOC-119hdoc124/html/CDOC-119hdoc124.htm (opened)
- Federal Register, 24 November 2025 (Cartel de los Soles designation): https://www.govinfo.gov/content/pkg/FR-2025-11-24/html/2025-20750.htm
- Al Jazeera, US doubles reward for arrest of Maduro to 50 million dollars, 8 August 2025: https://www.aljazeera.com/news/2025/8/8/us-doubles-reward-for-arrest-of-venezuelas-president-maduro-to-50m
- USNI News, Hegseth orders USS Gerald R. Ford to US Southern Command, 24 October 2025: https://news.usni.org/2025/10/24/hegseth-orders-uss-gerald-r-ford-to-u-s-southern-command
- FinCEN, orders under the new fentanyl authority, June 2025: https://www.fincen.gov/news/news-releases/treasury-issues-unprecedented-orders-under-powerful-new-authority-counter
- WilmerHale, Pentagon adds 65 new entities to the 1260H list, 11 June 2026: https://www.wilmerhale.com/en/insights/client-alerts/20260611-pentagon-adds-65-new-entities-to-the-1260h-list-of-chinese-military-companies
- TechCrunch, Pentagon says Alibaba, Baidu, BYD and Unitree support China's military, 8 June 2026: https://techcrunch.com/2026/06/08/pentagon-says-alibaba-baidu-byd-and-unitree-support-chinas-military/
- HSF Kramer, 1260H list expanded to 188 companies, 2026: https://www.hsfkramer.com/notes/sanctions/2026-posts/us-department-of-war-expands-section-120h-list-to-188-chinese-military-companies
- Federal News Network, DoD issues guidance as ban on Chinese companies takes effect, July 2026: https://federalnewsnetwork.com/defense-main/2026/07/dod-issues-guidance-as-ban-on-chinese-companies-takes-effect/
- CBP, Cargo Systems Messaging Service bulletin (example): https://content.govdelivery.com/accounts/USDHSCBP/bulletins/42bf8f9
- Department of Energy, order 202-26-16 (Campbell plant): https://www.energy.gov/documents/order-no-202-26-16-campbell
- Nasdaq, Critical Metals secures 120 million dollar letter of interest from EXIM for Tanbreez, June 2025: https://www.nasdaq.com/articles/critical-metals-corp-secures-120-million-letter-interest-exim-bank-tanbreez-project
- USDA FAS, China exporter alert on customs establishment registrations: https://www.fas.usda.gov/data/china-exporter-alert-lack-response-china-customs-establishment-registrations-creates
- New Straits Times (Reuters), US meat exports at risk as China lets registrations lapse, March 2025: https://www.nst.com.my/amp/business/corporate/2025/03/1189387/us-meat-exports-risk-china-lets-registrations-lapse
- People's Daily, China's cyberspace watchdog summons Nvidia over H20 chip security risks, 31 July 2025: https://en.people.cn/n3/2025/0731/c90000-20347686.html
- Focus Taiwan, central bank net dollar purchases in 2025, 28 March 2026: https://focustaiwan.tw/business/202603280007 (opened)
- Bloomberg, Taiwan insurers cut FX hedging to lowest since at least 2020, 27 January 2026: https://www.bloomberg.com/news/articles/2026-01-27/taiwan-insurers-cut-fx-hedging-to-lowest-since-at-least-2020
- Kitco, Swiss gold exports to the US fall 99 percent in August, rise 353 percent to China, 19 September 2025: https://www.kitco.com/news/article/2025-09-19/swiss-gold-exports-us-fall-99-august-rise-353-china-after-tariff-shock
- BAZG, Swiss foreign trade statistics for gold, silver and coins: https://www.bazg.admin.ch/en/swiss-foreign-trade-statistics-gold-silver-and-coins
- IEA policy database, DRC ARECOMS Decision 004/2025 (cobalt quota system): https://www.iea.org/policies/29138-drc-arecoms-decision-no-0042025-cobalt-quota-system
- Argus, Indonesia to cut nickel mining quota in 2026: https://www.argusmedia.com/en/news-and-insights/latest-market-news/2787275-indonesia-to-cut-nickel-mining-quota-in-2026
- Jakarta Post, Vale Indonesia halts mining amid delayed 2026 output approval, 4 January 2026: https://www.thejakartapost.com/business/2026/01/04/vale-indonesia-halts-mining-amid-delayed-2026-output-approval
- Al Jazeera, Zimbabwe imposes ban on exports of all raw minerals and lithium concentrate, 25 February 2026: https://www.aljazeera.com/news/2026/2/25/zimbabwe-imposes-ban-on-exports-of-all-raw-minerals-and-lithium-concentrate
- Federal Register, Section 232 inclusions, 2 May 2025 and 17 September 2025: https://www.govinfo.gov/content/pkg/FR-2025-05-02/html/2025-07676.htm and https://www.govinfo.gov/content/pkg/FR-2025-09-17/html/2025-18008.htm
- CMS, aggressive strategy to accelerate Medicare Advantage audits, 21 May 2025: https://www.cms.gov/newsroom/press-releases/cms-rolls-out-aggressive-strategy-enhance-and-accelerate-medicare-advantage-audits
- NPR, UN sanctions on Iran return, 28 September 2025: https://www.npr.org/2025/09/28/nx-s1-5555869/un-sanctions-iran
- SEC, Treasury clearing implementation, reviewed 2 December 2026: https://sec.gov/featured-topics/treasury-clearing-implementation (opened)
- Pakistan Today (Reuters), China's surging Indonesian crude imports mask Iranian shipments, traders say, 21 November 2025: https://profit.pakistantoday.com.pk/2025/11/21/chinas-surging-indonesian-crude-imports-mask-iranian-shipments-traders-say/

## 13. First data sweep results (REQ-039)

Round 37 (2 January 2027) ran the first data sweep of section 11, decision 3, after the owner said to go ahead. It read clusters A to D, then what this machine can reach of E, F, G and I, and the section 12 Tier 1 datasets. Every number went into a new table, vault/data/readings.csv, with the record file and the exact cell it came from (decision D-37-01). The round's files are in round37/: BRIEF_R37.md (what was read, in plain words), five claim tables, VERIFY_R37.md (59 checks) and REDTEAM_R37.md (42 findings).

### The short answer

- 126 readings from 63 records, 13 of them from a second pass and 32 from a browse pass in the owner's browser, both the same day (below). 36 records came straight from the publishers' own APIs and files, 22 through a web reader and 5 in the owner's browser. 109 of the 126 readings rest on the record itself or an official page about it.
- 36 of the 220 datasets have a reading. 29 were read from the record (25 Tier 1) and 7 only through news or specialist reports (all Tier 1). The 7 stay second-hand at T4 (T3 for prices) until their records are read (D-37-02).
- With the earlier rounds, about 43 of the 68 Tier 1 datasets have now been read from their own source at least once: the 18 the scan found before the sweep and the 25 read in it.

### Read from the record (29 datasets)

| cluster | datasets | what the record shows (selected, dated) |
|---|---|---|
| A positioning | FIN-01, FIN-02 (CFTC), FIN-13, FIN-14, FIN-54 (OFR), FIN-29 (Japan MOF), FIN-48 (Taiwan's central bank) | 28 December 2026: leveraged funds net short Treasury futures worth 893.3 billion dollars of bonds, and the most short in 10-year note futures in 156 reports. Japanese residents net sellers of foreign long-term bonds in 2026 (5.8 trillion yen to 19 December). Taiwan's central bank net sales of dollars in 2026 Q1 and Q2 |
| B footprints | GEO-02 (travel advisories), GEO-03 (FAA notices), GEO-06 (IAEA), GEO-16 (terror designations), LOG-03 (JMIC's advisory, browse pass) | 8 designation notices in 2026. Cuba at Level 3 on 28 December. The newest FAA notice found for Venezuela expired in February 2026, so the one in force is not known. JMIC rates the Strait of Hormuz severe on 31 December 2026 and counts 22 vessels struck there in December |
| C chokepoints and energy | ENE-02 (EIA-930), ENE-07 (SPR), ENE-22 (EIA weekly stocks), LOG-01 (IMF PortWatch, second pass), ENE-08 (OPEC's own output table, browse pass) | The oil reserve at 255.7 million barrels in the week to 25 December, down 17.7 million in five weeks. US power demand up 2.6% in 2026. About 3.0 ships a day through the Strait of Hormuz from 1 to 27 December 2026, against 78.2 a day in February 2026 (PortWatch counts ships by their location signals). OPEC's crude output 27.663 million barrels a day in November 2026, and its forecast demand for OPEC and partner crude 43.9 in 2027 |
| D AI and chips | ITA-01 (TSMC's own release, then MOPS in the browse pass), ITA-03 (Taiwan export orders), ITA-11 (1260H list) | Three court-ordered removals from the 1260H list (WuXi AppTec, Novogene, CXMT). TSMC's November revenue up 63.5% on a year. Six AI server and chip firms on MOPS up 66.4% together in November |
| E to I | RUL-12 (public inspection), LOG-09 (CBP messages), FIN-45 (BoJ), FIN-55 (loan survey), RET-05 (import prices), FIN-24 (household debt), FOO-01 (WASDE), FIN-43 (the yuan fixing from CFETS, second pass), FOO-11 (China's beef plant register, browse pass) | The Bank of Japan at around 1.5% from 21 December, with one opinion citing a risk to US AI investment after the midterms. Import prices up 9.7% on a year in November. The yuan fixing at 6.6988 per dollar on 31 December 2026, 4.69% lower over the year. 702 valid US beef registrations in China's register on 2 January 2027, 41 with imports suspended |

### Only through reports so far (7 datasets)

ENE-19 (Aramco's selling prices, through Argaam, because Aramco posts no public table), GEO-04 (China's sea warnings), GEO-05 (Taiwan's PLA count), GEO-17 (carrier positions, a specialist tracker), ITA-02 (Korea's exports), ITA-07 (MOFCOM's lists) and MFG-16 (the cobalt and nickel quotas). FIN-43 moved to the record in the second pass, and only its gap to traders' estimates is still second-hand. ENE-08, FOO-11 and LOG-03 moved to the record in the browse pass.

### Second pass (2 January 2027, REQ-039)

After the first pass the owner allowed seven more sites. All seven opened from this machine, and the Desk read four records from them (decision D-37-05):

- IMF PortWatch's daily ship counts at eight chokepoints, data to 27 December 2026. The Strait of Hormuz averaged 3.0 ships a day from 1 to 27 December 2026 (0.8 tankers), against 78.2 a day in February 2026 and 54.8 in the same days of December 2025. PortWatch counts ships by their location signals (AIS), so ships with the signal off are missed. UKMTO's figure for 10 to 16 December was about 80 percent below pre-war levels, a smaller fall, and the Desk shows both. Bab el-Mandeb was at 27.9 a day against 31.9 a year earlier, the Cape of Good Hope at 70.0 against 83.9 and the Malacca Strait at 218.4 against 242.2.
- CFETS's own table of the yuan fixing: 6.6998 yuan per dollar on 30 December 2026 (the figure the news report gave) and 6.6988 on 31 December, the strongest of 2026, down 4.69% from 7.0288 a year earlier.
- The Fed's own H.4.1 release of 31 December 2026: repo with foreign official accounts at 0, which backs the No score for P5-42.
- The Taiwan central bank's page, saved as a file, matching the four quarterly figures read earlier.

UKMTO's alert data (a Cloudflare check on its scripts) and China's customs register (a search run through scrambled code) were not read in the second pass. Both went to the owner's browser (BLK-058, BLK-059) and were read there the same day (browse pass below).

### Browse pass (2 January 2027, REQ-039)

The owner then asked the Desk to use their browser for the pages this machine cannot read. All five rows of browse list pass 5 were read in the owner's Chrome, adding 32 readings from 5 records (decision D-37-06). No sign-in, payment or new terms were used.

- LOG-03, JMIC's advisory of 31 December 2026 (through UKMTO): the Strait of Hormuz severe, Bab el-Mandeb and the southern Red Sea substantial, 22 vessels struck in the strait in December, and 157 US-facilitated Hormuz transits over 27 to 30 December (about 39 a day) against a 2025 baseline of about 138 a day. S&P's ship data showed no cargo ship outside the US scheme crossing from 24 to 30 December, and one tanker on 24 December.
- ENE-08, OPEC's own December report (its public report pages, checked against the PDF the owner uploaded): OPEC crude output 27.663 million barrels a day in November 2026 (Saudi Arabia 9.502, Iran 1.869, Iraq 4.638), OPEC and partners 41.45, and a forecast demand for their crude of 43.9 in 2027.
- ENE-19, Aramco's selling prices: Aramco posts no public table, so Argaam's tables were read. Arab Light to Asia minus 8.00 against Oman/Dubai for January 2027, 1.00 lower than December. Still second-hand.
- ITA-01, MOPS's November revenue table (the exchange's archive host): Hon Hai, Quanta, Wistron, Wiwynn, MediaTek and ASE together 2,530 billion New Taiwan dollars, up 66.4% on a year, with TSMC's row matching its own release.
- FOO-11, China's register of overseas food makers: 744 US beef rows, 702 valid, 41 with imports suspended and 1 cancelled. The first valid ones expire on 10 January 2027, 40 in 2027. 77 were registered on 15 May 2026.
- An AI chat answer that the owner shared on the same Taiwanese firms had 3 wrong figures against MOPS, which shows why such answers stay leads (VERIFY_R37 VF-55, D-BRW-04).

The JMIC and OPEC PDFs and the register's row list are kept in the project's private folder, not in the public repo, because of the publishers' terms.

### What the scan says now

tools/data_audit.py was run again after the sweep, once more after the second pass (engine/scorecards/DATA_AUDIT_2027-01-02_R37.json) and again after the browse pass (engine/scorecards/DATA_AUDIT_2027-01-02_R37_browse.json). It sorts by keywords and links, so it is a guide, not a count.

| result | before the sweep | after the first pass | after the second pass | after the browse pass |
|---|---|---|---|---|
| Read from the record | 46 | 61 | 63 | 64 |
| Seen second-hand | 82 | 86 | 85 | 84 |
| Named only in plans | 34 | 30 | 29 | 29 |
| Never touched | 58 | 43 | 43 | 43 |
| Tier 1 never touched | 17 | 3 | 3 | 3 |

Hand checks of the scan's moves. Seven datasets show as second-hand although the Desk read the record through an official twin the scan does not know: EIA-930 and the weekly petroleum tables (EIA's own data pages), the terror designations, the 1260H list and the public inspection desk (the Federal Register and govinfo), the loan survey (FRED) and WASDE (USDA's own text file). Four show as read although they are not, or only in part: DSCA (a stale copy was rejected), visa rules (the travel advisory page matched the pattern), DTCC (a reach check only) and Taiwan's monthly revenue (TSMC only, MOPS refused). In the second pass the scan moved three datasets. FIN-43 (the yuan fixing) moved to read from the record, which is right. LOG-03 (maritime security advisories) also moved to read from the record, which is wrong: only UKMTO's address is now in the reach map and the browse list, and its data was not read. LOG-02 (the Panama and Suez canals) moved from plans to second-hand, because the PortWatch rows name both canals. LOG-01 (PortWatch) still shows as second-hand although its data was read from the record, because the scan does not know PortWatch's data host. In the browse pass the scan moved ENE-08 (OPEC's report) to read from the record, which is right. LOG-03 and ITA-01 now show as read from the record and are right, because JMIC's advisory and the MOPS table were read. FOO-11 (China's beef plant register) still shows as second-hand although the register was read, because the scan does not know the register's host.

### Still not read, and why

- Tier 1 never touched: ITA-05 (US trade by product code, the Census API needs a free key), RUL-08 (Violation Tracker) and LAB-02 (WARN layoff notices).
- Refused by the site: MOPS (a security refusal page), OPEC (HTTP 403), the bot check on www.cftc.gov. MOPS and OPEC's report were read in the owner's browser in the browse pass. Aramco posts no public price table, so its prices come through Argaam and stay second-hand.
- Need a free key: the EIA API and the Census trade API. Keys are the owner's own sign-up (D-37-03).
- Not on this machine's allowed list: Taiwan's defense ministry, Korea's trade ministry and customs service, and the Census business survey. The Federal Reserve Board, PortWatch's data, Taiwan's central bank, UKMTO, the fixing page and China's customs register were allowed on 2 January 2027 (second pass above).
- Open but not readable from this machine: UKMTO's alert data and China's customs register. Both were read in the owner's browser in the browse pass (BLK-058 and BLK-059 are closed).

### What changes

- The Vault now has a node for every catalog dataset, linked to its readings, so the Vault can be asked what the Desk last read for each one.
- The storyline's first issue (REQ-036) can start from these readings once the owner says go.
- The next sweep reads the records behind the 10 second-hand datasets, the three never-touched Tier 1 datasets, and the January releases named in section 8.

## Sources checked for this audit

- CFTC, Traders in Financial Futures, futures only, positions as of 16 Dec 2026: https://www.cftc.gov/files/dea/cotarchives/2026/futures/financial_lf121626.htm (read 1 Jan 2027)
- Mondo Visione, CFTC to resume publishing COT reports, 18 Nov 2025: https://mondovisione.com/media-and-resources/news/cftc-to-resume-publishing-cot-reports-wednesday-the-agency-also-announced-a-c-20251118/
- BLS, 2025 shutdown impact on the CPS: https://www.bls.gov/cps/methods/2025-federal-government-shutdown-impact-cps.htm (read 1 Jan 2027)
- BLS, 2025 shutdown impact on the CPI: https://www.bls.gov/cpi/additional-resources/2025-federal-government-shutdown-impact-cpi.htm
- BLS, preliminary benchmark, 9 Sep 2025: https://www.bls.gov/news.release/archives/prebmk_09092025.htm
- BLS, preliminary benchmark, 28 Aug 2026: https://www.bls.gov/news.release/archives/prebmk_08282026.htm (read 1 Jan 2027)
- OFR blog, 19 Aug 2026 (title only): https://www.financialresearch.gov/the-ofr-blog/2026/08/19/hedge-funds-cash-treasury-holdings/
- Al Jazeera, US warns civilian flights as military activity around Venezuela increases, 22 Nov 2025: https://www.aljazeera.com/news/2025/11/22/us-warns-civilian-flights-as-military-activity-around-venezuela-increases
- Al Jazeera, How a 95 percent drop in Hormuz traffic changed global shipping, 27 Aug 2026: https://www.aljazeera.com/news/2026/08/27/how-a-95-percent-drop-in-hormuz-traffic-changed-global-shipping (read 1 Jan 2027)
- CBS News, NOAA ending its billion-dollar disasters database: https://www.cbsnews.com/news/noaa-ending-billion-dollar-disasters-database
- EJI, USDA report on hunger in the US is terminated: https://eji.org/news/usda-report-on-hunger-in-the-u-s-is-terminated/
- CMS, 2027 Medicare Advantage and Part D Advance Notice fact sheet, 26 Jan 2026: https://www.cms.gov/newsroom/fact-sheets/2027-Medicare-advantage-part-d-advance-notice
- Norton Rose Fulbright, Supreme Court overturns IEEPA tariffs, Feb 2026: https://www.nortonrosefulbright.com/en-us/insights/publications/2026/02/potential-refunds-us-supreme-court-overturns-ieepa-tariffs
- OPIS, PJM's 2028/2029 capacity auction clears at price cap for third time: https://www.opis.com/resources/energy-market-news-from-opis/pjms-2028-2029-capacity-auction-clears-at-price-cap-for-third-time/
- KFF, ACA marketplace enrollment is down by 3 million: https://www.kff.org/quick-insights/aca-marketplace-enrollment-is-down-by-3-million-after-big-jump-in-premium-payments/
- Bloomberg, Tricolor bankruptcy, 17 Sep 2025, and PrimaLend bankruptcy, 22 Oct 2025: https://www.bloomberg.com/news/articles/2025-09-17/tricolor-bankruptcy-subprime-auto-lender-s-collapse-fuels-asset-fight and https://www.bloomberg.com/news/articles/2025-10-22/subprime-lender-primalend-enters-bankruptcy-after-bond-default
- Federal Register, notice of modification of the Section 301 maritime action, 13 Nov 2025: https://www.federalregister.gov/documents/2025/11/13/2025-19873/notice-of-modification-of-section-301-action-chinas-targeting-of-the-maritime-logistics-and
- Desk reach map, tested 24 Dec 2026: vault/reach.json. Desk record R24A-30 (claims.json)

## Appendix: all 220 datasets

Status from the scan of 2 January 2027. The first 172 are from the first pass, grouped by theme. The 48 from the second pass are listed together at the end. "Hand check" notes are added for Tier 1 datasets counted as read.

### Financial services, money and markets

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| FIN-01 | 1 | Commitments of Traders, legacy and disaggregated (commodities) | CFTC, weekly, Friday 15:30 New York for Tuesday positions | seen second-hand | Leverage map, crowd lens, waypoints | cloud API (publicreporting.cftc.gov), host must be allowed |
| FIN-02 | 1 | Traders in Financial Futures (TFF) | CFTC, weekly, with the COT | seen second-hand | Balance sheet lens, crowd lens, rates and dollar calls | cloud API (publicreporting.cftc.gov), host must be allowed |
| FIN-03 | 2 | Bank Participation Report | CFTC, monthly | never | Leverage map for metals squeezes | cloud page, host must be allowed |
| FIN-04 | 3 | Commodity index traders supplement and weekly swaps report | CFTC, weekly | never | Crowd lens | cloud page, host must be allowed |
| FIN-05 | 2 | LME Commitments of Traders and large position banding | London Metal Exchange, weekly and daily | never | Chokepoint lens for metals | owner's Chrome (LME site), free registration may be needed |
| FIN-06 | 2 | Exchange margin changes (CME Clearing, ICE, SHFE advisories) | CME Group, ICE, Shanghai Futures Exchange, as issued | read from the record | Crowd lens, escalation ladders in metals | cloud page, host must be allowed |
| FIN-07 | 1 | Treasury auction results with bidder shares and tails | Treasury (TreasuryDirect, Fiscal Data), every auction | read from the record. Read (Fiscal Data auctions, TreasuryDirect) | Balance sheet lens, waypoints | cloud API (Fiscal Data auctions), host must be allowed |
| FIN-08 | 2 | Investor class auction allotments | Treasury, monthly | seen second-hand | Balance sheet lens | cloud page, host must be allowed |
| FIN-09 | 1 | Quarterly Refunding (statement, borrowing estimates, TBAC charge and financing tables) | Treasury and the Treasury Borrowing Advisory Committee, quarterly, early Feb, May, Aug, Nov | seen second-hand | Decider map for the Treasury, waypoints | cloud page, host must be allowed |
| FIN-10 | 1 | Daily Treasury Statement detail: customs duties and tax deposits | Treasury (Fiscal Data), daily | read from the record. In part: the TGA line is read, the daily customs duties line is not | Decider follow-through, rule price of tariffs | cloud API (Fiscal Data), host must be allowed |
| FIN-11 | 2 | Monthly Treasury Statement and CBO Monthly Budget Review | Treasury and CBO, monthly | read from the record | Balance sheet lens | cloud API, host must be allowed |
| FIN-12 | 2 | NY Fed Primary Dealer Statistics | Federal Reserve Bank of New York, weekly, Thursday | seen second-hand | Balance sheet lens, physical limits of the plumbing | cloud API (markets.newyorkfed.org), host must be allowed |
| FIN-13 | 1 | OFR repo market data (DVP, GCF, tri-party) and the Short-term Funding Monitor | Office of Financial Research, daily | seen second-hand | Physical limits of the plumbing, waypoints | cloud API (data.financialresearch.gov), host must be allowed |
| FIN-14 | 1 | OFR Hedge Fund Monitor (Form PF aggregates) | Office of Financial Research, from SEC Form PF, quarterly | seen second-hand | Balance sheet lens, high-impact long shots | cloud page, host must be allowed |
| FIN-15 | 2 | OFR Money Market Fund Monitor (from N-MFP) | Office of Financial Research, from SEC Form N-MFP, monthly | seen second-hand | Balance sheet lens | cloud page, host must be allowed |
| FIN-16 | 1 | FINRA margin statistics (customer margin debt) | FINRA, monthly | read from the record. Read once (Round 9), not tracked since | Crowd lens, high-impact long shots | cloud page, host must be allowed |
| FIN-17 | 3 | FINRA short interest and Reg SHO short volume | FINRA, twice a month, daily | plans only | Crowd lens | cloud page, host must be allowed |
| FIN-18 | 2 | SEC Form 13F holdings | SEC EDGAR, quarterly, 45 days after quarter end | seen second-hand | Decider map for large investors | EDGAR: needs the owner's yes (the Desk rule allows EDGAR for BLK-050 only) |
| FIN-19 | 2 | SEC Form 4 insider trades and 13D/13G stakes | SEC EDGAR, daily | seen second-hand | Costly moves as signals | EDGAR: needs the owner's yes |
| FIN-20 | 2 | FDIC Quarterly Banking Profile | FDIC, quarterly | seen second-hand | Balance sheet lens | cloud page, host must be allowed |
| FIN-21 | 3 | FFIEC Call Reports, bank by bank | FFIEC, quarterly | seen second-hand | Dot-finder | cloud page, host must be allowed |
| FIN-22 | 2 | Federal Home Loan Bank advances | FHLBank Office of Finance, quarterly | seen second-hand | Balance sheet lens | cloud page, host must be allowed |
| FIN-23 | 2 | Senior Credit Officer Opinion Survey (SCOOS) | Federal Reserve Board, quarterly | never | Balance sheet lens | cloud page, host must be allowed |
| FIN-24 | 1 | NY Fed Household Debt and Credit Report | Federal Reserve Bank of New York, quarterly | seen second-hand | Crowd lens for households, waypoints | cloud page, host must be allowed |
| FIN-25 | 3 | Fed G.19 consumer credit | Federal Reserve Board, monthly | read from the record | Waypoints | cloud page, host must be allowed |
| FIN-26 | 2 | NY Fed Survey of Consumer Expectations | Federal Reserve Bank of New York, monthly | never | Crowd lens | cloud page, host must be allowed |
| FIN-27 | 2 | Life insurers' private credit and offshore reinsurance data | NAIC, Bermuda Monetary Authority, Fed FSR, annual and quarterly | seen second-hand | High-impact long shots, dot-finder | cloud page, host must be allowed |
| FIN-28 | 2 | Stablecoin reserve reports | Issuers, under the GENIUS Act monthly disclosure rules, monthly | read from the record | Balance sheet lens | cloud page, host must be allowed |
| FIN-29 | 1 | Japan MOF weekly international transactions in securities | Japan Ministry of Finance, weekly, Thursday | seen second-hand | Balance sheet lens, currency calls | cloud page (mof.go.jp), host must be allowed |
| FIN-30 | 2 | JGB auction results (20, 30 and 40 year) | Japan Ministry of Finance, each auction | read from the record | Waypoints | cloud page, host must be allowed |
| FIN-31 | 2 | BoJ Tankan survey | Bank of Japan, quarterly (early Apr, Jul, Oct, mid-Dec) | never | Decider map for the BoJ | cloud page, host must be allowed |
| FIN-32 | 3 | JPX trading by investor type | Japan Exchange Group, weekly | seen second-hand | Crowd lens | cloud page, host must be allowed |
| FIN-33 | 3 | ECB TARGET balances | European Central Bank, monthly | seen second-hand | High-impact long shots | cloud API (data-api.ecb.europa.eu), host must be allowed |
| FIN-34 | 1 | China SAFE bank FX settlement and the state banks' footprints | State Administration of Foreign Exchange, monthly | read from the record. In part: SAFE reserve pages are read, the FX settlement tables are not | Decider map for Beijing, currency calls | cloud page, host must be allowed (Chinese site) |
| FIN-35 | 2 | China total social financing, new yuan loans, M1 and M2 | People's Bank of China, monthly | read from the record | Flows lens | cloud page, host must be allowed (Chinese site) |
| FIN-36 | 3 | Stock Connect southbound and northbound flows | HKEX, daily | seen second-hand | Crowd lens | cloud page, host must be allowed |
| FIN-37 | 2 | BIS international banking and debt securities statistics | Bank for International Settlements, quarterly | seen second-hand | Balance sheet lens | cloud API (BIS was down on 24 Dec) |
| FIN-38 | 2 | BIS Triennial Survey of FX turnover | Bank for International Settlements, every three years (2025 survey published in late 2025) | seen second-hand | History and base rates lens | cloud page |
| FIN-39 | 2 | COMEX and LBMA vault stocks, and EFP premiums | CME Group and LBMA, daily and monthly | seen second-hand | Physical limits lens | LBMA blocks this machine (owner's Chrome), CME page host must be allowed |
| FIN-40 | 3 | Shanghai Gold Exchange withdrawals and premiums, SHFE stocks | SGE and SHFE, weekly | seen second-hand | Physical limits lens | owner's Chrome (Chinese sites) |
| FIN-41 | 2 | Bank capital rule changes (eSLR, Basel III endgame, stress test results) | Federal Reserve, FDIC, OCC, as issued, stress tests each June | seen second-hand | Rule price, balance sheet lens | cloud page, host must be allowed |

### Retail and e-commerce

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| RET-01 | 2 | Census advance retail sales and quarterly e-commerce | Census Bureau, monthly, quarterly | seen second-hand | Waypoints | cloud page, host must be allowed |
| RET-02 | 2 | Chicago Fed Advance Retail Trade Summary (CARTS) | Federal Reserve Bank of Chicago, weekly | never | Waypoints | cloud page, host must be allowed |
| RET-03 | 2 | IRS filing season statistics | Internal Revenue Service, weekly, February to April | seen second-hand | Flows lens, waypoints | cloud page, host must be allowed |
| RET-04 | 1 | Census Business Trends and Outlook Survey (BTOS) | Census Bureau, every two weeks | seen second-hand | AI adoption calls, crowd lens | cloud page, host must be allowed |
| RET-05 | 1 | BLS import and export price indexes | Bureau of Labor Statistics, monthly | seen second-hand | Rule price of tariffs, follow-through | cloud API (BLS), host must be allowed |
| RET-06 | 2 | Bankruptcy filings (US Courts quarterly, Epiq monthly) | Administrative Office of the US Courts, quarterly | seen second-hand | Crowd lens | cloud page, host must be allowed |
| RET-07 | 2 | SNAP participation and benefit data | USDA Food and Nutrition Service, monthly | seen second-hand | Follow-through of rules | cloud page, host must be allowed |
| RET-08 | 2 | Federal student aid portfolio and collections | Department of Education, Federal Student Aid, quarterly | seen second-hand | Crowd lens for households | cloud page, host must be allowed |
| RET-09 | 3 | Consumer surveys (University of Michigan, NFIB, Conference Board) | University of Michigan, NFIB, Conference Board, monthly | plans only | Crowd lens | cloud page |

### Healthcare

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| HEA-01 | 1 | Medicare Advantage Advance Notice and Rate Announcement | CMS, Advance Notice late Jan or early Feb, final rate early April | seen second-hand | Decider map for CMS, waypoints | cloud page, host must be allowed |
| HEA-02 | 1 | Medicare drug price negotiation (selected drugs and negotiated prices) | CMS, selected list by 1 February, prices by 30 November | plans only | Decider map, rule price for drugmakers | cloud page, host must be allowed |
| HEA-03 | 1 | Pharma tariff and pricing deals (Section 232 pharma, most-favoured-nation deals, TrumpRx) | White House, Commerce, HHS, as issued | seen second-hand | Decider follow-through, rule price | cloud page, host must be allowed |
| HEA-04 | 2 | Medicare Trustees Report | Social Security and Medicare Trustees, yearly, spring or summer | read from the record | History and base rates | cloud page, host must be allowed |
| HEA-05 | 2 | ACA marketplace enrollment and effectuated enrollment | CMS, weekly in open enrollment, then quarterly | seen second-hand | Follow-through of rules, crowd lens | cloud page, host must be allowed |
| HEA-06 | 2 | Medicaid and CHIP enrollment | CMS, monthly | plans only | Follow-through of rules | cloud page, host must be allowed |
| HEA-07 | 2 | FDA decisions: approvals, complete response letters, advisory committees, PDUFA dates | FDA, ongoing | seen second-hand | Waypoints | cloud API (openFDA), host must be allowed |
| HEA-08 | 2 | FDA drug shortages database | FDA, ongoing | never | Chokepoint lens | cloud page, host must be allowed |
| HEA-09 | 2 | CDC wastewater, FluView and measles counts | CDC, weekly | never | High-impact long shots | cloud page, host must be allowed |
| HEA-10 | 3 | CMS National Health Expenditure accounts | CMS, yearly | never | History and base rates | cloud page, host must be allowed |
| HEA-11 | 3 | NIH RePORTER grants and ClinicalTrials.gov | NIH, ongoing | seen second-hand | Dot-finder | cloud API, host must be allowed |

### Construction and real estate

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| CRE-01 | 2 | Census construction spending (C30) | Census Bureau, monthly | plans only | Waypoints | cloud page, host must be allowed |
| CRE-02 | 2 | Commercial property loan stress (CMBS delinquency, bank office loans) | Trepp (private), FDIC, Fed, monthly, quarterly | read from the record | Balance sheet lens | private (Trepp summaries are free) |
| CRE-03 | 1 | China 70-city home prices, property investment and sales | National Bureau of Statistics of China, monthly | read from the record. Read | Flows lens, China decider map | cloud page (stats.gov.cn), host must be allowed |
| CRE-04 | 3 | Housing vacancies and homeownership (HVS) | Census Bureau, quarterly | never | Waypoints | cloud page, host must be allowed |
| CRE-05 | 3 | Architecture Billings Index and Dodge Momentum Index | AIA, Dodge (private), monthly | read from the record | Waypoints | private, summaries free |

### Energy

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| ENE-01 | 2 | EIA weekly natural gas storage report | Energy Information Administration, weekly, Thursday | never | Physical limits lens | cloud API (api.eia.gov), host must be allowed |
| ENE-02 | 1 | EIA-930 hourly electric grid monitor | Energy Information Administration, hourly | never | Physical limits lens for AI | cloud API (api.eia.gov), host must be allowed |
| ENE-03 | 2 | EIA-860M monthly generator inventory | Energy Information Administration, monthly | never | Physical limits lens | cloud API, host must be allowed |
| ENE-04 | 1 | PJM capacity auction results and grid operators' large-load queues | PJM, ERCOT and other grid operators, yearly auction, monthly queues | read from the record. Read (PJM 2028/2029 results, ERCOT data) | Decider map for utilities, rule price | cloud page, host must be allowed |
| ENE-05 | 2 | FERC dockets (large-load interconnection, pipelines, LNG) | Federal Energy Regulatory Commission, ongoing | seen second-hand | Rule price, decider map | cloud page, host must be allowed |
| ENE-06 | 2 | NERC winter and summer reliability assessments | North American Electric Reliability Corporation, twice a year (Nov, May) | plans only | High-impact long shots | cloud page, host must be allowed |
| ENE-07 | 2 | Strategic Petroleum Reserve levels and sale or refill notices | Department of Energy, weekly and as issued | seen second-hand | Decider follow-through | cloud page, host must be allowed |
| ENE-08 | 1 | OPEC Monthly Oil Market Report (secondary-source output) | OPEC, monthly | seen second-hand | Decider map for OPEC+, follow-through | cloud page, host must be allowed |
| ENE-09 | 2 | IEA Oil Market Report and Gas Market Report | International Energy Agency, monthly | read from the record | History and base rates | blocked for this machine (403), owner's Chrome |
| ENE-10 | 2 | JODI oil and gas world databases | Joint Organisations Data Initiative, monthly | plans only | Flows lens | cloud page, host must be allowed |
| ENE-11 | 1 | Russian budget oil and gas revenue, Urals tax price, National Wealth Fund | Russian Ministry of Finance, monthly | read from the record. Read | Decider map for Moscow, escalation ladders | owner's Chrome likely (Russian site) |
| ENE-12 | 2 | EU gas storage (GIE AGSI+) and pipeline flows (ENTSOG) | Gas Infrastructure Europe, ENTSOG, daily | never | Physical limits lens | cloud API, free key, host must be allowed |
| ENE-13 | 2 | China energy output and crude imports (NBS and customs) | National Bureau of Statistics of China, China Customs, monthly | read from the record | Flows lens | customs statistics blocked (412), NBS cloud page |
| ENE-14 | 2 | India oil imports by origin (PPAC, commerce ministry) | Government of India, monthly | seen second-hand | Decider map for New Delhi | cloud page, host must be allowed |
| ENE-15 | 3 | Nuclear and uranium (NRC dockets, DOE reactor programme, uranium reports) | NRC, DOE, EIA, ongoing | seen second-hand | Dot-finder | cloud page, host must be allowed |
| ENE-16 | 3 | Rig counts | Baker Hughes (private), weekly | plans only | Waypoints | cloud page |

### Cars and mobility

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| CAR-01 | 2 | Light vehicle sales (SAAR) | BEA from Wards, monthly | seen second-hand | Waypoints | cloud API (FRED), host must be allowed |
| CAR-02 | 2 | Subprime auto loan stress | NY Fed, rating agencies (ABS indexes), monthly, quarterly | plans only | Crowd lens, dot-finder | cloud page, host must be allowed |
| CAR-03 | 2 | NHTSA recalls, automated vehicle rules and crash reports | NHTSA, ongoing | plans only | Rule price | cloud API, host must be allowed |
| CAR-04 | 2 | China car sales and exports (CPCA, CAAM) | China Passenger Car Association, CAAM, monthly | seen second-hand | Flows lens | owner's Chrome likely (Chinese sites) |
| CAR-05 | 1 | China rare earth and magnet exports by country | China Customs (monthly detail), monthly | read from the record. Blocked: China's customs statistics refuse the Desk's machine and the owner's Chrome, so only news tallies | Decider follow-through, chokepoint lens | blocked (412 and the owner's Chrome blocker): use secondary tallies, or the owner's file |
| CAR-06 | 3 | EU car registrations (ACEA) | ACEA, monthly | plans only | Waypoints | cloud page |
| CAR-07 | 2 | Vehicle emissions and fuel economy rules (EPA, DOT) | EPA, NHTSA via Federal Register, as issued | read from the record | Rule price | cloud API (Federal Register), host must be allowed |

### IT and AI

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| ITA-01 | 1 | Taiwan monthly revenue filings (TSMC, Hon Hai, Quanta, Wistron, Wiwynn) | Taiwan Stock Exchange MOPS, monthly, by the 10th | never | Waypoints, follow-through of AI spending | cloud page, host must be allowed |
| ITA-02 | 1 | Korea first 10 and 20 day exports (chips) | Korea Customs Service, every 10 days | never | Waypoints | cloud page, host must be allowed |
| ITA-03 | 1 | Taiwan exports and export orders | Taiwan Ministry of Finance, Ministry of Economic Affairs, monthly | seen second-hand | Flows lens | cloud page, host must be allowed |
| ITA-04 | 2 | Chip industry counts (WSTS, SIA, SEMI, SEAJ) | Industry bodies, monthly | plans only | Waypoints | cloud page |
| ITA-05 | 1 | US trade by product code (HS 8471, 8473, 8542) | Census Bureau (USA Trade Online), USITC DataWeb, monthly | never | Flows lens, tariff follow-through | cloud API (api.census.gov), host must be allowed |
| ITA-06 | 1 | US chip export controls (Entity List, licence policy for AI chips) | Commerce Department, Bureau of Industry and Security, as issued | read from the record. Read | Decider map, rule price | cloud API (Federal Register), host must be allowed |
| ITA-07 | 1 | China's counter-moves (MOFCOM export controls, unreliable entity list, SAMR probes) | MOFCOM, SAMR, as issued | seen second-hand | Decider map for Beijing, escalation ladders | cloud page, host must be allowed (Chinese sites) |
| ITA-08 | 1 | Big tech capital spending in quarterly filings | SEC EDGAR (10-Q, 10-K), quarterly | read from the record. Read through EDGAR in earlier rounds. New EDGAR reads need the owner's yes | Follow-through of AI spending | EDGAR: needs the owner's yes (company investor pages are the fallback) |
| ITA-09 | 2 | CHIPS Act awards and US government stakes in chip firms | Commerce Department, as issued | seen second-hand | Decider follow-through | cloud page, host must be allowed |
| ITA-10 | 2 | AI rules (EU AI Act dates, US state laws, federal preemption) | EU, US states, White House, as issued | read from the record | Rule price | cloud page, host must be allowed |

### Food and farming

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| FOO-01 | 1 | WASDE (world supply and demand estimates) | USDA, monthly | plans only | History and base rates, waypoints | cloud page, host must be allowed |
| FOO-02 | 1 | USDA export sales and daily flash sales | USDA Foreign Agricultural Service, weekly (Thursday) and daily | seen second-hand | Decider follow-through, waypoints | cloud page, host must be allowed |
| FOO-03 | 2 | NASS crop and livestock reports (Crop Progress, Acreage, Grain Stocks, Cattle on Feed, Hogs and Pigs) | USDA NASS, weekly and quarterly | plans only | Waypoints | cloud API (Quick Stats), host must be allowed |
| FOO-04 | 2 | USDA Food Price Outlook | USDA ERS, monthly | never | Waypoints | cloud page, host must be allowed |
| FOO-05 | 2 | FAO Food Price Index and AMIS Market Monitor | FAO, G20 AMIS, monthly | plans only | History and base rates | cloud page, host must be allowed |
| FOO-06 | 2 | Animal disease (bird flu, New World screwworm) | USDA APHIS, ongoing | plans only | High-impact long shots | cloud page, host must be allowed |
| FOO-07 | 2 | Weather risk (NOAA ENSO outlook, Drought Monitor) | NOAA, US Drought Monitor, monthly, weekly | plans only | Physical limits lens | cloud page, host must be allowed |
| FOO-08 | 2 | China's food balance and import sources (CASDE, customs, CONAB Brazil) | China agriculture ministry, CONAB, monthly | plans only | Decider map for Beijing | cloud page |
| FOO-09 | 3 | World Bank commodity prices (Pink Sheet), fertiliser | World Bank, monthly | seen second-hand | History and base rates | cloud page |
| FOO-10 | 3 | Famine and food crisis warnings (FEWS NET, IPC) | FEWS NET, IPC, monthly | seen second-hand | High-impact long shots | cloud page |

### Manufacturing and defence industry

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| MFG-01 | 2 | Industrial production and capacity use (G.17) | Federal Reserve Board, monthly | read from the record | Waypoints | cloud page, host must be allowed |
| MFG-02 | 2 | Factory orders and core capital goods orders (M3, durable goods) | Census Bureau, monthly | seen second-hand | Follow-through | cloud page, host must be allowed |
| MFG-03 | 2 | Quarterly Financial Report (profits by industry) | Census Bureau, quarterly | never | Rule price of tariffs | cloud page, host must be allowed |
| MFG-04 | 2 | Regional Fed factory surveys (New York, Philadelphia, Richmond, Kansas City, Dallas) | Regional Federal Reserve Banks, monthly | seen second-hand | Crowd lens, follow-through | cloud page, host must be allowed |
| MFG-05 | 1 | USGS Mineral Commodity Summaries and the critical minerals list | US Geological Survey, yearly (late January), list updated 2025 | read from the record. In part: two 2026 mineral chapters (cobalt, gold) | Chokepoint lens, decider map | cloud page, host must be allowed |
| MFG-06 | 1 | Section 232 investigations and tariff proclamations | Commerce Department, White House, Federal Register, as issued | read from the record. Read | Decider map, rule price | cloud API (Federal Register), host must be allowed |
| MFG-07 | 1 | US government equity stakes and state deals (golden share, Office of Strategic Capital, Defense Production Act) | Commerce, Defense, Energy departments, as issued | read from the record. In part: news and scattered pages, no list of the stakes | Decider map, dot-finder | cloud page |
| MFG-08 | 1 | DSCA arms sale notifications | Defense Security Cooperation Agency, as issued | seen second-hand | Costly moves, escalation ladders | cloud page, host must be allowed |
| MFG-09 | 1 | Defense contract announcements and federal spending (USAspending) | Department of Defense, Treasury, daily | seen second-hand | Follow-through, dot-finder | cloud API (USAspending), host must be allowed |
| MFG-10 | 2 | Military spending and arms transfers (SIPRI, NATO) | SIPRI, NATO, yearly | read from the record | History and base rates | cloud page |
| MFG-11 | 3 | Steel output and exports (worldsteel) | World Steel Association, monthly | plans only | Flows lens | cloud page |
| MFG-12 | 3 | Aircraft orders and deliveries | Boeing, Airbus, FAA, monthly | never | Follow-through | cloud page |

### Telecoms

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| TEL-01 | 2 | FCC spectrum auctions (AWS-3, upper C-band) | FCC, as scheduled | plans only | Decider map | cloud page, host must be allowed |
| TEL-02 | 2 | FCC Covered List and equipment bans | FCC, as issued | plans only | Decider follow-through | cloud page, host must be allowed |
| TEL-03 | 2 | Undersea cable licences and cable damage incidents | FCC, NATO, coast guards, as issued | never | Chokepoint lens | cloud page |
| TEL-04 | 3 | Broadband and satellite (NTIA BEAD, FCC and ITU satellite filings) | NTIA, FCC, ITU, as issued | seen second-hand | Dot-finder | cloud page |

### Logistics and shipping

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| LOG-01 | 1 | IMF PortWatch (port calls and chokepoint transits) | IMF with the University of Oxford, daily data, weekly updates | seen second-hand | Chokepoint lens, waypoints | cloud API (ArcGIS), host must be allowed |
| LOG-02 | 2 | Panama Canal transits and draft limits, Suez Canal revenue | Panama Canal Authority, Suez Canal Authority, daily, monthly | plans only | Chokepoint lens | cloud page, host must be allowed |
| LOG-03 | 1 | Maritime security advisories (UKMTO, JMIC, MARAD) | UK Maritime Trade Operations, Joint Maritime Information Center, US Maritime Administration, as issued | seen second-hand | Escalation ladders, waypoints | cloud page, host must be allowed |
| LOG-04 | 2 | Port of Los Angeles and Long Beach container counts | Port authorities, monthly | seen second-hand | Follow-through of tariffs | cloud page |
| LOG-05 | 2 | US ship fees and port rules (Section 301 on China-linked ships) | USTR, as issued | read from the record | Rule price, escalation ladders | cloud page, host must be allowed |
| LOG-06 | 2 | CBP trade statistics and de minimis parcels | US Customs and Border Protection, monthly | seen second-hand | Follow-through of rules | cloud page, host must be allowed |
| LOG-07 | 3 | Freight indexes (Drewry WCI, SCFI, Baltic Dry) and rail traffic | Drewry, Shanghai Shipping Exchange, Baltic Exchange, AAR, weekly | read from the record | Waypoints | cloud page |
| LOG-08 | 3 | USDA Grain Transportation Report and river locks | USDA AMS, Army Corps of Engineers, weekly | never | Physical limits lens | cloud page, host must be allowed |

### Travel

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| TRV-01 | 2 | TSA checkpoint travel numbers | Transportation Security Administration, daily | plans only | Waypoints | cloud page, host must be allowed |
| TRV-02 | 1 | International arrivals to the US (NTTO I-94) and Canadian return trips | Commerce NTTO, Statistics Canada, monthly | plans only | Crowd lens, follow-through | cloud page, host must be allowed |
| TRV-03 | 2 | Asian visitor arrivals (JNTO, China holiday trips, Thailand, Malaysia) | Tourism agencies, monthly and holiday | seen second-hand | Decider map for Beijing | cloud page, host must be allowed |
| TRV-04 | 2 | Visa rules and counts (travel bans, visa fees, H-1B fee) | State Department, DHS, as issued | seen second-hand | Rule price | cloud page, host must be allowed |
| TRV-05 | 3 | UN Tourism barometer and hotel data | UN Tourism, STR (private), quarterly, weekly | plans only | Waypoints | cloud page |

### Geopolitics

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| GEO-01 | 1 | OFAC recent actions (designations, general licences, delistings) | Treasury OFAC, daily | read from the record. Read case by case (Treasury sanctions releases). The SDN list itself is only on the reach map | Decider follow-through, escalation ladders | cloud API (sanctions list service), host must be allowed |
| GEO-02 | 1 | State Department travel advisories and embassy departures | State Department, as issued | never | Costly moves, escalation ladders | cloud page, host must be allowed |
| GEO-03 | 1 | Airspace warnings and NOTAMs (FAA, EASA) | FAA, EASA, as issued | never | Costly moves, waypoints | cloud page, host must be allowed |
| GEO-04 | 1 | Navigational warnings (NGA NAVAREA and HYDROPAC, China MSA) | US National Geospatial-Intelligence Agency, China Maritime Safety Administration, daily | never | Costly moves, escalation ladders | cloud page, host must be allowed |
| GEO-05 | 1 | Military activity tallies (Taiwan MND daily PLA report, Japan scrambles) | Taiwan Ministry of National Defense, Japan Joint Staff, daily, quarterly | never | Escalation ladders, base rates | cloud page, host must be allowed |
| GEO-06 | 1 | IAEA reports on Iran | International Atomic Energy Agency, quarterly Board reports | never | Escalation ladders | cloud page, host must be allowed |
| GEO-07 | 2 | Conflict event data (ACLED, UCDP) | ACLED, Uppsala University, weekly | read from the record | History and base rates | free registration for ACLED (needs the owner's yes) |
| GEO-08 | 2 | Satellite fire and imagery data (NASA FIRMS, Copernicus) | NASA, EU Copernicus, daily | seen second-hand | Footprints | cloud API (FIRMS key), host must be allowed |
| GEO-09 | 2 | Congress: war powers votes, NDAA provisions, CRS reports | Congress, Congressional Research Service, ongoing | read from the record | Decider map | cloud API (congress.gov key) |
| GEO-10 | 1 | USTR trade actions and deal texts (Section 301, National Trade Estimate, joint statements) | Office of the US Trade Representative, as issued, NTE each March | read from the record. Read (deal texts, trade agenda) | Decider map, rule price | cloud page, host must be allowed |
| GEO-11 | 2 | Treasury currency report (monitoring list) | Treasury, twice a year | seen second-hand | Decider map | cloud page, host must be allowed |
| GEO-12 | 2 | China's policy calendar (Central Economic Work Conference, Politburo, NPC, Five-Year Plan) | Chinese state media and government, as scheduled | read from the record | Decider map for Beijing | cloud page |
| GEO-13 | 2 | EU Official Journal (sanctions packages, tariffs, CBAM) | European Union, daily | read from the record | Rule price | cloud page, host must be allowed |
| GEO-14 | 2 | Oil tanker tracking for Iran, Russia and Venezuela | TankerTrackers, Kpler, Vortexa (private), daily | seen second-hand | Footprints | private, some free summaries |

### Rules and the money behind deciders

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| RUL-01 | 1 | Lobbying disclosures (LD-2 quarterly, LD-203 contributions) | Senate Office of Public Records, House Clerk, quarterly (due 20 Jan, Apr, Jul, Oct) | read from the record. Read once (Round 21), not tracked since | Rule price, decider map | cloud API (lda.gov), host must be allowed |
| RUL-02 | 1 | FARA filings (foreign governments' paid agents in the US) | Justice Department, ongoing | seen second-hand | Decider map, hidden deals made visible | cloud page, host must be allowed |
| RUL-03 | 2 | Campaign finance (FEC, super PACs) | Federal Election Commission, monthly and quarterly | read from the record | Decider map | cloud API (FEC key) |
| RUL-04 | 2 | Officials' and lawmakers' stock trades (STOCK Act, OGE) | House Clerk, Senate, Office of Government Ethics, within 45 days of a trade | seen second-hand | Costly moves | cloud page, host must be allowed |
| RUL-05 | 1 | Regulatory pipeline (OIRA review list and meeting log, Unified Agenda) | OMB Office of Information and Regulatory Affairs, daily, agenda twice a year | plans only | Rule price, waypoints | cloud page, host must be allowed |
| RUL-06 | 1 | Impoundment and spending control (GAO decisions, OMB apportionments) | GAO, OMB, as issued | read from the record. Read | Decider follow-through, rule price | cloud page, host must be allowed |
| RUL-07 | 1 | Enforcement records (SEC, DOJ, OFAC, BIS penalties, EU competition and DMA fines, SAMR fines) | Regulators in the US, EU and China, yearly totals and case by case | read from the record. In part: single cases, no totals by regulator | Rule price | cloud page, host must be allowed |
| RUL-08 | 1 | Violation Tracker (corporate penalties database) | Good Jobs First (non-profit), ongoing, since 2000 | never | Rule price, history and base rates | cloud page, host must be allowed |
| RUL-09 | 2 | Pardons and clemency | Justice Department Office of the Pardon Attorney, as issued | seen second-hand | Rule price | cloud page, host must be allowed |
| RUL-10 | 2 | Court dockets (Supreme Court, appeals courts) | US courts, CourtListener, daily | read from the record | Waypoints, rule price | CourtListener API refused this machine (401), Supreme Court site open |
| RUL-11 | 3 | Comment dockets (Regulations.gov) | Federal agencies, ongoing | never | Dot-finder | cloud API (key) |

### Labour, migration and data quality

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| LAB-01 | 1 | BLS benchmark revision and QCEW | Bureau of Labor Statistics, quarterly QCEW, preliminary benchmark each August or September | seen second-hand | History and base rates, data quality | cloud API (BLS), host must be allowed |
| LAB-02 | 1 | WARN layoff notices | State labour departments, daily to weekly | never | Waypoints, costly moves | cloud page |
| LAB-03 | 1 | Immigration enforcement data (CBP encounters, ICE detention and removals) | CBP, ICE, DHS, monthly | seen second-hand | Follow-through, physical limits of labour | cloud page, host must be allowed |
| LAB-04 | 2 | Weekly jobless claims by state, including federal workers | Department of Labor, weekly | never | Waypoints | cloud page, host must be allowed |
| LAB-05 | 2 | Fed Beige Book | Federal Reserve, 8 times a year | never | Crowd lens, dot-finder | cloud page, host must be allowed |
| LAB-06 | 2 | Nowcasts (Atlanta Fed GDPNow, NY Fed Staff Nowcast, Cleveland Fed inflation nowcast, Chicago Fed labor indicators) | Regional Federal Reserve Banks, daily to weekly | seen second-hand | Waypoints | cloud page, host must be allowed |
| LAB-07 | 1 | Official data quality notes (shutdown gaps, sample cuts, imputation shares, ended series) | BLS, Census, USDA, NOAA, as issued | seen second-hand | Red team, data quality | cloud page, host must be allowed |
| LAB-08 | 3 | Challenger job cuts | Challenger, Gray and Christmas (private), monthly | read from the record | Crowd lens | cloud page |
| LAB-09 | 3 | NY Fed Global Supply Chain Pressure Index | Federal Reserve Bank of New York, monthly | never | Waypoints | cloud page, host must be allowed |

### Second pass: 48 datasets added on 2 January 2027 (REQ-038)

| ID | Tier | Dataset | Publisher and timing | Desk today | Where the storyline layer uses it | How to reach it |
|---|---|---|---|---|---|---|
| ENE-17 | 2 | DOE emergency orders that keep power plants running (Federal Power Act section 202(c)) | Department of Energy, every 90 days per plant when renewed | never | Physical limits, rule price, AI power demand | public pages, not tested from this machine |
| ENE-18 | 2 | State lenders' commitments (DOE Loan Programs Office, EXIM, DFC) | Department of Energy, Export-Import Bank of the United States, US International Development Finance Corporation, when announced, with board minutes and yearly reports | read from the record. In part: one DFC release (the first investment of the US-Ukraine reconstruction fund) is read. EXIM and the DOE Loan Programs Office are not | Decider maps, Greenland and critical minerals | public pages, not tested from this machine |
| ENE-19 | 1 | Saudi Aramco official selling prices and OPEC+ compensation plans | Saudi Aramco (through news wires), OPEC Secretariat, monthly, early each month | seen second-hand. The Desk looked for Petronas' selling prices for Malaysian crude in December 2026 (vault/blocked.jsonl) but has never read Aramco's | Decider maps (Saudi Arabia), physical limits, oil calls | OPEC pages (host in the asked list), Aramco prices through news wires |
| ENE-20 | 2 | Retail power prices and utility rate cases (EIA Electric Power Monthly, state utility commissions) | EIA, state public utility commissions, prices monthly, rate cases when filed | read from the record. In part: retail prices by state are read (EIA Electric Power Monthly table 5.6.A). Utility rate cases are not | Households, politics of survival, AI power demand | EIA pages, api.eia.gov is in the asked host list |
| ENE-21 | 2 | EIA company-level crude imports | Energy Information Administration, monthly | never | Flows, Venezuela, sanctions checks | EIA page, not tested from this machine |
| ENE-22 | 2 | EIA Weekly Petroleum Status Report | Energy Information Administration, weekly, usually Wednesday | plans only. Named in the storyline proposal's expert prompts, never read in a round | Physical limits, oil calls, waypoints | EIA pages, api.eia.gov is in the asked host list |
| FIN-42 | 2 | FinCEN special measures (section 311 and the FEND Off Fentanyl Act orders) | Treasury, Financial Crimes Enforcement Network, when issued | seen second-hand | Escalation ladders, rule price | public pages, not tested from this machine |
| FIN-43 | 1 | PBoC daily yuan fixing against market estimates (CFETS) | People's Bank of China, China Foreign Exchange Trade System, daily, 9:15 Beijing time | seen second-hand | Decider maps (China), crowd lens | public page in China, test in the owner's browser |
| FIN-44 | 2 | China government bond quotas, issuance and land sale income (Ministry of Finance) | China Ministry of Finance, National People's Congress, quotas each March, issuance and fiscal data monthly | seen second-hand | China fiscal push, waypoints | public pages in China, test in the owner's browser |
| FIN-45 | 1 | BoJ Summary of Opinions | Bank of Japan, about a week after each policy meeting | never | Decider maps (Japan), waypoints | public page, not tested from this machine |
| FIN-46 | 2 | GPIF (Japan's public pension fund) allocation and results | Government Pension Investment Fund, Japan, quarterly results, target mix reviewed every five years | never | Flows, yen | public page, not tested from this machine |
| FIN-47 | 2 | RBI intervention and forward book (RBI Bulletin) | Reserve Bank of India, monthly, with a lag of about two months | never | Balance sheets, emerging market currencies | public page, not tested from this machine |
| FIN-48 | 1 | Taiwan dollar flows: central bank intervention disclosures and life insurers' hedging | Central Bank of the Republic of China (Taiwan), Financial Supervisory Commission, intervention totals after the fact, insurer data monthly | seen second-hand | Balance sheets, flows, Taiwan | public pages, not tested from this machine |
| FIN-49 | 2 | Bank of Korea intervention disclosures and National Pension Service currency hedging | Bank of Korea, National Pension Service, intervention totals after the fact, NPS decisions when announced | never | Balance sheets, flows | public pages, not tested from this machine |
| FIN-50 | 2 | SNB intervention totals and weekly sight deposits | Swiss National Bank, interventions each quarter after the fact, sight deposits weekly | never | Crowd lens, safe-haven flows | public pages, not tested from this machine |
| FIN-51 | 2 | Gold moving between countries (Swiss customs gold trade by country, Hong Kong gold exports to China) | Swiss Federal Office for Customs and Border Security (BAZG), Hong Kong Census and Statistics Department, monthly | never | Flows, crowd lens, China's reserves | public pages, not tested from this machine |
| FIN-52 | 1 | Swap and option trade prints (DTCC public price dissemination) | DTCC swap data repository, under CFTC rules, shortly after each trade, with large blocks delayed | never | Crowd lens, leverage map | public dashboard, not tested from this machine |
| FIN-53 | 2 | ICE Futures Europe Commitments of Traders and EU weekly position reports | ICE Futures Europe, EU trading venues under MiFID II, weekly | never | Crowd lens, oil and gas calls | public pages, not tested from this machine |
| FIN-54 | 2 | FICC sponsored repo volumes (DTCC) | DTCC, Fixed Income Clearing Corporation, daily | seen second-hand | Balance sheets, plumbing stress | public pages, not tested from this machine |
| FIN-55 | 2 | Senior Loan Officer Opinion Survey (SLOOS) | Federal Reserve Board, quarterly | plans only. Named in the storyline proposal's expert prompts and the 2008 case study, never read in a round | Balance sheets, waypoints | public page, not tested from this machine |
| FOO-11 | 1 | China customs registrations for US food exporters (GACC) | General Administration of Customs of China, when changed | seen second-hand. Named in 16 files, mostly as China's customs agency in general. The registration list itself has not been read | Leverage map (China's chips), consequences for farm states | public page in China, test in the owner's browser |
| FOO-12 | 2 | China state reserve purchases and auctions (Sinograin, National Food and Strategic Reserves Administration) | Sinograin, National Food and Strategic Reserves Administration, when announced | plans only | Leverage map, farm exports, waypoints | public pages in China, test in the owner's browser |
| FOO-13 | 2 | USDA attache reports (GAIN) | USDA Foreign Agricultural Service, several a day worldwide | never | Farm and food calls, China's purchases | apps.fas.usda.gov refused from this machine on 2 January 2027, try the owner's browser |
| GEO-15 | 2 | War Powers reports to Congress (48-hour letters and the June and December consolidated reports) | White House, printed as House Documents on govinfo, within 48 hours of sending forces into hostilities, and a consolidated report every six months | never. Hand check: the links the scan found are other congressional documents (House Document 110-49 and Senate Document 117-9), not War Powers reports | Escalation ladders, footprints | public page (govinfo.gov), opened through the web reader on 2 January 2027 |
| GEO-16 | 1 | State Department designation lists and reward offers (terrorist organisations, state sponsors of terrorism, Cuba Restricted List, Rewards for Justice and narcotics rewards) | State Department and Justice Department, with Federal Register notices, when changed | never | Escalation ladders, decider maps, rule price | public pages, not tested from this machine |
| GEO-17 | 1 | Navy carrier and amphibious group positions (USNI News Fleet and Marine Tracker, Navy releases) | USNI News, from Navy releases and public sources, weekly | never | Footprints, escalation ladders | public page, not tested from this machine |
| GEO-18 | 2 | Cuba's power and visitor gauges (Union Electrica daily shortfall notes, ONEI visitor arrivals) | Union Electrica (state power company), Oficina Nacional de Estadistica e Informacion, power notes daily, visitors monthly | never | Politics of survival, leverage map (Cuba) | public pages, not tested from this machine |
| GEO-19 | 2 | Greenland and Denmark records (mineral licences, Greenland government decisions, Danish Arctic defence packages) | Government of Greenland (Naalakkersuisut), Mineral Licence and Safety Authority, Danish Ministry of Defence, when changed | never | Leverage map (Greenland), decider maps | public pages, not tested from this machine |
| GEO-20 | 2 | UN Security Council documents and sanctions committee lists | United Nations, documents daily, lists when changed | never | Escalation ladders, Iran | public pages, not tested from this machine |
| GEO-21 | 2 | Tanker and airlift flights (public flight-tracking data) | Public ADS-B flight-tracking sites, live | seen second-hand | Footprints | public sites, read only, not tested from this machine |
| GEO-22 | 2 | Night lights from space (NASA Black Marble) | NASA, daily | plans only | Footprints, physical limits | public pages and files, not tested from this machine |
| HEA-12 | 2 | Medicare Advantage Star Ratings and risk adjustment audits (RADV) | CMS, Star Ratings each October, audits yearly | plans only | Deciders' calendars, healthcare calls | public pages, not tested from this machine |
| ITA-11 | 1 | Pentagon Section 1260H list of Chinese military companies | Department of Defense (Department of War), with a Federal Register notice, yearly, with additions and removals | never | Leverage map, decider maps, consequences | public pages, not tested from this machine |
| ITA-12 | 2 | China's quiet tools against single firms (Cyberspace Administration summons, security reviews, customs checks) | Cyberspace Administration of China, customs and other regulators, when announced | never | Leverage map, consequences | public page in China, test in the owner's browser |
| ITA-13 | 2 | Chipmaking tool and chip trade by origin (HS 8486 and 8542) | China customs, Statistics Netherlands (CBS), Japan Ministry of Finance trade statistics, monthly | plans only | AI and chips, leverage map | public pages, not tested from this machine |
| ITA-14 | 2 | Southeast Asia server and chip trade (Malaysia, Thailand, Vietnam) | Department of Statistics Malaysia and other national statistics offices, monthly | read from the record. In part: DOSM is read often for Malaysia's GDP, wages and trade totals, but not the monthly server and chip lines | AI and chips, export controls | public pages, not tested from this machine |
| LOG-09 | 1 | CBP Cargo Systems Messaging Service (CSMS) and the tariff schedule's chapter 99 codes | US Customs and Border Protection, US International Trade Commission, several a week when tariffs change | seen second-hand | Rule price, waypoints, customs revenue checks with the Daily Treasury Statement | public pages, not tested from this machine |
| LOG-10 | 2 | UFLPA Entity List (forced labour import bans) | Department of Homeland Security, Forced Labor Enforcement Task Force, when updated | never | Rule price, consequences | public pages, not tested from this machine |
| LOG-11 | 2 | Mirror trade checks (both sides of the same trade) | UN Comtrade and national customs agencies, monthly, national data first | seen second-hand | Flows, sanctions, tariff rerouting | public pages and API, not tested from this machine |
| LOG-12 | 2 | War-risk insurance listed areas (Lloyd's Market Association Joint War Committee) | Lloyd's Market Association, Joint War Committee, when changed | seen second-hand | Chokepoints, footprints | public page, not tested from this machine |
| MFG-13 | 2 | Pentagon budget justification books and reprogramming actions | Department of Defense Comptroller, yearly with the budget, reprogrammings during the year | never | Footprints, capability ceilings, defence industry calls | public pages, not tested from this machine |
| MFG-14 | 2 | Contract notices before awards (SAM.gov pre-solicitations, sources sought, special notices) | US federal contracting system (GSA), daily | never | Footprints, waypoints | public pages and API, not tested from this machine |
| MFG-15 | 2 | National Defense Stockpile plans (DLA Strategic Materials Annual Materials Plan) | Defense Logistics Agency, each fiscal year | never | Chokepoints, capability ceilings, critical minerals | public pages, not tested from this machine |
| MFG-16 | 1 | Mineral export quotas and bans in producer countries (DRC cobalt, Indonesia nickel, Zimbabwe lithium) | ARECOMS (DRC), Indonesia Ministry of Energy and Mineral Resources, Government of Zimbabwe, yearly quotas, changes when announced | plans only | Chokepoints, physical limits, critical minerals | public pages, not tested from this machine |
| RUL-12 | 1 | Federal Register public inspection (documents shown before they are published) | Office of the Federal Register, every business day | never | Deciders' calendars, waypoints, rule price | public page and API, not tested from this machine |
| RUL-13 | 2 | National emergency declarations and yearly continuations | White House, through the Federal Register, when declared, and each year before the anniversary | seen second-hand | Escalation ladders, rule price | public pages, not tested from this machine |
| RUL-14 | 2 | Section 232 inclusion requests (adding steel and aluminium products to the tariff list) | Commerce Department, Bureau of Industry and Security, request windows during the year (the first two opened in May and September 2025) | plans only | Rule price, waypoints | public pages, not tested from this machine |
| TEL-05 | 3 | Device filings before launch (FCC equipment authorisations and experimental licences, USPTO trademarks) | FCC, US Patent and Trademark Office, daily | never | Company calls | public pages, not tested from this machine |
