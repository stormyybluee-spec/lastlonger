# R35B: US Treasury market plumbing. What the debt limit, the cash refill and repo clearing do to funding in 2027

Lane R35B, Round 35 (REQ-032, Phase 7 of the fault line plan). As-of date 2026-12-30. Run inline by the main loop under the round gate in required mode. Line FL-02. General education, not advice.

Predictions covered: P35-04, P35-05, P35-06.

Records pulled today are in round35/records with checksums in INDEX.json. Records from the Phase 5 scan of the same day are cited by their FL5 ids in engine/faultlines/FL_2026-12-30.json. Facts that came only from search results say so.

## 0. The short version

1. Room under the debt limit was about 393 billion dollars on 28 December 2026 (40,711 billion counted against a limit of 41,104 billion). Forecasters expect the limit to bind in February or March 2027 and cash to run out late in 2027 (R35B-03, R35B-08, R35B-10).
2. Funding is calm for now: SOFR was 6 basis points over the interest on reserves rate on 29 December. It reached 15 or more on only 9 days since 2021, and 8 of them came in late 2025 when the Treasury rebuilt its cash after the last rise in the limit (R35B-01, R35B-02).
3. The 2025 spikes came about 100 days after the debt limit rose because the Fed's reverse repo, 237 billion dollars in early July 2025, drained first. That buffer is now empty, so a refill in 2027 would hit bank reserves at once (R35B-12).
4. The Fed's repo facility lent up to 22.75 billion dollars against Treasuries on 27 November 2026. It passed 25 billion on only 2 days since 2025 (R35B-06).
5. Central clearing of Treasury repo becomes required on 30 June 2027, a quarter end (R35B-09).
6. Desk numbers: 16 for a 15 basis point gap between 1 April and 30 September 2027, 21 for 25 billion of Fed repo in Q1 2027, 8 for a break in 2027.

## 1. Claims

| id | claim | tier | status | source (url) | source date | as-of date | falsifier | quote | depth | grade |
|---|---|---|---|---|---|---|---|---|---|---|
| R35B-01 | SOFR was 4.21 percent and the interest on reserve balances rate 4.15 percent on 29 December 2026, a gap of 6 basis points | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=SOFR | 2026-12-30 | 2026-12-29 | A revision of the published rates | n/a (computed from the saved file) | D3 | A1 |
| R35B-02 | SOFR stood 15 basis points or more above IORB on 9 days since July 2021: 1 October 2024 and 16, 28 and 31 October, 3, 26 and 28 November, 1 and 31 December 2025. The 2026 high was 13 on 30 November | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=IORB | 2026-12-30 | 2026-12-29 | A data revision | n/a (computed from the saved file) | D3 | A1 |
| R35B-03 | Debt subject to the limit was about 40,710,947 million dollars against a statutory limit of 41,103,996 million on 28 December 2026, leaving about 393 billion | T0 | confirmed | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit?sort=-record_date&page[size]=40 | 2026-12-30 | 2026-12-28 | A later Daily Treasury Statement with other totals | n/a (table values) | D3 | A1 |
| R35B-04 | The Treasury's cash account closed at 947,561 million dollars on 28 December 2026, up from 877,329 million on 24 December | T0 | confirmed | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance?sort=-record_date&page[size]=40 | 2026-12-30 | 2026-12-28 | A correction to the statement | n/a (table values) | D3 | A1 |
| R35B-05 | Bank reserves were 2,950,373 million dollars on 23 December 2026 and the Fed's reverse repo held 0.725 billion on 29 December | T0 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=WRESBAL | 2026-12-30 | 2026-12-29 | A revision of the weekly release | n/a (computed from the saved file) | D3 | A1 |
| R35B-06 | Treasury repo at the Fed's standing facility reached 22.75 billion dollars on 27 November 2026. It was 25 billion or more on 2 days since 2025: 29.4 billion on 31 October 2025 and 31.5 billion on 31 December 2025 | T0 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=RPONTSYD | 2026-12-30 | 2026-12-29 | A revision of the operation results | n/a (computed from the saved file) | D3 | A1 |
| R35B-07 | Kalshi prices a law raising the debt limit at 7 to 10 before 1 March 2027, 37 to 40 before 1 July, 60 to 63 before 1 October and 89 to 91 before 1 January 2028 (bid to ask) | T3 | confirmed | https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXDEBTLIMITINCREASE&limit=200 | 2026-12-30 | 2026-12-30 | Prices move every day | n/a (market prices) | D3 | B1 |
| R35B-08 | A taxpayer group projects the debt limit will be hit in February 2027 and cash will run out in December 2027, or November 2027 with lower receipts | T4 | plausible | https://www.ntu.org/publications/detail/debt-limit-likely-to-be-hit-in-february-with-the-x-date-reached-by-december-2027 | 2026-11 | 2026-12-30 | A Treasury letter giving another date | debt limit likely to be hit in February | D1 | B2 |
| R35B-09 | The SEC's extension sets the compliance dates for central clearing at 31 December 2026 for eligible cash Treasury trades and 30 June 2027 for eligible repo. The SEC's own page on the rules, last updated 2 December 2026 and read in the owner's browser on 31 December 2026 (SRC-033A), gives the same dates and shows no newer change | T1 | confirmed | https://www.federalregister.gov/api/v1/documents/2025-03351.json?fields[]=dates&fields[]=title&fields[]=effective_on&fields[]=abstract&fields[]=html_url and https://www.sec.gov/featured-topics/treasury-clearing-implementation | 2025-02 | 2026-12-31 | A later extension in the Federal Register | n/a (rule text) | D3 | A1 |
| R35B-10 | Other forecasts put the date cash runs out in a window from August to December 2027, and one bank's analysts in November 2027 with a risk from August | T4 | plausible | https://fortune.com/2026/11/09/us-debt-limit-outlook-xdate-deadline-default-congress-summer-recess/, search result summary, 30 December 2026 | 2026-11-09 | 2026-12-30 | A Treasury estimate | n/a (summary of several forecasts) | D0 | C2 |
| R35B-11 | SOFR passed IORB by 15 basis points or more on 8 days from 16 October to 31 December 2025, a quarter after the July 2025 rise in the debt limit, which the Desk reads as the cash refill draining reserves | T3 | plausible | https://fred.stlouisfed.org/graph/fredgraph.csv?id=SOFR | 2026-12-30 | 2025-12-31 | Evidence that another cause drove the 2025 spikes | n/a (computed from the saved file) | D3 | B1 |
| R35B-12 | In 2025 the Fed's reverse repo held 237.3 billion dollars on 2 July, the week the debt limit rose, and first fell below 50 billion on 14 August, while the Treasury's cash rose from 360 billion to 805 billion by 1 October. The first day with SOFR 15 basis points over IORB came on 16 October. The reverse repo held 0.725 billion on 29 December 2026, so that buffer is gone | T0 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=RRPONTSYD, https://fred.stlouisfed.org/graph/fredgraph.csv?id=WTREGEN | 2026-12-30 | 2026-12-29 | A revision of the weekly and daily releases | n/a (computed from the saved file) | D3 | A1 |
| R35B-13 | Treasuries were only part of the Fed's repo on its busiest days: 31.5 of 74.6 billion dollars on 31 December 2025, and 8.2 of 41.7 billion on 30 November 2026, the busiest day of 2026, when mortgage bonds made up the rest. Treasuries alone never reached 25 billion in 2026 | T0 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=RPONTSYD, https://fred.stlouisfed.org/graph/fredgraph.csv?id=RPONMBSD | 2026-12-30 | 2026-12-29 | A revision of the operation results | n/a (computed from the saved file) | D3 | A1 |

