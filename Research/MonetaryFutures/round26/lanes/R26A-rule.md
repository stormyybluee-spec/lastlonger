# R26A: A resolution rule for the four scenarios, tested on 1971 to 2025, with a base-rate table of famous money calls

Lane R26A, Round 26 (the Desk self-audit). As-of date 2026-12-23. General education, not advice.
Inputs read: round26/FRAME_R26.md, round26/curiosity/CURIOSITY.md (questions 1 and 10), C-E.md (Q1, Q2, Q6, Q7), C-B.md (Q8, Q9, Q12), PLAN.md 4.3 and 4.4, round3/scen.json, and the scenario definitions in round1/debates/Db-us-strategy-reserves.md section 6.3.
Data pulled live for this lane: IMF COFER through 2026 Q3 (IMF API, updated 18 December 2026), IMF Annual Reports 1983, 1990 and 1995 (currency tables), World Bank reserves with and without gold (summed over countries, gold at year-end London prices), FRED series CPILFESL, FEDFUNDS, TWEXMMTH, DTWEXBGS, SWPT, TREAST, WMTSECL1 and FDHBFIN. Calculations were run in a scratch folder. No other Desk file was changed.

## 0. The short version

1. **The rule in one line.** At the end of each horizon, look only at the last 24 months. Check S3, then S4, then S2. The first one whose test passes is the label. If none passes, the label is S1, as long as the dollar still holds at least half of world currency reserves and at least twice the next currency.
2. **S4 needs two things.** At least two "stress" signs from a closed list (a Fed yield cap, core inflation at 5% or more for 12 months, deeply negative real rates or price or credit controls, a Treasury market break, a dollar run) AND a "new arrangement" from a closed list (a change to the dollar's anchor, a G5 or G7 deal on the dollar, the Fed dropping its target under pressure, new taxes or controls on foreign holders). One stress sign alone is an "S4 episode", not the S4 regime.
3. **S2 needs a flow, not just a price.** Gold (plus any Bitcoin a G20 central bank reports as reserves) at 30% or more of world reserves at market value, AND central banks buying 500 tonnes or more a year, AND either a 3-point fall in the dollar's reserve share or a reported official Bitcoin holding or a $1 billion state-to-state gold or Bitcoin settlement. Without the flow test, 1974 to 1989 would count as S2 only because the gold price was high (gold was 58% of world reserves at market value in 1980).
4. **S3 needs an official physical unit.** A G20 state that issues debt, taxes or pays in kWh or a compute unit, plus real use in trade or credit. Dollar loans secured on power plants or chips (the "watt-dollar") are S1 evidence, not S3. Keep S3a (energy) and S3b (compute) as separate labels, but one odds line while both are tiny.
5. **No fifth scenario.** "Club dollar" (the dollar on top, access conditional) becomes a tag on S1 with its own three checks. On the rule's measures it already holds today, which is a strong reason not to treat it as a future scenario.
6. **History, 28 windows (1971 to 1972 through 2025).** Strict reading: S1 24 (86%), S4 4 (14%), S2 0, S3 0. Loose reading: S1 16 (57%), S4 12 (43%), S2 0, S3 0. All four strict S4 windows are 1971 to 1980. Since 1981: 0 of 22 strict, 6 of 22 loose (27%).
7. **2008 and 2020.** Both were loose S4 episodes (a dollar funding crisis, and in 2020 a Treasury market break) that ended as S1. The dollar index rose 23% (July 2008 to March 2009) and 9% (February to March 2020), and foreign holdings of Treasuries rose 58% and 11% over the next two years. But the dollar's share of reserves drifted down a little after both (62.6% to 61.9%, 61.3% to 59.4%). "More central" is true for funding and safe-asset demand, not for the reserve share.
8. **Episodes and regimes.** Across all 28 windows, 4 of 12 episodes were regimes (33%). In 1971 to 1982 it was 4 of 6. Since 1983 it is 0 of 6. The Desk's own numbers (S4 episode 30, S4 regime 22 for 2028) imply about 73%, a 1970s ratio.
9. **Base-rate table, 35 famous dated calls, 1979 to 2025.** Dated calls of dollar collapse, US hyperinflation, depression or a return to gold: 0 of 13 came true on time. Gold price targets: 1 of 3 on time, 2 late. Bitcoin price targets: 4 of 19 on time, 1 late, 14 missed. All 13 missed bullish Bitcoin targets overshot. Overall 5 of 35 on time (14%).
10. **For the Desk.** On the rule's measures, today reads S1 with no S4 stress sign firing (core CPI 2.9% in November 2026, real policy rate about +1, swap lines near zero, no yield cap, no failed auction). One measure is near its line: Fed custody holdings of Treasuries for foreign official accounts fell 10.2% in the year to 8 July 2026 (the rule uses the broader TIC measure, not custody).

## 1. The rule

### 1.1 When and what to read
- **Resolution dates.** H0 ends 31 December 2028, H1 ends 31 December 2035, H2 ends 31 December 2050. Read the data on 31 January after the horizon ends. If the World Gold Council full-year report is not out yet, wait until 15 February.
- **The window.** Every test looks only at the last 24 months of the horizon (for H0: 1 January 2027 to 31 December 2028). Level tests use the latest value published by the read date. This is what "the regime at the end of the horizon" means.
- **Only public data.** Every measure below is free and public. When a measure is missing for a past year, the rule says what to do.
- **When in doubt, an item does not count.** Items that need judgment (the "new arrangement" list) are closed lists. If two judges disagree on one item, it does not count, and the dispute is written down.

### 1.2 The measures
| id | measure | source | how to read it |
|---|---|---|---|
| M1 | Dollar share of allocated foreign currency reserves | IMF COFER (data.imf.org, dataset COFER). Before 1999: IMF Annual Report table "Share of national currencies in total identified official holdings of foreign exchange" | Latest quarter by the read date (for H0 that is 2028 Q3, published late December 2028). For 1985 to 1994 use the column with ECUs shown separately (the stricter one) |
| M2 | Dollar share of FX turnover (out of 200%) | BIS Triennial Survey | Latest survey (April 2028 for H0). Not measured before 1989 |
| M3 | Gold share of official reserves at market value | Official gold tonnes held by countries (IMF IFS or WGC World Official Gold Holdings) times the LBMA price on the last business day, divided by that value plus total COFER reserves. History: World Bank series FI.RES.TOTL.CD and FI.RES.XGLD.CD summed over countries | Value at the end of the window. Add Bitcoin only if a G20 central bank or finance ministry reports it in its official reserve assets (IMF reserve template) |
| M4 | Central bank net gold buying, tonnes a year | WGC Gold Demand Trends (the estimate that includes unreported buying) | Average over the two years of the window |
| M5 | US core CPI, year on year | BLS, FRED series CPILFESL | Longest run of consecutive months at or above 5.0% inside the window |
| M6 | Real policy rate | Effective fed funds (FRED FEDFUNDS) minus M5 | Longest run at or below minus 3.0 points |
| M7 | Dollar index | Fed broad nominal index (FRED DTWEXBGS). Before 2006 the Fed major-currency index (TWEXMMTH) | Largest peak-to-trough fall inside the window |
| M8 | Foreign official holdings of Treasuries | Treasury TIC, Major Foreign Holders table, foreign official line | Largest 12-month fall inside the window. Fed custody (FRED WMTSECL1) is a cross-check only, because custody can move without a sale |
| M9 | Fed dollar swap lines outstanding | FRED SWPT, Fed H.4.1 | Peak inside the window |
| M10 | Treasury payments and auctions | Treasury auction results (TreasuryDirect), Treasury statements | Any missed or late payment, any auction not fully sold, any 10-year or 30-year auction tail of 5.0 basis points or more (tails are reliably public only from about 2000) |
| M11 | Fed and Treasury actions | FOMC statements, Treasury and White House releases, G7 communiques | Checked against the closed lists in 1.5 |
| M12 | Physical-unit money | Treasury and central bank releases of G20 states, BIS, trade statistics | Checked against the S3 list in 1.4 |

### 1.3 S1 dollar extension, and S2 neutral reserve layer
**S1 core (both must hold):**
- S1-1. M1 at or above 50%.
- S1-2. M1 at least twice the share of the next currency.

**S1 strength (grade only, not a test):**
- S1-3. M2 at or above 80%.
- S1-4. The dollar part of world reserves (M1 times non-gold reserves) is larger than the gold part (M3 times total reserves).

S1 is "strong" when every strength check that has data holds (S1-3 has no data before 1989 and is then skipped), and "weak" when one fails. S1 is the label when no other scenario passes. Reason: the Desk's 62 for S1 includes worlds where stablecoins stall, so the Desk already uses S1 to mean "the dollar order continues". The "new rails" idea is a tag (1.7), not a test.

**S2 tests:**
- S2-1. M3 at or above 30%.
- S2-2. M4 at or above 500 tonnes a year on average over the window.
- S2-3. M1 fell 3 points or more over the window, or the gold part of reserves is at least as large as the dollar part.
- S2-4. A G20 central bank or finance ministry reports Bitcoin in its official reserve assets, or a documented state-to-state settlement of $1 billion or more in gold or Bitcoin inside the window.

**Strict S2:** S2-1 and S2-2 and at least one of S2-3 or S2-4.
**Loose S2:** S2-2 and at least one of the other three.
Why S2-2 is always required: in 1974 to 1989, gold's market value was 35% to 58% of world reserves, but central banks were not buying (the IMF and the US Treasury sold gold in the late 1970s). A high gold price alone is not a neutral reserve layer. The US Strategic Bitcoin Reserve (executive order of 11 March 2025) holds forfeited coins, is not reported as a reserve asset and was not bought, so it does not count for S2-4.

### 1.4 S3 energy or compute standard
- S3-1. A G20 government or central bank issues debt, sets a tax, or pays wages or transfers in a physical unit, or indexed to one: an energy unit such as kWh or MWh (this is S3a), or a defined compute unit such as a named chip-hour or a benchmark task (this is S3b). A bond indexed to an energy price in money terms does not count. The payout must be defined in the physical unit.
- S3-2. At least 5% of a trade flow worth $100 billion or more a year, or of measured machine-to-machine (AI agent) payments, is invoiced and settled in such a unit, not in a currency.
- S3-3. Claims written in such units reach 1% or more of a G20 economy's credit outstanding (for the US, the Fed's Financial Accounts).
- S3-4. A G20 central bank accepts claims written in such units as eligible collateral, valued in the physical unit.

