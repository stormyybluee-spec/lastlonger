# Red team, Round 20 Desk update

Blind red team. I read only DRAFT_R20.md and DESK_EDITS.md, plus web searches. Written 1 December 2026. The update covers events to 26 November. Events of 27 November to 1 December are noted where they matter.

Every OLD text below is copied from the draft or from DESK_EDITS.md and was checked to occur once. Scores marked "recomputed" come from the draft's own scorecard table [r20-t-scores].

## 1. Blocking points, ranked

### RT-01. The scorecard's "beat the market" claim rests on one item
- Where: lead heading, lead paragraph 4, [r20-fed] intro, [R20-1].
- What is wrong: The lead says the scorecard "beat the market". I recomputed the 12 items with a market price from the table. Desk 0.095, market 0.115, which matches the draft. But the French downgrade item alone gives the market a squared error of 0.819 and the desk 0.490. Drop that one item and the market wins on the other 11: market 0.051, desk 0.059. So the whole gap, and more, comes from one thin market. The draft says "Most of the market's gap came from one item". That understates it. Also, the 12 items are only five events: the October FOMC (4 items), Q3 GDP (4 items), September core PCE (2 items), the ECB (1) and France (1). Items on the same event rise and fall together. Five events cannot show skill against markets. On France the desk was also wrong (70% on a downgrade that did not come). It was only less wrong. The draft also does not say when each market price was taken. If market prices were taken earlier than the desk's forecasts, the test favours the desk.
- Evidence: recomputed from [r20-t-scores].
- Fix 1. OLD: `## A hawkish Fed, cheaper oil and a first scorecard that beat the market`
  NEW: `## A hawkish Fed, cheaper oil and a first scorecard`
- Fix 2. OLD: `On the 12 with a market price, the desk scored 0.095 against the market's 0.115.`
  NEW: `On the 12 with a market price, the desk scored 0.095 against the market's 0.115. That lead comes from one thin market on a French downgrade. On the other 11, the market scored 0.051 and the desk 0.059. The 12 items cover only five events, so this sample cannot show that the desk beats markets.`
- Fix 3. OLD: `The desk's first 37 scored predictions beat the market where one existed.`
  NEW: `The desk's first 37 scored predictions did well overall. Against markets, the result is too small to judge, and markets did slightly better once one thin market is set aside.`
- Fix 4. OLD: `Most of the market's gap came from one item.`
  NEW: `The whole gap came from one item. Without it, the market scored 0.051 and the desk 0.059 on the other 11. The desk was also wrong on that item, only less wrong. The date each market price was taken is in the table notes.`
  (The Desk must then add those dates to the table notes. If it cannot, say so.)

### RT-02. Two disputed outcomes are both scored in the Desk's favour
- Where: [R20-1], [r20-t-scores] rows on headline PCE and long-end buybacks, Brier row, lead paragraph 4.
- What is wrong: Headline PCE at exactly 3.6% is scored inside "between 3.0% and 3.6%". Buybacks of $4B to $6B are scored as "long-end". The draft admits both depend on how the rule is read. Both readings favour the Desk. Scored the other way, the Brier score on all 37 is 0.125 (PCE only), 0.130 (buybacks only) or 0.138 (both). That is a big share of the gap to the 0.25 benchmark. The headline number 0.117 is the best case. A forecaster would also ask why the French row says "Both held" when, by the draft's own calendar, only Moody's had a review due before 31 October.
- Evidence: recomputed from [r20-t-scores].
- Fix 1. OLD: `| September headline PCE, year on year, between 3.0% and 3.6% | 2026-10-29 | 65 | n/a | Yes. 3.6%, read as inside the range |`
  NEW: `| September headline PCE, year on year, between 3.0% and 3.6% | 2026-10-29 | 65 | n/a | Disputed. 3.6% is on the edge. Yes in the main score, No in the strict score |`
- Fix 2. OLD: `| Yes. $4B to $6B per nominal operation |`
  NEW: `| Disputed. $4B to $6B per nominal operation, but the rule did not say which buybacks count as long-end. Yes in the main score, No in the strict score |`
- Fix 3. OLD: `Two scores depend on how a rule is read: headline PCE inflation at exactly 3.6%, and which buybacks count as long-end.`
  NEW: `Two scores depend on how a rule is read: headline PCE inflation at exactly 3.6%, and which buybacks count as long-end. The desk scored both in its own favour. Scored against itself on both, its Brier score is 0.138, not 0.117. Future rules will say whether a value on the boundary counts.`
