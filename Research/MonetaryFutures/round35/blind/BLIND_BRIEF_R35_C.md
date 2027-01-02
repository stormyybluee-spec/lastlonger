# Blind estimates, Round 35, estimator C (Phase 7 of plan version 7.0, 30 December 2026)

You are blind estimator C. Read the card "Blind estimator" under "Version 6.1" in `engine/ROLES.md` and follow it, with the new duties listed under it (the CHAMPS KNOW list). Today is 30 December 2026 (UTC).

Your lens: Other perspectives and wildcards first. Start from the people on the other side of each position (lenders, holders, officials, short sellers) and from what could make each event come sooner, later or not at all. Every estimator walks the whole CHAMPS KNOW list. The lens only decides where you start and where you spend most of your searches. Two other estimators answer the same questions with other lenses, and none of you sees the others.

Stay blind:
- Do not open any other file in this repository except this brief and `engine/ROLES.md`. Prediction files, round folders, the engine folder, the Landscape, the Plan, the report, `claims.json` and the vault all carry the Desk's numbers.
- Do not search or open prediction markets or betting sites (Polymarket, Kalshi, Manifold, PredictIt and the like), exchange tools that turn futures or option prices into odds (such as FedWatch), forecasting platforms (Metaculus, Good Judgment Open and the like) or this Desk's own site.
- Credit default swap prices and bond yields are market prices too. You may read a bond yield or a spread as a fact about the world, but if you see a chance of default implied by a market, write it in `exposure` and say whether it moved your number.
- If a price or a probability appears by accident, write it in that item's `exposure` field and say whether it moved your number. Otherwise write "none".

Budget: at most 25 web searches and 25 page reads in all. Prefer the primary record: the agency's own release, the data series (FRED's csv download works: https://fred.stlouisfed.org/graph/fredgraph.csv?id=SERIES), the official text. A number you cannot find is a gap, never a guess dressed as a fact. Do not name individual analysts, economists or investors: name the institution or the publication and the date instead. Do not use sites that ask automated clients for contact details.

## What to write

1. `round35/blind/BLIND_R35_C.json` with `"made": "2026-12-30"`, `"by": "blind estimator C, Round 35"` and one item per question below (21 items), in the format of the card. Add one more field to every item: `"others_avg"`, a whole number from 1 to 99, your guess of the average number the other two estimators will give for that question (a trial that is logged only). Questions P35-01, P35-04, P35-05, P35-07, P35-10, P35-11, P35-13, P35-14, P35-16, P35-19 are thresholds on a number: give each a `distribution` object with `central`, `spread`, `threshold`, `chance` and `method`, and show the arithmetic (`python3 -I` is allowed). Check the file with `python3 -I tools/check_beliefs.py round35/blind/BLIND_R35_C.json --blind` and fix every FAIL.
2. `round35/blind/HAZ_R35_C.json` with `"made"`, `"by"` and `"lines"`: for each line FL-01 to FL-07 below, `{"hazards": [eight whole numbers from 0 to 99], "base_rate": "...", "why": "..."}`. The eight numbers are for the quarters 2027Q1, 2027Q2, 2027Q3, 2027Q4, 2028Q1, 2028Q2, 2028Q3 and 2028Q4. Each is the chance that the line's break happens in that quarter if it has not happened before. A break can be more likely in a quarter that holds a known date (a maturity, a decision, a deadline). Your item for each line's 2027 question (P35-03, P35-06, P35-09, P35-12, P35-15, P35-18, P35-21) must match your first four hazards: 100 x (1 - (1 - h1/100)(1 - h2/100)(1 - h3/100)(1 - h4/100)), within 2 points.

Write each file as you go, so a stopped run can be resumed. Plain English, no long dashes, no semicolons, they/them for people, neutral words for leaders, firms, nations and faiths, no AI model names. Do not edit any other file. Do not commit or push. Your final reply is at most 150 words plus the two file paths.

## The seven lines and their breaks

### FL-01 Private credit and loans to weak firms
Break: One of these happens: (a) a private credit fund, interval fund or business development company (BDC) with net assets of 5 billion dollars or more suspends all repurchases or withdrawals for a quarter (paying out only a share of the requests, known as proration, does not count), (b) such a fund reports a fall of 10 percent or more in its net asset value per share from one quarter end to the next, or (c) the ICE BofA CCC and lower US high yield option-adjusted spread (FRED series BAMLH0A3HYC) closes at 18.00 percentage points or more.

