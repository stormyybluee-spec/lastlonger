# R35C: Japan rates and the yen. Intervention, the 30-year yield and the carry trade

Lane R35C, Round 35 (REQ-032, Phase 7 of the fault line plan). As-of date 2026-12-30. Run inline by the main loop under the round gate in required mode. Line FL-03. General education, not advice.

Predictions covered: P35-07, P35-08, P35-09.

Records pulled today are in round35/records with checksums in INDEX.json. Records from the Phase 5 scan of the same day are cited by their FL5 ids in engine/faultlines/FL_2026-12-30.json. Facts that came only from search results say so.

## 0. The short version

1. Japan's Ministry of Finance bought yen on 6 days in 2026: 30 April, 4 May and 6 May (11.7 trillion yen) and 30 July, 31 July and 3 August (15.4 trillion yen). The monthly reports show none from 29 September to 28 December (R35C-01, R35C-02).
2. The dollar cost 161.83 yen on 24 December. Its 2026 high, 163.86 on 29 July, came one day before the July buying (R35C-04).
3. The 30-year bond yield was 4.032 percent on 25 December. Its record close is 4.168 on 6 October 2026 (R35C-05).
4. Since August the dollar sat at 160 yen or more on 19 days with no action, all below the July high. The 2026 actions came at new highs, so a new high above about 164 or a fast fall is the likely trigger (R35C-12).
5. Since 1971 the yen rose 7 percent or more within 10 business days in 16 episodes, 4 of them since 2000 (R35C-07).
6. Desk numbers: 56 for yen buying in the first half of 2027, 36 for a 30-year yield above 4.30 by 31 March, 27 for a break in 2027.

## 1. Claims

| id | claim | tier | status | source (url) | source date | as-of date | falsifier | quote | depth | grade |
|---|---|---|---|---|---|---|---|---|---|---|
| R35C-01 | The Ministry bought yen and sold dollars on 30 April (62,787), 4 May (7,802) and 6 May 2026 (46,759), 117,349 hundred million yen in April to June, and on 30 July (79,756), 31 July (55,523) and 3 August (18,714), 153,993 hundred million yen in July to September | T0 | confirmed | https://www.mof.go.jp/policy/international_policy/reference/feio/foreign_exchange_intervention_operations.csv | 2026-11-09 | 2026-09-30 | A revised table | 米ドル売り・日本円買い | D3 | A1 |
| R35C-02 | The monthly reports show intervention of 0 yen from 29 September to 28 October, 29 October to 26 November and 27 November to 28 December 2026 | T0 | confirmed | https://www.mof.go.jp/policy/international_policy/reference/feio/data/monthly/20261230.html | 2026-12-30 | 2026-12-28 | A later revision | 0円 | D3 | A1 |
| R35C-03 | Yen buying happened in 10 of 71 half-years since April 1991 and in 5 of the last 10 (2022 H2, 2024 H1, 2024 H2, 2026 H1, 2026 H2) | T0 | confirmed | https://www.mof.go.jp/policy/international_policy/reference/feio/foreign_exchange_intervention_operations.csv | 2026-12-30 | 2026-12-28 | A count error found on recheck | n/a (computed from the saved file) | D3 | A1 |
| R35C-04 | The noon dollar rate in New York was 161.83 yen on 24 December 2026. The 2026 high was 163.86 on 29 July, the day before the July buying | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXJPUS | 2026-12-30 | 2026-12-24 | A revision of the noon rates | n/a (computed from the saved file) | D3 | A1 |
| R35C-05 | The 30-year JGB yield was 4.032 percent on 25 December 2026. The record close is 4.168 on 6 October 2026. The fourth quarter range was 3.867 to 4.168 | T3 | confirmed | https://www.mof.go.jp/jgbs/reference/interest_rate/jgbcm.csv | 2026-12-30 | 2026-12-25 | A revision of the Ministry's table | n/a (computed from the saved file) | D3 | A1 |
| R35C-06 | Since 2023, 49 percent of 62-business-day windows held a rise of more than 0.268 in the 30-year yield at some point, 65 percent since 2025. A rise of 0.50 within 20 business days happened in 1 of 953 windows (0.509 to 7 April 2025) | T3 | confirmed | https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv | 2026-12-30 | 2026-12-25 | A recount on the full table | n/a (computed from the saved file) | D3 | A1 |
| R35C-07 | The yen rose 7 percent or more against the dollar within 10 business days in 16 episodes since 1971, 4 of them since 2000 (October 2008, February 2016, March 2020, August 2024) | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXJPUS | 2026-12-30 | 2026-12-24 | A recount with another rule for episodes | n/a (computed from the saved file) | D3 | A1 |
| R35C-08 | Polymarket priced no Bank of Japan change in January 2027 at 96.5 and a 0.25 point rise in March at 72.5 | T3 | confirmed | https://gamma-api.polymarket.com/public-search?q=Bank%20of%20Japan&limit_per_type=25 | 2026-12-30 | 2026-12-30 | Prices move every day | n/a (market prices) | D3 | B1 |
| R35C-09 | The 30-year auction on 8 December 2026 drew solid demand, as reported | T4 | plausible | https://theedgemalaysia.com/node/828881 | 2026-12-08 | 2026-12-08 | The Ministry's auction result showing a weak bid to cover ratio | drew solid demand | D1 | B2 |
| R35C-10 | Writers disagree on the size of the carry trade: one puts it near 261 billion dollars, far below claims of trillions, and another expects gradual unwinding with sharp drops at times | T5 | speculative | https://seekingalpha.com/article/4857082-yen-carry-trade-fears-blown-out-of-proportion, https://www.aberdeeninvestments.com/en-lu/institutional/insights-and-research/the-yen-carry-trade-is-not-dying-it-is-evolving | 2026 | 2026-12-30 | Official position data showing a larger trade | n/a (opinions) | D1 | C3 |
| R35C-11 | In 2024 the Ministry bought yen on 29 April, 1 May, 11 July and 12 July, 153,233 hundred million yen in all | T0 | confirmed | https://www.mof.go.jp/policy/international_policy/reference/feio/foreign_exchange_intervention_operations.csv | 2026-11-09 | 2024-12-31 | A revised table | 米ドル売り・日本円買い | D3 | A1 |
| R35C-12 | From 4 August to 24 December 2026 the dollar was at 160 yen or more on 19 of 99 days with no yen buying. Its high in that time, 162.17 on 16 December, stayed below the July high of 163.86. The 2026 actions came the day after a high (160.23 before 30 April, 163.86 before 30 July) with moves of about 1 percent in 20 days, while each first day of action in 2022 and 2024 followed a rise of 3.1 to 5.7 percent in 20 business days | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXJPUS, https://www.mof.go.jp/policy/international_policy/reference/feio/foreign_exchange_intervention_operations.csv | 2026-12-30 | 2026-12-24 | A recount on the same files | n/a (computed from the saved file) | D3 | A1 |
| R35C-13 | Since 2023, in 62-day windows that began after a 62-day fall in the 30-year yield, the yield rose more than 0.268 at some point in 63 of 172 windows (37 percent), against 384 of 720 (53 percent) after a rise. The yield fell 0.095 in the 62 business days to 30 November 2026 | T3 | confirmed | https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv | 2026-12-30 | 2026-11-30 | A recount on the full table | n/a (computed from the saved file) | D3 | A1 |