- Fix 4. OLD: `On the 37 predictions that fell due, the desk's Brier score is 0.117 (0 is perfect, and always saying 50% scores 0.25).`
  NEW: `On the 37 predictions that fell due, the desk's Brier score is 0.117, or 0.138 if two disputed items are scored against it (0 is perfect, and always saying 50% scores 0.25).`
- Fix 5. OLD: `| Moody's or S&P downgrades France by 31 October | 2026-10-31 | 70 | 90.5 | No. Both held |`
  NEW: `| Moody's or S&P downgrades France by 31 October | 2026-10-31 | 70 | 90.5 | No. Moody's held on 23 October. S&P had no review due |`

### RT-03. The update misses that the debt is close to its legal limit
- Where: [R20-6], [r20-treasury] intro.
- What is wrong: The 2025 budget law (P.L. 119-21) raised the debt limit by $5.0T to $41.1T. The draft reports total debt of $40.79T on 24 November, up $349B in one month. That leaves roughly $0.3T on total debt. The measure that counts for the limit is a little lower than total debt, so the exact date is uncertain. But at the draft's own monthly pace, the limit could bind around the turn of the year. Treasury would then use special accounting steps, which usually cut bill supply for a time. The new Congress, elected on 3 November, will vote on any rise (see RT-04). For a Desk whose top number is US debt and whose story leans on bills, this is the biggest fiscal miss.
- Evidence: Congressional Research Service, The Debt Limit, https://www.everycrsreport.com/files/2026-09-21_IF10292_c2e7be2cbda8c7c7acfafd40d64a2f6fc9b45aa8.html and CRFB, https://www.crfb.org/sites/default/files/media/documents/QA_Debt_Ceiling_May_2026_1.pdf
- Fix. OLD: `That is why the debt ratio drifts up only slowly despite large deficits.`
  NEW: `That is why the debt ratio drifts up only slowly despite large deficits. A legal limit is also close. The 2025 budget law set the debt limit at $41.1T (Congressional Research Service). Total debt was $40.79T on 24 November and rose $349B in the month. The amount that counts for the limit is a little lower than total debt, so the exact date is not known. But the limit could bind around the turn of the year. Treasury would then use special accounting steps, which usually cut the supply of bills for a time. Congress would have to vote to raise it.`

### RT-04. The midterm result is not reported
- Where: lead, [R20-13].
- What is wrong: On 3 November Democrats won control of both the House and the Senate, as reported by AP and NPR. From January the White House and Congress are split. That bears on deficits, tariffs, the debt limit and the politics around the Fed. The draft mentions "the US midterm result" only as a reason for the Nasdaq fall, without saying what it was.
- Evidence: NPR via OPB, 4 November 2026, https://www.opb.org/article/2026/11/04/2026-midterms-democrats-win-the-senate/
- Fix 1. OLD: `China and the US rolled their export-control truce to 10 January 2027.`
  NEW: `China and the US rolled their export-control truce to 10 January 2027. In the 3 November midterm elections, Democrats won control of both houses of Congress, as reported by AP. From January, Congress and the White House are led by different parties. That matters for deficits, tariffs and the debt limit.`
- Fix 2. OLD: `Reasons given included fear that the US midterm result slows the build-out,`
  NEW: `Reasons given included fear that the US midterm result, which gave Democrats both houses of Congress, slows the build-out,`

### RT-05. The Fed section gives only the case for a December hike
- Where: [R20-2], lead paragraph 1.
- What is wrong: The answer "Yes, by the Fed's own account" overstates the minutes. The minutes say further hikes are likely "if the economy moves as expected". That is a condition, not a promise for 9 December. The minutes also describe a meeting held on 28 October, before Brent fell about 16% in the week to 6 November. The case against a hike is missing. Expected inflation fell 25bp. The 2-year yield fell from 4.81% to 4.63% even with a hike priced, which suggests markets expect few hikes after December. Real rates near 2.8% already restrain borrowing. The minutes themselves name AI financing as a risk. On the other side, the draft misses October consumer prices. The BLS reported on 10 November that prices rose 0.4% in October and core prices 0.3%. The BLS could not publish year-on-year rates for October because data for October 2025 are missing after the 2025 shutdown. Readers should know that year-on-year figures for October are less solid than usual. Core PCE rose from 3.1% in September to 3.3% in October (BEA, as summarised by the Joint Economic Committee). The draft says "rose" without the starting figure.
- Evidence: CBS News, October CPI, https://cbsnews.com/news/october-cpi-report-elevated-inflation and ABC, https://abc7.com/story/consumer-prices-increased-04-october-higher-expected/20029965/ . BEA September release (core PCE 3.1%), https://bea.gov/news/2026/personal-income-and-outlays-september-2026 . FOMC vote 10 to 2 confirmed, https://investinglive.com/central-banks/recap-fed-holds-at-3-75-4-in-10-2-vote-as-cook-dissents-for-a-hike-december-move-in-focus/
- Fix 1. OLD: `Yes, by the Fed's own account.`
  NEW: `Probably, but it is not certain. Markets and most officials lean that way.`
