# Methods scorecard: the time machine test, batches 1 and 2 (2026-12-27)

Plan version 7.0, Phase 4 (REQ-031). Every number below is computed by code from data downloaded on 27 December 2026: batch 1 by `tools/method_trial.py` and batch 2 by `tools/method_trial_b2.py`. Each plan was committed to git before its tests ran: engine/methods/TRIAL_PLAN.md in commit 7363c35 and engine/methods/TRIAL_PLAN_2.md in commit 19c2fe2. Every change to a plan is listed at its end (section 11 of the first, section 13 of the second). The full results are in engine/methods/results.json and engine/methods/results_2.json, and each of the 51 methods has a card, engine/methods/M-xxx.md.

## Both batches in short

1. 30 tries in all: 18 in batch 1 and 12 in batch 2. Every method ran as code on data known at each forecast date, was fitted only on earlier years, and was judged on later years against a simple benchmark. To pass, it had to cut the benchmark's error by at least 2 percent and survive a luck check across the tries of its batch.
2. Status of the 51 methods after both batches: 16 in use (6 methods and 10 tools), 11 failed, and 24 on trial (10 tested with a gain that could be luck or is too small, and 14 not tested yet).
3. Batch 2 aimed at spotting breaks: bubbles, bank stress, fat tails and how deep a recession gets. None of its 12 tries passed. 8 failed and 4 are on trial.

## Batch 2 in short

1. Failed (8): the bubble test on house prices (MM-248), the LPPLS bubble indicator (MM-247), Delta CoVaR of banks (MM-282), early warning signals of a tipping point (MM-287), power law tails (MM-285), adaptive ranges for daily stock returns (the stock part of MM-314), marginal expected shortfall (MM-284) and the Bayesian VAR (MM-108).
2. On trial (4): the bubble test on stock prices (MM-248: 2.9 percent less error, p = 0.022), the Granger network of financial industries (MM-280: 2.2 percent less error, p = 0.167), recession depth after credit booms (MM-253: 34.1 percent less error, p = 0.034) and growth at risk against an AR(1)-GARCH(1,1) benchmark (MM-265: 31.3 percent less error, p = 0.027). None survived the luck check across the 12 tries. Across all 30 tries of both batches, F2, H1 and E3 would survive it. That joint count is reported only and changes no verdict.
3. The bubble test (MM-248) was tried twice. It failed on house prices and is on trial on stock prices, so its status is on trial, the better of the two, and its card names each use. MM-314 stays in use for growth ranges from batch 1 and failed for daily stock ranges. MM-265 stays on trial, now set by trial E3 as the plan said.
4. The 7 tool self-checks of batch 2 all passed: the bubble statistic, the LPPLS fit, the power law fit, the Granger test, the AR-GARCH fit, the Bayesian VAR and the leak check on daily data.

## What batch 2 means for spotting breaks early

1. Bubble tests see long run-ups, not the timing of the fall. The house price bubble flag was on in the three years before 24 of 34 house price busts since 1985. Before the busts that peaked in 2006 to 2008 it was on in 9 of 9 countries (Denmark, Spain, the UK, Ireland, Italy, the Netherlands, Norway, New Zealand and the US), and the simple 2 standard deviation rule in 3. In the US it was on in every quarter of data from 1999Q2 to 2007Q3, so it first came on more than six years before the 2006Q1 peak. But the flag was also on in 618 country-quarters with no fall of 10 percent within the next three years, so as odds it did 1.9 percent worse than the simple rule.
2. On stock prices the bubble flag was rare and mostly right: on in 10 country-years, and 6 were followed within three years by a fall of at least 30 percent. But it was on before only 2 of the 29 stock crashes since 1985 (the falls from peaks in Japan in 1989 and the US in 1999). It catches the biggest bubbles and misses most crashes.
3. The LPPLS model did worse than giving the same odds every month. Its signal was on in 63 percent of months, and its odds were above the base rate before only 3 of the 13 US market falls of 20 percent since 1960.
4. Bank and network stress signals added little to plain market volatility, which alone ranked months with an AUROC of 0.63. The Granger network gained 2.2 percent, which could be luck, and the change in Delta CoVaR lost 1.5 percent. Before the US bank failures of March 2023 the bank signals gave no clear sign: at the end of February 2023 the size of Delta CoVaR was at the 87th percentile of its history, inside its range of 2022, its change was at the 27th percentile, and the Granger network showed no links. The warnings of 2022-03 to 2023-01 came during the 2022 market fall, not before it.
5. Early warning signals: a rising trend in variance ranked months better than chance (AUROC 0.63), about as well as plain volatility, but a rising trend in autocorrelation, the sign of a system that recovers slowly, was no better than chance (0.50). Earlier market studies found the same (see MM-287).
6. Tails: daily US stock losses have a fat tail with an exponent of about 4, but the test cannot tell a power law from the lognormal or the stretched exponential, and the power law's 0.1 percent forecast did 1.9 percent worse than history. The Desk keeps using history for the size of bad days.
7. The strongest result of batch 2: a credit boom before a recession makes it deeper. Once a recession starts, adding the size of the credit boom before it and a banking crisis flag to the first year's fall cut the error of the five-year output path by 34 percent (54 recessions in 18 countries, 23 of them with a banking crisis starting near the peak). The luck check across 12 tries did not clear (p = 0.034), so it stays on trial. This fits the lesson of 2008: a boom may not say when the fall comes, but it helps say how bad it will be.
8. Growth at risk beat the harder AR-GARCH benchmark by 31 percent outside 2020 (p = 0.027) but did 2.5 percent worse with 2020 kept in, and 8.6 percent of outcomes fell below its 5 percent level, against 5.3 percent for the benchmark, so it was too hopeful about bad quarters.
9. The Bayesian VAR lost to a plain four-lag model by 32 percent. Its forecasts ran too high: from 1990 to 2014 they were above first-release growth by 1.3 percentage points a year on average one quarter ahead and 1.7 four quarters ahead, against 0.4 and 0.7 for the plain model. A check after the run found the cause: its growth equation links low bill rates to faster growth, and bill rates fell through most of those years.
10. UK gilts: at the end of August 2022 the 12-month rise in the 20-year gilt yield (2.15 percentage points) was the second largest of 438 month ends since 1985, after April 1990, and its volatility and the trend in its variance were above the 90th percentile. Prices showed that bonds were under strain, but not the pension funds' leverage that turned it into a crisis. One event, picked after it was known, so this is a description, not a test.

