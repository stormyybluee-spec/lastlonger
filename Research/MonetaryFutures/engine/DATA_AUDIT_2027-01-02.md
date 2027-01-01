# Data audit (2 January 2027): the critical official data the Desk has not read yet (REQ-037)

Plain English for readers aged 18 and up, with English as a second language. Every fact is dated and sourced. Not financial advice. The owner's message is stored word for word in vault/requests/REQ-037.md. The catalog is engine/data_catalog.json and the scan is tools/data_audit.py.

## The short answer

No. The Desk reads the money plumbing well: the Fed's weekly balance sheet, Treasury cash and debt, 175 FRED series, the main BLS and BEA releases, central banks in Asia and Europe, and prediction markets. But it has almost no data on who is positioned how, almost none on the physical footprints that come before a decider moves, and thin industry data for most of the twelve industries.

Of 172 critical datasets checked, the Desk reads 42 from their own source, sees 70 only through news or other reports, names 26 only in its plans, and has never touched 34. Among the 56 that matter most (Tier 1), 38 have never been read from their own source, and 8 more are read only in part. The owner's example is exact: the CFTC's Commitments of Traders report opened from the Desk's machine on 24 December 2026 (reach map, vault/reach.json), yet no round has ever read it.

No list can be complete. This one is the best map of the gaps so far, and the scan re-checks it each quarter.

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

## Appendix: all 172 datasets

Status from the scan of 2 January 2027. "Hand check" notes are added for Tier 1 datasets counted as read.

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