- Fix 2. OLD: `November CPI comes out on 10 December, the day after the decision.`
  NEW: `November CPI comes out on 10 December, the day after the decision. October consumer prices rose 0.4% in the month, and 0.3% without food and energy (BLS, 10 November). Core PCE inflation rose from 3.1% in September. There is also a case against a hike. The minutes describe a meeting held before oil fell. Brent then dropped about 16% in one week. Expected inflation fell 25bp in the month, and the 2-year yield fell from 4.81% to 4.63%. That suggests markets expect few hikes after December. Real rates near 2.8% already slow borrowing, and the minutes name AI financing as a risk.`
- Fix 3. OLD: `core PCE inflation rose to 3.3% on a year in October.`
  NEW: `core PCE inflation rose from 3.1% in September to 3.3% on a year in October.`

### RT-06. The energy section is built so the thesis cannot lose
- Where: lead paragraph 3, [R20-14], [R20-12].
- What is wrong: The update tests the "not money" half with oil and the "real limit" half with electricity. If oil falls, energy is "a poor store of value". If power stays scarce, energy is "the real limit". Any month confirms the answer. A fair test asks what the oil fall means for the limit half. It can cut both ways. For the thesis: the fall came from supply returning (the IEA now sees a surplus), and expected inflation fell 25bp with it. That fits the idea that energy supply sets a limit on prices. Against the thesis: core inflation rose while oil fell, and the Fed is still expected to hike. So this month, money and demand drove prices, not energy. Central banks also bought more gold as its price fell (321 tonnes in Q3). That shows gold still does its old job for the institutions that hold reserves. This cuts against "energy is taking gold's old job" and the draft never says so. Last, the power evidence is old. The PJM auction is from December 2025 and the ERCOT figure from Q1 2026. Nothing in the window shows the limit binding harder. The only new evidence for the second half is bond issuance, which is about debt, not energy.
- Evidence: internal to the draft ([R20-2], [R20-8], [R20-12], [R20-14]).
- Fix 1. OLD: `The month made both halves clearer.`
  NEW: `One month cannot show a trend, but it tested both halves.`
- Fix 2. OLD: `The Desk's confidence in this answer stays at 65. One new risk is worth naming.`
  NEW: `The month also cut against the answer in two ways. Core inflation rose while oil fell, so this month money and demand drove prices more than energy did. And central banks bought more gold as its price fell, which shows gold still does its old job for them. The power figures above are also from before this window. The oil fall fits the 'real limit' half only because it came from more supply, as the IEA reports. It says little about power, which is the limit the Desk names for AI. The Desk's confidence in this answer stays at 65. One new risk is worth naming.`

### RT-07. Front-page edits leave sentences that now contradict the update
- Where: D28, D19, D11, D10, lead paragraph 3, [r20-t-hero].
- What is wrong:
  (a) D28 keeps "widens the debt spiral". But [R20-6] says nominal growth (6.0%) is above the average cost of debt (3.57%), so the debt ratio "drifts up only slowly". The front page and the update now disagree.
  (b) D19 says "Q3 GDP grew 4.3%" and D28 says "real growth (2.3%)". A reader sees two growth rates for the same economy. One is an annual rate for one quarter, the other is over a year.
  (c) The lead restates the core answer as "the collateral behind new dollar credit". The front page answer is that energy is "the real limit on what money can buy". DESK_EDITS says the core answer is not changed. The lead should say both.
  (d) D11 switches from one dollar index (up 2.8%) to the Fed's index (up 3.2%). A reader will think the dollar rose 0.4 points in a month. On the same index it rose 1.9% ([R20-18]).
  (e) The reset odds stay at 22% "for the court", while [R20-12] says the oil route to a reset "has weakened". The front page should say the main driver eased.
  (f) D10 calls stablecoins "shrinking" on one month of data (see RT-08).
- Fix (a). OLD (DESK_EDITS D28 new): `<td class="num">2.79%</td><td>Already above real growth (2.3%): breached, widens the debt spiral</td>`
  NEW: `<td class="num">2.79%</td><td>Already above real growth (2.3%): breached. New borrowing costs more than growth, but the average cost of debt (3.57%) is still below nominal growth (6.0%)</td>`
- Fix (b). OLD (DESK_EDITS D19 new): `US November CPI. Q3 GDP grew 4.3% and October core PCE inflation was 3.3%`
  NEW: `US November CPI. Q3 GDP grew at a 4.3% annual rate, 2.3% on a year. October core PCE inflation was 3.3%`
