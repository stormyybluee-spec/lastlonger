# R35G: Crypto leverage. Bitcoin, the treasury company and the two largest stablecoins

Lane R35G, Round 35 (REQ-032, Phase 7 of the fault line plan). As-of date 2026-12-30. Run inline by the main loop under the round gate in required mode. Line FL-07. General education, not advice.

Predictions covered: P35-19, P35-20, P35-21.

Records pulled today are in round35/records with checksums in INDEX.json. Records from the Phase 5 scan of the same day are cited by their FL5 ids in engine/faultlines/FL_2026-12-30.json. Facts that came only from search results say so.

## 0. The short version

1. Bitcoin closed at 47,982.14 on 29 December 2026, down 45.3 percent from 87,696 at the end of 2025. Its 2026 low was 43,023.47 on 4 December (R35G-01).
2. Strategy, the largest bitcoin treasury company, sold bitcoin in 2026: 32 coins in late May and 6,916 coins from 30 June to 10 August under a BTC Monetization Program started on 29 June (its own ledger, R35G-04). It then bought again, and its count at the end of September (847,666 on 28 September) was above the late June count (R35G-04, R35G-12, R35G-13).
3. Holders of Strategy's 2028 convertible notes, about 1.01 billion dollars, may ask for repayment on 15 September 2027. Strategy holds a cash reserve of about 4.5 billion dollars (R35G-05, R35G-06).
4. USDT never closed below 0.97 in the daily file. USDC did once, at 0.9611 on 12 March 2023 (R35G-03).
5. Desk numbers: 48 for a Bitcoin close below 40,000 by 31 March 2027, 22 for fewer coins at Strategy in early April than at 31 December (belief now 19, section 3), 6 for a break in 2027.

## 1. Claims

