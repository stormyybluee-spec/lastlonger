# Methods scorecard: the time machine test, batch 1 (2026-12-27)

Plan version 7.0, Phase 4 (REQ-031). Every number below is computed by `tools/method_trial.py` from data downloaded on 27 December 2026. None is typed by hand. The plan (engine/methods/TRIAL_PLAN.md) was committed to git before any test ran, in commit 7363c35, and every change to it is listed in its section 11. The full results are in engine/methods/results.json, and each of the 51 methods has a card, engine/methods/M-xxx.md.

## In short

1. 18 forecasting methods were run as code on data as it was known at the time. Each was fitted only on years before each forecast and judged on later years, from 1985 on, against a simple benchmark. To pass, a method had to cut the benchmark's error by at least 2 percent and survive a luck check across all 18 tries.
2. 6 passed and are in use: household debt and growth (MM-254), the NFCI added to the yield curve (MM-263), extremizing the forecasters' average odds (MM-290), and three adaptive range methods (MM-314, MM-315, MM-066).
3. 7 are on trial, with a gain that was too small or could be luck: credit growth (MM-252), the credit-to-GDP gap (MM-257), the yield curve (MM-288), the near-term forward spread (MM-289), the excess bond premium (MM-261), split conformal ranges (MM-313) and growth at risk (MM-265).
4. 5 failed and are kept with their record: valuation and five-year stock returns (MM-110), policy uncertainty (MM-268), a plain average of three growth forecasts (MM-294), geopolitical risk (MM-270), and the advice to always use a plain average of forecasters (MM-293), because weights from past accuracy beat the plain average of recession odds by a small margin.
5. The 10 tools (scores, calibration checks, the Diebold-Mariano test, the block bootstrap, the false discovery rule, the higher hurdle, first-release data, the leak check and the GARCH benchmark) passed their self-checks and are in use. 23 items wait for batch 2.

## What this means for spotting breaks early

1. Only two signals earned their gain in the year before a recession: the yield curve and the near-term forward spread. Both raised the odds well above the base rate before all three recessions (for the yield curve: 48, 59 and 55 percent, against base rates of 30 to 36 percent), and crossed the warning line of twice the base rate before 2001 and 2007, not before 1990. Both also gave high recession odds in 2022 and 2023, when no recession came. With three US recessions in the main test, their gain could still be luck, so they stay on trial.
2. The excess bond premium's gain over the yield curve alone came from months already inside a recession, so it mostly confirms a downturn late. It did cross the warning line before all three recessions, but also in 8 false alarm runs.
3. The NFCI passed on its score, but its gain came from calm years, where it cut false alarms. Before each of the three recessions it gave lower odds than the yield curve alone: on average 25 against 64 percent before 1990, 44 against 70 before 2001, and 39 against 62 before 2007. The bond premium also lowered the odds before 2007 (45 against 63 percent). Credit markets looked calm right before the 2008 crisis. The Desk uses the NFCI as a check on false alarms, not as an early warning.
4. Credit growth and the credit-to-GDP gap ranked risky country-years above safe ones about as well as the published tests (AUROC about 0.68). But a crisis is rare in any one year, so their odds stay low and their gain in the score is small. At the warning line (odds at least twice the base rate), credit growth gave 10 warnings and none came before a crisis. The credit gap gave 26 warnings: 9 came before a crisis and 17 were false alarms.
5. Household debt growth predicted slower growth over the next three years, out of sample, and passed.
6. Ranges: the normal range covered 95 percent of outcomes when it claimed 80, so it was too wide. The adaptive ranges came closer to 80 percent and were narrower, which is why they passed. But in 2007Q4 to 2009Q2 the two narrowest (MM-314 and MM-315) covered 4 and 3 of the 7 quarters, against 5 for the normal range, and every range missed 3 of the 4 quarters of 2020.
7. Growth at risk beat its benchmark, a GARCH model with a constant mean, by a wide margin in the main score, but the luck check did not clear, so it stays on trial. A harder benchmark (a GARCH model with a moving mean) comes in batch 2.

## What the test does not cover yet

1. Episodes: the banking crises in the long history data (the Nordic crises of 1987 to 1991, Japan 1997, and the 2007 and 2008 wave in 12 countries) and the US recessions of 1990, 2001 and 2007 to 2009 are covered. The euro area crisis of 2010 to 2012 shows only through its 2008 banking crises. The UK gilt crisis of 2022 and the US bank failures of 2023 are not covered, because they were not recessions and came after the long history data end in 2020. They need event tests on market data in batch 2.
2. Hindsight: the long history data are today's values, not data as first published, and the bond premium and the NFCI are re-estimated with later data. Each card says which kind of data its test used.
3. Few events: 3 US recessions, 22 banking crisis starts and 11 quarters of falling GDP are in the main scores. A real gain can fail the luck check and a lucky one can pass. The live record after the test is the next check.
4. In use means one input to the Desk's odds, with its record. It is not a trading rule. Information, not instruction.

<!-- tables start: written by tools/method_trial.py report, do not edit by hand -->

## Verdicts of the 18 trials

| Trial | Method | Benchmark | Scored | Skill | With 2020 | Bootstrap p | Survives BH | t above 3 | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| A1 | MM-252 Credit growth (Schularick and Taylor) | the base rate | 646 | 0.9% | 0.9% | 0.005 | yes | yes | on trial |
| A2 | MM-257 Credit-to-GDP gap (Borio and Lowe) | the base rate | 612 | 4.9% | 4.9% | 0.142 | no | no | on trial |
| A3 | MM-254 Household debt and growth (Mian, Sufi and Verner) | past growth alone | 567 | 7.2% | 5.3% | 0.015 | yes | no | in use |
| A4 | MM-110 Dividend-price ratio and stock returns | each country's historical mean | 479 | -36.2% | -36.2% | 0.957 | no | no | failed |
| B1 | MM-288 Yield curve (Estrella and Mishkin) | the base rate | 454 | 8.2% | 12.4% | 0.127 | no | no | on trial |
| B2 | MM-289 Near-term forward spread (Engstrom and Sharpe) | the base rate | 454 | 8.3% | 12.8% | 0.104 | no | no | on trial |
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
| B2 | 0.1329 | 0.1450 | 0.4221 | 0.4712 | 0.718 | 67 |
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
| B2 | missed | hit, 6 months ahead | hit, 16 months ahead | hit, 9 months ahead | 3 | 16 |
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
| B2 | -2.4 | +7.7 | +0.1 | +5.5 | 38%, 86% |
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
| M-108 | MM-108 Bayesian VARs | Warning signals for crises and recessions | on trial |
| M-110 | MM-110 Valuation and long-run stock returns | Warning signals for crises and recessions | failed |
| M-247 | MM-247 The LPPLS bubble model | Warning signals for crises and recessions | on trial |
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
| M-282 | MM-282 CoVaR | Warning signals for crises and recessions | on trial |
| M-283 | MM-283 SRISK | Warning signals for crises and recessions | on trial |
| M-284 | MM-284 Marginal expected shortfall | Warning signals for crises and recessions | on trial |
| M-285 | MM-285 A careful test for power-law tails | Warning signals for crises and recessions | on trial |
| M-287 | MM-287 Early warning signals near tipping points | Warning signals for crises and recessions | on trial |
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

Counts: in use 16, on trial 30, failed 5, retired 0.