- Fix (c). OLD: `Energy is not becoming money you spend, but it is becoming the collateral behind new dollar credit.`
  NEW: `Energy is not becoming money you spend. It is becoming the real limit on what money can buy, and the collateral behind new dollar credit.`
- Fix (d). OLD (DESK_EDITS D11 new): `Broad dollar up 3.2% this year on the Fed's index (2026-11-20).`
  NEW: `Broad dollar up 3.2% this year on the Fed's index (2026-11-20), and up 1.9% since 21 October.`
- Fix (e). OLD: `| Reset risk, 2028 | 22% | 22% (unchanged, for the court) | Desk scenario odds |`
  NEW: `| Reset risk, 2028 | 22% | 22% (unchanged for now. Its likeliest path, an oil shock, eased this month, so the court will review it) | Desk scenario odds |`
- Fix (f). OLD (DESK_EDITS D10 new): `Small and shrinking now, wired by law to grow into bills`
  NEW: `Small, and down about 5% in a month, wired by law to grow into bills`

### RT-08. One month is read as a trend, and the oil fall is overstated
- Where: lead paragraphs 2 and 3, [r20-energy] heading, [R20-12], [R20-14], [r20-t-hero].
- What is wrong: The draft's own figures give Brent at about $110 on 2 November and $92.57 on 9 November. That is a fall of about 16%, not 20% or "a fifth". After 9 November the price was flat near $92. So this was one sharp week, not a month-long slide. The "about 20%" needs an end-October price that the draft never gives. The hero table also dates Brent to 20 November "as reported", while the page says facts as of 26 November. More broadly, oil, gold, expected inflation and tech shares all fell together in the same weeks. A simpler story is one shock: risk around the Strait of Hormuz eased, while a hawkish Fed and a stronger dollar weighed on prices. The update instead treats each move as a separate trend (stablecoins "shrinking", AI's "first strain"). One month cannot carry that.
- Evidence: draft [R20-12]. Brent settled near $92.7 on 11 November after a 10-week low, Trading Economics, https://tradingeconomics.com/commodity/brent-crude-oil/news/600509 . I could not find a 26 November settle. The Desk should take it from ICE or the EIA daily series.
- Fix 1. OLD: `Brent oil fell about 20% in November to about $92 a barrel, as reported,`
  NEW: `Brent oil fell from about $110 on 2 November to about $92 by 9 November, a fall of about 16%, and then held near that level, as reported,`
- Fix 2. OLD: `Oil lost a fifth of its price in weeks, a reminder that energy is a poor store of value.`
  NEW: `Oil lost about a sixth of its price in one week, a reminder that energy is a poor store of value.`
- Fix 3. OLD: `## [r20-energy] Oil fell by a fifth, AI borrowing grew, and the core answer got clearer`
  NEW: `## [r20-energy] Oil fell by a sixth, AI borrowing grew, and the core answer was tested`
- Fix 4. OLD: `Around 19 to 20 November it was about $92, down about 20% in November, as reported.`
  NEW: `Around 19 to 20 November it was still about $92, as reported.`
- Fix 5. OLD: `November tested the first part: Brent lost about a fifth of its price in a month.`
  NEW: `November tested the first part: Brent lost about a sixth of its price in one week.`
- Fix 6. OLD: `The first strain showed on 5 to 6 November, when the Nasdaq 100 fell about 5.9%, as reported.`
  NEW: `Markets showed some strain on 5 to 6 November, when the Nasdaq 100 fell about 5.9%, as reported. Two days of falls do not show a trend.`

### RT-09. The gold fall is explained by a cause the draft's own numbers do not support
- Where: [R20-8], lead paragraph 2.
- What is wrong: The draft says gold fell "as markets priced a December Fed hike and real yields stayed near 2.8%". But the real 10-year yield ended the window only 3bp higher (2.76% to 2.79%). A flat real yield cannot explain a 14% fall. The draft's own data show other drivers: the real yield touched 2.92% on 16 November and the dollar rose 1.9% on the Fed's broad index. Reports also cite a dollar near a 19-month high, a hot October CPI and forced selling on 12 November. The 14% also starts from a price "implied by the Desk's figures", not a quoted price. It should be marked as approximate, or replaced by a quoted 22 October price.
- Evidence: Khaleej Times (Reuters), gold drops 3% to over one-year low, 12 November, https://www.khaleejtimes.com/business/gold-drops-3-to-over-one-year-low-as-fading-middle-east-peace-hopes-fan-inflation-fears and gold near 14-month low as Fed hike bets weigh, https://www.khaleejtimes.com/gold-holds-near-14-month-low-as-fed-hike-bets-weigh
- Fix. OLD: `The fall came as markets priced a December Fed hike and real yields stayed near 2.8%.`
  NEW: `The starting price is worked out from the Desk's own figures, not quoted, so the 14% is approximate. The fall came as markets priced a December Fed hike and the dollar rose 1.9% on the Fed's broad index. The real 10-year yield touched 2.92% on 16 November, but it ended the window only 3bp higher, so it does not explain the whole fall. Reports also point to forced selling on 12 November, after a hot October CPI report.`

