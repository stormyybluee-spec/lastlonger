# The time machine test, batch 1: the plan, written before any test ran

Plan version 7.0, Phase 4 (REQ-031). Written on 27 December 2026 and committed to git before any method was run on the data. The data files were downloaded and their columns and date ranges were read before this plan was written. No signal was compared with any outcome before the commit. A change made after the run is listed at the end of this file with its reason, and the original text stays.

## 1. Why the test works this way

The Desk's AI already knows how past crises ended. So a test on the past must never rest on the AI's judgment. Every method runs as code. At each forecast date it may use only data and outcomes that were known at that date. It is fitted on older years and judged on later years it never saw. The AI's own judgment is scored only on live predictions about events after its training.

## 2. Two kinds of item

1. A forecasting method gives a warning, odds, a forecast or a range. It must pass this test before the Desk uses it.
2. A tool grades forecasts, guards against false finds, or supplies data. A tool is in use once it is coded and gives the right answer on known cases (the self-checks in tools/method_trial.py).

## 3. Status rules

- in use: a forecasting method that passed (section 6), or a tool that is coded and passes its self-checks.
- on trial: not yet tested, or tested with a gain that did not clear both the margin and the luck check.
- failed: tested, and no better than its benchmark (skill of zero or less). It is kept with its record.
- retired: taken out of use later. None yet.

## 4. Test years and the 2020 rule

1. Forecasts are judged from 1985 to the last date whose outcome is known. Everything before a forecast date can be used to fit the method at that date, and nothing after it.
2. The 2020 recession came from a pandemic, not from money, debt or markets. A method should not be praised for warning of it. So the main score leaves out forecasts whose outcome window includes 2020 output or recession months. A second score keeps them. Whether a method warned before 2020 is reported, but not scored as a hit.

## 5. Scores

1. Yes or no events: the Brier score (main), the log score (with probabilities kept between 0.001 and 0.999) and the area under the ROC curve (AUROC). For warnings, also hits, false alarms and lead time (described in 7.6, not used for the verdict).
2. Number forecasts: the squared error (main).
3. Ranges (80 percent central ranges): the interval score of Gneiting and Raftery 2007 with alpha 0.2 (main), plus the share of outcomes inside the range (coverage) and the mean width.
4. Quantiles (5 percent): the quantile score (main), plus the share of outcomes below the quantile.
5. Skill = 1 minus (the method's mean score divided by the benchmark's mean score), on the same forecast dates. Lower scores are better for all of these, so a skill of 0.10 means 10 percent less error than the benchmark.

## 6. The bar: margin and luck check

1. Margin: skill of at least 0.02 on the main score (2 percent less error than the named benchmark).
2. Luck check, part one: a moving block bootstrap of the score differences over time (blocks of 24 months, 8 quarters, or 3 years with all countries of a year kept together), 2,000 draws, seed 20261227. The p-value is the share of draws whose mean gain is zero or less.
3. Luck check, part two: the Benjamini-Hochberg rule at 10 percent across every forecasting method tried in this batch (18 tries, listed in section 7). Every try counts, failures included.
4. Verdict: in use if the skill is at least 0.02 and the method survives the Benjamini-Hochberg rule. Failed if the skill is zero or less. Otherwise on trial.
5. Also reported, not used for the verdict: the Diebold-Mariano test with a correction for overlapping windows, the t-statistic against the higher hurdle of 3.0, and the Holm correction.

## 7. The 18 forecasting methods in batch 1

### 7.1 Long-run crises and growth: 18 rich countries, yearly, 1870 to 2020 (family A)

Data: the Jorda, Schularick and Taylor Macrohistory database, release 6 (JSTdatasetR6.xlsx). These are today's values, not data as first published, because the release keeps no vintages. A pass here is weaker evidence than a pass on data as first published. As in Schularick and Taylor 2012, the world wars are left out: a pair is not used when any of its target years falls in 1914 to 1919 or 1939 to 1947. A value for year y counts as known at the end of year y.

A1. MM-252, credit growth (Schularick and Taylor 2012).
- Target: a banking crisis starts in the country in year t+1 (crisisJST).
- Signal: the change in log real bank loans (tloans divided by cpi) in years t, t-1, t-2, t-3 and t-4.
- Model: a pooled logit (one model for all countries, no country terms), fitted at each forecast year t on every country-year whose target year is t or earlier.
- Benchmark: the base rate (the share of crisis starts) in the same fitting data.
- Forecast years: 1984 to 2019 (target years 1985 to 2020).

