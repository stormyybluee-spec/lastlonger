# R35F: The money behind the AI build-out. Debt of the GPU clouds and the stock market

Lane R35F, Round 35 (REQ-032, Phase 7 of the fault line plan). As-of date 2026-12-30. Run inline by the main loop under the round gate in required mode. Line FL-06. General education, not advice.

Predictions covered: P35-16, P35-17, P35-18.

Records pulled today are in round35/records with checksums in INDEX.json. Records from the Phase 5 scan of the same day are cited by their FL5 ids in engine/faultlines/FL_2026-12-30.json. Facts that came only from search results say so.

## 0. The short version

1. The Nasdaq closed at 24,936.33 on 29 December 2026, 9.7 percent below its 6 October high of 27,599.89. It fell 18.1 percent to 22,617.73 by 20 November, then recovered (R35F-01).
2. Markets price a CoreWeave default before 2028 at 18.5 percent and a bankruptcy by the end of 2027 at 14 percent. Other AI borrowers' default markets range from 5.5 to 28.5 percent (R35F-02, R35F-03).
3. The same market prices Microsoft, Meta, Alphabet and NVIDIA at 3.65 to 4.5. That is a floor, not a default chance, so CoreWeave's 18.5 is closer to 14 net of the floor (R35F-08).
4. CoreWeave still raises money: a 4.3 billion dollar investment-grade loan in December 2026. Its own September report shows about 10.6 billion dollars of debt due within 12 months of 30 September. A secondary reading puts 2027 repayments at about 11 billion dollars, up from 6.2 billion in the June filing, but the report's debt note has no table by year to confirm it (R35F-04, R35F-05).
5. Desk numbers: 40 for a Nasdaq close 20 percent below its high by 30 June 2027, 13 for a CoreWeave default or bankruptcy in 2027, 27 for a break in 2027.
6. S&P cut NVIDIA one notch to AA- on 22 December for governance reasons and named its support for partners as a path to a further cut. NVIDIA's maximum guarantees reached about 118 billion dollars in October, mostly for one campus, and its promise to rent CoreWeave's unused capacity is capped at 6.3 billion. The chip seller stands behind part of the build-out, which slows a default now but links its balance sheet to the borrowers (R35F-09, R35F-10).

## 1. Claims