### RT-10. Japan's record summer intervention, disclosed in the window, is missing
- Where: [R20-9], [R20-7].
- What is wrong: The draft says Japan "relied on warnings". It does not say that on 9 November Japan's Ministry of Finance disclosed that it spent ¥15.4T buying yen on three days in the summer, including a record ¥7.98T on 30 July. That disclosure is in the window. It also helps explain why Japan's Treasury holdings fell $176.2B since February. The draft gives no reason for that fall.
- Evidence: Dow Jones via Morningstar, Japan spent record $50 billion in single day to bolster yen, https://www.morningstar.com/news/dow-jones/202611081345/japan-spent-record-50-billion-in-single-day-to-bolster-yen . MOF quarterly data, https://www.mof.go.jp/english/policy/international_policy/reference/feio/quarter/2026_3Qe.html
- Fix. OLD: `Japan's Ministry of Finance reported zero intervention from 29 September to 28 October.`
  NEW: `Japan's Ministry of Finance reported zero intervention from 29 September to 28 October. Its quarterly data, released in early November, showed it spent ¥15.4T buying yen on three days in the summer, including a record ¥7.98T on 30 July, as reported. Paying for this means selling dollar assets, which is one likely reason Japan's Treasury holdings fell.`

### RT-11. The French spread has two different values for the same day
- Where: [R20-16], [r20-t-hero], [r20-t-prereg] spread row.
- What is wrong: The hero table gives the spread as 157.5bp on 21 to 22 October. [R20-16] says it peaked at "about 174bp on 22 October by one report", and that the 175bp tripwire "came close". Both cannot be right on the Desk's measure. The 174bp figure probably uses different bonds. The new prediction uses a defined measure (AFT TEC10 minus a Bundesbank 10-year yield), but the draft never gives today's level on that measure. The "about 148bp" now is "derived from two market yields". A forecast with a 175bp line needs the starting point on the same measure. The rule should also name the exact Bundesbank series.
- Evidence: internal to the draft.
- Fix 1. OLD: `down from a peak of about 174bp on 22 October by one report.`
  NEW: `down from 157.5bp on 22 October on the Desk's own measure. One report put a peak near 174bp that day, probably using different bonds.`
- Fix 2. OLD: `The Desk's 175bp tripwire came close in October but was not crossed.`
  NEW: `The Desk's 175bp tripwire was not crossed.`
- Fix 3 (spread row of [r20-t-prereg], rule column). Add at the end: `The Desk will state the level on this measure on 26 November and name the Bundesbank series before publishing.`

### RT-12. Company facts rest on press reports, and one deal is mis-described
- Where: [R20-13], [r20-t-scores] Etsy row.
- What is wrong: NVIDIA's figures are correct and primary. I checked the company release of 17 November: revenue $115.8B, up 103%, data centre $107.6B, outlook $130B plus or minus 3%, no data centre compute revenue from China assumed. Alphabet's spending and cash flow, Meta's free cash flow, the Etsy take rate and the Oracle deal are all "as reported". Each firm files these figures itself, so the Desk should cite the filings. The Oracle deal priced on 2 November, not 3 November, and came with a $10B share sale, as reported. Its coupons ran from 7% on notes due 2029 to 8.65% on notes due 2046. So the gap between 7% and 8.65% is mostly about length, not about a weak borrower. The view line "Weaker borrowers pay far more, as the 7% to 8.65% coupons on one deal show" reads as a judgement on one named firm, built on a misreading. "One bank's estimate" of 30% of data centre additions at risk has no source at all.
- Evidence: NVIDIA release, https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/ . Oracle notes and share sale, https://thenextweb.com/news/oracle-10b-bond-sale-share-offering and https://fourweekmba.com/ai-oracle-prices-10b-of-bonds-at-spreads-up-to-175bp-over-feb/
- Fix 1. OLD: `On 3 November Alphabet priced a EUR 6B bond and Oracle a $10B bond with coupons of 7.000% to 8.650%, as reported.`
  NEW: `In early November Alphabet priced a EUR 6B bond, as reported. On 2 November Oracle priced $10B of notes, with coupons from 7.000% on notes due 2029 to 8.650% on notes due 2046, alongside a $10B share sale, as reported.`