## 2. Thesis, methods and the data to dig (from engine/faultlines/DIGMAP.json)

Thesis: The Treasury market runs on borrowed money with almost no spare cash left in the Fed's reverse repo facility. When the debt limit deal comes, the Treasury refills its cash from bank reserves while hedge funds hold large borrowed Treasury trades. A jump in repo rates could force those trades to unwind.

Methods that can test it: TD-03 (Leverage and margin spiral), TD-10 (Sovereign funding pressure), TD-12 (The money view: par and the backstop).

| dig item | what | where | status |
|---|---|---|---|
| D-02-01 | SOFR and the rate on reserves, daily | FRED SOFR, IORB | have |
| D-02-02 | Use of the Fed's standing repo operations, daily | FRED RPONTSYD | have |
| D-02-03 | Bank reserves and the reverse repo buffer | FRED WRESBAL, RRPONTSYD | have |
| D-02-04 | Treasury cash and debt under the limit | Daily Treasury Statement | have |
| D-02-05 | Leveraged fund positions in Treasury futures | CFTC Traders in Financial Futures | have |
| D-02-06 | Auction results: bid to cover and how far the high yield sat above the market | TreasuryDirect | have |
| D-02-07 | Fed repo by collateral type (Treasuries, mortgage bonds, agency debt), daily | FRED RPONTSYD, RPONMBSD, RPONAGYD | have |

## 3. Predictions registered

The Desk number is the registered one and is scored. The belief now column shows a later dated row in vault/beliefs.json where the court changed its view after pass C2.

| id | event | Desk | blind pool | market | belief now | methods |
|---|---|---|---|---|---|---|
| P35-04 | SOFR is 15 basis points or more above the interest rate on reserve balances (IORB) on at least one business day from 1 April to 30 September 2027. | 16 | 14.3 | none | 16 | TD-03, TD-10, TD-12 |
| P35-05 | The Federal Reserve's standing repo operations take in 25 billion dollars or more of Treasury collateral on at least one day from 1 January to 31 March 2027. | 21 | 21.4 | none | 16 | TD-10, TD-12 |
| P35-06 | The Treasury plumbing line breaks in 2027: its break, as defined for FL-02, happens between 1 January and 31 December 2027. | 8 | 7.6 | none | 8 | TD-03, TD-10, TD-12 |

## 4. What would change the view

- A debt limit deal early in 2027 with a slow cash refill would cut P35-04.
- Fed bill buying large enough to keep reserves above 3,000 billion would cut both repo predictions.
- A delay of the 30 June 2027 clearing date would remove one quarter-end risk.

## 5. Gaps

- The Treasury's own cash forecast and the date cash runs out are not published.
- The size of leveraged cash and futures trades beyond what futures data show.
- The SEC page on clearing refused the Desk's fetch (403). The rule text came from the Federal Register.

Information, not instruction.
