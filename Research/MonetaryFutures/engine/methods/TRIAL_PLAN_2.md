# The time machine test, batch 2: the plan, written before any test ran

Plan version 7.0, Phase 4 (REQ-031), batch 2. Written on 27 December 2026 and committed to git before any batch 2 method was run on the data. The data files were downloaded and their columns and date ranges were read before this plan was written. No signal was compared with any outcome before the commit. A change made after the run is listed at the end of this file with its reason, and the original text stays.

Batch 1 (engine/methods/TRIAL_PLAN.md, results in engine/methods/results.json) stays as it was. Sections 1, 2, 3 and 5 of the batch 1 plan apply here too: every method runs as code, it may use only data known at each forecast date, it is fitted on older years and judged on later ones, and the AI's own judgment is never part of a score.

## 1. What batch 2 adds

Batch 1 tested credit, the yield curve, the forecasters' odds, honest ranges and growth at risk. It left out the tests that need stock and house prices, more code, or both. Batch 2 tests 12 methods in five families:

1. Bubble tests on house and stock prices (family F).
2. Stress signals from daily stock and bank returns (family G).
3. How deep a recession gets after a credit boom (family H).
4. A Bayesian forecasting model on data as first published (family I).
5. Growth at risk against a stronger benchmark (trial E3).

It also runs two event checks that batch 1 could not cover: US banks in 2023 and UK government bonds (gilts) in 2022 (section 9).

## 2. Data, and what changed from the math map

1. Kenneth French data library, daily files built from the October 2026 CRSP database: the US stock market return (Mkt-RF plus RF, from 1 July 1926 to 30 October 2026) and the returns of 49 industry portfolios, value weighted. Missing values (-99.99 or -999) count as missing. These are today's values, but past stock returns are almost never revised. The industry groups are built with today's industry codes.
2. OECD analytical house price indicators (sdmx.oecd.org, quarterly, seasonally adjusted): real house prices and the price-to-rent ratio, from 1970 for most countries. These are today's values, not data as first published.
3. The Macrohistory database, release 6 (as in batch 1): yearly stock prices, dividends, consumer prices, GDP per person, bank loans and crisis dates. Today's values.
4. The Philadelphia Fed Real-Time Data Set: real output (ROUTPUTQvQd.xlsx) and the output price index (PQvQd.xlsx), one column per quarterly vintage from 1965Q4. These are the data as known at each date. First releases come from the batch 1 file.
5. The Federal Reserve H.15 3-month Treasury bill rate and the Chicago Fed NFCI, as in batch 1.
6. Bank of England daily nominal government yield curve (glcnominalddata.zip), for the gilt event check only.

Two changes from the sources the math map named, with the reason:

1. The math map named Robert Shiller's long-run US stock data for MM-247, MM-248, MM-285 and MM-287. That data site reset the connection (BLK-038), so batch 2 uses the French daily data for US stocks and the Macrohistory database for stock prices and dividends in 16 countries.
2. The math map named the Dallas Fed International House Price Database for MM-248. Its file links answered "not found" to the download script, and a real browser opened the page but found no file link, so batch 2 uses the OECD house price indicators, which hold the same kind of series (real house prices and the price-to-rent ratio).

## 3. The bar, the verdict and the 2020 rule

1. Scores, skill, margin and luck check as in batch 1: skill of at least 0.02 on the main score, a moving block bootstrap with 2,000 draws and seed 20261227, and the Benjamini-Hochberg rule at 10 percent across the 12 tries of batch 2 (listed in sections 4 to 8). Every try counts, failures included.
2. Verdict: in use if the skill is at least 0.02 and the try survives the Benjamini-Hochberg rule. Failed if the skill is zero or less. Otherwise on trial.
3. Also reported, not used for the verdict: the Diebold-Mariano test, the t-statistic against 3.0, the Holm correction, and the Benjamini-Hochberg rule across all 30 tries of batches 1 and 2 together. Batch 1 verdicts do not change in batch 2.
4. The 2020 rule from batch 1 applies to every family: the main score leaves out forecasts whose outcome window includes the pandemic, and a second score keeps them. The exact dates are given with each family.
5. If a model cannot be fitted at a forecast date, its forecast is its benchmark's simplest form (batch 1 plan, section 11, change 3): the base rate for a logit, the mean for least squares, and a normal quantile from the fitting data's mean and spread for a GARCH model. The count of such dates is reported.
6. Warnings, hits and false alarms are described, not scored. For a logit, a warning is a probability at least twice the base rate in its fitting data. For a bubble flag, the warning is the flag. Each method's mean probability in the 12 months (or 4 quarters, or 1 year) before each event is reported next to its benchmark's, because a warning line can mislead when the base rate is high.