- Fix 2. OLD: `Weaker borrowers pay far more, as the 7% to 8.65% coupons on one deal show.`
  NEW: `Many firms now borrow at rates well above the US government's, and longer loans cost more.`
- Fix 3. OLD: `and one bank's estimate that about 30% of expected 2028 US data centre additions are at risk.`
  NEW: `and a bank estimate that some planned data centres may be delayed.`
  (Or name the bank and the date, and keep the 30%.)

### RT-13. The Malaysia item reads a one-day move as a trend and gives one side of cheaper oil
- Where: [R20-18], [r20-t-prereg] Bank Negara row.
- What is wrong: "The ringgit weakened to 4.1130 per dollar on 18 November from 4.0915 on 17 November" is a one-day move. Over the window the move was small. The ringgit was near 4.04 after Bank Negara held on 5 November. The view line says cheaper oil "helps the subsidy bill". That is half the story. Malaysia sells oil and gas abroad, so cheaper oil also cuts state income from energy. The prediction row dates the first 2027 meeting as 31 January. Bank Negara's calendar sets it for 21 January 2027. Some analysts expect a hike in early 2027, which is a fair reason to note why the Desk gives 85 to a hold.
- Evidence: Malay Mail, 5 November, https://www.malaymail.com/news/money/2026/11/05/ringgit-extends-gains-at-close-after-bank-negara-decision-to-hold-opr-at-275pc/242114 . Bank Negara statement, https://www.bnm.gov.my/-/monetary-policy-statement-05112026 . Commerzbank view via FXStreet, https://www.fxstreet.com/news/malaysian-ringgit-range-consolidation-view-against-us-dollar-commerzbank-202611061938
- Fix 1. OLD: `The ringgit weakened to 4.1130 per dollar on 18 November from 4.0915 on 17 November, as the US rate outlook turned more hawkish (Bernama).`
  NEW: `The ringgit weakened to 4.1130 per dollar on 18 November (Bernama), from about 4.04 just after the Bank Negara decision on 5 November (Malay Mail). This came as the US rate outlook turned more hawkish. It is a small move so far.`
- Fix 2. OLD: `Cheaper world oil helps the subsidy bill, while a weaker ringgit can make imported goods and study abroad dearer.`
  NEW: `Cheaper world oil lowers the subsidy bill. It also lowers the government's income from oil and gas, because Malaysia sells energy abroad. A weaker ringgit can make imported goods and study abroad dearer.`
- Fix 3. OLD: `| Bank Negara Malaysia holds the OPR at 2.75% at its first Monetary Policy Committee meeting of 2027 | 2027-01-31 |`
  NEW: `| Bank Negara Malaysia holds the OPR at 2.75% at its first Monetary Policy Committee meeting of 2027, set for 21 January | 2027-01-21 |`

### RT-14. Some new predictions are loosely posed, and none tests the energy thesis
- Where: [r20-t-prereg].
- What is wrong:
  (a) Market prices are missing where markets exist. The BoJ row says "n/a", yet [R20-9] cites press odds above 70%. The ECB market price (80) is from 12 November, two weeks before the desk's forecast. Prediction markets also list a 50bp Fed hike. To compare fairly next time, record each market price on the same day as the desk's forecast.
  (b) The OPEC+ rule is unclear. "Group-wide cut" can be confused with voluntary cuts by a subgroup. The group is also moving to new capacity-based baselines for 2027, so 2027 levels may not be comparable with December 2026 levels. As of 1 December I could not find the meeting's outcome, so the Desk should check the OPEC release before publishing. If the meeting has taken place, this row cannot stay as a forecast.
  (c) "(conditional C11)" is not explained.
  (d) The Japan intervention row resolves on about 30 November. As of 1 December I could not find the figure. If it is out, score it instead of listing it.
  (e) The S&P review of France was due on 27 November. I could not confirm the outcome. The calendar edit D16 will be out of date on publication. The Desk should report the result.
  (f) Not one new prediction tests the energy answer. Add a non-price item, so it cannot read as a tip.
- Evidence: OPEC+ 2027 baselines, Oil and Gas Journal, https://www.ogj.com/general-interest/economics-markets/news/55335746/opec-keeps-output-increase-on-hold-approves-new-quota-system and Reuters via Engineering News, https://engineeringnews.co.za/article/opec-keeps-december-oil-output-targets-steady-ahead-of-tougher-call-for-2027-2026-11-02
- Fix (b). OLD: `OPEC Secretariat press release on the OPEC and non-OPEC ministerial meeting of 2026-11-29 (opec.org). A delay of the meeting past 2026-12-31 counts as No`
  NEW: `OPEC Secretariat press release on the OPEC and non-OPEC ministerial meeting of 2026-11-29 (opec.org). Yes only if the release sets total required production for the whole group in January 2027 below the total in force for December 2026. Changes to voluntary cuts by some members alone do not count. If the release uses new baselines that cannot be compared, the item is void. A delay of the meeting past 2026-12-31 counts as No`
