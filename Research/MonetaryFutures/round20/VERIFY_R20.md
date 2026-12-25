# VERIFY_R20

## 1. Headline result
Rows in the main table: 94. Match 50 (plus the NVIDIA leadership item, confirmed but not printed), unsupported 31, overstated 6, mismatch 3, partly matched 2, other 1. No Brier score changed (0.1167, 0.0951 and 0.1153 recomputed).
NVIDIA leadership: CONFIRMED by the company results release of 17 Nov and the SEC 8-K (Item 5.02, Huang resigned 11 Nov, Kress interim CEO). The draft does not print it and may add neutral wording.
Five most serious problems: spot gold $3,556.82 not found (VF-36, drives D12, D15 and the lead), the stablecoin figures do not match DefiLlama (VF-33, D10), the "touch 160" and "strongest in a year" claims overstate the sources (VF-42, VF-39), the IEA 1.7 million barrel and daily Brent figures are not found (VF-50, VF-52), and D11 and D15 should not be applied as written (VF-81, VF-88).
Also: Fitch's 30 Oct outlook cut resolves P5-61 Yes early (secondary), and several new predictions need rule fixes (section 5).


Note: Verifier file for Round 20. Sections are appended as work proceeds. Today is 2026-11-26.

## 3. Re-fetched items (running log)

