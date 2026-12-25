# Blind estimates, pilot 1 (version 6.1 trial, 2026-12-25)

You are the Blind estimator. Read the card "Blind estimator" under "Version 6.1" in `engine/ROLES.md` and follow it. Today is 25 December 2026 (UTC).

Stay blind:
- Do not open any other file in this repository. Prediction files, round folders, the Landscape, the Plan, the report, `claims.json` and the vault all carry the Desk's numbers.
- Do not search or open prediction markets or betting sites (Polymarket, Kalshi, Manifold, PredictIt and the like), exchange tools that turn futures prices into odds (such as FedWatch), forecasting platforms (Metaculus, Good Judgment Open and the like) or this Desk's own site.
- If a price or a probability appears by accident, write it in that item's `exposure` field and say whether it moved your number. Otherwise write "none".

Budget: at most 40 web searches and 40 page reads in all. Prefer the primary record: the agency's own release, the data series, the official text. A number you cannot find is a gap, never a guess dressed as a fact.

Output: `engine/pilots/2026-12-25/BLIND_P1.json` with `"made": "2026-12-25"`, `"by": "blind estimator, pilot 1"` and one item per question below, in the format of the card. Then run `python3 -I tools/check_beliefs.py engine/pilots/2026-12-25/BLIND_P1.json --blind` and fix every FAIL. Write the file as you go, so a stopped run can be resumed. Plain English, no long dashes, no semicolons, they/them for people. Do not edit any other file. Do not commit or push. Your final reply is at most 150 words plus the file path.

## The 20 questions

### P20-15 (due 2027-01-10)
Question: China keeps all six suspended export-control measures suspended beyond 10 January 2027, or revokes them
Resolution rule: MOFCOM numbered announcement (with or without the General Administration of Customs) dated on or before 2027-01-10 Beijing time, covering Nos. 55 to 58, 61 and 62 of 2025. Partial extension, general licences in place of the suspension, or a lapse with no notice count as No. The MOFCOM text must be read in the original, not in a press summary

### P32-03 (due 2027-01-10)
Question: By 10 January 2027 the US or China publishes a new end date for the trade truce, or a signed text that replaces it.
Resolution rule: YES if, between 24 December 2026 and 10 January 2027, the White House, USTR, the Treasury, the Federal Register or China's commerce ministry publishes a new end date for the truce or a signed agreement that replaces it. A statement of intent with no date or text counts as No.

### P24-08 (due 2027-01-11)
Question: The EIA weekly US regular gasoline average for 11 January 2027 is below 3.300 dollars a gallon
Resolution rule: EIA Gasoline and Diesel Fuel Update, US regular retail, the weekly reading dated 11 January 2027 (first print).

### P32-13 (due 2027-01-14)
Question: China's exports in December 2026, in US dollars as reported by customs, are at least 20% higher than in December 2025.
Resolution rule: China's customs release for December 2026 (english.customs.gov.cn, or news reports of that release if the site cannot be read). YES if the year on year growth of exports in US dollars for December alone is 20.0% or more. NO if lower. Scored from the first release, not later revisions.

### P24-07 (due 2027-01-15)
Question: ICE Brent front month (the March 2027 contract) settles at 85.00 dollars or more on 15 January 2027
Resolution rule: ICE settle for the March 2027 contract, the front month after the February contract expires on 31 December 2026, on 15 January 2027, as reported by ICE, CNBC or Reuters. If no settlement that day, use the next trading day.

### P33-06 (due 2027-01-20)
Question: The ready money (liquid assets) of Russia's National Wealth Fund on 1 January 2027 is below 3.4 trillion roubles, as published by Russia's Finance Ministry.
Resolution rule: YES if the ministry's figure for liquid assets (money on accounts at the Bank of Russia) on 1 January 2027 is below 3,400 billion roubles. In the ministry's monthly data file this is the fund's total at the end of December minus its other assets. NO otherwise. If only news reports are available, two agreeing reports decide.

### P33-09 (due 2027-01-20)
Question: Mainland China's holdings of US Treasuries for November 2026 in the Treasury's TIC table are below October's USD 558.7 billion.
Resolution rule: YES if the first published November 2026 value for China, Mainland in the major foreign holders table is below 558.7 (USD billion). NO otherwise. A revision to October does not change the threshold.

### P33-11 (due 2027-01-20)
Question: The Cayman Islands' holdings of US Treasuries in the Treasury's table for November 2026 are higher than October's USD 490.4 billion.
Resolution rule: YES if the first published November 2026 value for the Cayman Islands in the major foreign holders table is above 490.4 (USD billion). NO otherwise. A revision to October does not change the threshold.