### FL-02 US Treasury market plumbing
Break: One of these happens: (a) SOFR is 50 basis points or more above the interest rate on reserve balances (IORB) on any business day (FRED series SOFR and IORB), (b) the Federal Reserve announces purchases of Treasury notes or bonds to restore market functioning (purchases of bills to manage reserves do not count), or (c) a Treasury note or bond auction is not fully covered, as shown in the Treasury's auction results.

### FL-03 Japan rates and the yen
Break: One of these happens: (a) yen per dollar (FRED series DEXJPUS, the noon buying rate in New York) falls by 7 percent or more within 10 business days, (b) the 30-year Japanese government bond yield (Ministry of Finance daily yields) rises by 0.50 percentage points or more within 20 business days, or (c) the Bank of Japan holds an unscheduled policy meeting, or announces unscheduled bond purchases to steady the bond market.

### FL-04 China property and local government debt
Break: One of these happens: (a) a local government financing vehicle (an urban investment company) fails to pay principal or interest on a public bond, onshore or offshore, within its grace period, as reported by an exchange, a clearing house, a rating firm or the issuer, or (b) a bank in mainland China with total assets of 500 billion yuan or more is taken over, merged under state direction because of losses, or rescued, as announced by the central bank, the financial regulator or the deposit insurance fund.

### FL-05 Commercial property debts coming due
Break: One of these happens: (a) the delinquency rate on commercial real estate loans excluding farmland at all US commercial banks (FRED series DRCRELEXFACBS) is 3.00 percent or more in a first release, or (b) a US bank with total assets of 10 billion dollars or more fails, as shown on the FDIC's failed bank list.

### FL-06 The money behind the AI build-out
Break: One of these happens: (a) the Nasdaq Composite (FRED series NASDAQCOM) closes 30 percent or more below its highest close of the previous 12 months, or (b) a company that borrowed 5 billion dollars or more to build data centers or AI computing (GPU cloud firms and data center project companies included) files for bankruptcy, or misses a payment on its bonds or loans beyond the grace period.

### FL-07 Crypto leverage
Break: One of these happens: (a) USDT or USDC closes a day below 0.97 dollars (CoinGecko daily close), or (b) Strategy Inc. suspends or defers a dividend on any of its preferred shares, or misses an interest or principal payment on its debt.

## The 21 questions

### P35-01 (due 2027-06-30)
Question: The ICE BofA CCC and lower US high yield option-adjusted spread closes at 15.00 percentage points or more on any day from 4 January to 30 June 2027.
Resolution rule: FRED series BAMLH0A3HYC, daily values as first shown on FRED. YES if any daily value from 4 January to 30 June 2027 is 15.00 or more. NO otherwise.

### P35-02 (due 2027-05-15)
Question: Any nontraded business development company or private credit interval or tender offer fund with net assets of 5 billion dollars and up pays out less than investors asked for (proration), or suspends its offer, in a repurchase offer that expires between 1 January and 31 March 2027.
Resolution rule: YES if the fund's own statement (press release, shareholder letter or filing) or two news reports say so by 15 May 2027. NO otherwise. Net assets as last reported before the offer.

### P35-03 (due 2027-12-31)
Question: The private credit line breaks in 2027: its break, as defined for FL-01, happens between 1 January and 31 December 2027.
Resolution rule: As in the FL-01 break definition, for events from 1 January to 31 December 2027, read by 31 January 2028.

### P35-04 (due 2027-09-30)
Question: SOFR is 15 basis points or more above the interest rate on reserve balances (IORB) on at least one business day from 1 April to 30 September 2027.
Resolution rule: FRED series SOFR and IORB. YES if SOFR minus IORB is 0.15 percentage points or more on any business day in the window. NO otherwise.

### P35-05 (due 2027-03-31)
Question: The Federal Reserve's standing repo operations take in 25 billion dollars or more of Treasury collateral on at least one day from 1 January to 31 March 2027.
Resolution rule: FRED series RPONTSYD (overnight repurchase agreements, Treasury securities purchased by the Federal Reserve, billions of dollars). YES if any daily value in the window is 25.000 or more. NO otherwise.

### P35-06 (due 2027-12-31)
Question: The Treasury plumbing line breaks in 2027: its break, as defined for FL-02, happens between 1 January and 31 December 2027.
Resolution rule: As in the FL-02 break definition, for events from 1 January to 31 December 2027.

### P35-07 (due 2027-03-31)
Question: The 30-year Japanese government bond yield closes above 4.30 percent on any business day from 4 January to 31 March 2027.
Resolution rule: Japan's Ministry of Finance daily interest rate table (jgbcme), 30-year column. YES if any value in the window is above 4.300. NO otherwise.