RF-01 NVIDIA results release, https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/ . Seen: dated 17 Nov 2026, quarter ended 25 Oct. Revenue $115.8B, up 103% on a year, 20% on the quarter. Data Center $107.6B. Q4 guide $130.0B plus or minus 3%, extra week, "not assuming any Data Center compute revenue from China". Kress is "interim CEO and executive vice president and chief financial officer". Forward-looking text mentions "leadership transition and the search for a new chief executive officer". Result: R20-13 figures MATCH.
RF-02 NVIDIA 8-K, https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm (fetched without any contact header). Seen: Item 5.02, event date 11 Nov 2026, filed 12 Nov. Board "accepted the resignation of Jen-Hsun Huang, as NVIDIA's President, Chief Executive Officer and member of the Board", effective immediately. Kress named interim CEO while keeping CFO role, search for a permanent CEO. Harvey C. Jones named Chair of the Board. Result: leadership change CONFIRMED by primary source (company release plus SEC 8-K). Note the draft does not print it. Reports of personal reasons are press only and must not be printed.
RF-03 Federal Reserve press release 28 Oct, https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm . Seen: vote 10 to 2, range 3-3/4 to 4 percent, Cook and Hammack dissented preferring +25bp. MATCH.
RF-04 Fed minutes page, https://www.federalreserve.gov/monetarypolicy/fomcminutes20261028.htm . Seen: "almost all participants" judged "further action to raise the target range" likely appropriate under baseline outlook (conditional on baseline). A couple noted "an increase of more than 25 basis points could warrant consideration at the next meeting" if inflation data unfavourable. RMPs kept at zero, pace reviewed monthly. AI debt "complex and opaque financing structures". Page shows only "Last Update: November 18, 2026", release day not stated on the page. MATCH, but the draft drops the "under baseline outlook" condition (minor, see VF table).
RF-05 Treasury Debt to the Penny (fiscaldata API debt_to_penny). Seen: 2026-11-24 $40,793.31B, 2026-10-22 $40,444.34B (the draft says $40.44T, matches, rise $349B matches).
RF-06 Treasury daily par yield curve for Nov 2026, https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611 . 10y: 4.84 on 5 Nov, 5.15 on 13 Nov, 4.91 on 24 Nov. 2y 4.63 on 24 Nov. NEWER row exists: 25 Nov 10y 4.85, 2y 4.61. Real yield table: 10y real 2.79 on 24 Nov, high 2.92 on 16 Nov, 2.73 on 25 Nov. Breakeven 4.91-2.79 = 2.12 matches. MATCH, but the draft calls 24 Nov "now" when 25 Nov was already published.
RF-07 Monthly Treasury Statement table 9 (fiscaldata API mts_table_9), recomputed in python3 -I by me. Net interest Nov 2025 to Oct 2026 = $1,063.96B (draft $1,064.0B MATCH). National defense same 12 months = $994.12B (MATCH). Receipts from the nine receipt lines: Oct 2026 $368.94B, Oct 2025 $404.37B (fall 8.8%, MATCH). 12-month receipts $5,367.8B so interest share 19.82% (MATCH 19.8%). Customs Oct 2026 $19.22B, Oct 2025 $31.35B (MATCH). October deficit 773.0 outlays minus 368.9 receipts about $404.1B (MATCH, prior year $284.3B not rechecked). Note: September 2026 net interest row is only $34.8B (odd, probably a one-off offset), so the 12-month sum depends on that row. 
RF-08 TIC table, https://ticdata.treasury.gov/resource-center/data-chart-center/tic/Documents/slt_table5.html . Seen: foreign official $3,674.7B (Sep), $3,755.6B (Aug), $4,009.6B (Feb). Japan 1,063.1 / 1,068.3 / 1,239.3. China 563.9 / 590.7 / 694.2. Cayman 486.8 (Aug 463.0). Belgium 507.9 (Aug 490.5). Grand total 9,241.2. Official bills 288.5 (Feb 453.3). All draft figures MATCH (changes 80.9, 334.9, 176.2, 130.3, 23.8, 17.4 all recompute). Net TIC inflow $261.0B and official long-term purchases $27.6B not rechecked.
RF-09 Treasury refunding statement, https://home.treasury.gov/news/press-releases/sb0678 . Seen: "$125 billion", 3y $58B, 10y $42B, 30y $25B, about $28B new cash, "maintaining nominal coupon and FRN auction sizes for the next several quarters" (no "at least"), buybacks up to $70B liquidity support and up to $25B cash management, 7-year to a quarterly new issue with two reopenings from March 2027 issue. Bills: "In January, Treasury anticipates increasing auction sizes across the bill curve based on expected seasonal fiscal outflows", and bills sizes are REDUCED in shorter bills in December. MATCH. The "at least" in the August text (sb0590) was not re-fetched (limit hit), so that half rests on the lane.
RF-10 Treasury borrowing estimate, https://home.treasury.gov/news/press-releases/sb0675/ . Seen: $618B for Oct to Dec, "$10 billion lower than announced in August 2026", but "excluding that effect... $24 billion higher", end-December cash $850B, Jan to Mar $800B with end-March cash $1.000T. MATCH. The draft says "as reported", but this is a primary release so the hedge is not needed. The draft leaves out the $24B higher underlying figure, which matters for the score on P5-15 and for R20-5's tone.
RF-11 Fitch on France, press only (wsau.com Reuters copy, euronews 31 Oct). Seen: 30 Oct 2026 Fitch kept France at A+ and moved the outlook from stable to negative (previous review 28 Aug). Fitch's own release not retrieved, so SECONDARY. Moody's Aa3 negative on 23 Oct also press (Morningstar/Dow Jones).
RF-12 Round 5 prereg rules, round5/prereg.json. P5-61 "Fitch changes France's rating or outlook", rule "Any Fitch rating or outlook action on France before 2027", desk 7. The 30 Oct outlook move meets that rule, so P5-61 resolves YES early (secondary source). P5-72 rule: Polymarket style, a cut by either agency by 31 Oct, Fitch not counted. P5-21 rule: "Credible press reports", hearing held with Cook or counsel taking part. P5-29 rule: numbered announcement dated on or before 2026-11-10 Beijing time.
RF-13 Cook hearing, press (PBS/AP, Boston Globe, Daily Record, 17 Nov). Seen: Lowell letter to White House counsel Scharf says Cook will not take part unless the panel and rules change. Hearing moved to 14 Dec (date offered by Lowell). Mid-November sources only. P5-21 No: MATCH (secondary).
RF-14 China, press (S&P Global, Benchmark, MLex, political.org 9 Nov) and prcwire.org 11 Nov. Seen: MOFCOM with GAC "Announcement No. 58 of 2026" dated 9 Nov extends the suspension to 10 Jan 2027, hours before the 10 Nov lapse. Several outlets agree. MOFCOM text NOT retrieved. One source says dysprosium, terbium and yttrium stay under licence (draft says seven heavy rare earths, not checked). Also a two-month extension for 16 US firms on the export control list and 11 on the unreliable entity list. SECONDARY, MATCH on date and end date. A worry: the draft table row P5-29 says "all six", while one report says only items such as holmium, erbium, synthetic graphite are named. Scope is unverified.
RF-15 WGC Gold Demand Trends Q3 2026 (search snippets of gold.org, kitco 3 Nov, goldinvest). Seen: 321t net, up 42% on a year, "strongest quarter since Q4 2024", reported only 120t, Kazakhstan and Uzbekistan 14t each, Q3 2025 base shown as 226.3t in 2026 report. MATCH on 321 and 42 and 120. The draft's "strongest official quarter in a year" is not the WGC wording (WGC: since Q4 2024) so it is OVERSTATED or at least wrong in length. Gold spot: I could NOT find any $3,556.82 on 24 Nov. Latest found: $3,773 on 18 Nov (NST/Reuters), $3,715 on 19 Nov (usagold). So 24 Nov price is UNSUPPORTED by my search, though not contradicted.
RF-16 Oil, press (Star Malaysia 14 Nov, Nation Thailand). Seen: Brent settled $95.84 and WTI $88.56 on Fri 13 Nov. Brent fell 16% and WTI 13% in the week to 6 Nov. IEA monthly report points to return to surplus by end of 2026. The 1.7 mb/d Q4 surplus NOT found. EIA spot page could not be read (page cut off at 2017). Draft values $92.57 (9 Nov) and $92.44 (16 Nov) are possible given 95.84 on 13 Nov, not confirmed. Note one report on 12 Nov mentions "rising oil prices", so the path was not a straight fall.
RF-17 Bank Negara, https://www.bnm.gov.my/-/monetary-policy-statement-05112026 (search result, plus NST, Star, Malay Mail). Seen: OPR held at 2.75% on 5 Nov, final 2026 MPC, growth above 5% expected for 2026, Trading Economics calls it the eighth hold. Governor said on 18 Nov that BNM will assess data before deciding whether to raise in 2027. MATCH.
RF-18 Malaysia data, press (Business Today and Star 18 Nov, Star and Malay Mail 19 Nov). Seen: Q3 GDP 5.5% on the 18 Nov release against 5.3% advance (16 Oct), October CPI 1.9% against 1.8%, electricity gas and fuel group 4.7% (Sept 0.1%). MATCH. DOSM page itself not opened.
RF-19 French Assembly vote, LCP, Euronews FR, toutsurmesfinances and a summary of Assemblee nationale scrutin 9759. Seen: 4 Nov 2026, public vote, 458 against, 0 for, 2 abstentions (460 voting). Rejection of the first part carries the whole bill to the Senate with no spending debate. MATCH, but "458 to 0" leaves out 2 abstentions (so "unanimous" in the press is loose).
RF-20 Stablecoins, DefiLlama API https://stablecoins.llama.fi/stablecoincharts/all (pegged USD total, fetched 1 Dec). Seen: 21 Oct $300.16B, 16 Nov $286.19B, 26 Nov $281.34B. USDT now $173.15B and USDC $69.05B. The draft has $305B, $288.87B, USDT $175.33B. MISMATCH of 2.7B on 16 Nov and 4.8B on 21 Oct against this series. DefiLlama revises history and its series differ, so this may be a different total, but the draft cannot say "DefiLlama data" without naming the series. The direction (down about 5%) holds.
RF-21 OPEC, https://www.opec.org/pr-detail/2033620-1-november-2026.html (search result). Seen: seven core members kept December at September 2026 required production, next meeting 29 Nov. Outcome of 29 Nov meeting NOT found by 1 Dec (note only).
RF-22 S&P France decision of 27 Nov: one search returned only previews, no decision found (note only, one search was refused by the domain filter). Do not print a result.
Not re-fetched for lack of budget: EIA daily Brent and WTI (the EIA history page could not be read), WGC page itself (search snippets only), ticdata net inflow line, FRED broad dollar index, AFT and Bundesbank yields for 26 Nov, Treasury avg interest rate 3.570% (API 404), Moody's own release, BoJ 18 Dec date, FOMC strategy meeting claim, hyperscaler items.