**Strict S3:** S3-1 and at least one of S3-2 or S3-3. **Loose S3:** any two of the four.
What does not count: dollar loans secured on data centres, power plants or chips (the watt-dollar), compute priced in dollars, and oil priced in dollars. These are S1 evidence, because the unit of account is still the dollar. Nearest past case: Venezuela's oil-linked "Petro" (2018), which was not a G20 state and was later shut.

**Should S3 be split?** Yes, as two labels, S3a energy and S3b compute, for four reasons.
1. Different winners. A kWh unit favours the cheapest maker of power and power hardware (China, the Gulf). A compute unit favours whoever licenses the top chips (the US), which looks more like club-dollar S1 than like a new standard (reader B, Q8).
2. Different tests. A kWh is a fixed physical unit with meters. A compute unit loses value fast as chips improve, so it needs an index rule, and without one it is not a stable unit of account.
3. Different paths. Reader B's Q9 finds energy-money ideas peak after crises (1921, 1932 to 1933, 1981, 2009). If that holds, S3a mostly arrives through S4, while S3b could arrive through a dominant platform in calm times.
4. Scoring. Splitting the label costs nothing and tells a 2029 judge what to write down.
But keep one odds line for S3 while the total is 3 or less, because splitting 1 point into two half-points is false precision. Split the odds when either part passes 3.

### 1.5 S4 disorderly reset
**Stress signs (inside the window):**
- A. Yield control. The Fed, alone or with the Treasury, announces a numeric cap or target for any Treasury yield of 1 year or longer, or a written Treasury and Fed accord gives the Treasury a say over rates or the Fed balance sheet.
- B. Inflation. M5 at or above 5.0% for 12 consecutive months or more.
- C. Repression. M6 at or below minus 3.0 for 12 consecutive months or more, OR mandatory national wage and price controls, OR mandatory credit controls.
- D. Treasury market break. Any item in M10, OR Fed purchases of $500 billion or more of Treasuries within 4 weeks to restore market function.
- E. Dollar run. M7 falls 20% or more peak to trough, OR M8 falls 10% or more in 12 months, OR the US borrows foreign currency or draws on the IMF to defend the dollar, OR the US suspends convertibility under conversion pressure.
- F (loose reading only). Dollar funding crisis: M9 peaks at $200 billion or more.

**New arrangement (inside the window), closed list:**
- N1. A change to the dollar's legal anchor or exchange regime (gold convertibility, the official gold price, a peg or the end of one).
- N2. A written G5, G7 or G20 agreement that sets or moves the dollar's exchange rate, or a joint intervention plan with partner central banks to support or move it.
- N3. The Fed drops its main policy target or framework under inflation or dollar pressure.
- N4. New taxes, fees or capital controls applied to foreign holders of US assets in general (for example a user fee on foreign holders), or on US capital flows. Sanctions aimed at named states do not count here. They count for the club tag (1.7).
- N5. Stress sign A (a yield cap is itself a new arrangement).

**Strict S4:** at least one N item AND at least two of A to E.
**Loose S4:** at least one of A to F.

### 1.6 Picking exactly one label
Apply the strict tests in this order: S3, then S4, then S2. The first that passes is the strict label. If none passes, the strict label is S1, provided S1-1 and S1-2 hold. If even the S1 core fails, the label is the scenario with the largest share of its own conditions met, and a tie goes to S1.
Do the same with the loose tests to get the loose label.

Why this order. S3 is the rarest and most specific, so if it is met it is the best description. S4 comes before S2 because the window is the last 24 months: if stress is still live at the end, the system is not yet settled, even if gold is rising. If a crisis happened earlier in a long horizon and a gold layer has settled by the end, S4 no longer passes in the final window and S2 can win. S1 is the default because it has been the state of the world since 1945.

How to score the Desk. Use the strict label to resolve the "dominant regime" odds (one of four outcomes, multi-class Brier). Use the loose S4 test, applied to the whole horizon, to resolve the "S4 episode occurs" odds in Db-09's second table.

### 1.7 Tags (recorded, never change the label)
- **S1 rails tag ("extended").** Dollar fiat-backed stablecoins plus tokenized Treasury funds at $500 billion or more, with 90% or more of the stablecoin total in dollars. About $304 billion of stablecoins today (Round 3), so not yet.
- **Club tag.** Two of three: (C1) two or more new US dollar-access or chip-access tools in the horizon that set non-monetary conditions (alignment on sanctions, chip controls, China ties, investment pledges), (C2) the US or G7 freezes or blocks the official reserves of a state holding $50 billion or more, (C3) the Fed's standing swap-line list stays at five or shrinks while new dollar lines go through the Treasury's Exchange Stabilization Fund with conditions.