| id | claim | tier | status | source (url) | source date | as-of date | falsifier | quote | depth | grade |
|---|---|---|---|---|---|---|---|---|---|---|
| R35F-01 | The Nasdaq Composite closed at 24,936.33 on 29 December 2026. Its 12-month high was 27,599.89 on 6 October 2026 and its low after that 22,617.73 on 20 November, 18.1 percent down. 22,079.91 is 80.0 percent of the high, 11.5 percent under the last close | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM | 2026-12-30 | 2026-12-29 | A revision of the index file | n/a (computed from the saved file) | D3 | A1 |
| R35F-02 | Polymarket on CoreWeave, 30 December 2026: default before 2028 at 18.5 (bid 18, ask 19), bankruptcy by 31 December 2027 at 14, by the end of 2028 at 26, a downgrade by Moody's or S&P by 31 March 2027 at 11.5 and by 30 June 2027 at 25.5 | T3 | confirmed | https://gamma-api.polymarket.com/public-search?q=CoreWeave&limit_per_type=25 | 2026-12-30 | 2026-12-30 | Prices move every day | n/a (market prices) | D3 | B1 |
| R35F-03 | Polymarket default before 2028 for other AI borrowers: Nscale 28.5, Lambda 17.5, Applied Digital 16.5, IREN 13.5, Core Scientific 13.5, Crusoe 12.5, Nebius 12.5, Thinking Machines 12.5, OpenAI 7.5, Anthropic 5.5. An Oracle downgrade before 2028 at 71.5 | T3 | confirmed | https://gamma-api.polymarket.com/public-search?q=CoreWeave&limit_per_type=25 | 2026-12-30 | 2026-12-30 | Prices move every day | n/a (market prices) | D3 | B1 |
| R35F-04 | CoreWeave closed a 4.3 billion dollar investment-grade delayed draw term loan in December 2026, after an 8.5 billion dollar facility with the first investment-grade rating for GPU-backed debt | T2 | plausible | https://247wallst.com/investing/2026/12/15/coreweave-just-borrowed-4-3-billion-at-half-its-junk-bond-rate/, https://investors.coreweave.com/news/news-details/2026/CoreWeave-Closes-Landmark-8-5-Billion-Financing-Facility-Achieving-First-Investment-Grade-Rated-GPU-backed-Financing/default.aspx | 2026-12-15 | 2026-12-30 | A company statement with other terms | First Investment Grade Rated GPU-backed Financing | D1 | B2 |
| R35F-05 | CoreWeave's own report for the quarter ended 30 September 2026 (note 10, read from the company's investor pages in the owner's browser on 31 December 2026, SRC-033A) shows recourse debt of 41,600 million dollars net, of which 9,183 million is current, and non-recourse debt of 5,273 million, of which 1,389 million is current. So about 10,572 million dollars was due within 12 months of 30 September 2026. Note 10 has no table of payments by year, so a secondary reading's 10.974 billion dollars for 2027 (up from 6.184 billion in the June filing, with all covenants met at 30 September) is not confirmed. A table by year may be in Item 2 of the same report, not yet read (BLK-051) | T2 | confirmed (the note 10 totals), plausible (the 2027 figure) | https://s205.q4cdn.com/133937190/files/doc_financials/2026/q3/CoreWeave-Inc-10-Q-Q3-2026.pdf (and https://fourweekmba.com/ai-coreweaves-2027-debt-payments-jump-77-to-11b-10-q-shows/ for the secondary reading) | 2026-11 | 2026-09-30 | The report's own table of payments by year | Less: Recourse debt, current (9,183) | D3 | A2 |
| R35F-06 | CoreWeave's unsecured notes due 2031 and 2032 traded at about 76.5 to 81 cents with yields near 15 to 16 percent in October 2026, and its credit default swaps implied about a 60 percent chance of default within five years at their mid-October record | T3 | plausible | https://news.bloombergtax.com/bankruptcy-law/coreweave-risk-gauge-hits-record-pricing-60-odds-of-default, https://cryptobriefing.com/coreweave-debt-stress-private-credit-ai/ | 2026-10 | 2026-10-15 | Later prices well above 90 cents | Pricing In 60% Chance of Default | D1 | B2 |
| R35F-07 | Five-year swap readings for CoreWeave ranged from 368 to above 1,000 basis points across two weeks and two data providers, so no single figure is a consensus | T4 | plausible | https://cryptobriefing.com/coreweave-credit-risk-record-high/ | 2026-10 | 2026-12-30 | One provider's full history | 368 to above 1,000 basis points | D1 | C2 |
| R35F-08 | In the same Polymarket event on which AI companies default before 2028, firms with high credit ratings trade at 3.65 (Microsoft), 3.7 (Meta) and 4.5 (Alphabet, NVIDIA). Those prices are a floor, the cost of holding the No side for a year, not a default chance. Net of a floor of about 4 to 5 points, CoreWeave's 18.5 is near 14 | T3 | plausible | https://gamma-api.polymarket.com/public-search?q=CoreWeave&limit_per_type=25 | 2026-12-30 | 2026-12-30 | Top rated names trading near 0 in the same event | n/a (market prices) | D3 | B1 |
| R35F-09 | S&P cut NVIDIA's long-term rating one notch to AA- from AA with a negative outlook on 22 December 2026, after putting it on CreditWatch negative on 25 November. It cited weak oversight, material weaknesses in financial reporting controls and export investigations, not its finances, and named credit support for partners or customers as a path to a further cut if adjusted debt passes 1.5 times EBITDA. Moody's affirmed Aa1 on 18 November | T2 | plausible | https://stockanalysis.com/news/nvidia-credit-rating-cut-sp-aa-minus/, https://fortune.com/2026/12/24/sp-downgrades-nvidia-credit-rating-118-billion-ai-guarantees/ | 2026-12-24 | 2026-12-22 | S&P's own release with another rating or date | S&P cuts Nvidia from AA to AA- | D1 | B2 |
| R35F-10 | NVIDIA's maximum gross guarantee exposure was 118 billion dollars at 25 October 2026: 105 billion for one arrangement behind a single campus in Ohio leased to OpenAI, 3.5 billion for land, power and building shells for GPU cloud firms and 9.5 billion of other power and systems support. It is a maximum, not money spent. Separately, its promise to rent CoreWeave's unused capacity is capped at 6.3 billion dollars | T2 | plausible | https://fortune.com/2026/12/24/sp-downgrades-nvidia-credit-rating-118-billion-ai-guarantees/, https://www.ibtimes.com/nvidia-ai-infrastructure-guarantees-reach-118-billion-3809904, https://finance.yahoo.com/news/coreweaves-6-3-billion-backstop-103000258.html | 2026-12-24 | 2026-10-25 | NVIDIA's quarterly filing with another total | guarantees reach 118 billion | D1 | B2 |
| R35F-11 | Polymarket's two markets on an NVIDIA credit rating downgrade, before 2028 and by 30 June 2027, resolved Yes in the saved record, which fits the S&P cut of 22 December 2026 | T3 | confirmed | https://gamma-api.polymarket.com/public-search?q=CoreWeave&limit_per_type=25 | 2026-12-30 | 2026-12-30 | A reversal of the market's resolution | n/a (market resolution) | D3 | B1 |
| R35F-12 | CoreWeave (CRWV) closed at 53.82 on 30 December 2026, 27.17 percent lower than 52 weeks before, against a 52-week range of 37.40 to 138.25 (Stooq quote page, read in the owner's browser on 31 December 2026, SRC-033A) | T3 | confirmed | https://stooq.com/q/?s=crwv.us | 2026-12-30 | 2026-12-30 | Another price source with a different close | Date 2026-12-30 22:00:00 | D2 | B2 |

## 2. Thesis, methods and the data to dig (from engine/faultlines/DIGMAP.json)

Thesis: Data centers are paid for more and more with debt, much of it in special companies off the builders' books. GPU cloud firms owe billions due in 2027 while their bonds yield as much as junk. If AI revenue comes in below plan, the weakest borrowers fail and the losses reach bond funds, insurers and private credit.

Methods that can test it: TD-05 (Bubble test), TD-11 (Reflexivity), TD-01 (Rollover clock), TD-08 (Contagion through links), TD-06 (Financial conditions and recession odds).

| dig item | what | where | status |
|---|---|---|---|
| D-06-01 | The Nasdaq Composite, daily | FRED NASDAQCOM | have |
| D-06-02 | GPU cloud firms' debt due by year, ratings and bond yields | company statements, rating firms | browse |
| D-06-03 | The large cloud firms' spending plans for 2027 | earnings releases (late January and February 2027) | need |
| D-06-04 | Debt raised through data center project companies | rating firm and trade reports | need |
| D-06-05 | Which data center and AI computing borrowers owe 5 billion dollars or more, and their payments due by year | company statements, rating firm reports, trade reports | need |

## 3. Predictions registered

The Desk number is the registered one and is scored. The belief now column shows a later dated row in vault/beliefs.json where the court changed its view after pass C2.

| id | event | Desk | blind pool | market | belief now | methods |
|---|---|---|---|---|---|---|
| P35-16 | The Nasdaq Composite closes at 22,079.91 or lower (20 percent below its record close of 27,599.89 on 6 October 2026) on any day from 4 January to 30 June 2027. | 40 | 39.6 | none | 40 | TD-05, TD-06, TD-13 |
| P35-17 | CoreWeave files for bankruptcy, or misses a payment of interest or principal on its bonds or loans beyond the grace period, between 1 January and 31 December 2027. | 13 | 9.8 | 18.5 | 13 | TD-01, TD-11, TD-08 |
| P35-18 | The AI build-out line breaks in 2027: its break, as defined for FL-06, happens between 1 January and 31 December 2027. | 27 | 26.5 | none | 27 | TD-05, TD-11, TD-01 |

## 4. What would change the view

- A missed payment or a court filing by CoreWeave would settle P35-17.
- A Nasdaq close at or below 22,079.91 would settle P35-16.
- New long-term contracts from large customers would cut P35-17 and the break odds.

## 5. Gaps

- CoreWeave's filings sit on a service that asks automated clients for contact details. The company's own site has its statements (browse list).
- Totals for project company debt and GPU-backed loans across the industry.
- Rental prices for GPUs over time.

Information, not instruction.