## Batch 1 in short

1. 18 forecasting methods were run as code on data as it was known at the time. Each was fitted only on years before each forecast and judged on later years, from 1985 on, against a simple benchmark. To pass, a method had to cut the benchmark's error by at least 2 percent and survive a luck check across all 18 tries.
2. 6 passed and are in use: household debt and growth (MM-254), the NFCI added to the yield curve (MM-263), extremizing the forecasters' average odds (MM-290), and three adaptive range methods (MM-314, MM-315, MM-066).
3. 7 are on trial, with a gain that was too small or could be luck: credit growth (MM-252), the credit-to-GDP gap (MM-257), the yield curve (MM-288), the near-term forward spread (MM-289), the excess bond premium (MM-261), split conformal ranges (MM-313) and growth at risk (MM-265).
4. 5 failed and are kept with their record: valuation and five-year stock returns (MM-110), policy uncertainty (MM-268), a plain average of three growth forecasts (MM-294), geopolitical risk (MM-270), and the advice to always use a plain average of forecasters (MM-293), because weights from past accuracy beat the plain average of recession odds by a small margin.
5. The 10 tools (scores, calibration checks, the Diebold-Mariano test, the block bootstrap, the false discovery rule, the higher hurdle, first-release data, the leak check and the GARCH benchmark) passed their self-checks and are in use. 23 items waited for batch 2.

## What batch 1 means for spotting breaks early

1. Only two signals earned their gain in the year before a recession: the yield curve and the near-term forward spread. Both raised the odds well above the base rate before all three recessions (for the yield curve: 48, 59 and 55 percent, against base rates of 30 to 36 percent), and crossed the warning line of twice the base rate before 2001 and 2007, not before 1990. Both also gave high recession odds in 2022 and 2023, when no recession came. With three US recessions in the main test, their gain could still be luck, so they stay on trial.
2. The excess bond premium's gain over the yield curve alone came from months already inside a recession, so it mostly confirms a downturn late. It did cross the warning line before all three recessions, but also in 8 false alarm runs.
3. The NFCI passed on its score, but its gain came from calm years, where it cut false alarms. Before each of the three recessions it gave lower odds than the yield curve alone: on average 25 against 64 percent before 1990, 44 against 70 before 2001, and 39 against 62 before 2007. The bond premium also lowered the odds before 2007 (45 against 63 percent). Credit markets looked calm right before the 2008 crisis. The Desk uses the NFCI as a check on false alarms, not as an early warning.
4. Credit growth and the credit-to-GDP gap ranked risky country-years above safe ones about as well as the published tests (AUROC about 0.68). But a crisis is rare in any one year, so their odds stay low and their gain in the score is small. At the warning line (odds at least twice the base rate), credit growth gave 10 warnings and none came before a crisis. The credit gap gave 26 warnings: 9 came before a crisis and 17 were false alarms.
5. Household debt growth predicted slower growth over the next three years, out of sample, and passed.
6. Ranges: the normal range covered 95 percent of outcomes when it claimed 80, so it was too wide. The adaptive ranges came closer to 80 percent and were narrower, which is why they passed. But in 2007Q4 to 2009Q2 the two narrowest (MM-314 and MM-315) covered 4 and 3 of the 7 quarters, against 5 for the normal range, and every range missed 3 of the 4 quarters of 2020.
7. Growth at risk beat its benchmark, a GARCH model with a constant mean, by a wide margin in the main score, but the luck check did not clear, so it stays on trial. Batch 2 trial E3 tested it against that harder benchmark (see above).

## What the tests do not cover yet

1. Episodes: batch 1 covered the banking crises in the long history data and the US recessions of 1990, 2001 and 2007 to 2009. Batch 2 added 34 house price busts and 29 stock crashes since 1985, 13 US market falls since 1960, and described the US bank failures of 2023 and the UK gilt crisis of 2022. The euro area crisis of 2010 to 2012 shows only through its 2008 banking crises.
2. Hindsight: house prices, stock prices and the long history data are today's values, not data as first published, and the bond premium and the NFCI are re-estimated with later data. Only families C, D, E and I use data as first published. Each card says which kind of data its test used.
3. Few events: a real gain can fail the luck check and a lucky one can pass. The live record after the test is the next check.
4. Still waiting (14 items): the debt service ratio (BLK-035), SRISK (needs single-firm data), prediction markets (the Kalshi pull gave too few settled markets), test beds, guards for back-tests of trading rules, and neural networks. Section 11 of the batch 2 plan gives each reason.
5. In use means one input to the Desk's odds, with its record. It is not a trading rule. Information, not instruction.

<!-- tables start: written by tools/method_trial.py report, do not edit by hand -->

Tables for batch 1 come first, then the tables for batch 2.

## Batch 1: verdicts of the 18 trials

