# R29B: Owners and scarcity. Who owns the machines, Keynes's 2030 test, history's reset valves and proof of signal

Lane R29B, Round 29 (REQ-016). As-of date 2026-12-24. Run inline by the orchestrator under Plan version 6.0. General education, not advice.

Questions covered: 4 (ownership instead of income), 5 (Keynes's 2030 test), 11 (reset valves in history), 12 (proof of signal), plus a correction found by the Archivist duty: the Fed's wealth data were rewritten on 18 December 2026.

Records pulled today and kept in round29/records/ with checksums: the Fed's Distributional Financial Accounts (dfa.zip, file date 17 December 2026, and FRED copies), the St. Louis Fed's archive of the earlier release (ALFRED, vintage of 1 December 2026), the Fed's announcement of 18 December 2026, BEA output, BLS hours and CPI series. The Desk's own prediction files for question 12. Searches: part of the round's 48 web searches (agent scorecard), including one in Japanese.

## 0. The short version

1. Correction. On 18 December 2026 the Fed rebuilt its wealth-by-group data on the new 2025 Survey of Consumer Finances. Before that, every quarter after mid-2022 was an extrapolation. The stack's "record" top 1% share of 32.5% (Q2 2026, claims L4-28, R11B-14) is now 29.1%, and the top 1% share is below its 2016 peak of 30.7%. The top 0.1% share falls from 15.0% to 12.9%. The poorer half's share is slightly higher (2.4% against 2.3%). The top 1% share of directly held stocks falls from 50.9% to 46.8% (Round 21's figure). Claims R11B-14 and L4-28 named this exact falsifier ("DFA vintage shows a lower figure"), and it has now fired.
2. Ownership, recomputed. Counting stocks, funds and defined contribution retirement accounts, the top 1% hold 40.4% and the poorer half 1.1% (Q3 2026). Adding defined benefit pensions, the top 1% hold 33.3% and the poorer half 1.4%. Round 21's "about 43%" (old data, retirement accounts only) is replaced.
3. The US is building ownership pieces, not a universal income: Trump Accounts for children (more than 6 million signed up by July 2026, 6.25 billion dollars pledged by the Dells for 25 million children), 39 state equity deals in 38 companies worth 27.7 billion dollars (January 2025 to September 2026), and a SpaceX listing on 12 June 2026 that priced Musk's pledged shares. The pieces are not connected: state stakes go to the Treasury, not to the children's accounts.
4. Keynes's 2030 test. He forecast living standards 4 to 8 times higher by 2030 and a 15-hour week. US output per person rose about 7.9 times from 1930 to 2025, at the top of his range, five years early. Weekly hours fell only from about 44 (manufacturing, 1930) to about 34 (all private employees, November 2026). The money went to things that stay scarce: since January 2000, durable goods prices fell 1.3% while services rose 128% and electricity 145%.
5. Peaceful reset valves exist but are rare and conditional: wage compression plus transfers in Latin America in the 2000s (Gini 0.548 to 0.488), inclusive growth in Finland 1850 to 1900, land-redemption laws in Byzantium (weakly enforced), and a Tokugawa debt cancellation that needed a state lender afterwards.
6. Proof of signal is not there yet. On the 19 predictions with a market price, the Desk scores 0.084 against the market's 0.093 (lower is better), but the gap is far inside chance (t = minus 0.49). The lead rests on one prediction. About 615 such predictions would be needed to prove this small an edge.

## 1. Findings

### 1.1 The Fed's wealth data were rewritten (correction)

The Fed's announcement, 18 December 2026: "The 2026Q3 release of the DFAs incorporates the newly released 2025 Survey of Consumer Finances (SCF), which was made public on October 19, 2026. Previous DFA releases were based on SCF data that ended in 2022, and thus each quarter of DFA data after 2022Q3 was extrapolated."

| Measure, 2026 Q2 | Release up to 1 Dec 2026 | Release of 18 Dec 2026 | Q3 2026 (new) |
|---|---|---|---|
| Top 1% share of net worth | 32.5% (the series record) | 29.1% (peak 30.7% in 2016 Q3) | 29.0% |
| Top 0.1% share of net worth | 15.0% (the series record) | 12.9% (peak 13.2% in 2021 Q4) | 12.9% |
| Poorer half's share of net worth | 2.3% | 2.4% (3.5% in 1989 Q3) | 2.5% |
| Top 1% share of stocks and funds held directly | 50.9% (peak 52.3% in 2019 Q1) | 46.8% (peak 52.7% in 2018 Q4) | 46.8% |
| Top 0.1% share of stocks and funds held directly | 25.0% | 21.9% | 21.9% |
| Poorer half's share of stocks and funds held directly | 0.6% | 0.4% | 0.4% |
| Share of the rise in net worth, 2019 Q4 to 2026 Q2, going to the top 1% | 35.4% (R2E-19) | 27.6% | n/a |
| Same, top 10% | 67.5% | 65.4% | n/a |
| Same, poorer half | 3.1% | 3.4% | n/a |

Sources: FRED series WFRBST01134, WFRBSTP1300, WFRBSB50215, WFRBST01122, WFRBSTP1286, WFRBSB50203 and the level series, read 24 December 2026 (new), and the ALFRED vintage of 1 December 2026 (old). Data up to 2019 hardly changed (1989 Q3 is 22.8% and 2016 Q3 is 30.7% in both releases).

What the correction changes. US wealth at the top is high, about 29% for the top 1% against 22.8% in 1989, but it was flat or lower from 2016 to 2026, not rising to a record. The stack's "record" headlines leaned on extrapolated quarters. Arguments that US wealth at the top is still climbing, such as Turchin's "wealth pump", now need to be checked against the new data. The lesson for the Desk: a "record" set in quarters that a statistics agency estimates rather than measures should be held as plausible until the next benchmark. Round 11 wrote exactly that falsifier. The Archivist duty (earlier versions of official data) found it.

Pages affected: the Round 2 card on ownership (r2_data.json), the Round 21 lead, card and panel (r21_data.json). Both are corrected in this round with the old numbers kept in a note.

### 1.2 Who owns the machines (question 4)

| Holding, 2026 Q3 | Top 0.1% | Rest of top 1% | Next 9% | Next 40% | Poorer half |
|---|---|---|---|---|---|
| Stocks and funds held directly | 21.9% | 24.9% | 41.6% | 11.2% | 0.4% |
| Plus defined contribution accounts | 18.2% | 22.2% | 42.8% | 15.7% | 1.1% |
| Plus defined benefit pensions | 14.7% | 18.6% | 41.2% | 24.0% | 1.4% |
| Defined contribution accounts alone (14.32T) | 1.2% | 10.0% | 48.3% | 36.3% | 4.3% |
| Net worth | 12.9% | 16.1% | 38.6% | 29.9% | 2.5% |

Source: Fed DFA detail file of 17 December 2026, own sums. Households: 136,042 in the top 0.1%, 67.3 million in the poorer half.

Ownership pieces the US is building:
- Trump Accounts opened on 4 July 2026. More than 6 million children had signed up by July, and 1,000-dollar seeds went into more than 500,000 accounts on 4 July alone (Treasury officials as reported). Michael and Susan Dell pledged 6.25 billion dollars for 25 million children, and the deposits arrived by 9 October 2026 (as reported).
- State equity: 39 equity and quasi-equity deals in 38 companies, 27.7 billion dollars, January 2025 to 1 September 2026 (Columbia University's energy policy centre). Intel is the largest. There is no single public ledger of these stakes (Fortune, July 2026).
- SpaceX listed on Nasdaq on 12 June 2026 at 135 dollars a share, raising about 75 billion, the largest listing on record, and closed its first day at 160.95 dollars, about 2.1 trillion dollars in market value (as reported). This answers L6-25 ("IPO status unconfirmed"). Musk's pledge of one share per child (L2-33) stays unconfirmed.

What connects them. If machines make most goods, income comes from owning machines. The US has three ownership pipes (children's accounts, state stakes, private gifts), but they do not feed each other. Bessent's idea of seeding the accounts with state equity (L2-20) would connect them. It has not happened. At today's scale the state stakes are about 400 dollars per child, against a universal high income of 30,000 dollars per adult per year.

### 1.3 Keynes's 2030 test (question 5)

Keynes (1930): "the standard of life in progressive countries one hundred years hence will be between four and eight times as high as it is to-day", and "three-hour shifts or a fifteen-hour week may put off the problem for a great while".

| Measure | Around 1930 | Now | Change |
|---|---|---|---|
| US real output per person (chained 2017 dollars) | 8,847 (1930) | 70,021 (2025) | 7.9 times |
| Weekly hours | about 43.6 to 43.9 in manufacturing (1930) | 34.4, all private employees (November 2026) | about 22% fewer (different coverage, so only a rough guide) |
| Prices since January 2000 | durable goods 125.3 | 123.631 (November 2026) | minus 1.3% |
| | services 192.0 | 437.646 | plus 127.9% |
| | electricity 126.9 | 311.324 | plus 145.3% |

Keynes was right on output and wrong on hours. Two known reasons fit the data. First, Fred Hirsch's positional goods (1976): goods "scarce in an absolute or socially imposed sense", such as a house in a good school district or a top university place, cannot be multiplied by growth, so people keep working to compete for them. Second, services that need human time get dearer relative to goods that machines make (Baumol's cost disease, memory). The price split shows both: machine-made goods got cheaper, time and scarce inputs (services, power) got dearer.

What this means for Musk's "money will not matter" (DCB-09, DCB-10). For machine-made goods, money already matters less: a durable good costs about the same as in 2000 while wages more than doubled. For land, power, permission and status, money matters more. A universal high income paid into a world of fixed land and limited power would raise their prices first (R3X-05, R3D-05).

### 1.4 Reset valves in history (question 11)

Walter Scheidel (2017) finds that large falls in inequality came from four violent shocks: mass war, revolution, state collapse and plague. He looks for peaceful cases and, in one reviewer's words, "largely comes up short".

Counter-cases:
- Latin America in the 2000s. The Gini index fell in 16 of 17 countries, the regional average from 0.548 to 0.488. The main drivers were more equal pay (more people with schooling, so the pay gap for skills fell) and government transfers (Lustig, Lopez-Calva and Ortiz-Juarez, World Bank).
- Finland 1850 to 1900. Inequality fell through inclusive growth without a violent shock (Bengtsson and co-authors, as reported).

Older reset tools:
- Byzantium. Romanos I's laws of 922 and 934 gave village communes the first right to buy land and let peasants who had sold land to "the powerful" in the famine of 927 to 928 buy it back at the price they sold it for. Enforcement was weak, and later emperors repeated the laws for about 60 years.
- Tokugawa Japan. The Kansei-era debt edict of 1789 cancelled debts that the shogun's retainers owed to rice brokers. Lenders then stopped lending, so the shogunate set up a lending office to lend to the brokers. The amount cancelled was not confirmed in this round.
- On file: Solon's debt cancellation (R11B-40), Japan's land reform (R11B-35), Japan's top 1% income share falling from 19.9% (1938) to 6.4% (1945) in war (R11B-39).

What the valves share. The peaceful ones that worked were rules backed by a state that could enforce them and lend after them. Valves paid from an outside rent (Athens, Rome, question 2) lasted only as long as the rent.

### 1.5 Proof of signal (question 12)

The Desk's record: 70 predictions scored, Brier score 0.131 overall (lower is better). On the 19 with a market price written down at the time, the Desk scores 0.084 and the market 0.093.

| Test | Result |
|---|---|
| Average gap per prediction (Desk minus market) | minus 0.0092 |
| Standard error | 0.0187 |
| t statistic | minus 0.49 (chance easily explains it) |
| Share of 20,000 resamples in which the Desk comes out ahead | 64.5% (a rough guide, not a probability of skill) |
| Predictions needed to show this gap with 80% power | about 615 |
| Gap without P5-72 (Moody's on France, Desk 70%, market 90.5%, outcome no) | plus 0.0086 (the Desk trails) |
| Predictions where the Desk and market differed by 5 points or more | 6 of 19. The Desk won 2 (P5-59, P5-72) and lost 4 |

Benchmarks. The Good Judgment Project won IARPA's forecasting tournament and was 35% to 72% more accurate than the other research teams. The often-quoted line that its best forecasters were "about 30 percent better" than intelligence analysts with classified data comes from a single newspaper column in November 2013. Its underlying data are not public, and fewer than 20% of that year's 139 questions had closed when it was written (an independent review).

What would prove signal faster. Most of the Desk's market-priced predictions sit within a few points of the market, so they carry little information. Predictions where the Desk disagrees with the market by 10 points or more, written down with reasons before the event, test skill far faster. A rule for this is proposed for the owner's decision (QUESTIONS_R29.md, question 12), not adopted.

## 2. Gaps

1. The amount cancelled by the 1789 Tokugawa edict (a figure of 1.18 million ryo was searched and not confirmed).
2. Baumol's cost disease is cited from memory, not a source read this round.
3. Whether the DFA change also moves the generation and income splits on file (R2E series). Not checked.
4. Trump Account totals for December 2026 were not found.

## 3. Claims

| id | claim | tier | status | source (url) | source date | as-of date | falsifier | quote | depth | grade |
|---|---|---|---|---|---|---|---|---|---|---|
| R29B-01 | The Fed's DFA release of 18 December 2026 incorporates the 2025 Survey of Consumer Finances (public 19 October 2026). Before it, every DFA quarter after 2022 Q3 was extrapolated | T0 | confirmed | https://www.federalreserve.gov/releases/z1/dataviz/dfa/announcements | 2026-12-18 | 2026-12-18 | n/a | "Previous DFA releases were based on SCF data that ended in 2022, and thus each quarter of DFA data after 2022Q3 was extrapolated." | D2 | A1 |
| R29B-02 | In the DFA release of 18 December 2026 the top 1% held 29.1% of US net worth in Q2 2026 and 29.0% in Q3 2026. The series peak is 30.7% in 2016 Q3 | T0 | confirmed | https://fred.stlouisfed.org/series/WFRBST01134 | 2026-12-18 | 2026-09-30 | The next benchmark revises it again | "2026-04-01,29.100000000000001" "2026-07-01,29.000000000000000" "2016-07-01,30.700000000000003" | D3 | A1 |
| R29B-03 | The DFA vintage of 1 December 2026 showed the top 1% at 32.5% in Q2 2026, the series record. The record sat in extrapolated quarters (supersedes L4-28 and R11B-14) | T0 | confirmed | https://alfred.stlouisfed.org/series?seid=WFRBST01134 | 2026-09-18 | 2026-06-30 | n/a | "2026-04-01,32.500000000000000" (vintage 2026-12-01) | D3 | A1 |
| R29B-04 | The top 0.1% share of US net worth is 12.9% in Q2 and Q3 2026 in the new release (15.0% in the old one). The new peak is 13.2% in 2021 Q4 (supersedes R2E-20) | T0 | confirmed | https://fred.stlouisfed.org/series/WFRBSTP1300 | 2026-12-18 | 2026-09-30 | n/a | "2026-04-01,12.9" (new), "2026-04-01,15.0" (vintage 2026-12-01) | D3 | A1 |
| R29B-05 | The poorer half's share of US net worth is 2.4% in Q2 2026 and 2.5% in Q3 2026 in the new release (2.3% in the old one), against 3.5% in 1989 Q3 | T0 | confirmed | https://fred.stlouisfed.org/series/WFRBSB50215 | 2026-12-18 | 2026-09-30 | n/a | "2026-07-01,2.5" | D3 | A1 |
| R29B-06 | The top 1% share of corporate equities and mutual fund shares held directly is 46.8% in Q2 and Q3 2026 in the new release (50.9% in the old one). The new peak is 52.7% in 2018 Q4 (supersedes the Round 21 figure) | T0 | confirmed | https://fred.stlouisfed.org/series/WFRBST01122 | 2026-12-18 | 2026-09-30 | n/a | "2026-07-01,46.799999999999997" | D3 | A1 |
| R29B-07 | The top 0.1% share of directly held stocks and funds is 21.9% (25.0% in the old release), and the poorer half's 0.4% (0.6% in the old release), Q2 2026 | T0 | confirmed | https://fred.stlouisfed.org/series/WFRBSTP1286 | 2026-12-18 | 2026-06-30 | n/a | "2026-04-01,21.9" and WFRBSB50203 "2026-04-01,0.4" | D3 | A1 |
| R29B-08 | Counting defined contribution retirement accounts, the top 1% hold 40.4% of stocks, funds and those accounts, and the poorer half 1.1% (Q3 2026). Adding defined benefit pensions: 33.3% and 1.4% (replaces Round 21's "about 43%" and "1.5%") | T0 computed | confirmed (arithmetic) | https://www.federalreserve.gov/releases/z1/dataviz/download/zips/dfa.zip | 2026-12-17 | 2026-09-30 | A different treatment of pension entitlements | sums of columns "Corporate equities and mutual fund shares", "DC pension entitlements", "DB pension entitlements" | D3 | A1 |
| R29B-09 | From 2019 Q4 to 2026 Q2 US household net worth rose 79.6 trillion dollars (107.7T to 187.3T). The top 1% got 27.6% of the rise, the top 10% 65.4%, the poorer half 3.4% (supersedes R2E-19's 35.4%, 67.5%, 3.1%) | T0 computed | confirmed (arithmetic) | https://fred.stlouisfed.org/series/WFRBLT01026 | 2026-12-18 | 2026-06-30 | n/a | level series WFRBLT01026, WFRBLN09053, WFRBLN40080, WFRBLB50107 | D3 | A1 |
| R29B-10 | Defined contribution retirement accounts total 14.32 trillion dollars (Q3 2026). The 90th to 99th percentile hold 48.3%, the 50th to 90th 36.3%, the top 1% 11.2%, the poorer half 4.3% | T0 computed | confirmed (arithmetic) | https://www.federalreserve.gov/releases/z1/dataviz/download/zips/dfa.zip | 2026-12-17 | 2026-09-30 | n/a | column "DC pension entitlements", 2026:Q3 | D3 | A1 |
| R29B-11 | More than 6 million children signed up for Trump Accounts by July 2026, and 1,000-dollar seeds went into more than 500,000 accounts on 4 July 2026 | T3 | confirmed (secondary) | https://www.cbsnews.com/news/trump-account-kids-child-open-july-4/ | 2026-07 | 2026-07 | Treasury totals differ | "More than 6 million children had signed up" | D1 | B2 |
| R29B-12 | The Dells pledged 6.25 billion dollars to fund deposits for 25 million children, and the deposits arrived by 9 October 2026 | T3 | confirmed (secondary) | https://ctmirror.org/2026/10/07/trump-accounts-auto-enrolled/ | 2026-10-07 | 2026-10-09 | n/a | "deposits for eligible children arrived in accounts by Friday, Oct. 9" | D1 | B2 |
| R29B-13 | SpaceX listed on Nasdaq on 12 June 2026 at 135 dollars, raised about 75 billion dollars (the largest listing on record) and closed its first day at 160.95, about 2.1 trillion in market value (answers L6-25) | T3 | confirmed (secondary) | https://www.npr.org/2026/06/12/nx-s1-5855004/stock-ai-spacex-ipo-elon-musk | 2026-06-12 | 2026-06-12 | Exchange record differs (one source says 161.11) | "SpaceX IPO makes history as largest ever. Stock gains 19% on first day" | D1 | B2 |
| R29B-14 | The US government made 39 equity and quasi-equity deals in 38 companies, 27.7 billion dollars, from January 2025 to 1 September 2026. There is no single public ledger of them | T4 | confirmed | https://www.energypolicy.columbia.edu/wp-content/uploads/2026/11/Washington-as-Shareholder-CGEP_Report_112026.pdf | 2026-11 | 2026-09-01 | A government ledger with other totals | "39 equity and quasi-equity deals across 38 companies totaling $27.7 billion" | D2 | B2 |
| R29B-15 | Keynes (1930) forecast living standards "between four and eight times as high" in a hundred years and suggested "a fifteen-hour week" | T1 | confirmed | https://www.bls.gov/opub/mlr/2024/beyond-bls/a-reappraisal-of-keyness-economic-possibilities-for-our-grandchildren.htm | 1930 | 1930 | n/a | "between four and eight times as high as it is to-day" | D2 | A2 |
| R29B-16 | US real GDP per person rose from 8,847 dollars (1930) to 70,021 (2025), in chained 2017 dollars, about 7.9 times | T0 computed | confirmed (arithmetic) | https://fred.stlouisfed.org/series/GDPCA | 2026 | 2025 | BEA revisions | GDPCA divided by population (B230RC0A052NBEA) | D3 | A1 |
| R29B-17 | US manufacturing weekly hours averaged about 43.6 to 43.9 in 1930. All private employees averaged 34.4 in November 2026, and production and nonsupervisory workers 33.8 (38.2 in January 1964) | T0 | confirmed | https://fred.stlouisfed.org/series/AWHAETP | 2026-12 | 2026-11 | n/a | "2026-11-01,34.4" (AWHAETP), "2026-11-01,33.8" (AWHNONAG) | D3 | A2 |
| R29B-18 | From January 2000 to November 2026, US CPI durable goods fell 1.3% (125.3 to 123.631), services rose 127.9% (192.0 to 437.646) and electricity 145.3% (126.9 to 311.324) | T0 | confirmed | https://fred.stlouisfed.org/series/CUSR0000SEHF01 | 2026-12 | 2026-11 | n/a | "2026-11-01,311.324" | D3 | A1 |
| R29B-19 | Fred Hirsch's "positional economy" covers goods, services and social relations that are scarce in an absolute or socially imposed sense, or crowded by wider use | T4 | confirmed (secondary) | https://en.wikipedia.org/wiki/Positional_good | 1977 | 1976 | n/a | "scarce in an absolute or socially imposed sense" | D1 | B3 |
| R29B-20 | Scheidel (2017) finds large falls in inequality came from mass war, revolution, state collapse or plague, and peaceful cases are rare and slow | T4 | confirmed (secondary) | https://blogs.lse.ac.uk/usappblog/2018/02/25/book-review-the-great-leveler-violence-and-the-history-of-inequality-from-the-stone-age-to-the-twenty-first-century-by-walter-scheidel | 2018-02-25 | 2017 | n/a | "largely comes up short" | D1 | B2 |
| R29B-21 | The Gini index fell in 16 of 17 Latin American countries in the 2000s, the regional average from 0.548 to 0.488, mainly from more equal pay and government transfers | T4 | confirmed | https://documents1.worldbank.org/curated/en/792491468047055310/pdf/WPS6552.pdf | 2013 | late 2000s | Later data show the fall reversed | "fell from 0.548 in the late 1990s to 0.488 in the late 2000s" | D2 | A2 |
| R29B-22 | Inequality in Finland fell from 1850 to 1900 through inclusive growth, without a violent shock (Bengtsson and co-authors) | T4 | confirmed (secondary) | https://journalpub.escholarship.org/cliodynamics/article/38257/galley/28795/download | 2018 | 1850 to 1900 | n/a | "inequality decreased significantly in Finland mainly due to inclusive growth from 1850 to 1900" | D1 | B3 |
| R29B-23 | Romanos I's laws (922, 934) gave peasants first rights to buy land and let those who sold land in the famine of 927 to 928 buy it back at the sale price. Enforcement was weak, and the laws were repeated for about 60 years | T4 | confirmed (secondary) | https://www.worldhistory.org/Romanos_I/ | n/a | 922 to 934 | n/a | "could redeem their holdings at the price at which they had sold it" | D1 | B3 |
| R29B-24 | The Kansei-era debt edict of 1789 cancelled debts owed by shogunal retainers to rice brokers. Lenders then held back, and the shogunate set up a lending office for the brokers. The amount was not confirmed | T4 | confirmed (secondary, Japanese) | https://serai.jp/hobby/1238123 | 2026 | 1789 | n/a | "金融業者が貸し渋るようになり経済が一時混乱しました。その対策として、猿屋町貸金会所を設けて札差に融資" | D1 | B3 |
| R29B-25 | Turchin's "wealth pump": when pay grows more slowly than output per worker, the extra wealth flows to economic elites | T4 | confirmed (secondary) | https://www.salon.com/2023/06/25/hope-in-end-times-peter-turchins-analysis-of-our-coming-collapse-could-help-us-avoid-it | 2023-06-25 | 2023 | n/a | "all that extra wealth that society is producing goes right up to the economic elites" | D1 | B3 |
| R29B-26 | On 19 market-priced predictions the Desk's Brier score is 0.084 against the market's 0.093. The gap per item is -0.0092 with a standard error of 0.0187 (t = -0.49). About 615 predictions would be needed to show such a gap with 80% power | computed | confirmed (arithmetic) | round*/prereg.json | 2026-12-24 | 2026-12-24 | More scored items change the gap | n/a | D3 | A1 |
| R29B-27 | Without P5-72 the Desk would trail the market by 0.0086 per item on the other 18. Only 6 of 19 differed from the market by 5 points or more, and the Desk won 2 of those 6 | computed | confirmed (arithmetic) | round*/prereg.json | 2026-12-24 | 2026-12-24 | n/a | n/a | D3 | A1 |
| R29B-28 | The Good Judgment Project won both seasons of IARPA's ACE tournament and was 35% to 72% more accurate than other research teams | T4 | confirmed (secondary) | https://en.wikipedia.org/wiki/Superforecaster | n/a | 2011 to 2015 | n/a | "35% to 72% more accurate than any other research team" | D1 | B2 |
| R29B-29 | The claim that top forecasters were "about 30 percent better" than intelligence analysts with classified data rests on one 2013 newspaper column. The data are not public, and fewer than 20% of the 139 questions of that year had closed when it was written | T3 | plausible (single source. Status word corrected by the round gate on 24 December 2026, was "single") | https://forum.effectivealtruism.org/posts/JQaeuuWiFfXCGDKNp/comparing-superforecasting-and-the-intelligence-community | n/a | 2013-11 | Release of the IARPA comparison data | "less than 20% of the 139 Year 3 forecasts had been closed and scored" | D1 | C3 |
