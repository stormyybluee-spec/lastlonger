# R28A: The 2027 plumbing watch. Debt limit, cash plumbing, the stablecoin law, bill supply and market odds

Lane R28A, Round 28. As-of date 2026-12-23. General education, not advice.
Sources: round28/FRAME_R28.md, round26/curiosity/CURIOSITY.md (question 3 and the money plumbing set), round26/curiosity/C-A.md (Q1 to Q6), C-E.md (Q10), round20 (DEBATE_R20, REDTEAM_R20, R20B), round24/lanes/R24B-money.md. Vault asked first: "debt limit extraordinary measures X-date" and "TGA reverse repo reserves SOFR" (results R14B-26, R6V-14, R9B-32, R8A-26, L2-01, DCA-22).
Primary data pulled directly today: Treasury Fiscal Data API (Daily Treasury Statement tables IIIC and operating cash, Debt to the Penny, Monthly Statement of the Public Debt), the Fed's H.4.1 of 17 December 2026, FRED series from the Fed and the New York Fed, the New York Fed markets API (SOFR, EFFR, Treasury operations), the New York Fed purchase schedule page, the Fed's 9 December implementation note, the GENIUS Act text (Public Law 119-27 on govinfo.gov), OCC Bulletin 2026-50, Treasury's 4 November refunding statement and TBAC report, Treasury daily yield curves, DefiLlama, CoinGecko, rwa.xyz, Kalshi and Polymarket public APIs.
Status: complete for this round except the Kalshi debt-limit market (blocked, section 7).

## 0. The short version

1. The debt limit is 41.1 trillion dollars (exactly 41,103,996 million), set by the July 2025 budget law. On 21 December 2026 the debt that counts toward it was 40,666 billion dollars, so the room left was about 438 billion dollars (Treasury daily statement, table IIIC). The room shrank by about 340 billion dollars in November.
2. Round 20 said the limit "could bind around the turn of the year". That is now too early. At last winter's pace it binds in early March, at the pace of July to November in early February. The Bipartisan Policy Center (BPC) says "February or March 2027". No Treasury letter about special accounting steps ("extraordinary measures") was found by 23 December. No X-date estimate exists yet from Treasury or CBO. BPC says cash and special steps last "roughly six to nine months", which puts the X-date in the second half of 2027.
3. From 3 January 2027 the Democratic Party leads both houses (Senate 56 to 44, House 260 to 175, as reported by PolitiFact on 17 December). The lame-duck Congress did not change the limit. Government funding runs to 19 March 2027.
4. The cash cushion is still empty. The Fed's overnight reverse repo with money funds held 0.26 billion dollars on 22 December (Round 24's "about 0.24 billion" is confirmed in size). Bank reserves were 2,919 billion dollars on Wednesday 16 December. The Treasury's account held 916 billion dollars on 21 December.
5. The Fed's "reserve management purchases" (RMPs) of bills began on 12 December 2025 at about 40 billion dollars a month, slowed to 25 and then 10, paused from 14 August 2026, and restarted at about 10 billion dollars for 14 December 2026 to 14 January 2027. Separately, the Fed never stopped buying bills with money from its maturing mortgage bonds (about 12 to 18 billion dollars a month). Fed bill holdings rose about 394 billion dollars in a year.
6. SOFR, the main overnight repo rate, was 4.17% on 22 December against 4.15% paid on reserves (IORB). On ordinary days it sits 2 to 5 basis points above. It reached 13 above at the November month end. In October and November 2025, after the last debt-limit refill, it reached 16 above on ordinary days.
7. The stablecoin law (GENIUS Act) starts on 18 January 2027, confirmed from the law text and the OCC rule. Reserves may be cash, deposits, Treasuries with 93 days or less left, overnight repo, government money funds or tokens of these. Overnight reverse repo may be backed by longer Treasury notes and bonds, so the law does not force every reserve dollar into bills. The OCC dropped its proposed presumption that "rewards" paid by a partner break the interest ban.
8. Dollar stablecoins are shrinking, not growing: about 279 billion dollars on 23 December against about 302 billion at the end of 2025 (DefiLlama). USDT fell about 14 billion dollars since 30 September. Tether held 132.4 billion dollars of bills directly and indirectly on 30 September, under 2% of the 7.6 trillion dollars of bills outstanding. Tokenized Treasury funds, which can pay a yield, hold about 15.3 billion dollars.
9. Bills are 23.4% of marketable debt (30 November), up from 22.3% a year earlier. The next refunding is on 3 February 2027. Treasury still says coupon sizes hold "for the next several quarters". Its advisers (TBAC) say increases "will be warranted later in FY27".
10. Market odds: a US government shutdown in 2027 about 55% (Kalshi bid 55, ask 57 cents) and about 53% (Polymarket). A shutdown by 20 March 2027 about 31% (Polymarket). The Kalshi debt-limit market could not be read (rate limit, section 7).

Six predictions and three Desk cards are proposed. Desk numbers: extraordinary measures start by 31 March 2027, 75%. A bill-curve kink of 20 basis points in 2027, 35%. A repo squeeze above 10 basis points on an ordinary day after a deal, 35%. Fed RMPs above 120 billion dollars in 2027 schedules, 45%. USDT or USDC below 0.995 dollars on a daily price in 2027, 7%. Tether's year-end bills below its September figure, 70%.

## 1. Findings

### 1.1 The debt limit

**Level and how it was set.** The statutory limit on the Treasury's daily statement is 41,103,996 million dollars. The July 2025 budget reconciliation law (the "One Big Beautiful Bill Act") raised it by 5 trillion dollars to that level (CRS IF10292, read in Round 20, and BPC). The line is the same on every daily statement in December.

**Debt subject to limit now.** Table IIIC of the Daily Treasury Statement gives the pieces. For 21 December 2026: debt held by the public 33,078,249, plus intragovernmental holdings 7,788,563, minus debt not subject to limit (474, 196,496 of unamortized discount, and 3,591), all in millions. That gives 40,666,251 million dollars. Room: 437,745 million, about 438 billion dollars. Total public debt (Debt to the Penny) was 40,866.8 billion dollars the same day. The difference is mostly unamortized discount on bills.

How fast the room is shrinking (debt subject to limit at the start of each month, from the same table):
| Date | Debt subject to limit | Room under the limit |
|---|---|---|
| 2 Jan 2026 | 38.25 trillion | 2,857 billion |
| 1 Jul 2026 | 39.21 trillion | 1,889 billion |
| 1 Oct 2026 | 40.06 trillion | 1,043 billion |
| 2 Nov 2026 | 40.31 trillion | 798 billion |
| 1 Dec 2026 | 40.65 trillion | 457 billion |
| 18 Dec 2026 | 40.66 trillion | 448 billion |
| 21 Dec 2026 | 40.67 trillion | 438 billion |

From 1 July to 1 December the debt subject to limit rose about 1,432 billion dollars, about 286 billion a month. December is quieter because of mid-month company tax payments. Last winter, from 22 December 2025, the same measure rose 445 billion dollars by 2 March 2026 and 614 billion by 16 March 2026 (Desk arithmetic from table IIIC). Applied to today's room, that path reaches the limit in early March 2027. The faster pace of the second half of 2026 reaches it in early February. A press report (CBNC, 22 December) projects "around February 11" from a pace of 8.2 billion dollars a day. BPC (issue brief of 18 November 2026, updated 7 December) says "most likely ... February or March 2027". BNY strategists are reported to say "second half of Q1" (secondary).