**Is a fifth scenario ("club dollar") needed?** No. Make it a tag on S1, and if the Court wants odds, split S1 into S1-open and S1-club for H1 and H2 only. Reasons:
1. On every headline measure (reserve share, FX turnover, Treasury demand) a club dollar looks exactly like S1, so a 2029 judge would need a second rule to tell them apart. Two rules double the room for disagreement.
2. The club tag already holds today. C2: Russia's reserves were frozen in 2022. C1: the Treasury's $20 billion swap line with Argentina in October 2025 and the US licence rules that now reach AI chips in Malaysia. C3: the Fed renewed only its five standing lines in April 2026, while the UAE's request was routed to the Exchange Stabilization Fund (R3A-13, R3A-17). A "future" that is already the present is a state of S1, not a separate future.
3. History says the club dollar is old. From 1945 to 1991 the Soviet bloc was outside the dollar system. The open dollar of 1992 to 2021 may be the exception, not the rule.
4. For Malaysia the difference matters a lot (it has no Fed swap line), which is why the tag should be printed beside every S1 reading.

### 1.8 What the rule says now, and what each label would need in 2027 to 2028
**Reading for 2025 and 2026 to date (not a resolution, a test run):** S1 under both readings, strong (M2 89.2% in 2025, and the dollar part of reserves, about $7.4 trillion, is well above the gold part). Club tag: yes. Rails tag: no.
| measure | latest | line | status |
|---|---|---|---|
| M1 dollar reserve share | 56.33% (2026 Q3), 56.82% (Q2, revised from the 56.70% in R14B-29) | 50% for the S1 core, a 3-point fall for S2-3 | S1 core holds |
| M1 next currency | euro 20.60% | dollar at least twice | holds (2.7 times) |
| M3 gold share | about 25% (end 2025, World Bank coverage of 138 countries) | 30% | below. At the Desk's recorded 2026 gold peak near $5,608 (DCA-36) it briefly passed 30% |
| M4 central bank buying | 863 t (2025), 1,092 t (2024) | 500 t a year | above |
| M5 core CPI | 2.9% (November 2026) | 5.0% for 12 months | well below |
| M6 real policy rate | about +1.0 (fed funds 3.88% in November) | minus 3.0 for 12 months | well above |
| M7 dollar index | broad index down 4.7% from January 2025 to December 2026 | 20% fall | well inside |
| M8 foreign official Treasuries | TIC: minus $254 billion from February to August 2026 (Db-12). Fed custody: minus 10.2% in the year to 8 July 2026 | 10% in 12 months on TIC | custody crossed the line, TIC not computed here. Watch item |
| M9 swap lines | about $0.1 billion (December 2026) | $200 billion | far below |
| A, N items | none | any | none |

**What it would take in the H0 window (2027 to 2028):**
- S4 strict: one N item (for example a Fed and Treasury accord, a yield cap, a G7 deal to weaken the dollar, a user fee on foreign holders) plus two stress signs (for example a missed payment in a debt-limit standoff and a 10% fall in official holdings).
- S2 strict: buying of 500 t or more a year continues, gold's share reaches 30% (with today's reserves and about 33,000 tonnes held by countries, a gold price near $5,300 at the end of 2028), and the dollar's share falls about 3 points from its 2026 Q4 value, to near 53%.
- S3 strict: a G20 state pays or borrows in kWh or a compute unit and it reaches real trade or credit use. Nothing close exists.
- Otherwise S1.

### 1.9 Weak points of the rule (so the Court can fix them now, not in 2029)
1. **The 1977 to 1978 call rests on one judgment.** The November 1978 dollar rescue (Carter bonds in marks and Swiss francs, an IMF drawing, enlarged swap lines with Germany, Japan and Switzerland) counts as both a stress sign (E) and a new arrangement (N2, a joint intervention plan). If N2 is read narrowly, 1977 to 1978 becomes strict S1, and the strict count falls to 3 of 28.
2. **2021 to 2022 rests on N4.** The window had three stress signs (core CPI at 5% or more for 13 months, real rates below minus 3 for 18 months, a 5.2 basis point tail at the 30-year auction in November 2021) but no N item, because the freeze of Russia's reserves is a sanction on one state. If a judge counts the freeze as a new arrangement, 2021 to 2022 becomes strict S4 and the strict count rises to 5 of 28.
3. **The auction-tail line is sharp.** Only two 10-year or 30-year tails of 5 basis points or more were found (5.2 in November 2021, 5.3 on 9 November 2023). The second alone makes 2023 to 2024 a loose S4. A 6 basis point line would remove it.
4. **Pre-1999 reserve shares change with the ECU treatment.** In 1990 the dollar held 49.1% with ECUs separate but more with ECU swaps counted as dollars. The stricter column is used.
5. **Custody against TIC.** Custody fell 10.2% in a year by July 2026 partly because holders moved securities to other custodians. The rule uses TIC.

## 2. The rule applied to 1971 to 2025

Strict and loose labels use 1.6. Key data: dollar reserve share and gold share at the end of the window, core CPI run at 5% or more (months), real policy rate run at minus 3 or below (months), largest dollar fall inside the window, and the events that fire a condition. Dollar shares: IMF Annual Reports (1973 to 1994) and COFER (1999 on). Gold shares: World Bank, summed over countries.

