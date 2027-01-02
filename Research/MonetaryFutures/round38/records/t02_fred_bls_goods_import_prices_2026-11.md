# BLS price series served by FRED: CPI commodities less food and energy commodities (CUUR0000SACL1E not seasonally adjusted, CUSR0000SACL1E seasonally adjusted), import price index from China (CHNTOT), import price index for all commodities (IR), PPI finished consumer goods less foods and energy (WPUFD4131), data to November 2026 (BLS releases of December 2026)
URL: https://fred.stlouisfed.org/graph/fredgraph.csv?id=CUUR0000SACL1E (and ids CUSR0000SACL1E, CHNTOT, IR, WPUFD4131 on the same path)
Read: 2027-01-02
How it was read: the raw CSV files downloaded with curl, rows up to 2026-12-31 only. The October 2025 CPI and import price values are blank in the files (the 2025 government shutdown).
---
CUUR0000SACL1E: 2026-04 167.79, 2026-05 167.785, 2026-06 168.019, 2026-07 168.112, 2026-08 168.589, 2026-09 169.319, 2026-10 169.011, 2026-11 167.851
CUSR0000SACL1E: 2026-04 167.767, 2026-05 167.575, 2026-06 167.431, 2026-07 167.762, 2026-08 167.939, 2026-09 168.361, 2026-10 168.631, 2026-11 168.439
CHNTOT: 2026-04 97.7, 2026-05 98.1, 2026-06 98.5, 2026-07 99.0, 2026-08 99.9, 2026-09 100.4, 2026-10 101.5, 2026-11 101.9
IR: 2026-04 148.1, 2026-05 150.7, 2026-06 150.3, 2026-07 149.8, 2026-08 150.6, 2026-09 152.1, 2026-10 153.7, 2026-11 154.9
WPUFD4131: 2026-04 267.928, 2026-05 268.829, 2026-06 269.364, 2026-07 270.323, 2026-08 271.179, 2026-09 271.656, 2026-10 272.851, 2026-11 273.857

Own arithmetic, November 2026 against November 2025:
- CUUR0000SACL1E: +0.69%
- CUSR0000SACL1E: +0.70%
- CHNTOT: +4.94%
- IR: +9.70%
- WPUFD4131: +3.93%
- Core goods CPI (seasonally adjusted), June to October 2026: +0.72% in four months, +0.179% a month
- Core goods CPI (seasonally adjusted), May to November 2026: +0.52% in six months
- Core goods CPI (seasonally adjusted), October to November 2026: -0.11%
- Core goods CPI (not seasonally adjusted) May 2026 base for a May 2027 reading: 167.785
- Import prices from China, January to November 2026: +4.73%

Base-rate counts on the same files (own arithmetic, computed 2 January 2027, rows up to 2026-12-31 only):
- CHNTOT, all 12-month changes since the series began (index 100.0 in December 2003): 262 months. 6.0% or more: 0 months. 5.0% or more: 1 month (July 2008, 5.18%). Readings of 4.9% or more: July 2008 5.18, August 2008 4.95, November 2026 4.94, March 2022 4.91. So November 2026 is the third highest. The 12-month change was minus 3.39% in August 2025.
- CUUR0000SACL1E (core goods CPI, not seasonally adjusted), 12-month changes since January 1995: 381 months. 1.5% or more in 63 months, about 3.0% or more (2.95 and up) in 21. Last month at 1.5% or more: September 2025 (1.54%, also 1.54% in August 2025). Last month at 2.0% or more: May 2023. Last month at 2.5% or more: November 2022. March 2025 was minus 0.10%.
- Conditional count: months since 1995 with a 12-month change from 0.2% to 1.2%, and the change 12 months later: 113 cases. Below 1.45%: 102. From 1.45% to below 2.45%: 8 (starts in 1995-06, 2008-06, 2008-09, 2009-03, 2010-06, 2010-07, 2010-09, 2011-04). 2.45% or more: 3 (starts in 2020-08, 2020-09, 2020-10). From 1.45% to below 2.95%: 8. 2.95% or more: 3.

November 2025 base values, as rows from the same files:
CHNTOT 2025-11 97.1, 2026-11 101.9
IR 2025-11 141.2, 2026-11 154.9
WPUFD4131 2025-11 263.491, 2026-11 273.857
CUUR0000SACL1E 2025-11 166.693, 2026-11 167.851
CUSR0000SACL1E 2025-11 167.272, 2026-11 168.439