A2. MM-257, the credit-to-GDP gap (Borio and Lowe 2002, the BIS gap).
- Target: a crisis starts in year t+1, t+2 or t+3.
- Signal: loans as a percent of nominal GDP, minus its one-sided Hodrick-Prescott trend. The smoothing value is 1,562.5, the yearly match of the BIS quarterly value of 400,000. The trend at year t uses data up to year t only, and needs at least 10 years of data.
- Model: a logit on the gap. Benchmark: the base rate for the three-year target.
- Forecast years: 1984 to 2017 (full three-year windows to 2020). A pair is used for fitting only when its whole window is known.
- Also reported, not scored: the hits and false alarms of the fixed BIS flags (gap above 2 and above 10). Those flags were set in 2010, after the 2008 crisis, so they are not a fair test. And a second score against A1's credit growth signal on the same three-year target, the benchmark the math map line names.

A3. MM-254, household debt and growth (Mian, Sufi and Verner 2017).
- Target: real GDP growth over the next three years (log real GDP in t+3 minus in t, with real GDP = rgdpbarro times pop).
- Signal: the change in household debt to GDP (thh over gdp, in percent) from t-3 to t, next to the past three-year growth.
- Model: pooled least squares on both. Benchmark: pooled least squares on past three-year growth only (the autoregressive benchmark).
- Forecast years: 1985 to 2017. The 2020 rule leaves out forecast year 2017 from the main score.

A4. MM-110, valuation (the dividend-price test of Goyal and Welch).
- Target: the real total return on stocks over the next five years (the sum of log(1 + eq_tr) minus the change in log cpi), country by country.
- Signal: the log dividend-price ratio (eq_dp) in year t.
- Model: least squares for each country, fitted on years whose five-year return is known. Benchmark: the country's own historical mean five-year return. A country is forecast only once it has at least 20 fitting years.
- Forecast years: 1985 to 2015. The CAPE half of this method waits, because it needs earnings data from the Shiller site, which refused the machine (BLK-038).

### 7.2 US recessions, monthly (family B)

Data: the Federal Reserve H.15 release (monthly averages of the 10-year Treasury yield, RIFLGFCY10_N.M, and the 3-month Treasury bill rate, RIFSGFSM03_N.M), the Gurkaynak, Sack and Wright zero-coupon curve (feds200628.csv), the excess bond premium (ebp_csv.csv), the Chicago Fed NFCI (weekly, averaged by month), and the news-based policy uncertainty index (US_Policy_Uncertainty_Data.xlsx). Recession months come from the NBER chronology: the months after each peak, up to and including the trough.

- Target: at least one recession month in the next 12 months.
- Labels: at forecast month T, a model is fitted only on months up to T minus 36. So every label it uses had been fixed by an NBER announcement before T. The longest announcement delay since 1980 was 21 months.
- Forecast months: January 1985 to December 2023 (outcome windows to December 2024). The 2020 rule leaves out March 2019 to April 2020 from the main score.
- Yields are not revised, so they are as known at the time. The excess bond premium and the NFCI are re-estimated with later data, so tests that use them carry some hindsight. This is disclosed with each result.

B1. MM-288, the yield curve (Estrella and Mishkin 1998): a probit on the 10-year minus 3-month spread. Benchmark: the base rate. Fitting starts in April 1953.

B2. MM-289, the near-term forward spread (Engstrom and Sharpe 2019): a probit on the 3-month forward rate 18 months ahead (from the zero-coupon curve, averaged over the days of the month) minus the 3-month bill rate. Benchmark: the base rate. Second score: against B1 on the same months. Fitting starts in June 1961.

B3. MM-261, the excess bond premium (Gilchrist and Zakrajsek 2012): a probit on the spread and the premium. Benchmark: a probit on the spread alone, fitted on the same months (from January 1973).

B4. MM-263, the NFCI (Brave and Butters 2011): a probit on the spread and the NFCI. Benchmark: the spread alone on the same months (from January 1971).

B5. MM-268, policy uncertainty (Baker, Bloom and Davis 2016): a probit on the spread and the log of the index. Benchmark: the spread alone on the same months.

### 7.3 Forecasters' odds, quarterly (family C)

Data: the Survey of Professional Forecasters, individual answers (SPFmicrodata.xlsx, sheet RECESS), and real GDP growth as first published (routput_first_second_third.xlsx from the Philadelphia Fed real-time data set).

