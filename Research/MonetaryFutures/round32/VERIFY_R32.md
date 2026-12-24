# Round 32 checks: every number recomputed, every quote found

Written 2026-12-24 by the Desk. Each number in the lanes was recomputed from the saved records (round32/records, checksums in INDEX.json, plus Round 31's saved FRED yuan rate and IMF GDP tables) with a script, then searched for in the text. The questions file, the predictions and the cards were checked the same way once written. Exchange rates: FRED market rates (DEXCHUS), averages for flows and 18 December 2026 for stocks. General education, not advice.

## Numbers

| check | recomputed | in the files | result |
|---|---|---|---|
| China's surplus January to November 2026, yuan (billion) | 28,875.4 minus 20,925.4 = 7,950.0 | 7,950.0 | match |
| China's surplus in November 2026, yuan (billion) | 2,890.8 minus 2,099.8 = 791.0 | 791.0 | match |
| Average market rates (FRED DEXCHUS): Jan to Nov 2026, Nov 2026, Nov 2025, year 2008 | 6.795, 6.667, 7.107, 6.948 | 6.795, 6.667, 7.107, 6.948 | match |
| Exports and surplus in dollars, Jan to Nov 2026 | USD 4.25 tn and 1.17 tn | 4.25 trillion, 1.17 trillion | match |
| November surplus in dollars | USD 118.6 bn | 118.6 | match |
| November growth in dollars from yuan growth | exports 31.5%, imports 43.2% | 31.5%, 43.2% | match |
| Customs' reported dollar totals against the Desk's sums | 1.16 tn against 1.170 (0.85%), 117.54 bn against 118.65 (0.94%) | within 1% | match |
| Shares of world goods exports: China 2025, Japan 1986, Japan's highest year | 14.28%, 10.19%, highest 10.19% in 1986 | 14.28%, 10.19%, in 1986 | match |
| Shares of world factory output (current dollars) | China 2025 26.8%, 2024 27.4%, US 17.0%, Japan 4.6%, Germany 5.05%, China against the three x1.02 | 26.8%, 27.4%, 17.0%, 4.6%, 5.1%, 1.02 times | match |
| China's share of world GDP, 2026 (IMF) | 16.8% | 16.8% | match |
| IMF path for China's current account (percent of GDP) | 2024 2.4, 2025 3.7, 2026 4, 2027 3.9, 2028 3.9, 2029 3.8, 2030 3.7, 2031 3.5, highest from 2024 on 2026 | 4.0 (2026), 3.5 (2031) | match |
| China's current account in 2007 against 2026 (IMF) | 2007 9.8% of USD 3.6 tn = 0.35 tn, 2026 0.86 tn, surplus x2.4, economy x6.0 | 9.8%, 0.86 trillion, 0.35 trillion, 2.4 times, 3.6 trillion, 21.5 trillion | match |
| Household loans repaid, in dollars | 1.8 tn yuan / 6.703 = USD 268.5 bn | 268.5 billion | match |
| Deposits added for each yuan of loans repaid | 10.13 / 1.8 = 5.63 | 5.6 yuan | match |
| Government bonds outstanding in dollars | 107.71 / 6.703 = USD 16.1 tn | 16.1 trillion | match |
| Basic pension in dollars, and the rise | 163 / 6.703 = 24.3, 20 / 6.703 = 2.98 | 24.3, 2.98 | match |
| Yuan rise since 2 Jan 2025, since the 2025 low, against the 2008 average | 8.9%, 9.7%, 3.7% | 8.9%, 9.7%, 3.7% | match |
| Real effective rate (BIS via FRED) | Apr 2022 to Mar 2026 -14.0%, year to Nov 2026 5.5%, against Mar 2022 -12.7% | 14.0%, 5.5%, 12.7% | match |
| US imports from China (Census via FRED, USD bn) | last 12 months 289.5, 2017 505.2, 2016 462.4, change -42.7% and -37.4%, Jan to Oct -7.2% | 289.5, 505.2, 462.4, 42.7%, 37.4%, 7.2% | match |
| Yen after the Plaza Accord | 236.5275 / 143.291 = +65% | 65% | match |
| Japan's share of world factory output, 2001 and 2024 | 16.0% to 4.6%, fall 71% | 16.0%, 71% | match |
| EU deficit with China in 2025 (EUR bn) | 559.4 minus 199.6 = 359.8, a day 0.99 | 359.8, 0.99 billion | match |
| US output per hour (BLS via FRED) | year 2.39%, quarter annualized 4.9%, since 2019 Q4 2.27%, 2007 to 2019 1.52%, 1995 to 2004 3.12% | 2.39%, 4.9%, 2.27%, 1.52%, 3.12% | match |
| US labour share, lowest since 1947 | 2026-07-01 93.279, lowest before it 94.126 (2026-04-01), lowest before 2026 95.254 (2025-07-01) | 93.279, 94.126, 95.254 | match |
| China's current account, nine months against 2025 | 654.1 / 735.0 = 89%, with Q4 like Q3 930.2 | 89%, 930 | match |
| Kalshi Riemann prize before 2030, middle price | bid 0.6500 ask 0.7000 middle 67.5 | 68%, 0.65, 0.70 | match |
| Kalshi tariff market: the ticker ends in 7.5 but the strike is | 15 (greater_or_equal) | at least 15% | match |
| Kalshi Waymo 1 million rides a week before 2027 | bid 0.0000 ask 0.0200 | ask 0.02 | match |
| China's gold in tonnes (R31D-17) | 78.94 m oz x 31.1035 g = 2,455 t | 2,455 tonnes | match |
| Exports per yuan of imports, January to November 2026 | 288754 / 209254 = 1.38 | 1.38 yuan | match |
| US productivity: quarters with a fall since 2010, and growth for Q4 2026 if flat | 16 of 67, flat Q4 2.08% | 16 of 67, 2.08% | match |
| Records listed in INDEX.json exist with the same sha256 | 26 files | 26 | match |
| METR update of 20 Nov 2026 (kept outside the repo): pooled standard estimates, doubling, 27 hours, first measure | 40 h (13 to 2645), 39 h (12 to 1253), 3.61 months (2.08 to 4.94), 27 hours True, first 1 hour | 39 to 40 hours, 3.61 months, 2.08 to 4.94, up to 27 hours, about 1 hour, 1,253, 2,645 | match |
| Quotes in the lane tables found word for word in the saved records (page text or data file, spaces and punctuation ignored) | 65 of 65 | 65 quotes in 4 lanes | match |

## Records read but kept outside the repository

| check | result |
|---|---|
| METR, update of 20 November 2026 (https://metr.org/blog/2026-11-20-q4-2026-capability-update/), 749,507 bytes, sha256 9aacd5008e420ec0787b676a0e6de1f3d991971c053dffec28d74a4acaea1840 | read 24 December 2026 and used for R32D-06. Kept outside the repository because the page names specific AI models, which the Desk does not print |
| METR, time horizons page (https://metr.org/time-horizons/), 689,635 bytes, sha256 d05c77bf906a0e37bb9e3c8de2b32067a6ffe071a432699e8935515fd541c61a | read 24 December 2026 and used for R32D-06 (the 16 hour warning and the note that the page is no longer updated). Kept outside the repository for the same reason |
| Kalshi full series list (18,345 series), 23.7 MB | read 24 December 2026 to find the markets used. Kept outside the repository for size. The 25 rows used are saved as kalshi_series_selected.json |

## Wording and source fixes found while checking

| check | result |
|---|---|
| METR and the video's "about 40" hours: the draft of R32D-06 said this was not METR's measurement. METR's update prints a pooled standard estimate of 40 h (95% range 13 to 2,645) and 39 h (12 to 1,253) for the two strongest models | corrected in R32D-06, the lane summary and prediction P32-10 (RT-01) |
| US labour share: the draft said the previous low was 95.254, a year earlier. The quarter before, 94.126, was already a record low | corrected in R32D-04, so 2026 set new lows twice in a row (RT-02) |
| November surplus of 117.54 billion dollars: the draft gave it as the video's figure. The video does not say it. News reports of the customs release do (search S02) | corrected in R32A-03 |
| Hybrid car cap of 350,000: the draft named Bloomberg as the source. Neither the video nor this round's searches name it | fixed in R32C-14 |
| Currency gap of 21% and 20%: R32C-04 linked PIIE's income tax post. The figures come from PIIE's currency post (search S05) | fixed in R32C-04, with PIIE's currency post and CFR's "undervalued by 30 percent" article |
| Japan's factory share: the draft called the video's "nearly 60%" small next to the Desk's 71% since 2001. The video means the two decades after its 1986 report, which the file (from 2000) does not cover | fixed in R32C-17, the video's period marked unverified |
| EU reliance on one country for more than 900 products: the draft credited news reports. It is the video's figure | fixed in R32C-13 |
| IMF current account path: "peaks in 2026" is true only from 2024 on. The ratio was 9.8% in 2007 | fixed in R32A-14, with the dollar sizes for 2007 and 2026 |
| Kalshi tariff ticker KXTARIFFRATEPRC-27JAN01-7.5: the suffix reads like 7.5%, but the market's strike and title say at least 15% | match: R32C-09 reads the strike and quotes the market's own words |
| Germany's 2024 share of world factory output is 5.0505%, printed as 5.1% | match (rounds to 5.1) |
| The video's "nearly one third" of world factory output against the World Bank's 26.8% (2025) and 27.4% (2024) in current dollars | stated in R32A-10 as high on this measure |
| Every link marked "search result" in the lanes was returned by one of this round's 48 searches, and every other link is a saved record | match (checked by script against the session's search results) |
| What China imports: the R32A summary said imports were led by chips and machine parts. The bureau's release has no list of imports, and no saved record gives one | corrected in the R32A summary, which now says the top items cannot be named from the records (RT-03) |
| Investment: the R32B summary said only investment in intellectual property grew. The same release shows high technology industries up 3.6% | corrected in R32B-03 and the R32B summary |
| Factory gate prices: the R32B summary called the 5.3% rise "the first strong rise in years". No saved record gives the earlier months | fixed: the phrase was removed |
| Factory output against the US, Japan and Germany: the R32A summary joined the 2025 share (26.8%) to a comparison that uses 2024 data | fixed: the summary now dates each figure |
| Base rate for prediction P32-07: the draft said productivity fell in about one quarter in five since 2010. The series shows 16 falls in 67 quarters (about one in four), and 14 falls larger than the margin the prediction can absorb (about one in five) | corrected in prereg.json, the cards say one in four |
| Not all gloom: the first R32B draft had no evidence against the "weak home economy" belief. The same release shows industrial profits up 16.0% and spending on goods and services up 2.5% | added as R32B-21 and R32B-22, and belief B2 graded "partly true" (RT-04) |