- Fix (c). OLD: `(conditional C11)`
  NEW: `(this matters for the Desk's euro stress path)`
- Fix (f). Add a row: `| The IEA Oil Market Report of December 2026 still shows a global oil supply surplus for the first quarter of 2027 | 2026-12-31 | [Desk to set] | n/a | IEA Oil Market Report published in December 2026, table of world supply and demand balance. A surplus for Q1 2027 counts as Yes |`

### Not blocking, but worth a line
- [R20-7] and [R20-15] say stablecoins "by law will hold short bills". The law allows several kinds of reserve, such as bank deposits and repo, not only bills. Say "may hold".
- [R20-8] "the strongest official quarter in a year" is a weak claim for 321 tonnes. Say what it is the strongest since, with the WGC as source.
- [r20-t-hero] gives Brent for 20 November and breakevens for 25 November, while the page says facts as of 26 November. Use one date where possible.

## 2. Six voices: the single most important miss for each

- **A Fed watcher.** The minutes are used as proof of a December hike, but they describe a meeting held before oil fell about 16% in one week. The draft also skips the October CPI report (BLS, 10 November) and the fall in the 2-year yield from 4.81% to 4.63%. Together these say "probably one more hike, then a pause". The draft says "yes" without that context (RT-05).
- **A bond market strategist.** The debt is about $0.3T below its $41.1T legal limit (RT-03). When the limit binds, Treasury usually cuts bill supply. That changes the bill story at the heart of [r20-treasury], the $850B cash balance the draft assumes for end of December, and the stablecoin demand for bills. A new Congress led by the other party will vote on the limit (RT-04).
- **An energy analyst.** The update treats "energy" as oil when oil falls, and as power when it needs a limit. The thesis is about power for AI. Yet the window has no new power data: no grid prices, no new connection queues, no new auction. The PJM and ERCOT figures are from December 2025 and Q1 2026 (RT-06). The oil fall itself was one week of a risk premium leaving the price, not a month-long trend (RT-08).
- **A forecaster who scores predictions.** The "beat the market" claim reverses if one thin market is removed: on the other 11 items the market scored 0.051 and the desk 0.059. The 12 items are only five events. Both disputed rules were scored in the Desk's favour. A fair headline is "a good first score, too few market items to judge" (RT-01, RT-02).
- **A Malaysian reader.** "Cheaper oil helps the subsidy bill" leaves out that Malaysia sells oil and gas abroad, so cheaper oil also cuts government income. The ringgit move is shown as one day, 17 to 18 November, which makes a small move look like a turn (RT-13).
- **A sceptic of the energy thesis.** Central banks bought 321 tonnes of gold in Q3, up 42% on a year, and kept buying as the price fell. The bodies that manage reserves are choosing gold, not energy, as their asset outside the dollar. And core inflation rose while oil fell. Both facts are in the draft, and neither is weighed against "energy is taking gold's old job" (RT-06).

## 3. Flattery check

### Where the update flatters the Desk
- The headline "a first scorecard that beat the market" rests on one item. Without it, markets did slightly better (RT-01).
- "Most of the market's gap came from one item" understates it. The item is more than the whole gap.
- Both disputed rules are scored in the Desk's favour. The strict score is 0.138, not 0.117 (RT-02).
- "The record supports its reading of scheduled data". On those items the desk mostly matched the market, for example 60 against 61.5 on Q3 growth above 3.0%, and 30 against 29.5 above 3.5%. Matching the market is not an edge.
- The misses are framed as "political timetables". But the two gold items (25 and 45, both Yes) were misses on the asset the Desk says energy is replacing. That is a miss on the thesis itself, not on politics.
- "The month made both halves clearer". Oil falling is read as proof of half one, and old power data as proof of half two. Any outcome confirms the answer (RT-06).
- "The first strain showed" after a two-day fall in tech shares fits the Desk's AI debt story. One fall is not strain.
- The gold fall is explained by real rates, which the Desk's model favours, though real rates barely moved (RT-09).