## 4. Family F: bubble tests (MM-248 and MM-247)

### F1. MM-248 on house prices (Phillips, Shi and Yu 2015)

- Countries: every country in the OECD file whose quarterly price-to-rent series starts by 1995Q1, leaving out area totals (euro area, OECD): 21 countries.
- Timing: at the end of quarter t, the latest known value is quarter t-1 (one quarter of publication delay).
- Signal: the backward sup ADF statistic (BSADF) of the log price-to-rent ratio at quarter t-1. For every window that ends at t-1 and is at least 29 quarters long, run the regression of the quarterly change on a constant, the last level and one lagged change. The statistic is the largest t-value of the last level across those windows. The minimum window of 29 quarters comes from the Phillips, Shi and Yu rule (0.01 plus 1.8 over the square root of the sample size) for a series of 226 quarters (1970Q1 to 2026Q2).
- Flag: the statistic is above its 95 percent critical value. Critical values come from 2,000 simulated random walks without drift, one for each series length.
- Benchmark (the math map's simple rule): the log price-to-rent ratio at t-1 is more than 2 standard deviations above its one-sided Hodrick-Prescott trend (smoothing value 400,000, the BIS value for quarterly data). The trend uses data up to t-1 only. The standard deviation is that of all earlier gaps (at least 8). The rule starts once a series has 29 quarters, like the bubble test.
- Target: within the next 12 quarters (t to t+11), the real house price falls at least 10 percent below its highest level since quarter t-1.
- Model: a pooled logit of the target on the flag (method) and on the benchmark's flag (benchmark), fitted at each quarter t on every country-quarter whose target was known by t (target quarters up to t-1, so forecast quarters up to t-13).
- Forecast quarters: 1985Q1 to the last quarter whose 12 target quarters are published. Score: Brier. Luck check blocks: 8 quarters, all countries of a quarter kept together.
- 2020 rule: the main score leaves out forecast quarters whose window includes 2020Q1 or 2020Q2 (forecast quarters 2017Q3 to 2020Q2).
- Also reported: the same comparison against the base rate, the hits and false alarms per country bust, and the US flags from 2000 to 2007.

### F2. MM-248 on stock prices (Phillips, Shi and Yu 2015)

- Countries: the 16 Macrohistory countries with stock data. A value for year y counts as known at the end of year y.
- Signal: the BSADF statistic of the log price-to-dividend ratio (minus the log of eq_dp), with a minimum window of 24 years (the same rule gives 24 for 150 years of data) and one lagged change. Only the latest unbroken run of years is used.
- Flag and critical values as in F1.
- Benchmark: the 2 standard deviation rule on the log price-to-dividend ratio, with a one-sided Hodrick-Prescott trend (smoothing value 1,562.5, as in batch 1 trial A2).
- Target: within the next 3 years (y+1 to y+3), the real stock price falls at least 30 percent below its highest level since year y. The real stock price is the running product of 1 plus eq_capgain, divided by consumer prices.
- Model: pooled logits as in F1, fitted at year y on every pair whose target was known by y (forecast years up to y-3).
- The batch 1 rules apply: the world wars are left out (a pair is not used when any of its years falls in 1914 to 1919 or 1939 to 1947), and so is any pair with a year of consumer price inflation above 100 percent.
- Forecast years: 1985 to 2017. Score: Brier. Blocks: 3 years. 2020 rule: forecast year 2017 is left out of the main score.

### F3. MM-247, the log-periodic power law singularity (LPPLS) bubble indicator (Sornette and others)

- Data: the log of the US stock market total return index (French daily data).
- At the last trading day T of each month, fit the LPPLS model on six windows ending at T: 126, 252, 378, 504, 630 and 756 trading days. The model is ln p(t) = A + B (tc - t)^m + C1 (tc - t)^m cos(omega ln(tc - t)) + C2 (tc - t)^m sin(omega ln(tc - t)). For each window: a grid search over tc (10 values from 1 day to 20 percent of the window after T), m (0.1 to 0.9 in steps of 0.1) and omega (6 to 13 in steps of 1), with A, B, C1 and C2 fitted by least squares at each grid point, then a Nelder-Mead search from the best grid point inside the same bounds, at most 200 steps.
- A window shows a bubble when its fit has B below zero, a damping value m|B| / (omega |C|) of at least 0.5 (|C| is the square root of C1 squared plus C2 squared), and at least 2.5 oscillations, (omega / pi) ln((tc - t1) / (tc - T)), where t1 is the window's first day.
- Signal: the share of the six windows that show a bubble (0 to 1).
- Target (used for F3 and G1 to G3): within the next 252 trading days, the market total return index falls at least 20 percent below its highest level since T.
- Model: a logit of the target on the signal. Benchmark: the base rate (random timing). Fitted at T on every month whose 252 days had passed by T.
- Forecast months: January 1960 to the last month whose 252 days end by 30 October 2026. Score: Brier. Blocks: 24 months.
- 2020 rule: the main score leaves out forecast months whose window contains any trading day from 20 February to 23 March 2020.
- The math map also named a comparison with GSADF. US stock dividends are not in the French files, so that comparison is F2 (other countries' price-to-dividend ratios, and the US), not a second score here.

## 5. Family G: stress signals from daily stock and bank returns

Common to G1 to G3: the target, forecast months, blocks and 2020 rule of F3. The benchmark is a logit on the log of realized market volatility over the last 63 trading days (rolling volatility, as the math map's lines for MM-282, MM-280 and MM-287 name). The method adds its signal to that logit.

### G1. MM-282, Delta CoVaR of banks (Adrian and Brunnermeier 2016)

- At each month end T, on the last 504 trading days: a quantile regression at 5 percent of the daily market return on the daily return of the banks industry portfolio. Delta CoVaR is the slope times the banks' 5 percent quantile minus their median, over the same days. It is negative, and a larger size means more systemic risk.
- Signal: the 12-month change in the size of Delta CoVaR (the size at T minus the size 12 months earlier), so a rise in bank-driven tail risk is positive.
- The market return includes the banks themselves, which makes the link a little stronger than in the paper. This is disclosed.

### G2. MM-280, the Granger network among financial industries (Billio and others 2012)

- Monthly returns of four financial industries (banks, insurance, real estate, and trading and other finance), compounded from daily returns.
- At each month end T, on the last 36 months, for each of the 12 ordered pairs: a least squares regression of one industry's return on its own last return and the other's last return. A link counts when the other's coefficient has a two-sided p-value below 0.05 (t distribution).
- Signal: the share of the 12 links that count. The paper filtered returns through a GARCH model first and used single firms, not industries. Neither is done here.

### G3. MM-287, early warning signals of a tipping point (critical slowing down)

- At each month end T, on the last 504 trading days of daily log market returns: the lag-one autocorrelation and the variance in rolling 63-day windows (442 windows), and the Kendall tau of each against time.
- Signal: both Kendall taus (a rise in autocorrelation and a rise in variance).
- Also reported: the AUROC of each tau alone.

### G4. MM-285, power law tails (Clauset, Shalizi and Newman 2009)

- At the end of each year Y from 1959 to 2025, on all daily market returns from July 1926 to Y: fit a power law to daily losses. The tail start is chosen by the smallest Kolmogorov-Smirnov distance, from candidates between the 90th and 99.5th percentile of losses, and the exponent by maximum likelihood.
- Forecast: the 0.1 percent quantile of daily returns in year Y+1, from the power law tail.
- Benchmark: historical simulation, the 0.1 percent sample quantile of all past daily returns (linear interpolation).
- Score: the quantile score at 0.001 on every trading day of year Y+1. Blocks: 252 trading days.
- 2020 rule: the main score leaves out the days of 2020.
- Also reported, not scored: the share of days below each quantile, and likelihood ratio tests of the power law against the lognormal and the stretched exponential (Vuong), on losses up to 2007 and up to 2025.

### G5. MM-314, the stock market part: adaptive ranges for daily returns (Gibbs and Candes 2021)

- Scale: an exponentially weighted variance of past daily returns (decay 0.94, known before the day).
- Score of a past day: its absolute return divided by that day's scale.
- Benchmark: the fixed-level range, the scale times the k-th smallest of the last 1,250 scores, with k equal to the ceiling of 0.8 times 1,251 (an 80 percent range).
- Method: adaptive conformal inference, with the level updated each day by alpha(d+1) = alpha(d) + 0.005 (0.2 - miss(d)), starting at 0.2, the range using the (1 - alpha) quantile of the same 1,250 scores. A level above 1 uses the largest score, and a level below 0 gives a width of zero, as in batch 1 trial D2.
- Test days: 4 January 1960 to 30 October 2026. Score: the interval score with alpha 0.2. Blocks: 252 trading days. 2020 rule: the main score leaves out the days of 2020.
- Also reported: coverage overall and in October 1987, September 2008 to March 2009, 2020 and 2022, and the longest run of misses.
- MM-314 keeps its batch 1 status for growth ranges. This result is added to its card for daily stock ranges.

### G6. MM-284, marginal expected shortfall (Acharya and others 2017)

- Episodes: every fall of at least 20 percent in the market total return index from a peak, with the peak from 1960 on. The peak is the highest close before the fall, and the trough is the lowest close before the index passes the peak again. Episodes found by code from the data.
- For each episode and each of the 49 industries with data, on the 252 trading days ending at the peak: the beta to the market, and the tail beta, which is the industry's mean return on the market's worst 5 percent of days divided by the market's mean return on those days (MES over the market's MES).
- Forecast of each industry's return from peak to trough: beta times the market's return over the episode (benchmark), and tail beta times the market's return (method). Both use the market's realized fall, so the test asks only which industries fall more in a crash, not when it comes.
- Score: squared error over industries and episodes. Luck check: a bootstrap that draws whole episodes. 2020 rule: the episode that starts in February 2020 is left out of the main score.
- Also reported: the rank correlation of each forecast with the realized returns, episode by episode.

## 6. Family H: how deep a recession gets after a credit boom (MM-253)

Jorda, Schularick and Taylor 2013, on the Macrohistory database.

- Peaks: a year t is a peak when log real GDP per person (rgdpbarro) is higher than in t-1 and t+1. A trough is a year lower than t-1 and not higher than t+1. A peak is known at the end of t+1, so the forecast is made then.
- Target: 100 times the change in log real GDP per person from the peak to five years later (t to t+5).
- Signals: the average yearly change in bank loans as a percent of GDP (100 times tloans over gdp) over the expansion from the last trough to the peak (excess credit), and a dummy for a crisis start (crisisJST) from t-2 to t+1. The paper used t-2 to t+2, but t+2 is not known at the forecast date.
- Method: pooled least squares of the target on the first year's change (t to t+1, known), the crisis dummy and excess credit. Benchmark: pooled least squares on the first year's change alone. Second score: the plain mean of past five-year paths (the math map's unconditional path).
- Fitting at origin t+1 uses peaks whose five years were known (t' + 5 up to t+1). The world wars and inflation above 100 percent are left out as in F2 (any year from t to t+5).
- Forecast origins: 1985 to 2015 (peaks 1984 to 2014). No five-year window reaches 2020. Score: squared error. Blocks: 3 years by origin year.

## 7. Family I: a Bayesian vector autoregression on data as first published (MM-108)

- At each origin quarter s, the vintage dated s holds real output and the price index up to quarter s-1. Variables: real GDP growth and inflation (400 times the quarterly change in logs) and the 3-month Treasury bill rate (quarterly mean of the monthly H.15 series, not revised), from 1960Q1 to s-1.
- Method: a four-lag Bayesian VAR with the Minnesota prior, fitted equation by equation (posterior mean). Prior mean 0 on every lag of GDP growth, 1 on the first own lag of inflation and of the bill rate, 0 elsewhere. Prior standard deviation 0.2 over the lag number for own lags, and 0.2 times 0.5 times the ratio of residual scales over the lag number for other variables' lags. The constant has a loose prior. Residual scales come from four-lag autoregressions on the same data.
- Benchmark: a four-lag autoregression of GDP growth by least squares. Also reported: the random walk (last growth for every horizon).
- Target: first-published GDP growth in quarters s, s+1, s+2 and s+3. Main score: the mean of the four squared errors at each origin. Also reported: each horizon alone.
- The math map line also named payrolls. They are left out to keep the model small.
- Origins: 1985Q1 to the last origin whose four quarters have a first release (the 1995Q4 rule of batch 1 applies). 2020 rule: origins 2019Q2 to 2020Q4 are left out of the main score. Blocks: 8 quarters.

## 8. Trial E3: growth at risk against an AR-GARCH benchmark (MM-265)

- Same target, data, forecast quarters, 2020 rule and score as batch 1 trial E1 (the 5 percent quantile of mean growth over the next four quarters, first-published).
- Method: E1's quantile regression on current growth and the NFCI.
- Benchmark: an AR(1)-GARCH(1,1) model with normal errors, fitted by maximum likelihood on the first-published quarterly growth known at the forecast date. Its 5 percent quantile of the four-quarter mean uses the AR forecasts for the mean, and the GARCH variance forecasts carried through the AR terms for the spread. If the fit fails, or the AR term or the GARCH terms are 1 or more, the fallback of section 3.5 is used.
- Why: E1 beat a constant-mean GARCH model but failed the luck check. This benchmark is harder to beat, so this try cannot favor E1. MM-265's status after batch 2 is set by E3, and the E1 record stays on its card.

## 9. Event checks, described, not scored

1. US banks, March 2023: for each month end from January 2022 to February 2023, the G1, G2, G3 and F3 signals as a percentile of their own history, the fitted probabilities of G1 to G3 and F3, and whether any crossed its warning line. Also the banks industry's fall in March 2023 and the market's.
2. UK gilts, September 2022: on the Bank of England 20-year nominal spot yield, at the end of August 2022 (before the fiscal statement of 23 September 2022): the 63-day realized volatility of daily changes, the 12-month change in the yield, and the two Kendall taus of G3 on daily changes, each as a percentile of month ends since 1985. One event, and signals picked after it was known, so this is a description, not a test. A price test cannot see the leverage of pension funds that caused the crisis. This is disclosed.
3. The run-up to 2007: the F1 flags for the US from 2000 to 2007, and for every country whose real house prices fell at least 10 percent after 2006.

## 10. Tools in batch 2

These are in use once coded and checked on known cases: the BSADF statistic and its simulated critical values (part of MM-248, checked on random walks and on an explosive path), the LPPLS fit (part of MM-247, checked on a made-up bubble path with a known end), the power law fit (part of MM-285, checked on a Pareto sample), the Granger link test (checked on made-up pairs with and without a link), the AR-GARCH fit (an extension of MM-267, checked on a simulated path), the Bayesian VAR (checked to give the prior mean when the prior is tight and least squares when it is loose), and the leak check (MM-240) on daily data with a planted future value.

## 11. Still waiting after batch 2, with the reason

- MM-259 (the debt service ratio) and the quarterly BIS gap: BLK-035.
- MM-283 (SRISK): needs firm-level debt and market values, not pulled.
- MM-305, MM-306 and MM-312 (prediction markets): the Kalshi market list gave 11 settled Fed decision markets and 21 settled CPI markets, and answered 9 of this session's 17 requests with "too many requests". That is too few markets for a calibration test. They wait for a fuller, slower pull.
- MM-241, MM-295 and MM-297 (ForecastBench and the M4 and M6 competitions): test beds for later work.
- MM-300, MM-302, MM-303, MM-304 and MM-243: guards for back-tests of trading signals. The Desk has none, and batch 2 tests no trading rule.
- MM-191 (neural networks): the data it names is blocked (BLK-038), and the few events in these tests would let a network overfit.
- The CAPE half of MM-110: BLK-038.

## 12. What the test cannot show

1. Houses, stock prices and the Macrohistory data are today's values. Only family I and trial E3 use data as first published.
2. Few busts and crashes fall in the test years, so a real gain can fail the luck check and a lucky one can pass. The live record is the next check.
3. The event checks pick their signals after the events were known.
4. Passing makes a method in use as one input to the Desk's odds. It does not make it a trading rule. Information, not instruction.

## 13. Changes

### Made before the run

These were found while checking the code against this plan line by line, after a first run stopped with an error in the gilt check (section 9). That run wrote no results and printed none, so no outcome had been read.

1. F1, the fitting rule. The bracket in section 4 says "forecast quarters up to t-13". The rule in the same sentence (a target known by t, with one quarter of publication delay) gives forecast quarters up to t-12, because the target of forecast quarter t' ends at t'+11 and that quarter is published at the end of t'+12. The code follows the rule.
2. F1, the 2020 rule. The bracket says forecast quarters 2017Q3 to 2020Q2. The rule in the same sentence (a window that includes 2020Q1 or 2020Q2) also covers 2017Q2, whose window runs from 2017Q2 to 2020Q1. The code follows the rule and leaves out 2017Q2 to 2020Q2.
3. The gilt check stopped because the Bank of England files before 2005 name the sheet "4. nominal spot curve". The code now finds the sheet by its number and name, and reads the 1979 to 1984 file too, so every measure has its full history at each month end from 1985. No scored test changes.

### Made after the run

These came after the results were first read. None changed a score, a p value or a verdict. After each one the test was run again and its results were compared field by field with the run before, and only the fields named here changed.

1. MM-248 has two trials, F1 on house prices and F2 on stock prices, and this plan did not say how two verdicts make one status. The library takes the better of the two, on trial from F2, and the card gives each verdict. A reporting rule only.
2. G6, the rank correlations (described, not scored). The first run ranked the industries by beta and tail beta, not by the forecasts this plan names (section 5, G6). A forecast is the beta times the market's return over the fall, and that return is negative, so the order flips. The code now ranks the forecasts, and the correlations turned from negative to positive. 26 values changed.
3. Families F and G, two descriptive reports added to explain AUROC values below 0.5: the AUROC of each signal alone (planned only for G3's two trends, section 5, G3), and the correlation across dates between the base rate of the fitting data and the share of events that followed.
4. F3, the share of months with an LPPLS signal (described, not scored). The first run divided by all months, including the first months before any full window gave a signal, while the card counts the 1174 months with a signal. It now divides by those months: 63.5 percent, not 62.0.
5. F1, the US line (described, not scored). "First in 2000Q1" only meant the first quarter of the 2000 to 2007 window. The report now reads the forecast log and says the flag's run began with the data for 1999Q2. A wording change only.
6. I1's forecast log now also keeps the random walk's mean squared error, so its second score can be recomputed from the log, as engine/methods/forecasts/README.md says.

Checks after the run, with no change:

- I1: the Bayesian VAR lost to the four-lag model by 31.8 percent, so its code was checked again. With a very loose prior it gives the same coefficients as an ordinary least squares VAR from the statsmodels library. Its forecasts ran above first-release growth in most of 1990 to 2014, because its growth equation links low bill rates to faster growth.
- The gilt check: the 12-month rise in the 20-year yield at the end of August 2022 is the second largest of the 438 month ends since 1985, after April 1990. The scorecard says so.