**Extraordinary measures.** No Treasury letter to Congress on extraordinary measures in 2026 was found (search of home.treasury.gov press releases returned only letters up to 17 January 2025). The 4 November refunding statement does not mention the debt limit. TBAC "encourages Congress to act to raise or suspend the debt limit". In past episodes Treasury wrote about three to four weeks before it reached the limit (Secretary Yellen's letter of 27 December 2024 named a start between 14 and 23 January 2025). So a letter is likely in January or February 2027.

**X-date.** No Treasury or CBO X-date exists yet. BPC: cash and special steps last "roughly six to nine months" after the limit is reached, and timing is "highly uncertain". That points to roughly August to December 2027. CRFB's deadline page (21 December) lists no X-date and says special steps "could delay default by several months". Things that could move it: tariff refunds (BPC says customs began refunding "as much as 166 billion dollars", about 130 billion by 30 September 2026, and a court has ruled the replacement tariffs unlawful, under appeal), an 87.6 billion dollar supplemental request, interest costs and April tax receipts.

**Congress from 3 January 2027.** The 120th Congress has Democratic majorities in both houses: Senate 56 to 44 (including two independents who caucus with Democrats) and House 260 to 175, as reported by PolitiFact (17 December). Hakeem Jeffries is the expected Speaker and Chuck Schumer has been chosen as majority leader (same source). 56 seats is short of the 60 needed to end debate in the Senate, so a stand-alone debt-limit bill would need some Republican votes, or a budget reconciliation bill, which needs the President's signature like any other law. In the lame-duck session Republicans discussed raising the limit before January (Roll Call, Cato, Bloomberg Government), but the session adjourned without doing so (CBNC, 22 December) and the limit on the 21 December statement is unchanged. The stopgap funding law runs to 19 March 2027 (signed 12 December, House 344 to 74, Senate 82 to 14, as reported by IEDC and SpacePolicyOnline, not checked on congress.gov). No announced plan for the debt limit from the incoming leaders was found. A PolitiFact source mentions a debt limit increase only as an example of a hard vote that the new majority could pass.

### 1.2 Cash plumbing

**Treasury General Account (TGA).** 916.2 billion dollars at the close of 21 December (DTS), 901.7 billion on 18 December (a press report says 902 billion, a match). Wednesday 16 December level 924.4 billion (H.4.1). Treasury assumes about 850 billion at the end of December and about 1 trillion at the end of March, and says the account "could peak at 1.025 trillion (plus or minus 50 billion) in late November and late January" (refunding statement, 4 November). The end-of-March assumption sits awkwardly with a limit that binds in February or March, because once special steps start Treasury usually lets the account run down.

**Overnight reverse repo (ON RRP).** 0.262 billion dollars on 22 December (FRED RRPONTSYD, New York Fed data). The 2026 high was 26.9 billion on 30 June, and the low 0.03 billion on 20 July. Round 24's "about 0.24 billion" (R6V-14, 21 October) is confirmed as the right size. A correction for the Vault: R9B-32 says "reverse repo 335 billion dollars on 4 November 2026". That figure is the Fed's reverse repo with foreign official accounts (338.2 billion, FRED WREPOFOR), not the domestic money-fund facility, which held 0.225 billion that day. On 16 December the foreign official pool was 330.7 billion (H.4.1 week average).

**Bank reserves.** 2,919.5 billion dollars on Wednesday 16 December, 2,995.7 billion as the week average (H.4.1, 17 December). A year earlier (3 December 2025) the week average was 2,858.3 billion.

**The Fed's bill purchases.** The FOMC directive of 9 December 2026 tells the Desk to buy bills "when appropriate ... to maintain an ample level of reserves" and to reinvest all principal from its mortgage bonds into bills. The New York Fed schedule page lists the RMP amounts:
| Schedule period | RMPs | Reinvestment purchases |
|---|---|---|
| 12 Dec 2025 to 14 Jan 2026 | about 40 billion | about 14.4 billion |
| 15 Jan to 12 Feb 2026 | about 40 billion | about 15.4 billion |
| 13 Feb to 12 Mar 2026 | about 40 billion | about 13.4 billion |
| 13 Mar to 13 Apr 2026 | about 40 billion | about 13.8 billion |
| 14 Apr to 13 May 2026 | about 25 billion | about 15.5 billion |
| 14 May to 11 Jun 2026 | about 10 billion | about 16.3 billion |
| 12 Jun to 13 Jul 2026 | about 10 billion | about 16.5 billion |
| 14 Jul to 13 Aug 2026 | about 10 billion | about 17.6 billion |
| 14 Aug to 11 Dec 2026 (four periods) | none | 17.0, 15.6, 14.6, 14.0 billion |
| 14 Dec 2026 to 14 Jan 2027 | about 10 billion | about 12.4 billion |

So RMPs total about 225 billion dollars if the current schedule is completed. Operation results from the New York Fed API add up to 372.3 billion dollars of bill purchases in calendar 2026 to 21 December (RMPs plus reinvestment). The H.4.1 shows bills held outright at 598.9 billion on 16 December, up 394.4 billion on the year (week average). Round 24's card said the New York Fed "restarted buying short-term Treasury bills, about 10 billion dollars over a month" on 11 December. That is right for RMPs. But reinvestment bill buying never stopped. Purchases after the restart: 4.20 billion on 15 December, 2.80 billion on 17 December, 4.20 billion on 21 December.

**SOFR against interest on reserves in December.** The Fed raised its range to 4.00% to 4.25% effective 10 December. IORB is 4.15%, ON RRP offers 4.00% and the standing repo facility lends at 4.25%. Daily (New York Fed):
| Date | SOFR | IORB | Gap (basis points) | Note |
|---|---|---|---|---|
| 30 Nov | 4.03 | 3.90 | +13 | month end |
| 1 Dec | 4.02 | 3.90 | +12 | first day of month |
| 2 Dec | 3.99 | 3.90 | +9 | |
| 3 to 9 Dec | 3.91 to 3.93 | 3.90 | +1 to +3 | |
| 10 Dec | 4.15 | 4.15 | 0 | first day of the new range |
| 11 Dec | 4.13 | 4.15 | -2 | |
| 15 Dec | 4.20 | 4.15 | +5 | tax and coupon settlement day |
| 16 to 22 Dec | 4.17 to 4.18 | 4.15 | +2 to +3 | |

SOFR volume was about 3,255 billion dollars on 22 December, and the 99th percentile was 4.25%, the standing repo rate. Standing repo use was 0.002 billion. Fed funds traded at 4.14%. The year end (31 December) is still ahead.

**The precedents, measured.** 
- 2019: the debt limit was suspended on 2 August 2019 and the Treasury refilled its account. On 17 September 2019 SOFR printed 5.25% against 2.10% paid on excess reserves, 315 basis points above.
- 2023: after the June deal the Treasury account rose from 49 billion dollars (31 May) to 544 billion (26 July). The ON RRP pool fell from 2,160 billion (1 June) to 1,652 billion (31 August), so money funds paid for most of the refill. Reserves barely moved (3,309 to 3,238 billion).
- 2025: after the 4 July law the account rose from 323 billion (23 July) to 941 billion (5 November). ON RRP fell from 196 billion to about 3 to 17 billion, and reserves fell about 500 billion (3,362 to 2,863 billion). From 15 September to 29 December 2025, SOFR was 10 or more basis points above IORB on 16 days that were not the first or last business day of a month, with a high of 16 on 28 October, and 32 at the 31 October month end. The Fed began RMPs on 12 December 2025.
So in two of the last four refills (2019 and 2025) the repo rate rose more than 10 basis points above the reserve rate on an ordinary day within about four months.

**A twist the Desk has not written down.** While the limit binds, the Treasury spends down its account, which adds reserves to banks. The refill after a deal mostly takes them back. So the refill alone returns reserves to about where they started. Squeezes happened when the refill overshot the starting level (2025: the account started 2025 well below where it ended), when the reverse repo cushion was empty, or when the Fed was shrinking its balance sheet at the same time. In 2027 the cushion is empty and the Fed is buying, not shrinking. The risk is a Fed that pauses RMPs during the drawdown, when reserves look plentiful, and then restarts too slowly. That is an I2 structural reading, not a documented fact.

### 1.3 The stablecoin law

**Effective dates.** Section 20 of the GENIUS Act (Public Law 119-27, approved 18 July 2025) says the Act takes effect on the earlier of 18 months after enactment (18 January 2027) or 120 days after the primary federal regulators issue "any final regulations". The OCC issued its final rule on 21 October 2026 (Bulletin 2026-50), which would give 18 February 2027, so 18 January 2027 is the binding date. The OCC bulletin says "The final rule will be effective on January 18, 2027." Section 3(b) bans digital asset service providers from offering a non-permitted payment stablecoin to people in the US from 3 years after enactment, which is 18 July 2028.

**What reserves are allowed (section 4(a)(1)(A)).** At least 1 to 1, in: US coins and currency or Fed balances, demand deposits at insured banks, Treasury bills, notes or bonds with 93 days or less left (or issued at 93 days or less), money received under overnight repo backed by bills of 93 days or less, overnight reverse repo "collateralized by Treasury notes, bills, or bonds" (tri-party, centrally cleared or with a strong counterparty), registered government money market funds holding only these, other similar federal assets approved by the regulator, and tokenized forms of these. So the Desk's older rows (L2-01, DCA-22: "Treasuries with 93 days or less, repo on such bills, deposits or cash") are incomplete. An issuer can lend cash overnight against long Treasuries and count it. The law pulls money to the short end, but not only into bills.

**The OCC final rule (as summarized by Mayer Brown, November 2026).** At least 5% of reserves in on-demand deposits (the proposal said 10%). A 40% cap on any one counterparty stays, with exclusions for US government exposure, custody and cleared repo. The OCC did not finalize the 30% weekly liquidity minimum, the 20-day average maturity limit, the 50% daily limit at one bank, or the 0.5% insured-deposit rule for issuers above 25 billion dollars. Redemption within two business days, with a notice to the OCC within 24 hours if redemption requests pass 10% of supply in a day. Other agencies' rules (Fed, FDIC, NCUA, Treasury's state-regime rule) are mostly still proposals, by the same source. One secondary source says the FDIC finalized its rule on 10 December. Not checked.

**The interest ban and the rewards route.** Section 4(a)(11): no permitted or foreign issuer may pay a holder "any form of interest or yield (whether in cash, tokens, or other consideration) solely in connection with the holding, use, or retention" of the coin. The ban names issuers. The OCC proposal would have presumed a breach when an affiliate or "related third party" pays yield. The final rule did not keep that presumption and gave no safe harbor either, keeping power to act against evasion (Mayer Brown). The Senate market-structure bill (CLARITY), which carried a compromise that bars passive yield but allows rewards for "bona fide" activity, failed a cloture vote 49 to 50 on 15 September 2026 and lapses on 3 January 2027, as reported (Forbes and others, not checked on the Senate record). So the exchange-rewards route is open on 18 January, watched but not closed.

