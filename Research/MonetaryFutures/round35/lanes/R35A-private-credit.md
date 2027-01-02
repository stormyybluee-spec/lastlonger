# R35A: Private credit and loans to weak firms. Are the cash promises of the big funds near a break?

Lane R35A, Round 35 (REQ-032, Phase 7 of the fault line plan). As-of date 2026-12-30. Run inline by the main loop under the round gate in required mode. Line FL-01. General education, not advice.

Predictions covered: P35-01, P35-02, P35-03.

Records pulled today are in round35/records with checksums in INDEX.json. Records from the Phase 5 scan of the same day are cited by their FL5 ids in engine/faultlines/FL_2026-12-30.json. Facts that came only from search results say so.

## 0. The short version

1. The spread on the lowest rated US bonds rose from 8.85 at the end of 2025 to 13.35 on 29 December 2026, with a high of 14.17 on 25 November. No day reached 15 in the 3 years FRED keeps (R35A-01, R35A-10).
2. The big nontraded funds kept paying only part of what investors asked for. Search reports put Blackstone's BCRED at about 9 percent of shares asked in Q4 2026 against a 5 percent cap, and Blue Owl's OCIC at 16.8 percent asked in Q3 with about 30 percent of requests paid (R35A-03, R35A-04).
3. Ares Strategic Income Fund, about 22 billion dollars, prorated for the fourth quarter in a row: 11.9 percent of shares asked in Q4, 42.1 percent of each request paid (R35A-11).
4. Paying only part of the requests (proration) is not a break under the Desk's rule. A break needs a full stop, a quarterly fall of 10 percent in value per share, a CCC spread of 18, or, added in this round, a listing or merger whose shares open 10 percent below value (R35A-02).
5. Writers who defend the funds say the cap works as designed and the loans are sound. The Desk counts that as the main case against a break (R35A-07).
6. Desk numbers: 35 for a CCC spread of 15 by 30 June 2027, 94 for more proration in Q1 2027, 22 for a break in 2027.

## 1. Claims