### P24-10 (due 2027-01-27)
Question: The Fed raises its target range above 4.00% to 4.25% at its meeting of 26 and 27 January 2027
Resolution rule: Federal Reserve press release for the meeting of 26 and 27 January 2027. YES if the target range is raised above 4.00% to 4.25%.

### P31-03 (due 2027-02-15)
Question: The World Gold Council's full year 2026 Gold Demand Trends shows central bank net purchases for 2026 at or above its figure for 2025 in the same report.
Resolution rule: YES if the full year 2026 Gold Demand Trends gives central bank net purchases for 2026 equal to or above those for 2025, both as stated in that report. NO otherwise.

### P33-07 (due 2027-02-26)
Question: The ECB reports a profit (not a loss) for the year 2026 in its annual accounts.
Resolution rule: YES if the ECB's press release on its 2026 financial statements reports a profit for 2026 (before any offset against past losses). NO if it reports a loss or a result of zero after using provisions.

### P31-07 (due 2027-02-28)
Question: The Bank of Russia's first estimate of the 2026 balance of payments shows the financial account excluding reserve assets above USD 30 billion for the year.
Resolution rule: YES if the Bank of Russia's first published estimate for 2026 gives the financial account excluding reserve assets (net, an outflow when positive) above 30.0 billion dollars. NO otherwise.

### P5-57 (due 2027-02-28)
Question: France's 2027 deficit target stays at or below 5.0% of GDP
Resolution rule: Target in the enacted LFI 2027, or the government's latest stated target on 2027-02-28

### P21-03 (due 2027-03-31)
Question: US corporate profits (BEA's standard measure, including profits earned abroad) are 14.5% of GDP or more in Q4 2026
Resolution rule: Use the first BEA release with Q4 2026 profits (the second GDP estimate, expected late February 2027). Divide corporate profits with inventory valuation and capital consumption adjustments (FRED CPROFIT) by nominal GDP for Q4 2026, both from that release. YES if the ratio is 14.45% or more, which prints as 14.5 or higher to one decimal. If not published by 2027-03-31, the question stays open for 60 more days. A release in that window settles it. After that, void. Known on 2026-12-01: 14.46% in Q2 2026 and 14.87% in Q3 2026.

### P23-10 (due 2027-03-31)
Question: The US and Vietnam sign an Agreement on Reciprocal Trade by 2027-03-31
Resolution rule: Source: a White House or USTR statement that the agreement was signed. Boundary: a signing on 31 March 2027 in Washington time counts. A substantial conclusion or political statement without signature is NO. Late rule (stated otherwise): a statement published within 14 days after the deadline about a signing on or before it counts. Otherwise the item resolves NO.

### P24-12 (due 2027-03-31)
Question: ICE Brent front month settles above 100.00 dollars on any trading day from 24 December 2026 to 31 March 2027
Resolution rule: ICE settle of the contract ICE lists as front month on each day (the February 2027 contract until it expires on 31 December 2026, then each next month in turn), as reported by ICE, CNBC or Reuters. On the last trading day of a contract, use the next contract month's settle. Intraday prices and physical spot prices do not count.

### P28-01 (due 2027-03-31)
Question: On or before 31 March 2027, the Treasury Secretary announces, by letter to Congress or press release, that extraordinary measures have started or will start, with a start date on or before 31 March 2027. Extraordinary measures means steps such as a "debt issuance suspension period" for the Civil Service Retirement fund or a suspension of new investment of the federal employees' G Fund. A suspension of State and Local Government Series (SLGS) sales alone does not count.
Resolution rule: Treasury letters and press releases on home.treasury.gov. Backup sign: the Daily Treasury Statement (table IIIC) shows debt subject to the limit within 5 billion dollars of the limit on three business days in a row by 31 March 2027. YES if either. NO if a law that raises, suspends or repeals the limit, or lets the Treasury suspend it, comes first and no measures start by that date, or if neither sign appears.

### P32-05 (due 2027-03-31)
Question: China's 10 year government bond yield is below 1.60% at the close on 31 March 2027.
Resolution rule: YES if the ChinaBond 10 year government bond yield (or, if not available, the closing value shown by a major data service such as Trading Economics) for 31 March 2027 is below 1.60%. If markets are closed that day, the last close before it decides.

### P32-11 (due 2027-03-31)
Question: The yuan is stronger than 6.60 per US dollar on 31 March 2027 (FRED DEXCHUS).
Resolution rule: YES if FRED's DEXCHUS value for 31 March 2027 (or the last value before it) is below 6.6000 yuan per dollar.

### P5-58 (due 2027-03-31)
Question: INSEE's first estimate of the 2026 deficit is at or above 5.3% of GDP
Resolution rule: INSEE first annual release for 2026