**Supply by issuer (DefiLlama, 23 December 2026).**
| Coin | Supply | End 2025 | Note |
|---|---|---|---|
| All dollar stablecoins | 278.5 billion | 302.4 billion | down about 8% |
| USDT (Tether) | 169.7 billion | 187.1 billion | Tether reported 183.5 billion of tokens on 30 Sep |
| USDC (Circle) | 69.0 billion | 76.0 billion | |
| USDe, USDS, DAI | 5.0, 4.5, 3.6 billion | | crypto-backed |
| RLUSD, USDG, PYUSD, USD1 | 3.1, 2.6, 2.4, 2.0 billion | | fiat-backed |
| USAT (Tether's US coin, issued by Anchorage) | about 0.19 billion (30 Nov) | | one aggregator page |

USDT traded at 0.99897 dollars on 23 December (CoinGecko). Its lowest daily price in the last 90 days was 0.99819 on 30 October. USDC's lowest was 0.99902 the same day.

**Share in Treasury bills.** Tether's Q3 release (30 October, BDO attestation as of 30 September): total assets 191.45 billion dollars, tokens issued 183.47 billion, excess reserves 7.95 billion, "direct and indirect holdings of U.S. Treasury bills total 132.4 billion" (about 69% of assets). A secondary report gives 122.84 billion held directly. Against 7,608.6 billion dollars of bills outstanding (30 November), Tether holds about 1.7%. Circle's page says most USDC reserves sit in the Circle Reserve Fund, a government money fund that holds cash, short Treasuries and overnight Treasury repo, but the page showed no amounts today. Round 1's snapshot (Circle held more reverse repo than bills) was not refreshed.

**Tokenized money funds.** rwa.xyz shows 15.31 billion dollars of tokenized Treasury funds, up 8.7% in 30 days, about 5.5% of dollar stablecoin supply. Largest: Circle USYC 2.52 billion, Ondo USDY 2.38 billion, BlackRock BUIDL 2.32 billion, Franklin iBENJI 1.97 and BENJI 1.13 billion. Reader A's starting point ("about 5% today") is confirmed.

### 1.4 Bill supply and the 2027 refunding

- Bills outstanding: 7,608.6 billion dollars on 30 November 2026 (Monthly Statement of the Public Debt), up 885 billion in a year. Bills are 23.4% of marketable debt held by the public, up from 22.3% on 30 November 2025 (Desk arithmetic: bills over bills plus notes, bonds, TIPS and floating notes).
- Refunding of 4 November 2026 (statement of Assistant Secretary Hunter McMaster): 125 billion dollars offered, coupon sizes held. "Treasury anticipates maintaining nominal coupon and FRN auction sizes for the next several quarters." The words "at least" were dropped from earlier guidance (Round 20, R20B-22). Bill sizes were to shrink around mid-December and "rise across the curve in January". The 7-year note moves to a quarterly new issue with two reopenings from March 2027. Buybacks: up to 70 billion dollars for liquidity and 25 billion for cash management this quarter.
- TBAC report (same day): "increases in coupon auction sizes will be warranted later in FY27" and current sizes "are likely to shift Treasury's debt profile toward an increasing share of bill and shorter-term funding". No stablecoin line.
- Next refunding announcement: Wednesday 3 February 2027. That date may fall close to the day the limit binds. In past episodes Treasury cut bill sizes while special steps lasted, which shrinks the bill supply that money funds and stablecoin issuers want.
- Bill curve on 22 December (Treasury par yields): 1 month 4.34%, 2 months 4.45%, 3 months 4.45%, 4 months 4.55%, 6 months 4.65%, 1 year 4.74%, 10 years 5.02%. The curve rises with maturity, which fits a market that expects more rate rises. No debt-limit kink is visible yet.

### 1.5 Market odds

| Market | Venue | Price | Time |
|---|---|---|---|
| Government shutdown at least 1 day in 2027 | Kalshi KXGOVTSHUTLENGTH-27JAN01 | bid 0.55, ask 0.57, last 0.57 | updated 16:36 UTC 23 Dec |
| Government shutdown by 31 Dec 2027 | Polymarket | 0.535 (bid 0.53, ask 0.54) | 23 Dec |
| Government shutdown by 20 Mar 2027 | Polymarket | 0.315 (bid 0.29, ask 0.34) | 23 Dec |
| US defaults on debt before 1 Jan 2027 | Polymarket | 0.0025 | 23 Dec |
| Debt limit increased before 1 Jan 2027 | Kalshi KXDEBTLIMITINCREASE | about 0.04 (search summary, undated) | page blocked |

A shutdown is about spending bills (the 19 March deadline), not about the debt limit. The two can be tied together in a deal. No market on the X-date, on extraordinary measures, on repo spreads or on a stablecoin depeg in 2027 was found. Kalshi's debt-limit market exists but answered "too many requests" to the API and the fetch tool all session.

### 1.6 Corrections and checks for earlier Desk rows

| Earlier row | What it said | Finding |
|---|---|---|
| Round 20 (DEBATE_R20 line 209, REDTEAM RT-03) | the limit "could bind around the turn of the year" | contradicted. Room was 438 billion on 21 Dec, likely binding February or March |
| R20 hero (R20B-01) | total debt 40.79 trillion on 24 Nov | confirmed then, now 40.87 trillion (21 Dec). Debt subject to limit is about 200 billion lower |
| R6V-14 and Round 24 | ON RRP about 0.24 billion | confirmed in size, 0.262 on 22 Dec |
| R9B-32 | reverse repo 335 billion on 4 Nov | mislabelled. That is the foreign official pool. Domestic ON RRP was 0.225 billion |
| Round 24 card R24-11 | the New York Fed restarted bill buying on 11 Dec, about 10 billion over a month | partly confirmed. RMPs restarted at about 10 billion. Reinvestment bill buying never stopped |
| C-A surprise 1 and R3A-04 | Fed bills rose 370 billion in a year | confirmed in size. H.4.1 says plus 394 billion on the year, operation results say 372 billion bought in 2026 |
| L2-01, DCA-22 | GENIUS reserves are bills of 93 days or less, bill repo, deposits or cash | partly confirmed. The list also allows overnight reverse repo backed by notes and bonds, government money funds and tokenized forms |
| C-A Q1 | GENIUS "forces compliant issuers into 93-day bills" | partly contradicted, for the same reason |
| CURIOSITY.md Q3 | Congress "split" from January | confirmed (Democratic Congress, Republican President) |

## 2. What it means for the Desk

### 2.1 The scenarios

The Desk's 2028 odds are dollar extension (S1) 62, neutral layer (S2) 15, energy or compute standard (S3) 1, disorderly reset (S4) 22. This lane proposes no change to them. It proposes three conditional rules, so that a 2027 debt-limit episode can move the odds by a written amount instead of "roughly cancelling" (reader E's worry):
- C-R28-1. If any payment on a Treasury security is late by one day or more: S4 plus 10, S1 minus 10. Desk chance before 2029: 2%. Every past US debt-limit episode since 1960 ended before a missed payment on Treasury securities (memory, to verify against CRS).
- C-R28-2. If a bill maturing near a published X-date yields 50 basis points or more above the bills on both sides of it on any day: S4 plus 2 for as long as it lasts, reversed when a law passes. This is a fear signal, not a failure. 2023 had a 68 basis point 1-month over 3-month gap and S1 held.
- C-R28-3. If, after a deal, SOFR stays more than 10 basis points above IORB on ordinary days for 20 business days, and the Fed answers with bill purchases above the needs of the refill: S1 minus 2, S4 plus 2 ("S4-lite", the Fed as the buyer of last resort for bills). If the Fed answers with a short facility and the gap closes within a month: no change.
What the debt limit tests is mostly S1 against S4. It says little about S2 or S3.

### 2.2 Captive demand

The Desk's captive-demand claim (Db-01, Confirmed 75) says new rules and new rails force buyers into Treasuries. The 2026 numbers point one way: the biggest new captive buyer of bills was the Fed (about 394 billion dollars more bills in a year), then money funds. Stablecoins shrank by about 24 billion dollars. In 2027 the stablecoin law starts just as bill supply may shrink under special steps. That collision matters less than reader A feared, for two reasons found today. Stablecoins are small (Tether's bills are under 2% of all bills) and falling. And the law lets issuers use overnight reverse repo backed by any Treasury, so a bill shortage pushes them into repo, not into a scramble for bills. The collision that does matter is in repo: if issuers, money funds and the Fed's facility all lend in the same overnight market while the Treasury refills its account, repo rates are where the stress shows. That is why prediction P28A-3 looks at SOFR and not at stablecoin prices.

Reader A's Q3 asked how the Desk could tell routine reserve management from quiet financing of the deficit. A written rule, proposed here: the Desk calls Fed bill buying "reserve management" while RMPs stay below the growth of the Treasury account plus currency over the same months. It calls it "financing" if RMPs run above that for two quarters while SOFR sits at or below IORB, because then the Fed is buying more than the plumbing needs. 2026 passes as reserve management on a rough check (RMPs paused when the repo gap closed), but the Desk has not run the full ratio.

### 2.3 Stablecoins

For a young reader: a dollar stablecoin is a token that promises one US dollar, backed by safe assets. From 18 January 2027 US-licensed issuers must hold those assets in a short list of safe forms and redeem within two days. They may not pay interest. Tokens that do pay (tokenized money funds) are about 15 billion dollars, a small but growing share. The interest ban could work like the old US cap on bank interest (Regulation Q) that pushed dollar banking offshore in the 1960s, as reader A suggests. The OCC's decision not to presume a breach when a partner pays "rewards" keeps an onshore route open, which lowers the push offshore for now. The largest coin, USDT, is issued outside the US and is not a permitted US issuer. Its US-licensed coin USAT is tiny. So on 18 January most dollar stablecoin supply will still sit outside the new US rules, and the law's effect on bills will be small at first.

