# Round 35 checks: every number recomputed, every quote found

Written 2026-12-30 by the Desk. Each number in the lanes and the predictions was recomputed with a script (scratchpad build_verify.py) from the saved records in round35/records (checksums in INDEX.json) and searched for in the text. Facts that came only from search results are marked as such in the lanes and are not in this table, except the four blind estimator claims checked at the end. Information, not instruction.

## Numbers

| check | recomputed | in the files | result |
|---|---|---|---|
| CCC spread: last value, 2026 high, days at 15 or more | 13.35 on 2026-12-29, high 14.17 on 2026-11-25, 0 days at 15 or more | 13.35, 14.17 | match |
| CCC spread rise in 2026 | 8.85 on 2025-12-31, change 4.50 | 8.85, 4.50 | match |
| SOFR minus IORB on 29 December 2026 | SOFR 4.21, IORB 4.15, gap 6 bp | 4.21, 4.15 | match |
| Days with SOFR 15 bp or more over IORB, and the 2026 high | 9 days: 2024-10-01, 2025-10-16, 2025-10-28, 2025-10-31, 2025-11-03, 2025-11-26, 2025-11-28, 2025-12-01, 2025-12-31. 2026 high 13 on 2026-11-30 | 9 days, 13 on 30 November | match |
| Debt subject to the limit and the limit on the last statement day | 2026-12-28: subject 40,710,947 million, limit 41,103,996 million, room 393.0 billion | 40,710,947, 41,103,996, 393 billion | match |
| Treasury cash account closing balance | 947561.0 on 2026-12-28, 877329.0 on 2026-12-24 (million) | 947,561, 877,329 | match |
| Reserves and reverse repo | reserves 2,950,373 on 2026-12-23, reverse repo 0.725 on 2026-12-29 | 2,950,373, 0.725 | match |
| Fed repo against Treasuries: high since July 2026, days at 25 billion or more since 2025 | high 22.75 on 2026-11-27, days [('2025-10-31', 29.4), ('2025-12-31', 31.5)] | 22.75, 29.4, 31.5 | match |
| Japan's yen buying in 2026, days and amounts (hundred million yen) | Apr 30 62,787, May 4 7,802, May 6 46,759, Jul 30 79,756, Jul 31 55,523, Aug 3 18,714, total 271,341 | 62,787, 7,802, 46,759, 79,756, 55,523, 18,714, 117,349, 153,993 | match |
| Japan's yen buying in 2024 (hundred million yen) | 4 days, total 153,233 | 153,233 | match |
| Half-years with yen buying since April 1991 | 10 of 71 half-years (counting 1991 H1 from April as one: 10 of 72), last 10: 5 | 10 of 71, 5 of the last 10 | match |
| Monthly intervention totals, 29 September to 28 December 2026 | 0円, 0円, 0円 | 0円 | match |
| Yen per dollar: last and 2026 high | 161.83 on 2026-12-24, high 163.86 on 2026-07-29 | 161.83, 163.86 | match |
| Yen rises of 7 percent within 10 business days since 1971 | 16 episodes, 4 since 2000 | 16 episodes, 4 of them since 2000 | match |
| 30-year JGB yield, last value in the current month file | R8.12.25 4.032 | 4.032 | match |
| China new-home prices falling month on month, September to November 2026 | [49, 49, 49] of 70 | 49 of 70 | match |
| China second-hand prices falling month on month | [59, 58, 63] of 70 | 59, 58 and 63 | match |
| China new-home prices below a year before | [64, 63, 61] of 70 | 64, 63 and 61 | match |
| FDIC failures in 2026 and the last of 10 billion dollars or more | 7 in 2026, largest UNITED FIDELITY BANK FSB 5,915,451 thousand, last big one FIRST REPUBLIC BANK on 5/1/2023 | 5,915,451, First Republic Bank on 1 May 2023 | match |
| Nasdaq: last, 12-month high, low after the high, threshold share | 24,936.33, high 27,599.89 on 2026-10-06, low 22,617.73 on 2026-11-20 (18.1 percent), 22,079.91 is 80.0 percent of the high and 11.5 percent under the last close | 24,936.33, 27,599.89, 22,617.73, 18.1 percent, 80.0 percent, 11.5 percent | match |
| Bitcoin: last close, change in 2026, 2026 low, distance to 40,000 | 47,982.14, from 87,696.00 (-45.3 percent), low 43,023.47 on 2026-12-04, 16.6 percent above 40,000 | 47,982.14, 87,696.00, 45.3 percent, 43,023.47, 16.6 percent | match |
| USDT and USDC supply now and a month before (billion dollars) | USDT 169.21 and 173.49, USDC 69.06 and 69.36 | 169.21, 173.49, 69.06, 69.36 | match |
| Stablecoin daily closes below 0.97 | USDT 0 days, USDC 1 days 2023-03-12 0.961065 | 0.9611, 12 March 2023 | match |
| USDC lowest price in CoinGecko's last 365 days | 0.99902 | 0.99902 | match |
| Polymarket CoreWeave and AI borrower prices (last trade or midpoint) | CoreWeave default before 2028: 18.5, CoreWeave go bankrupt by December 31, 2027: None, Nscale default before 2028: 28.5, Anthropic default before 2028: 5.5 | 18.5, 28.5, 5.5 | match |
| Failure paths add up to the miss chance for the 11 calls near the edges | P35-02 6/6, P35-03 22/22, P35-04 16/16, P35-05 21/21, P35-06 8/8, P35-12 12/12, P35-13 6/6, P35-15 9/9, P35-17 13/13, P35-20 22/22, P35-21 6/6 | failure_paths | match |
| Blind pool numbers (log-odds mean of the three blind estimators) in the lane tables | P35-01 35.0, P35-02 92.9, P35-03 19.4, P35-04 14.3, P35-05 21.4, P35-06 7.6, P35-07 32.4, P35-08 56.0, P35-09 26.8, P35-10 45.0, P35-11 36.2, P35-12 11.8, P35-13 6.1, P35-14 43.0, P35-15 9.1, P35-16 39.6, P35-17 9.8, P35-18 26.5, P35-19 48.3, P35-20 16.8, P35-21 6.2 | blind pool | match |
| Fed repo by collateral on the two busiest days (R35B-13) | 2025-12-31: Treasury 31.5, mortgage 43.1, total 74.6. 2026-11-30: Treasury 8.216, mortgage 33.451, total 41.7. Treasury high in 2026 22.75 | 31.5 of 74.6, 8.2 of 41.7 | match |
| The 2025 refill: reverse repo, cash account and first spike (R35B-12) | RRP 237.307 on 2025-07-02, first under 50 on 2025-08-14, cash 360 then 805 billion, first 15 bp day 2025-10-16 | 237.3 billion, 14 August, 360 billion to 805 billion, 16 October | match |
| Yen at 160 or more since August with no action (R35C-12) | 19 of 99 days, high 162.17 on 2026-12-16 | 19 of 99 days, 162.17 | match |
| 30-year JGB windows after a fall and after a rise (R35C-13) | after a fall 63 of 172, after a rise 384 of 720, last 62-day change -0.095 | 63 of 172, 384 of 720, 0.095 | match |
| Years since 2000 with a failure of 10 billion dollars or more (R35E-08) | [2008, 2009, 2010, 2023], 597 failures in all | 2008, 2009, 2010 and 2023 | match |
| Bank delinquency on property loans: rises of 0.12 after a fall (R35E-09) | 4 of 28, last value ('2026-07-01', 1.48) | 4 of 28 cases, 1.48 | match |
| The floor in the AI default market (R35F-08) | NVIDIA 0.045, Microsoft 0.0365, Meta 0.037, Alphabet 0.045 | 3.65, 3.7, 4.5 | match |
| Polymarket's Strategy sale market resolutions (R35G-11) | in 2025?: 0, by May 31, 2026?: 0, by March 31, 2026?: 0, by June 30, 2026?: 1, by December 31, 2026?: 1 | 31 May 2026, 30 June 2026 | match |
| Blind estimator B's base rate for P35-20: no quarter with a lower Strategy count | News reports: 847,363 coins on 29 June and 847,666 on 28 September 2026, so the third quarter ended higher although 5,226 coins were sold in July and August (R35G-13) | R35G-13 | match on the quarter-end counts the Desk can see (the second quarter count was not read) |
| The court's reason for moving P35-20 from 16.8 to 22 (the 2026 sales break B's base rate) | The sales happened inside quarters that still ended higher | QUESTIONS_R35.md, prereg P35-20 | differ: the reason was weaker than written (CR-35-36). Belief record now 19, the registered 22 stands |
| P35-17: the event text against the resolution rule | The text names a filing or a missed payment. The rule lists sources and includes a rating firm that calls it a default | prereg P35-17 | differ: the court rules that the event text decides (CR-35-40) |
| Blind estimator A's Strategy holding of 855,000 coins | About 848,000 by 4 October by news report. No later count read | not used in the files | not checked: no filing read, so the Desk uses neither figure as a fact |
| Two blind estimators' November 2026 office rate of 11.87 percent | Search results: office fell 46 basis points to 11.87 percent in November, and 12.33 minus 0.46 is 11.87 | R35E-04 | match by search result (the trade site refused the Desk's fetch) |
| Blind estimator C's Strategy sale of 6,915 coins in July and August 2026 | Search found 1,363, 2,225 and 1,638 coins, 5,226 in all, no total of 6,915 | not used in the files | not confirmed: the Desk cites 5,226 |

41 checks, 37 clean matches.

## Quotes

Quotes from saved records were found in the records: 米ドル売り・日本円買い (the Ministry's table), 0円 (each monthly page), 70个大中城市 (each statistics table), UNITED FIDELITY BANK FSB and FIRST REPUBLIC BANK (FDIC). Quotes from news pages come from search results and were not fetched.
