# Forecast logs of the time machine test, batches 1 and 2

One file per trial. Batch 1 (A1.csv to E2.csv) is written by `tools/method_trial.py . run`, and batch 2 (E3.csv, F1.csv to F3.csv, G1.csv to G6.csv, H1.csv and I1.csv) by `tools/method_trial_b2.py . run`. Each row is one forecast made at the time, with the outcome that followed, the method's value and the benchmark's value. Every score in engine/methods/results.json, engine/methods/results_2.json and engine/scorecards/METHODS.md can be recomputed from these files without the raw data.

## Columns, batch 1

- forecast_year, forecast_month, forecast_quarter or target_quarter: when the forecast was made, or the quarter it was about.
- iso: the country (family A only).
- outcome: what happened. 1 or 0 for yes or no events, a growth rate or return in percent for numbers.
- outcome_latest_data: the same outcome on today's revised data (families C and D).
- method and benchmark: the two forecasts. For ranges, method_low, method_high, benchmark_low and benchmark_high.
- base_rate: the share of events in the fitting data at the time (family B).
- credit_gap: the credit-to-GDP gap at the time (trial A2).

## Columns, batch 2

- forecast_quarter, forecast_year, forecast_month, origin_year or date: when the forecast was made. F1 forecasts use data up to the quarter before.
- iso: the country (F1, F2 and H1).
- outcome: what happened. 1 or 0 for a fall (F1 to F3, G1 to G3), a growth rate or return in percent for numbers (E3, G6, H1).
- method and benchmark: the two forecasts. Odds from 0 to 1 for falls, a 5 percent quantile of growth for E3, a 0.1 percent quantile of the day's return in percent for G4, an industry's return in percent for G6, and the change in real GDP per person over five years in percent for H1.
- base_rate: the share of falls in the fitting data at the time (F1 to F3, G1 to G3).
- method_flag and benchmark_flag: 1 when the bubble flag or the 2 standard deviation rule was on at the time (F1, F2).
- lppls: the share of the six LPPLS windows that showed a bubble at the time (F3).
- dcovar_chg, granger, logvol, tau_ac and tau_var: the signals at the time. The change in Delta CoVaR, the share of Granger links among the financial industries, the log of market volatility, and the trends in autocorrelation and variance (G1 to G3).
- year, loss_method and loss_benchmark: the calendar year, and each day's score, the quantile score for G4 and the interval score for G5. method_low, method_high, benchmark_low and benchmark_high: the 80 percent ranges for G5.
- episode and industry: the market fall, named by its peak date, and the industry (G6).
- crisis, excess_credit and first_year: whether a banking crisis started near the peak, the size of the credit boom before it, and the change in real GDP per person in the first year (H1).
- bvar_h1, ar_h1, bvar_h4 and ar_h4: the forecasts of growth one and four quarters ahead, out_h1 and out_h4 the first-release outcomes, and rw the random walk's forecast, the last growth rate known at the time. bvar_mean_sq_error, ar_mean_sq_error and rw_mean_sq_error are the mean of the squared errors over 1 to 4 quarters ahead, the score of I1.

## Data credits

- Macrohistory database, release 6: Oscar Jorda, Moritz Schularick and Alan M. Taylor, macrohistory.net/database. Free to use with credit, and not for resale by commercial data providers.
- Survey of Professional Forecasters and the Real-Time Data Set for Macroeconomists: Federal Reserve Bank of Philadelphia.
- Selected interest rates (H.15), the zero-coupon yield curve of Gurkaynak, Sack and Wright (2007) and the excess bond premium of Gilchrist and Zakrajsek (2012): Board of Governors of the Federal Reserve System.
- National Financial Conditions Index: Federal Reserve Bank of Chicago.
- Economic policy uncertainty index: Scott R. Baker, Nicholas Bloom and Steven J. Davis, "Measuring Economic Policy Uncertainty", Quarterly Journal of Economics 2016, policyuncertainty.com.
- Geopolitical risk index: Dario Caldara and Matteo Iacoviello, "Measuring Geopolitical Risk", American Economic Review 2022, matteoiacoviello.com/gpr.htm.
- US business cycle dates: National Bureau of Economic Research.
- Fama/French 3 factors and 49 industry portfolios, daily: Kenneth R. French data library, mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html.
- Analytical house price indicators: OECD, via the OECD data explorer.
- Nominal government yield curves: Bank of England, bankofengland.co.uk/statistics/yield-curves.

The download address, date and SHA-256 hash of each file are in engine/methods/records/INDEX.json (batch 1) and engine/methods/records/INDEX_2.json (batch 2).

Information, not instruction.