| Trial | Method | Benchmark | Scored | Skill | With 2020 | Bootstrap p | Survives BH | t above 3 | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| A1 | MM-252 Credit growth (Schularick and Taylor) | the base rate | 646 | 0.9% | 0.9% | 0.005 | yes | yes | on trial |
| A2 | MM-257 Credit-to-GDP gap (Borio and Lowe) | the base rate | 612 | 4.9% | 4.9% | 0.142 | no | no | on trial |
| A3 | MM-254 Household debt and growth (Mian, Sufi and Verner) | past growth alone | 567 | 7.2% | 5.3% | 0.015 | yes | no | in use |
| A4 | MM-110 Dividend-price ratio and stock returns | each country's historical mean | 479 | -36.2% | -36.2% | 0.957 | no | no | failed |
| B1 | MM-288 Yield curve (Estrella and Mishkin) | the base rate | 454 | 8.2% | 12.4% | 0.127 | no | no | on trial |
| B2 | MM-289 Near-term forward spread (Engstrom and Sharpe) | the base rate | 454 | 6.2% | 10.9% | 0.132 | no | no | on trial |
| B3 | MM-261 Excess bond premium (Gilchrist and Zakrajsek) | the yield curve alone | 454 | 21.4% | 19.0% | 0.084 | no | no | on trial |
| B4 | MM-263 NFCI (Brave and Butters) | the yield curve alone | 454 | 32.3% | 26.5% | 0.025 | yes | no | in use |
| B5 | MM-268 Policy uncertainty (Baker, Bloom and Davis) | the yield curve alone | 454 | -16.2% | -13.5% | 0.964 | no | no | failed |
| C1 | MM-290 Extremizing the forecasters' mean | the plain mean | 161 | 4.3% | 2.1% | 0.034 | yes | no | in use |
| C2 | MM-293 Fitted weights for forecasters | the plain mean | 161 | 2.4% | 1.7% | 0.019 | yes | no | in use |
| C3 | MM-294 Plain average of three forecasts | the survey median | 159 | -14.4% | -35.4% | 0.917 | no | no | failed |
| D1 | MM-313 Split conformal range | the normal range | 161 | 5.6% | 3.4% | 0.111 | no | no | on trial |
| D2 | MM-314 Adaptive conformal range | the normal range | 161 | 15.8% | 9.1% | 0.006 | yes | yes | in use |
| D3 | MM-315 Quantile tracking range (conformal PID) | the normal range | 161 | 14.4% | 7.4% | 0.000 | yes | yes | in use |
| D4 | MM-066 Weighted conformal range | the normal range | 161 | 10.8% | 6.1% | 0.001 | yes | yes | in use |
| E1 | MM-265 Growth at risk with the NFCI | a GARCH(1,1) model | 151 | 38.3% | 13.7% | 0.086 | no | no | on trial |
| E2 | MM-270 Geopolitical risk in growth at risk | growth at risk without it | 151 | -4.7% | -3.1% | 0.839 | no | no | failed |

Skill is the share of error removed against the benchmark on the same forecasts. The main score leaves out the 2020 pandemic recession for output targets (the 2020 rule).

## Warnings: odds of yes or no events

| Trial | Brier (method) | Brier (benchmark) | Log score (method) | Log score (benchmark) | AUROC | Events |
|---|---|---|---|---|---|---|
| A1 | 0.0327 | 0.0330 | 0.1447 | 0.1503 | 0.682 | 22 |
| A2 | 0.0928 | 0.0976 | 0.3238 | 0.3496 | 0.677 | 66 |
| B1 | 0.1452 | 0.1582 | 0.4585 | 0.5021 | 0.669 | 67 |
| B2 | 0.1360 | 0.1450 | 0.4311 | 0.4712 | 0.709 | 67 |
| B3 | 0.1336 | 0.1700 | 0.4297 | 0.5163 | 0.890 | 67 |
| B4 | 0.1109 | 0.1638 | 0.3459 | 0.5021 | 0.833 | 67 |
| B5 | 0.1687 | 0.1452 | 0.5099 | 0.4585 | 0.673 | 67 |
| C1 | 0.0592 | 0.0618 | 0.2313 | 0.2458 | 0.792 | 11 |
| C2 | 0.0604 | 0.0618 | 0.2391 | 0.2458 | 0.845 | 11 |

## US recessions: hits, lead time and false alarms (described, not scored)

A warning is a probability at least twice the base rate of the fitting data.

| Trial | 1990 | 2001 | 2007 | 2020 (not scored) | False alarm runs | False alarm months |
|---|---|---|---|---|---|---|
| B1 | missed | hit, 7 months ahead | hit, 16 months ahead | hit, 8 months ahead | 2 | 19 |
| B2 | missed | hit, 6 months ahead | hit, 16 months ahead | hit, 9 months ahead | 2 | 18 |
| B3 | hit, 18 months ahead | hit, 12 months ahead | hit, 5 months ahead | hit, 14 months ahead | 8 | 38 |
| B4 | missed | hit, 4 months ahead | missed | missed | 1 | 14 |
| B5 | missed | hit, 8 months ahead | hit, 16 months ahead | hit, 14 months ahead | 6 | 37 |

The warning line is set by each model's own fitting data. Models whose data start in the 1970s (B3 and B4) began with a high base rate, about 30 to 47 percent, so their line was harder to cross. The next table does not depend on the line.

## US recessions: mean odds in the 12 months before each recession (described, added after the run)

Method against its benchmark. B1 and B2 are judged against the base rate, B3 to B5 against the yield curve alone.

| Trial | 1990 | 2001 | 2007 | 2020 (not scored) |
|---|---|---|---|---|
| B1 | 48% against 36% | 59% against 31% | 55% against 30% | 54% against 28% |
| B2 | 40% against 30% | 47% against 26% | 54% against 25% | 49% against 24% |
| B3 | 83% against 68% | 94% against 71% | 45% against 63% | 50% against 59% |
| B4 | 25% against 64% | 44% against 70% | 39% against 62% | 31% against 59% |
| B5 | 56% against 48% | 67% against 59% | 58% against 55% | 69% against 54% |

## US recessions: where the gain came from (described, added after the run)

Brier points gained over the benchmark, summed over the months of each group. A minus sign means the method did worse there. Calm months have no recession in the next year. The months before a recession are the 11 months before each peak. The 2020 months are left out.

