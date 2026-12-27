# Forecast logs of the time machine test, batch 1

One file per trial (A1.csv to E2.csv), written by `tools/method_trial.py . run`. Each row is one forecast made at the time, with the outcome that followed, the method's value and the benchmark's value. Every score in engine/methods/results.json and engine/scorecards/METHODS.md can be recomputed from these files without the raw data.

## Columns

- forecast_year, forecast_month, forecast_quarter or target_quarter: when the forecast was made, or the quarter it was about.
- iso: the country (family A only).
- outcome: what happened. 1 or 0 for yes or no events, a growth rate or return in percent for numbers.
- outcome_latest_data: the same outcome on today's revised data (families C and D).
- method and benchmark: the two forecasts. For ranges, method_low, method_high, benchmark_low and benchmark_high.
- base_rate: the share of events in the fitting data at the time (family B).
- credit_gap: the credit-to-GDP gap at the time (trial A2).

## Data credits

- Macrohistory database, release 6: Oscar Jorda, Moritz Schularick and Alan M. Taylor, macrohistory.net/database. Free to use with credit, and not for resale by commercial data providers.
- Survey of Professional Forecasters and the Real-Time Data Set for Macroeconomists: Federal Reserve Bank of Philadelphia.
- Selected interest rates (H.15), the zero-coupon yield curve of Gurkaynak, Sack and Wright (2007) and the excess bond premium of Gilchrist and Zakrajsek (2012): Board of Governors of the Federal Reserve System.
- National Financial Conditions Index: Federal Reserve Bank of Chicago.
- Economic policy uncertainty index: Scott R. Baker, Nicholas Bloom and Steven J. Davis, "Measuring Economic Policy Uncertainty", Quarterly Journal of Economics 2016, policyuncertainty.com.
- Geopolitical risk index: Dario Caldara and Matteo Iacoviello, "Measuring Geopolitical Risk", American Economic Review 2022, matteoiacoviello.com/gpr.htm.
- US business cycle dates: National Bureau of Economic Research.

The download address, date and SHA-256 hash of each file are in engine/methods/records/INDEX.json.

Information, not instruction.