## 2. Thesis, methods and the data to dig (from engine/faultlines/DIGMAP.json)

Thesis: Japan is raising rates from near zero while its 30-year yield sits near a record and the yen is weak enough to have drawn record intervention in 2026. Money borrowed in yen to buy assets abroad can rush home if the yen jumps or yields spike, as in August 2024.

Methods that can test it: TD-07 (Currency attack and carry unwind), TD-10 (Sovereign funding pressure), TD-03 (Leverage and margin spiral), TD-12 (The money view: par and the backstop).

| dig item | what | where | status |
|---|---|---|---|
| D-03-01 | Japan's government bond yields, daily | Ministry of Finance jgbcme | have |
| D-03-02 | Yen per dollar, daily | FRED DEXJPUS | have |
| D-03-03 | Intervention records, monthly and daily | Ministry of Finance | have |
| D-03-04 | Bond auction results (bid to cover, tail) | Ministry of Finance | need |
| D-03-05 | Yen positions of leveraged funds | CFTC Traders in Financial Futures | need |
| D-03-06 | Weekly flows of Japanese money into and out of foreign bonds | Ministry of Finance | need |

## 3. Predictions registered

The Desk number is the registered one and is scored. The belief now column shows a later dated row in vault/beliefs.json where the court changed its view after pass C2.

| id | event | Desk | blind pool | market | belief now | methods |
|---|---|---|---|---|---|---|
| P35-07 | The 30-year Japanese government bond yield closes above 4.30 percent on any business day from 4 January to 31 March 2027. | 36 | 32.4 | none | 36 | TD-07, TD-10, TD-13 |
| P35-08 | Japan's Ministry of Finance buys yen in the currency market (yen-buying intervention) on any day from 1 January to 30 June 2027. | 56 | 56.0 | none | 56 | TD-07, TD-12 |
| P35-09 | The Japan rates and yen line breaks in 2027: its break, as defined for FL-03, happens between 1 January and 31 December 2027. | 27 | 26.8 | none | 27 | TD-07, TD-03, TD-10 |

## 4. What would change the view

- A rise in the Bank of Japan rate on 22 January 2027, priced at 3.5 percent, would raise the yen and the break odds.
- A dollar above 165 yen would raise P35-08 sharply.
- A weak 30-year auction in January to March would raise P35-07.

## 5. Gaps

- Weekly flows of Japanese money into and out of foreign bonds (Ministry table not read this round).
- The size of the carry trade (no official measure).
- Futures positions in yen (CFTC table not read this round).

Information, not instruction.
