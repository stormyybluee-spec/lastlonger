# DEBATE_R20: the Court's rulings on the Round 20 Desk update

Written 2026-12-01. Inputs: r20_data.json (draft), DESK_EDITS.md, prereg.json, VERIFY_R20.md (VF ids), REDTEAM_R20.md (RT ids), the three lanes and round5/prereg.json. No web search. No new facts: every figure below comes from a lane, from the Verifier's re-fetched items (VERIFY section 3) or from the red team's sources with a URL. General education, not financial advice.

## 1. Summary

Rulings: 152 points ruled. Accept 125, accept in part 23, reject 4. Every VF row (VF-01 to VF-94), the Verifier's sections 4 to 6, and every RT point (RT-01 to RT-14 with sub-points, the non-blocking notes, the six voices, the flattery check and the clarity notes) is in the docket.

Output: 92 edits to r20_data.json (E01 to E92), 5 new blocks (N1 to N5: one new item R20-19, three hero rows, one prediction row), 2 removals (two hero rows replaced by new ones). Front page: 30 edits in DESK_EDITS_FINAL.md (D01 to D30). New predictions: 20 in prereg_final.json (P20-01 to P20-20).

The five biggest changes:
1. The scorecard is honest now. "Beat the market" is removed from the title, the lead and the Fed intro. The update reports both scores: 0.117 as scored, and 0.138 if the two disputed rules (headline PCE at exactly 3.6%, and which buybacks count as long-end) are scored against the desk. It says plainly that the desk's lead over markets (0.095 against 0.115 on 12 items) comes from one thin French market. Without it, the market scored 0.051 and the desk 0.059 on the other 11. Twelve items on five events cannot show skill against markets.
2. Gold uses only a confirmed price. The unconfirmed $3,556.82 on 24 November is removed everywhere. The update uses the Verifier's price, about $3,773 on 18 November (Reuters, as reported), so the fall is about 9% from an implied start, marked approximate. US gold at market is about $990B on that price. D15 no longer prints a $25T gold stock.
3. The Fed section gives both sides. The case for a December hike (strong Q3, October CPI up 0.4% and core 0.3% in the month, core PCE up from 3.1% to 3.3%, reported market odds of 92% to 94%) and the case against (the minutes describe a meeting held before oil fell, expected inflation fell 0.25 points, the 2-year yield fell, real rates already restrain borrowing). The answer changes from "Yes" to "Probably, but it is not certain".
4. Missing facts are added from sourced red team evidence: the 3 November midterm result (Democrats won both houses, as reported by NPR) and the debt limit of $41.1T against total debt of $40.79T (Congressional Research Service). The NVIDIA leadership change is stated once, in neutral words, in the AI item, from the company's SEC filing and results release.
5. No month is read as a trend. Oil fell about a sixth in one week, then held between about $92 and $96. Stablecoins are on the Verifier's named DefiLlama series ($281.34B on 26 November, down about 6% from $300.16B on 21 October). The energy item now says what would count against the Desk's answer, and weighs central bank gold buying as evidence against it. The yen "came close to" 160 (159.93). Results due from 27 November to 1 December (S&P on France, OPEC+, Japan's intervention figure and nine Round 5 items) are marked pending.

Scenario odds: kept at 62/15/1/22 for 2028. Reason: the oil and France legs of the likeliest S4 path eased, which argues for a small cut to S4. But the debt limit is close, interest takes a rising share of receipts, AI debt is a new route to stress, and one month is not a trend. The case for a change is weak both ways, so the odds stay, and the update says why. The core answer and its confidence of 65 also stay, with the evidence against it now stated.

## 2. Docket

| point id | where | ruling | reason |
|---|---|---|---|
| VF-01, VF-04, VF-06, VF-08, VF-12, VF-13, VF-14, VF-15, VF-16, VF-19, VF-20, VF-22, VF-24, VF-25, VF-27, VF-29, VF-30, VF-32, VF-38, VF-43, VF-49, VF-53, VF-59, VF-63, VF-67, VF-68, VF-73, VF-77, VF-78, VF-79, VF-80, VF-85, VF-91, VF-93 | many items and hero rows | accept | Match. Kept as written. |
| VF-07, VF-09, VF-17, VF-28, VF-34, VF-41, VF-45, VF-47, VF-60, VF-61, VF-62, VF-64, VF-74, VF-75, VF-76 | R20-2, R20-4, R20-6, R20-7, R20-8, R20-10, R20-14, R20-15, R20-17 | accept | Secondary but already hedged. Hedge kept, small wording only (for example 'found by the Desk', 'derived'). |
| VF-02 | R20-13 | accept | NVIDIA guide now says plus or minus 3%. |
| VF-03 | R20-13 | accept | Leadership change printed once, in neutral words, from the 8-K and the release. No reasons, no praise or criticism. |
| VF-05 | lead, R20-2 | accept | Minutes are conditional on the baseline. Wording now says so. |
| VF-10, VF-11 | R20-3, lead | accept in part | 25 November values (4.85%, real 2.73%) added in R20-3. 24 November stays the reference date elsewhere so the yield, real yield and breakeven stay one set. |
| VF-18 | R20-4 | accept | Letter now 'reported on 17 November'. |
| VF-21 | R20-5 | accept | Bill wording follows the refunding text: seasonal rise in January, short bills trimmed in December. |
| VF-23 | R20-5, R20-1 | accept | Hedge dropped on a primary release. The $24B higher underlying figure is added. |
| VF-26 | R20-6 | accept | Note added that the low September row carries the 12-month sum. |
| VF-31 | R20-7 | accept | 'Custody centres' reworded. These are country totals, not official holdings. |
| VF-33 | R20-7, R20-15, hero, overtaken, D10, D25 | accept | Stablecoins now on the Verifier's named DefiLlama series: $281.34B on 26 Nov against $300.16B on 21 Oct. |
| VF-35 | R20-7 | accept | 'By law will hold short bills' becomes 'may hold short bills and other liquid assets'. |
| VF-36 | R20-8, lead, hero, D12 | accept | $3,556.82 removed. Only the Verifier's confirmed price is used: about $3,773 on 18 Nov (Reuters, as reported). |
| VF-37 | R20-8, lead, intro | accept in part | Fall restated from the confirmed price (about 9%) and marked approximate, because the start price is implied. |
| VF-39 | R20-8 | accept | WGC wording: strongest since Q4 2024. |
| VF-40, VF-89 | R20-8, overtaken, D12 | accept in part | US gold value recomputed at the confirmed 18 Nov price, about $990B. |
| VF-42 | lead, R20-9, intro, D27 | accept | Yen 'came close to 160', 159.93 at the noon rate. |
| VF-44 | R20-9, D22 | accept | BoJ date marked 'scheduled'. |
| VF-46 | R20-10 | accept | Count of seven rare earths dropped. |
| VF-48 | R20-10 | accept | 'Near a four-year high' dropped. |
| VF-50 | R20-12, lead | accept in part | Lane-verified 9 and 16 Nov settles kept with named sources. Verifier's $95.84 on 13 Nov added to show the path was not smooth. |
| VF-51 | R20-12, lead, R20-14 | accept in part | 'About 20%' dropped. Fall stated as about a sixth in one week, which the dated prices support. |
| VF-52 | R20-12, lead | accept | IEA 1.7 mb/d dropped. Now 'return to surplus by the end of 2026'. |
| VF-54 | R20-12, D17 | accept | Kept. The 29 Nov meeting result is marked pending. |
| VF-55 | R20-13 | accept | Meta figure dated to its 21 Oct report. |
| VF-56 | R20-13 | accept | Oracle coupons confirmed by the red team with maturities. Reworded. |
| VF-57 | R20-13 | accept | Blog named (FourWeekMBA summary of a Goldman count). |
| VF-58 | R20-13 | accept | 'One bank' named as UBS, from the lane's verified Reuters row. |
| VF-65 | R20-15 | accept | May peak comparison dropped, as it is on another series. |
| VF-66 | R20-16, intro, tables, D18 | accept | 458 against, none for, 2 abstentions. |
| VF-69 | R20-16 | accept | Moody's now 'as reported'. |
| VF-70 | R20-16 | accept | Hedge kept. Fitch's A+ added from RF-11. |
| VF-71 | R20-16, D16 | accept | S&P review is past and the result is not seen. Marked pending. |
| VF-72 | R20-16 | accept | Both yields named as Trading Economics quotes. |
| VF-81, VF-87 | D11, overtaken | accept in part | D11 rewritten: the 2.8% stays with its October date and the Fed index is added as a separate dated line. |
| VF-82 | R20-18 | accept | Budget figures from a pre-budget paper dropped. Open item. |
| VF-83 | lead, R20-1, scores | accept in part | Scores confirmed, but the strict score and the one-item caveat are added (RT-01, RT-02). |
| VF-84 | scores | accept | 'Moody's held, S&P took no action'. |
| VF-86 | R20-1, scores | accept | Scope of China's extension flagged as unconfirmed. |
| VF-88 | D15 | accept | No $25T. $29.6T kept and dated to October, 'less after the November fall'. |
| VF-90 | D16, D17, R20-19 | accept | Past calendar rows marked 'result pending'. |
| VF-92 | DESK_EDITS | accept in part | D-edits applied except D10, D11, D12, D15 and others as rewritten. |
| VF-94 | hero | accept | Handled in VF-36, VF-50, VF-72. |
| VF4 (Brier, P5-61) | R20-1 | accept | Brier values confirmed. P5-61 noted as a likely miss, to be scored from Fitch's own release. |
| VF4 (P5-59, P5-60, due events) | R20-19 | accept | S&P items pending, not scored. |
| VF5 P20-01, P20-02, P20-04, P20-08, P20-12, P20-19 | prereg | accept | No problem found. Unchanged (P20-19 gets a date note from RT-13). |
| VF5 P20-03 | prereg | accept | Rule says the 7 is for any one of the three. |
| VF5 P20-05, P20-06 | prereg | accept | Rule says revisions to September do not change the base. |
| VF5 P20-07 | prereg, R20-19 | accept | Wording kept. Marked pending. |
| VF5 P20-09 | prereg | accept | Market is rates pricing from 12 Nov. Kept out of any desk against market score. |
| VF5 P20-10 | prereg, R20-19 | accept | Baseline defined (with RT-14b). Clarified before any result was seen. Marked pending. |
| VF5 P20-11 | prereg | accept | Rule says a rejected first part counts as No. |
| VF5 P20-13 | prereg | accept | Rule now uses the same market quotes as the 148bp start. AFT and Bundesbank are the backup. |
| VF5 P20-14 | prereg | accept | 'Conditional C11' removed. |
| VF5 P20-15 | prereg | accept | Original MOFCOM text must be read. |
| VF5 P20-16 | prereg | accept | White House or committee statement and counsel letters named. Press is backup. |
| VF5 P20-17 | prereg | accept | Who rules is named. |
| VF5 P20-18 | prereg | accept | The two rules that count are named. |
| VF6 (items 1 to 11) | R20-5, R20-7, R20-8, R20-9, R20-10, R20-12, R20-16 | accept | Each thin hedge fixed in the rows above. T1 rows from R20B stay printed. |
| RT-01 | lead, intro, R20-1, scores | accept in part | Fixes 1, 2 and 4 taken. Fix 3 rephrased. Market timing noted from the Round 5 file. |
| RT-02 | lead, R20-1, scores | accept | Both scores reported: 0.117 and strict 0.138. Two rows marked disputed. |
| RT-03 | R20-6, intro, lead, hero, D06 | accept | Debt limit of $41.1T added with the CRS source. Date of binding hedged. |
| RT-04 | lead, R20-13 | accept | Midterm result added in neutral words, as reported by NPR. |
| RT-05 | R20-2, lead | accept | Case for and against a December hike. October CPI from BLS, core PCE from 3.1%. |
| RT-06 | lead, R20-14 | accept in part | Fixes taken. Correction: Q3 gold buying came before the November fall. Added what would count against the answer. |
| RT-07a, RT-07b, RT-07c | D28, D19, lead | accept | Front page and update made consistent. |
| RT-07d | D11 | accept in part | See VF-81. Old figure kept with its date. |
| RT-07e | hero, D30 | accept in part | Odds kept after review, with the reason. Front page note added. |
| RT-07f | D10 | accept in part | 'Shrinking' replaced, but with the Verifier's figures and 'one month is not a trend'. |
| RT-08 (fixes 1 to 6) | lead, R20-12, R20-13, R20-14, energy title | accept | Fall stated as about a sixth in one week, then flat. 'First strain' and 'a fifth' removed. |
| RT-08 (one shock reading) | R20-14 | accept in part | Added only as a possibility, not as the Desk's finding. |
| RT-09 (cause) | R20-8 | accept | Cause rewritten: hike pricing and a stronger dollar, real yield ended near its start, start price approximate. |
| RT-09 (forced selling) | R20-8 | reject | Not printed. The cited headline shows a 3% fall on 12 Nov, not forced selling. |
| RT-10 | R20-9 | accept | Summer intervention disclosure added, as reported. |
| RT-11 | R20-16, overtaken, P20-13 | accept in part | Fix 1 reworded without 'probably'. Fix 2 taken. Fix 3 done by changing the rule. |
| RT-12 (fixes 1 and 2) | R20-13 | accept | Oracle deal described by maturity, with the share sale. Date given as 'early November', as sources differ on the day. Judgement on one firm removed. |
| RT-12 (fix 3) | R20-13 | reject | Not dropped. The lane's verified Reuters row names UBS, so the bank is named instead. |
| RT-13 (fixes 1 to 3) | R20-18, P20-19 | accept in part | Fixes 1 and 2 taken (2 softened to 'can'). Fix 3 as a date note, the 31 January void rule kept. |
| RT-13 (analyst hike view) | P20-19 | reject | Not added. No source gives the analyst view itself. |
| RT-14a | prereg | accept in part | Noted for the next round. No new market prices added. |
| RT-14b, RT-14c, RT-14d, RT-14e | prereg, R20-19 | accept | OPEC rule fixed, C11 removed, Japan and S&P marked pending. |
| RT-14f | prereg | accept in part | IEA item added (P20-20). It tests oil supply, not power. A power test is an open item. |
| RT-NB1, RT-NB2 | R20-7, R20-8 | accept | 'May hold' and WGC wording. |
| RT-NB3 | hero | accept in part | Brent stays dated 20 Nov, because no 26 Nov settle was sourced. |
| RT-V (six voices) | many | accept | Each voice is covered by RT-03 to RT-13. |
| RT-F1 (flattery) | lead, R20-1, R20-13, R20-14 | accept | Each flattering line rewritten. |
| RT-F2 (D10, odds) | D10, hero | accept | D10 and the odds wording fixed. |
| RT-F2 (oil coin line, 'one new risk') | R20-14 | reject | Both lines are fair and stay. They state real limits of the answer. |
| RT-C (clarity) | lead, R20-1, R20-3, R20-4, R20-7 | accept in part | bp, Brier and tripwire explained. 'For the court' and 'lane' removed. Other terms kept with a short gloss. |

## 3. Edits to r20_data.json

Apply in order. Each old text sits inside one JSON string value and was checked with python3 -I to occur exactly once in r20_data.json (raw file and decoded strings), and to still apply when all edits run in order. New text uses no em-dashes, en-dashes or semi-colons. Then add the new blocks N1 to N5 and make the removals in section 4.

**E01** | RT-01, RT-F1
- old: `A hawkish Fed, cheaper oil and a first scorecard that beat the market`
- new: `A hawkish Fed, cheaper oil and a first scorecard`

**E02** | VF-05, RT-05, RT-C
- old: `Between 23 October and 26 November the Fed held its rate at 3.75% to 4.00% on 28 October, but two of the twelve voters wanted a hike. The minutes of 18 November say almost all participants expect more tightening, and prediction markets put a 25bp hike on 9 December at 92% to 94%, as reported on 25 November. Growth was strong (Q3 real GDP 4.3% at an annual rate on the second estimate) and core PCE inflation rose to 3.3% on a year in October. The 10-year Treasury yield fell from 5.13% to 4.91% (24 November), but the fall was in expected inflation. The real 10-year yield stayed near 2.8%, still above real growth of 2.3%.`
- new: `Between 23 October and 26 November the Fed held its rate at 3.75% to 4.00% on 28 October, but two of the twelve voters wanted a hike. The minutes, released on 18 November, say almost all participants judged further hikes likely to be needed if the economy moves as they expect. That meeting came before oil fell. Prediction markets put a 25bp hike on 9 December at 92% to 94%, as reported on 25 November (bp means basis points, and 100bp is one percentage point). Growth was strong (Q3 real GDP 4.3% at an annual rate on the second estimate) and core PCE inflation rose from 3.1% in September to 3.3% on a year in October. The 10-year Treasury yield fell from 5.13% to 4.91% (24 November), and the fall was in expected inflation. The real 10-year yield ended near where it started, at 2.79%, still above real growth of 2.3%.`

**E03** | VF-36, VF-37, VF-42, VF-50, VF-51, VF-52, RT-03, RT-04, RT-08
- old: `The energy shock eased. Brent oil fell about 20% in November to about $92 a barrel, as reported, and the International Energy Agency now sees a supply surplus this quarter. Gold fell about 14% to $3,557 an ounce on 24 November, yet central banks bought 321 tonnes in the third quarter, up 42% on a year. The Treasury kept its auction sizes, leaned on bills and kept buying back old bonds. Foreign official holders kept selling Treasuries, down $335B since February, while private buyers in financial centres took up the supply. Japan let the yen touch 160 and relied on warnings, with November's intervention figure still to come. China and the US rolled their export-control truce to 10 January 2027.`
- new: `The energy shock eased, at least for now. Brent oil fell from about $110 on 2 November to about $92 by 9 November, a fall of about a sixth, and then moved between about $92 and $96, as reported. The International Energy Agency expects the oil market to return to surplus by the end of 2026. Gold fell to about $3,773 an ounce on 18 November, as reported, roughly 9% below its October level. Yet central banks bought 321 tonnes in the third quarter, up 42% on a year. The Treasury kept its auction sizes, leaned on bills and kept buying back old bonds. Total US debt reached $40.79T on 24 November, about $0.3T below its legal limit of $41.1T. Foreign official holders kept selling Treasuries, down $335B since February, while private buyers in financial centres took up the supply. The yen came close to 160 (159.93 at the New York noon rate), and Japan relied on warnings. China and the US rolled their export-control truce to 10 January 2027. In the 3 November midterm elections, Democrats won control of both houses of Congress, as reported by NPR. From January, Congress and the White House are led by different parties.`

**E04** | RT-06, RT-07c, RT-08, RT-F1
- old: `For the core question, 'Will energy replace money?', the answer stands. Energy is not becoming money you spend, but it is becoming the collateral behind new dollar credit. The month made both halves clearer. Oil lost a fifth of its price in weeks, a reminder that energy is a poor store of value. At the same time, borrowing for AI and data centres kept growing. By one estimate, big cloud firms have sold about $296B of bonds in 2026, and the Fed's own minutes now name opaque AI financing as a risk. The first strain showed on 5 to 6 November, when the Nasdaq 100 fell about 5.9%, as reported.`
- new: `For the core question, 'Will energy replace money?', the answer stands. Energy is not becoming money you spend. It is becoming the real limit on what money can buy, and the collateral behind new dollar credit. One month cannot show a trend, but it tested both halves. Oil lost about a sixth of its price in one week, a reminder that energy is a poor store of value. Borrowing for AI and data centres kept growing. By one estimate, big cloud firms have sold about $296B of bonds in 2026, and the Fed's own minutes name opaque AI financing as a risk. Tech shares fell sharply on 5 and 6 November, as reported, but two days do not make a trend. The month also gave evidence against the answer. Core inflation rose while oil fell, and central banks kept buying gold, so gold still does its old job for them.`

**E05** | RT-01, RT-02, RT-07e, RT-C, VF-83
- old: `The desk's first scorecard is in. On the 37 predictions that fell due, the desk's Brier score is 0.117 (0 is perfect, and always saying 50% scores 0.25). On the 12 with a market price, the desk scored 0.095 against the market's 0.115. The biggest misses were on political timetables and on the strength of gold buying. The scenario odds stay at 62/15/1/22 for 2028 until the court reviews them. This page is general education, not financial advice.`
- new: `The desk's first scorecard is in. A Brier score shows how close the desk's odds were to what happened. Lower is better: 0 is perfect, and always saying 50% scores 0.25. On the 37 predictions that fell due, the desk scored 0.117. Two of the 37 depend on how a rule is read, and the desk scored both in its own favour. Scored against itself on both, it gets 0.138. On the 12 questions that also had a market price, the desk scored 0.095 and the market 0.115. But one thin market on a French downgrade decides that result. Without it, the market did slightly better on the other 11 (0.051 against the desk's 0.059). Twelve items on five events cannot show that the desk beats markets. The biggest misses were on political timetables and on the strength of gold buying. Some results due from 27 November to 1 December are still pending. After review, the scenario odds stay at 62/15/1/22 for 2028, because one month is not a trend. This page is general education, not financial advice.`

**E06** | RT-01, RT-05
- old: `The desk's first 37 scored predictions beat the market where one existed. The Fed held in October with two votes for a hike and signalled a December move. Expected inflation fell, but real yields stayed near 2.8%, and there is still no sign of yield caps.`
- new: `The desk's first 37 scored predictions did well overall, but too few had a market price to say it beats markets. The Fed held in October with two votes for a hike, and its minutes point to a December move if the economy moves as expected. Expected inflation fell, but real yields stayed near 2.8%, and there is still no sign of yield caps.`

**E07** | VF-10, VF-11
- old: `A first scorecard, a Fed that is still hiking, and real rates that did not fall`
- new: `A first scorecard, a Fed that is still hiking, and real rates that stayed high`

**E08** | RT-01, RT-02, VF-83, RT-C
- old: `All 37 predictions due by 18 November have resolved, each against its own rule. The desk's Brier score is 0.117 on all 37. A Brier score is the average squared gap between the forecast and what happened, so 0 is perfect and always saying 50% scores 0.25. On the 12 events that also had a market price, the desk scored 0.095 and the market 0.115. Most of the market's gap came from one item. A thin Polymarket market priced a French downgrade by 31 October at 90.5%, and none came.`
- new: `All 37 predictions due by 18 November have resolved, each against its own rule. A Brier score is the average squared gap between the forecast and what happened. Lower is better: 0 is perfect, and always saying 50% scores 0.25. The desk's Brier score is 0.117 on all 37. Two items depend on how a rule is read (see below), and the desk scored both in its own favour. Scored against itself on both, it gets 0.138. On the 12 items that also had a market price, the desk scored 0.095 and the market 0.115. That whole lead comes from one item. A thin Polymarket market ($10.2k traded) priced a French downgrade by 31 October at 90.5%, and none came. The desk said 70%, so it was also wrong, only less wrong. Without that item, the market scored 0.051 and the desk 0.059 on the other 11. The 12 items cover only five events, so this sample cannot show that the desk beats markets. The Round 5 record dates only some market prices (23 October), and the French price came from an earlier round, so the timing of desk and market odds does not always match.`

**E09** | RT-F1
- old: `and US housing starts and completions in October stayed below the desk's thresholds.`
- new: `and US housing starts and completions in October stayed below the desk's thresholds. On these items the desk mostly matched the market where one existed, which is not an edge.`

**E10** | RT-02, VF-23, VF-86, RT-F1
- old: `The misses came where the desk leaned on political process or underrated a trend. It gave 75 to the Cook hearing going ahead on 5 November, but it was moved to 14 December. It gave 25 to central bank gold buying beating the second quarter's 289 tonnes, and the third quarter reached 321 tonnes. It gave 60 to a higher Treasury borrowing estimate, which came in $10B lower, and 40 to Treasury softening its auction guidance, which it did. Two scores depend on how a rule is read: headline PCE inflation at exactly 3.6%, and which buybacks count as long-end. The full table is below.`
- new: `The misses came where the desk leaned on political process or underrated a trend. It gave 75 to the Cook hearing going ahead on 5 November, but it was moved to 14 December. It gave 25 to central bank gold buying beating the second quarter's 289 tonnes, and the third quarter reached 321 tonnes. The gold misses matter for the Desk's own answer, because gold's old job is the one it says energy is taking. It gave 60 to a higher Treasury borrowing estimate. The headline came in $10B lower, though Treasury says it would be $24B higher without the effect of a higher starting cash balance. It gave 40 to Treasury softening its auction guidance, which it did. Two scores depend on how a rule is read: headline PCE inflation at exactly 3.6% (the rule said between 3.0% and 3.6%), and which buybacks count as long-end. Future rules will say whether a value on the edge counts. China's extension (scored Yes) rests on press reports, because the MOFCOM text was not read. Fitch moved France's outlook to negative on 30 October, as reported, which meets the rule of Round 5's P5-61 (desk 7, due at the end of 2026). It will be scored next round from Fitch's own release. The full table is below.`

**E11** | RT-F1
- old: `So far the record supports its reading of scheduled data more than its reading of political timetables.`
- new: `So far the desk mostly matched markets on scheduled data and missed more on political timetables and on gold.`

**E12** | RT-05, VF-05
- old: `Yes, by the Fed's own account. On 28 October the FOMC held the federal funds target range at 3.75% to 4.00% by 10 votes to 2. Governor Lisa D. Cook and Cleveland Fed President Beth M. Hammack dissented, both preferring a 25bp hike. The minutes, released on 18 November, say almost all participants judged further hikes likely to be appropriate if the economy moves as expected. A couple said a move larger than 25bp could be considered in December if inflation data disappoint.`
- new: `Probably, but it is not certain. On 28 October the FOMC held the federal funds target range at 3.75% to 4.00% by 10 votes to 2. Governor Lisa D. Cook and Cleveland Fed President Beth M. Hammack dissented, both preferring a 25bp hike. The minutes, released on 18 November, say almost all participants judged further hikes likely to be appropriate if the economy moves as they expect. A couple said a move larger than 25bp could be considered in December if inflation data disappoint.`

**E13** | RT-05, VF-07
- old: `The data since then support that path. Q3 real GDP grew at a 4.3% annual rate on the second estimate (BEA, 25 November), up from 3.4% on the advance estimate. PCE prices rose 3.8% on a year in October, and 3.3% without food and energy (core). Unemployment fell to 4.1% in October, with payrolls up 165k. Prediction markets priced a 25bp hike on 9 December at 94% (Polymarket) and 92% (Kalshi), as reported on 25 November. November CPI comes out on 10 December, the day after the decision.`
- new: `The case for a hike. Q3 real GDP grew at a 4.3% annual rate on the second estimate (BEA, 25 November), up from 3.4% on the advance estimate. October consumer prices rose 0.4% in the month, and 0.3% without food and energy (BLS, 10 November). The BLS could not publish a yearly rate for October, because prices for October 2025 were never collected during the 2025 funding gap, so yearly figures for October are less solid than usual. PCE prices rose 3.8% on a year in October. Core PCE inflation, without food and energy, rose from 3.1% in September to 3.3%. Unemployment fell to 4.1% in October, with payrolls up 165k. Prediction markets priced a 25bp hike on 9 December at 94% (Polymarket) and 92% (Kalshi), as reported on 25 November. The case against a hike. The minutes describe a meeting held on 28 October, before Brent oil fell about 16% in the week to 6 November. Expected inflation, measured by the 10-year breakeven, fell 0.25 points in the window. The 2-year yield fell from 4.81% to 4.63%, which suggests markets expect few hikes after December. Real rates near 2.8% already slow borrowing, and the minutes name AI financing as a risk. November CPI comes out on 10 December, the day after the decision, so the Fed will decide without it.`

**E14** | VF-10, VF-11, RT-09
- old: `No. The 10-year Treasury yield fell from 5.13% on 21 October to 4.91% on 24 November, with a low of 4.84% on 5 November and a high of 5.15% on 13 November (Fed H.15 data). But the 10-year breakeven, the market's measure of expected inflation, fell from 2.37% to 2.12%. The real 10-year yield, on inflation-protected bonds, rose a little, from 2.76% to 2.79%, with a high of 2.92% on 16 November.`
- new: `Hardly. The 10-year Treasury yield fell from 5.13% on 21 October to 4.91% on 24 November, with a low of 4.84% on 5 November and a high of 5.15% on 13 November (Fed H.15 data). Treasury data show 4.85% on 25 November. Most of the fall was in expected inflation: the 10-year breakeven fell from 2.37% to 2.12%. The real 10-year yield, on inflation-protected bonds, was 2.76% on 21 October and 2.79% on 24 November, with a high of 2.92% on 16 November. On 25 November it was 2.73%. So it ended the window close to where it started.`

**E15** | RT-07b, RT-C
- old: `So the cost of money after inflation stayed high. Real GDP grew 2.3% over the year to Q3, so the real 10-year yield is about 0.5 points above real growth. The Desk's tripwire on this gap stays breached. Markets seem to expect the Fed to win against inflation, which lowers expected inflation but keeps real rates up.`
- new: `So the cost of money after inflation stayed high. Real GDP grew 2.3% over the year to Q3. The 4.3% figure above is a yearly pace for one quarter, while 2.3% covers the whole year. So the real 10-year yield is about 0.4 to 0.5 points above real growth. The Desk's tripwire on this gap stays breached. A tripwire is a level the Desk set in advance. If it is crossed, the Desk reviews its view. Markets seem to expect the Fed to win against inflation, which lowers expected inflation but keeps real rates up.`

**E16** | RT-C, VF-62
- old: `No Fed and Treasury accord or joint statement was published, as far as the lane could find.`
- new: `No Fed and Treasury accord or joint statement was published, as far as the Desk could find.`

**E17** | RT-C
- old: `The Desk's S4 tripwire, long-end buying or yield-cap language, was not touched.`
- new: `The Desk's tripwire for S4, its disorderly reset scenario, is long-end buying or yield-cap language. It was not touched.`

**E18** | VF-18
- old: `On 16 November her counsel wrote that she will not attend under the current terms, as reported by CNBC.`
- new: `In a letter reported on 17 November, her counsel said that she will not attend under the current terms, as reported by CNBC.`

**E19** | RT-03, VF-31
- old: `Coupon sizes held, bills stay the flex, and buybacks continue. The debt passed $40.79T and interest takes 19.8% of receipts. Foreign official holders sold another $81B in September, while custody centres bought.`
- new: `Coupon sizes held, bills stay the flex, and buybacks continue. The debt reached $40.79T, about $0.3T below its legal limit, and interest takes 19.8% of receipts. Foreign official holders sold another $81B in September, while private buyers in financial centres bought.`

**E20** | VF-21
- old: `Treasury cited strong demand for bills and plans larger bill sizes across the curve in January.`
- new: `Treasury expects to raise bill auction sizes across the bill curve in January for seasonal reasons, after trimming short bills in December.`

**E21** | VF-23
- old: `Privately held net borrowing for October to December is estimated at $618B, about $10B below the August estimate, and at $800B for January to March 2027, as reported. The cash balance is assumed at $850B at the end of December.`
- new: `Privately held net borrowing for October to December is estimated at $618B, about $10B below the August estimate, mostly because the starting cash balance was higher. Treasury says that without that effect the estimate is $24B higher. It estimates $800B for January to March 2027. The cash balance is assumed at $850B at the end of December.`

**E22** | VF-26
- old: `Interest now takes 19.8% of federal receipts, up from 19.5%. The Desk's tripwire for fiscal dominance is 25%.`
- new: `Interest now takes 19.8% of federal receipts, up from 19.5%. The Desk's tripwire for fiscal dominance is 25%. One month in the sum, September 2026, is unusually low at $34.8B, so the 12-month total leans on that month.`

**E23** | RT-03
- old: `That is why the debt ratio drifts up only slowly despite large deficits.`
- new: `That is why the debt ratio drifts up only slowly despite large deficits. A legal limit is also close. The 2025 budget law set the debt limit at $41.1T (Congressional Research Service). Total debt was $40.79T on 24 November and rose $349B in the month. The amount that counts for the limit is a little lower than total debt, so the date it binds is not known. At the November pace it could bind around the turn of the year. Treasury would then use special accounting steps, which usually cut the supply of bills for a time, until Congress votes to raise the limit. The Congress elected on 3 November takes office in January.`

**E24** | VF-31, RT-C
- old: `Holdings recorded in custody centres rose:`
- new: `Holdings recorded in financial centres, where many funds keep their bonds with custodians, rose:`

**E25** | VF-33, VF-34, VF-35, RT-NB1
- old: `Dollar stablecoins, which by law will hold short bills, did not grow. Supply was $288.87B on 16 November, down from $305B on 21 October, or about 4.1% of bills on the Desk's measure.`
- new: `Dollar stablecoins, which by law may hold short bills and other liquid assets, did not grow. Supply was $281.34B on 26 November, down from $300.16B on 21 October, on DefiLlama's total of dollar-pegged coins. That is about 4% of bills on the Desk's derived measure.`

**E26** | VF-36, VF-37, VF-42, RT-10
- old: `Gold fell about 14%, yet central banks bought 321 tonnes in Q3. Japan let the yen touch 160 and relied on warnings. China and the US moved their cliff date to 10 January 2027. Emergency dollar lines sat almost unused.`
- new: `Gold fell about 9% by mid-November, yet central banks bought 321 tonnes in Q3. The yen came close to 160, and Japan relied on warnings. China and the US moved their cliff date to 10 January 2027. Emergency dollar lines sat almost unused.`

**E27** | VF-36, VF-37, RT-09
- old: `No. Spot gold was $3,556.82 an ounce on 24 November (CNBC, based on Reuters), about 14% below the roughly $4,130 implied by the Desk's figures on 22 October. The fall came as markets priced a December Fed hike and real yields stayed near 2.8%.`
- new: `No. Gold was about $3,773 an ounce on 18 November (Reuters, as reported by the New Straits Times). That is about 9% below the roughly $4,130 implied by the Desk's figures on 22 October. The start price is worked out, not quoted, so the fall is approximate. Reports of lower prices later in November could not be confirmed. On 12 November gold fell 3% to its lowest in over a year, as reported by Khaleej Times. The fall came as markets priced a December Fed hike and the dollar rose 1.9% on the Fed's broad index. The real 10-year yield touched 2.92% on 16 November but ended the window close to where it started, so it does not explain the whole fall.`

**E28** | VF-39, RT-NB2
- old: `up 42% on a year, the strongest official quarter in a year.`
- new: `up 42% on a year, the strongest quarter since the fourth quarter of 2024 (WGC).`

**E29** | VF-40, VF-89
- old: `The buyers are still central banks without a standing Fed swap line. US gold, still booked at $42.22 an ounce (about $11B), is worth about $930B at the 24 November price, down from about $1.08T.`
- new: `The buyers are still central banks without a standing Fed swap line. US gold, still booked at $42.22 an ounce (about $11B), was worth about $990B at the 18 November price, down from about $1.08T.`

**E30** | RT-06
- old: `Official gold buying looks like a long policy choice, not a reaction to price. Central banks bought more as the price fell.`
- new: `Official gold buying looks like a long policy choice, not a reaction to price. The Q3 buying came before the November fall, and the PBoC kept buying in October, as reported.`

**E31** | VF-42
- old: `The yen touched 160. Why did Japan not step in?`
- new: `The yen came close to 160. Why did Japan not step in?`

**E32** | RT-10
- old: `Japan's Ministry of Finance reported zero intervention from 29 September to 28 October. The yen weakened`
- new: `Japan's Ministry of Finance reported zero intervention from 29 September to 28 October. Its quarterly data, released in early November, showed it spent ¥15.4T buying yen on three days in the summer, including a record ¥7.98T on 30 July, as reported by Dow Jones. Paying for this means selling dollar assets, which may be one reason Japan's Treasury holdings fell. The yen weakened`

**E33** | VF-90, RT-14d
- old: `The ministry's figure for 29 October to 26 November is due at the end of November, so a quiet operation cannot yet be ruled out.`
- new: `The ministry's figure for 29 October to 26 November was due at the end of November. The Desk has not seen it, so prediction P20-07 is pending and a quiet operation cannot yet be ruled out.`

**E34** | VF-44
- old: `Its next meeting is on 18 December, and press reports put the odds of a hike above 70%.`
- new: `Its next meeting is scheduled for 18 December, and press reports put the odds of a hike above 70%.`

**E35** | VF-42
- old: `The Desk's 160 to 164 intervention zone was touched at its lower edge. Japan answered with warnings, and November's figure is still due.`
- new: `The yen came within a whisker of the Desk's 160 to 164 intervention zone (159.93 at the noon rate), with some trades above 160 reported. Japan answered with warnings, and November's figure is still pending.`

**E36** | VF-46
- old: `The April 2025 licensing regime for seven medium and heavy rare earths stays in force.`
- new: `The April 2025 licensing regime for medium and heavy rare earths stays in force, as reported.`

**E37** | VF-48
- old: `almost unchanged from 6.6745 on 22 October and near a four-year high.`
- new: `almost unchanged from 6.6745 on 22 October.`

**E38** | VF-46
- old: `Firms that use rare earths still need licences for seven heavy elements, even with the pause.`
- new: `Firms that use rare earths still need licences for some heavy elements, even with the pause.`

**E39** | RT-C
- old: `No new Fed or Treasury swap line was announced, as far as the lane could find.`
- new: `No new Fed or Treasury swap line was announced, as far as the Desk could find.`

**E40** | RT-08
- old: `Oil fell by a fifth, AI borrowing grew, and the core answer got clearer`
- new: `Oil fell by a sixth, AI borrowing grew, and the core answer was tested`

**E41** | RT-08, VF-33
- old: `Brent fell from about $110 to about $92 as supply returned. AI investment kept growing on borrowed money, and the first market strain appeared. Stablecoins shrank while banks built their own rails.`
- new: `Brent fell from about $110 to about $92 as supply returned, most of it in one week. AI investment kept growing on borrowed money, and tech shares had a sharp two-day fall. Stablecoin supply fell about 6% in a month while banks built their own rails. One month is not a trend.`

**E42** | VF-50, VF-51, VF-52, RT-08
- old: `It eased, but it is not over. Brent crude was about $110 a barrel on 2 November, as reported. It fell about 16% in the week to 6 November, the steepest weekly fall since 2020, and settled at $92.57 on 9 November and $92.44 on 16 November (Reuters). Around 19 to 20 November it was about $92, down about 20% in November, as reported. The International Energy Agency now sees a supply surplus of 1.7 million barrels a day in the fourth quarter, as reported from its 13 November report.`
- new: `It eased, but it is not over. Brent crude was about $110 a barrel on 2 November, as reported. It fell about 16% in the week to 6 November, the steepest weekly fall since 2020. It then moved between about $92 and $96: $92.57 at the close on 9 November and $92.44 on 16 November (Reuters, as reported by the New Straits Times and Nation Thailand), and $95.84 on 13 November (as reported by The Star). Around 19 to 20 November it was still about $92, as reported. So most of the fall came in one week, and the path was not smooth. The International Energy Agency expects the oil market to return to surplus by the end of 2026, as reported.`

**E43** | VF-54, VF-90, RT-14b
- old: `Seven core OPEC+ members kept their December targets unchanged on 1 November, and the full group meets on 29 November to set 2027 quotas.`
- new: `Seven core OPEC+ members kept their December targets unchanged on 1 November. The full group was due to meet on 29 November to set 2027 quotas. The Desk has not seen the result, so prediction P20-10 is pending.`

**E44** | VF-02, VF-03, VF-55
- old: `It is still growing, and more of it is paid for with debt. NVIDIA reported revenue of $115.8B for the quarter to 25 October, up 103% on a year, with $107.6B from data centres. It guided to about $130B for the next quarter, which has an extra week, and assumed no data centre compute revenue from China (company release, 17 November). Alphabet's Q3 capital spending was $51.4B against $42.3B of operating cash flow, so its free cash flow was about minus $9.1B, as reported. Meta's free cash flow was about minus $2.12B, as reported.`
- new: `It is still growing, and more of it is paid for with debt. NVIDIA reported revenue of $115.8B for the quarter to 25 October, up 103% on a year, with $107.6B from data centres. It guided to $130B, plus or minus 3%, for the next quarter, which has an extra week, and assumed no data centre compute revenue from China (company release, 17 November). On 11 November NVIDIA's board accepted the resignation of Jensen Huang as President, chief executive and director. Chief financial officer Colette Kress is interim chief executive while the board searches for a new one (NVIDIA filing with the SEC, 12 November). Alphabet's Q3 capital spending was $51.4B against $42.3B of operating cash flow, so its free cash flow was about minus $9.1B, as reported. Meta's free cash flow was about minus $2.12B in its report of 21 October, just before this window, as reported.`

**E45** | VF-56, VF-57, RT-12
- old: `To fill the gap, firms borrow. On 3 November Alphabet priced a EUR 6B bond and Oracle a $10B bond with coupons of 7.000% to 8.650%, as reported. By one estimate based on a Goldman Sachs count, big cloud firms have sold about $296B of bonds in 2026, above the bank's $250B forecast, with more expected from private credit. The Fed's October minutes named AI-related valuations and debt, and opaque AI financing, among financial stability risks.`
- new: `To fill the gap, firms borrow. In early November Alphabet priced a EUR 6B bond, as reported. Oracle priced $10B of notes, with coupons from 7.000% on notes due 2029 to 8.650% on notes due 2046, alongside a $10B share sale, as reported. Longer loans cost more, so much of that gap reflects length, not only the borrower. By one estimate (a FourWeekMBA summary of a Goldman Sachs count), big cloud firms have sold about $296B of bonds in 2026, above the bank's $250B forecast, with more expected from private credit. The Fed's October minutes named AI-related valuations and debt, and opaque AI financing, among financial stability risks.`

**E46** | VF-58, RT-04, RT-08, RT-12
- old: `The first strain showed in markets. The Nasdaq 100 fell about 5.9% on 5 to 6 November, losing over $2 trillion of value, as reported by Reuters. Reasons given included fear that the US midterm result slows the build-out, financing stress at smaller cloud firms, and one bank's estimate that about 30% of expected 2028 US data centre additions are at risk.`
- new: `Markets showed some strain. The Nasdaq 100 fell about 5.9% on 5 to 6 November, losing over $2 trillion of value, as reported by Reuters. Reasons given included fear that the US midterm result, which gave Democrats both houses of Congress, slows the build-out, financing stress at smaller cloud firms, and a UBS estimate that about 30% of expected 2028 US data centre additions are at risk. Two days of falls do not show a trend.`

**E47** | RT-12
- old: `The cost of AI debt differs widely by borrower. Weaker borrowers pay far more, as the 7% to 8.65% coupons on one deal show.`
- new: `The cost of AI debt differs by borrower and by length. Many firms now borrow at rates well above the US government's, and longer loans cost more.`

**E48** | RT-06, RT-08, VF-51
- old: `No. It makes the answer clearer. The Desk's answer has two parts. Energy will not become money you spend, because it is perishable, tied to a place, and its price swings. Energy will matter as the real limit on output and as collateral for new dollar credit. November tested the first part: Brent lost about a fifth of its price in a month. A coin pegged to a barrel of oil would have lost value just as fast.`
- new: `No. One month cannot show a trend, but it tested both halves. The Desk's answer has two parts. Energy will not become money you spend, because it is perishable, tied to a place, and its price swings. Energy will matter as the real limit on output and as collateral for new dollar credit. November tested the first part: Brent lost about a sixth of its price in one week. A coin pegged to a barrel of oil would have lost value just as fast.`

**E49** | RT-06
- old: `The second part grew. Borrowing behind data centres and chips is now in the hundreds of billions of dollars a year, by one estimate $296B of cloud-firm bonds in 2026. Most of it is in dollars, though Alphabet's EUR 6B bond shows the euro can also price watts. Power is still the scarce input. In its December 2025 auction the PJM grid bought 134,479 MW for 2027/28, short of its reliability requirement, with data centres a large part of the rise in demand, as reported by PJM. Texas grid operator ERCOT received about 198 GW of large-load requests in Q1 2026, by one report.`
- new: `The second part grew in one way. Borrowing behind data centres and chips is now in the hundreds of billions of dollars a year, by one estimate $296B of cloud-firm bonds in 2026. Most of it is in dollars, though Alphabet's EUR 6B bond shows the euro can also price watts. But this is evidence about debt, not about power. The power evidence is older than this window. In its December 2025 auction the PJM grid bought 134,479 MW for 2027/28, short of its reliability requirement, with data centres a large part of the rise in demand, as reported by PJM. Texas grid operator ERCOT received about 198 GW of large-load requests in Q1 2026, by one report. Nothing in this window shows the power limit binding harder.`

**E50** | RT-06, RT-08
- old: `The Desk's confidence in this answer stays at 65. One new risk is worth naming. If AI debt runs into trouble, the collateral layer the answer depends on would shrink, at least for a time.`
- new: `The month also cut against the answer in two ways. Core inflation rose while oil fell, so this month money and demand drove prices more than energy did. And central banks bought 321 tonnes of gold in Q3, up 42% on a year, and the PBoC kept buying in October, as reported. So gold still does its old job for the institutions that hold reserves. Oil, gold, expected inflation and tech shares also fell in the same weeks, so one shared cause, such as a more hawkish Fed and a stronger dollar, may explain several of these moves. What would count against the answer in the coming months: power prices and grid queues easing while AI output keeps growing, lenders pulling back from loans backed by power plants, data centres and chips, or central bank gold buying staying high while energy-backed lending shrinks. The Desk's confidence in this answer stays at 65, because one month is too short to move it. One new risk is worth naming. If AI debt runs into trouble, the collateral layer the answer depends on would shrink, at least for a time.`

**E51** | VF-33, VF-65
- old: `The coins shrank, but the rails kept being built. Total stablecoin supply was $288.87B on 16 November, from $305B on 21 October (DefiLlama data). Tether's USDT was $175.33B and USDC $69.24B. Supply is about 7% below a May peak of about $309.7B, as reported. Stablecoins are about 4.1% of Treasury bills on the Desk's measure, further from the 10% tripwire.`
- new: `The coins shrank for a month, but the rails kept being built. Total supply of dollar stablecoins was $281.34B on 26 November, down from $300.16B on 21 October, on DefiLlama's total of dollar-pegged coins (fetched 1 December). That is a fall of about 6%. Other counts differ a little, and one month is not a trend. On 1 December Tether's USDT was about $173B and USDC about $69B on the same source. Stablecoins are about 4% of Treasury bills on the Desk's derived measure, further from the 10% tripwire.`

**E52** | VF-62
- old: `No final Fed or FDIC rule was found by 26 November.`
- new: `The Desk found no final Fed or FDIC rule by 26 November.`

**E53** | VF-66, VF-72
- old: `The French Assembly rejected the budget's revenue part 458 to 0, but the spread fell to about 148bp. The ECB held and markets price a December hike. Bank Negara held at 2.75% as the ringgit weakened.`
- new: `The French Assembly rejected the budget's revenue part by 458 votes to none, but the spread fell to about 148bp. The ECB held and markets priced a December hike on 12 November. Bank Negara held at 2.75% as the ringgit weakened a little.`

**E54** | VF-66
- old: `rejected the revenue part of the 2027 budget by 458 votes to 0.`
- new: `rejected the revenue part of the 2027 budget by 458 votes to none, with 2 abstentions.`

**E55** | VF-69, VF-70, VF-71, RT-14e
- old: `Rating agencies waited. Moody's kept France at Aa3 with a negative outlook on 23 October. Fitch moved its outlook to negative on 30 October, as reported. S&P, which rates France A+, reviews it on 27 November.`
- new: `Rating agencies waited. Moody's kept France at Aa3 with a negative outlook on 23 October, as reported. Fitch kept France at A+ and moved its outlook to negative on 30 October, as reported. S&P, which rates France A+, was due to review it on 27 November. The Desk has not seen the result, so it is pending.`

**E56** | VF-72, RT-11
- old: `Bond markets calmed. The French 10-year yield was 4.74% on 26 November and the German 3.26%, a spread of about 148bp, down from a peak of about 174bp on 22 October by one report. The French yield fell below 4.8% on 23 November after President Macron signalled he could write fiscal discipline into the constitution. The Desk's 175bp tripwire came close in October but was not crossed.`
- new: `Bond markets calmed. The French 10-year yield was 4.74% on 26 November and the German 3.26%, a spread of about 148bp on market quotes from Trading Economics. On the Desk's earlier measure the spread was 157.5bp on 22 October. One report put a peak near 174bp that day, on a different measure. The French yield fell below 4.8% on 23 November after President Macron signalled he could write fiscal discipline into the constitution. The Desk's 175bp tripwire was not crossed.`

**E57** | RT-13
- old: `The ringgit weakened to 4.1130 per dollar on 18 November from 4.0915 on 17 November, as the US rate outlook turned more hawkish (Bernama).`
- new: `The ringgit weakened to 4.1130 per dollar on 18 November (Bernama), from about 4.04 just after the Bank Negara decision on 5 November (Malay Mail). This came as the US rate outlook turned more hawkish. It is a small move so far.`

**E58** | VF-82, RT-13
- old: `Budget 2027 targets a deficit of 3.3% of GDP, from 3.6% in 2026, as reported. Fuel subsidies cost about RM40B this year, and targeting the RON95, diesel and electricity subsidies is said to save about RM15.5B a year.`
- new: `Budget 2027 was tabled in October, before this window. Its deficit and subsidy figures were not checked against the budget papers for this update, so they are left out. Bank Negara's first meeting of 2027 is scheduled for 21 January, as reported.`

**E59** | RT-13
- old: `Cheaper world oil helps the subsidy bill, while a weaker ringgit can make imported goods and study abroad dearer.`
- new: `Cheaper world oil lowers the subsidy bill. It can also lower the government's income from oil and gas. A weaker ringgit can make imported goods and study abroad dearer.`

**E60** | RT-02
- old: `Yes. 3.6%, read as inside the range`
- new: `Disputed. 3.6% is on the edge. Yes in the main score, No in the strict score`

**E61** | RT-02
- old: `Yes. $4B to $6B per nominal operation`
- new: `Disputed. $4B to $6B per nominal operation, but the rule did not say which buybacks count as long-end. Yes in the main score, No in the strict score`

**E62** | VF-84, RT-02
- old: `No. Both held`
- new: `No. Moody's held on 23 October. S&P took no action in the window`

**E63** | VF-66
- old: `No. Rejected 458 to 0 on 4 November`
- new: `No. Rejected by 458 votes to none, with 2 abstentions, on 4 November`

**E64** | VF-86
- old: `Yes. To 10 January 2027, as reported`
- new: `Yes. To 10 January 2027, as reported. MOFCOM text not read, so the scope is not confirmed`

**E65** | RT-01, RT-02
- old: `Desk 0.095 on the same 12`
- new: `Desk 0.095 on the same 12. Without the French item: market 0.051, desk 0.059 on 11. Strict desk score on all 37: 0.138`

**E66** | RT-07e
- old: `62% (unchanged, for the court)`
- new: `62% (unchanged after review)`

**E67** | RT-07e
- old: `22% (unchanged, for the court)`
- new: `22% (unchanged after review. Its likeliest path, an oil shock, eased this month, but one month is not a trend)`

**E68** | VF-33
- old: `$288.87B on 2026-11-16, about 4.1%`
- new: `$281.34B on 2026-11-26 on DefiLlama's dollar-pegged total ($300.16B on 21 October on the same series), about 4%`

**E69** | VF-81, VF-87, RT-07d
- old: `Fed broad index up 3.2% on 2026-11-20. It was up 1.3% on 21 October on this index`
- new: `Not replaced, because the 2.8% may use another index. The front page dates it to 22 October and adds the Fed broad index: up 3.2% this year and 1.9% since 21 October, on 2026-11-20`

**E70** | VF-40, VF-89
- old: `About $930B at the 24 November price`
- new: `About $990B at the 18 November price`

**E71** | VF-71
- old: `Held Aa3 negative. Fitch outlook to negative on 30 October`
- new: `Held Aa3 negative, as reported. Fitch outlook to negative on 30 October, as reported. S&P review of 27 November: result pending`

**E72** | VF-66
- old: `Revenue part rejected 458 to 0 on 4 November. Senate to 9 December`
- new: `Revenue part rejected by 458 votes to none, with 2 abstentions, on 4 November. Senate to 9 December`

**E73** | RT-11
- old: `About 148bp, after a reported peak near 174bp`
- new: `About 148bp on market quotes (26 November). One report put a peak near 174bp on 22 October, on another measure`

**E74** | VF-33
- old: `About 4.1%`
- new: `About 4%`

**E75** | RT-07e
- old: `Eased in this window. Left for the court`
- new: `Eased in this window. Odds kept after review, because one month is not a trend and new risks (the debt limit, AI debt) rose`

**E76** | VF5
- old: `Pre-registered predictions, written 2026-11-26`
- new: `Pre-registered predictions, written 2026-11-26, rules fixed 2026-12-01 before any result was seen`

**E77** | VF5 P20-03
- old: `Federal Reserve FOMC statement and implementation note of 2026-12-09. Any one of the three counts as Yes`
- new: `Federal Reserve FOMC statement and implementation note of 2026-12-09. Any one of the three counts as Yes. The desk's 7 is for any one of the three`

**E78** | VF5 P20-05
- old: `Treasury TIC Major Foreign Holders table, line 'of which foreign official', October 2026, first print`
- new: `Treasury TIC Major Foreign Holders table, line 'of which foreign official', October 2026, first print. Revisions to September do not change the base of $3,674.7B`

**E79** | VF5 P20-06
- old: `Treasury TIC Major Foreign Holders table, Japan, October 2026, first print`
- new: `Treasury TIC Major Foreign Holders table, Japan, October 2026, first print. Revisions to September do not change the base of $1,063.1B`

**E80** | VF5 P20-07, RT-14d
- old: `Japan MOF reports zero yen intervention for 29 October to 26 November 2026`
- new: `Japan MOF reports zero yen intervention for 29 October to 26 November 2026 (result pending: due by 30 November, not yet seen by the Desk)`

**E81** | VF5 P20-09
- old: `Score on the deposit facility rate. No December meeting by 2026-12-31 counts as No`
- new: `Score on the deposit facility rate. No December meeting by 2026-12-31 counts as No. The market figure is rates pricing reported on 12 November, not a prediction market, and is not used in any desk against market score`

**E82** | VF5 P20-10, RT-14b
- old: `OPEC+ at its 29 November meeting announces a group-wide cut, with 2027 production levels below those in force for December 2026`
- new: `OPEC+ at its 29 November meeting sets total required production for the whole group in January 2027 below the total in force for December 2026 (result pending, not yet seen by the Desk)`

**E83** | VF5 P20-10, RT-14b
- old: `OPEC Secretariat press release on the OPEC and non-OPEC ministerial meeting of 2026-11-29 (opec.org). A delay of the meeting past 2026-12-31 counts as No`
- new: `OPEC Secretariat press release on the OPEC and non-OPEC ministerial meeting of 2026-11-29 (opec.org). Yes only if the release sets total required production for the whole group in January 2027 below the total in force for December 2026. Changes to voluntary cuts by some members alone do not count. If the release uses new baselines that cannot be compared, the item is void. A delay of the meeting past 2026-12-31 counts as No. Rule clarified on 2026-12-01, before any result was seen`

**E84** | VF5 P20-11
- old: `shows adoption of the whole bill on or before 2026-12-09. Rejection or no vote by that date counts as No`
- new: `shows adoption of the whole bill on or before 2026-12-09. Rejection or no vote by that date counts as No. If the Senate rejects the first part (revenue), the rest is not examined, and this counts as No`

**E85** | VF5 P20-13, RT-11
- old: `daily TEC10 minus the Bundesbank daily 10-year federal bond yield, same day, above 1.75 percentage points on any day in the window`
- new: `data are the backup only. Main measure: the French 10-year yield minus the German 10-year yield at the daily close on Trading Economics, the same quotes that gave about 148bp on 26 November. Yes if above 1.75 percentage points on any day in the window. Backup if those quotes are missing: AFT daily TEC10 minus the Bundesbank daily 10-year federal bond yield, same day`

**E86** | VF5 P20-14, RT-14c
- old: `(conditional C11)`
- new: `(this would matter for the Desk's euro stress path)`

**E87** | VF5 P20-15
- old: `Partial extension, general licences in place of the suspension, or a lapse with no notice count as No`
- new: `Partial extension, general licences in place of the suspension, or a lapse with no notice count as No. The MOFCOM text must be read in the original, not in a press summary`

**E88** | VF5 P20-16
- old: `A Federal Register notice or White House statement that the hearing took place, or reports of it by at least two major news organisations, by 2026-12-31`
- new: `A statement by the White House or the committee of inquiry that the hearing took place, or a letter from Cook's counsel saying so, by 2026-12-31. Backup if none is published: reports by at least two major news organisations`

**E89** | VF5 P20-17
- old: `Statement by the committee, the White House or Cook's counsel, or reports by at least two major news organisations, by 2026-12-31.`
- new: `Scored on a statement by the committee or the White House, or a letter from Cook's counsel, by 2026-12-31. If these disagree or none is published, reports by at least two major news organisations decide.`

**E90** | VF5 P20-18
- old: `The Federal Reserve Board or the FDIC publishes a final rule implementing the GENIUS stablecoin law by 18 January 2027`
- new: `The Federal Reserve Board finalises its GENIUS rule for issuers it supervises (proposed 24 September 2026), or the FDIC finalises its GENIUS rule (proposed in April 2026), by 18 January 2027`

**E91** | VF5 P20-18
- old: `Federal Register publication, or a Board or FDIC press release announcing a final rule, dated on or before 2027-01-18`
- new: `Federal Register publication, or a Board or FDIC press release announcing one of these two final rules, dated on or before 2027-01-18. Other final rules by either agency do not count`

**E92** | RT-13
- old: `Bank Negara Malaysia holds the OPR at 2.75% at its first Monetary Policy Committee meeting of 2027`
- new: `Bank Negara Malaysia holds the OPR at 2.75% at its first Monetary Policy Committee meeting of 2027 (scheduled for 21 January, as reported)`

### New blocks

**N1** | add to group r20-fed | VF-90, VF4, RT-14d, RT-14e
```json
{
 "id": "R20-19",
 "mod": false,
 "h": "H0",
 "s": "confirmed",
 "c": 90,
 "q": "Which results from 27 November to 1 December are still pending?",
 "a": [
  "Three events fell between the end of this window and publication. The Desk has not seen a result from a primary source for any of them. S&P was due to review France's A+ rating on 27 November. OPEC+ was due to meet on 29 November to set 2027 quotas. Japan's Ministry of Finance was due to publish its intervention figure for 29 October to 26 November at the end of November.",
  "So the related predictions stay open and are marked pending: P20-07 (Japan) and P20-10 (OPEC+) from this round, and P5-59 and P5-60 (S&P on France) from Round 5. Other Round 5 items due by 30 November are also pending: the two Cook items (P5-22, P5-24), China's Announcement No. 72 (P5-32), the SWIFT yuan share (P5-48) and the three French spread items (P5-62 to P5-64). All will be scored in the next round, each against its own rule."
 ],
 "v": {
  "g": "Scoring only from primary sources is slower, but it keeps the record honest.",
  "b": "Each of these results can move oil, the yen or French bond prices. This is a description, not a forecast.",
  "p": "When a result is not yet confirmed, the Desk says so rather than guess."
 }
}
```

**N2** | add row to table r20-t-hero | RT-03
```json
[
 "Debt limit",
 "$41.1T",
 "$41.1T, about $0.3T above total debt",
 "2025 budget law, Congressional Research Service. Debt from Treasury, 2026-11-24"
]
```

**N3** | add row to table r20-t-hero | VF-33
```json
[
 "Stablecoins (dollar total)",
 "$305B on the front page. $300.16B on the series used now",
 "$281.34B",
 "2026-11-26, DefiLlama total of dollar-pegged coins, fetched 1 December"
]
```

**N4** | add row to table r20-t-hero | VF-36, VF-37
```json
[
 "Spot gold (latest confirmed)",
 "about $4,130 (implied, approximate)",
 "about $3,773",
 "2026-11-18, Reuters, as reported by the New Straits Times"
]
```

**N5** | add row to table r20-t-prereg | RT-14f
```json
[
 "The IEA Oil Market Report published in December 2026 still shows a global oil supply surplus for the first quarter of 2027",
 "2026-12-31",
 "70",
 "n/a",
 "IEA Oil Market Report published in December 2026, world supply and demand balance. Supply above demand for Q1 2027 counts as Yes. No December report by 2026-12-31 counts as No. This tests oil supply, not the power limit"
]
```

## 4. Open items and removals

### Removals
- Table r20-t-hero: remove the row whose first cell is exactly `Stablecoins` (replaced by N3, on the Verifier's DefiLlama series).
- Table r20-t-hero: remove the row whose first cell is exactly `Spot gold` (replaced by N4, on the Verifier's confirmed price).
- No item or table is removed. Sentences that had to go (the $3,556.82 gold price, the IEA 1.7 million barrels a day, the May stablecoin peak, the Malaysia Budget 2027 figures, "near a four-year high", "seven" rare earths) are taken out by the edits in section 3.

### Pending results (27 November to 1 December, no outcome seen in any source)
1. S&P's review of France, due 27 November. Round 5 items P5-59 and P5-60 stay open. Score from S&P's own release.
2. The OPEC+ ministerial meeting of 29 November. P20-10 stays open, with its rule clarified on 1 December before any result was seen. Check whether the new 2027 baselines can be compared with December 2026 levels. If not, the item is void.
3. Japan's intervention figure for 29 October to 26 November. P20-07 stays open. Score from the MOF monthly release.
4. Other Round 5 items due by 30 November: P5-22, P5-24 (Cook), P5-32 (China, Announcement No. 72), P5-48 (SWIFT yuan share), P5-62 to P5-64 (French spread). All pending.

### Open items for the next Desk round
5. P5-61 (Fitch on France, desk 7): the 30 October outlook cut meets the rule on press reports. Open Fitch's own release and score it. The desk's overall Brier on 38 would then be about 0.136.
6. Gold: open the LBMA benchmark for 22 October and 26 November, so the start price is quoted, not implied, and the hero row can move to the window's end date.
7. China: read the MOFCOM text of Announcement No. 58 of 2026. If only some of the six measures were extended, P5-29 flips to No and P5-30 to Yes.
8. Malaysia: check Budget 2027's deficit and subsidy figures against the budget papers before printing any of them.
9. Debt limit: take the amount subject to the limit from Treasury's own monthly statement, and say when special accounting steps begin, if they do. Consider a dated prediction on it.
10. Power: the window had no new power data. Find dated evidence (grid prices, connection queues, PJM's backstop proposal) and pre-register one non-price item that tests the "real limit" half of the answer.
11. Market prices: record each market price on the same day as the desk's odds, and write every new rule so a value on the boundary has a clear answer.
12. Oil: take the Brent settle for the window's last day from ICE or the EIA daily series. Open the IEA report itself before citing any surplus size.
13. Yields: use one date for the 10-year, real yield and breakeven (25 November values exist: 4.85%, 2.73%, 2.12%).
14. Company figures for Alphabet, Meta and Oracle: cite the filings, not press summaries.
15. Fed calendar: find a Fed document for the reported 2027 and 2028 strategy meetings, or drop the claim.
16. Front page items not re-checked this round: "(6.67, a 4-year high)" for the yuan, gold against euro reserves (needs IMF COFER), the MOVE index, Kalshi recession odds and Hormuz market odds (still dated October), the masthead "Rounds 1 to 3" and "419 dated claims".
17. Scenario odds: review again after the 9 December FOMC and the pending results above. Weigh whether to name AI credit stress as an S4 route, and whether the eased oil and France legs justify a small cut to S4.

### Notes on the other two files
- DESK_EDITS_FINAL.md has 30 front-page edits (D01 to D30). Changed from the draft: D06 (debt limit added), D10 (Verifier's stablecoin series), D11 (old figure kept with its date, Fed index added), D12 (gold at the confirmed 18 November price), D14 (one week), D15 (no $25T), D16 and D17 (pending), D18 (vote count), D19 (two growth rates), D22 (scheduled), D25 (about 4%), D27 (came close to 160), D28 (consistent with the debt ratio), and a new D30 (note on the scenario odds). The others are as drafted.
- prereg_final.json has 20 predictions (P20-01 to P20-20). Fixed: P20-03, 05, 06, 07, 09, 10, 11, 13, 14, 15, 16, 17, 18, 19. Added: P20-20 (IEA surplus). P20-07 and P20-10 carry status "pending".
