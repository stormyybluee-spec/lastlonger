# The dig map: from theories and tested methods to the data to collect

Made 2026-12-30 for REQ-032 (plan version 7.0, Phase 7). Written by `tools/dig_map.py page` from `engine/faultlines/DIGMAP.json`. Do not edit by hand.

The map from the Desk's theories and tested methods to the data the diggers must collect. Each theory names the thesis it tests, the pattern in the data that would show it, the data points and where they live, the search keys and the kind of dated prediction it makes. Each line lists its thesis, the theories that apply, its dig list and its predictions. Every prediction carries the ids of the theories behind it, so tools/dig_map.py score can show which theories earn their place as predictions resolve.

## How to use it on any new line

1. Write the crack in plain words and pick the theories below whose idea fits it.
2. Each theory names the data points to dig and the search keys. Collect them, or put them on the Desk browse list when the Desk's tools cannot reach them.
3. Each theory names the kind of dated prediction it makes. Register those predictions with the theory ids in their `methods` field.
4. When the predictions resolve, `python3 -I tools/dig_map.py score` shows which theories earned their place.

## Theories

### TD-01 Rollover clock

Debt that must be repaid or refinanced on a date gives lenders a chance to say no. A crack becomes a break on such a date.

- Basis: the 2008 case file (engine/CASE_2008.md), MM-275, MM-277. Tested: theory, checked on the 2008 case only.
- Thesis it lets the Desk write: Line X breaks near date D if the debt due then cannot be refinanced at a price the borrower can pay.
- Pattern in the data: A large share of debt due within 12 months, new rates far above the old ones, more extensions and loan changes, deals pulled from the market.
- Data to dig: maturity schedules by year (company statements, the Mortgage Bankers Association survey, rating firm reports). the old coupon against today's yield on the same kind of debt. counts of extensions, modifications and pulled deals.
- Search keys: `"maturity wall" 2027 filetype:pdf`, `"loans maturing in 2027"`, `"extend and pretend" 2026`, `"refinancing risk" site:federalreserve.gov`
- Predictions it makes: Dated questions on delinquency, defaults, ratings and extensions near the maturity dates.

### TD-02 Run on promises to pay

When holders can ask for cash at full value on short notice while the assets behind them are long or hard to sell, a run can start once enough holders expect others to leave.

- Basis: MM-275, MM-277, L1. Tested: theory, not yet scored by the Desk.
- Thesis it lets the Desk write: A vehicle that promises quick cash against slow assets loses holders faster once requests pass its cap.
- Pattern in the data: Requests above the withdrawal cap, payouts cut to a share of requests (proration), gates, a market price below the stated value, falling supply.
- Data to dig: repurchase requests and payouts at the largest funds (fund statements). stablecoin supply (DefiLlama). money fund assets and bank deposits (Fed H.8).
- Search keys: `"repurchase requests" BDC "5%" 2027`, `fund "limits withdrawals" OR "gated" 2027`, `"redemption queue" private credit`
- Predictions it makes: Questions on proration, suspensions and falls in supply.

### TD-03 Leverage and margin spiral

When many holders borrow against the same assets, a price fall raises margins, forces sales and lowers prices again.

- Basis: the 2008 case file (engine/CASE_2008.md), MM-274. Tested: theory, checked on the 2008 case only.
- Thesis it lets the Desk write: A crowded, borrowed position breaks when funding costs jump or prices fall past the point where margins bind.
- Pattern in the data: High and rising leverage, crowded futures positions, jumps in funding spreads, higher margins, forced liquidations.
- Data to dig: CFTC positions of leveraged funds (Traders in Financial Futures). SOFR minus the rate on reserves (FRED SOFR, IORB). use of the Fed's standing repo operations (FRED RPONTSYD). hedge fund leverage in the Fed's stability report.
- Search keys: `"basis trade" unwind 2027`, `"liquidations" bitcoin "margin" 2027`, `SOFR spike "quarter-end" site:newyorkfed.org`
- Predictions it makes: Questions on spread spikes, facility use and price falls past a level.

### TD-04 Financial cycle

Long credit booms and property price run-ups come before banking crises and make the recessions that follow deeper.