| Trial | Calm months | Before a recession | Inside a recession | Total | Odds in 2022 and 2023: mean, highest |
|---|---|---|---|---|---|
| B1 | +5.4 | +7.7 | -7.2 | +5.9 | 57%, 86% |
| B2 | -3.7 | +7.7 | +0.1 | +4.1 | 45%, 86% |
| B3 | +1.1 | -0.1 | +15.6 | +16.5 | 59%, 97% |
| B4 | +32.4 | -9.5 | +1.2 | +24.0 | 54%, 90% |
| B5 | -16.1 | +2.0 | +3.4 | -10.7 | 64%, 92% |

## Ranges: 80 percent central ranges for next-quarter growth

| Trial | Inside the range | Benchmark inside | 2007Q4 to 2009Q2 | 2020 | Mean width | Benchmark width |
|---|---|---|---|---|---|---|
| D1 | 91.9% | 95.0% | 71.4% | 25.0% | 6.39 | 7.58 |
| D2 | 82.6% | 95.0% | 57.1% | 25.0% | 4.84 | 7.58 |
| D3 | 83.2% | 95.0% | 42.9% | 25.0% | 5.35 | 7.58 |
| D4 | 88.8% | 95.0% | 71.4% | 25.0% | 6.07 | 7.58 |

## Number forecasts and worst cases

| Trial | Error (method) | Error (benchmark) | Extra |
|---|---|---|---|
| A3 | 34.355 | 37.018 |  |
| A4 | 2672.165 | 1962.452 |  |
| C3 | 3.709 | 3.242 | random walk 10.23, AR(1) 3.50, survey median 3.24 |
| E1 | 0.131 | 0.213 | below the quantile 8.6%, benchmark 10.6% |
| E2 | 0.138 | 0.131 | below the quantile 9.9%, benchmark 8.6% |

## Tools and their self-checks

| Item | Tool | Self-check | Status |
|---|---|---|---|
| MM-308 | Scoring on data as first published | first and latest published growth differ in 238 quarters, so the first releases are real | in use |
| MM-309 | Proper scores (Brier, log, interval and quantile scores) | the true probability, range and quantile score best on simulated data | in use |
| MM-310 | Calibration and sharpness checks | a calibrated simulated forecaster passes the reliability table | in use |
| MM-311 | The Diebold-Mariano test | the test finds a known gain and no gain where there is none | in use |
| MM-267 | The GARCH benchmark for growth at risk | a simulated GARCH(1,1) with alpha plus beta of 0.95 is recovered | in use |
| MM-098 | The bootstrap (block bootstrap) | the block bootstrap finds a known gain and a known loss | in use |
| MM-155 | False discovery rate control | the textbook example gives the textbook answer | in use |
| MM-299 | The Benjamini-Hochberg rule | the textbook example gives the textbook answer | in use |
| MM-301 | A higher hurdle: a t-statistic of 3 | the hurdle flag is set at 3.0 | in use |
| MM-240 | The leak check for AI and back-tests | a planted future value raises an error and a row known later is left out | in use |

## Batch 2: verdicts of the 12 trials

| Trial | Method | Benchmark | Scored | Skill | With 2020 | Bootstrap p | Survives BH (12 tries) | Survives BH (30 tries, reported) | t above 3 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 | MM-248 Bubble test on house prices (Phillips, Shi and Yu) | the 2 standard deviation rule | 2811 | -1.9% | -1.8% | 0.854 | no | no | no | failed |
| F2 | MM-248 Bubble test on stock prices (Phillips, Shi and Yu) | the 2 standard deviation rule | 474 | 2.9% | 2.9% | 0.022 | no | yes | no | on trial |
| F3 | MM-247 LPPLS bubble indicator (Sornette and others) | the base rate | 776 | -4.1% | -3.9% | 0.995 | no | no | no | failed |
| G1 | MM-282 Delta CoVaR of banks (Adrian and Brunnermeier) | rolling volatility | 776 | -1.5% | -1.6% | 0.955 | no | no | no | failed |
| G2 | MM-280 Granger network of financial industries (Billio and others) | rolling volatility | 776 | 2.2% | 2.5% | 0.167 | no | no | no | on trial |
| G3 | MM-287 Early warning signals of a tipping point | rolling volatility | 776 | -2.3% | -1.8% | 0.756 | no | no | no | failed |
| G4 | MM-285 Power law tails (Clauset, Shalizi and Newman) | historical simulation | 16566 | -1.9% | -1.9% | 1.000 | no | no | no | failed |
| G5 | MM-314 Adaptive ranges for daily stock returns (Gibbs and Candes) | the fixed-level range | 16566 | -0.3% | -0.3% | 1.000 | no | no | no | failed |
| G6 | MM-284 Marginal expected shortfall (Acharya and others) | market beta | 579 | -5.6% | -5.4% | 0.708 | no | no | no | failed |
| H1 | MM-253 Recession depth after credit booms (Jorda, Schularick and Taylor) | the first year's fall alone | 54 | 34.1% | 34.1% | 0.034 | no | yes | no | on trial |
| I1 | MM-108 Bayesian VAR with the Minnesota prior | a four-lag autoregression | 152 | -31.8% | -1.6% | 0.999 | no | no | no | failed |
| E3 | MM-265 Growth at risk with the NFCI, against a harder benchmark | an AR(1)-GARCH(1,1) model | 151 | 31.3% | -2.5% | 0.027 | no | yes | no | on trial |

The batch 2 plan is engine/methods/TRIAL_PLAN_2.md, committed before the run in commit 19c2fe2. The main score follows each family's 2020 rule. Across all 30 tries of both batches, 11 survive the Benjamini-Hochberg rule at 10 percent. That joint count is reported only, and batch 1 verdicts stay as they were.

## Batch 2: warnings of busts and crashes (odds of yes or no events)