- Target: real GDP falls in the quarter after the survey quarter (the RECESS2 question), measured by the first published growth rate being below zero. A second score uses the latest published growth.
- Fitting at survey quarter s uses only target quarters up to s-1. The first release of quarter s-1 comes out before the survey deadline.
- Target quarters: 1985Q1 to the latest quarter with a first release. The 2020 rule leaves out 2020Q1 to 2020Q4 from the main score.
- Benchmark for C1 and C2: the plain mean of the individual probabilities (the Philadelphia Fed's Anxious Index).

C1. MM-290, extremizing (Baron and others 2014): p_ext = p^a / (p^a + (1-p)^a), applied to the plain mean, with a fitted on past quarters by the lowest Brier score and kept between 0.2 and 5. The median is reported next to it, not scored.

C2. MM-293, fitted weights (the combination puzzle, Claeskens and others 2016): each forecaster's weight is 1 over the forecaster's past mean Brier score (at least 0.01), for forecasters with at least 8 scored forecasts. Others get the mean weight. This tests the fitted weights. If they do not clear the bar, the puzzle holds on these data, and MM-293's advice (use the plain average) is in use. If they clear it, MM-293 has failed here.

C3. MM-294, a simple combination (Wang, Hyndman and others 2023): the plain average of three forecasts of next-quarter real GDP growth: the last first-published growth (a random walk), an AR(1) model fitted on first-published growth, and the survey median (drgdp3). Benchmark: the survey median alone. Score: squared error against first-published growth. The random walk and the AR(1) alone are reported, not scored.

### 7.4 Honest ranges, quarterly (family D)

Data: the survey median forecast of next-quarter real GDP growth (drgdp3) and the first-published outcome, as in C3.

- Target: an 80 percent central range for next-quarter growth.
- Benchmark: the normal range, the forecast plus or minus 1.2816 times the root mean squared error of all past errors known at the time.
- Target quarters and the 2020 rule as in 7.3. Coverage is also reported for 2007Q4 to 2009Q2 and for 2020.

D1. MM-313, split conformal (Lei and others 2018): the forecast plus or minus the k-th smallest absolute past error, with k = ceiling(0.8 (n+1)).

D2. MM-314, adaptive conformal inference (Gibbs and Candes 2021): the level is updated each quarter, as each outcome becomes known, by alpha(t+1) = alpha(t) + 0.05 (0.2 - miss(t)), and the range is the forecast plus or minus the (1 - alpha(t)) quantile of absolute past errors. A level above 1 uses the largest past error, and a level below 0 gives a width of zero.

D3. MM-315, conformal PID, the quantile tracking part only (Angelopoulos and others 2023): the half-width is updated by q(t+1) = q(t) + eta (miss(t) - 0.2), with eta equal to one quarter of the root mean squared error of past errors at the first test quarter, starting from the split conformal value, and never below zero. The integrator and the scorecaster parts are not tested in batch 1.

D4. MM-066, weighted conformal (Barber and others 2023): past absolute errors get weights 0.95 to the power of their age in quarters, the new point gets weight 1 at infinity, and the range is the forecast plus or minus the weighted 80 percent quantile.

### 7.5 Growth at risk, quarterly (family E)

Data: real GDP growth as first published (as in 7.3), the NFCI averaged by quarter, and the historical geopolitical risk index (data_gpr_export.xls, the GPRH column, see change 1 in section 11) averaged by quarter.

- Target: the mean of first-published annualized growth over the next four quarters.
- Forecast quarters: 1985Q1 to the last quarter whose four target quarters are published. A pair is used for fitting only when its four target quarters are published. The 2020 rule leaves out forecast quarters 2019Q1 to 2020Q3 from the main score.
- Score: the quantile score at 5 percent.

E1. MM-265, growth at risk (Adrian, Boyarchenko and Giannone 2019): a quantile regression at 5 percent of the target on current growth and the NFCI. Benchmark: the 5 percent quantile from a GARCH(1,1) model with normal errors fitted on quarterly first-published growth (the benchmark that MM-267 used): the model's mean minus 1.645 times the standard deviation of the four-quarter mean, from its variance forecasts for each of the four quarters. Second score: a quantile regression on current growth alone.

E2. MM-270, geopolitical risk (Caldara and Iacoviello 2022): E1's regression plus the GPR index. Benchmark: E1's regression without it.

### 7.6 Hits, false alarms and lead time (described, not scored)

A warning is a forecast probability at least twice the base rate in its fitting data. For US recessions, a recession is hit when a warning falls in the 12 months before its peak, and the lead time is counted from the first month of that run of warnings. For crises, a crisis is hit when a warning falls in the target window before it. A false alarm is a warning whose window holds no event.

## 8. Tools in batch 1

These are in use once coded and self-checked: MM-309 (Brier, log, interval and quantile scores), MM-310 (reliability tables and coverage), MM-311 (the Diebold-Mariano test), MM-098 (the block bootstrap), MM-299 and MM-155 (the Benjamini-Hochberg rule), MM-301 (the t-statistic against 3.0, and Holm), MM-308 (first-published data, with a second score on the latest data in families C and D), MM-240 (a leak check: every input carries the date it became known, the code refuses any input dated after the forecast date, and a planted future value must be caught), and MM-267 (the GARCH(1,1) benchmark for growth at risk).

## 9. Left for batch 2, with the reason

- MM-253 (the output path after credit booms), MM-108 (Bayesian VARs), MM-285 (power law tails), MM-287 (early warning signals near tipping points), MM-247 and MM-248 (bubble tests), and the stock market part of MM-314: they need more code, daily prices, or both.
- MM-259 (the debt service ratio) and the quarterly BIS gap: the BIS data service could not be reached from this session (BLK-035).
- MM-280, MM-282, MM-283 and MM-284 (systemic risk from bank stock prices): no free daily price source is confirmed yet.
- MM-305 and MM-306 (prediction markets): need a pull of settled markets from the Kalshi API.
- MM-241, MM-295 and MM-297 (ForecastBench and the M4 and M6 competitions): test beds for later batches.
- MM-300, MM-302, MM-303, MM-304, MM-312 and MM-243: guards for the Desk's own back-tests and stated edges, to be coded when those back-tests exist.
- MM-191 (neural networks): no test is planned until a simple method has passed on the same data.

## 10. What the test cannot show

1. Family A uses today's values of history, not data as first published.
2. The excess bond premium and the NFCI are re-estimated with later data.
3. The NBER dates are the final dates, with a 36-month gap so that each was known at the forecast date.
4. Few crises and recessions fall in the test years, so a real gain can fail the luck check, and a lucky one can pass. The live record after the test is the next check.
5. Passing makes a method in use as one input to the Desk's odds. It does not make it a trading rule. Information, not instruction.

## 11. Changes

### Made before the run (27 December 2026, after the plan commit, before any method ran)

1. Family E uses the historical geopolitical risk index (the GPRH column, monthly from 1900), not the GPR column. Reason: the GPR column starts in 1985, so E2 would have no fitting data at its first forecast. Both columns come from the same file and the same authors.
2. Family A leaves out a pair when any year it uses, signal or target, has consumer price inflation above 100 percent. Reason: hyperinflation years (for example Germany in 1923) give stock returns in the billions of percent, which would swamp the least squares fits. Values of zero or below in loans, GDP, prices, household debt or the dividend-price ratio count as missing, because their logs or ratios are not defined.
3. If a model cannot be fitted at a forecast date, its forecast for that date is its benchmark's simplest form: the base rate for a probit or logit, the fitting data's 5 percent quantile for a quantile regression, and a normal quantile from the fitting data's mean and spread for the GARCH model. The number of such dates is reported with each result.
4. Three quarters have no first release in the real-time file: 1995Q4 (the first estimate was cancelled in a government shutdown) and 2025Q3 and 2025Q4 (no first, second or third release is listed). For 1995Q4 the earliest published value (the second release) is used as its first published value. Target quarters 2025Q3 and 2025Q4 are left out of families C and D, and survey quarters whose last known quarter has no early release are left out of C3. Reason: the first run stopped with an error at this point. No result had been written or shown, so no signal had been compared with any outcome.

### Made after the run

1. Two descriptive reports were added to family B after the verdicts were seen. They do not change any verdict. First, the Brier gain over the benchmark is split into three groups of months: calm months (no recession in the next year), the months before a recession starts, and the months inside a recession. Second, the highest and mean recession odds each method gave in 2022 and 2023, when the yield curve was inverted and no recession followed. Reason: the NFCI test passed on its score but gave no warning ahead of the 1990 and 2007 recessions, so the reader needs to see whether a gain is early warning or something else.
2. A third descriptive report was added to family B: each method's mean odds in the 12 months before each recession, next to its benchmark's. Reason: the warning line (twice the base rate) depends on each model's fitting data, and models whose data start in the 1970s began with a base rate of 30 to 47 percent, so the line alone could mislead. The mean odds do not depend on the line.
3. Every forecast of every trial is saved in engine/methods/forecasts/ (one CSV per trial), so the scores can be recomputed without the raw data files, which are not stored in the repository.
4. Fixed on 30 December 2026, during Phase 5. The code that reads the zero-coupon curve file treated any parameter at or below -999 as missing. The file's only missing code is exactly -999.99 (one parameter before 1980), so the rule also removed real values: 87 days of one parameter from 2010 to 2023 and 32 days of another from 2018 to 2026. On those days the forward rate was wrong, and so was the month's near-term forward spread. Only trial B2 (MM-289) reads this file. Batch 1 was run again with the fix. Every other trial gave the same result, and B2 stays on trial: its gain over the base rate is now 6.2 percent (was 8.3), its p-value 0.132 (was 0.104), its gain over the yield curve alone 0.7 percent (was 2.9), and its mean odds in 2022 and 2023 are 45 percent (was 38). Its odds in the 12 months before each of the three recessions did not change, and the luck check across all 30 tries of both batches gives the same answer. How it was found: the gauge board of Phase 5 (tools/fault_scan.py) gave a forward spread of 58.6 points for November 2026. The board now checks the curve formula against the file's own fitted yields on every day.