Confidence for this section: 70. What would show it matters: stablecoin supply turns up and passes its 2025 high (about 306 billion dollars in March 2026, DefiLlama) by mid 2027, or a large issuer's report shows bills rising while bill supply shrinks. What would show it does not: supply keeps falling and issuers' reports show more repo and deposits than bills.

## 3. Proposed cards

Card format as Round 24 (r24_data.json). Money figures are counted by hand, including figures written as words. Visible part means h, q and the first paragraph.

### R28-1
- h: H0
- s: confirmed
- c: 80
- q: When will the US hit its debt limit, and what happens then?
- a:
  1. "The US has a legal limit on how much it can borrow, set at about 41.1 trillion dollars by a law of July 2025. On 21 December 2026 the debt that counts toward it was about 438 billion dollars below the limit, according to the Treasury's daily statement."
  2. "That room is going fast. In November alone it shrank by about 340 billion dollars. At recent speed the limit is reached between early February and early March 2027. The Bipartisan Policy Center, a research group, says February or March. Round 20 said the turn of the year, which was too early."
  3. "When the limit is reached, the Treasury does not stop paying. It uses legal accounting steps called extraordinary measures and spends the cash in its account. These usually last months. The research group says about six to nine months, so the day when bills could go unpaid (the X-date) is likely in the second half of 2027. No official X-date exists yet. The Treasury had not written to Congress about it by 23 December."
  4. "From 3 January the Democratic Party leads both houses of Congress (Senate 56 to 44, House 260 to 175, as reported by PolitiFact) and President Trump leads the government. The outgoing Congress did not change the limit. Separately, government funding runs out on 19 March 2027. Betting markets give a shutdown in 2027 about 55% and a shutdown by 20 March about 31%. A shutdown is a spending fight, not a debt default."
  5. "The Desk's view: 75% that the special accounting steps start by 31 March 2027. Every past episode ended before a missed payment on US Treasury bonds. The Desk puts a missed payment before 2029 at about 2%."
- v:
  - g: "The world's main safe asset has a legal borrowing cap that binds again in early 2027. A fight about it is a test of the dollar system, but every earlier fight ended with a law in time."
  - b: "Short-term rates can jump for bills that mature near the X-date. Firms that hold cash in bills may want to watch maturity dates in the second half of 2027. Information, not instruction."
  - p: "The US will soon hit its borrowing limit again. It has months of tricks before any real danger, and Congress has always acted before."
- Money count: visible 2 (41.1 trillion dollars, 438 billion dollars). Whole card 3 (plus 340 billion dollars).

### R28-2
- h: H1
- s: confirmed
- c: 75
- q: Is the cash cushion gone, and what happens when the Treasury refills its account?
- a:
  1. "Yes, the cushion is almost gone. Money funds used to park spare cash at the Fed overnight. That pool held about 0.26 billion dollars on 22 December 2026, against more than 2 trillion dollars in June 2023."
  2. "Why it matters: after a debt-limit deal, the Treasury refills its account at the Fed, and that money comes out of the banking system. In 2023 the money-fund pool paid for most of the refill. In 2025 it could not. Bank reserves fell by about half a trillion dollars, and the overnight repo rate (SOFR) rose up to 16 basis points above the rate the Fed pays banks on reserves, on ordinary days in October and November 2025. In 2019 the same kind of refill came before a jump of more than 3 percentage points in one day."
  3. "The Fed answered in December 2025 by buying short-term Treasury bills to keep reserves 'ample'. It bought about 40 billion dollars a month at first, slowed, paused from August 2026, and restarted at about 10 billion dollars a month on 14 December 2026, as the New York Fed's schedule shows. It also keeps buying bills with money from its maturing mortgage bonds."
  4. "Today SOFR is 2 to 5 basis points above the Fed's reserve rate on ordinary days (4.17% against 4.15% on 22 December), with bigger jumps at month ends (13 on 30 November)."
  5. "A twist: while the limit binds, the Treasury spends its account down, which adds reserves. The refill mostly takes them back. So the danger is a refill that overshoots, or a Fed that stops buying while reserves look plentiful. The Desk puts 35% on a squeeze of more than 10 basis points on an ordinary day within four months after a deal."
- v:
  - g: "With no spare cushion, the Fed itself has become the shock absorber for US Treasury cash swings. That makes the Fed's balance sheet part of the debt-limit story."
  - b: "Loans priced off SOFR could cost a little more for some weeks after a deal. A squeeze would most likely be short if the Fed acts as it did in 2025. Information, not instruction."
  - p: "The spare cash that used to soften big Treasury moves is gone. After a debt deal, short-term borrowing rates may jump for a while, and the Fed will probably step in."
- Money count: visible 2 (0.26 billion dollars, 2 trillion dollars). Whole card 5 (plus half a trillion dollars, 40 billion dollars, 10 billion dollars).

### R28-3
- h: H1
- s: plausible
- c: 70
- q: Will the stablecoin law that starts on 18 January make stablecoins big buyers of US bills?
- a:
  1. "Not soon. Dollar stablecoins are shrinking: about 302 billion dollars at the end of 2025 and about 279 billion on 23 December 2026 (DefiLlama, a data site)."
  2. "The law (the GENIUS Act, signed 18 July 2025) takes effect on 18 January 2027, and the rule of the bank regulator (OCC) starts the same day. A US-licensed issuer must back each coin one to one with cash, bank deposits, Treasuries with 93 days or less left, overnight repo, government money funds, or tokens of these, and pay out within two business days. It may also lend cash overnight against longer Treasuries. So the law does not push every dollar into bills."
  3. "The biggest issuer, Tether, said it held 132.4 billion dollars of US Treasury bills directly and indirectly on 30 September. That is under 2% of all bills. Tether's main coin is issued outside the US. Its US-licensed coin is still small."
  4. "Issuers may not pay holders interest. The regulator chose not to presume a breach when a partner, such as an exchange, pays 'rewards'. A Senate bill that would have settled this failed a vote in September, as reported. Tokens that do pay interest, tokenized money funds, hold about 15.3 billion dollars, about 5% of stablecoin supply."
  5. "The Desk's view: 70% that Tether's year-end report shows fewer bills than in September, because its supply fell. 7% that USDT or USDC trades below 99.5 cents on a daily price in 2027."
- v:
  - g: "The new rails are not yet a big buyer of US debt. The Fed and money funds are. A rule that bans interest may push some dollar tokens toward reward schemes or offshore, as interest caps did to banks in the 1960s."
  - b: "From 18 January, US-licensed coins must keep short, safe reserves and redeem within two days. Coins issued abroad are not covered until a ban on offers in the US starts on 18 July 2028. Information, not instruction."
  - p: "The US stablecoin law starts next month. Stablecoins are shrinking for now, and they still buy only a small part of US government bills."
- Money count: visible 2 (302 billion dollars, 279 billion). Whole card 4 (plus 132.4 billion dollars, 15.3 billion dollars).

## 4. Proposed predictions

Register before 18 January 2027. Each has a resolution rule from Treasury, Fed, New York Fed or issuer data.

**P28A-1. Extraordinary measures start by 31 March 2027**
- Event: on or before 31 March 2027, the Treasury Secretary announces, by letter to Congress or press release, the start of extraordinary measures (for example a "debt issuance suspension period" for the Civil Service fund or a suspension of G Fund investments) with a start date on or before 31 March 2027.
- Resolution: home.treasury.gov press releases. Backup footprint: Daily Treasury Statement table IIIC shows debt subject to limit within 5 billion dollars of the statutory limit on three business days in a row by 31 March. YES if either. NO if the limit is raised or suspended first and no measures start by that date.
- Base rate: every time a fixed limit came back since 2011 (2011, 2013, 2015, 2017, 2019, 2021, 2023, 2025), Treasury used extraordinary measures (memory, to verify against CRS). At last winter's pace the room runs out in early March. At the late-2026 pace, early February.
- Market: Kalshi's debt-limit market was blocked. A search summary says traders saw an increase before July as unlikely (undated).
- Desk probability: 75%. The 25% covers an early law (a Democratic Congress and a President who both say they want the limit raised) and a slower pace if tariff refunds end.

**P28A-2. A debt-limit kink in the bill curve in 2027**
- Event: on any business day from 4 January to 31 December 2027, Treasury's daily par yield curve shows either the 1 Mo, 1.5 Month or 2 Mo yield at least 20 basis points above the 3 Mo yield, or the 3 Mo or 4 Mo yield at least 20 basis points above the 6 Mo yield.
- Resolution: Treasury "Daily Treasury Par Yield Curve Rates" (home.treasury.gov). Any cause counts, so a fast change in expected Fed cuts would also count. The Desk will note the cause.
- Base rate: the 1-month minus 3-month gap reached 20 basis points or more in 3 of 7 debt-limit years since 2011 (2013 at 22, 2017 at 27, 2023 at 68, FRED DGS1MO and DGS3MO). It also reached it in years of expected rate cuts (2020 at 34, 2024 at 31). Today the gap is minus 11 (1 month 4.34%, 3 months 4.45%), because markets expect rises.
- Market: none found.
- Desk probability: 35%. The X-date is probably late 2027, and a deal may come before bills near it are priced for fear.