| Trial | Brier (method) | Brier (benchmark) | Log score (method) | Log score (benchmark) | AUROC (method) | AUROC (benchmark) | Events | Warnings: hits, false alarms | Benchmark: hits, false alarms |
|---|---|---|---|---|---|---|---|---|---|
| F1 | 0.1614 | 0.1583 | 0.5064 | 0.4988 | 0.393 | 0.410 | 477 | 162, 618 | 47, 129 |
| F2 | 0.1815 | 0.1869 | 0.5534 | 0.5673 | 0.340 | 0.343 | 110 | 6, 4 | 3, 15 |
| F3 | 0.1760 | 0.1691 | 0.5408 | 0.5239 | 0.317 | 0.338 | 156 | 0, 0 | n/a |
| G1 | 0.1744 | 0.1718 | 0.5330 | 0.5287 | 0.611 | 0.615 | 156 | 13, 46 | 17, 44 |
| G2 | 0.1674 | 0.1712 | 0.5210 | 0.5274 | 0.632 | 0.615 | 156 | 27, 46 | 16, 44 |
| G3 | 0.1758 | 0.1719 | 0.5369 | 0.5293 | 0.608 | 0.615 | 156 | 17, 61 | 17, 44 |

For F1 and F2 a warning is the flag: the bubble flag for the method, the 2 standard deviation rule for the benchmark. For the logits it is a probability at least twice the base rate of the fitting data. F3 has the base rate as its benchmark, which never warns.

## Batch 2: US stock market falls of 20 percent or more from 1960, mean odds in the 12 months before each peak (described, not scored)

| Peak | Trough | Fall | F3 LPPLS | G1 Delta CoVaR | G2 Granger network | G3 Early warning |
|---|---|---|---|---|---|---|
| 1961-12-12 | 1962-06-26 | 28% | 29% against 33% | 11% against 10% | 12% against 10% | 11% against 10% |
| 1966-02-09 | 1966-10-07 | 20% | 25% against 32% | 9% against 9% | 3% against 9% | 9% against 9% |
| 1968-11-29 | 1970-05-26 | 37% | 34% against 30% | 18% against 18% | 21% against 18% | 17% against 18% |
| 1973-01-11 | 1974-10-03 | 48% | 34% against 30% | 15% against 15% | 19% against 15% | 12% against 15% |
| 1981-08-11 | 1982-08-12 | 20% | 25% against 28% | 30% against 30% | 26% against 30% | 34% against 30% |
| 1987-08-25 | 1987-12-04 | 33% | 21% against 25% | 29% against 27% | 28% against 26% | 42% against 27% |
| 1990-07-16 | 1990-10-11 | 21% | 25% against 25% | 18% against 22% | 26% against 22% | 18% against 22% |
| 1998-07-17 | 1998-10-08 | 22% | 20% against 23% | 30% against 29% | 27% against 29% | 31% against 30% |
| 2000-03-24 | 2002-10-09 | 49% | 24% against 24% | 37% against 37% | 36% against 36% | 36% against 37% |
| 2007-10-09 | 2009-03-09 | 55% | 24% against 25% | 20% against 20% | 26% against 20% | 22% against 20% |
| 2018-09-20 | 2018-12-24 | 20% | 22% against 24% | 19% against 19% | 23% against 19% | 14% against 19% |
| 2020-02-19 | 2020-03-23 | 34% | 25% against 25% | 22% against 24% | 26% against 23% | 28% against 24% |
| 2021-11-08 | 2022-10-14 | 26% | 25% against 26% | 27% against 27% | 34% against 27% | 26% against 27% |

Each cell is the method's mean odds against its benchmark's: F3 against the base rate, G1 to G3 against rolling volatility alone. The fall that began in February 2020 is outside the main score. n/a means the fall came before the first forecast month with a full year of odds before it.

## Batch 2: house price busts from 1985 (F1, described, not scored)

A bust is a fall of at least 10 percent in real house prices from a peak, found by code. Flags count in the 12 quarters before the peak, from data known at the time.

| Country | Peak | Trough | Fall | Bubble flag before | First flag, quarters before | Rule before | First rule, quarters before | Mean odds, 4 quarters before | Benchmark |
|---|---|---|---|---|---|---|---|---|---|
| AUS | 2017Q3 | 2019Q2 | 11% | no | n/a | no | n/a | 19% | 19% |
| AUS | 2022Q1 | 2023Q1 | 10% | yes | 2 | no | n/a | 17% | 17% |
| CAN | 1989Q1 | 1998Q3 | 18% | yes | 1 | no | n/a | 33% | 34% |
| CAN | 2022Q2 | 2026Q3 | 18% | yes | 12 | no | n/a | 16% | 16% |
| CHE | 1989Q4 | 2000Q1 | 38% | yes | 7 | yes | 6 | 62% | 35% |
| DEU | 2021Q4 | 2026Q2 | 22% | yes | 12 | yes | 12 | 16% | 26% |
| DNK | 1986Q1 | 1993Q2 | 34% | no | n/a | no | n/a | 49% | 51% |
| DNK | 2007Q1 | 2012Q2 | 28% | yes | 9 | yes | 5 | 20% | 29% |
| DNK | 2021Q4 | 2023Q3 | 12% | yes | 3 | no | n/a | 17% | 17% |
| ESP | 1991Q4 | 1996Q3 | 18% | no | n/a | no | n/a | 25% | 26% |
| ESP | 2007Q3 | 2013Q4 | 42% | yes | 12 | no | n/a | 19% | 18% |
| FIN | 1989Q2 | 1993Q2 | 47% | yes | 8 | yes | 6 | 62% | 35% |
| FIN | 2010Q3 | 2026Q2 | 25% | no | n/a | no | n/a | 18% | 18% |
| FRA | 1991Q1 | 1997Q1 | 17% | no | n/a | no | n/a | 26% | 27% |
| FRA | 2022Q1 | 2026Q3 | 17% | yes | 7 | no | n/a | 16% | 17% |
| GBR | 1989Q3 | 1996Q2 | 28% | yes | 4 | yes | 4 | 54% | 35% |
| GBR | 2007Q4 | 2013Q2 | 20% | yes | 12 | no | n/a | 18% | 18% |
| GBR | 2022Q1 | 2025Q2 | 10% | yes | 5 | no | n/a | 17% | 17% |
| IRL | 2007Q1 | 2013Q2 | 52% | yes | 12 | no | n/a | 20% | 19% |
| ISR | 1997Q3 | 2007Q1 | 25% | no | n/a | no | n/a | n/a | n/a |
| ITA | 1991Q4 | 1997Q3 | 28% | no | n/a | no | n/a | 25% | 26% |
| ITA | 2008Q1 | 2024Q1 | 33% | yes | 12 | no | n/a | 18% | 18% |
| JPN | 1991Q1 | 2009Q2 | 45% | yes | 8 | no | n/a | 59% | 27% |
| KOR | 1990Q4 | 2001Q1 | 55% | no | n/a | no | n/a | n/a | n/a |
| NLD | 2007Q4 | 2014Q1 | 26% | yes | 12 | no | n/a | 18% | 18% |
| NLD | 2022Q2 | 2023Q3 | 12% | yes | 9 | no | n/a | 16% | 16% |
| NOR | 1987Q2 | 1993Q1 | 40% | yes | 5 | no | n/a | n/a | n/a |
| NOR | 2007Q3 | 2008Q4 | 11% | yes | 4 | no | n/a | 19% | 18% |
| NZL | 2007Q3 | 2009Q1 | 15% | yes | 12 | yes | 12 | 19% | 26% |
| NZL | 2021Q4 | 2026Q1 | 26% | yes | 12 | no | n/a | 16% | 17% |
| PRT | 1992Q2 | 1996Q3 | 14% | no | n/a | no | n/a | n/a | n/a |
| PRT | 2001Q2 | 2013Q2 | 34% | yes | 2 | yes | 12 | 28% | 52% |
| SWE | 2022Q1 | 2025Q3 | 21% | no | n/a | no | n/a | 17% | 17% |
| USA | 2006Q1 | 2012Q1 | 28% | yes | 12 | yes | 11 | 23% | 35% |