(Section 3 above holds the re-fetch log. Sections 1 and 2 follow below, then 4, 5 and 6.)

## 2. Main table

Status key: match, mismatch, unsupported (not found by me or lane row too weak), overstated. "Hedge" says whether the draft already hedges. Lane status words are the lane's own (T1 and confirmed = verified, T2 and T3 plausible = secondary, unverified = do not print). "RF" points to section 3.

| id | where | draft's words (short) | status | what the source says | suggested wording |
|---|---|---|---|---|---|
| VF-01 | R20-13, lead | NVIDIA revenue $115.8B, up 103%, Data Center $107.6B | match (RF-01) | Release of 17 Nov says the same | keep |
| VF-02 | R20-13 | Guide about $130B, extra week, no China data centre compute | match (RF-01) | $130.0B plus or minus 3% | keep, add "plus or minus 3%" |
| VF-03 | not printed | Kress interim CEO | confirmed, not printed (RF-01, RF-02) | 8-K Item 5.02: Huang resigned 11 Nov, effective at once, Kress interim CEO and CFO, Harvey Jones Chair, search for a new CEO | If the Desk prints it: "On 11 November NVIDIA's board said its chief executive, Jensen Huang, had resigned. Chief financial officer Colette Kress is interim chief executive while the board searches for a successor (NVIDIA filing, 12 November)." Do not print the press reports on the reason |
| VF-04 | lead, R20-2 | Fed held 3.75 to 4.00 on 28 Oct, two of twelve wanted a hike | match (RF-03) | 10 to 2, Cook and Hammack, both for +25bp | keep |
| VF-05 | lead | "minutes ... say almost all participants expect more tightening" | overstated (RF-04) | Almost all judged further hikes "likely" appropriate under their baseline outlook, and most supported the hold | "say almost all participants judged further hikes likely to be needed if the economy follows their baseline" |
| VF-06 | R20-2 | couple open to more than 25bp in December if data disappoint | match (RF-04) | "an increase of more than 25 basis points could warrant consideration at the next meeting" if inflation data unfavourable | keep |
| VF-07 | R20-2, lead | Polymarket 94, Kalshi 92 on 25 Nov | unsupported (not re-fetched), hedged "as reported" | lane T3 plausible | keep the hedge, say "reported odds" |
| VF-08 | R20-2 | Q3 GDP 4.3% second estimate, PCE 3.8% and core 3.3%, unemployment 4.1%, payrolls 165k | match to lane T1 rows R20B-32, 34, 35 (not re-fetched) | n/a | keep |
| VF-09 | R20-2 | Warsh said strategy meetings: one of eight in 2027, two in 2028 | unsupported, hedged "as reported by wire services" | lane T3, no Fed document | keep hedge, or drop |
| VF-10 | R20-3, hero | 10y 5.13% to 4.91% on 24 Nov, low 4.84% on 5 Nov, high 5.15% on 13 Nov | match (RF-06) | 24 Nov 4.91, 5 Nov 4.84, 13 Nov 5.15. A 25 Nov print of 4.85 already existed | add "(25 November: 4.85%)" or move the date to 25 Nov for 10y, real yield 2.73, breakeven 2.12 |
| VF-11 | R20-3, hero | real 10y 2.76% to 2.79%, high 2.92% on 16 Nov | match (RF-06) | 24 Nov 2.79, 16 Nov 2.92. 25 Nov 2.73 | as VF-10 |
| VF-12 | R20-3, hero | breakeven 2.37% to 2.12% | match (RF-06 arithmetic for the end value) | 4.91 minus 2.79 = 2.12. The 2.37 start not rechecked | keep |
| VF-13 | R20-3 | 2y yield 4.81% to 4.63% | match for end value (RF-06) | 4.63 on 24 Nov | keep |
| VF-14 | R20-3 | JGB 10y 2.914% to 2.713%, 30y near 4% | match to lane T1, not re-fetched | n/a | keep |
| VF-15 | R20-3 | real growth 2.3%, gap about 0.5 point | match to lane (2.79 minus 2.3 = 0.49) | n/a | keep |
| VF-16 | R20-4 | RMPs at zero, reviewed monthly | match (RF-04) | "the pace of RMPs was not on a preset course", Desk decides each month | keep |
| VF-17 | R20-4 | NY Fed planned no RMPs 16 Nov to 11 Dec, about $14B reinvestment | unsupported, hedged "as reported" | lane T3 | keep hedge |
| VF-18 | R20-4 | Cook hearing moved to 14 Dec, counsel letter of 16 Nov, "as reported by CNBC" | match (secondary) (RF-13) | Lowell letter reported 17 Nov, Dec 14 date offered by Lowell, committee says no veto over members | keep. Note the draft says "wrote on 16 November": press is dated 17 Nov, letter date not checked |
| VF-19 | R20-5 | $125B refunding, $58B, $42B, $25B, about $28B new cash | match (RF-09) | same | keep |
| VF-20 | R20-5 | guidance "for the next several quarters", "at least" dropped | match for the new text (RF-09). The August "at least" not re-fetched | new text has no "at least" | keep |
| VF-21 | R20-5 | bills: "plans larger bill sizes across the curve in January", "strong demand for bills" | overstated (RF-09) | January: "increasing auction sizes across the bill curve based on expected seasonal fiscal outflows". December: shorter-dated bill sizes are reduced | "Treasury expects to raise bill auction sizes across the bill curve in January for seasonal reasons, after trimming short bills in December" |
| VF-22 | R20-5 | buybacks $70B and $25B, 7-year quarterly from March 2027 | match (RF-09) | same | keep |
| VF-23 | R20-5 | $618B, "about $10B below August", $800B, cash $850B, "as reported" | match (RF-10), hedge not needed | Primary release says so. It also says excluding the cash effect the estimate is $24B higher | Drop "as reported". Add "mostly because the starting cash balance was higher. Without that, the estimate is $24B higher" |
| VF-24 | R20-6, hero | debt $40.79T on 24 Nov, up $349B from $40.44T | match (RF-05) | 40,793.3B and 40,444.3B | keep |
| VF-25 | R20-6 | October deficit $404.1B against $284.3B, receipts down 8.8%, customs $31.4B to $19.2B | match (RF-07) for 404.1, 8.8%, 31.4, 19.2. The 284.3 not rechecked | n/a | keep |
| VF-26 | R20-6, hero | net interest $1,064.0B, defense $994.1B, 19.8% of receipts | match (RF-07) | 1,063.96, 994.12, 19.82% | keep. Mention that September 2026 net interest is unusually low ($34.8B) so the sum leans on that row |
| VF-27 | R20-6, hero | 19.5% before, 3.570% from 3.518% | unsupported (not rechecked) | lane T1 | keep, low risk |
| VF-28 | R20-6 | "largest October on record" "press reports", tariff refund link "press links" | unsupported, hedged | lane secondary | keep hedges |
| VF-29 | R20-7 | official $3,674.7B, down $80.9B and $334.9B since Feb peak $4,009.6B, bills 288.5 from 453.3 | match (RF-08) | same | keep |
| VF-30 | R20-7 | Japan $1,063.1B (down $176.2B), China $563.9B (down $130.3B) | match (RF-08) | Feb Japan 1,239.3, China 694.2 | keep |
| VF-31 | R20-7 | Cayman +$23.8B to $486.8B, Belgium +$17.4B to $507.9B, total $9,241.2B | match (RF-08) | same | keep. Note these are total foreign holdings by country, not official, so "custody centres" is the Desk's reading |
| VF-32 | R20-7 | net TIC inflow $261.0B, official long-term purchases $27.6B | match to lane T1, not re-fetched | n/a | keep |
| VF-33 | R20-7, R20-15, hero, D10 | stablecoins $288.87B on 16 Nov, $305B on 21 Oct, USDT $175.33B, USDC $69.24B | mismatch (RF-20) | DefiLlama pegged USD total: $286.19B on 16 Nov, $300.16B on 21 Oct, USDT $173.15B now | Say "about $286B to $289B" or "roughly $289B on the series used, down about 5% since 21 October", and name the series. Same for D10 ($288.9B) |
| VF-34 | R20-7, R20-15 | "about 4.1% of bills" | unsupported (derived, lane T3) | depends on the stablecoin level and on the bills stock | keep "about" and say derived |
| VF-35 | R20-7 | "by law will hold short bills" | overstated | GENIUS requires reserves in cash, deposits, short Treasuries, repo and similar, not only bills | "may hold short bills and other liquid assets" |
| VF-36 | R20-8, lead, hero | spot gold $3,556.82 on 24 Nov (CNBC) | unsupported (RF-15) | I found $3,773 on 18 Nov and $3,715 on 19 Nov, nothing for 24 Nov. Lane marks it T3 confirmed | Keep only after a reader opens the CNBC page. Otherwise "about $3,560 on 24 November (CNBC, as reported)" |
| VF-37 | R20-8, lead | gold down about 14% from about $4,130 | match as arithmetic (3,557 / 4,130 = 0.861) but start value is the lane's "implied" figure | n/a | say "about 14% below its 22 October level" |
| VF-38 | R20-8 | WGC Q3 321.2t, up 42%, about 120t reported, PBoC 63, Poland 40, Kazakhstan 14, Uzbekistan 14, Czech 5, Russia minus 19 | match for 321, 42%, 120, 14 and 14 (RF-15). Others lane T2, not re-fetched | n/a | keep |
| VF-39 | R20-8 | "the strongest official quarter in a year" | mismatch (RF-15) | WGC: strongest quarter since Q4 2024 | "the strongest since the fourth quarter of 2024 (WGC)" |
| VF-40 | R20-8 | US gold $42.22 book, $11B, now $930B vs $1.08T | match as arithmetic (261.5M oz times 3,557 = $930B, times 4,130 = $1.08T) but rests on VF-36 | n/a | add "at the 24 November price" |
| VF-41 | R20-8 | PBoC about 26t in October, 24th month, "as reported" | unsupported, hedged | lane T3 | keep hedge |
| VF-42 | lead, R20-9 | "Japan let the yen touch 160" | overstated | Verified NY noon rate high was 159.93. Trades above 160 are press only | "the yen came within a whisker of 160 (159.93 at the noon rate, with some trades above 160 reported)" |
| VF-43 | R20-9 | MOF zero intervention 29 Sep to 28 Oct, BoJ hold 8 to 1, Takata 1.5%, ETF sales ¥860B | match to lane T1 rows, not re-fetched. The MOF zero is also scored in P5-40 | n/a | keep |
| VF-44 | R20-9 | BoJ next meeting 18 Dec, odds above 70% | unsupported (secondary) hedged "press reports" for odds, not for date | BoJ date not rechecked | add "scheduled" hedge or check BoJ calendar |
| VF-45 | R20-10, lead | China extended six suspended measures to 10 Jan 2027 (Nos. 55 to 58, 61, 62) | match on date, scope unverified (RF-14) | Announcement No. 58 of 2026, 9 Nov, to 10 Jan 2027, press and trade-law sources only | keep "as reported". Say the MOFCOM text was not read, as the draft does |
| VF-46 | R20-10 | licensing for "seven medium and heavy rare earths" stays | unsupported | one source lists dysprosium, terbium and yttrium as still licensed, and holmium and erbium suspended | say "the April 2025 licensing regime stays" without a count |
| VF-47 | R20-10 | BIS filed 5 Nov, China 24% tariff suspended | unsupported, hedged | lane T3 | keep hedge |
| VF-48 | R20-10 | yuan 6.6770, "near a four-year high" | unsupported for the "four-year high" part | lane gives levels only | drop "near a four-year high" or source it |
| VF-49 | R20-11 | swap lines $146M, FIMA $1M, repo about $0.1B, RRP $316.7B, ¥79.4B | match to lane T1, not re-fetched | n/a | keep |
| VF-50 | R20-12, lead | Brent about $110 on 2 Nov, down 16% in week to 6 Nov, $92.57 on 9 Nov, $92.44 on 16 Nov | partly matched (RF-16). 16% matches. Brent settled $95.84 on 13 Nov | prices on 9 and 16 Nov not confirmed. Path was not smooth | add "(Brent $95.84 on 13 November)" or drop the single day figures and say "low 90s" |
| VF-51 | R20-12, lead | "down about 20% in November to about $92" | unsupported, hedged "as reported" | consistent with 110 to 92 (minus 16%) but 20% is not shown | keep hedge, say "about 16 to 20%" |
| VF-52 | R20-12, lead | IEA sees a 1.7 million b/d surplus in Q4, "as reported from 13 Nov report" | unsupported (RF-16) | I found only "return to surplus by the end of 2026" | "IEA expects the market to return to surplus by the end of 2026" unless the 1.7 figure is sourced |
| VF-53 | R20-12 | SPR lowest since October 1982 (Reuters) | match to lane T3 verified row, not re-fetched | n/a | keep |
| VF-54 | R20-12 | OPEC+ core seven kept December unchanged on 1 Nov, full group meets 29 Nov | match (RF-21) | OPEC 1 Nov release | keep. Meeting is now past, see section 4 notes |
| VF-55 | R20-13 | Alphabet capex $51.4B vs cash flow $42.3B, FCF minus $9.1B, Meta FCF minus $2.12B | unsupported, hedged "as reported" | lane T3 plausible. Meta figure dated 21 Oct, before the window | keep hedge. Say Meta is from its October report |
| VF-56 | R20-13 | Alphabet EUR 6B and Oracle $10B on 3 Nov, 7.000% to 8.650% | unsupported, hedged | lane T3 | keep hedge. Check that 8.650% belongs to Oracle |
| VF-57 | R20-13, R20-14, lead | $296B cloud bonds in 2026, Goldman $250B forecast | unsupported, hedged "by one estimate" | lane: blog summary of a Goldman count | keep hedge, name the blog |
| VF-58 | R20-13, lead | Nasdaq 100 fell about 5.9% on 5 to 6 Nov, over $2 trillion, reasons | unsupported, hedged "as reported" | lane T3 | keep hedge. Reasons list ("one bank's estimate 30%") should name the bank or drop |
| VF-59 | R20-13 | Fed minutes name opaque AI financing | match (RF-04) | "complex and opaque financing structures", off balance sheet leasing, circular financing | keep. It can say "most participants" |
| VF-60 | R20-14 | PJM bought 134,479 MW for 2027/28, short of requirement, "as reported by PJM" | unsupported (secondary, Dec 2025) | not re-fetched | keep hedge, note the date is December 2025 |
| VF-61 | R20-14 | ERCOT about 198 GW large-load requests Q1 2026 "by one report" | unsupported, hedged | lane secondary | keep hedge |
| VF-62 | R20-15 | OCC final rule 21 Oct, Fed proposed 24 Sep, Treasury interim rule 30 Sep, no final Fed or FDIC rule by 26 Nov | unsupported, hedged "as reported", the "no final rule found" is absence | lane T3 | keep, say "found by the lane" |
| VF-63 | R20-15 | law takes effect 18 Jan 2027 or 120 days after final rules, whichever first | match to the statute as I know it, lane secondary | n/a | keep |
| VF-64 | R20-15 | $270M bank stablecoin group, DBS and Kinexys 16 Nov, "as reported" | unsupported, hedged | lane T3 | keep hedge |
| VF-65 | R20-15 | "about 7% below May peak $309.7B" | mismatch with RF-20 | on the series I pulled, peak and level differ | drop or recompute from the same series |
| VF-66 | R20-16, D18, overtaken table | Assembly rejected revenue part 458 to 0 on 4 Nov | match (RF-19), 2 abstentions omitted | 458 against, 0 for, 2 abstained | "458 votes against, none for, 2 abstentions" |
| VF-67 | R20-16 | deficit 5.0% to 5.9% per Budget Minister Amiel | unsupported, not re-fetched | lane says verified on LCP | keep |
| VF-68 | R20-16 | Senate 20 Nov to 9 Dec, ordinance after 17 Dec, 49.3 | match to lane T2, not re-fetched | n/a | keep |
| VF-69 | R20-16 | Moody's Aa3 negative on 23 Oct | unsupported as a plain statement, lane T3 (secondary press: Morningstar/Dow Jones) | I did not open a Moody's release | "Moody's kept France at Aa3 with a negative outlook on 23 October, as reported" |
| VF-70 | R20-16, D16 | Fitch outlook to negative on 30 Oct, "as reported" | match, secondary (RF-11) | Fitch kept A+, outlook stable to negative, 30 Oct | keep hedge. Fitch rates France A+, same as S&P |
| VF-71 | R20-16 | S&P rates France A+, reviews on 27 Nov | unsupported as plain statement | A+ since Oct 2025 per press. 27 Nov is a preview date. The review is now past (RF-22) | hedge, and add that the outcome is after the window |
| VF-72 | R20-16, D23, hero | French 10y 4.74% and Bund 3.26% on 26 Nov, spread about 148bp, peak about 174bp on 22 Oct | unsupported (not re-fetched), derived | lane T3 | keep "about", name source of both yields (market quotes, not AFT or Bundesbank). See section 5, P20-13 |
| VF-73 | R20-17 | ECB held 29 Oct at 2.50, 2.65, 2.90, "not pre-committing" | match to lane T1, not re-fetched. ECB hold also scored in P5-65 | n/a | keep |
| VF-74 | R20-17 | euro area inflation 3.8% Sept, 3.2% Aug "as reported" | unsupported, hedged | lane T3 | keep hedge |
| VF-75 | R20-17 | markets priced about 80% for a December hike on 12 Nov (Trading Economics) | unsupported (14 days old by 26 Nov) | lane T3 | date it clearly. Say "on 12 November" as the draft does |
| VF-76 | R20-17 | Lagarde did not name TPI | match to lane (summariser check, not a raw search) | n/a | keep, hedge "in the published statement and Q&A" |
| VF-77 | R20-18 | OPR 2.75% on 5 Nov, eighth hold, growth above 5% | match (RF-17) | same | keep |
| VF-78 | R20-18 | headline inflation 1.8% and core 1.9% so far this year, data led in 2027 | match to lane T1 row, not re-fetched | n/a | keep |
| VF-79 | R20-18 | Q3 GDP 5.5% revised, 5.3% advance, Oct CPI 1.9% from 1.8%, fuel group 4.7% | match (RF-18) | same | keep |
| VF-80 | R20-18 | ringgit 4.1130 on 18 Nov, 4.0915 on 17 Nov | match to lane T3 confirmed, not re-fetched | n/a | keep |
| VF-81 | R20-18, D11 | broad dollar up 1.9% from 21 Oct to 20 Nov, and in D11 up 3.2% this year | unsupported (not re-fetched), and D11 mixes indices | the overtaken table says the Fed index was up only 1.3% on 21 Oct, the Desk's 2.8% may be another index | Do not apply D11. Keep "up 2.8%" with its October date, or print "Fed broad index up 3.2% this year" as a new line, not a replacement |
| VF-82 | R20-18 | Budget 2027 deficit 3.3% from 3.6%, fuel subsidies RM40B, savings RM15.5B | unsupported, hedged "as reported" | lane notes a pre-budget August source, wrong document | check the Budget 2027 papers before printing, or drop the figures |
| VF-83 | lead, R20-1 | Brier 0.117 on 37, desk 0.095 vs market 0.115 on 12 | match (section 4) | recomputed 0.1167, 0.0951, 0.1153 | keep |
| VF-84 | R20-1 | "Moody's or S&P downgrades France ... Both held" (table) | overstated | Moody's held on 23 Oct. S&P had no review in the window, so "held" is loose | "No. Moody's held, S&P took no action" |
| VF-85 | R20-1 | Cook hearing "75" desk, hearing moved to 14 Dec | match (RF-13) | press only | keep |
| VF-86 | R20-1 table | China P5-29 "To 10 January 2027, as reported" | match, secondary (RF-14) | rule asks for numbered announcement by 10 Nov Beijing time, No. 58 dated 9 Nov | keep, flagged secondary in the table |
| VF-87 | D11 | "Broad dollar up 3.2% this year on the Fed's index" | unsupported | see VF-81 | drop D11 |
| VF-88 | D15 | gold "roughly $25T", ratio "12× to 15×" | overstated (arithmetic from an unverified price) | 29.6T times 3,557/4,130 = $25.5T, 365/25.5 = 14.3 | use the safer option the notes mention: keep $29.6T "in October" and add "lower after the November fall". Do not print a $25T |
| VF-89 | D12 | "about $930B market on 2026-11-24" | match as arithmetic but depends on VF-36 | n/a | hold until VF-36 is confirmed, or say "about $0.9T" |
| VF-90 | D16, D17, D18, D19 to D22 | new calendar rows (S&P 11-27, OPEC+ 11-29, FOMC 12-09, CPI 12-10, Cook 12-14, TIC 12-15, BoJ 12-18, China 2027-01-10) | partly stale on 1 Dec | 27 Nov and 29 Nov are past, S&P and OPEC+ outcomes not found | If the Desk publishes after 29 Nov, convert rows to "result pending" or update from primary sources |
| VF-91 | D07 | $1,064.0B and $994.1B, FY2026 $1,051.8B | match (RF-07) | FY2026 figure not rechecked | keep |
| VF-92 | D01 to D06, D08 to D10, D13, D14, D23 to D29 | hero and tripwire values | match to the rows above, with D10 mismatch (VF-33), D08's 3.57% unsupported (not rechecked), D14's Brent text as VF-50 | n/a | apply except D10 and D11, D15 |
| VF-93 | hero table | "Fed funds ... 2026-11-26, Federal Reserve" | match | no change to the range since 28 Oct (the 9 Dec meeting is next) | keep |
| VF-94 | hero table | USD/JPY 158.76 on 20 Nov, spread 148bp, Brent 92, gold 3,556.82 | see VF-36, VF-50, VF-72 | n/a | n/a |

