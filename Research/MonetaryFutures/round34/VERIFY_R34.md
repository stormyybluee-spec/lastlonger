# Round 34 checks: every number recomputed, every quote found

Written 2026-12-24 by the Desk. Each number in the lanes, the answers file and the predictions was recomputed from the saved records (round34/records, checksums in INDEX.json, plus Round 33's Bank of Russia gold prices) with a script, then searched for in the text. Each quote was searched for in the saved records. Facts that came only from search results were traced back to the search result in the session log. Two scanned records (the 1943 census table and the 1992 patent) have no text layer and were read by eye from page images.

## Numbers

| check | recomputed | in the files | result |
|---|---|---|---|
| Coins issued by schedule at the newest block, coins left, share left | block 981431: 20,129,475, left 870,525, 4.15% | 981,431, 20,129,475, 870,525, 4.1% | match |
| The block that reached 20 million coins and its time | supply after block 939,999 = 20,000,000, after 939,998 = 19,999,996.88, mined 2026-03-09 13:22 UTC | 939,999, 2026-03-09 13:22 | match |
| Block pace since block 840,000 and the next halving date | 597.8 s a block, 68,569 blocks to go, 11 April 2028 at that pace, 13 April 2028 at 600 s | 597.8, 68,569, 11 April 2028, 13 April 2028 | match |
| White paper references: total, by Haber and Stornetta, about time-stamping | 8 references, Haber and Stornetta ['3', '4', '5'], time-stamping ['2', '3', '4', '5'] | 8 references, Three are Haber and Stornetta papers, 4 of 8 | match |
| Bitcoin closes: end 2025, 2026 high and low, 23 Dec, changes | 87,497.94, high 96,955.16 on 2026-01-14, low 43,021.46 on 2026-12-05, 47,002.85, -46.3%, high to low -55.6% | 87,497.94, 96,955.16, 43,021.46, 47,002.85, 46.3%, 55.6% | match |
| Typical daily move in 2026, Bitcoin against gold, days with a 5% move, gold's change | BTC 2.64% over 357 days, gold 1.82% over 241, 23 days, gold 4,337.0 to 3,619.1 (-16.6%) | 2.64%, 1.82%, 357 days, 241 trading days, 23 days, 4,337.0, 3,619.1, 16.6% | match |
| Yearly swing in 2026: daily swing times the root of 365 days (Bitcoin) and 250 trading days (gold) | BTC 50.4%, gold 28.8% | 50.4%, 28.8% | match |
| Kalshi year-end buckets: sum of mid prices below 50,000 and over all buckets | 0.593 and 0.981 (28 buckets) | about 0.59, 0.98 | match |
| Kalshi creator's coins markets: bid, ask, last | KXSATOSHIBTCYEAR-28: 0.3100, 0.4100, 0.3100 and KXSATOSHIBTCYEAR-27: 0.0100, 0.0300, 0.0300 | bid 0.01, ask 0.03, last 0.03, bid 0.31, ask 0.41, last 0.31 | match |
| Dollar stablecoins by coin, the top two and their share, A7A5 | 280.20 bn in 369 coins, USDT 169.49, USDC 68.65, share 85.0%, A7A5 578.8 million roubles | 280.20 billion in 369 coins, 169.49, 68.65, 85%, 578.8 million roubles | match |
| Stablecoin chart total: 1 Jan 2025, 31 Dec 2025, 2026 peak, 24 Dec 2026, change in 2026 | 201.88, 302.40, 312.26 on 2026-05-17, 278.19 on 2026-12-24, -8.0% | 201.88, 302.40, 312.26, 17 May 2026, 278.19, 8.0% | match |
| M2 in the latest month and the stablecoin share | Nov. 2026: M2 23,623.4 bn, stablecoins 1.18% of M2 | 23,623.4, 1.2% | match |
| Household electricity, EUR per kWh (EU 2025-S2 and 2026-S1, DE, FR, DK 2026-S1, DK 2022-S2) | 0.2896, 0.2832, 0.3618, 0.2485, 0.2375, 0.5871 | 0.2896, 0.2832, 0.3618, 0.2485, 0.2375, 0.5871 | match |
| EU price index 2007 to 2025: all items, electricity, real change, goods in kWh, 2020 to 2022 jump, Germany | 87.41 to 132.86 (52.0%), 73.64 to 157.4 (113.7%), real 40.6%, goods in kWh -28.9%, 2020 to 2022 electricity 44.3% and all items 12.3%, DE 101.2% and 48.2% | 87.41, 132.86, 52.0%, 73.64, 157.40, 113.7%, about 41%, about 29%, 44.3%, 12.3%, 101.2%, 48.2% | match |
| German day-ahead prices in 2026: hours, negative hours, at or below zero, lowest, highest, mean, median, spread, busiest months | 8,615 hours, 462 negative (5.4%), 504 at or below zero, -499.00 at 01 May 11:00, 936.87 at 03 Dec 15:00, mean 131.54, median 126.19, spread 1,435.87, Apr 123, May 77, Jul 79 | 8,615 hours, 462 hours below zero (5.4%), 504 at or below zero, minus 499.00 on 1 May at 11:00 UTC, 936.87 on 3 December at 15:00 UTC, 131.54, 126.19, 1,435.87, April (123), May (77), July (79) | match |
| Telephone operators against all workers and farmers (census and Bulletin 218) | 1920 0.448%, farmers 33.6 times, 1930 0.510%, women 93.8% of 1920 operators | 0.45%, 33.6 times, 0.51%, (94%) | match |
| Operators today (O*NET) against the 1930 peak | 38,900, 84.4% below | 38,900, 84% | match |
| Maddison world: GDP per person, population, total output, 1820 to 2022 | 1,127.7 to 16,676.7 (x14.79), 1,042,017 to 7,802,034 thousand (x7.487), total x110.7 | 1,127.7, 16,676.7, 14.8, 7.49, 110.7 | match |
| Adam Smith: the passage is in the 1776 text, and 2026 minus 1776 | passage found: True, 250 years | 1776, 250 years | match |
| Hong Kong loss in US dollars at the 7.8 peg | 25.6 million | 25.6 million | match |

## Quotes

| check | recomputed | in the files | result |
|---|---|---|---|
| Quotes in R34A (white paper, the creator's 2009 email and post, Executive Order 14233, NIST IR 8547, Kalshi) | 9 of 9 found word for word in the saved records | 9 quotes | match |
| Quotes in R34B (Kalshi, Executive Orders 14233 and 14178, Chainalysis, Treasury review and press release, Fed H.6, BIS report and survey, GENIUS Act, gov.cn, ECB) | 12 of 12 found (1 after removing spaces and quote marks, a JSON field) in the saved records | 12 quotes | match |
| Quotes in R34D (Women's Bureau bulletin, O*NET, Stanford, New York Fed, ILO, Wealth of Nations, Hong Kong reply) | 7 of 7 found word for word in the saved records | 7 quotes | match |
| Quotes in R34C | all ten rows quote nothing: the records are data files or search summaries, marked n/a | 0 quotes | match |
| Quotes from scanned records (census Table 8, US Patent 5,136,647) | no text layer, so no quote is claimed. Both cells say n/a and name the page read by eye | R34D-01, R34A-03 | match |
| Quotes that contain a semicolon or a long dash in the record | the Wealth of Nations line has a semicolon and the Stanford summary has a short dash between two ages, so only the parts without them are quoted | R34D-10, R34D-05 | match |

## Records read by eye

| check | recomputed | in the files | result |
|---|---|---|---|
| Census 1943, Part II, page 19, Table 8: total gainful workers and farm rows for 1900 to 1930 | Read from page images, the second time at 400 dots per inch. Farmers, farm managers and farm labourers add up exactly to the printed Agriculture line for 1910 (11,591,767), 1920 (11,448,770) and 1930 (10,471,998) | R34D-01 | match |
| US Patent 5,136,647, page 1: inventors, assignee, filing and grant dates, abstract wording on linking and random selection | Read again from the page image: Haber and Wakefield S. Stornetta Jr., Bell Communications Research, filed 2 August 1990, granted 4 August 1992. The abstract links the receipt to other contemporary receipts and picks agencies by random selection seeded by the document's hash, to prevent collusion | R34A-03 | match |
| White paper references | Eight numbered references, [3], [4] and [5] by Haber and Stornetta, [2] by Massias and others on time-stamping | R34A-01 | match |

## Facts from search results, traced to the search result

| check | recomputed | in the files | result |
|---|---|---|---|
| Speaker's company and role | profile pages in the search results (event and mentoring sites, a trade news item on the 2025 product) | R34A-11 | match (search summary, T5) |
| BIP-360 merged as a draft, about seven years to migrate | three crypto news items in one search | R34A-13 | match (search summary, T5) |
| Ethereum energy cut about 99.95% | the project's own pages in several languages | R34A-16 | match (search summary, T5) |
| El Salvador made Bitcoin voluntary, taxes in dollars | IMF press release links 24/485 and 25/043 in the results (the site refused the download) | R34B-05 | match (search summary, T5) |
| Digital ruble mass use from 1 September 2026 | a Russian customs news review of 1 October 2026 and two banking news items, with Bank of Russia event links (the site refused) | R34B-17 | match (search summary, T5) |
| Digital euro provisional deal on 10 December 2026, committee vote 43 to 14 | four news items and a Council working document link. Not confirmed by an official text, so marked unverified | R34B-19 | match (search summary, T5) |
| Ford energy currency 1921, Edison and the dam, offer withdrawn 1924 | a coin dealer's history note, an economist's essay, a museum catalogue item | R34C-06 | match (search summary, T5) |
| Technocracy energy certificates | scanned pamphlets on archive.org | R34C-07 | match (search summary, T5) |
| Iran mining share and power source | Persian-language news and analysis sites | R34C-08 | match (search summary, T5) |
| The line credited to Nvidia's chief executive | only exchange news feeds repeat it, no transcript. Marked unverified | R34C-09 | match (search summary, T5) |
| Cambridge 138 TWh, 0.5%, 52.4% sustainable | the university's news page and two news items | R34C-10 | match (search summary, T5) |
| St. Louis Fed correlation of about 0.47 | the Fed's page link and two copies in research indexes (the site failed to load) | R34D-08 | match (search summary, T5) |
| Weekly hash in The New York Times since 1995 | news and magazine items only, kept out of the claim tables | QUESTIONS_R34.md | match (search summary, T5) |

## Corrections made during the check

| check | recomputed | in the files | result |
|---|---|---|---|
| A firm name in the brief and the collection plan for the Hong Kong case | No saved record names the firm. The Hong Kong reply says only that a multinational firm's employee was deceived | BRIEF_R34.md, REQS_R34.md, R34D-11 | corrected (name removed, the case is described instead) |
| Publication dates of three records | BIS annual report chapter 29 June 2025, BIS paper 22 August 2025, Chainalysis 8 January 2026, read from the records | R34B-06, R34B-12, R34B-15 | corrected (dates fixed) |
| Links for four search-only rows | The first drafts pointed at section pages. Each now gives the exact link the search returned | R34A-16, R34B-05, R34B-17, R34B-19 | corrected (exact links) |
| Background facts not in any record | A tax change in Denmark, a price base for the Maddison figures, the length of an earlier Bitcoin upgrade, and the year the creator went quiet were written from memory | R34C gaps, R34D-09, P34-09, P34-02 | corrected (removed or softened) |
| The first block's newspaper line | The record stores it as hex, so it cannot be quoted as text from the record | R34A-07 | corrected (decoded by the Desk, quote cell set to n/a) |
| Farm labourers in 1920 (census Table 8) | The first reading at low resolution gave 4,969,088. The sum check above and the 400 dots per inch image show 4,969,086 | R34D-01, QUESTIONS_R34.md | corrected (one digit) |
| Hours in the German price series | An early count gave 8,616 hours by mixing local and UTC time. The UTC count is 8,615 | R34C-04 | corrected (8,615) |

## Sources

| check | recomputed | in the files | result |
|---|---|---|---|
| Records saved this round | 50 files with checksums. 28 from official publishers (US, EU, China and Hong Kong governments, central banks, the BIS, the ILO, regulators and Kalshi), the rest from block explorers, exchanges, data aggregators, archives and universities | records/INDEX.json | match |
| Blocked sources logged, not retried | YouTube watch page (BLK-018), Federal Register full text (BLK-019), US energy statistics (BLK-020), a block explorer (BLK-021), Energy-Charts (BLK-022), FRED (BLK-023), Bank of Russia (BLK-024), IMF (BLK-025), Library of Congress pages (BLK-026), IEA (BLK-027), St. Louis Fed (BLK-028), EUR-Lex (BLK-029) | vault/blocked.jsonl | match |
| Another official publisher used for the same record | The Federal Register text came from govinfo, and German prices from SMARD, the regulator's own platform | R34B-04, R34B-14, R34C-04 | match |
| Banned characters in lanes, answers and predictions | 0 long dashes, 0 short dashes, 0 semicolons | all Round 34 files | match |
