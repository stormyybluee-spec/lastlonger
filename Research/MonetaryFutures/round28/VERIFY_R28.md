# VERIFY R28: check of lanes/R28A-plumbing.md, sections 3 and 4 (3 cards, 6 predictions)

Checked 2026-12-23 against primary pages opened by the verifier: Treasury Fiscal Data (table IIIC, operating cash, Debt to the Penny, MSPD), Treasury par yield files 2011 to 2026, the refunding statement sb0678 and TBAC report sb0679, the H.4.1 of 17 December, FRED, New York Fed rates, operation results and schedule page, the FOMC note of 9 December, the GENIUS Act on govinfo, OCC Bulletin 2026-50, Treasury letter jy2798, CRS R43389 and R45011, the Bipartisan Policy Center, PolitiFact, Tether, DefiLlama, CoinGecko, rwa.xyz and Polymarket. Secondary pages are named where used. Kalshi and x.com were not opened. Only this file was written.

## Verdict

Most numbers match. Four things must change before cards ship or predictions register: a wrong 2019 jump size, an unchecked "never missed a payment" claim that has a known 1979 exception, a wrong statement that coins issued abroad are not covered until 2028, and a P28A-2 base rate that does not test the rule as written.

## Matches (no change needed)

| item | result |
|---|---|
| Debt limit 41,103,996 million, July 2025 law | Matches table IIIC |
| Debt subject to limit 40,666,251 million and room 437,745 million on 21 Dec | Matches the Desk sum from table IIIC. Monthly table rows and the 1 Jul to 1 Dec rise of 1,432 billion also match |
| Room 797.7 on 2 Nov, 457.3 on 1 Dec, 448.5 on 18 Dec | Match. Last winter's rise of 445 (to 2 Mar) and 614 billion (to 16 Mar) matches |
| BPC "February or March 2027", "roughly six to nine months", updated 7 Dec, 764 billion, tariff refunds | Match |
| Congress from 3 Jan 2027 | Settled at Senate 56 to 44 (54 Democrats plus King and Sanders) and House 260 to 175. PolitiFact, plus Wikipedia and Cook Political (the latter two as secondary checks). The 52 to 48 and 218 to 213 figures should be dropped. No official roster exists yet |
| Funding to 19 March 2027, H.R. 1520, votes 344 to 74 and 82 to 14 | Matches IEDC. Not checked on congress.gov |
| ON RRP 0.262 on 22 Dec, 2026 high 26.9 and low 0.03, 4 Nov 0.225 against foreign pool 338.2 | Match |
| Reserves 2,919.5 (Wednesday) and 2,995.7 (week average), TGA 916.2 on 21 Dec, 901.7 on 18 Dec, 924.4 on 16 Dec | Match |
| SOFR 4.17 on 22 Dec, IORB 4.15, 13 above on 30 Nov, 2025 high 16 on 28 Oct and 32 on 31 Oct, 16 ordinary days at 10 or more | Match |
| 2 of 4 refills with SOFR stress | Recomputed. 2019 yes (first on 4 Sep), 2021 no (max minus 10), 2023 no (max minus 8), 2025 yes (first on 15 Sep) |
| RMP and reinvestment schedule dates and amounts, 185 billion for 2026 starts, 225 in total | Match the New York Fed page |
| Fed bill purchases 372.3 billion in 2026, 4.20, 2.80 and 4.20 on 15, 17, 21 Dec | Match operation results |
| Fed bills 598.9, up 394.4 on the year | Matches. The 394.4 is a week average change. The Wednesday change is 388.4 |
| GENIUS effective 18 January 2027, reserve list, overnight reverse repo backed by notes, bills or bonds, interest ban wording | Match the law text and OCC bulletin |
| OCC points: 5%, 40%, no 30% weekly floor, two business days, 24 hour notice at 10%, no yield presumption | Match Mayer Brown (secondary) |
| Stablecoins 278.5 and about 302, USDT 169.7, USDC 69.0 | Match DefiLlama (live USDC now 68.8) |
| Tether bills 132.4, tokens 183.47, assets 191.45 | Match the Tether release. Direct 122.84 confirmed only by secondary reports |
| Tokenized funds 15.31, bills 23.4% (22.3% a year earlier), 7,608.6 | Match |
| Refunding 3 February 2027, "next several quarters", TBAC "warranted later in FY27", limit request | Match |
| Polymarket 0.535 (31 Dec 2027) and 0.315 (20 Mar 2027) | Match the API |
| Duplicates | None of the six repeats an event in any round*/prereg.json |

## Findings