### Where the update leans against the Desk to look balanced
- "A coin pegged to a barrel of oil would have lost value just as fast." No one in the update argues for an oil coin, so this concession costs nothing.
- "One new risk is worth naming" (AI debt). It is offered as a risk to the answer, but it also makes the "collateral" story sound more important.
- D10 calls stablecoins "shrinking" on one month of a 5% fall. That overcorrects the Desk's own "wired to grow" line on thin data.
- The Desk keeps its confidence at 65 and its scenario odds unchanged "for the court". This looks modest, but it also avoids lowering the 22% reset risk after its main path eased (RT-07 e).

## 4. Clarity: three places an 18-year-old would get lost

1. **The scorecard numbers.** "Brier score is 0.117", "0.095 against the market's 0.115", "37" and "12" all come in two sentences. A reader with English as a second language will not know which number is good.
   Plain fix: `The score shows how close the desk's odds were to what happened. Lower is better. Always guessing 50% scores 0.25. The desk scored 0.117. On the 12 questions that also had a betting market, the desk and the market were close. One market was far off, and that one item decides who looks better.`
2. **Yields, real yields and two growth rates.** The lead uses "10-year yield", "expected inflation", "real 10-year yield", "real growth of 2.3%" and "4.3% at an annual rate" in four sentences. The reader cannot see how they fit.
   Plain fix: `A bond's yield has two parts. One part covers expected price rises. The other part is the real return. On 24 November the 10-year yield of 4.91% was about 2.12% for expected price rises and 2.79% real return. The yield fell because expected price rises fell. The real return did not fall. The economy grew at a 4.3% yearly pace in the third quarter, but only 2.3% over the whole year.`
3. **Insider words.** "for the court", "lane", "tripwire", "S4", "bp", "custody centres", "FIMA" and "(conditional C11)" are never explained in the update.
   Plain fix: explain each once where it first appears, or drop it. For example: `bp means basis points. 100bp is 1 percentage point.` And: `A tripwire is a level the Desk set in advance. If it is crossed, the Desk reviews its view.` And: `The court is the Desk's review step for its scenario odds.` (The Desk should check that this matches its own meaning.)

## Sources used
- Debt limit $41.1T: https://www.everycrsreport.com/files/2026-09-21_IF10292_c2e7be2cbda8c7c7acfafd40d64a2f6fc9b45aa8.html , https://www.crfb.org/sites/default/files/media/documents/QA_Debt_Ceiling_May_2026_1.pdf
- Midterms: https://www.opb.org/article/2026/11/04/2026-midterms-democrats-win-the-senate/
- October CPI: https://cbsnews.com/news/october-cpi-report-elevated-inflation , https://abc7.com/story/consumer-prices-increased-04-october-higher-expected/20029965/
- Core PCE September: https://bea.gov/news/2026/personal-income-and-outlays-september-2026
- FOMC 10 to 2: https://investinglive.com/central-banks/recap-fed-holds-at-3-75-4-in-10-2-vote-as-cook-dissents-for-a-hike-december-move-in-focus/
- Brent: https://tradingeconomics.com/commodity/brent-crude-oil/news/600509
- Gold: https://www.khaleejtimes.com/business/gold-drops-3-to-over-one-year-low-as-fading-middle-east-peace-hopes-fan-inflation-fears , https://www.khaleejtimes.com/gold-holds-near-14-month-low-as-fed-hike-bets-weigh
- Japan intervention: https://www.morningstar.com/news/dow-jones/202611081345/japan-spent-record-50-billion-in-single-day-to-bolster-yen , https://www.mof.go.jp/english/policy/international_policy/reference/feio/quarter/2026_3Qe.html
- NVIDIA: https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/
- Oracle: https://thenextweb.com/news/oracle-10b-bond-sale-share-offering , https://fourweekmba.com/ai-oracle-prices-10b-of-bonds-at-spreads-up-to-175bp-over-feb/
- Malaysia: https://www.malaymail.com/news/money/2026/11/05/ringgit-extends-gains-at-close-after-bank-negara-decision-to-hold-opr-at-275pc/242114 , https://www.bnm.gov.my/-/monetary-policy-statement-05112026 , https://www.fxstreet.com/news/malaysian-ringgit-range-consolidation-view-against-us-dollar-commerzbank-202611061938
- OPEC+: https://www.ogj.com/general-interest/economics-markets/news/55335746/opec-keeps-output-increase-on-hold-approves-new-quota-system , https://engineeringnews.co.za/article/opec-keeps-december-oil-output-targets-steady-ahead-of-tougher-call-for-2027-2026-11-02
- Events of 27 November to 1 December: I could not find the S&P France result (due 27 November), the OPEC+ result (29 November) or Japan's intervention figure for 29 October to 26 November. The Desk must check all three before publishing, because each touches a calendar row or a new prediction.

Status: complete. 14 blocking points.
