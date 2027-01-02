# Round 26 court: the Desk audits itself

Court and completeness auditor, Round 26, 2026-12-24, plan version 5.4. Inputs: round26/FRAME_R26.md, lanes round26/lanes/R26A-rule.md and R26B-forks.md, the blind pack round26/blind/FACTS.md and RULE.md, the blind estimates EST-1.md, EST-2.md and EST-3.md, round26/REVIEW_R26.md (RV-01 to RV-34, verifier and red team combined, two blocks), round3/scen.json, round26/curiosity/CURIOSITY.md part 1 and C-E.md, PLAN.md sections 4.3, 4.4, 4.5 (overcorrection guard) and 8.6, round1/debates/Db-us-strategy-reserves.md section 6.3 (Db-09, the Desk's own scenario definitions), vault/rules.json, vault/decisions.jsonl (D-27-12), round28/FRAME_R28.md, REDTEAM_R28.md and VERIFY_R28.md (round28/DEBATE_R28.md does not exist yet), and round25/DEBATE_R25.md, FINAL_R25.md and round27/FINAL_R27.md as format examples.

General education, not advice.

## 0. What the court checked itself

- Gold today (RV-06). The court opened the Reuters report carried by Khaleej Times on 21 December 2026: spot gold 3,625.57 dollars an ounce at 16:48 GMT, down 0.9%, session low 3,612.89 (lowest since 2 December), February futures 3,639.30, gold "about 35% below its record peak of around 5,595" in January, and the 10-year Treasury yield "above 5%". This matches the blind estimators' range (about 3,630 to 3,731) and the verifier. The Desk's own ledger has the peak near 5,608 (DCA-36). The court uses "about 35% below the January peak" in cards and keeps both peak figures in the Vault.
- Gold's share of reserves today. Court arithmetic on the verifier's basis (RV-05): about 33,000 tonnes held by countries (memory in R26A, not verified) times 3,625.57 dollars, over that value plus COFER total reserves of about 13.06 trillion dollars (2026 Q3), gives 22.8%. The 30% line sits at about 5,275 to 5,310 dollars at today's reserves, a rise of about 46%.
- Fork arithmetic recomputed: F1 2 x 0.12 / 0.88 = 0.2727, F2 2 x 0.09 / 0.91 = 0.1978, F13 0.0081, F11 0.0761 the other way, net 0.4025 toward S1. C7 hazard 1 minus 0.98 to the 18th = 30.5%. Blind means recomputed (section 4). All match the lanes and the verifier.
- History counts under the Desk's one-sign reading recomputed from the R26A section 2 table: 6 of 28 windows (1971 to 1972, 1973 to 1974, 1975 to 1976, 1977 to 1978, 1979 to 1980, 1985 to 1986), 5 of 6 in 1971 to 1982, 1 of 22 since 1983. The count holds without letting one event fill both a stress slot and an arrangement slot: 1971 to 1972 has the gold window (N1) and the wage and price controls (C), 1977 to 1978 has core inflation (B) and the rescue package (N2).
- Episode counts on the court's narrow list (section 1, ruling on RV-18): 12 of 28, 6 of 22 since 1983 (1985 to 1986 dollar fall, 1989 to 1990 core inflation at 4% or more for 24 months, 2007 to 2008 and 2009 to 2010 swap lines above 400 billion dollars, 2019 to 2020 Fed purchases and swap lines, 2021 to 2022 inflation and negative real rates). 2023 to 2024 drops out (one 5.3 basis point tail, under the new tail line) and 1989 to 1990 comes in (RV-20).
- Round 28. round28/DEBATE_R28.md does not exist. Its lane proposes C-R28-1 to C-R28-3 on the debt limit, and its verifier and red team ask for changes (a 1979 caveat, a split of the payment rule, a symmetric rule for a clean deal). The court therefore keeps the debt-limit rules here generic (section 6 (e), DL-1 and DL-2) and leaves the exact wording to Round 28.
- Not checked by the court: Kalshi and Polymarket prices (taken from R26B), the 1913 to 1970 regime-break estimate in RV-13 (the verifier's rough figure, not recomputed by anyone), the Supreme Court docket on Fed governor removal (not in the stack), and the 33,000 tonne figure.

## 1. First ruling: which event did the Desk's 22 price? (RV-10, block)

**Ruling: the 22 priced the Desk's own one-sign event, not the strict two-sign test.**

The Desk's words in Db-09 (Round 1, section 6.3): "Fiscal dominance shows up as a crisis or overt repression first (forced Fed yield control, inflation well above target for years, a failed auction or reserve-holder run), and a new arrangement follows." That is one stress sign plus a new arrangement. Its H0 reason says "a bond-market accident that forces the Fed to act is not a tail event. But a reset to a new system inside two years is, which caps S4." So the Desk did not price a stress episode alone, and it did not price two stress signs. It priced a crisis followed by a new arrangement. R26A's two-sign test is stricter than that.

Consequences.
1. The resolution test for the S4 regime is: at least one new-arrangement item (N1 to N6) and at least one stress sign (A to E, with B2), inside the last 24 months of the horizon. One event may fill both slots only when it is a yield cap or a Treasury and Fed accord (A and N5), because the Desk named "forced Fed yield control" as both the crisis and the arrangement.
2. The two-sign test stays as a sensitivity column. A "stress regime" line (three or more of A to E, no arrangement needed, RV-11) is printed beside it.
3. The fair history comparison for the 22 is 6 of 28 windows (21%), 5 of 6 in 1971 to 1982, and 1 of 22 since 1983 (5%, about 8% with add-one smoothing), not "0 of 22".
4. The "S4 episode occurs" line (30 in Db-09) is read against a narrow list that matches the Desk's words "a crisis or overt repression": any of A to E, or Fed swap lines at 400 billion dollars or more (RV-18).
5. The comparison "22 against 0 of 22" in R26A section 4 point 1 is withdrawn. On the right reading the 22 is still well above the modern rate and close to the full 1971 to 2025 rate.

## 2. Rulings on the 34 review findings

34 findings, 34 rows. Counts: accept 28, accept in part 6, reject 0.

| item | severity | ruling | reason |
|---|---|---|---|
| RV-01 | fix | accept | The 0.051 came from reading P5-19's 1 as 100%. The right figure is 0.014 (27 items). FRAME_R26 and CURIOSITY part 1 get a correction note from the applier. The scoring tool should flag any Desk value of 0 or 1 for a human look (assigned, tools are not edited by the court) |
| RV-02 | fix | accept | M7 reads "largest fall 9.7% (13 Jan 2025 to 29 Jan 2026), up 7.1% since, net minus 2.8%". Status "well inside" stands. EST-1's S2 step that used the 4.7% gets less weight (section 4) |
| RV-03 | nit | accept | Row 2025 prints the M7 reading, 8.4%, with 6.7% as a note |
| RV-04 | nit | accept | "Since 1983: 0 of 22 strict, 6 of 22 loose" |
| RV-05 | fix | accept | One denominator for history and resolution: COFER total reserves plus WGC official tonnes at the LBMA price. The 30% line is stated as a price range, about 5,300 to 5,650 dollars at today's reserves |
| RV-06 | fix | accept | Court read of 21 Dec (section 0): about 3,626 dollars, M3 about 23%, so S2-1 needs a rise of about 46% by end 2028. Added to the "rule now" table. EST-1's S2 step is treated as built on a stale level |
| RV-07 | nit | accept | Debt subject to the limit 40,666.3 billion against a limit of 41,104.0 billion on 21 Dec, headroom 437.7 billion. Correct FACTS.md for any future blind run |
| RV-08 | fix | accept | Reworded: the Desk has no print below 2 and no per-meeting hazard for C7. F8 booked on reading B (0.01). Any per-period probability under 2 is written with one decimal |
| RV-09 | fix | accept | M8 is measured on flows (12-month net foreign official sales over holdings at the start), not on holdings at market value. 2021 to 2022 gets a note: holdings fell 13.5% at market value, mostly price. No label changes |
| RV-10 | block | accept | Section 1. The 22 priced the one-sign event. Block resolved |
| RV-11 | fix | accept in part | Keep the arrangement gate, because the Desk's own definition has one. Print a "stress regime" line beside the label. Add the Fed governance item (RV-24) and general wartime controls (RV-25) to the list. Reserve freezes on named states and conditional swap lines stay with the club tag, not the arrangement list, because they are the club dollar working, not a reset |
| RV-12 | fix | accept | Written into the rule: one event fills both a stress slot and an arrangement slot only for A and N5. The two-sign count without double counting is 2 of 28 (1973 to 1974, 1979 to 1980). The one-sign count stays 6 of 28 either way |
| RV-13 | fix | accept in part | The court uses the long-record rate (about 8% to 10% a window since 1913) as one input, marked as the verifier's estimate. The 1913 to 1970 pass is assigned to the next history pass, not done here. The 1983 rate is treated as conditional on the present regime holding |
| RV-14 | fix | accept in part | True that counts depend on where the windows start. The rerun on even-year and rolling windows is assigned. Until then the court treats the history counts as a range, not a point |
| RV-15 | fix | accept in part | A "contested" record is added when a disputed item would change the label, with both labels written down. Scoring still uses the "when in doubt, it does not count" rule, so the Brier has one outcome. S1 is reported with and without the rails tag. The order S3, S4, S2 stays |
| RV-16 | fix | accept | C2 means a new freeze inside the window. C2b, a freeze of 50 billion dollars or more still in force, is recorded but is not one of the three checks. The tag stays a tag in H0 |
| RV-17 | fix | accept | S2-1 uses the average of M3 at the last four quarter-ends of the window. Tonnes at a fixed price are printed beside it |
| RV-18 | fix | accept | The Desk's "S4 episode occurs" is read against the narrow list (section 1). Ratio rechecked: 6 of 12 episodes were regimes on the Desk's reading, 1 of 6 since 1983 |
| RV-19 | nit | accept | Tail line: one 10-year or 30-year tail of 6.0 basis points or more, or two of 5.0 or more within three months. The judge names the when-issued source and, where two sources differ, the smaller tail counts |
| RV-20 | fix | accept | Stress sign B2 added: core CPI at or above 4.0% for 24 consecutive months. It matches the Desk's words "inflation well above target for years". No strict label in history changes |
| RV-21 | nit | accept | Added to A: a standing Fed facility that buys coupon Treasuries at a published price or yield |
| RV-22 | fix | accept | The debt-limit payment rule is resized to the rule (DL-1): 3 points for a short delay, 8 for a longer miss, 10 more if an arrangement item follows within six months |
| RV-23 | fix | accept in part | The strict path is written down (DL-1). Prereg items on the X-date bill kink and on a deal before 1 August 2027 are left to Round 28, which is registering debt-limit predictions, so that the Desk does not register the same event twice |
| RV-24 | fix | accept | N6 added: a court ruling or law that ends for-cause protection for Fed governors, or adds fiscal or financing aims to the Fed's mandate |
| RV-25 | fix | accept | The court picks the direction: in H0, 1 point from S1 to S4 (a short-run run to the dollar offsets most of the risk), in H1, 1 point from S1 to S2 (the 2022 freeze precedent for neutral reserves). N4 now includes wartime capital or payment controls applied to foreign holders in general. p is court-set and wider than the invasion market |
| RV-26 | fix | accept | Hormuz booked continuously: about 19 points of market move times a closed-minus-open gap of 5 to 10 points gives 1 to 2 points. The court books 1.5 from S1 to S4 in H0 |
| RV-27 | fix | accept | Cook credit is 0, because the forward line rose. A market under 10,000 dollars traded is no evidence. N6's p is court-set |
| RV-28 | fix | accept | The collapse-call table measures one genre. It is kept out of future blind packs until a matched sample of mainstream stress and calm calls is graded the same way (assigned). The court gives it no weight in the odds |
| RV-29 | block | accept | The blind mean is one input with R26A, not a second witness (section 4). Next blind run: rule section 1 only, raw window data without labels or era splits, and a fact pack that keeps the Desk's risk reasons with the odds removed. Block resolved |
| RV-30 | fix | accept | The three estimates are reported as one estimate with a persona range. Web queries are logged next time, and one estimator from a different model family or a human is added |
| RV-31 | nit | accept | Block the Desk's own domains in blind runs and log queries |
| RV-32 | fix | accept | The odds move in a step, about half the gap in H0 and a third in H1 and H2, with a written floor of 12 for H0 S4 while the debt limit and the Fed's legal status are open. The H0 label is registered as a prediction (P26-01) |
| RV-33 | nit | accept | Automatic booking of a no-break leg only when p comes from a market with at least 100,000 dollars traded or is set by the court |
| RV-34 | fix | accept in part | A loose S3 path is added: a non-state unit defined in kWh or compute units settles 5% or more of measured machine-to-machine payments. It counts for loose S3 only. It does not change the strict label or the odds, because no such measure exists yet |

## 3. Rulings on the lane proposals

| proposal | source | ruling | reason |
|---|---|---|---|
| The resolution rule for S1 to S4 | R26A section 1 | accept in part | Adopted as a proposal for PLAN 4.4 with the court's changes: the one-sign S4 regime test (section 1), B2, A widened, N4 widened, N6 added, M3 on one denominator and a four-quarter average, M8 on flows, the 6 basis point tail line, the narrow episode list, the contested record. Owner approval needed (section 6) |
| History table, 28 windows | R26A section 2 | accept with fixes | Counts stand as computed under the two-sign test (24 S1, 4 S4). The court adds the one-sign column (6 of 28) and the narrow episode column (12 of 28). Row fixes from RV-02, RV-03, RV-09 |
| Split S3 into S3a energy and S3b compute | R26A 1.4 | accept | Two labels always. One odds line while S3 is 3 or less, split when it is more. H2 S3 is 8, so it is printed as S3a 5 and S3b 3 (the blind estimators and reader B put energy ahead, because a compute unit needs an index rule) |
| No fifth scenario, club dollar as a tag | R26A 1.7 | accept | On every headline measure a club dollar looks like S1. The tag already holds today. H0 tag at end 2028: 80 (blind 78, 80, 97, the high one counts the 2022 freeze, which no longer passes C2). S1-open and S1-club for H1 and H2 adopted in principle. Numbers wait for a lane on curiosity question 9 |
| Rails tag (500 billion dollars of dollar tokens) | R26A 1.7 | accept | Recorded, never changes the label |
| Conditional line "given an episode, still S4 at the end" | R26A section 4 point 7 | accept | On the new numbers: 15 over 33, about 45% (history 50% overall, 17% since 1983) |
| Fork ledger bookings, sized rules | R26B 2.1 | accept | 0.40 points from S4 to S1 in H0, booked |
| Hormuz imputed size 2 | R26B F14 | accept in part | Booked at 1.5, the centre of the fair range (RV-26) |
| Cook imputed credit plus 0.09 | R26B F15 | reject | The forward line rose (RV-27). Booked 0 |
| One decimal in the booking ledger | R26B 2.4 point 5 | accept | The scorekeeper keeps one decimal. scen.json still prints whole numbers |
| N1 Hormuz reopening by 1 July 2027 | R26B section 3 | accept | Deep market (about 1.76 million contracts). Registered after today's 1.5 booking, p 0.155 |
| N2a debt-limit bill kink | R26B section 3 | accept in part | Becomes DL-2: the kink alone is a watch flag, a lasting 1 point needs a rating cut within 60 days. Generic until Round 28 finalises |
| N2b debt-limit payment, 10 points | R26B section 3 | accept in part | Becomes DL-1 with three legs sized to the rule (RV-22). Generic until Round 28 finalises |
| N3 AI and data-centre lending | R26B section 3 | accept | Court sets p 0.25 for the first leg (between the CoreWeave market floor of 0.195 and reader B's 0.30) and 0.08 for the second leg |
| N4 Fed bill buying while raising rates | R26B section 3 | accept in part | Court sets p 0.20. A condition added so it fits Round 28's meter: it counts only when SOFR minus the rate on reserves averaged 0 or less in the quarter of the purchases. Buying to end a repo squeeze is reserve management and moves nothing |
| N5 Taiwan | R26B section 3 | accept in part | Direction set by the court (RV-25): H0 1 point to S4, H1 1 point to S2. p 0.04 a half-year, court-set |
| N6 Fed independence in court or law | R26B section 3 | accept in part | Split. N6a (ruling or law ending for-cause protection, or new fiscal aims): 5 points, because under the one-sign test it is itself an arrangement item and only one stress sign is then needed. N6b (a removal in force with protection intact): 1 point. Court-set p 0.08 and 0.12 |
| N7 Malaysia under US licence conditions | R26B section 3 | accept | p 0.15 court-set |
| N8 China truce cliff, 10 January 2027 | R26B section 3 | accept in part | Resized from 2 to 1 point: a lapse fires no stress sign or arrangement item under the rule, it only raises the risk of one |
| N9 A first test for S3 | R26B section 3 | accept | p 0.05 |
| Automatic booking without a court sitting, cap 6 points a quarter | R26B section 3 | accept with RV-33 | Only with a deep market or a court-set p |
| A sized rule toward S2 | court, answering R26B 2.4 point 4 (rules lean one way) | new | N10 added (gold at the 30% line at a 2027 quarter-end with buying of 500 tonnes) |
| Scorecards, Unseen links, topics never predicted | R26B section 4 | accept | The scorekeeper owns the Unseen reveal calendar from now. The cheapest next step is China's customs tables by origin (four links at once). H3-02 L4 recorded as provisionally right |

## 4. Weighing the blind estimates (knowing RV-29 and RV-30)

Blind means (strict two-sign reading, each row sums to 100):

| horizon | S1 | S2 | S3 | S4 | loose episode |
|---|---|---|---|---|---|
| H0 | 89.2 (85 to 94) | 5.3 (3 to 8) | 0.5 (0 to 1) | 5.0 (3 to 6) | 44.3 (43 to 45) |
| H1 | 76.8 (75.5 to 79) | 11.3 (10 to 12) | 1.5 (0 to 2.5) | 10.3 (9 to 12) | 83 (80 to 90) |
| H2 | 60.3 (57 to 66) | 21.3 (18 to 25) | 4.3 (2 to 6) | 14.0 (11 to 18) | 94 (92 to 97) |

How the court uses them.
1. One voice, not three. The pack carried R26A's base rate and its verdict, and dropped the Desk's risk reasons. The three started from 86/14 or 92/7 and moved 3 to 6 points. Their S4 spread is 3 points. So the blind mean and the R26A history are averaged into one outside view, not stacked.
2. Translated to the Desk's reading. They priced the two-sign test. In history the one-sign count is 1.5 times the two-sign count (6 against 4). The court scales their S4 by 1.5: H0 7.5, H1 15.5, H2 21.
3. The stale gold step. EST-1's S2 of 8 leaned on "about 25%, briefly past 30%". On today's level its own logic gives about 5, like EST-2. The court uses an H0 blind S2 of 4.3 (5, 5, 3).
4. The episode line. Their 43 to 45 is on R26A's wide list (any 5 basis point tail, swap lines from 200 billion). On the narrow list, removing tail-only and small swap paths (EST-2's plus 6 and part of plus 2), the court reads about 36.

## 5. The odds

### 5.1 Method
Inside view: the Desk's own rules and earlier court notes, booked. Outside view: for S4, the average of the history anchor and the scaled blind number. For S2 and S3, the blind number alone, because history has zero events in either class and so gives no anchor. History anchor for S4 on the Desk's reading: since 1983 with add-one smoothing (1 + 1) / (22 + 2) = 8.3% (weight 0.5), the long record since 1913 about 9% (weight 0.3, the verifier's estimate), 1971 to 2025 6 of 28 = 21.4% (weight 0.2). Anchor = 4.17 + 2.70 + 4.29 = 11.2.

Weights. H0: inside 0.4, outside 0.6, about half the gap as the review advised, held back by the overcorrection guard (PLAN 4.5) and by the dated tails. H1 and H2: inside two thirds, outside one third, because over 9 and 24 years the pre-1983 record and the tails the modern record cannot see weigh more.

### 5.2 H0 (end 2028), from 62/15/1/22
Step 1, inside view.
- Sized rules that passed (F1, F2, F11, F13): 0.40 from S4 to S1.
- Cook (F15): 0 (RV-27).
- Hormuz (F14): 1.5 from S1 to S4 (RV-26).
- Round 27 note (D-27-12): about 1 point from S2 to S1 (the biggest oil trade outside the dollar shrank by enforcement).
- Result: S1 62 + 0.40 - 1.5 + 1 = 61.9, S2 15 - 1 = 14, S3 1, S4 22 - 0.40 + 1.5 = 23.1.

Step 2, outside view. S4 = (11.2 + 7.5) / 2 = 9.3. S2 = 4.3. S3 = 0.5. S1 = 100 - 9.3 - 4.3 - 0.5 = 85.9.

Step 3, combine at 0.4 and 0.6.
- S4 = 0.4 x 23.1 + 0.6 x 9.3 = 9.24 + 5.58 = 14.8, printed 15.
- S2 = 0.4 x 14 + 0.6 x 4.3 = 5.6 + 2.6 = 8.2, printed 8.
- S3 = 0.4 x 1 + 0.6 x 0.5 = 0.7, printed 1 (the Desk does not print 0 for a live path).
- S1 = 0.4 x 61.9 + 0.6 x 85.9 = 76.3, printed 76 so the row sums to 100.

Step 4, floor for the live tails inside the window. The court sums the paths it can name on the one-sign test: a debt-limit late payment followed by an arrangement item (about 1.5), a law or ruling on Fed governors plus one stress sign (about 2.5), a yield cap or accord, which passes alone (about 2.5), a dollar run with a fee on foreign holders or a G7 deal (about 1.5), an oil-driven inflation path with an arrangement (about 1), and other paths (about 3 to 4). Total about 12 to 13. The floor for H0 S4 is 12 until the debt limit is raised or suspended past 2028 and the Fed's legal question is settled. 15 is above the floor.

Check against the two-sign reading: about 10, the review's figure, inside the blind range scaled for the dated tails.

Move: S1 plus 14, S2 minus 7, S3 0, S4 minus 7. New H0: 76/8/1/15.

### 5.3 H0 "S4 episode occurs", from 30
On the narrow list (section 1). History: since 1983 with smoothing (6 + 1) / (22 + 2) = 29.2% (weight 0.7), 1971 to 2025 12 of 28 = 42.9% (weight 0.3), anchor 33.3. Blind on the narrow list about 36. Outside view (33.3 + 36) / 2 = 34.7. Combine: 0.4 x 30 + 0.6 x 34.7 = 32.8, printed 33. The live watch items (TIC official selling near the 10% line on flows, long yields above 5% on 21 December, the debt limit) agree with a small rise. The regime-to-episode ratio falls from 73% (22 over 30) to 45% (15 over 33), which answers R26A's point that the old pair implied a 1970s ratio.

H1 (45) and H2 (55) episode lines are not ruled this round. Flag: on the narrow list the modern rate of about 27% a window implies about 66% over three and a half windows and about 90% over seven and a half. The next scenario round should rule on them.

### 5.4 H1 (end 2035), from 44/23/3/30
Inside view: F8 on reading B (0.01) and F10 (0.03), about 0.04 toward S1, too small to change a whole number. Outside view: S4 (11.2 + 15.5) / 2 = 13.3, S2 11.3, S3 1.5, S1 73.9.
- S4 = 2/3 x 30 + 1/3 x 13.3 = 24.4, printed 24.
- S2 = 2/3 x 23 + 1/3 x 11.3 = 19.1, printed 19.
- S3 = 2/3 x 3 + 1/3 x 1.5 = 2.5, printed 3.
- S1 = 2/3 x 44 + 1/3 x 73.9 = 54.0, printed 54.
New H1: 54/19/3/24.

### 5.5 H2 (end 2050), from 31/28/10/31
Outside view: S4 (11.2 + 21) / 2 = 16.1, S2 21.3, S3 4.3, S1 58.3.
- S4 = 2/3 x 31 + 1/3 x 16.1 = 26.0, printed 26.
- S2 = 2/3 x 28 + 1/3 x 21.3 = 25.8, printed 26.
- S3 = 2/3 x 10 + 1/3 x 4.3 = 8.1, printed 8 (S3a energy 5, S3b compute 3).
- S1 = 2/3 x 31 + 1/3 x 58.3 = 40.1, printed 40.
New H2: 40/26/8/26.

### Scenario odds

```json
{
 "H0": {"S1": 76, "S2": 8, "S3": 1, "S4": 15},
 "H1": {"S1": 54, "S2": 19, "S3": 3, "S4": 24},
 "H2": {"S1": 40, "S2": 26, "S3": 8, "S4": 26},
 "why": [
  "Round 26 court: the Desk's 22 for a disorderly reset meant one stress sign plus a new arrangement, so it is now scored on that test, not the stricter two-sign test.",
  "On that test history gives 6 of 28 two-year windows since 1971, but only 1 of 22 since 1983 (the 1985 Plaza deal).",
  "Three blind forecasters gave S4 3 to 6 on the stricter test, but they read the lane's history and count as one voice, so the court averaged them with history into one outside view.",
  "The Desk's own rules moved S4 up about 1.1 points, mostly because the market chance of normal Hormuz traffic before 2028 fell from about 48% to about 29%.",
  "H0 is 0.4 inside view plus 0.6 outside view: S4 0.4 x 23.1 + 0.6 x 9.3 = 14.8, so 15, kept above a floor of 12 for the debt limit, the Fed's legal status and Hormuz.",
  "S2 falls to 8 because the neutral layer needs flow and price together: buying is above 500 tonnes a year but gold is about 35% below its January peak and near 23% of reserves.",
  "H1 and H2 move one third of the way to the outside view, because long horizons hold tails the modern record cannot see.",
  "H2 S3 of 8 is energy 5 and compute 3. The H0 chance of at least one stress episode is 33 on the Desk's narrow list, up from 30."
 ]
}
```

The odds move under the Desk's current rules (R-7MOVES overcorrection guard, R-MARKET-ODDS, R-INDEPENDENCE). They do not wait for the owner's approval of the scoring rule. If the owner rejects the one-sign test and adopts the two-sign test, H0 S4 should be about 10 and S1 about 81, and the court will rule again.

## 6. Proposed rule (owner approval needed)

### Proposed rule (owner approval needed)

Proposed text for PLAN section 4.4, after the one-line scenario list, as "4.4a Resolution rule (Round 26 proposal, version 5.4)". It is a Level 1 Rulebook change. It is not in force until the owner approves it. Until then the court uses it to state what its odds mean, and scores nothing under it.

> **4.4a How the Desk decides which scenario came true.**
>
> **When.** H0 ends 31 December 2028, H1 31 December 2035, H2 31 December 2050. Read the data on 31 January after the end, or 15 February if the World Gold Council full-year report is late. Every test looks only at the last 24 months of the horizon. Level tests use the latest value published by the read date. Only free public data. Two judges apply the rule. If they disagree on an item, it does not count, and the dispute is written down. If a disputed item would change the label, the record says "contested" and names both labels.
>
> **Measures.** M1 dollar share of allocated reserves (IMF COFER, latest quarter). M2 dollar share of FX turnover (BIS, latest survey). M3 gold share of reserves: official tonnes (WGC) times the LBMA PM price, over that value plus COFER total reserves, plus any Bitcoin a G20 central bank or finance ministry reports in its official reserve assets. One denominator for history and resolution. M4 central bank net gold buying (WGC, with unreported buying), average over the window. M5 US core CPI year on year (BLS). M6 effective fed funds minus M5. M7 broad dollar index (Fed), largest peak-to-trough fall. M8 net foreign official sales of Treasuries over 12 months (TIC flows) as a share of holdings at the start. M9 Fed swap lines outstanding (H.4.1), peak. M10 Treasury payments and auctions. M11 Fed, Treasury, court, Congress and G7 acts, checked against closed lists. M12 physical-unit money.
>
> **S1 dollar extension.** Core: M1 at or above 50% and at least twice the next currency. S1 is the label when no other test passes and the core holds. Grade strong or weak (M2 at or above 80%, dollar part of reserves larger than the gold part). Tags, never the label: rails (dollar stablecoins plus tokenized Treasury funds at 500 billion dollars or more, 90% in dollars) and club (two of: C1 two or more new US dollar or chip access tools with non-monetary conditions, C2 a new freeze of the official reserves of a state holding 50 billion dollars or more, C3 the Fed's standing swap list at five or fewer while new lines go through the Exchange Stabilization Fund with conditions). A freeze still in force is recorded as C2b, outside the count.
>
> **S2 neutral reserve layer.** S2-1 the average of M3 at the last four quarter-ends at or above 30%. S2-2 M4 at or above 500 tonnes a year. S2-3 M1 fell 3 points or more over the window, or the gold part of reserves is at least the dollar part. S2-4 a G20 central bank or finance ministry reports Bitcoin as a reserve asset, or a documented state-to-state settlement of 1 billion dollars or more in gold or Bitcoin. Strict: S2-1, S2-2 and one of S2-3 or S2-4. Loose: S2-2 and one other.
>
> **S3 energy or compute standard.** S3-1 a G20 government or central bank issues debt, sets a tax or pays in a physical unit (kWh, S3a, or a defined compute unit, S3b), with the payout defined in the unit. S3-2 at least 5% of a trade flow of 100 billion dollars a year, or of measured machine-to-machine payments, settled in such a unit. S3-3 claims in such units reach 1% of a G20 economy's credit. S3-4 a G20 central bank accepts such claims as collateral valued in the unit. Strict: S3-1 and S3-2 or S3-3. Loose: any two, or a non-state kWh or compute unit that settles 5% or more of measured machine-to-machine payments. Dollar loans secured on power plants, data centres or chips are S1 evidence. One odds line for S3 while it is 3 or less, split into S3a and S3b above that.
>
> **S4 disorderly reset.** Stress signs inside the window: A yield control (a numeric Fed cap or target on a Treasury yield of 1 year or longer, a written Treasury and Fed accord giving the Treasury a say over rates or the balance sheet, or a standing Fed facility that buys coupon Treasuries at a published price or yield). B core CPI at or above 5.0% for 12 consecutive months. B2 core CPI at or above 4.0% for 24 consecutive months. C M6 at or below minus 3.0 for 12 months, or mandatory national wage and price controls, or mandatory credit controls. D any missed or late payment on a Treasury security, any auction not fully sold, one 10-year or 30-year auction tail of 6.0 basis points or more or two of 5.0 or more within three months (the judge names the when-issued source, the smaller tail counts when sources differ), or Fed purchases of 500 billion dollars or more of Treasuries in four weeks to restore market function. E M7 falls 20% or more, or M8 reaches 10%, or the US borrows foreign currency or draws on the IMF to defend the dollar, or suspends convertibility under pressure. F (episode list only) M9 peaks at 400 billion dollars or more.
> New arrangement, closed list: N1 a change to the dollar's legal anchor or exchange regime. N2 a written G5, G7 or G20 agreement that sets or moves the dollar's rate, or a joint intervention plan. N3 the Fed drops its main target or framework under inflation or dollar pressure. N4 new taxes, fees or capital controls on foreign holders of US assets in general or on US capital flows, including wartime capital or payment controls applied to foreign holders in general (sanctions on named states count for the club tag only). N5 stress sign A. N6 a court ruling or law that ends for-cause protection for Fed governors, or adds fiscal or financing aims to the Fed's mandate.
> **S4 regime:** at least one N item and at least one of A to E. One event fills both slots only for A and N5. Printed beside it: the two-sign test (one N item and two of A to E) and the stress regime line (three or more of A to E, no N item).
> **S4 episode (for the "S4 episode occurs" line):** any of A to E, or F, at any time in the horizon.
>
> **One label.** Test S3, then S4, then S2. The first that passes is the label. If none passes and the S1 core holds, S1. If the S1 core fails, the scenario with the largest share of its own conditions met, ties to S1. Do the same with the loose tests for the loose label.
>
> **Scoring.** The dominant-regime odds are scored with the multi-class Brier score on the label. The "S4 episode occurs" odds are scored with the Brier score on the episode list. The label for each horizon is registered as a prediction when the odds are set. The booking ledger keeps one decimal, and every conditional rule has a break leg and a no-break leg sized so that the expected move is zero.
>
> **History.** The rule is applied to every two-year window it can reach and reported for three periods (1913 to 2025, 1971 to 2025, 1983 to 2025) and for two window phases (odd-year and even-year starts). As of Round 26: 1971 to 2025, S4 regime 6 of 28, two-sign 4 of 28, episode 12 of 28, S2 and S3 0 of 28.

## 7. Vault entries

### (a) Decision lines for vault/decisions.jsonl

```
{"id": "D-26-01", "date": "2026-12-24", "round": "26", "decision": "RV-10 ruling: the Desk's H0 S4 of 22 priced its own one-sign event from Db-09 (a crisis or overt repression first, then a new arrangement), not R26A's two-sign test. The S4 regime test is one arrangement item (N1 to N6) plus one stress sign (A to E with B2) in the last 24 months, one event filling both only for A and N5. The two-sign test and a stress regime line are printed beside it. The 'S4 episode occurs' line is read against a narrow list: any of A to E, or Fed swap lines at 400 billion dollars or more", "why": "Db-09 names one crisis sign and then a new arrangement, and its H0 reason calls a bond accident not a tail but a reset to a new system a tail. Scoring the 22 against a stricter event would compare two different things. On the right reading history gives 6 of 28 windows and 1 of 22 since 1983", "rules": ["R-PREREG", "R-7MOVES", "R-DECISION-STAMP"], "plan_version": "5.4", "scope": ["scenario", "prediction"], "inputs": ["RV-10", "RV-11", "RV-12", "RV-18", "R26A-27", "R26A-28", "Db-09"], "revisit_if": "The owner rejects the one-sign test in the proposed PLAN 4.4a, or a second judge applying the rule to 1971 to 2025 gets a different one-sign count"}
{"id": "D-26-02", "date": "2026-12-24", "round": "26", "decision": "Treat the three blind estimates as one estimate with a persona range, averaged with the R26A history into one outside view, not stacked as independent support. Scale their S4 by 1.5 to the one-sign reading. Use an H0 blind S2 of 4.3 because EST-1 used a stale gold level. Next blind run: rule section 1 only, raw window data without labels or era splits, a fact pack that keeps the Desk's risk reasons with the odds removed, logged web queries, the Desk's own domains blocked, and one estimator from a different model family or a human", "why": "The pack copied R26A's base rate and verdict and dropped the Desk's risk reasons. All three started from that base rate and their H0 S4 spread is 3 points. They are similar models reading the same pack and web pages", "rules": ["R-INDEPENDENCE", "R-LADDER"], "plan_version": "5.4", "scope": ["scenario", "court"], "inputs": ["RV-06", "RV-29", "RV-30", "RV-31", "EST-1", "EST-2", "EST-3"], "revisit_if": "A properly blind re-run gives H0 S4 outside 5 to 20 on the one-sign reading"}
{"id": "D-26-03", "date": "2026-12-24", "round": "26", "decision": "H0 (end 2028) odds move from S1 62, S2 15, S3 1, S4 22 to S1 76, S2 8, S3 1, S4 15. Inside view 61.9/14/1/23.1 (sized rules 0.40 to S1, Hormuz 1.5 to S4, Cook 0, Round 27 note 1 from S2 to S1). Outside view 85.9/4.3/0.5/9.3. Weights 0.4 and 0.6. Floor of 12 on H0 S4 while the debt limit and the Fed's legal status are open", "why": "On the Desk's own reading history since 1983 gives about 8% a window, the long record about 9%, and the blind estimate scaled to that reading about 7.5. The Desk's own rules moved S4 up a little. Strict S2 needs gold up about 46% with buying and a 3-point fall in the dollar share, a single-digit joint chance. The overcorrection guard and three dated tails inside the window hold the move to about half the gap", "rules": ["R-7MOVES", "R-INDEPENDENCE", "R-MARKET-ODDS", "R-DATED"], "plan_version": "5.4", "scope": ["scenario"], "inputs": ["D-26-01", "D-26-02", "D-26-07", "D-27-12", "RV-06", "RV-13", "RV-26", "RV-27", "RV-32", "R26B-17", "R26B-18", "P26-001"], "revisit_if": "A late Treasury payment, a yield cap or accord, a ruling or law on Fed governor tenure, Hormuz reopening, gold's share of reserves at 30% on any quarter-end, or the owner choosing the two-sign test"}
{"id": "D-26-04", "date": "2026-12-24", "round": "26", "decision": "H0 'S4 episode occurs' moves from 30 to 33 on the narrow list. The regime to episode ratio falls from 73% to 45%. H1 (45) and H2 (55) episode lines are not ruled and are flagged, because the modern narrow rate implies about 66 and 90", "why": "History on the narrow list: 6 of 22 since 1983 (29% smoothed) and 12 of 28 since 1971. Blind on the narrow list about 36. Combined at 0.4 inside and 0.6 outside gives 32.8", "rules": ["R-7MOVES", "R-PREREG"], "plan_version": "5.4", "scope": ["scenario"], "inputs": ["D-26-01", "RV-18", "RV-19", "RV-20", "EST-1", "EST-2", "EST-3"], "revisit_if": "Any item on the episode list fires, or the next scenario round rules on the H1 and H2 episode lines"}
{"id": "D-26-05", "date": "2026-12-24", "round": "26", "decision": "H1 (end 2035) odds move from S1 44, S2 23, S3 3, S4 30 to S1 54, S2 19, S3 3, S4 24, one third of the way to the outside view (S4 13.3, S2 11.3, S3 1.5)", "why": "Over nine years the pre-1983 record and tails the modern record cannot see (Fed turnover, the trust fund date, debt repricing) weigh more, so the move is a third, not a half", "rules": ["R-7MOVES", "R-INDEPENDENCE"], "plan_version": "5.4", "scope": ["scenario"], "inputs": ["D-26-01", "D-26-02", "RV-32", "R26B-19"], "revisit_if": "Any H1 conditional rule breaks (C4, C7, N4, N5, N6, N7, N9), or a COFER print below 54% (C5)"}
{"id": "D-26-06", "date": "2026-12-24", "round": "26", "decision": "H2 (end 2050) odds move from S1 31, S2 28, S3 10, S4 31 to S1 40, S2 26, S3 8, S4 26, one third of the way to the outside view. S3 is printed as S3a energy 5 and S3b compute 3", "why": "Same method as H1. S3 passes 3, so it is split as the rule says. Energy leads because a kWh is a fixed unit with meters and a compute unit needs an index rule", "rules": ["R-7MOVES", "R-INDEPENDENCE"], "plan_version": "5.4", "scope": ["scenario"], "inputs": ["D-26-01", "D-26-02", "RV-34", "EST-1", "EST-2"], "revisit_if": "N9 breaks, or a G20 state pays or borrows in a physical unit"}
{"id": "D-26-07", "date": "2026-12-24", "round": "26", "decision": "Fork ledger bookings to 23 December 2026: sized rules 0.40 from S4 to S1 in H0, Hormuz booked continuously at 1.5 from S1 to S4, Cook at 0, F8 on reading B (0.01) and F10 (0.03) in H1. The scorekeeper keeps one decimal. A no-break leg is booked automatically only when p comes from a market with at least 100,000 dollars traded or is set by the court, and H0 automatic moves are capped at 6 points a quarter", "why": "The written rules alone justified a zero only because the one fork that broke had no size. The fair Hormuz size is 1 to 2 points (market move times the closed-minus-open gap). The Cook forward line rose, so a pass is no evidence. Thin markets can drift odds on noise", "rules": ["R-MARKET-ODDS", "R-LENS-PRICE-VENUE", "R-PREREG"], "plan_version": "5.4", "scope": ["scenario", "desk-price"], "inputs": ["RV-08", "RV-26", "RV-27", "RV-33", "R26B-1", "R26B-4", "R26B-5", "R26B-17", "R26B-18", "R26B-19"], "revisit_if": "The Hormuz before-2028 line trades above 0.40 again, or a Cook ruling arrives"}
{"id": "D-26-08", "date": "2026-12-24", "round": "26", "decision": "Register the conditional rules in section 7 (e): N1 Hormuz, DL-1 debt-limit payment and DL-2 bill kink (generic, Round 28 finalises), N3 AI lending, N4 Fed bills while raising, N5 Taiwan, N6a and N6b Fed independence, N7 Malaysia licences, N8 China truce cliff, N9 S3 test, N10 gold layer test. Each has a break leg and a no-break leg with a size and a p", "why": "Since October the Desk had no rules for the risks that grew most (the Iran blockade, the debt limit, AI credit, Fed bill buying, Taiwan, middle powers). Two-sided rules make the odds move on schedule whether or not anything happens. Sizes follow the one-sign rule", "rules": ["R-PREREG", "R-MARKET-ODDS", "R-7MOVES"], "plan_version": "5.4", "scope": ["scenario", "prediction"], "inputs": ["RV-22", "RV-23", "RV-24", "RV-25", "RV-33", "R26B-2", "R26B-8", "R26B-10", "R26B-14", "R26B-29"], "revisit_if": "Round 28 registers C-R28 debt-limit rules (they replace DL-1 and DL-2), or any rule breaks"}
{"id": "D-26-09", "date": "2026-12-24", "round": "26", "decision": "Propose PLAN 4.4a, the scenario resolution rule, for the owner's approval (section 6). Not in force. The court uses it to say what its odds mean but scores nothing under it until approved", "why": "A forecast that cannot be scored cannot teach the Desk. The rule is a Level 1 Rulebook change, which needs the owner", "rules": ["R-PREREG", "R-DECISION-STAMP", "R-RULE-SWEEP"], "plan_version": "5.4", "scope": ["scenario", "court"], "inputs": ["R26A-27", "RV-05", "RV-09", "RV-11", "RV-12", "RV-15", "RV-16", "RV-17", "RV-19", "RV-20", "RV-21", "RV-24", "RV-25", "RV-34"], "revisit_if": "The owner approves, rejects or changes the rule. On approval, add R-SCENARIO-RULE to vault/rules.json and run the rule-change sweep"}
{"id": "D-26-10", "date": "2026-12-24", "round": "26", "decision": "Scorecard corrections: the near-certain Brier is 0.014 (27 items), not 0.051, which came from reading P5-19's 1 as 100%. Uncertain 0.220 (31), all 0.124 (58). Against markets the Desk leads only because of one thin French market. The scoring tool should flag Desk values of 0 or 1, and any per-period probability under 2 is written with one decimal", "why": "Verifier recount of all prereg files matches R26B and tools/score_prereg.py", "rules": ["R-PREREG", "R-LADDER"], "plan_version": "5.4", "scope": ["prediction"], "inputs": ["RV-01", "RV-08", "R26B-20", "R26B-21", "R26B-22", "R26B-23", "R26B-24"], "revisit_if": "A rerun of tools/score_prereg.py on the same files gives other band scores"}
{"id": "D-26-11", "date": "2026-12-24", "round": "26", "decision": "No fifth scenario. Club dollar is a tag on S1 (C2 means a new freeze in the window, C2b a freeze still in force, outside the count), H0 tag at end 2028 80. S1-open and S1-club for H1 and H2 adopted in principle, numbers deferred to a lane on curiosity question 9. S3 is two labels, S3a energy and S3b compute, one odds line while 3 or less", "why": "A club dollar looks like S1 on every headline measure and already holds today. The difference matters most for states with no Fed swap line, such as Malaysia, so the tag is printed beside every S1 reading", "rules": ["R-LENS-SEAT", "R-LENS-ACTOR", "R-NEUTRAL"], "plan_version": "5.4", "scope": ["scenario"], "inputs": ["RV-16", "R26A-33", "EST-1", "EST-2", "EST-3"], "revisit_if": "The Fed adds standing swap lines beyond five, or a lane prices S1-club against S1-open"}
{"id": "D-26-12", "date": "2026-12-24", "round": "26", "decision": "Register four predictions: P26-01 H0 label S1 under the proposed rule (Desk 76), P26-02 at least one S4 episode on the narrow list in 2027 to 2028 (Desk 33), P26-03 LBMA gold PM at or above 5,300 dollars on the last London business day of 2028 (Desk 20), P26-04 COFER dollar share in 2028 Q3 at least 3.0 points below 2026 Q4, first prints (Desk 15)", "why": "None of the Desk's 127 predictions tested the scenario label, gold, or anything after 2028. These score the move itself and two legs of the S2 test", "rules": ["R-PREREG", "R-MARKET-ODDS"], "plan_version": "5.4", "scope": ["prediction"], "inputs": ["RV-32", "R26B-27", "D-26-03", "D-26-04"], "revisit_if": "The owner rejects the rule (P26-01 and P26-02 then resolve on the rule the owner adopts, stated before 31 December 2027)"}
{"id": "D-26-13", "date": "2026-12-24", "round": "26", "decision": "The scorekeeper owns the Unseen reveal calendar. H3-02 L4 (I2, yen carry trade not unwound) is recorded as provisionally right. The collapse-call base-rate table is kept out of blind packs until a matched sample of mainstream stress and calm calls is graded the same way, and it carries no weight in the odds. Sources from the collapse genre have their dated calls scored before they get weight", "why": "About 12 of 20 Unseen links passed a reveal date unchecked. The call table measures one genre, not how often stress comes", "rules": ["R-UNSEEN", "R-LADDER", "R-SRC-AISUMMARY"], "plan_version": "5.4", "scope": ["desk-claim", "court"], "inputs": ["RV-28", "R26B-25", "R26B-26", "R26A-29", "R26A-30"], "revisit_if": "Twenty Unseen links are scored, which resets the I1 to I4 caps under PLAN 4.7"}
{"id": "D-26-14", "date": "2026-12-24", "round": "26", "decision": "Plain words and price diet for Round 26: six cards, no card over two money figures in the visible part or five in all, no plan or round ids in card text, glosses for Brier score, base rate, stress sign, new arrangement and swap line, neutral words on every official and every named forecaster", "why": "Readers are 18-year-olds with English as a second language", "rules": ["R-PLAIN", "R-PRICE-DIET", "R-NEUTRAL"], "plan_version": "5.4", "scope": ["page", "desk-price"], "inputs": ["RV-28"], "revisit_if": "A reader test shows a term is still not understood"}
```

### (b) Re-check lines

No rule in vault/rules.json changed in this round (the scoring rule is a proposal). These lines record earlier decisions and first guesses that this round's evidence re-tests, under the rules as they stand.

```
{"decision": "D-27-12", "rule": "R-7MOVES", "change_date": "none (new evidence, not a rule change)", "rechecked": "2026-12-24", "round": "26", "result": "superseded", "note": "Its revisit condition (the Round 26 blind re-estimate is complete) is met. Its one-point note from S2 to S1 is booked in D-26-03 step 1. The headline odds are now set by D-26-03, D-26-05 and D-26-06"}
{"decision": "round1/debates/Db-us-strategy-reserves.md 6.3, Db-09 (Round 1, before the Vault, no decision id)", "rule": "R-PREREG", "change_date": "none (ruling on meaning, not a rule change)", "rechecked": "2026-12-24", "round": "26", "result": "holds with note", "note": "The definitions stand. D-26-01 reads S4 as one stress sign followed by a new arrangement, which is the Desk's own wording, and reads 'S4 episode occurs' against a narrow list. The odds in the table are replaced by D-26-03 to D-26-06"}
{"decision": "Round 3 tripwire, Hormuz normal before 2028 below 30% (round3 table r3-t-trip, no decision id)", "rule": "R-MARKET-ODDS", "change_date": "none (new evidence, not a rule change)", "rechecked": "2026-12-24", "round": "26", "result": "broken, booked", "note": "Kalshi bid 0.29, ask 0.30 and Polymarket 0.285 on 23 December. Booked at 1.5 points from S1 to S4 in H0 (D-26-07). Replaced from 24 December by rule N1"}
{"decision": "REQ-010 first guess, reader E Q2 (round26/curiosity/C-E.md): strict reading about 10% of windows, loose 30% to 35%", "rule": "R-LADDER", "change_date": "none (new evidence, not a rule change)", "rechecked": "2026-12-24", "round": "26", "result": "resolved, both too low", "note": "Two-sign test 4 of 28 (14%), the Desk's one-sign reading 6 of 28 (21%), loose 12 of 28 (43%). Since 1983: 0, 1 and 6 of 22"}
{"decision": "REQ-010 first guess, reader E Q3 (round26/curiosity/C-E.md): 60% that a blind re-estimate lands within 3 points of 62/15/1/22", "rule": "R-LADDER", "change_date": "none (new evidence, not a rule change)", "rechecked": "2026-12-24", "round": "26", "result": "resolved no", "note": "Blind H0 mean 89/5/1/5 on the two-sign test, far outside 3 points. The pack was not fully blind (RV-29), so the test is weaker than planned"}
{"decision": "REQ-010 first guess, reader E (CURIOSITY part 1): near-certain Brier 0.051", "rule": "R-PREREG", "change_date": "none (correction, not a rule change)", "rechecked": "2026-12-24", "round": "26", "result": "corrected", "note": "The right figure is 0.014. The 0.051 came from reading P5-19's 1 as 100% (RV-01, D-26-10). FRAME_R26.md and CURIOSITY.md part 1 get a correction note"}
```

### (c) Price rows

The court's own read is P26-001 to P26-003. The rest are the lanes' market reads, not re-read by the court, entered so that the Vault has them.

```csv
id,instrument,value,unit,venue,contract,session,kind,observed_at_utc,as_of,source_url,source_date,quoted_by,round,confirms,status,note
P26-001,Gold spot,3625.57,USD per troy ounce,OTC spot,XAU/USD spot,21 Dec 2026 London afternoon,intraday,2026-12-21T16:48:00Z,2026-12-21,https://www.khaleejtimes.com/business/gold-slips-to-near-three-week-low-as-rate-hike-bets-lift-yields,2026-12-21,Reuters via Khaleej Times,26,,single,Court read. Down 0.9% on the day. Session low 3612.89 lowest since 2 Dec. About 35% below the January 2026 record near 5595 (Reuters) or 5608 (Desk ledger DCA-36). Gives M3 about 22.8% on the COFER basis
P26-002,Gold futures,3639.30,USD per troy ounce,COMEX,February 2027,21 Dec 2026,intraday,2026-12-21T16:48:00Z,2026-12-21,https://www.khaleejtimes.com/business/gold-slips-to-near-three-week-low-as-rate-hike-bets-lift-yields,2026-12-21,Reuters via Khaleej Times,26,P26-001,single,Court read. Down 1.1%
P26-003,US 10-year Treasury yield,5.0,percent (above),US Treasury market,10-year note,21 Dec 2026,claim,,2026-12-21,https://www.khaleejtimes.com/business/gold-slips-to-near-three-week-low-as-rate-hike-bets-lift-yields,2026-12-21,Reuters via Khaleej Times,26,,single,Court read. Reported as a near two-week high above 5%. Exact level not given. CME FedWatch 85% for a January hike as reported
P26-004,Kalshi Hormuz 7-day average above 60 before 2028-01-01,0.295,probability YES,Kalshi,KXHORMUZNORM before Jan 1 2028,24h,intraday,2026-12-23T17:00:00Z,2026-12-23,https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHORMUZNORM,2026-12-23,market,26,,single,Lane R26B read. Bid 0.29 ask 0.30 last 0.29. Was 0.48 to 0.49 on 22 Oct 2026 (R3E-10). Basis of the 1.5 point booking
P26-005,Kalshi Hormuz 7-day average above 60 before 2027-07-01,0.155,probability YES,Kalshi,KXHORMUZNORM before Jul 1 2027,24h,intraday,2026-12-23T17:00:00Z,2026-12-23,https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHORMUZNORM,2026-12-23,market,26,,single,Lane R26B read. Bid 0.15 ask 0.16. About 1.76 million contracts traded. p for rule N1
P26-006,Polymarket Hormuz traffic returns to normal by 2027-12-31,0.285,probability YES,Polymarket,strait-of-hormuz-traffic-returns-to-normal-byptptpt,24h,intraday,2026-12-23T17:00:00Z,2026-12-23,https://polymarket.com/event/strait-of-hormuz-traffic-returns-to-normal-byptptpt,2026-12-23,market,26,P26-004,single,Lane R26B read. About 81000 USD traded over the life of the lines
P26-007,Polymarket Hormuz traffic returns to normal by 2027-06-30,0.155,probability YES,Polymarket,strait-of-hormuz-traffic-returns-to-normal-byptptpt,24h,intraday,2026-12-23T17:00:00Z,2026-12-23,https://polymarket.com/event/strait-of-hormuz-traffic-returns-to-normal-byptptpt,2026-12-23,market,26,P26-005,single,Lane R26B read
P26-008,Polymarket Lisa Cook out as Fed governor by 2027-06-30,0.165,probability YES,Polymarket,lisa-cook-officially-out-as-fed-governor,24h,intraday,2026-12-23T17:00:00Z,2026-12-23,https://polymarket.com/event/lisa-cook-officially-out-as-fed-governor-byptptpt-20260807214943167,2026-12-23,market,26,,single,Lane R26B read. About 300 USD traded. Too thin to count as evidence (D-26-07). The 31 Dec 2026 line was 0.0025
P26-009,Polymarket Warsh out as Fed chair by 2027-06-30,0.065,probability YES,Polymarket,warsh-out-as-fed-chair-by,24h,intraday,2026-12-23T17:00:00Z,2026-12-23,https://polymarket.com/event/warsh-out-as-fed-chair-by-20260723173321450,2026-12-23,market,26,,single,Lane R26B read. Was 0.095 on 22 Oct 2026
P26-010,Polymarket US recession by end of 2027,0.305,probability YES,Polymarket,us-recession-by-end-of-2027,24h,intraday,2026-12-23T17:00:00Z,2026-12-23,https://polymarket.com/event/us-recession-by-end-of-2027-20260807185409760,2026-12-23,market,26,,single,Lane R26B read. About 77000 USD traded. Kalshi series returned no markets
P26-011,Polymarket China invades Taiwan by 2027-06-30,0.043,probability YES,Polymarket,will-china-invade-taiwan-by-june-30-2027,24h,intraday,2026-12-23T17:00:00Z,2026-12-23,https://polymarket.com/event/will-china-invade-taiwan-by-june-30-2027,2026-12-23,market,26,,single,Lane R26B read. A lower bound for rule N5. Clash before 2027 line 0.0065
P26-012,USD/JPY,161.90,JPY per USD,Yahoo Finance,JPY=X,23 Dec 2026,close,,2026-12-23,https://finance.yahoo.com/quote/JPY%3DX/history,2026-12-23,Yahoo,26,,single,Lane R26B read. High close 162.14 on 17 Dec. First close above 160 on 2 Dec
P26-013,ICE BofA MOVE index,84.3,index points,Yahoo Finance,^MOVE,23 Dec 2026,close,,2026-12-23,https://finance.yahoo.com/quote/%5EMOVE/history,2026-12-23,Yahoo,26,,single,Lane R26B read. Highest close in three months 113.6. The 120 tripwire not hit
P26-014,Gold spot,3648,USD per troy ounce,OTC spot,XAU/USD spot,21 Dec 2026,claim,,2026-12-21,https://kalkine.com.au/news/commodities/gold-market-update-why-are-us-interest-rates-back-in-focus,2026-12-21,Kalkine via blind estimator EST-2,26,P26-001,single,Not read by the court. Within 1% of the court's read
P26-015,Prediction threshold P26-03 gold,5300,USD per troy ounce,LBMA,LBMA Gold Price PM,last London business day of 2028,claim,,2028-12-29,https://www.lbma.org.uk/prices-and-data/precious-metal-prices,2026-12-24,Court,26,,single,A threshold for a prediction. Not an observation. Near the 30% reserve line at today's reserves
```

### (d) Blocked items for vault/blocked.jsonl (for the applier)

- IMF Annual Reports 1998, 1999 and 2000 (imf.org archive): HTML or empty files to lane R26A. Needed for 1995 to 1998 dollar shares. Ask the owner to open them in a browser.
- BIS Triennial statistical releases 2019 and 2022 (PDF): HTML to R26A. Needed for pre-2001 turnover checks. Low priority.
- Frankel's Harvard papers on the dollar's reserve history: HTTP 403 to R26A.
- News pages that refused automated reads (403) for R26A: Bloomberg, Axios, ThinkAdvisor, Columbia Journalism Review, FXStreet, Ritholtz, Benzinga, Tax Policy Center, ISPI. Content was taken from search summaries and marked I1. Under R-BLOCKED-SOURCE these stay I1 until opened in a real browser.
- IMF COFER web page: 403, while the IMF data API worked. No action needed.
- FRED's LBMA gold price series is no longer served. The court used a Reuters report (P26-001). P26-03 resolves from the LBMA site, which needs a check that the site opens for the scorekeeper before 2028.
- SWIFT Global Currency Tracker: 403 since Round 24 (P5-48, H1-02 L2 stay open).
- Kalshi recession series (KXRECSSNBER): no markets returned to R26B. Not a block of the site, recorded so F16 is not marked resolved.
- Not blocked, not yet published on 23 December: Japan MOF intervention data to 26 December (about 30 December) and CFTC yen positions for the week after 18 December.

### (e) Conditional rules

The final registered set. Moves are in percentage points of the dominant-regime odds of the named horizon. The no-break leg is m x p / (1 - p), so the expected move of each rule is zero. p values are court-set unless a deep market is named. Round 28 is writing debt-limit rules C-R28-x in round28/DEBATE_R28.md, which does not exist yet. DL-1 and DL-2 are therefore generic. When Round 28 registers its rules, they replace DL-1 and DL-2, any legs already booked are kept, and no event is booked twice.

| id | horizon | break leg (if this happens) | move on break | p and source | no-break leg (if it does not) |
|---|---|---|---|---|---|
| N1 Hormuz reopens | H0 | IMF PortWatch 7-day average of transit calls through Hormuz above 60 on any day before 1 July 2027 | 2 from S4 to S1 | 0.155, Kalshi "before 1 July 2027", bid 0.15 ask 0.16, about 1.76 million contracts (deep) | 0.37 from S1 to S4, booked 1 July 2027. Replaces the continuous Hormuz booking from 24 December 2026 |
| DL-1 Debt limit, payment (generic) | H0 | (a) A payment of principal or interest on a marketable Treasury security is 1 to 5 business days late and then paid with interest. (b) More than 5 business days late, or the Treasury says it will not pay on time. (c) After (a) or (b), an N item within six months | (a) 3 from S1 to S4. (b) 8 from S1 to S4, and the court sits within 7 days. (c) 10 more from S1 to S4 | (a) 0.02, (b) 0.01, (c) 0.015 by end 2028. Court-set from readers A and E ("under 3%") and the 1979 late bill payments | 0.29 from S4 to S1 in all (0.061 + 0.081 + 0.152), booked in full on the day a law raises, suspends or repeals the limit past 31 December 2028 with no late payment, otherwise 0.04 at the end of each quarter of 2027 and 2028 |
| DL-2 Debt limit, bill kink (generic) | H0 | The bill maturing first after a Treasury or CBO X-date yields 50 basis points or more above the average of bills two weeks before and after it, AND S&P, Moody's or Fitch cuts the US rating within 60 days of the kink. A kink alone is a watch flag with no move | 1 from S1 to S4 | 0.10 (kink about 0.40, rating cut given a kink about 0.25), court-set | 0.11 from S4 to S1, booked when a law passes or on 31 December 2027 |
| N3 AI and data-centre lending | H0 | (a) A loan, bond or asset-backed deal of 1 billion dollars or more secured mainly on AI chips or a data centre's lease income defaults, is restructured with losses, or its borrower files for bankruptcy before 31 December 2027. (b) Within 90 days a US bank, insurer or money fund reports a loss above 1 billion dollars from it, or the Fed opens a facility that accepts such collateral | (a) 1 from S1 to S4. (b) 2 more from S1 to S4 | (a) 0.25, (b) 0.08, court-set. CoreWeave default before 2028 0.195 on Polymarket is a floor for (a) | 0.51 from S4 to S1 (0.33 + 0.17), booked 31 December 2027 |
| N4 Fed bills while raising | H1 | By 31 December 2027 the Fed holds more than 12% of marketable bills, or an FOMC statement, minutes or implementation note ties bill purchases to Treasury financing or bill supply, while the target range is not below 4.00% to 4.25% and SOFR minus the rate on reserves averaged 0 or less in the quarter of the purchases | 1 from S1 to S4 | 0.20, court-set (bills held about 8% of bills on 16 December, reader A gives 50% for purchases above 150 billion dollars in 2027) | 0.25 from S4 to S1, booked 31 December 2027. Merged with Round 28's financing meter when it registers |
| N5 Taiwan | H0 and H1 | Before 31 December 2028, Chinese forces stop or inspect commercial shipping to or from Taiwan for 7 days or more, or an armed clash between Chinese forces and Taiwanese or US forces causes deaths | H0: 1 from S1 to S4. H1: 1 from S1 to S2 | 0.04 a half-year, court-set (wider than the invasion market of 0.043 to 30 June 2027) | Each half-year: 0.04 from S4 to S1 in H0 and 0.04 from S2 to S1 in H1, booked 30 June 2027, 31 December 2027, 30 June 2028 and 31 December 2028 |
| N6a Fed independence, law or ruling | H0, plus C4 in H1 and H2 | By 31 July 2027 the Supreme Court rules that a President may remove a Fed governor without cause, or a law ends for-cause protection or adds fiscal or financing aims to the Fed's mandate | H0: 5 from S1 to S4. H1 and H2 (C4): 2 from S1 to S2 and 1 from S1 to S4 | 0.08, court-set (no ruling found in the stack, the market is too thin) | H0: 0.43 from S4 to S1. H1 and H2: 0.26 to S1 (0.17 from S2, 0.09 from S4). Booked 31 July 2027, or at once if the Supreme Court affirms for-cause protection |
| N6b Fed governor removed | H0 | A Fed governor's removal is in force on 31 July 2027 and for-cause protection has not been ended | 1 from S1 to S4 | 0.12, court-set (between the old 8% and the thin 16.5%) | 0.14 from S4 to S1, booked 31 July 2027 |
| N7 Malaysia under US licence conditions | H1 | By 31 December 2027 Malaysia loses US licence access to advanced AI chips for its data centres (denied, revoked, or a cap that halts shipments). Second leg: a Southeast Asian or Gulf state accepts published US conditions and within six months cuts a China payment link (1 from S2 to S1) or widens one (1 from S1 to S2) | 1 from S1 to S2 | 0.15, court-set from reader C. Second leg directions taken as equally likely | 0.18 from S2 to S1, booked 31 December 2027. Second leg: 0 |
| N8 China truce cliff | H0 | The six suspended Chinese export-control measures lapse with no numbered extension or revocation by 10 January 2027, Beijing time, read in the MOFCOM text in Chinese | 1 from S1 to S4 | 0.15 (markets about 85% for a roll) | 0.18 from S4 to S1, booked 11 January 2027 |
| N9 First test for S3 | H1 and H2 | By 31 December 2028 a G20 central bank names compute capacity, AI-chip rental contracts or power purchase contracts as eligible collateral in a standing facility, or a sovereign or utility issues a bond of 1 billion dollars or more with principal indexed to kWh or GPU-hours | 1 from S1 to S3 in each horizon | 0.05, court-set (half of reader A's 10% by 2030) | 0.05 from S3 to S1 in each horizon, booked 31 December 2028 |
| N10 Gold layer test | H0 | The court's M3 (one denominator) is at or above 30% at any quarter-end of 2027, and WGC central bank buying for 2027 is 500 tonnes or more | 2 from S1 to S2 | 0.10, court-set (gold needs a rise of about 46% from 21 December) | 0.22 from S2 to S1, booked 15 February 2028 |

Booking rules: one decimal in the ledger, automatic booking only with a deep market (100,000 dollars or more traded) or a court-set p, H0 automatic moves capped at 6 points a quarter, the court may override only with a written reason. Directions on a break: toward S4 eight legs (DL-1, DL-2, N3, N4, N5 in H0, N6a, N6b, N8), toward S1 one (N1), toward S2 three (N5 in H1, N7, N10), toward S3 one (N9). The lean toward S4 on breaks is smaller than before and is balanced in expectation by the no-break legs.

## 8. What changed from the lanes and the review

- R26A's rule: one-sign S4 regime test, B2, wider A and N4, new N6, one M3 denominator and a four-quarter average, M8 on flows, 6 basis point tail line, narrow episode list, contested record, loose S3 path, history in three periods (assigned).
- R26A's history: one-sign column and narrow episode column added. "0 of 22 since 1983" stays true for the two-sign test only.
- R26B's ledger: Hormuz 1.5 not 2, Cook 0 not 0.09, net 1.10 toward S4 in H0.
- R26B's new rules: DL-1 and DL-2 replace N2a and N2b (generic, Round 28 finalises), N4 gets a repo condition, N5 direction set, N6 split, N8 resized, N10 added.
- The review's target (about 76/9/1/14) and the court's result (76/8/1/15) differ by one point in S2 and S4, because the court booked the Hormuz break inside the window and applied the four-quarter average to S2.

## 9. Work assigned, not done in this round

- The 1913 to 1970 history pass, and reruns on even-year and rolling windows (RV-13, RV-14).
- A matched sample of mainstream stress and calm calls (RV-28).
- A properly blind re-run with the changes in D-26-02 (RV-29 to RV-31).
- S1-open and S1-club numbers for H1 and H2 (curiosity question 9).
- Rulings on the H1 and H2 episode lines (section 5.3).
- The scoring tool check for Desk values of 0 or 1 (RV-01).
- Correction notes in FRAME_R26.md and CURIOSITY.md part 1 for the 0.051 (applier).