- Basis: MM-257, MM-252, MM-259, MM-253, MM-254, L3. Tested: tested in Phase 4: MM-254 in use, the others on trial.
- Thesis it lets the Desk write: A country or sector deep in a credit boom breaks when property prices turn and debt service rises.
- Pattern in the data: Credit far above its trend against output, debt service above its average, property prices high against rents and incomes, then falling.
- Data to dig: credit gaps and debt service ratios (BIS, blocked for the Desk's tools, so on the browse list). home prices in China's 70 cities (National Bureau of Statistics). US home prices against rents (FRED).
- Search keys: `"credit-to-GDP gap" 2026`, `70个大中城市 商品住宅 环比 下降`, `"debt service ratio" site:bis.org`
- Predictions it makes: Questions on home price falls, delinquency and how deep a downturn gets.

### TD-05 Bubble test

A price that rises faster than any steady growth can explain may be a bubble. Tests see long run-ups well, but not the timing of the fall.

- Basis: MM-248, MM-247, MM-110. Tested: tested in Phase 4: MM-248 on trial for stocks, the others failed.
- Thesis it lets the Desk write: A market flagged as explosive falls hard within some years, so the test sets the stakes, not the date.
- Pattern in the data: The bubble statistic above its critical value, prices far above their trend.
- Data to dig: daily and monthly prices (FRED NASDAQCOM, CBBTCUSD).
- Search keys: `"explosive" OR "bubble test" Nasdaq 2026`, `"AI bubble" myth OR "no evidence" 2026`
- Predictions it makes: Questions on falls past a level within a window. Low weight on timing.

### TD-06 Financial conditions and recession odds

Tight financial conditions and an inverted yield curve come before recessions, and recessions break weak borrowers.

- Basis: MM-263, MM-288, MM-289, MM-261, MM-265. Tested: tested in Phase 4: MM-263 in use as a check on false alarms, the others on trial.
- Thesis it lets the Desk write: Weak borrowers break when conditions tighten and growth falls.
- Pattern in the data: An inverted curve, the NFCI above zero, the excess bond premium rising, junk spreads widening.
- Data to dig: the yield curve (FRED T10Y3M). the NFCI (FRED NFCI). the excess bond premium (Fed csv). junk bond spreads (FRED BAMLH0A0HYM2, BAMLH0A3HYC).
- Search keys: `"excess bond premium" site:federalreserve.gov`, `"recession probability" "yield curve" 2027`
- Predictions it makes: Questions on spread thresholds, recession starts and stock falls.

### TD-07 Currency attack and carry unwind

When many hold the same borrowed currency position and a policy must change, a small shock can push them all to leave at once.

- Basis: MM-276, L4. Tested: theory, not yet scored by the Desk.
- Thesis it lets the Desk write: A big carry position unwinds fast when the funding currency jumps or its central bank tightens.
- Pattern in the data: A wide rate gap, large short positions in the funding currency, record intervention, fast currency moves, jumps in long yields.
- Data to dig: yen per dollar (FRED DEXJPUS). Japan's daily bond yields and auction results (Ministry of Finance). Japan's intervention records (Ministry of Finance). CFTC yen positions.
- Search keys: `円キャリートレード 巻き戻し 2027`, `為替介入 実績 財務省`, `"yen carry trade" unwind 2027`
- Predictions it makes: Questions on intervention, yen jumps and yield spikes.

### TD-08 Contagion through links

Losses spread through loans between institutions and through assets many of them hold.

- Basis: MM-273, MM-274, MM-280, MM-283. Tested: theory, with one network signal on trial (MM-280).
- Thesis it lets the Desk write: A loss in one line spreads when banks and insurers lend to it or hold the same assets.
- Pattern in the data: Bank loans to nonbank lenders, insurer holdings of private loans, bank stocks falling with the line.
- Data to dig: bank loans to nondepository financial institutions (Fed H.8). the Fed's stability report. the FDIC's failed bank list.
- Search keys: `"loans to nondepository financial institutions" H.8`, `"private credit" banks exposure site:federalreserve.gov`
- Predictions it makes: Questions on bank failures and bank loan pullbacks.

### TD-09 Defaults come in clusters

One default raises the chance of more soon after, so counts of bad loans tend to rise month after month once they start.

- Basis: MM-279. Tested: theory, not yet scored by the Desk.
- Thesis it lets the Desk write: A rising count of defaults keeps rising for some months.
- Pattern in the data: Rising counts of defaults, loans that stop paying interest, and delinquency month after month.
- Data to dig: Trepp's monthly delinquency report. rating firm default counts. loans not paying interest at listed funds.
- Search keys: `"default rate" private credit 2026 site:fitchratings.com`, `"non-accrual" BDC 2026`
- Predictions it makes: Questions on delinquency and default thresholds.

### TD-10 Sovereign funding pressure

When a government must sell more debt than buyers want at current yields, yields jump, auctions go badly and the central bank is pushed to step in. This is the S4 path.

- Basis: the Desk's scenario S4, a disorderly reset, the UK gilt case of 2022, described in the methods scorecard. Tested: theory and one described case.
- Thesis it lets the Desk write: A state's debt market breaks when supply outruns demand at a time it cannot delay.
- Pattern in the data: Weak auctions (low bid to cover, a tail), a binding debt limit, large cash refills, long yields at records.
- Data to dig: Treasury auction results (TreasuryDirect). the Daily Treasury Statement. Japan's auction results (Ministry of Finance). China's special bond quotas (government work report).
- Search keys: `国債 入札結果 応札倍率 30年`, `"auction" "tail" 30-year bond 2027`, `专项债 额度 2027 政府工作报告`
- Predictions it makes: Questions on yield thresholds, quotas and facility use.

### TD-11 Reflexivity

Beliefs change the facts they describe: a rising price lets a firm borrow more to buy more, and a falling price forces the reverse.

- Basis: L5. Tested: theory, not yet scored by the Desk.
- Thesis it lets the Desk write: A firm that borrowed against a rising asset sells or defaults when the asset falls below its cost of funding.
- Pattern in the data: A market value close to or below the assets held, shares sold at a discount, debt raised to buy the same asset, circular deals between suppliers and buyers.
- Data to dig: Strategy's holdings, share count and dividends (company statements). GPU cloud firms' debt and contracts (company statements, rating firms).
- Search keys: `Strategy mNAV 2027`, `"vendor financing" AI OR "circular" deals 2026`, `CoreWeave debt maturities filetype:pdf`
- Predictions it makes: Questions on sales of holdings, defaults and rating cuts.

### TD-12 The money view: par and the backstop

Every promise to pay sits in a hierarchy. Something keeps it at full value, a backstop, and stress shows where that backstop is missing.

- Basis: L1. Tested: theory, not yet scored by the Desk.
- Thesis it lets the Desk write: A promise breaks from full value where no backstop stands behind it on the day it is tested.
- Pattern in the data: Depegs, use of the standing repo operations and the discount window, swap lines, intervention.
- Data to dig: Fed standing repo operations (FRED RPONTSYD). the Fed's balance sheet (H.4.1). stablecoin prices (CoinGecko). Japan's intervention records.
- Search keys: `"standing repo" usage record 2027 site:newyorkfed.org`, `stablecoin depeg 2027`
- Predictions it makes: Questions on facility use, depegs and intervention.

### TD-13 Ranges and tails

For a threshold on a number, use the series' own swings to give a central value, a range and the chance past the line.

- Basis: MM-314, MM-315, MM-066. Tested: tested in Phase 4 and in use.
- Thesis it lets the Desk write: Not a thesis: the tool that turns a theory into a number for a threshold question.
- Pattern in the data: Not a signature: it reads the series itself.
- Data to dig: the series named in each question.
- Predictions it makes: The distribution behind every threshold question (R-DISTRIBUTION).

## Scoring and combining

| id | use | status |
|---|---|---|
| MM-309 | proper scores for every prediction (Brier) | in use |
| MM-310 | calibration checks once 30 predictions resolve | in use |
| MM-290 | combine the blind numbers (log odds mean, factor 1 until tested on Desk blinds) | in use |
| MM-292 | the surprisingly popular trial: each blind estimator guesses the others' average. Logged only | on trial |
| MM-305 | read market prices as odds | on trial |

## The seven lines

### FL-01

Thesis: Private credit funds hold slow loans to midsize firms but promise small investors some cash each quarter. In 2026 requests passed the 5 percent cap at several of the largest funds. If defaults keep rising, the queue grows and a fund may have to stop payouts or mark its loans down, and the banks that lend to these funds feel it.

Theories: TD-02, TD-01, TD-09, TD-06, TD-08

| dig item | what | where | status | theories | note |
|---|---|---|---|---|---|
| D-01-01 | The spread on the lowest rated US bonds, daily | FRED BAMLH0A3HYC | have | TD-06, TD-09 | FRED now keeps three years. Longer history goes on the browse list |
| D-01-02 | Repurchase requests and payouts at the largest nontraded funds, each quarter | fund statements and filings | browse | TD-02 | Q4 2026 numbers came from news (R35A-03, R35A-04, R35A-11). The final tender filings sit on the filing service, which asks for contact details, so the browsing chat reads the funds' own pages (browse list pass 3, BLK-050) |
| D-01-03 | Bank loans to nondepository financial institutions, weekly | Fed H.8 | have | TD-08 |  |
| D-01-04 | Private credit default rate, monthly | rating firms | need | TD-09 |  |
| D-01-05 | Listed fund prices against stated value | share prices of listed BDCs | browse | TD-02 | the price site cut off the Desk (BLK-046), so the browsing chat reads the prices (browse list pass 3) |

| prediction | due | theories | event |
|---|---|---|---|
| P35-01 | 2027-06-30 | TD-06, TD-09, TD-13 | The ICE BofA CCC and lower US high yield option-adjusted spread closes at 15.00 percentage points or more on any day from 4 January to 30 June 2027. |
| P35-02 | 2027-05-15 | TD-02, TD-01 | Any nontraded business development company or private credit interval or tender offer fund with net assets of 5 billion dollars and up pays out less than investors asked for (proration), or suspends its offer, in a repurchase offer that expires between 1 January and 31 March 2027. |
| P35-03 | 2027-12-31 | TD-02, TD-04, TD-08 | The private credit line breaks in 2027: its break, as defined for FL-01, happens between 1 January and 31 December 2027. |

### FL-02

Thesis: The Treasury market runs on borrowed money with almost no spare cash left in the Fed's reverse repo facility. When the debt limit deal comes, the Treasury refills its cash from bank reserves while hedge funds hold large borrowed Treasury trades. A jump in repo rates could force those trades to unwind.

Theories: TD-03, TD-10, TD-12

| dig item | what | where | status | theories | note |
|---|---|---|---|---|---|
| D-02-01 | SOFR and the rate on reserves, daily | FRED SOFR, IORB | have | TD-03, TD-12 |  |
| D-02-02 | Use of the Fed's standing repo operations, daily | FRED RPONTSYD | have | TD-12 |  |
| D-02-03 | Bank reserves and the reverse repo buffer | FRED WRESBAL, RRPONTSYD | have | TD-12 |  |
| D-02-04 | Treasury cash and debt under the limit | Daily Treasury Statement | have | TD-10 |  |
| D-02-05 | Leveraged fund positions in Treasury futures | CFTC Traders in Financial Futures | have | TD-03 |  |
| D-02-06 | Auction results: bid to cover and how far the high yield sat above the market | TreasuryDirect | have | TD-10 | Auction results read from the Treasury's fiscal data service for Round 35 (round35/records) |
| D-02-07 | Fed repo by collateral type (Treasuries, mortgage bonds, agency debt), daily | FRED RPONTSYD, RPONMBSD, RPONAGYD | have | TD-02, TD-12 | Read in pass C2 (R35B-13). Only Treasuries count for P35-05 |

| prediction | due | theories | event |
|---|---|---|---|
| P35-04 | 2027-09-30 | TD-03, TD-10, TD-12 | SOFR is 15 basis points or more above the interest rate on reserve balances (IORB) on at least one business day from 1 April to 30 September 2027. |
| P35-05 | 2027-03-31 | TD-10, TD-12 | The Federal Reserve's standing repo operations take in 25 billion dollars or more of Treasury collateral on at least one day from 1 January to 31 March 2027. |
| P35-06 | 2027-12-31 | TD-03, TD-10, TD-12 | The Treasury plumbing line breaks in 2027: its break, as defined for FL-02, happens between 1 January and 31 December 2027. |

### FL-03

Thesis: Japan is raising rates from near zero while its 30-year yield sits near a record and the yen is weak enough to have drawn record intervention in 2026. Money borrowed in yen to buy assets abroad can rush home if the yen jumps or yields spike, as in August 2024.

Theories: TD-07, TD-10, TD-03, TD-12

| dig item | what | where | status | theories | note |
|---|---|---|---|---|---|
| D-03-01 | Japan's government bond yields, daily | Ministry of Finance jgbcme | have | TD-10, TD-07 |  |
| D-03-02 | Yen per dollar, daily | FRED DEXJPUS | have | TD-07 |  |
| D-03-03 | Intervention records, monthly and daily | Ministry of Finance | have | TD-07, TD-12 | The Ministry's full intervention table and the three latest monthly reports (round35/records, R35C-01 to R35C-03) |
| D-03-04 | Bond auction results (bid to cover, tail) | Ministry of Finance | need | TD-10 |  |
| D-03-05 | Yen positions of leveraged funds | CFTC Traders in Financial Futures | need | TD-03, TD-07 |  |
| D-03-06 | Weekly flows of Japanese money into and out of foreign bonds | Ministry of Finance | need | TD-07 |  |

| prediction | due | theories | event |
|---|---|---|---|
| P35-07 | 2027-03-31 | TD-07, TD-10, TD-13 | The 30-year Japanese government bond yield closes above 4.30 percent on any business day from 4 January to 31 March 2027. |
| P35-08 | 2027-07-31 | TD-07, TD-12 | Japan's Ministry of Finance buys yen in the currency market (yen-buying intervention) on any day from 1 January to 30 June 2027. |
| P35-09 | 2027-12-31 | TD-07, TD-03, TD-10 | The Japan rates and yen line breaks in 2027: its break, as defined for FL-03, happens between 1 January and 31 December 2027. |

### FL-04

Thesis: China is moving hidden local government debt onto the state's own books while home prices still fall in most cities. The break would come if a local funding company or a big bank fails before the swap is done.

Theories: TD-04, TD-01, TD-10, TD-12

| dig item | what | where | status | theories | note |
|---|---|---|---|---|---|
| D-04-01 | New and second-hand home prices in 70 cities, monthly | National Bureau of Statistics | have | TD-04 |  |
| D-04-02 | Quota of new special local government bonds | government work report | have | TD-10, TD-12 |  |
| D-04-03 | Missed or extended payments by local funding companies | exchange notices, rating firms | need | TD-01 |  |
| D-04-04 | Progress of the hidden debt swap | Ministry of Finance of China | need | TD-12 |  |
| D-04-05 | Credit gap and debt service ratio for China | BIS | browse | TD-04 | the BIS data service is closed to the Desk's tools, so the browsing chat reads it (browse list pass 3, BLK-054) |
| D-04-06 | The IMF's latest review of China | IMF | browse | TD-04 | the IMF site refused the Desk before (BLK-013, BLK-025), so the browsing chat reads it (browse list pass 3, BLK-053) |

| prediction | due | theories | event |
|---|---|---|---|
| P35-10 | 2027-02-28 | TD-04, TD-13 | In China's official data for January 2027, new home prices fall from the month before in 50 or more of the 70 large and midsize cities. |
| P35-11 | 2027-03-31 | TD-10, TD-12 | China's 2027 government work report sets the quota of new special local government bonds above 4.4 trillion yuan. |
| P35-12 | 2027-12-31 | TD-01, TD-04, TD-12 | The China property and local government debt line breaks in 2027: its break, as defined for FL-04, happens between 1 January and 31 December 2027. |

### FL-05

Thesis: Commercial property loans written when rates were low must be refinanced at higher rates. Bank delinquency has eased, but office loans in mortgage bonds are still near their worst. A wave of maturities with values below the loans could hit banks that hold many of them.

Theories: TD-01, TD-09, TD-08, TD-04

| dig item | what | where | status | theories | note |
|---|---|---|---|---|---|
| D-05-01 | Bank delinquency on commercial property loans, quarterly | FRED DRCRELEXFACBS | have | TD-01 |  |
| D-05-02 | Delinquency of office loans in mortgage bonds, monthly | Trepp | browse | TD-09, TD-01 | October and November 2026 from search results (R35E-04). The trade site refused the Desk (403), so the browsing chat reads Trepp's own report (browse list pass 3, BLK-048) |
| D-05-03 | Commercial mortgages maturing in 2027 and 2028 | Mortgage Bankers Association | browse | TD-01 | the full survey is sold and search showed the public note only in part, so the browsing chat reads the public note (browse list pass 3, BLK-052) |
| D-05-04 | Failed banks | FDIC failed bank list | have | TD-08 | Every failure from 2000 to 2026 (round35/records, R35E-01, R35E-02, R35E-08) |
| D-05-05 | FDIC failures by year with total assets, since 2000 | FDIC failed bank list | have | TD-09 | Base rate for the 10 billion dollar leg (R35E-08) |

| prediction | due | theories | event |
|---|---|---|---|
| P35-13 | 2027-06-15 | TD-01, TD-13 | The delinquency rate on US commercial real estate loans excluding farmland at all commercial banks is 1.60 percent or more for the first quarter of 2027. |
| P35-14 | 2027-04-15 | TD-01, TD-09 | Trepp's delinquency rate for office loans in US commercial mortgage bonds (CMBS) is 12.00 percent or more for March 2027. |
| P35-15 | 2027-12-31 | TD-01, TD-08 | The commercial property line breaks in 2027: its break, as defined for FL-05, happens between 1 January and 31 December 2027 (for part a, any first release published in 2027). |

### FL-06

Thesis: Data centers are paid for more and more with debt, much of it in special companies off the builders' books. GPU cloud firms owe billions due in 2027 while their bonds yield as much as junk. If AI revenue comes in below plan, the weakest borrowers fail and the losses reach bond funds, insurers and private credit.

Theories: TD-05, TD-11, TD-01, TD-08, TD-06

| dig item | what | where | status | theories | note |
|---|---|---|---|---|---|
| D-06-01 | The Nasdaq Composite, daily | FRED NASDAQCOM | have | TD-05, TD-06 |  |
| D-06-02 | GPU cloud firms' debt due by year, ratings and bond yields | company statements, rating firms | browse | TD-01, TD-11 | CoreWeave's 2027 payments come from a secondary reading (R35F-05). Its filing table by facility sits on the filing service, so the browsing chat reads it from the company's own pages (browse list pass 3, BLK-051) |
| D-06-03 | The large cloud firms' spending plans for 2027 | earnings releases (late January and February 2027) | need | TD-11 |  |
| D-06-04 | Debt raised through data center project companies | rating firm and trade reports | need | TD-08 |  |
| D-06-05 | Which data center and AI computing borrowers owe 5 billion dollars or more, and their payments due by year | company statements, rating firm reports, trade reports | need | TD-01, TD-09 | Needed to price leg (b) of the FL-06 break against the default markets (tail gap 2 in engine/faultlines/FULL_2026-12-30.json) |

| prediction | due | theories | event |
|---|---|---|---|
| P35-16 | 2027-06-30 | TD-05, TD-06, TD-13 | The Nasdaq Composite closes at 22,079.91 or lower (20 percent below its record close of 27,599.89 on 6 October 2026) on any day from 4 January to 30 June 2027. |
| P35-17 | 2027-12-31 | TD-01, TD-11, TD-08 | CoreWeave files for bankruptcy, or misses a payment of interest or principal on its bonds or loans beyond the grace period, between 1 January and 31 December 2027. |
| P35-18 | 2027-12-31 | TD-05, TD-11, TD-01 | The AI build-out line breaks in 2027: its break, as defined for FL-06, happens between 1 January and 31 December 2027. |

### FL-07

Thesis: The break already started inside crypto: bitcoin fell by about half from its peak. Firms that borrowed to buy bitcoin owe dividends in dollars and have begun to sell coins to pay them. The open question is whether the loss leaves crypto through stablecoins or listed firms.

Theories: TD-11, TD-03, TD-02, TD-12

| dig item | what | where | status | theories | note |
|---|---|---|---|---|---|
| D-07-01 | Bitcoin, daily close | FRED CBBTCUSD | have | TD-03, TD-11 |  |
| D-07-02 | Stablecoin supply | DefiLlama | have | TD-02, TD-12 |  |
| D-07-03 | Strategy's holdings, sales and preferred dividends | company statements | browse | TD-11 | Counts and sales came from news (R35G-04, R35G-12, R35G-13). The company's purchase page refused the Desk (403), so the browsing chat reads it (browse list pass 3, BLK-047) |
| D-07-04 | Daily prices of USDT and USDC | CoinGecko | have | TD-12 | DefiLlama daily prices for both coins and CoinGecko's last 365 days for USDC (R35G-03, R35G-10) |
| D-07-05 | Share prices of firms that hold bitcoin | share price sites | browse | TD-11 | the price site cut off the Desk (BLK-046), so the browsing chat reads the prices (browse list pass 3) |

| prediction | due | theories | event |
|---|---|---|---|
| P35-19 | 2027-03-31 | TD-03, TD-11, TD-13 | Bitcoin closes below 40,000 dollars on any day from 1 January to 31 March 2027. |
| P35-20 | 2027-04-10 | TD-11, TD-01 | Strategy Inc. holds fewer bitcoin in its first disclosure of holdings dated on or after 31 March 2027 than in its disclosure for 31 December 2026 (or the last one before that date). |
| P35-21 | 2027-12-31 | TD-02, TD-11, TD-12 | The crypto leverage line breaks in 2027: its break, as defined for FL-07, happens between 1 January and 31 December 2027. |

Theories marked theory have no scored record at the Desk yet. Their weight in the court is small until predictions tagged with them resolve. Information, not instruction.