**P28A-3. A repo squeeze after the refill**
- Event: a law that raises or suspends the debt limit is signed between 1 January and 31 December 2027, and within 120 calendar days after signing, SOFR minus IORB is more than 10 basis points on at least one business day that is not the last or the first business day of a month.
- Resolution: SOFR from the New York Fed (markets.newyorkfed.org), IORB from the Federal Reserve Board (FRED IORB). NO if no law is signed in 2027, or if no such day comes within 120 days. Final check by 30 April 2028.
- Base rate: in 2 of the last 4 refills (2019 and 2025) the gap passed 10 on an ordinary day within about four months. Not in 2021 or 2023, when money funds had trillions in the reverse repo pool. That pool is now near zero. Today the ordinary-day gap is 2 to 5.
- Market: none found.
- Desk probability: 35% (about 80% that a law passes in 2027, times about 45% for a squeeze given a law, lower than the base rate because the Fed is now buying bills and showed in 2025 how fast it reacts).

**P28A-4. The Fed's reserve management purchases in 2027**
- Event: the RMP amounts in the New York Fed's monthly purchase schedules whose periods start between 1 January and 31 December 2027 add up to more than 120 billion dollars. The schedule of 14 December 2026 to 14 January 2027 does not count. Reinvestment purchases do not count.
- Resolution: the New York Fed's Treasury Securities Operational Details page (the "reserve management purchases" amount in each schedule).
- Base rate: schedules that started in 2026 total about 185 billion dollars (40, 40, 40, 25, 10, 10, 10, then four with none, then 10). The current pace, 10 a month, gives 120 in a year.
- Market: none found.
- Desk probability: 45%. While the limit binds, the falling Treasury account adds reserves, which argues for a pause. After a deal, the refill argues for larger purchases. Which side wins depends on the timing of the deal.

**P28A-5. A large stablecoin breaks its peg for a day**
- Event: on any day from 18 January to 31 December 2027, the CoinGecko daily price (UTC) of USDT or USDC is below 0.995 dollars.
- Resolution: CoinGecko daily price history for tether and usd-coin. The issuer's own redemption data, if published, is noted beside it.
- Base rate: USDC fell far below a dollar in March 2023 (a reserve bank failed) and USDT fell below in May 2022 (memory, to verify). None in the last 90 days: the lowest daily prices were 0.99819 (USDT) and 0.99902 (USDC), both on 30 October 2026. So about 2 of the last 5 years had such a day, before the new rules.
- Market: none found for 2027.
- Desk probability: 7%.

**P28A-6. Tether's year-end bills fall**
- Event: Tether's attestation release for reserves as of 31 December 2026 reports direct and indirect holdings of US Treasury bills below 132.4 billion dollars.
- Resolution: Tether's Q4 2026 attestation release and the BDO report on tether.io (expected late January or February 2027). If the release gives only a direct figure, compare it with the 30 September direct figure of 122.84 billion from the BDO report.
- Base rate: USDT supply fell from 183.5 billion dollars of tokens on 30 September to about 169.7 billion on 23 December (DefiLlama), about 7.5% less. Bills were about 69% of assets in September.
- Market: none.
- Desk probability: 70%. Tether could keep bills steady by selling other assets or cutting repo, so this is not certain.

## 5. Prices