The US from 2000 to 2007 (data quarters): the bubble flag was on in 31 of 32 quarters, already on at the start, in a run that began with the data for 1999Q2. The 2 standard deviation rule was on in 13, first in 2003Q2.

## Batch 2: real stock price falls of 30 percent or more from 1985 (F2, described, not scored)

| Country | Peak year | Trough year | Fall | Bubble flag in the 3 years before | Rule in the 3 years before | Odds the year before | Benchmark |
|---|---|---|---|---|---|---|---|
| AUS | 1986 | 1990 | 32% | no | no | 19% | 18% |
| AUS | 2007 | 2008 | 45% | no | no | 19% | 19% |
| BEL | 1998 | 2002 | 42% | no | no | 18% | 17% |
| BEL | 2006 | 2008 | 63% | no | no | 19% | 19% |
| CHE | 1986 | 1987 | 32% | no | no | n/a | n/a |
| CHE | 2000 | 2002 | 45% | no | no | 17% | 17% |
| CHE | 2006 | 2008 | 39% | no | no | 19% | 19% |
| DEU | 1986 | 1987 | 35% | no | yes | 19% | 56% |
| DEU | 1999 | 2002 | 60% | no | no | 17% | 17% |
| DNK | 2000 | 2002 | 36% | no | no | 17% | 17% |
| DNK | 2007 | 2008 | 51% | no | no | 19% | 19% |
| ESP | 1999 | 2002 | 43% | no | no | 17% | 17% |
| ESP | 2007 | 2012 | 55% | no | no | 19% | 19% |
| FIN | 1988 | 1991 | 64% | no | yes | 19% | 18% |
| FIN | 1999 | 2011 | 71% | no | no | 17% | 17% |
| FRA | 1999 | 2011 | 50% | no | no | 17% | 17% |
| GBR | 1999 | 2002 | 43% | no | no | 17% | 17% |
| ITA | 1986 | 1992 | 53% | no | no | 19% | 18% |
| ITA | 2000 | 2011 | 69% | no | no | 17% | 17% |
| JPN | 1989 | 2012 | 72% | yes | no | 50% | 18% |
| NLD | 1999 | 2008 | 67% | no | no | 17% | 17% |
| NOR | 1985 | 1987 | 32% | no | no | n/a | n/a |
| NOR | 1989 | 1992 | 33% | no | yes | 19% | 18% |
| NOR | 1997 | 2002 | 48% | no | no | 18% | 17% |
| NOR | 2007 | 2008 | 57% | no | no | 19% | 19% |
| SWE | 1989 | 1992 | 41% | no | yes | 19% | 18% |
| SWE | 1999 | 2002 | 56% | no | no | 17% | 17% |
| SWE | 2006 | 2008 | 48% | no | no | 19% | 19% |
| USA | 1999 | 2008 | 52% | yes | no | 60% | 17% |

## Batch 2: the tail of daily losses (G4)

Share of days below the 0.1 percent forecast: power law 0.07%, history 0.08%.

| Losses up to | Exponent | Tail from a loss of (percent) | Losses in the tail | Against the lognormal | Against the stretched exponential |
|---|---|---|---|---|---|
| 2007 | 4.10 | 2.63 | 300 | likelihood ratio -0.3, p = 0.648, so the test cannot tell the two apart | likelihood ratio -0.3, p = 0.645, so the test cannot tell the two apart |
| 2025 | 4.08 | 2.81 | 351 | likelihood ratio -0.6, p = 0.500, so the test cannot tell the two apart | likelihood ratio -0.7, p = 0.495, so the test cannot tell the two apart |

## Batch 2: daily 80 percent ranges for US stocks (G5)

| Period | Days | Inside the adaptive range | Inside the fixed-level range |
|---|---|---|---|
| all | 16819 | 80.0% | 80.1% |
| October 1987 | 22 | 59.1% | 54.5% |
| September 2008 to March 2009 | 146 | 79.5% | 77.4% |
| 2020 | 253 | 80.2% | 81.4% |
| 2022 | 251 | 78.9% | 76.5% |