| window | strict | loose | key data |
|---|---|---|---|
| 1971 to 1972 | S4 | S4 | Gold window closed 15 Aug 1971, Smithsonian devaluation Dec 1971 (N1, N2). Wage and price controls from Aug 1971 (C). Convertibility suspended under conversion pressure (E). Core CPI run 3 months. Dollar share about 76% (1973). Gold share 35.8% |
| 1973 to 1974 | S4 | S4 | Second devaluation Feb 1973, float Mar 1973 (N1). Core CPI 11.3% by Dec 1974, run 12 (B). Price controls to Apr 1974 (C). Dollar index fall 11%. Gold share 52.2%, so S1-4 fails |
| 1975 to 1976 | S1 (strong) | S4 | Jamaica accords Jan 1976 (N1) but only one stress sign: core CPI run 24 (B). Real rate below minus 3 for only 6 months. Dollar share 79.7%. Gold share 39.0%, dollar part still larger. S2-2 fails (IMF gold sales from 1976) |
| 1977 to 1978 | S4 | S4 | Core CPI run 24 (B). Nov 1978 rescue package with foreign currency Treasury bonds and an IMF drawing (E, N2). Dollar index fall 14%. Dollar share 76.9%. Gold share 42.6% |
| 1979 to 1980 | S4 | S4 | Fed switch to reserve targeting Oct 1979 (N3). Core CPI peak 13.6%, run 24 (B). Credit controls Mar to Jul 1980 (C). Late payment on Treasury bills Apr to May 1979 (D). Dollar share 68.7%. Gold share 58.0% |
| 1981 to 1982 | S1 (weak) | S4 | Core CPI run 23 (B), no N item. Real rate stayed above +2.8. Dollar index up 22%. Dollar share 71.4%. Gold share 55.0%, so S1-4 fails |
| 1983 to 1984 | S1 (weak) | S1 | Core CPI run 8. Dollar index up 18%. Dollar share 70.1%. Gold share 43.4% (gold part slightly larger) |
| 1985 to 1986 | S1 (weak) | S4 | Plaza accord Sep 1985 (N2) and a 26.7% fall in the major-currency dollar index (E), one stress sign only. Dollar share 56.4% (ECUs separate). Gold share 44.4% |
| 1987 to 1988 | S1 (weak) | S1 | Louvre accord Feb 1987 (N2), no stress sign (dollar fall 13.6%, core CPI under 5%). Dollar share 54.5%. Gold share 36.8% |
| 1989 to 1990 | S1 (fallback) | S1 | Dollar share 49.1% at end 1990 (ECUs separate), below the 50% core line, the only window where the S1 core fails. No other scenario passes. S1 meets 3 of 4 conditions (M2 90% in 1989, gold part smaller), S2 meets 1 of 4 (share fell 5.4 points), so S1. Core CPI run 6 |
| 1991 to 1992 | S1 | S1 | Core CPI run 5. Dollar share 55.1%. Gold share 25.0% |
| 1993 to 1994 | S1 | S1 | Bond sell-off of 1994 is not on the list. Dollar share 57.1%. Gold share 22.8% |
| 1995 to 1996 | S1 | S1 | No stress sign. Dollar share between 57% and 71% (years not fetched). Gold share 17.3% |
| 1997 to 1998 | S1 | S1 | Asian crisis and LTCM, no US stress sign. Gold share 14.0% |
| 1999 to 2000 | S1 | S1 | Dollar share 69.7%. Gold share 11.7% |
| 2001 to 2002 | S1 | S1 | Dollar share 64.9%. Gold share 11.6% |
| 2003 to 2004 | S1 | S1 | Major-currency dollar index fell 18.9%, just under the 20% line. Dollar share 63.3%. Gold share 9.4% |
| 2005 to 2006 | S1 | S1 | Dollar share 63.7%. Gold share 9.5% |
| 2007 to 2008 | S1 | S4 | Swap lines peak $583 billion on 17 Dec 2008 (F). No stress sign A to E: core CPI under 3%, broad dollar index up 23% from July 2008 to March 2009. Dollar share 62.9% |
| 2009 to 2010 | S1 | S4 | Swap lines $538 billion on 7 Jan 2009 (F). Fed Treasury buying in 2009 was well under $500 billion in 4 weeks. Dollar share 61.9% |
| 2011 to 2012 | S1 | S1 | Debt-limit standoff and a rating cut in 2011, no missed payment. Swap lines peak $109 billion. Dollar share 61.8% |
| 2013 to 2014 | S1 | S1 | Dollar share 62.7%. Gold share 8.6% |
| 2015 to 2016 | S1 | S1 | Broad dollar up 13.6%. Dollar share 64.7% |
| 2017 to 2018 | S1 | S1 | Dollar share 62.1%. Gold share 9.8% |
| 2019 to 2020 | S1 | S4 | Fed bought $1,148 billion of Treasuries in the 4 weeks to 15 Apr 2020 (D). Swap lines $449 billion on 27 May 2020 (F). No N item. Dollar share 59.5% |
| 2021 to 2022 | S1 | S4 | Core CPI run 13 (B), real rate below minus 3 for 18 months (C), 30-year tail 5.2 bp in Nov 2021 (D). No N item (see 1.9 point 2). Broad dollar up 9.6%. Club tag from 2022. Dollar share 59.0% |
| 2023 to 2024 | S1 | S4 | 30-year tail 5.3 bp on 9 Nov 2023 (D). Core CPI run 5. Dollar share 58.4%. Gold share 18.0%. Buying above 1,000 t a year but S2-1 and S2-3 fail |
| 2025 | S1 | S1 | One-year window. Broad dollar down 6.7%. Dollar share 56.5%. Gold share about 25%. Buying 863 t. Club tag (Argentina swap line). The closest S2 has come, still short on S2-1 and S2-3 |

Note on the S1 grade: "strong" means every strength check with data holds (S1-3 has no data before 1989 and is then skipped). In 1975 to 1976 the dollar part of reserves (about $169 billion) was larger than the gold part (about $136 billion), so that window is strong S1. In 1981 to 1988 the grade is weak because S1-4 fails: the market value of gold was larger than the dollar part of reserves. From 1991 on every S1 window is strong.

### 2.1 Counts
| label | strict, 28 windows | loose, 28 windows | strict, 27 two-year windows | loose, 27 two-year windows |
|---|---|---|---|---|
| S1 | 24 (86%) | 16 (57%) | 23 (85%) | 15 (56%) |
| S2 | 0 | 0 | 0 | 0 |
| S3 | 0 | 0 | 0 | 0 |
| S4 | 4 (14%) | 12 (43%) | 4 (15%) | 12 (44%) |

By era:
| era | windows | strict S4 | loose S4 | episodes that were regimes |
|---|---|---|---|---|
| 1971 to 1982 | 6 | 4 (67%) | 6 (100%) | 4 of 6 |
| 1983 to 2025 | 22 | 0 (0%) | 6 (27%) | 0 of 6 |
| all | 28 | 4 (14%) | 12 (43%) | 4 of 12 (33%) |

Against reader E's first guess (strict about 10%, loose 30% to 35%): both real counts are higher. The 1970s give four strict windows, not two or three, and the loose list picks up 2008, 2009, 2020 and 2023.

Sensitivity (from 1.9): narrow N2 gives strict S4 3 of 28. Counting the Russia freeze as N4 gives 5 of 28. A 6 basis point tail line gives loose S4 11 of 28. The strict range is 11% to 18%. The loose range is 39% to 43%.

### 2.2 The 2008 and 2020 pattern
Both crises fired loose S4 signs and both ended as S1. What moved, and what did not:
| measure | 2008 crisis | 2020 crisis |
|---|---|---|
| Broad dollar index in the acute phase | up 23% (85.9 on 15 Jul 2008 to 106.0 on 3 Mar 2009) | up 9% (115.9 on 4 Feb 2020 to 126.1 on 23 Mar 2020) |
| Dollar index about two years later | still 6% above July 2008 (Dec 2010) | back to its February 2020 level (Dec 2021) |
| Foreign holdings of Treasuries (FDHBFIN) | $2.80 trillion (Q3 2008) to $4.44 trillion (Q4 2010), up 58% | $6.95 trillion (Q1 2020) to $7.74 trillion (Q4 2021), up 11% |
| Fed swap lines (the Fed as lender of last resort for the world) | $583 billion peak | $449 billion peak, plus the new FIMA repo facility |
| Dollar share of reserves (COFER, revised) | 62.60% (Q4 2007) to 62.19% (Q4 2009) | 61.32% (Q4 2019) to 59.40% (Q4 2021) |
| Dollar share of FX turnover (BIS) | 85.6% (2007) to 84.9% (2010), then 87.0% (2013) | 88.3% (2019) to 88.4% (2022) |

What this means: in both crises the world ran to the dollar and the Fed became the world's dollar lender, so the dollar was more central for funding and safe assets. The reserve share did not rise. It kept its slow drift down. Reader A's question ("given a crisis, the dollar's share is not lower two years later") scores 0 of 2 on COFER and 1 of 2 on turnover. The Desk's S1 and S4 split hides this path: a crisis can be an S4 episode that strengthens S1. The rule handles it by labelling the episode (loose S4) and the regime (strict S1) separately.

## 3. Base-rate table: famous dated public calls, 1979 to 2025