Count of rows by status (rows VF-01 to VF-94, a few rows have two statuses and are counted by their first or worst status): see section 1.

## 4. Prediction scores: confirmed or changed

Brier recomputed with python3 -I from the 37 desk probabilities and outcomes in the draft table (items checked against R20A rows and the Round 5 prereg).
- Desk Brier on all 37: 0.11665 (draft 0.117) CONFIRMED. Outcomes equal to 1: 22 (R20A says 22).
- Desk on the 12 market items: 0.09506 (draft 0.095) CONFIRMED. Market on the same 12: 0.11532 (draft 0.115) CONFIRMED.
- Sensitivity: if P5-14 (headline PCE exactly 3.6%, rule "between 3.0% and 3.6%") is read as exclusive, desk Brier on 37 becomes 0.1248. The draft says "two scores depend on how a rule is read", which is fair, but the rule text is only "BEA Personal Income and Outlays", so the inclusive reading is a choice.
- If P5-61 (Fitch, rule "Any Fitch rating or outlook action on France before 2027", desk 7) were added as a Yes at 0.07, the Brier on 38 becomes 0.1363. It is not one of the 37 because its due date is 2026-12-31. The Fitch outlook cut on 30 Oct meets the rule on its face, so the Desk can score P5-61 as Yes now, on a secondary source (RF-11). Only the draft notes mention it. I suggest a line in R20-1 or R20-16, and to score it in the next round after Fitch's own release is opened.
- Scores that I could check against a primary or near primary source: P5-01 to P5-04 (RF-03), P5-16, P5-17 (new text only), P5-19, P5-15 (RF-09, RF-10), P5-35, P5-36 (RF-08), P5-33 (RF-15 snippet, 321t), P5-72 and P5-61 rules (RF-12), P5-56 (RF-19).
- P5-72: CONFIRMED No on secondary press (Moody's held 23 Oct, no S&P action found, Fitch not counted by the rule). The market column of 90.5 is from the prereg and reads "thin $10.2k".
- P5-21: CONFIRMED No (no hearing on 5 Nov, moved to 14 Dec, RF-13), secondary.
- P5-29 to P5-31: CONFIRMED Yes, No, No on secondary sources (RF-14). Announcement dated 9 Nov, before the 10 Nov Beijing deadline. The scope "all six" is not shown in the MOFCOM text, which nobody has opened. If a reader finds that only some items were extended, P5-29 flips to No and P5-30 to Yes (desk 72 and 16 then score 0.52 and 0.71 instead of 0.08 and 0.03).
- P5-33, P5-34: WGC released 3 Nov not 30 Oct. The scores stand. Q2 289t not re-checked.
- P5-15: CONFIRMED No but the underlying figure is $24B higher. Draft R20-1 says "came in $10B lower" which is true for the headline and should carry the underlying note (VF-23).
- P5-17: the draft says "desk 40, which it did", correct on the new text. The August wording is taken from the lane (sb0590 fetch hit the usage limit).
- No score changed.

Notes on newer events (as of 1 Dec, for the Desk's attention only): S&P's 27 Nov review of France and the OPEC+ meeting of 29 Nov have occurred. I found no outcome for either, so nothing is printed. P5-59 and P5-60 (S&P, due 30 Nov) and P20-10 are therefore due and should be scored from primary sources.

## 5. New predictions: problems

Dates: all 19 events fall after 26 Nov 2026 (earliest are P20-10 on 29 Nov and P20-07 on 30 Nov). OK. All have a named source except where noted. Items P20-07 and P20-10 are already past their dates on 1 Dec, so the Desk must score them from the primary releases and must not edit the wording.

| id | problem | fix |
|---|---|---|
| P20-01, 02, 03 | Source named (FOMC statement and implementation note). P20-03 bundles three events as "any one counts", which makes the probability hard to read | split or keep, say that the 7 is for the union |
| P20-04 | BLS release date 10 Dec comes from the lane, fine. Rounding rule "as printed to one decimal" is clear | none |
| P20-05, 06 | "first print" of the TIC table, release 15 Dec per lane. The held base values are the September numbers verified in RF-08 | none. State that revisions to September do not change the base |
| P20-07 | Rule says "29 October to 26 November" and a "release period ends on another day" clause. The MOF monthly period is a fixed calendar and could be 29 Oct to 26 Nov, but the draft cannot know it. Also the lane R20B-42 is unverified | fine as written, because the fallback clause covers it |
| P20-08 | Named primary source (BoJ statement). Market note cites press about 70% | none |
| P20-09 | Market field 80 is a rates-market pricing from 12 Nov via Trading Economics, not a prediction market, and it is 14 days old. Putting it in the "Market" column mixes it with the 12 true market items used for the Brier comparison. Resolution date is 31 Dec although the ECB meets 16 and 17 Dec | mark the market as "rates pricing, 12 Nov" and keep it out of the market Brier comparison |
| P20-10 | "2027 production levels below those in force for December 2026" is ambiguous. The 1 Nov OPEC release says the core seven keep September 2026 required production for December, and the wider group has other levels. "Group-wide cut" is not defined | name the baseline table in the OPEC press release, or say "any headline reduction in the 2027 required production table" |
| P20-11 | Rule needs adoption "of the whole bill". Under the French finance law process the Senate votes on the first part (revenue) first, and if it rejects it the rest is not examined, so "No" could arise from a procedural path unrelated to the Senate's wish | accept either "adopts the revenue part and then the whole" or say clearly that rejection of the first part counts as No |
| P20-12 | Article 47 ordinance route is fine, source Journal officiel named. Desk 15 | none. Say Article 47 (not 47-1) |
| P20-13 | Tripwire spread of 148bp was derived from "two market yields" (lane) but the rule uses AFT TEC10 minus Bundesbank 10y. These two series differ in construction (TEC10 is a constant maturity yield, the Bundesbank series is a listed federal bond yield), so the starting point and the rule are not the same measure | restate the starting level on the same two series, or make the rule use the same two quotes as the 148bp |
| P20-14 | Labelled "(conditional C11)" but the rule is not conditional, and the rating bands in the rule are not defined for all three agencies (Aa3 to Baa1 is five notches for Moody's, A+ to BBB+ is three for Fitch and S&P) | fine, but delete "conditional" or define C11 in a note |
| P20-15 | MOFCOM text not retrieved and scope "all six" unverified (RF-14). Rule is clear on the source (numbered MOFCOM announcement dated by 10 Jan Beijing time) and the date is after 26 Nov | add "text to be read in the original, not a press summary" |
| P20-16 | The source named is "Federal Register notice or White House statement" or two news organisations. This committee is unlikely to publish in the Federal Register, and the second source is press, not a named primary source | name the White House or committee statement and Cook's counsel letters as the sources, with press as backup |
| P20-17 | Press only. "written submission entered into the hearing record" cannot be seen without the record | say who rules (committee or White House statement) |
| P20-18 | "A final rule implementing the GENIUS law" is open to any final rule by either agency, including a narrow procedural one. Federal Register publication has a lag of days | name the rule (for example Board rule on issuer standards) or say any final rule counts |
| P20-19 | Bank Negara first 2027 meeting: source named. Void if no meeting by 31 Jan. Fine | none |

## 6. Memory or unverified items printed

Lane rows marked unverified or memory (R20B-42, R20C-07, R20C-25, R20C-29, R20C-42) are NOT printed in the draft. Checked by search of DRAFT_R20.md: Lagarde leaving, Qivalis, no non-dollar oil settlement, no Japanese intervention, and ASEAN local-currency items do not appear (R20-9 says only that the figure "is due at the end of November", which is fine).

Rows marked secondary or plausible that the draft prints WITHOUT a hedge, or whose hedge is thin:
1. R20-16 "Moody's kept France at Aa3 with a negative outlook on 23 October" (lane T3 plausible). Add "as reported".
2. R20-16 "S&P ... reviews it on 27 November" (lane T3 plausible, review is now past).
3. R20-9 "Its next meeting is on 18 December" (BoJ, secondary). Add "scheduled".
4. R20-9 headline "Japan let the yen touch 160" and the lead (verified high was 159.93). See VF-42.
5. R20-8 spot gold $3,556.82 (lane T3 "confirmed" but I could not find it). See VF-36. Also drives D12 and D15 and the lead.
6. R20-5 "$618B ... as reported" is over-hedged, not under-hedged. The refunding release is primary.
7. R20-7 and hero "Stablecoins $288.87B on 16 Nov" (DefiLlama): mismatch with the series I pulled. See VF-33.
8. R20-12 IEA "1.7 million barrels a day" (lane T3 plausible) and the daily Brent settles on 9 and 16 Nov (lane T3 confirmed). Found only 95.84 on 13 Nov. See VF-50 and VF-52.
9. R20-10 "seven medium and heavy rare earths" (secondary). See VF-46.
10. R20-10 "near a four-year high" for the yuan, no lane source.
11. R20-11 and hero rows from R20B T1 were not re-fetched, but the draft may print them plainly.

Final reminders: the NVIDIA leadership change is confirmed from the 8-K and the results release. It is not printed in the draft. Any wording should stay neutral.