| id | where | claim | finding | severity | proposed fix text |
|---|---|---|---|---|---|
| VF-01 | R28-2 a2 | In 2019 the refill "came before a jump of more than 3 percentage points in one day" | Wrong. SOFR went from 2.43 on 16 September to 5.25 on 17 September, a jump of 2.82 points. The 315 basis points is the gap to the reserve rate, not the one day move | block | "In 2019 the same kind of refill came before a day when SOFR jumped to 5.25%, more than 3 percentage points above the rate the Fed paid banks on reserves." |
| VF-02 | R28-1 a5, C-R28-1, section 8 | "Every past episode ended before a missed payment on US Treasury bonds" | Unchecked memory claim, printed as fact in a card graded confirmed. CRS R45011 records that in late April and early May 1979, after a debt limit lapse, about 4,000 Treasury checks for interest and redemptions were late. CRS says computer and back office problems, rather than the limit, seem the cause. Some writers call it a default | block | Card: "No debt limit fight has ended in a lasting default. In 1979 some small investors were paid late, which the Congressional Research Service puts down mainly to computer problems." C-R28-1: replace "since 1960 ended before a missed payment" with the same 1979 note |
| VF-03 | R28-3 v.b, section 1.3 | "Coins issued abroad are not covered until a ban on offers in the US starts on 18 July 2028" | Wrong. Section 3(b)(2) of the Act bars service providers from offering a foreign issuer's coin unless the issuer can and will comply with lawful orders and reciprocal arrangements. That is not on the three year delay. The 2028 rule is the wider ban in 3(b)(1) | block | "From 18 January, US-licensed coins must keep short, safe reserves. Coins issued abroad can be offered in the US only if the issuer can follow lawful US orders, and a wider ban on unlicensed coins starts on 18 July 2028. Information, not instruction." |
| VF-04 | P28A-2 base rate, price row, R28A-45, short version | Kink of 20 basis points in "3 of 7 debt-limit years since 2011" | The 3 of 7 tests only 1 month against 3 months. It also leaves out 2025, which P28A-1 counts as a debt limit year (the list there has 8). Recomputed from Treasury files on the full rule (all five pairs), hit years since 2011 are 2013, 2017, 2020, 2023, 2024 (108 days) and 2025 (40 days, August to October, after the July law). So rate cut expectations alone trigger the rule often | block | Base rate: "On the rule as written, the curve met it in 2013, 2017, 2020, 2023, 2024 and 2025. Counting the 8 debt limit years since 2011, 4 met it (2013, 2017, 2023, 2025), and in 2025 the cause was expected Fed cuts after the law. A limit driven kink showed in 3 of 8." Keep the rule only if the Desk accepts that Fed cuts can score it, and say so in the card or title. Rename "A bill-curve kink in 2027" |
| VF-05 | R28-2 a4, short version 6, section 1.2 table, P28A-3 base rate | "SOFR is 2 to 5 basis points above on ordinary days", "it sits" there | Too narrow. Ordinary days from 1 September ran from minus 5 to plus 9. Since the 10 December rise they ran from minus 2 to plus 5 (14 December, minus 1, is missing from the lane table) | fix | Card: "On 22 December SOFR was 2 basis points above the Fed's reserve rate (4.17% against 4.15%). Month ends jump higher (13 on 30 November)." P28A-3: "Since the 10 December rise the ordinary day gap ran from minus 2 to plus 5." |
| VF-06 | R28-1 a2 | "At recent speed the limit is reached between early February and early March 2027" | Only early February is the recent speed. Early March is last winter's speed | fix | "At the speed of July to November the limit is reached in early February 2027, and at last winter's speed in early March." |
| VF-07 | P28A-1 desk probability | "a Democratic Congress and a President who both say they want the limit raised" | No source in the lane for either statement. Section 1.1 says no announced plan from the incoming leaders was found | fix | "The 25% covers an early law and a slower pace of borrowing." |
| VF-08 | P28A-1 market line | "A search summary says traders saw an increase before July as unlikely (undated)" | No URL, no date, not in the price table or ledger, and the page is blocked (PLAN 8.7) | fix | "Market: Kalshi's debt limit market could not be read. None used." |
| VF-09 | P28A-1 base rate, section 8 | "(memory, to verify against CRS)" | Now verified for 2011 to 2021 in CRS R43389. 2025 verified in Treasury letter jy2798. 2023 rests on a search summary of the January 2023 start | fix | "(CRS R43389 for 2011 to 2021, Treasury letters for 2023 and 2025)". Also add to the event: "a suspension of SLGS sales alone does not count" (CRS lists a 2015 letter about SLGS before the measures proper) |
| VF-10 | P28A-5 base rate, section 8 | USDT fell below in May 2022, "about 2 of the last 5 years had such a day" (from memory) | USDT's May 2022 fall was intraday (about 0.95). On daily snapshots (DefiLlama coins history from CoinGecko ids) its lowest was 0.9960 on 11 May 2022, so it would not have met this rule. USDC met it in March 2023 (0.960 on 12 March). One USDC print of 0.988 on 30 June 2022 also shows, not confirmed on CoinGecko (free history stops at 365 days) | fix | "On daily prices, USDC fell below 0.995 in March 2023. USDT's May 2022 fall was within the day and daily snapshots stayed above 0.995. So at least 1 of the last 5 years had such a day." |
| VF-11 | P28A-6 rule | Resolve on the Q4 release, else compare with the "122.84 billion from the BDO report" | No outcome if the release is late. The BDO report was not opened, so 122.84 is secondary. "Below 132.4" also needs a rounding rule | fix | "YES if the published total is 132.3 billion dollars or less. If only a direct figure is given, compare it with the direct figure in the 30 September BDO report, read from that report at scoring. If nothing is published by 31 March 2027, void." |
| VF-12 | Section 1.3, R28-3 a4, section 8 | FDIC final rule of 10 December "Not checked", and only the OCC named | Duane Morris (10 December) reports the FDIC adopted its final rule that day, effective 18 January 2027, and also dropped the yield presumption. This also appears to meet P20-18 (FDIC finalises by 18 January), which should be scored from the FDIC release | fix | R28-3: "The bank regulators OCC and FDIC chose not to presume a breach when a partner pays 'rewards'." Add P20-18 to the scoring queue |
| VF-13 | R28-3 a2 | "The law ... A US-licensed issuer must ... pay out within two business days" | The Act says "timely redemption". Two business days comes from the OCC and FDIC rules | fix | "... or tokens of these. Under the bank regulators' rules it must pay out within two business days." |
| VF-14 | Section 2.3, price row P28-036 | 2025 high "about 306 billion dollars in March 2026", and "305.7 on 31 Mar 2026" | Mixed up. DefiLlama dollar coins: 2025 high 305.7 on 21 December 2025, 31 March 2026 is 306.7, 2026 high 313.1 on 20 May | fix | "passes its 2026 high (about 313 billion dollars in May 2026, DefiLlama)". Price note: "303.5 on 31 Dec 2025 and 306.7 on 31 Mar 2026 on today's file", or keep 302.4 with its date stated |
| VF-15 | R28-1 a3 | "The Treasury had not written to Congress about it by 23 December" | The lane supports "none found", not a proven absence | nit | "No Treasury letter about it was found by 23 December." |
| VF-16 | R28-1 a4 | "government funding runs out on 19 March 2027" | Two of the 12 yearly spending bills were passed in full, so only the rest runs out (CBNC) | nit | "most government funding runs out on 19 March 2027" |
| VF-17 | R28-1 a4 | Shutdown "betting markets ... 20 March about 31%" | The 20 March figure is one venue with a wide quote (29 to 34) | nit | "and Polymarket puts a shutdown by 20 March at about 31%" |
| VF-18 | R28-3 a4 | A Senate bill "failed a vote in September" | It was a procedural (cloture) vote, 49 to 50, confirmed by several news reports | nit | "failed a procedural vote in September, as reported" |
| VF-19 | Section 1.1, R28A-11 | Lame duck "adjourned without doing so (CBNC, 22 December)", graded confirmed | The CBNC page does not say so directly. The unchanged limit on the 21 December statement is the firm evidence | nit | "No law changing the limit had passed by 21 December (table IIIC)." |