How the list was built: calls found in reviews of failed and successful forecasts, in the Desk's own ledger, and by direct search. Only calls with a date of the call, a clear claim and a deadline (stated or clearly implied) are kept. Neutral words: the call and the outcome, not a judgment of the person. Selection bias: "failed predictions" articles over-sample misses, so the true hit rate of all calls could be higher. Two of the sources (DL News 2024 and 2025) graded hits and misses together, which helps.

"On time" means the target was met by the deadline. "Late" means met after the deadline. "No" means not met by the deadline and, for the collapse calls, not met by 23 December 2026 either.

### 3.1 Dollar collapse, US hyperinflation or depression, reserve shift
| # | date of call | who | the call | by when | what happened | came true? | source |
|---|---|---|---|---|---|---|---|
| 1 | 1979 | Howard Ruff, book "How to Prosper During the Coming Bad Years" | The US was headed for a hyperinflationary depression | 1980s (implied) | Core CPI peaked at 13.6% (1980) and was under 5% by 1983. No hyperinflation | No | https://en.wikipedia.org/wiki/Howard_Ruff |
| 2 | 1980 | Douglas Casey, book "Crisis Investing" (subtitle on the coming Great Depression) | A great depression in the 1980s | 1980s | Expansion from 1983 to 1990. No depression | No | https://en.wikipedia.org/wiki/Doug_Casey |
| 3 | 1987 | Ravi Batra, book "The Great Depression of 1990" | A full depression in the US in 1990 | 1990 | A mild recession in 1990 to 1991 | No | https://en.wikipedia.org/wiki/The_Great_Depression_of_1990 |
| 4 | 1992 | Harry Figgie and Gerald Swanson, book "Bankruptcy 1995" | Interest would eat all tax revenue by 1997, the Fed would print, the world would flee Treasuries, hyperinflation | 1995 to 1997 | Treasuries stayed in demand, budget surplus by 1998 | No | https://www.fa-mag.com/news/a-catastrophist-golden-oldie-27809.html |
| 5 | Oct 2003 | Paul Volcker (former Fed Chair), reported remark | A 75% chance of a currency crisis, near term | No date (scored at 5 years) | The dollar fell 37% against major currencies from Feb 2002 to Mar 2008 in an orderly way. No crisis. The dollar rose in late 2008 | No (the fall came, the crisis did not) | https://webarchive.library.unt.edu/eot2008/20080919222344/http:/budget.senate.gov/democratic/charts/2004/quotes/Volckerbelieves.pdf |
| 6 | Apr 2008 | Menzie Chinn and Jeffrey Frankel, NBER paper | The euro may pass the dollar as the leading reserve currency by about 2015 (scenario-based) | 2015 | End 2015: dollar 64.15%, euro 19.40% (COFER) | No | https://www.nber.org/papers/w13909 |
| 7 | May 2009 | Marc Faber, Bloomberg TV interview | "100 percent sure" the US will go into hyperinflation near Zimbabwe's level | No date | Highest core CPI since then 6.6% (Sep 2022) | No (17 years on) | https://www.cjr.org/economic_crisis/nut_says_moon_is_made_of_chees.php |
| 8 | 2009, revised 2011 | David Wiedemer and others, book "Aftershock" | Dollar collapse and US default (a reviewer's summary dates it by 2014) | 2014 | No default, the dollar rose in 2014 | No | https://www.fisherinvestments.com/en-us/marketminder/apocalypse-now |
| 9 | 15 Nov 2010 | Open letter to the Fed Chair, 23 signers | QE2 purchases "risk currency debasement and inflation" | No date (scored at 10 years) | Core CPI never above 2.4% from 2011 to 2020. Inflation above 5% came in 2021 to 2022 after the pandemic shock | No within 10 years | https://www.hoover.org/research/open-letter-ben-bernanke |
| 10 | Jan 2012 | John Williams, ShadowStats | US hyperinflation by the end of 2014 | End 2014 | Core CPI about 1.6% in 2014 | No | https://www.canadianminingjournal.com/featured-article/bailing-on-the-buck |

### 3.2 Return to gold, or gold-backed money
| # | date of call | who | the call | by when | what happened | came true? | source |
|---|---|---|---|---|---|---|---|
| 11 | May 2011 | Steve Forbes, publisher, interview | The US returns to a gold standard within five years | 2016 | No | No | https://thenewamerican.com/forbes-return-to-gold-standard-within-five-years |
| 12 | Jul 2023 | RT reports, widely repeated | BRICS would announce a gold-backed currency at the August 2023 summit | Aug 2023 | South Africa's senior diplomat said no currency was planned. The summit added members, no currency | No | https://www.kitco.com/news/article/2023-07-20/no-brics-currency-announcement-planned-over-40-nations-want-join-sa-senior |
| 13 | 2024 | Luke Gromen, analyst | A "Nixonian shock" (gold revaluation) in the first half of 2025 | Jun 2025 | No revaluation of US gold | No | https://www.fxstreet.com/analysis/the-us-is-ready-with-a-gold-revaluation-mechanism-too-202408151424 |

### 3.3 Gold price targets
| # | date of call | who | the call | by when | what happened | came true? | source |
|---|---|---|---|---|---|---|---|
| 14 | Apr 2008 | Jim Sinclair, public $1 million wager | Gold at $1,650 | 14 Jan 2011 | Gold was near $1,360 to $1,420 in Jan 2011 and passed $1,650 in mid-2011 | Late (about 7 months) | https://ritholtz.com/2008/04/the-bet-gold1650-by-2011-the-wager-1m |
| 15 | Feb 2023 | Robert Kiyosaki, post on X | Gold $5,000 by 2025 | End 2025 | Year-end 2025 about $4,370 (World Bank valuation). Above $5,000 in early 2026, peak near $5,608 (ledger DCA-36) | Late (weeks) | https://news.bitcoin.com/robert-kiyosaki-predicts-bitcoin-hitting-500k-by-2025-and-gold-soaring-to-5k/ |
| 16 | Nov 2024 | Goldman Sachs research | Gold $3,000 by the end of 2025 | End 2025 | Passed $3,000 in March 2025 (the bank had briefly pushed its date to 2026 in January) | On time | https://www.kitco.com/news/article/2024-11-19/go-gold-says-goldman-sachs-prices-still-track-hit-3000-year-end-2025 |

### 3.4 Bitcoin price targets
| # | date of call | who | the call | by when | what happened | came true? | source |
|---|---|---|---|---|---|---|---|
| 17 | 23 Sep 2014 | Tim Draper, investor | $10,000 within three years | Sep 2017 | First above $10,000 on 29 Nov 2017 | Late (about 2 months) | https://feeds2.benzinga.com/markets/cryptocurrency/21/08/22739640/if-you-invested-1-000-when-tim-draper-predicted-bitcoin-is-going-to-10-000-heres-how-much- |
| 18 | 29 Nov 2017 | John McAfee | $500,000, later $1 million | End 2020 | About $29,000 | No | https://decrypt.co/16006/5-bitcoin-price-predictions-that-hilariously-failed |
| 19 | 24 Dec 2017 | Anthony Pompliano | $100,000 | End 2019 | About $7,200 | No | https://decrypt.co/16006/5-bitcoin-price-predictions-that-hilariously-failed |
| 20 | Apr 2018 | Tom Lee, Fundstrat | $25,000 | End 2018 | About $3,700 | No | https://www.bloomberg.com/news/articles/2018-05-18/crypto-bull-tom-lee-owns-up-after-bitcoin-prediction-goes-awry |
| 21 | Apr 2018 | Tim Draper | $250,000 | 2022 | About $16,500 at end 2022 | No | https://fortune.com/2018/04/13/tim-draper-bitcoin-price-prediction-tesla-skype-dfj/ |
| 22 | 2018 | Calvin Ayre (bearish call) | Bitcoin goes to zero | 2019 | Above $7,000 through 2019 | No | https://decrypt.co/16006/5-bitcoin-price-predictions-that-hilariously-failed |
| 23 | 18 Jun 2019 | Tom Lee | $40,000 | End 2019 | About $7,200 | No | https://decrypt.co/16006/5-bitcoin-price-predictions-that-hilariously-failed |
| 24 | Mid-2019 | Mike Novogratz, Galaxy | Back to the $20,000 high | End 2019 | About $7,200 | No | https://decrypt.co/16006/5-bitcoin-price-predictions-that-hilariously-failed |
| 25 | Jan 2021 | Mike Novogratz | $500,000 | 2024 (as graded by DL News) | 2024 high about $108,000 | No | https://www.dlnews.com/articles/markets/grades-for-bitcoin-forecasts-from-draper-novogratz-and-hayes/ |
| 26 | Jun 2021 | PlanB, analyst ("floor model", worst case) | $135,000 | Dec 2021 | About $46,000 at end 2021, the author said the model failed | No | https://www.benzinga.com/node/21639926 |
| 27 | Jul 2023 | Matrixport | $125,000 | End 2024 | About $93,000 | No | https://www.dlnews.com/articles/markets/grades-for-bitcoin-forecasts-from-draper-novogratz-and-hayes/ |
| 28 | Oct 2023 | Arthur Hayes | About $70,000 | End 2024 | About $93,000 | On time | https://www.dlnews.com/articles/markets/grades-for-bitcoin-forecasts-from-draper-novogratz-and-hayes/ |
| 29 | Late 2023 | Bitwise | Above $80,000 and a new high | 2024 | Both happened | On time | https://www.dlnews.com/articles/markets/grades-for-bitcoin-forecasts-from-draper-novogratz-and-hayes/ |
| 30 | Dec 2023 | VanEck | A new all-time high | Q4 2024 | Happened | On time | https://www.dlnews.com/articles/markets/grades-for-bitcoin-forecasts-from-draper-novogratz-and-hayes/ |
| 31 | Mar 2024 | Standard Chartered | $150,000 | End 2024 | About $93,000 | No | https://www.dlnews.com/articles/markets/grades-for-bitcoin-forecasts-from-draper-novogratz-and-hayes/ |
| 32 | Mar 2024 | Mike Novogratz | $100,000 | 2024 | Passed $100,000 in Dec 2024 | On time | https://www.dlnews.com/articles/markets/grades-for-bitcoin-forecasts-from-draper-novogratz-and-hayes/ |
| 33 | Feb 2023 | Robert Kiyosaki | $500,000 | End 2025 | 2025 high about $126,000 | No | https://news.bitcoin.com/robert-kiyosaki-predicts-bitcoin-hitting-500k-by-2025-and-gold-soaring-to-5k/ |
| 34 | Jan 2025 | Tom Lee | $250,000 (later $200,000, then above $100,000) | End 2025 | About $87,000 | No | https://www.dlnews.com/articles/markets/hayes-saylor-lee-bitcoin-2025/ |
| 35 | 29 Oct 2025 | Michael Saylor, Strategy | About $150,000 | End 2025 | About $87,000 | No | https://www.dlnews.com/articles/markets/hayes-saylor-lee-bitcoin-2025/ |

### 3.5 Counts
| group | calls | on time | late | no |
|---|---|---|---|---|
| Dollar collapse, hyperinflation, depression, reserve shift (1 to 10) | 10 | 0 | 0 | 10 |
| Return to gold or gold-backed money (11 to 13) | 3 | 0 | 0 | 3 |
| Gold price targets (14 to 16) | 3 | 1 | 2 | 0 |
| Bitcoin price targets (17 to 35) | 19 | 4 | 1 | 14 |
| All | 35 | 5 (14%) | 3 (9%) | 27 (77%) |

Patterns:
1. **Collapse calls: 0 of 13 on time.** Every dated call of dollar collapse, US hyperinflation, a depression from money printing, or a return to gold missed. Reader E's guess ("under 5%, so far none") holds in this sample.
2. **Direction right, size and timing wrong.** The dollar's reserve share did fall from 71% (1999) to 56% (2026), gold rose more than tenfold from 2001, and US inflation did pass 5% in 2021 to 2022. The slow erosion came. The collapse did not. Call 5 (Volcker) is the clearest case: the dollar fell 37% against major currencies, but in an orderly way, with no crisis.
3. **Bitcoin bulls overshoot.** All 13 missed bullish Bitcoin targets were too high. The 4 that came true were modest relative to the price at the time (about 2 times or less) and had one-year deadlines. Reader E guessed under 20% on time. This sample gives 4 of 18 bullish targets (22%).
4. **Late hits are common for gold and Bitcoin.** Three targets (calls 14, 15, 17) were met within weeks or months after the deadline. A rule that scores only "by the date" calls them misses, which is right for a forecast, but the direction was correct.
5. **Bearish Bitcoin calls also missed** (call 22). The genre fails in both directions when it gives a date.

## 4. What the history says for the Desk's odds (no new odds here)

1. **S4 regime, 22 for 2028.** The strict base rate per two-year window is 14% over 1971 to 2025 (11% to 18% across the judgment calls), 67% in 1971 to 1982, and 0 of 22 since 1983. A common smoothing for zero events (add one success and one failure) gives about 4% for the post-1983 period. The Desk's 22 sits above the full-period rate and far above the modern rate. History supports a number that high only if the next two years look more like the 1970s (no anchor, inflation above 5% for a year, controls, a dollar-defence package) than like 1983 to 2025. On today's measures (1.8) no S4 stress sign is firing.
2. **S4 episode, 30 for 2028.** The loose base rate is 43% over the whole period and 27% since 1983. The Desk's 30 is close to the modern loose rate.
3. **Episode to regime.** The Desk's pair (30 episode, 22 regime) implies that about 73% of episodes become the regime. History: 33% overall, 67% in 1971 to 1982, 0% since 1983. The Desk's ratio is a 1970s ratio. Either the Desk has a reason to expect 1970s conditions, or one of the two numbers is out of line with the other.
4. **S2, 15 for 2028.** S2 never passed in 28 windows under either reading. The reason is instructive: when gold's share was high (1974 to 1989), central banks were not buying, and when they bought heavily (2022 to 2025), gold's share was under 30% and the dollar's share fell less than 3 points in two years. 2025 is the closest the record has come. The rule makes the gap measurable (1.8): gold near $5,300 at end 2028 with buying above 500 tonnes and the dollar's share near 53%. History gives no base rate for that combination because it has not happened since COFER began.
5. **S3, 1 for 2028.** 0 of 28, and no G20 state has ever paid or borrowed in a physical unit. History does not argue against a small number, and it gives nothing to support a larger one.
6. **S1, 62 for 2028.** S1 won 24 of 28 windows strictly and 16 of 28 loosely. The Desk's 62 is below both historical rates. That is consistent with the Desk seeing more risk than history, which is what points 1 and 3 question.
7. **The 2008 and 2020 path.** Two of the six modern episodes ended with the dollar more central for funding, and none ended as a regime. The Desk's odds do not show this path. The Court could add a conditional line: "given a loose S4 episode in H0, the chance it is still strict S4 at the end of 2028".
8. **The genre the Desk reads.** Dated collapse calls from the money-commentary genre went 0 for 13, and Bitcoin targets 4 for 19. Several Desk sources come from that genre (PLAN 3, engine/SOURCES.md). The base rate argues for scoring each source's dated calls before giving them weight, as SOURCES.md already proposes.

## 5. Ledger
| id | claim | tier | status | source URL | source date | as-of date | falsifier |
|---|---|---|---|---|---|---|---|
| R26A-1 | COFER (revised series): dollar share of allocated reserves 56.33% in 2026 Q3, 56.82% in Q2, euro 20.60%, yuan 2.06%, total about $13.06 trillion | I0 | confirmed | https://data.imf.org/en/datasets/IMF.STA:COFER | 2026-12-18 | 2026-09-30 | IMF revises the Q3 release |
| R26A-2 | COFER revised Q4 dollar shares: 71.01 (1999), 69.74 (2000), 64.94 (2002), 62.60 (2007), 62.87 (2008), 62.19 (2009), 61.94 (2010), 64.15 (2015), 61.32 (2019), 59.53 (2020), 59.40 (2021), 58.95 (2022), 58.41 (2024), 56.53 (2025) | I0 | confirmed | https://data.imf.org/en/datasets/IMF.STA:COFER | 2026-12-18 | 2025-12-31 | IMF revises the series again |
| R26A-3 | The Q2 2026 dollar share is now 56.82%, not the 56.70% in R14B-29, after revision | I0 | confirmed | https://data.imf.org/en/datasets/IMF.STA:COFER | 2026-12-18 | 2026-06-30 | The IMF table shows 56.70% |
| R26A-4 | IMF tables: dollar share of identified reserves 76.1 (1973), 79.7 (1976), 79.4 (1977), 76.9 (1978), 73.7 (1979), 68.7 (1980), 71.1 (1981), 71.4 (1982) | I0 | confirmed | https://www.imf.org/external/pubs/ft/ar/archive/pdf/ar1983.pdf | 1983 | 1982-12-31 | Later IMF revisions differ by more than 2 points |
| R26A-5 | IMF table with ECUs separate: dollar share 55.3 (1985), 56.4 (1986), 55.1 (1987), 54.5 (1988), 51.1 (1989), 49.1 (1990), 50.7 (1991), 55.1 (1992), 56.7 (1993), 57.1 (1994) | I0 | confirmed | https://www.imf.org/external/pubs/ft/ar/archive/pdf/ar1995.pdf | 1995 | 1994-12-31 | Later IMF revisions differ |
| R26A-6 | With ECUs not separated, the IMF 1990 report shows the dollar at 70.1 (1984), 67.1 (1986), 60.2 (1989) | I0 | confirmed | https://www.imf.org/external/pubs/ft/ar/archive/pdf/ar1990.pdf | 1990 | 1989-12-31 | Scan misread (the PDF text is partly garbled) |
| R26A-7 | Gold share of world reserves at market value (World Bank, summed over countries): 35.8% (1972), 52.2% (1974), 58.0% (1980), 44.4% (1986), 29.3% (1990), 11.7% (2000), 9.1% (2008), 12.9% (2020), 18.0% (2024), 24.9% (2025) | I0 | computed | https://api.worldbank.org/v2/country/all/indicator/FI.RES.TOTL.CD | 2026-12-16 | 2025-12-31 | World aggregate published by the IMF differs by more than 3 points |
| R26A-8 | Core CPI was at or above 5% for 12 consecutive months or more in 1973 to 1974, 1975 to 1976, 1977 to 1978, 1979 to 1980, 1981 to 1982 and 2021 to 2022, and in no other two-year window 1971 to 2025 | I0 | computed | https://fred.stlouisfed.org/series/CPILFESL | 2026-12-23 | 2026-11-30 | BLS revision changes a run across 12 months |
| R26A-9 | Fed funds minus core CPI was at or below minus 3 for 12 months or more only in 2021 to 2022 (18 months), in the 1971 to 2025 windows | I0 | computed | https://fred.stlouisfed.org/series/FEDFUNDS | 2026-12-23 | 2025-12-31 | Recalculation with another inflation measure |
| R26A-10 | The Fed major-currency dollar index fell 26.7% inside 1985 to 1986 and 18.9% inside 2003 to 2004, and 37% from Feb 2002 to Mar 2008 | I0 | computed | https://fred.stlouisfed.org/series/TWEXMMTH | 2026-12-23 | 2008-03-31 | Fed index revision |
| R26A-11 | Fed swap lines peaked at $583 billion (17 Dec 2008), $538 billion (7 Jan 2009) and $449 billion (27 May 2020), and were near zero in 2026 | I0 | confirmed | https://fred.stlouisfed.org/series/SWPT | 2026-12-23 | 2026-12-16 | H.4.1 shows other peaks |
| R26A-12 | Fed Treasury holdings rose $1,148 billion in the 4 weeks from 18 Mar to 15 Apr 2020 | I0 | computed | https://fred.stlouisfed.org/series/TREAST | 2026-12-23 | 2020-04-15 | H.4.1 data differ |
| R26A-13 | Treasury paid some bills late in April and May 1979, blamed on a debt-limit delay and an equipment failure | I1 | confirmed | https://www.taxpolicycenter.org/taxvox/day-united-states-defaulted-treasury-bills | 2013 | 1979-05-10 | Treasury records show all bills paid on time |
| R26A-14 | The 30-year bond auction of 9 Nov 2023 cleared at 4.769%, about 5.3 bp above when-issued, bid-to-cover 2.24 | I1 | confirmed | https://www.treasurydirect.gov/instit/annceresult/press/preanre/2023/R_20231109_3.pdf | 2023-11-09 | 2023-11-09 | When-issued level at 1 pm differs |
| R26A-15 | A 30-year auction in Nov 2021 tailed by 5.2 bp | I1 | single | https://www.axios.com/2021/11/15/treasury-yield-auction-inflation-data | 2021-11-15 | 2021-11-10 | Auction record shows a smaller tail |
| R26A-16 | Fed custody holdings of marketable Treasuries for foreign official accounts fell 10.2% in the 52 weeks to 8 Jul 2026 | I0 | computed | https://fred.stlouisfed.org/series/WMTSECL1 | 2026-12-23 | 2026-07-08 | H.4.1 revision |
| R26A-17 | Foreign holdings of Treasuries rose from $2.80 trillion (Q3 2008) to $4.44 trillion (Q4 2010) and from $6.95 trillion (Q1 2020) to $7.74 trillion (Q4 2021) | I0 | confirmed | https://fred.stlouisfed.org/series/FDHBFIN | 2026-12-23 | 2021-12-31 | Revised Financial Accounts |
| R26A-18 | The broad dollar index rose 23% from 15 Jul 2008 to 3 Mar 2009 and 9% from 4 Feb to 23 Mar 2020 | I0 | computed | https://fred.stlouisfed.org/series/DTWEXBGS | 2026-12-23 | 2020-03-23 | Fed index revision |
| R26A-19 | Central banks bought 863.3 t of gold in 2025 and 1,092.4 t in 2024 (WGC estimate with unreported buying), against 328 t and 345 t reported | I0 | confirmed | https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025/central-banks | 2026-01-29 | 2025-12-31 | WGC revision |
| R26A-20 | BIS Triennial 2025: dollar on one side of 89.2% of FX trades, up from 88.4% in 2022 | I0 | confirmed | https://www.bis.org/press/p250930.htm | 2025-09-30 | 2025-04-30 | BIS revision |
| R26A-21 | Nixon closed the gold window and froze wages and prices on 15 Aug 1971 | I0 | confirmed | https://www.federalreservehistory.org/essays/gold-convertibility-ends | 2013 | 1971-08-15 | n/a (historical) |
| R26A-22 | The Smithsonian Agreement of Dec 1971 set new rates around a devalued dollar | I0 | confirmed | https://www.federalreservehistory.org/essays/smithsonian-agreement | 2013 | 1971-12-18 | n/a (historical) |
| R26A-23 | The Nov 1978 dollar rescue included foreign-currency Treasury borrowing and was reviewed by the Joint Economic Committee in Dec 1978 | I1 | confirmed | https://fraser.stlouisfed.org/title/dollar-rescue-operations-domestic-implications-6059 | 1978-12-14 | 1978-11-01 | JEC record shows no foreign-currency borrowing |
| R26A-24 | The Fed switched to reserve targeting on 6 Oct 1979 | I0 | confirmed | https://www.federalreservehistory.org/essays/anti-inflation-measures | 2013 | 1979-10-06 | n/a (historical) |
| R26A-25 | Mandatory credit controls ran from Mar to Jul 1980 under the Credit Control Act | I1 | confirmed | https://www.richmondfed.org/-/media/richmondfedorg/publications/research/economic_review/1990/pdf/er760603.pdf | 1990 | 1980-07-03 | n/a (historical) |
| R26A-26 | The G5 Plaza statement of 22 Sep 1985 and the Louvre accord of 22 Feb 1987 set dollar exchange-rate aims | I0 | confirmed | http://www.g7.utoronto.ca/finance/fm850922.htm | 1985-09-22 | 1987-02-22 | n/a (historical) |
| R26A-27 | Applying the rule, 1971 to 2025 gives strict S1 24, S4 4, S2 0, S3 0 of 28 windows, and loose S1 16, S4 12 | I0 | computed | round26/lanes/R26A-rule.md section 2 | 2026-12-23 | 2025-12-31 | A second judge using the same rule gets a different count |
| R26A-28 | All strict S4 windows fall in 1971 to 1980. Since 1983, 0 of 22 strict and 6 of 22 loose | I0 | computed | round26/lanes/R26A-rule.md section 2 | 2026-12-23 | 2025-12-31 | Same as R26A-27 |
| R26A-29 | Of 13 dated public calls of dollar collapse, US hyperinflation, depression or a return to gold found for 1979 to 2024, none came true on time | I1 | computed | round26/lanes/R26A-rule.md section 3 | 2026-12-23 | 2026-12-23 | A dated collapse call in the table is shown to have been met |
| R26A-30 | Of 19 dated Bitcoin price targets found, 4 were met on time, 1 late and 14 missed, and all 13 missed bullish targets overshot | I1 | computed | https://www.dlnews.com/articles/markets/grades-for-bitcoin-forecasts-from-draper-novogratz-and-hayes/ | 2024-12-25 | 2025-12-31 | Year-end prices differ enough to change a grade |
| R26A-31 | Chinn and Frankel (2008) wrote the euro may pass the dollar as leading reserve currency around 2015 | I0 | confirmed | https://www.nber.org/papers/w13909 | 2008-04 | 2015-12-31 | The paper gives another year (one draft says 2025) |
| R26A-32 | Goldman Sachs forecast gold at $3,000 by end 2025 (Nov 2024), and gold passed $3,000 in Mar 2025 | I1 | confirmed | https://www.ig.com/en/news-and-trade-ideas/gold-price-forecast--analysis-as-prices-break-through--3-000-bar-250314 | 2025-03-14 | 2025-03-14 | LBMA data show no close above $3,000 in Mar 2025 |
| R26A-33 | The US Treasury's $20 billion swap line with Argentina (Oct 2025) and the five-line limit on Fed standing swaps meet the club tag's C1 and C3 | I1 | inference | https://www.federalreserve.gov/monetarypolicy/bst_liquidityswaps.htm | 2026-11-13 | 2026-12-23 | The Fed adds standing lines, or the ESF line had no conditions |
| R26A-34 | Year-end 2025 gold price about $4,370, derived from US gold value ($1,142 billion) over 261.5 million ounces | I0 | computed | https://api.worldbank.org/v2/country/USA/indicator/FI.RES.TOTL.CD | 2026-12-16 | 2025-12-31 | LBMA year-end price differs by more than $50 |

## 6. Blocked
- IMF Annual Reports 1998, 1999 and 2000: the archive returned HTML or empty files, so 1995 to 1998 dollar shares were not read.
- BIS Triennial statistical releases 2019 and 2022 (PDF): returned HTML. Pre-2001 turnover shares were not checked.
- Frankel's Harvard papers on the dollar's reserve history: HTTP 403.
- News pages that refuse automated reads (403): Bloomberg, Axios, ThinkAdvisor, Columbia Journalism Review, FXStreet, Ritholtz, Benzinga, Tax Policy Center, ISPI. Their content was taken from search summaries and is marked I1 where used.
- IMF COFER web page (403) while the IMF data API worked. The data came from the API.
- FRED's LBMA gold price series is no longer served, so gold prices were derived from World Bank valuations.
- The World Bank world aggregate for reserves is empty, so country values were summed (coverage 106 countries in 1970, 175 in 2008, 138 in 2025).

## 7. Not verified
- Dollar reserve shares for 1971, 1972, 1974, 1975 and 1995 to 1998 (the IMF tables found start in 1973 and the late-1990s tables were blocked). Window labels for those years do not depend on the exact value.
- BIS dollar turnover shares before 2001 (memory: about 90% in 1989, 82% in 1992, 83% in 1995, 87% in 1998). Every survey since 2001 is above 80% (BIS).
- Central bank gold buying by year for 2010 to 2023 (memory: net buyers from 2010, about 1,080 t in 2022 and 1,040 t in 2023) and the claim that official holdings were flat or falling in the 1970s and 1980s. S2 labels do not change, because S2-1 or S2-3 fails in those windows.
- Tonnes of gold held by countries at end 2025 (memory, about 33,000 t excluding the IMF and ECB). This sets the $5,300 line in 1.8.
- The end of US wage and price controls in April 1974 (memory).
- Whether any state-to-state gold settlement of $1 billion or more happened (the Turkey and Iran "gas for gold" trade of 2012 was not counted because it went through companies and a state bank, and its size was not checked).
- Auction tails of 5 basis points or more before about 2008, and any in 2024 to 2026 beyond those listed.
- TIC foreign official holdings, 12-month change through 2026 (only the Fed custody series was computed).
- Exact Bitcoin year-end prices (taken from the graded articles and memory: about $3,700 in 2018, $7,200 in 2019, $29,000 in 2020, $46,000 in 2021, $16,500 in 2022, $93,000 in 2024, $87,000 in 2025).
- The date gold first passed $1,650 in 2011 and $5,000 in 2026.
- The Volcker "75 percent" remark is from 2003 reporting, with no stated window. The "five years" scoring window is this lane's choice.
- The Novogratz January 2021 deadline (taken from the DL News grading).
- The Russia reserve freeze size (the club tag uses a $50 billion line, which the 2022 freeze passes by memory, about $300 billion).