```csv
id,instrument,value,unit,venue,contract,session,kind,observed_at_utc,as_of,source_url,source_date,quoted_by,round,confirms,status,note
P28-001,US statutory debt limit,41103996,USD million,Treasury Daily Treasury Statement table IIIC,statutory limit line,DTS for 21 Dec 2026,level,2026-12-21,2026-12-21,https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit,2026-12-22,,28,,confirmed,Same as CRS 41.1T used in Round 20. Unchanged on every December statement
P28-002,US debt subject to limit,40666251,USD million,Treasury Daily Treasury Statement table IIIC,held by public plus intragovernmental minus debt not subject to limit,DTS for 21 Dec 2026,level,2026-12-21,2026-12-21,https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit,2026-12-22,,28,,single,Desk sum of table lines 33078249 plus 7788563 minus 474 minus 196496 minus 3591
P28-003,Room under the debt limit,437.7,USD billion,Treasury Daily Treasury Statement table IIIC,limit minus debt subject to limit,DTS for 21 Dec 2026,level,2026-12-21,2026-12-21,https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit,2026-12-22,,28,,single,Desk arithmetic
P28-004,Room under the debt limit,448.5,USD billion,Treasury Daily Treasury Statement table IIIC,limit minus debt subject to limit,DTS for 18 Dec 2026,level,2026-12-18,2026-12-18,https://cbnc.com/national-debt-40-86-trillion-448-billion-ceiling-congress-2-of-12-spending-bills/,2026-12-22,CBNC Business News,28,,confirmed,Desk arithmetic from DTS gives 448.47. The press report says 448.5
P28-005,Room under the debt limit,797.7,USD billion,Treasury Daily Treasury Statement table IIIC,limit minus debt subject to limit,DTS for 2 Nov 2026,level,2026-11-02,2026-11-02,https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit,2026-12-23,,28,,single,Desk arithmetic
P28-006,Room under the debt limit,457.3,USD billion,Treasury Daily Treasury Statement table IIIC,limit minus debt subject to limit,DTS for 1 Dec 2026,level,2026-12-01,2026-12-01,https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit,2026-12-23,,28,,single,Room fell about 340 billion in November
P28-007,Remaining borrowing authority (BPC number),764,USD billion,Bipartisan Policy Center issue brief,not stated,not stated,claim,,2026-11,https://bipartisanpolicy.org/issue-brief/the-debt-limit-returns-in-2027-what-to-expect/,2026-11-18,Bipartisan Policy Center,28,,claim-unverified,As-of date not stated. Fits the DTS path between 2 Nov (797.7) and 1 Dec (457.3)
P28-008,Total public debt outstanding,40866.8,USD billion,Treasury Debt to the Penny,total public debt,daily,level,2026-12-21,2026-12-21,https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny,2026-12-22,,28,,single,Was 40793.3 on 24 Nov (Round 20)
P28-009,Treasury General Account closing balance,916.2,USD billion,Treasury Daily Treasury Statement,TGA closing balance,DTS for 21 Dec 2026,level,2026-12-21,2026-12-21,https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance,2026-12-22,,28,,single,
P28-010,Treasury General Account closing balance,901.7,USD billion,Treasury Daily Treasury Statement,TGA closing balance,DTS for 18 Dec 2026,level,2026-12-18,2026-12-18,https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance,2026-12-21,CBNC Business News says 902,28,,confirmed,Press report matches
P28-011,Treasury General Account,924.4,USD billion,Federal Reserve H.4.1,Wednesday level,Wednesday 16 Dec 2026,level,2026-12-16,2026-12-16,https://www.federalreserve.gov/releases/h41/current/,2026-12-17,,28,P28-009,single,Week average 849.7
P28-012,Treasury cash balance assumption end December 2026,850,USD billion,Treasury quarterly refunding statement,assumption,not applicable,claim,,2026-12-31,https://home.treasury.gov/news/press-releases/sb0678,2026-11-04,US Treasury,28,,single,Official assumption. TBAC report adds about 1 trillion for end March 2027
P28-013,Treasury cash balance peak estimate,1025,USD billion,Treasury quarterly refunding statement,estimate plus or minus 50,late November and late January,claim,,2027-01,https://home.treasury.gov/news/press-releases/sb0678,2026-11-04,US Treasury,28,,single,
P28-014,Fed overnight reverse repo (domestic ON RRP),0.262,USD billion,Federal Reserve Bank of New York via FRED RRPONTSYD,ON RRP total accepted,daily operation 22 Dec 2026,level,2026-12-22,2026-12-22,https://fred.stlouisfed.org/series/RRPONTSYD,2026-12-23,,28,,confirmed,Same size as R6V-14 (0.24 on 21 Oct). 2026 high 26.9 on 30 Jun
P28-015,Fed reverse repo with foreign official accounts,330.7,USD billion,Federal Reserve H.4.1,week average,week ended 16 Dec 2026,level,2026-12-16,2026-12-16,https://www.federalreserve.gov/releases/h41/current/,2026-12-17,,28,,single,This is the pool R9B-32 called reverse repo. Not the money-fund facility
P28-016,Bank reserve balances at the Fed,2919.5,USD billion,Federal Reserve H.4.1,Wednesday level,Wednesday 16 Dec 2026,level,2026-12-16,2026-12-16,https://www.federalreserve.gov/releases/h41/current/,2026-12-17,,28,,single,Week average 2995.7
P28-017,Fed Treasury bills held outright,598.9,USD billion,Federal Reserve H.4.1,Wednesday level,Wednesday 16 Dec 2026,level,2026-12-16,2026-12-16,https://www.federalreserve.gov/releases/h41/current/,2026-12-17,,28,,single,Up 394.4 on the year (week average). 195.5 on 3 Dec 2025 (FRED WSHOBL)
P28-018,Fed gross Treasury bill purchases in 2026,372.3,USD billion,New York Fed operation results,sum of outright bill purchases 2 Jan to 21 Dec 2026,operation results,level,2026-12-21,2026-12-21,https://markets.newyorkfed.org/api/tsy/all/results/summary/search.json,2026-12-23,,28,,single,Desk sum. RMPs plus reinvestment. Matches the size of R3A-04 (370)
P28-019,Fed reserve management purchases planned,10,USD billion,New York Fed,schedule 14 Dec 2026 to 14 Jan 2027,monthly schedule,claim,,2026-12-14,https://www.newyorkfed.org/markets/domestic-market-operations/monetary-policy-implementation/treasury-securities/treasury-securities-operational-details,2026-12-11,New York Fed Desk,28,,single,No RMPs 14 Aug to 11 Dec 2026. About 40 a month from 12 Dec 2025 to 13 Apr 2026
P28-020,Fed reinvestment bill purchases planned,12.4,USD billion,New York Fed,schedule 14 Dec 2026 to 14 Jan 2027,monthly schedule,claim,,2026-12-14,https://www.newyorkfed.org/markets/domestic-market-operations/monetary-policy-implementation/treasury-securities/treasury-securities-operational-details,2026-12-11,New York Fed Desk,28,,single,Mortgage principal reinvested into bills
P28-021,SOFR,4.17,percent,Federal Reserve Bank of New York,overnight secured rate,published 23 Dec for 22 Dec 2026,fix,2026-12-23T13:00Z,2026-12-22,https://markets.newyorkfed.org/api/rates/secured/sofr/last/20.json,2026-12-23,,28,,confirmed,FRED SOFR gives the same. Volume 3255 billion. 1st percentile 4.12 and 99th 4.25
P28-022,Interest on reserve balances (IORB),4.15,percent,Federal Reserve Board,administered rate,effective 10 Dec 2026,fix,2026-12-10,2026-12-22,https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm,2026-12-09,,28,,confirmed,FRED IORB gives the same
P28-023,Effective federal funds rate,4.14,percent,Federal Reserve Bank of New York,EFFR,published 23 Dec for 22 Dec 2026,fix,2026-12-23T13:00Z,2026-12-22,https://markets.newyorkfed.org/api/rates/unsecured/effr/last/5.json,2026-12-23,,28,,single,Target range 4.00 to 4.25
P28-024,ON RRP offering rate,4.00,percent,Federal Reserve FOMC directive,administered rate,effective 10 Dec 2026,fix,2026-12-10,2026-12-22,https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm,2026-12-09,,28,,confirmed,FRED RRPONTSYAWARD gives the same. Per counterparty limit 160 billion a day
P28-025,Standing repo facility rate,4.25,percent,Federal Reserve FOMC directive,administered rate,effective 10 Dec 2026,fix,2026-12-10,2026-12-22,https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm,2026-12-09,,28,,single,Use on 22 Dec was 0.002 billion (FRED RPONTSYD)
P28-026,SOFR minus IORB,13,basis points,New York Fed and Fed Board,spread,30 Nov 2026 month end,fix,2026-12-01,2026-11-30,https://fred.stlouisfed.org/series/SOFR,2026-12-23,,28,,single,SOFR 4.03 against IORB 3.90. Highest gap since September 2026
P28-027,SOFR minus IORB,16,basis points,New York Fed and Fed Board,spread,28 Oct 2025 (not a month edge),fix,2025-10-29,2025-10-28,https://fred.stlouisfed.org/series/SOFR,2026-12-23,,28,,single,Precedent after the 2025 refill. 32 at the 31 Oct 2025 month end
P28-028,SOFR,5.25,percent,Federal Reserve Bank of New York via FRED,overnight secured rate,17 Sep 2019,fix,2019-09-18,2019-09-17,https://fred.stlouisfed.org/series/SOFR,2026-12-23,,28,,single,IOER was 2.10 that day (FRED IOER)
P28-029,Treasury par yield 1 month,4.34,percent,US Treasury daily par yield curve,1 Mo,end of day 22 Dec 2026,close,2026-12-22,2026-12-22,https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value=2026,2026-12-23,,28,,single,
P28-030,Treasury par yield 3 months,4.45,percent,US Treasury daily par yield curve,3 Mo,end of day 22 Dec 2026,close,2026-12-22,2026-12-22,https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value=2026,2026-12-23,,28,,single,1 Mo minus 3 Mo is minus 11 basis points
P28-031,Treasury par yield 6 months,4.65,percent,US Treasury daily par yield curve,6 Mo,end of day 22 Dec 2026,close,2026-12-22,2026-12-22,https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value=2026,2026-12-23,,28,,single,
P28-032,Treasury par yield 10 years,5.02,percent,US Treasury daily par yield curve,10 Yr,end of day 22 Dec 2026,close,2026-12-22,2026-12-22,https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value=2026,2026-12-23,,28,,single,
P28-033,Treasury 1 month minus 3 month par yield,68,basis points,US Treasury via FRED DGS1MO and DGS3MO,spread,26 May 2023,close,2023-05-26,2023-05-26,https://fred.stlouisfed.org/series/DGS1MO,2026-12-23,,28,,single,1 month 6.02 against 3 months 5.34 before the June 2023 deal
P28-034,Marketable Treasury bills outstanding,7608.6,USD billion,Treasury Monthly Statement of the Public Debt table 1,bills total,month end,level,2026-11-30,2026-11-30,https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/debt/mspd/mspd_table_1,2026-12-23,,28,,single,Up 885 billion in a year
P28-035,Bill share of marketable debt held by the public,23.4,percent,Treasury Monthly Statement of the Public Debt table 1,bills over marketable,month end,level,2026-11-30,2026-11-30,https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/debt/mspd/mspd_table_1,2026-12-23,,28,,single,Desk arithmetic. 22.3 on 30 Nov 2025
P28-036,Dollar stablecoin supply (all),278.5,USD billion,DefiLlama stablecoins,peggedUSD total circulating,daily snapshot,level,2026-12-23,2026-12-23,https://stablecoins.llama.fi/stablecoincharts/all,2026-12-23,,28,,single,302.4 on 31 Dec 2025 and 305.7 on 31 Mar 2026
P28-037,USDT supply,169.7,USD billion,DefiLlama stablecoins,USDT circulating,daily snapshot,level,2026-12-23,2026-12-23,https://stablecoins.llama.fi/stablecoincharts/all?stablecoin=1,2026-12-23,,28,P28-041,single,187.1 on 31 Dec 2025
P28-038,USDC supply,69.0,USD billion,DefiLlama stablecoins,USDC circulating,daily snapshot,level,2026-12-23,2026-12-23,https://stablecoins.llama.fi/stablecoincharts/all?stablecoin=2,2026-12-23,,28,,single,76.0 on 31 Dec 2025. Circle page showed no amounts on 23 Dec
P28-039,USDT price,0.99897,USD,CoinGecko aggregate,tether,daily,close,2026-12-23,2026-12-23,https://api.coingecko.com/api/v3/coins/tether/market_chart?vs_currency=usd&days=90&interval=daily,2026-12-23,,28,,single,Aggregate of exchanges. DefiLlama shows 0.99886
P28-040,USDT lowest daily price in 90 days,0.99819,USD,CoinGecko aggregate,tether,daily,close,2026-10-30,2026-10-30,https://api.coingecko.com/api/v3/coins/tether/market_chart?vs_currency=usd&days=90&interval=daily,2026-12-23,,28,,single,USDC low the same day 0.99902
P28-041,Tether tokens issued,183.47,USD billion,Tether Q3 2026 attestation (BDO),liability for digital tokens issued,as of 30 Sep 2026,assessment,2026-09-30,2026-09-30,https://tether.io/news/tether-generates-1-5-billion-in-q3-net-operating-profit-as-reserve-buffer-doubles-to-almost-8-billion/,2026-10-30,Tether,28,,single,Total assets 191.45. Excess reserves 7.95
P28-042,Tether US Treasury bills direct and indirect,132.4,USD billion,Tether Q3 2026 attestation (BDO),bills held directly and through repo or funds,as of 30 Sep 2026,assessment,2026-09-30,2026-09-30,https://tether.io/news/tether-generates-1-5-billion-in-q3-net-operating-profit-as-reserve-buffer-doubles-to-almost-8-billion/,2026-10-30,Tether,28,,single,Secondary report gives 122.84 held directly. BDO report itself not opened
P28-043,Tokenized US Treasury funds,15.31,USD billion,rwa.xyz,distributed value,dashboard,level,2026-12-23,2026-12-23,https://app.rwa.xyz/treasuries,2026-12-23,,28,,single,Up 8.74% in 30 days. Page shows no as-of date beside the total
P28-044,Kalshi government shutdown in 2027,0.57,probability YES,Kalshi,KXGOVTSHUTLENGTH-27JAN01,24h,intraday,2026-12-23T16:36:00Z,2026-12-23,https://api.elections.kalshi.com/trade-api/v2/markets/KXGOVTSHUTLENGTH-27JAN01,2026-12-23,market,28,,single,Bid 0.55 ask 0.57 last 0.57. Open interest about 11600 contracts
P28-045,Polymarket government shutdown by 31 Dec 2027,0.535,probability YES,Polymarket,government-shutdown-by (Dec 31 2027),24h,intraday,2026-12-23T17:00:00Z,2026-12-23,https://polymarket.com/event/government-shutdown-by,2026-12-23,market,28,P28-044,confirmed,Bid 0.53 ask 0.54. Agrees with Kalshi within 4 points
P28-046,Polymarket government shutdown by 20 Mar 2027,0.315,probability YES,Polymarket,government-shutdown-by (March 20 2027),24h,intraday,2026-12-23T17:00:00Z,2026-12-23,https://polymarket.com/event/government-shutdown-by,2026-12-23,market,28,,single,Bid 0.29 ask 0.34. Funding runs to 19 March 2027
P28-047,Kalshi debt limit increased before 1 Jan 2027,0.04,probability YES,Kalshi,KXDEBTLIMITINCREASE (Before Jan 1 2027),not known,claim,,2026-12,https://kalshi.com/markets/kxdebtlimitincrease,2026-12-23,web search summary,28,,claim-unverified,Page and API blocked (HTTP 429). Snapshot undated. Not for scoring
```