### P35-08 (due 2027-07-31)
Question: Japan's Ministry of Finance buys yen in the currency market (yen-buying intervention) on any day from 1 January to 30 June 2027.
Resolution rule: The Ministry of Finance's foreign exchange intervention data (monthly totals and daily details). YES if they show a yen purchase on any day in the window, as published by 31 July 2027. NO otherwise.

### P35-09 (due 2027-12-31)
Question: The Japan rates and yen line breaks in 2027: its break, as defined for FL-03, happens between 1 January and 31 December 2027.
Resolution rule: As in the FL-03 break definition, for events from 1 January to 31 December 2027.

### P35-10 (due 2027-02-28)
Question: In China's official data for January 2027, new home prices fall from the month before in 50 or more of the 70 large and midsize cities.
Resolution rule: National Bureau of Statistics release on the sales prices of commercial residential buildings in 70 cities for January 2027, table 1 (new homes, previous month = 100). YES if 50 or more cities show a value below 100.0. NO otherwise. If no January figure is published, the first release that covers January decides.

### P35-11 (due 2027-03-31)
Question: China's 2027 government work report sets the quota of new special local government bonds above 4.4 trillion yuan.
Resolution rule: The government work report delivered at the National People's Congress in March 2027, or the budget report of the same session. YES if the quota for new special local government bonds for 2027 is above 4.4 trillion yuan. NO if 4.4 trillion or less.

### P35-12 (due 2027-12-31)
Question: The China property and local government debt line breaks in 2027: its break, as defined for FL-04, happens between 1 January and 31 December 2027.
Resolution rule: As in the FL-04 break definition, for events from 1 January to 31 December 2027.

### P35-13 (due 2027-06-15)
Question: The delinquency rate on US commercial real estate loans excluding farmland at all commercial banks is 1.60 percent or more for the first quarter of 2027.
Resolution rule: FRED series DRCRELEXFACBS (seasonally adjusted), the value for 2027Q1 in its first release. YES if 1.60 or more. NO otherwise.

### P35-14 (due 2027-04-15)
Question: Trepp's delinquency rate for office loans in US commercial mortgage bonds (CMBS) is 12.00 percent or more for March 2027.
Resolution rule: Trepp's monthly CMBS delinquency report for March 2027, office rate, as published by Trepp or quoted by two news reports. YES if 12.00 or more. NO otherwise.

### P35-15 (due 2027-12-31)
Question: The commercial property line breaks in 2027: its break, as defined for FL-05, happens between 1 January and 31 December 2027 (for part a, any first release published in 2027).
Resolution rule: As in the FL-05 break definition, for events and first releases from 1 January to 31 December 2027.

### P35-16 (due 2027-06-30)
Question: The Nasdaq Composite closes at 22,079.91 or lower (20 percent below its record close of 27,599.89 on 6 October 2026) on any day from 4 January to 30 June 2027.
Resolution rule: FRED series NASDAQCOM. YES if any daily close in the window is 22,079.91 or lower. NO otherwise.

### P35-17 (due 2027-12-31)
Question: CoreWeave files for bankruptcy, or misses a payment of interest or principal on its bonds or loans beyond the grace period, between 1 January and 31 December 2027.
Resolution rule: The company's own statement or filing, a court record, or a rating firm that calls it a default. A breach of a loan rule that lenders waive does not count. YES if it happens in the window. NO otherwise.

### P35-18 (due 2027-12-31)
Question: The AI build-out line breaks in 2027: its break, as defined for FL-06, happens between 1 January and 31 December 2027.
Resolution rule: As in the FL-06 break definition, for events from 1 January to 31 December 2027.

### P35-19 (due 2027-03-31)
Question: Bitcoin closes below 40,000 dollars on any day from 1 January to 31 March 2027.
Resolution rule: FRED series CBBTCUSD (Coinbase daily close). YES if any value in the window is below 40,000.00. NO otherwise.

### P35-20 (due 2027-04-10)
Question: Strategy Inc. holds fewer bitcoin in its first disclosure of holdings dated on or after 31 March 2027 than in its disclosure for 31 December 2026 (or the last one before that date).
Resolution rule: Strategy's own press releases or filings. YES if the later count is lower. NO if it is the same or higher. If no disclosure is dated between 31 March and 10 April 2027, the first later disclosure decides.

### P35-21 (due 2027-12-31)
Question: The crypto leverage line breaks in 2027: its break, as defined for FL-07, happens between 1 January and 31 December 2027.
Resolution rule: As in the FL-07 break definition, for events from 1 January to 31 December 2027.