| id | claim | tier | status | source (url) | source date | as-of date | falsifier | quote | depth | grade |
|---|---|---|---|---|---|---|---|---|---|---|
| R35G-01 | Bitcoin closed at 47,982.14 dollars on Coinbase on 29 December 2026, against 87,696.00 on 31 December 2025, a fall of 45.3 percent. The 2026 low close was 43,023.47 on 4 December. 40,000 is 16.6 percent below the last close | T3 | confirmed | https://fred.stlouisfed.org/graph/fredgraph.csv?id=CBBTCUSD | 2026-12-30 | 2026-12-29 | A revision of the price file | n/a (computed from the saved file) | D3 | A1 |
| R35G-02 | USDT supply was 169.21 billion dollars against 173.49 billion a month before, and USDC 69.06 billion against 69.36 billion | T0 | confirmed | https://stablecoins.llama.fi/stablecoins?includePrices=true | 2026-12-30 | 2026-12-30 | The issuers' own reserve reports with other totals | n/a (table values) | D3 | B1 |
| R35G-03 | In the DefiLlama daily price file USDT never closed below 0.97, and USDC did once, at 0.9611 on 12 March 2023. The lowest USDC price in CoinGecko's last 365 days was 0.99902 | T3 | confirmed | https://stablecoins.llama.fi/stablecoinprices | 2026-12-30 | 2026-12-30 | Another price source with a lower close | n/a (computed from the saved file) | D3 | B1 |
| R35G-04 | Strategy sold bitcoin in 2026. Its own ledger, read in the owner's browser on 31 December 2026 (SRC-033A), shows five sales, in entries dated 1 June (32 coins), 30 June (1,363), 6 July (2,225), 3 August (1,638) and 10 August (1,690), 6,948 coins in all. News reports had 842,138 left after the 3 August sale. The figure of 5,226 coins used earlier in this round is the sum of the 30 June, 6 July and 3 August entries and leaves out the 10 August sale | T2 | confirmed | https://www.strategy.com/purchases (redirects to https://www.strategy.com/ledger) | 2026-12-30 | 2026-12-31 | A restated ledger | all BTC sold and corresponding figures for the average acquisition price of such BTC and the total cost of such acquisitions, have been removed | D3 | A2 |
| R35G-05 | Strategy's 2028 convertible notes: issued 19 September 2024, coupon 0.625 percent, maturity 15 September 2028, holders' put date 15 September 2027, 1,010 million dollars | T2 | plausible | https://www.strategy.com/zh/debt (search snippet, the Desk's fetch of the company site was refused, 403) | 2026-12 | 2026-12-30 | The indenture with another put date | 9/15/2027 | D1 | B2 |
| R35G-06 | Strategy held a US dollar reserve of about 4.5 billion in late November 2026. By board policy the reserve pays preferred dividends and debt interest only, and any other use, such as the principal of the 2028 notes that holders may put on 15 September 2027, needs a board vote | T4 | plausible | https://cryptobriefing.com/strategy-cash-reserve-2027-convertible-note, https://www.barchart.com/story/news/3031459/strategy-announces-digital-credit-capital-framework-usd-reserve-policy-strc-dividend-policy-digital-credit-and-mstr-repurchase-authorizations-and-btc-monetization-program | 2026-11 | 2026-11-30 | A board vote or filing that sets the reserve aside for the put | Any other use will require Board authorization | D1 | C2 |
| R35G-07 | Tether said its excess reserves stayed above 6 billion dollars on 19 December 2026 and that USDT in circulation fell below 172 billion from a May 2026 peak of 190 billion, as relayed by an exchange blog | T5 | speculative | https://www.kucoin.com/blog/en-can-tether-put-more-capital-behind-usdt-after-bitcoin-and-gold-declines-revived-reserve-scrutiny | 2026-12 | 2026-12-19 | Tether's attestation with other totals | excess reserves stayed above $6 billion | D1 | C3 |
| R35G-08 | Kalshi priced Bitcoin below 40,000 before 1 January 2027 at about 1, and Polymarket a dip to 40,000 in the week to 3 January at 1.65 | T3 | confirmed | https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXBTCMINY&limit=200 | 2026-12-30 | 2026-12-30 | Prices move every day | n/a (market prices) | D3 | B1 |
| R35G-09 | In November 2025 Strategy's executive chairman said there was no truth to a rumour of a 47,000 coin sale, and the company's count then was 641,692. The 2026 sales came later | T4 | plausible | https://www.theblock.co/news/business/2025-11-14-michael-saylor-no-truth-to-rumor-strategy-sold-47000-bitcoin-378918 | 2025-11-14 | 2025-11-14 | A filing showing a sale at that time | There is no truth to this rumor | D1 | B2 |
| R35G-10 | The prices for USDC from CoinGecko over 365 days stayed between 0.99902 and 1.0 or so, with no day near 0.97 | T3 | confirmed | https://api.coingecko.com/api/v3/coins/usd-coin/market_chart?vs_currency=usd&days=365&interval=daily | 2026-12-30 | 2026-12-30 | Another source with a lower price | n/a (computed from the saved file) | D3 | B1 |
| R35G-11 | Polymarket's market on any Strategy bitcoin sale resolved No for 'by 31 May 2026' and Yes for 'by 30 June 2026' and 'by 31 December 2026'. The market counted the sale in June, when the late May sale was announced | T3 | confirmed | https://gamma-api.polymarket.com/public-search?q=MicroStrategy%20sells&limit_per_type=25 | 2026-12-30 | 2026-12-30 | A reversal of the market's resolution | n/a (market resolution) | D3 | B1 |
| R35G-12 | On 29 June 2026 Strategy paused bitcoin buying with 847,363 coins and started a BTC Monetization Program that allows bitcoin sales to fund up to 1.25 billion dollars of preferred dividends and interest. No report of its end was found | T2 | plausible | https://www.theblock.co/news/business/2026-06-29-strategy-buys-btc-mstr-strc-collapse-bitcoin-holdings-underwater-406512, https://cryptonews.com/news/strategy-bitcoin-sale-mnav-below-1/ | 2026-06-29 | 2026-12-30 | A filing that ends the program | BTC Monetization Program | D1 | B2 |
| R35G-13 | Strategy bought 4,603 coins in late August (845,050 held), held 847,666 on 28 September and about 848,000 after 334 more by 4 October. So its count at the end of September was above the 847,363 of late June, even after selling 5,226 coins in July and August | T4 | plausible | https://theblock.co/news/business/2026-09-28-even-more-orange-michael-saylor-strategy-bitcoin-416976, https://theblock.co/news/business/2026-10-05-more-orange-than-ever-michael-saylor-strategy-bitcoin-417631, https://www.bitrue.com/blog/why-michael-saylor-strategy-sold-bitcoin-2026 | 2026-10-05 | 2026-10-04 | Strategy's 10-Q with another count at 30 September | total holdings reach 847,666 BTC | D1 | B2 |
| R35G-14 | Strategy's ledger showed 855,000 bitcoin at its newest entry, dated 21 December 2026 (1,500 bought that week), and 672,500 at 31 December 2025. No entry dated after 21 December showed when the page was read again at about 09:00 New York time on 31 December 2026 (SRC-033A). The baseline for P35-20 is fixed only after Strategy's first disclosure of 2027 (D-35-06) | T2 | confirmed | https://www.strategy.com/purchases | 2026-12-31 | 2026-12-21 | An entry dated 22 to 31 December 2026 | 132 12/21/2026 1,500 $45,551 $68 855,000 | D3 | A2 |
| R35G-15 | Strategy's shares (MSTR) closed at 62.42 on 30 December 2026, 59.89 percent lower than 52 weeks before, against a 52-week range of 51.65 to 197.00 (Stooq quote page, read in the owner's browser on 31 December 2026, SRC-033A) | T3 | confirmed | https://stooq.com/q/?s=mstr.us | 2026-12-30 | 2026-12-30 | Another price source with a different close | Date 2026-12-30 22:00:00 | D2 | B2 |