## 6. Ledger

| id | claim | tier | status | source URL | source date | as-of date | falsifier |
|---|---|---|---|---|---|---|---|
| R28A-1 | The statutory debt limit is 41,103,996 million dollars | I0 | confirmed | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit | 2026-12-22 | 2026-12-21 | A DTS for a later day shows another limit before any law changes it |
| R28A-2 | Debt subject to limit was 40,666,251 million dollars on 21 Dec 2026, leaving about 438 billion of room | I0 | confirmed | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit | 2026-12-22 | 2026-12-21 | Treasury revises table IIIC for that day |
| R28A-3 | Room was 448.5 billion on 18 Dec 2026 | I0 | confirmed | https://cbnc.com/national-debt-40-86-trillion-448-billion-ceiling-congress-2-of-12-spending-bills/ | 2026-12-22 | 2026-12-18 | DTS arithmetic gives another figure |
| R28A-4 | The room shrank by about 340 billion dollars in November 2026 (797.7 on 2 Nov to 457.3 on 1 Dec) | I0 | confirmed | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit | 2026-12-23 | 2026-12-01 | Table IIIC values differ |
| R28A-5 | Round 20's "could bind around the turn of the year" was too early | I0 | contradicted | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit | 2026-12-23 | 2026-12-21 | Debt subject to limit reaches the limit by 5 Jan 2027 |
| R28A-6 | At last winter's pace the limit is reached in early March 2027, at the Jul to Nov 2026 pace in early February | I2 | single | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit | 2026-12-23 | 2026-12-21 | DTS shows the limit reached before 25 Jan or after 31 Mar 2027 without a law |
| R28A-7 | BPC: the limit will most likely be reached in February or March 2027, and cash plus extraordinary measures last roughly six to nine months after | I0 | single | https://bipartisanpolicy.org/issue-brief/the-debt-limit-returns-in-2027-what-to-expect/ | 2026-11-18 | 2026-11 | A later BPC update gives another window |
| R28A-8 | No Treasury letter to Congress on extraordinary measures was found for 2026 | I0 | not found | https://home.treasury.gov/news/press-releases/jy2798 | 2025-01-17 | 2026-12-23 | A 2026 Treasury letter on the debt limit is found |
| R28A-9 | No Treasury or CBO X-date for 2027 has been published | I0 | not found | https://www.crfb.org/blogs/upcoming-congressional-fiscal-policy-deadlines | 2026-12-21 | 2026-12-21 | A Treasury or CBO X-date estimate dated before 23 Dec 2026 is found |
| R28A-10 | The 120th Congress has Democratic majorities, Senate 56 to 44 and House 260 to 175 | I1 | single | https://politifact.com/article/2026/dec/17/120th-congress-2027-preview-democrats-midterms/ | 2026-12-17 | 2026-12-17 | Clerk of the House or Senate records show other counts on 3 Jan 2027 |
| R28A-11 | The lame-duck Congress adjourned without changing the debt limit | I1 | confirmed | https://cbnc.com/national-debt-40-86-trillion-448-billion-ceiling-congress-2-of-12-spending-bills/ | 2026-12-22 | 2026-12-21 | A law changing the limit dated December 2026 is found |
| R28A-12 | Government funding runs to 19 March 2027 under a stopgap signed 12 Dec 2026 | I1 | single | https://www.iedconline.org/news/2026/12/22/federal-policy-updates/congress-passes-fy2027-continuing-resolution-extends-government-funding-through-march-19/ | 2026-12-22 | 2026-12-12 | congress.gov shows another end date |
| R28A-13 | Treasury cash account (TGA) was 916.2 billion dollars on 21 Dec 2026 | I0 | confirmed | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance | 2026-12-22 | 2026-12-21 | DTS revision |
| R28A-14 | Treasury assumes about 850 billion at end Dec 2026 and a peak of 1.025 trillion plus or minus 50 billion in late January | I0 | confirmed | https://home.treasury.gov/news/press-releases/sb0678 | 2026-11-04 | 2026-11-04 | February refunding states other figures for the same dates |
| R28A-15 | Domestic ON RRP was 0.262 billion dollars on 22 Dec 2026 | I0 | confirmed | https://fred.stlouisfed.org/series/RRPONTSYD | 2026-12-23 | 2026-12-22 | New York Fed operation results differ |
| R28A-16 | R9B-32's "reverse repo 335 billion on 4 Nov 2026" is the foreign official pool (338.2 billion), not ON RRP (0.225 billion) | I0 | confirmed | https://fred.stlouisfed.org/series/WREPOFOR | 2026-12-23 | 2026-11-04 | H.4.1 shows ON RRP near 335 billion that week |
| R28A-17 | Bank reserves were 2,919.5 billion dollars (Wednesday) and 2,995.7 billion (week average) to 16 Dec 2026 | I0 | confirmed | https://www.federalreserve.gov/releases/h41/current/ | 2026-12-17 | 2026-12-16 | H.4.1 revision |
| R28A-18 | Fed bills held outright were 598.9 billion on 16 Dec 2026, up 394.4 billion on the year | I0 | confirmed | https://www.federalreserve.gov/releases/h41/current/ | 2026-12-17 | 2026-12-16 | H.4.1 revision |
| R28A-19 | RMPs: about 40 billion a month from 12 Dec 2025 to 13 Apr 2026, 25 to 13 May, 10 a month to 13 Aug, none from 14 Aug to 11 Dec, about 10 from 14 Dec 2026 to 14 Jan 2027 | I0 | confirmed | https://www.newyorkfed.org/markets/domestic-market-operations/monetary-policy-implementation/treasury-securities/treasury-securities-operational-details | 2026-12-23 | 2026-12-14 | The schedule page shows other amounts |
| R28A-20 | Round 24's "restarted bill buying on 11 Dec" is right for RMPs, but reinvestment bill buying never stopped | I0 | partly confirmed | https://markets.newyorkfed.org/api/tsy/all/results/summary/search.json | 2026-12-23 | 2026-12-21 | Operation results show no bill purchases from mid Aug to 11 Dec 2026 |
| R28A-21 | The Fed bought 372.3 billion dollars of bills in 2026 to 21 Dec (RMPs plus reinvestment) | I0 | single | https://markets.newyorkfed.org/api/tsy/all/results/summary/search.json | 2026-12-23 | 2026-12-21 | A recount of operation results differs by more than 2 billion |
| R28A-22 | FOMC directive of 9 Dec 2026: range 4 to 4.25, standing repo 4.25, ON RRP 4.0, bill purchases "when appropriate" to keep reserves ample, mortgage principal reinvested into bills | I0 | confirmed | https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm | 2026-12-09 | 2026-12-10 | The implementation note says otherwise |
| R28A-23 | SOFR 4.17 against IORB 4.15 on 22 Dec 2026. Ordinary-day gap in December after the rise is minus 2 to plus 5 basis points | I0 | confirmed | https://markets.newyorkfed.org/api/rates/secured/sofr/last/20.json | 2026-12-23 | 2026-12-22 | New York Fed revises SOFR |
| R28A-24 | SOFR was 13 basis points above IORB at the 30 Nov 2026 month end | I0 | confirmed | https://fred.stlouisfed.org/series/SOFR | 2026-12-23 | 2026-11-30 | Revision |
| R28A-25 | After the 2025 refill SOFR passed IORB by 10 or more on 16 ordinary days (15 Sep to 29 Dec 2025), high 16 on 28 Oct, and reserves fell about 500 billion (23 Jul to 5 Nov 2025) | I0 | confirmed | https://fred.stlouisfed.org/series/SOFR | 2026-12-23 | 2025-12-29 | FRED values differ |
| R28A-26 | In 2023 the ON RRP pool fell about 508 billion while the TGA rose about 495 billion, and reserves barely moved | I0 | confirmed | https://fred.stlouisfed.org/series/RRPONTSYD | 2026-12-23 | 2023-08-31 | FRED values differ |
| R28A-27 | SOFR was 5.25 against IOER 2.10 on 17 Sep 2019 | I0 | confirmed | https://fred.stlouisfed.org/series/SOFR | 2026-12-23 | 2019-09-17 | FRED values differ |
| R28A-28 | The refill after a deal mostly takes back reserves added while the TGA ran down, so the squeeze risk depends on overshoot and on the Fed's purchase timing | I2 | single | https://fred.stlouisfed.org/series/WTREGEN | 2026-12-23 | 2026-12-23 | A 2027 episode where reserves after the refill end well below their level before the limit bound, with no TGA overshoot |
| R28A-29 | GENIUS takes effect on 18 Jan 2027 (the earlier of 18 months after 18 Jul 2025, or 120 days after final rules, which the 21 Oct 2026 OCC rule puts at 18 Feb 2027) | I0 | confirmed | https://www.govinfo.gov/content/pkg/PLAW-119publ27/html/PLAW-119publ27.htm | 2025-07-18 | 2026-12-23 | A final federal GENIUS rule issued before 20 Sep 2026 is found |
| R28A-30 | The OCC final rule is effective 18 Jan 2027 | I0 | confirmed | https://www.occ.gov/news-issuances/bulletins/2026/bulletin-2026-50.html | 2026-10-21 | 2026-10-21 | OCC changes the date |
| R28A-31 | GENIUS reserves include overnight reverse repo collateralized by Treasury notes, bills or bonds, so L2-01 and DCA-22 are incomplete | I0 | confirmed | https://www.govinfo.gov/content/pkg/PLAW-119publ27/html/PLAW-119publ27.htm | 2025-07-18 | 2025-07-18 | A rule bars note or bond collateral in reserve repo |
| R28A-32 | The OCC final rule keeps a 5% on-demand deposit floor and a 40% single counterparty cap, drops the 30% weekly liquidity minimum, and does not keep the presumption on affiliate or third-party yield | I1 | single | https://www.mayerbrown.com/en/insights/publications/2026/11/occ-finalizes-genius-act-rulemaking | 2026-11 | 2026-10-21 | The Federal Register text of 12 CFR 15 says otherwise |
| R28A-33 | The GENIUS interest ban applies to issuers, "solely in connection with the holding, use, or retention" | I0 | confirmed | https://www.govinfo.gov/content/pkg/PLAW-119publ27/html/PLAW-119publ27.htm | 2025-07-18 | 2025-07-18 | Text differs |
| R28A-34 | The Senate CLARITY bill failed cloture 49 to 50 on 15 Sep 2026 and lapses on 3 Jan 2027 | I1 | single | https://www.forbes.com/sites/digital-assets/2026/11/11/the-clarity-act-is-effectively-tabled-until-january-after-a-49-50-senate-defeat-and-a-democratic-midterm-sweep/ | 2026-11-11 | 2026-11-11 | Senate roll call shows another result |
| R28A-35 | Non-permitted stablecoins may not be offered in the US by service providers from 18 Jul 2028 | I0 | confirmed | https://www.govinfo.gov/content/pkg/PLAW-119publ27/html/PLAW-119publ27.htm | 2025-07-18 | 2025-07-18 | Text differs |
| R28A-36 | Dollar stablecoin supply was 278.5 billion on 23 Dec 2026, against 302.4 billion on 31 Dec 2025 | I0 | single | https://stablecoins.llama.fi/stablecoincharts/all | 2026-12-23 | 2026-12-23 | Another tracker shows supply rising in 2026 |
| R28A-37 | USDT supply was 169.7 billion and USDC 69.0 billion on 23 Dec 2026 | I0 | single | https://stablecoins.llama.fi/stablecoins?includePrices=true | 2026-12-23 | 2026-12-23 | Issuer reports differ by more than 2% |
| R28A-38 | Tether reported 132.4 billion of US Treasury bills, directly and indirectly, and 183.47 billion of tokens on 30 Sep 2026 | I0 | single | https://tether.io/news/tether-generates-1-5-billion-in-q3-net-operating-profit-as-reserve-buffer-doubles-to-almost-8-billion/ | 2026-10-30 | 2026-09-30 | The BDO report shows other figures |
| R28A-39 | Tether's bills are about 1.7% of bills outstanding | I2 | single | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/debt/mspd/mspd_table_1 | 2026-12-23 | 2026-11-30 | Arithmetic error |
| R28A-40 | Tokenized Treasury funds held 15.31 billion dollars, about 5.5% of stablecoin supply | I0 | single | https://app.rwa.xyz/treasuries | 2026-12-23 | 2026-12-23 | Another tracker differs by more than 20% |
| R28A-41 | USDT's lowest daily price in 90 days was 0.99819 on 30 Oct 2026 | I0 | single | https://api.coingecko.com/api/v3/coins/tether/market_chart?vs_currency=usd&days=90&interval=daily | 2026-12-23 | 2026-12-23 | Another price source shows a daily price below 0.995 |
| R28A-42 | Bills were 7,608.6 billion dollars and 23.4% of marketable debt held by the public on 30 Nov 2026, against 22.3% a year earlier | I0 | single | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/debt/mspd/mspd_table_1 | 2026-12-23 | 2026-11-30 | MSPD revision |
| R28A-43 | Treasury anticipates keeping coupon and FRN sizes "for the next several quarters". Next refunding announcement 3 Feb 2027 | I0 | confirmed | https://home.treasury.gov/news/press-releases/sb0678 | 2026-11-04 | 2026-11-04 | The February statement is on another date |
| R28A-44 | TBAC: coupon increases "will be warranted later in FY27", and it asks Congress to raise or suspend the limit | I0 | confirmed | https://home.treasury.gov/news/press-releases/sb0679 | 2026-11-04 | 2026-11-04 | Text differs |
| R28A-45 | The 1-month minus 3-month par yield gap reached 20 basis points or more in 3 of 7 debt-limit years since 2011 (2013, 2017, 2023) | I3 | single | https://fred.stlouisfed.org/series/DGS1MO | 2026-12-23 | 2026-12-23 | A recount with Treasury's own curve file differs |
| R28A-46 | Kalshi prices a 2027 shutdown at 0.55 bid, 0.57 ask | I0 | confirmed | https://api.elections.kalshi.com/trade-api/v2/markets/KXGOVTSHUTLENGTH-27JAN01 | 2026-12-23 | 2026-12-23 | Market data API shows other prices at that time |
| R28A-47 | Polymarket prices a shutdown by 20 Mar 2027 at about 0.315 and by 31 Dec 2027 at about 0.535 | I0 | single | https://polymarket.com/event/government-shutdown-by | 2026-12-23 | 2026-12-23 | Market data shows other prices at that time |
| R28A-48 | Kalshi prices a debt limit increase before 1 Jan 2027 at about 4% | I1 | claim-unverified | https://kalshi.com/markets/kxdebtlimitincrease | 2026-12-23 | not known | The Kalshi page, once opened, shows another price |