Longest run of days outside the range: adaptive 6, fixed-level 6. Mean width: adaptive 2.27, fixed-level 2.25 percentage points.

## Batch 2: which industries fall most in a crash (G6)

| Peak | Trough | Market return | Industries | Rank correlation, tail beta | Rank correlation, beta |
|---|---|---|---|---|---|
| 1961-12-12 | 1962-06-26 | -27.7% | 43 | 0.33 | 0.37 |
| 1966-02-09 | 1966-10-07 | -20.3% | 47 | 0.50 | 0.51 |
| 1968-11-29 | 1970-05-26 | -36.8% | 48 | 0.65 | 0.60 |
| 1973-01-11 | 1974-10-03 | -48.2% | 49 | 0.48 | 0.54 |
| 1981-08-11 | 1982-08-12 | -20.2% | 49 | 0.62 | 0.53 |
| 1987-08-25 | 1987-12-04 | -33.1% | 49 | 0.06 | 0.05 |
| 1990-07-16 | 1990-10-11 | -20.8% | 49 | 0.22 | 0.04 |
| 1998-07-17 | 1998-10-08 | -21.9% | 49 | 0.13 | 0.02 |
| 2000-03-24 | 2002-10-09 | -49.2% | 49 | 0.41 | 0.45 |
| 2007-10-09 | 2009-03-09 | -54.6% | 49 | 0.46 | 0.46 |
| 2018-09-20 | 2018-12-24 | -20.4% | 49 | 0.34 | 0.36 |
| 2020-02-19 | 2020-03-23 | -34.2% | 49 | 0.48 | 0.43 |
| 2021-11-08 | 2022-10-14 | -25.6% | 49 | 0.54 | 0.33 |

## Batch 2: number forecasts

| Trial | Error (method) | Error (benchmark) | Extra |
|---|---|---|---|
| H1 | 32.611 | 49.468 | R squared out of sample 34.1%, against the plain mean 35.2% |
| I1 | 5.199 | 3.944 | 1 quarter ahead -26.2%, 4 quarters ahead -32.3%, against the random walk 8.6% |
| E3 | 0.131 | 0.191 | below the quantile 8.6%, benchmark 5.3%, fallback dates 8 |

## Batch 2 event check: US banks, March 2023 (described, not scored)

Each signal as a percentile of its own history up to that month (1.000 is the highest ever), and the odds of a 20 percent market fall from each model.

| Month end | Delta CoVaR size | Delta CoVaR change | Granger share | Autocorrelation trend | Variance trend | LPPLS share | G1 odds | G2 odds | G3 odds | F3 odds | Any warning |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2022-01 | 0.923 | 0.333 | 0.516 | 0.991 | 0.051 | 0.933 | 34% | 42% | 22% | 24% | no |
| 2022-02 | 0.914 | 0.280 | 0.517 | 0.988 | 0.113 | 0.824 | 41% | 50% | 29% | 25% | no |
| 2022-03 | 0.728 | 0.033 | 0.517 | 0.988 | 0.232 | 0.824 | 45% | 53% | 36% | 25% | yes |
| 2022-04 | 0.724 | 0.027 | 0.517 | 0.991 | 0.371 | 0.715 | 49% | 57% | 43% | 25% | yes |
| 2022-05 | 0.749 | 0.037 | 0.518 | 0.974 | 0.526 | 0.519 | 54% | 62% | 51% | 26% | yes |
| 2022-06 | 0.748 | 0.037 | 0.518 | 0.920 | 0.650 | 0.520 | 56% | 64% | 56% | 26% | yes |
| 2022-07 | 0.752 | 0.037 | 0.519 | 0.842 | 0.751 | 0.370 | 56% | 64% | 58% | 26% | yes |
| 2022-08 | 0.802 | 0.085 | 0.519 | 0.869 | 0.839 | 0.370 | 48% | 57% | 56% | 26% | yes |
| 2022-09 | 0.829 | 0.102 | 0.520 | 0.890 | 0.885 | 0.371 | 44% | 52% | 55% | 26% | yes |
| 2022-10 | 0.816 | 0.090 | 0.520 | 0.929 | 0.917 | 0.371 | 49% | 57% | 61% | 26% | yes |
| 2022-11 | 0.863 | 0.138 | 0.520 | 0.894 | 0.933 | 0.372 | 52% | 61% | 64% | 26% | yes |
| 2022-12 | 0.860 | 0.159 | 0.521 | 0.818 | 0.951 | 0.372 | 49% | 58% | 62% | 26% | yes |
| 2023-01 | 0.881 | 0.259 | 0.521 | 0.659 | 0.953 | 0.373 | 43% | 52% | 55% | 26% | yes |
| 2023-02 | 0.874 | 0.270 | 0.522 | 0.562 | 0.935 | 0.373 | 37% | 45% | 48% | 26% | no |

The Granger share was zero (no links) in every month shown, its lowest possible value. 57% of all forecast months were also zero, so ties make its percentile read about one half.

The banks industry fell 20% from 2023-02-07 to 2023-05-04, while the whole market moved -3%. The test target is a 20 percent fall of the whole market, which did not come, so the event check asks only whether the bank signals moved.

## Batch 2 event check: UK gilts, September 2022 (described, not scored)

Bank of England 20-year nominal spot yield at 2022-08-31: 3.251 percent. Percentiles are among 438 month ends from 1985-01.

| Measure at the end of August 2022 | Value | Percentile |
|---|---|---|
| 63-day volatility of daily changes (basis points) | 7.95 | 0.922 |
| 12-month change in the yield (percentage points) | 2.15 | 0.998 |
| Trend in autocorrelation (Kendall tau) | -0.248 | 0.203 |
| Trend in variance (Kendall tau) | 0.569 | 0.926 |

One event, with signals picked after it was known. A price test cannot see the pension funds' leverage that caused the crisis.

## Batch 2: tools and their self-checks