## Summary counts

| severity | count | ids |
|---|---|---|
| block | 4 | VF-01 to VF-04 |
| fix | 10 | VF-05 to VF-14 |
| nit | 5 | VF-15 to VF-19 |
| total | 19 | |

## Price diet (PLAN 8.6)

Counted as tools/build_vault.py counts (money, not percentages): R28-1 visible 2, whole 3. R28-2 visible 2, whole 5. R28-3 visible 2, whole 4. All pass. No em-dash, en-dash or semicolon problem was seen in the card text. Wording about parties and officials is neutral.

## Not checked

Seat counts on an official roster, the stopgap law on congress.gov (the govinfo page for Public Law 119-163 returned an error), BNY's "second half of Q1", the replacement tariff court ruling, the Federal Register text of the OCC and FDIC rules, the BDO report, USAT supply, Circle's reserve mix, both Kalshi prices.

## Blocked (PLAN 8.7)

| address | what | tries | effect |
|---|---|---|---|
| forbes.com CLARITY article of 11 November | HTTP 403 | fetch tool once | Vote confirmed from other news reports |
| taxpolicycenter.org 1979 default post | HTTP 403 | fetch tool once | Closed by CRS R45011 |
| npr.org 1979 default story | HTTP 503 | fetch tool once | Closed by CRS R45011 |
| Kalshi | not retried (already BLK-007) | none | Prices unchecked |
