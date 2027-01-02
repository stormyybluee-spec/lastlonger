# R35E: Commercial property debts coming due. Office loans, bank failures and the 2027 wall

Lane R35E, Round 35 (REQ-032, Phase 7 of the fault line plan). As-of date 2026-12-30. Run inline by the main loop under the round gate in required mode. Line FL-05. General education, not advice.

Predictions covered: P35-13, P35-14, P35-15.

Records pulled today are in round35/records with checksums in INDEX.json. Records from the Phase 5 scan of the same day are cited by their FL5 ids in engine/faultlines/FL_2026-12-30.json. Facts that came only from search results say so.

## 0. The short version

1. Seven US banks failed in 2026. The largest was United Fidelity Bank of Evansville, Indiana, with 5.92 billion dollars in assets, on 27 November. No failure of 10 billion dollars or more since First Republic Bank on 1 May 2023 (R35E-01, R35E-02).
2. Office loans in commercial mortgage bonds were 12.33 percent delinquent in October 2026 and 11.87 percent in November by trade reports (the November story read in the owner's browser on 31 December 2026), still the highest of any property type. The overall rate fell to 7.73 percent in November (R35E-03, R35E-04).
3. Bank delinquency on commercial property loans was 1.48 percent in the latest quarter, half the break trigger of 3.00 (R35E-06).
4. Desk numbers: 43 for an office rate of 12.00 or more in March 2027, 6 for bank delinquency of 1.60 or more for the first quarter of 2027 (belief now 9, section 3), 9 for a break in 2027.

## 1. Claims

| id | claim | tier | status | source (url) | source date | as-of date | falsifier | quote | depth | grade |
|---|---|---|---|---|---|---|---|---|---|---|
| R35E-01 | The FDIC lists 7 bank failures in 2026, the largest United Fidelity Bank FSB, Evansville, Indiana, on 27 November with 5,915,451 thousand dollars in assets | T0 | confirmed | https://banks.data.fdic.gov/api/failures?sort_by=FAILDATE&sort_order=DESC&limit=15&format=json | 2026-12-30 | 2026-11-27 | A later FDIC correction | UNITED FIDELITY BANK FSB | D3 | A1 |
| R35E-02 | Among the 15 newest failures in the FDIC list (12 March 2023 to 27 November 2026), the last with 10 billion dollars or more in assets was First Republic Bank on 1 May 2023 | T0 | confirmed | https://banks.data.fdic.gov/api/failures?sort_by=FAILDATE&sort_order=DESC&limit=15&format=json | 2026-12-30 | 2026-11-27 | A failure missing from the list | FIRST REPUBLIC BANK | D3 | A1 |
| R35E-03 | The overall delinquency rate on commercial mortgage bonds fell 14 basis points to 7.73 percent in November 2026, its second monthly fall from 8.02 percent in September | T4 | plausible | https://www.credaily.com/briefs/cmbs-delinquency-rate-falls-14-bps-to-7-73-in-november/ | 2026-12 | 2026-11-30 | The data firm's own report | Falls 14 bps to 7.73% | D1 | B2 |
| R35E-04 | The office delinquency rate on commercial mortgage bonds was 12.33 percent in October 2026, the highest of any property type, and fell 46 basis points to 11.87 percent in November as cures outweighed new delinquencies, by the trade report itself (Connect CRE, 2 December 2026, read in the owner's browser on 31 December 2026, SRC-033A). The overall rate fell 14 basis points to 7.73 percent, after a peak of 8.02 percent in September 2026. Trepp's own page is not yet read (BLK-048). The year of the November figure follows from the October one (12.33 minus 0.46) | T4 | confirmed (the trade report's figures), Trepp's own page not read | https://www.connectcre.com/stories/office-leads-as-cmbs-delinquencies-resume-upward-climb-in-october/, https://www.connectcre.com/stories/cmbs-delinquencies-ease-downward-in-november-as-resolutions-predominate/ (the November story read in the owner's browser on 31 December 2026, SRC-033A) | 2026-12-02 | 2026-11-30 | The data firm's report with another figure | fell 46 bps to 11.87% | D1 | B2 |
| R35E-05 | A rating firm's own measure of 30-day delinquency on rated private-label commercial mortgage bonds edged up 8 basis points to 7.8 percent in November 2026 | T4 | plausible | https://www.kbra.com/publications/fGwTLzQM | 2026-12 | 2026-11-30 | The firm's report with another figure | edged higher to 7.8% | D1 | B2 |
| R35E-06 | Bank delinquency on commercial property loans (FRED DRCRELEXFACBS) was 1.48 percent in the latest quarter on the Phase 5 board | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRCRELEXFACBS (engine/faultlines/BOARD_2026-12-30.json) | 2026-12-30 | 2026-09-30 | A revision of the series | n/a (computed from the saved file) | D2 | A1 |
| R35E-07 | Polymarket priced a US bank failure of any size by 31 January 2027 at 32 | T3 | confirmed | https://gamma-api.polymarket.com/public-search?q=bank%20failure&limit_per_type=25 | 2026-12-30 | 2026-12-30 | Prices move every day | n/a (market price) | D3 | B1 |
| R35E-08 | Since 2000 a US bank with 10 billion dollars or more in assets failed in 4 years, 2008, 2009, 2010 and 2023, in two clusters. Years with five or more failures and no large one were 2000, 2002, 2011 to 2017 and 2026. The 2023 failures came after two years with no failure at all | T0 | confirmed | https://banks.data.fdic.gov/api/failures?filters=FAILYR:%5B2000%20TO%202026%5D&fields=NAME,CITYST,FAILDATE,FAILYR,QBFASSET&sort_by=FAILDATE&sort_order=DESC&limit=1000&format=json | 2026-12-30 | 2026-11-27 | A failure missing from the FDIC list | n/a (computed from the saved file) | D3 | A1 |
| R35E-09 | Since 2015, bank delinquency on commercial property loans rose 0.12 or more over two quarters right after a two-quarter fall in 4 of 28 cases (14 percent), all at the shocks of early 2020 and early 2023. It fell for three quarters in a row to 1.48 in the third quarter of 2026 | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=DRCRELEXFACBS | 2026-12-30 | 2026-09-30 | A revision of the series | n/a (computed from the saved file) | D3 | A1 |
| R35E-10 | The Mortgage Bankers Association's survey of loan maturity volumes (released 9 February 2026, balances at 31 December 2025) puts commercial and multifamily mortgages scheduled to mature in 2026 at 875 billion dollars, 17 percent of 5.0 trillion outstanding and 9 percent less than in 2025, and in 2027 at 652 billion dollars. Banks and other depositories hold 396 billion of the 2026 maturities, 21 percent of their balance. The public note gives no bank figure for 2027, and the full survey is sold (MBA NewsLink, read in the owner's browser on 31 December 2026, SRC-033A) | T4 | confirmed | https://newslink.mba.org/mba-newslinks/2026/february/mba-newslink-tuesday-feb-10-2026/17-of-commercial-and-multifamily-mortgage-balances-to-mature-in-2026/ | 2026-02-09 | 2025-12-31 | MBA's next survey with other figures | $875 billion in scheduled maturities in 2026 and $652 billion in 2027 | D2 | B1 |

## 2. Thesis, methods and the data to dig (from engine/faultlines/DIGMAP.json)

Thesis: Commercial property loans written when rates were low must be refinanced at higher rates. Bank delinquency has eased, but office loans in mortgage bonds are still near their worst. A wave of maturities with values below the loans could hit banks that hold many of them.

Methods that can test it: TD-01 (Rollover clock), TD-09 (Defaults come in clusters), TD-08 (Contagion through links), TD-04 (Financial cycle).

| dig item | what | where | status |
|---|---|---|---|
| D-05-01 | Bank delinquency on commercial property loans, quarterly | FRED DRCRELEXFACBS | have |
| D-05-02 | Delinquency of office loans in mortgage bonds, monthly | Trepp | browse |
| D-05-03 | Commercial mortgages maturing in 2027 and 2028 | Mortgage Bankers Association | browse |
| D-05-04 | Failed banks | FDIC failed bank list | have |
| D-05-05 | FDIC failures by year with total assets, since 2000 | FDIC failed bank list | have |

## 3. Predictions registered

The Desk number is the registered one and is scored. The belief now column shows a later dated row in vault/beliefs.json where the court changed its view after pass C2.

| id | event | Desk | blind pool | market | belief now | methods |
|---|---|---|---|---|---|---|
| P35-13 | The delinquency rate on US commercial real estate loans excluding farmland at all commercial banks is 1.60 percent or more for the first quarter of 2027. | 6 | 6.1 | none | 9 | TD-01, TD-13 |
| P35-14 | Trepp's delinquency rate for office loans in US commercial mortgage bonds (CMBS) is 12.00 percent or more for March 2027. | 43 | 43.0 | none | 43 | TD-01, TD-09 |
| P35-15 | The commercial property line breaks in 2027: its break, as defined for FL-05, happens between 1 January and 31 December 2027 (for part a, any first release published in 2027). | 9 | 9.1 | none | 9 | TD-01, TD-08 |

## 4. What would change the view

- A failure of a bank with 10 billion dollars or more would settle the break.
- A November office rate confirmed below 11.5 would cut P35-14.
- A jump in bank delinquency in the 2026 Q4 release would raise P35-13 and the break odds.

## 5. Gaps

- Trepp's own monthly report (the trade site refused the Desk, 403). Browse list.
- The 2027 maturity totals from the Mortgage Bankers Association (browse list).
- Office vacancy by city.

Information, not instruction.