| Tool | Self-check | Result |
|---|---|---|
| BSADF statistic and its critical values (MM-248) | random walks are flagged at the end 4.2% of the time, and an explosive path is flagged | passed |
| LPPLS fit (MM-247) | a made-up bubble path ending 30 days ahead is found (fit: 30 days ahead) | passed |
| power law fit (MM-285) | a Pareto tail with exponent 3 is found (2.99) | passed |
| Granger link test (MM-280) | a real lead is found in 100 of 100 draws, a false one in 4 | passed |
| AR(1)-GARCH(1,1) fit (extends MM-267) | a simulated AR(1)-GARCH(1,1) path is recovered | passed |
| Bayesian VAR with the Minnesota prior (MM-108) | a tight prior gives the prior mean and a loose prior gives least squares | passed |
| leak check on daily data (MM-240) | a planted future daily value and a window past the forecast date raise errors | passed |

## All 51 KEEPs by status

| Card | Method | Job | Status |
|---|---|---|---|
| M-308 | MM-308 Scoring on data as first published | Grading the Desk's own forecasts | in use |
| M-309 | MM-309 Proper scores (Brier, log, interval and quantile scores) | Grading the Desk's own forecasts | in use |
| M-310 | MM-310 Calibration and sharpness checks | Grading the Desk's own forecasts | in use |
| M-311 | MM-311 The Diebold-Mariano test | Grading the Desk's own forecasts | in use |
| M-290 | MM-290 Extremizing the average of many forecasters | Better odds from many forecasts | in use |
| M-293 | MM-293 The combination puzzle: plain averages beat fitted weights | Better odds from many forecasts | failed |
| M-294 | MM-294 A plain average of several forecasts | Better odds from many forecasts | failed |
| M-305 | MM-305 Reading prediction market prices as odds | Better odds from many forecasts | on trial |
| M-306 | MM-306 The favorite-longshot bias | Better odds from many forecasts | on trial |
| M-066 | MM-066 Weighted conformal ranges | Honest ranges | in use |
| M-313 | MM-313 Split conformal ranges | Honest ranges | on trial |
| M-314 | MM-314 Adaptive conformal ranges | Honest ranges | in use |
| M-315 | MM-315 Conformal PID ranges (quantile tracking) | Honest ranges | in use |
| M-108 | MM-108 Bayesian VARs | Warning signals for crises and recessions | failed |
| M-110 | MM-110 Valuation and long-run stock returns | Warning signals for crises and recessions | failed |
| M-247 | MM-247 The LPPLS bubble model | Warning signals for crises and recessions | failed |
| M-248 | MM-248 The GSADF bubble test | Warning signals for crises and recessions | on trial |
| M-252 | MM-252 Credit growth and banking crises | Warning signals for crises and recessions | on trial |
| M-253 | MM-253 Credit booms and deeper recessions | Warning signals for crises and recessions | on trial |
| M-254 | MM-254 Household debt and slower growth | Warning signals for crises and recessions | in use |
| M-257 | MM-257 The credit-to-GDP gap | Warning signals for crises and recessions | on trial |
| M-259 | MM-259 The debt service ratio | Warning signals for crises and recessions | on trial |
| M-261 | MM-261 The excess bond premium | Warning signals for crises and recessions | on trial |
| M-263 | MM-263 The Chicago Fed financial conditions index (NFCI) | Warning signals for crises and recessions | in use |
| M-265 | MM-265 Growth at risk | Warning signals for crises and recessions | on trial |
| M-267 | MM-267 The GARCH benchmark for growth at risk | Warning signals for crises and recessions | in use |
| M-268 | MM-268 Economic policy uncertainty | Warning signals for crises and recessions | failed |
| M-270 | MM-270 Geopolitical risk | Warning signals for crises and recessions | failed |
| M-280 | MM-280 Connectedness among financial firms | Warning signals for crises and recessions | on trial |
| M-282 | MM-282 CoVaR | Warning signals for crises and recessions | failed |
| M-283 | MM-283 SRISK | Warning signals for crises and recessions | on trial |
| M-284 | MM-284 Marginal expected shortfall | Warning signals for crises and recessions | failed |
| M-285 | MM-285 A careful test for power-law tails | Warning signals for crises and recessions | failed |
| M-287 | MM-287 Early warning signals near tipping points | Warning signals for crises and recessions | failed |
| M-288 | MM-288 The yield curve | Warning signals for crises and recessions | on trial |
| M-289 | MM-289 The near-term forward spread | Warning signals for crises and recessions | on trial |
| M-098 | MM-098 The bootstrap (block bootstrap) | Guards against fooling ourselves | in use |
| M-155 | MM-155 False discovery rate control | Guards against fooling ourselves | in use |
| M-243 | MM-243 Invariant causal prediction | Guards against fooling ourselves | on trial |
| M-299 | MM-299 The Benjamini-Hochberg rule | Guards against fooling ourselves | in use |
| M-300 | MM-300 The deflated Sharpe ratio | Guards against fooling ourselves | on trial |
| M-301 | MM-301 A higher hurdle: a t-statistic of 3 | Guards against fooling ourselves | in use |
| M-302 | MM-302 The probability of backtest overfitting | Guards against fooling ourselves | on trial |
| M-303 | MM-303 Large replication: most anomalies fail | Guards against fooling ourselves | on trial |
| M-304 | MM-304 Large replication: most factors replicate | Guards against fooling ourselves | on trial |
| M-312 | MM-312 A Kelly check on stated edges | Guards against fooling ourselves | on trial |
| M-191 | MM-191 Neural networks | Test beds and AI evidence | on trial |
| M-240 | MM-240 The leak check for AI and back-tests | Test beds and AI evidence | in use |
| M-241 | MM-241 ForecastBench | Test beds and AI evidence | on trial |
| M-295 | MM-295 The M4 forecasting competition | Test beds and AI evidence | on trial |
| M-297 | MM-297 The M6 forecasting competition | Test beds and AI evidence | on trial |

Counts: in use 16, on trial 24, failed 11, retired 0.