| id | claim | tier | status | source (url) | source date | as-of date | falsifier | quote | depth | grade |
|---|---|---|---|---|---|---|---|---|---|---|
| R35A-01 | The CCC and lower US high yield spread (BAMLH0A3HYC) was 13.35 on 29 December 2026. Its 2026 high was 14.17 on 25 November. The FRED file holds 3 years and no day at 15.00 or more | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A3HYC&cosd=1996-12-31 | 2026-12-30 | 2026-12-29 | A revision of the series by its owner | n/a (computed from the saved file) | D3 | A1 |
| R35A-02 | The old FL-01 rule missed one path: a fund can end repurchases by listing or by merging into a listed fund, which is not a suspension. The Desk added leg (d) before registration: shares that close 10 percent or more below the last value per share on the first trading day | T4 | plausible | round35/CREATIVE_R35.json item CR-35-03 and round35/questions.json amendments | 2026-12-30 | 2026-12-30 | A rule reading that treats such a listing as a suspension | n/a (Desk reasoning) | D0 | B2 |
| R35A-03 | Blackstone's BCRED: investors asked to cash out about 9 percent of shares in the Q4 2026 tender, against about 10 percent the quarter before, and the fund buys back 5 percent, so requests were prorated | T4 | plausible | https://www.fa-mag.com/news/blackstone-s--74-5b-private-credit-fund-sees-fewer-withdrawal-requests-89454.html | 2026-12 | 2026-12-30 | The fund's tender result showing requests under 5 percent | investors sought to cash out roughly 9% of shares | D1 | B2 |
| R35A-04 | Blue Owl's OCIC: Q3 2026 requests of about 3.1 billion dollars, 16.8 percent of shares, against a 5 percent limit, with about 30 percent of tendered shares expected to be accepted pro rata | T4 | plausible | https://www.blueowl.com/repurchase-offers-ocic (operator page to check), search result summary, 30 December 2026 | 2026-10 | 2026-12-30 | The final Q3 result on the fund's filing | 16.8 percent of OCIC's shares outstanding | D1 | B2 |
| R35A-05 | OCIC's Q1 2026 requests equalled 21.9 percent of shares, up from 5.2 percent the quarter before, the first quarter of proration across the nontraded BDC group | T4 | plausible | https://altswire.com/blue-owls-ocic-absorbs-988m-in-q1-redemptions-as-nav-holds-non-accruals-stay-flat/, search result summary, 30 December 2026 | 2026-05 | 2026-12-30 | The fund's Q1 2026 filing | 21.9% of shares outstanding | D1 | B2 |
| R35A-06 | OCIC announced on 25 November 2026 a Q4 tender for up to 5 percent of shares, 98,120,924 shares on the 30 September count | T4 | plausible | https://alpha-maven.com/news/private-credit/blue-owl-credit-income-announces-tender-offer-to-repurchase-up-to-5-of-shares-outstanding-seeking-alpha | 2026-11-25 | 2026-12-30 | The tender document showing another size | up to 98,120,924 shares | D1 | B2 |
| R35A-07 | The case against a break: actual payouts are capped at 5 percent of value by design, and perpetual nontraded BDCs paid out 4.8 percent of value on average in Q4 2025, with five funds paying above the cap | T4 | plausible | https://caia.org/blog/2026/04/20/private-credit-redemptions-defaults-and-wrappers-oh-my | 2026-04-20 | 2026-12-30 | A large fund that stops all payouts | capped at 5% of NAV by design | D1 | B2 |
| R35A-08 | Goldman Sachs Private Credit Corp's Q1 2026 requests were 4.999 percent of shares, just under its cap, up from 3.5 percent in Q4 2025 | T4 | plausible | https://finance.yahoo.com/markets/stocks/articles/goldman-sachs-private-credit-fund-011036832.html | 2026-04 | 2026-12-30 | The fund's filing showing another share | 4.999% | D1 | B2 |
| R35A-09 | US banks' loans to nondepository financial institutions stood at 2,138 billion dollars in the Fed's H.8 release read in Phase 5 | T0 | confirmed | https://www.federalreserve.gov/releases/h8/current/default.htm | 2026-12 | 2026-12 | A revision in the next H.8 release | n/a (table value) | D3 | A1 |
| R35A-10 | The CCC spread was 8.85 on 31 December 2025, so it rose 4.50 points in 2026 to 13.35 on 29 December | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A3HYC&cosd=1996-12-31 | 2026-12-30 | 2026-12-29 | A revision of the series | n/a (computed from the saved file) | D3 | A1 |
| R35A-11 | Ares Strategic Income Fund, with about 22 billion dollars of net assets, received requests for 11.9 percent of its shares (44,305,975 shares) in the Q4 2026 tender that expired on 18 December and will buy 5 percent, about 42.1 percent of each request. It was the fourth quarter in a row of proration | T2 | plausible | https://stockanalysis.com/news/ares-strategic-income-fund-caps-withdrawals-q4-2026/ (search result, the fund's tender amendment is on the filing service) | 2026-12-28 | 2026-12-18 | The final tender result with another share | 11.9% of Shares outstanding | D1 | B2 |
| R35A-12 | Blue Owl's OCIC and OTIC fourth quarter 2026 repurchase offers were still open when read: each began on 2 December 2026 and expires on 31 December 2026 at 7:00 PM New York time, with payment expected on 29 January 2027 and the price still to be set. Final results were not out (the funds' own offer pages, read in the owner's browser on 31 December 2026, SRC-033A) | T2 | confirmed | https://www.blueowl.com/repurchase-offers-ocic, https://www.blueowl.com/repurchase-offers-otic | 2026-12 | 2026-12-31 | The final results with other dates | Anticipated payment date 1/29/2027 | D2 | B1 |
| R35A-13 | The VanEck BDC Income ETF (BIZD), a fund of business development companies, closed at 11.68 on 30 December 2026, 6.71 percent lower than 52 weeks before, against a 52-week range of 10.8928 to 12.9662 (Stooq quote page, read in the owner's browser on 31 December 2026, SRC-033A). Stooq does not say whether the range uses closes or prices during the day | T3 | confirmed | https://stooq.com/q/?s=bizd.us | 2026-12-30 | 2026-12-30 | Another price source with a different close | Date 2026-12-30 22:00:00 | D2 | B2 |

## 2. Thesis, methods and the data to dig (from engine/faultlines/DIGMAP.json)

Thesis: Private credit funds hold slow loans to midsize firms but promise small investors some cash each quarter. In 2026 requests passed the 5 percent cap at several of the largest funds. If defaults keep rising, the queue grows and a fund may have to stop payouts or mark its loans down, and the banks that lend to these funds feel it.

Methods that can test it: TD-02 (Run on promises to pay), TD-01 (Rollover clock), TD-09 (Defaults come in clusters), TD-06 (Financial conditions and recession odds), TD-08 (Contagion through links).

| dig item | what | where | status |
|---|---|---|---|
| D-01-01 | The spread on the lowest rated US bonds, daily | FRED BAMLH0A3HYC | have |
| D-01-02 | Repurchase requests and payouts at the largest nontraded funds, each quarter | fund statements and filings | browse |
| D-01-03 | Bank loans to nondepository financial institutions, weekly | Fed H.8 | have |
| D-01-04 | Private credit default rate, monthly | rating firms | need |
| D-01-05 | Listed fund prices against stated value | share prices of listed BDCs | blocked |

## 3. Predictions registered

The Desk number is the registered one and is scored. The belief now column shows a later dated row in vault/beliefs.json where the court changed its view after pass C2.

| id | event | Desk | blind pool | market | belief now | methods |
|---|---|---|---|---|---|---|
| P35-01 | The ICE BofA CCC and lower US high yield option-adjusted spread closes at 15.00 percentage points or more on any day from 4 January to 30 June 2027. | 35 | 35.0 | none | 35 | TD-06, TD-09, TD-13 |
| P35-02 | Any nontraded business development company or private credit interval or tender offer fund with net assets of 5 billion dollars and up pays out less than investors asked for (proration), or suspends its offer, in a repurchase offer that expires between 1 January and 31 March 2027. | 94 | 92.9 | none | 96 | TD-02, TD-01 |
| P35-03 | The private credit line breaks in 2027: its break, as defined for FL-01, happens between 1 January and 31 December 2027. | 22 | 19.4 | none | 22 | TD-02, TD-04, TD-08 |

## 4. What would change the view

- A large fund that stops all payouts, or a quarterly fall of 10 percent in value per share, would be a break.
- Q1 2027 requests under 5 percent at every large fund would cut P35-02 and the break odds.
- A CCC spread above 15 would settle P35-01 and raise the break odds.

## 5. Gaps

- Fund-level request and payout data come from news. The filings sit on a service that asks automated clients for contact details, so the browsing chat reads fund pages (browse list).
- Listed BDC share prices: the price site cut the Desk off (BLK-046).
- A monthly default rate for private credit loans.

Information, not instruction.