## 2. Thesis, methods and the data to dig (from engine/faultlines/DIGMAP.json)

Thesis: The break already started inside crypto: bitcoin fell by about half from its peak. Firms that borrowed to buy bitcoin owe dividends in dollars and have begun to sell coins to pay them. The open question is whether the loss leaves crypto through stablecoins or listed firms.

Methods that can test it: TD-11 (Reflexivity), TD-03 (Leverage and margin spiral), TD-02 (Run on promises to pay), TD-12 (The money view: par and the backstop).

| dig item | what | where | status |
|---|---|---|---|
| D-07-01 | Bitcoin, daily close | FRED CBBTCUSD | have |
| D-07-02 | Stablecoin supply | DefiLlama | have |
| D-07-03 | Strategy's holdings, sales and preferred dividends | company statements | browse |
| D-07-04 | Daily prices of USDT and USDC | CoinGecko | have |
| D-07-05 | Share prices of firms that hold bitcoin | share price sites | blocked |

## 3. Predictions registered

The Desk number is the registered one and is scored. The belief now column shows a later dated row in vault/beliefs.json where the court changed its view after pass C2.

| id | event | Desk | blind pool | market | belief now | methods |
|---|---|---|---|---|---|---|
| P35-19 | Bitcoin closes below 40,000 dollars on any day from 1 January to 31 March 2027. | 48 | 48.3 | none | 48 | TD-03, TD-11, TD-13 |
| P35-20 | Strategy Inc. holds fewer bitcoin in its first disclosure of holdings dated on or after 31 March 2027 than in its disclosure for 31 December 2026 (or the last one before that date). | 22 | 16.8 | none | 19 | TD-11, TD-01 |
| P35-21 | The crypto leverage line breaks in 2027: its break, as defined for FL-07, happens between 1 January and 31 December 2027. | 6 | 6.2 | none | 6 | TD-02, TD-11, TD-12 |

## 4. What would change the view

- A Strategy filing in early April 2027 with a lower count would settle P35-20.
- A Bitcoin close below 40,000 would settle P35-19 and raise the break odds.
- A deferred preferred dividend at Strategy would settle the break.

## 5. Gaps

- Strategy's own purchase page refused the Desk (403). Its filings sit on a service that asks for contact details (browse list).
- Treasury company share prices (the price site cut the Desk off, BLK-046).
- Exchange funding rates and open interest.

Information, not instruction.