## 7. Blocked (PLAN 8.7)

| Address | What | Needed for | Tries | Status | What to ask the owner |
|---|---|---|---|---|---|
| https://kalshi.com/markets/kxdebtlimitincrease and https://api.elections.kalshi.com/trade-api/v2/events?series_ticker=KXDEBTLIMITINCREASE | The date buckets of "When will the debt limit be increased?" with yes prices, and the rule text | Market reading for P28A-1 and card R28-1 | Step 1: the fetch tool and the public API answered HTTP 429 "too many requests" six times over about 40 minutes (an earlier API call for the shutdown market worked). Step 2: no browser is installed in this cloud machine (Playwright missing). Step 3: no linked computer in this session | open | Open the Kalshi page in a browser, screenshot every date bucket with its yes price and the time shown, and paste the rules text. Also check whether Kalshi lists a "US defaults" or "X-date" market for 2027 |
| Kalshi "US defaults" market (kalshi.com/markets/kxdefault/us-defaults) | Price of a US default in 2027 | Market reading for conditional rule C-R28-1 | Same as above | open | Same visit, one screenshot |
| https://www.congress.gov/bill/119th-congress/senate-bill/1582/text | GENIUS Act text | Effective date and reserve list | Fetch tool answered 403. Closed by reading the same law on govinfo.gov (Public Law 119-27), a primary source | closed | Nothing |

The orchestrator should add the open rows to vault/blocked.jsonl (this lane edits no other file).

## 8. Not verified

- Circle's current USDC reserve mix (bills against repo and deposits). The transparency page showed no amounts on 23 December. The November attestation PDF was not opened.
- The BDO attestation PDF for Tether's 30 September reserves. The 122.84 billion direct bill figure is from a secondary report.
- The text of the OCC final rule in the Federal Register (12 CFR 15). Its terms here come from Mayer Brown's summary. The FDIC final rule of 10 December 2026 and the status of Treasury's state-regime rule come from one secondary source each.
- The stopgap law's number and votes (H.R. 1520, Public Law 119-163, 344 to 74 and 82 to 14) were not checked on congress.gov.
- Seat counts of the 120th Congress rest on PolitiFact. Other sites gave very different counts (for example 52 to 48 and 218 to 213), so the official count on 3 January should be checked.
- The CLARITY cloture vote (49 to 50 on 15 September 2026) was not checked on the Senate roll call record.
- The claim that every fixed debt limit since 2011 led to extraordinary measures, and that no Treasury security payment has been missed in a debt-limit episode since 1960, are from memory, to verify against CRS.
- The 2022 USDT and 2023 USDC depegs are from memory, to verify (prices and dates).
- USAT supply (about 0.19 billion dollars on 30 November) rests on one aggregator page.
- Size of extraordinary measures in dollars for 2027. No source gives it. Past episodes are not quoted here because the reader's memory figures were not checked.
- The "around February 11" date is one journalist's own projection, not an official estimate.
- No ICE, CME or Treasury CUSIP-level bill prices were pulled. The kink rule in P28A-2 uses Treasury's constant-maturity par curve, which can hide a kink in a single bill. A CUSIP-level check would use Treasury's FedInvest end-of-day prices.
- The rough check that 2026 Fed buying was "reserve management, not financing" (section 2.2) did not run the full ratio of RMPs to TGA plus currency growth.
