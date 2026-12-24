# VERIFY R29: check of the three lanes, the questions file and the eight predictions

Checked 2026-12-24 by recomputing every T0 number from the saved records in round29/records (34 files, checksums in INDEX.json), and by rereading the Federal Register API answers for the five rules cited. Secondary pages are named where used. Kalshi and x.com were not opened. One agent did the verifying (Standard tier), which is weaker than an independent verifier. The script is kept outside the repo (scratchpad), and every value it checks is listed below so anyone can redo it from the records.

## Verdict

All 40 recomputed numbers match the records. Three wording problems were fixed before the cards were written (listed at the end). One identity check added a fact the lanes had missed: more than half of the rise in the US net debt to the world in Q3 2026 came from price changes, not new borrowing.

## Numbers recomputed from the records

| check | recomputed | in the files | result |
|---|---|---|---|
| Checksums of the 34 record files | all 34 | INDEX.json | match |
| Foreign-held US currency, end Q3 2026 (ROWCURQ027S) | 1,106.486 billion | 1,106.5 billion | match |
| 3-month bill rate, November 2026 (TB3MS) | 4.12% | 4.12% | match |
| Interest saved on currency held abroad | 45.59 billion a year | about 46 billion | match |
| Current account 2024, 2025, Q1 to Q3 2026 (IEABC) | minus 1,198.6, minus 1,177.1, minus 834.0 billion | same | match |
| Current account Q3 2026 | minus 361.4 billion | used in the identity check | match |
| Net international investment position, end Q2 and Q3 2026 (IIPUSNETIQ) | minus 22.43 and minus 23.18 trillion | same | match |
| Primary income 2017, 2019, 2024, 2025, Q1 to Q3 2026 (IEABCPI) | 257.9, 247.4, minus 68.7, minus 47.6, minus 60.4 billion | same | match |
| Negative quarters since 2023 Q4 | 11 of 12 | 11 of 12 | match |
| Negative quarters before 2023 Q4 in the FRED copy (from 1999) | one, 2001 Q3 | one, 2001 Q3 | match |
| Top 1% share of net worth, 2026 Q2 and Q3, 2016 Q3, 1989 Q3 (new vintage) | 29.1, 29.0, 30.7, 22.8 | same | match |
| Peak of the top 1% net worth share (new vintage) | 30.7 in 2016 Q3 | same | match |
| Top 0.1% net worth share 2026 Q2 | 12.9 | 12.9 | match |
| Bottom 50% net worth share 2026 Q2 and Q3 | 2.4 and 2.5 | same | match |
| Top 1%, top 0.1%, bottom 50% share of stocks and funds, 2026 Q3 | 46.8, 21.9, 0.4 | same | match |
| Peak of the top 1% stocks share (new vintage) | 52.7 in 2018 Q4 | same | match |
| Top 1% net worth share 2026 Q2 in the vintage of 1 December 2026 (ALFRED) | 32.5 | 32.5 (the old figure) | match |
| Wealth gain 2019 Q4 to 2026 Q2 | 107.7 to 187.3 trillion, 79.6 trillion | same | match |
| Shares of that gain: top 1%, top 10%, bottom 50% | 27.6%, 65.4%, 3.4% | same | match |
| Defined contribution accounts, total and shares (2026 Q3) | 14.32 trillion. 90th to 99th percentile 48.3%, 50th to 90th 36.3%, top 1% 11.2%, bottom 50% 4.3% | same | match |
| Defined benefit entitlements, total and 50th to 90th share | 18.59 trillion, 59.8% | same | match |
| Top 1% and bottom 50% share of stocks, funds and DC accounts | 40.4% and 1.1% | same | match |
| Adding DB entitlements | 33.3% and 1.4% | same | match |
| Prices since January 2000 to November 2026: durables, services, electricity | minus 1.3%, plus 127.9%, plus 145.3% | same | match |
| Electricity over 2 years and 1 year to November 2026 | plus 10.9% and plus 3.7% | same | match |
| Average weekly hours, latest (AWHAETP, AWHNONAG) | 34.4 and 33.8 | same | match |
| Real GDP per person, 2025 over 1930 (GDPCA over B230RC0A052NBEA) | 7.92 times | 7.9 times | match |

## Identity check (R-IDENTITY-CHECK)

| check | result |
|---|---|
| Change in the net international investment position, Q2 to Q3 2026 | minus 757.1 billion |
| Current account deficit, Q3 2026 | minus 361.4 billion |
| Difference (price changes, exchange rates and other) | minus 395.7 billion. More than half the rise came from price changes, mostly gains on US assets that foreigners own. Added to the fence lane and the questions file |

## Federal Register records (D3)

| check | result |
|---|---|
| Executive order, 90 FR 38921, document 2025-15340, 12 August 2025 | matches the API |
| Proposed rule, document 2026-06178, 31 March 2026 | matches the API |
| Final rule, 91 FR 81280, document 2026-25049, published 10 December 2026, effective 16 February 2027, 99 pages | matches the API. Only the abstract and dates were read |
| Interim final rule on remote access, 91 FR 74970, document 2026-23529, 19 November 2026 | matches the API abstract. The country list (Indonesia, Malaysia, Singapore, Thailand, Brazil) is from the abstract |
| Entity List rule, 91 FR 84485, document 2026-26009, published 22 December 2026, effective 18 December | matches the API. 47 entities and 12 destinations from the abstract. The Malaysian names were not counted |

## Release dates (R-CALENDAR)

| check | result |
|---|---|
| BEA date for the 2026 Q4 international accounts | Not on BEA's schedule page on 24 December 2026. The 2025 Q4 release came on 25 March 2026. P29-01 uses 31 March 2027 and moves with BEA's own date |
| Fed Z.1 next release | 11 March 2027 at noon (Fed Z.1 page, read 24 December 2026). P29-04 uses 31 March 2027 |

## Secondary items kept as secondary

| check | result |
|---|---|
| SARA reaching 22 million people | match. First from a search summary of the Finance Ministry page, so the claim was set to D1 with no quote. The round gate flagged it on 24 December 2026, the page was then read: "22 juta rakyat menerima SARA RM100" (records/mof_kenyataan_prabelanjawan_2027.html). Now D3 |
| Petronas dividend of 32 billion ringgit for 2027 | Matches the budget claim on file (R24B-40). The report used is secondary |
| Brent assumption 85 or 78 dollars | Unresolved conflict. Left open |
| EU wallets 24 of 27 expected to miss | One news report (Euronews). Not checked against a Commission list |
| PJM 2028/29 results | Read from PJM's own report summary through search. The uncapped 554.72 dollars figure is from PJM |

## Wording fixed before the cards

| check | fix |
|---|---|
| "since 1960" for primary income | The FRED copy starts in 1999. Changed in the questions file, the fence lane and P29-01 |
| Bootstrap result called "chance that the Desk is truly better" | Changed to "share of resamples in which the Desk comes out ahead, a rough guide, not a probability of skill" |
| 1930 hours compared with today's hours as if alike | Marked as different coverage, a rough guide only |
| Alaska 2025 dividend stated from memory in P29-07 | Removed. Only the 2026 figure on file (L4-22) is used |
