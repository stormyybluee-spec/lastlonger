# R26B: the fork ledger, new conditional rules and the Desk's scorecards

Lane R26B, Round 26 (the Desk self-audit). As-of date 2026-12-23. General education, not advice.
Inputs read: round26/FRAME_R26.md, round26/curiosity/CURIOSITY.md (Part 1 and question 2), round26/curiosity/C-E.md (Q3, Q8, Q10, Q12), round3/scen.json, DEBATE_R3 sections 1, 4 and 6, DEBATE_R5 sections 1, 4, 5 and 8, DEBATE_R20 sections 1 and 4, DEBATE_R24, DEBATE_R25, round1/debates/Db-us-strategy-reserves.md section 6.3, round1/lanes/L3-energy-money.md section 6, DEBATE_R4 section 5, site/ai/landscape/ls-12.md (fork points), round10 (DEBATE_R10 and the 14 hole files), engine/BASE_RATES.md, PLAN.md 4.7, every round*/prereg.json (127 items), round24/lanes/R24C-scores.md and round20/lanes/R20A-scores.md for outcomes.
Fresh reads today (about 17:00 UTC, 23 December 2026): Kalshi and Polymarket public APIs (Hormuz, Fed personnel, recession, Taiwan, Iran blockade), FRED (Fed custody for foreign official accounts, Fed bill holdings), Treasury Fiscal Data (debt subject to the limit, cash balance), Yahoo (MOVE index, dollar to yen).
Status: complete for this lane. No odds of my own. Every move below is arithmetic on rules the Desk wrote, plus three clearly marked imputed sizes where the Desk wrote a tripwire with no size.

## 0. The short version

1. **The Desk wrote 13 sized rules and about 60 unsized tripwires since Round 1.** Six sized rules had a window that passed (fully or in part) by 23 December. None broke. The one fork that clearly broke, Hormuz reopening odds falling below 30% for 2027, was written without a size.
2. **On its own written rules, zero movement is defensible.** Booking every passed window by conservation of expected evidence gives a move of 0.40 points from S4 to S1 in H0 (62.4/15/1/21.6). That rounds to the printed 62/15/1/22. In H1 the passes give 0.04 to 0.15 points toward S1.
3. **Booking the broken Hormuz fork changes the sign.** The Kalshi contract the Desk used in October (normal traffic before 2028) fell from 48 to 49 to a bid of 29 and an ask of 30. Polymarket's matching line is 28.5. At the Desk's usual size for a main H0 fork (2 points), the net move is 1.51 points from S1 to S4 (about 60.5/15/1/23.5). At 1 point it is 0.51, at 3 points 2.51. So the answer to "evidence cancels or a stuck Desk" is: the written rules cancel, but only because the one live break had no size and the new risks had no rules.
4. **The rules lean one way.** Five of the six sized H0 rules move S1 to S4 when they break and only one (Japan drawing FIMA) moves the other way. In quiet months consistent booking drifts S4 down by fractions of a point, and only a break can lift it. The Desk prints whole numbers, so fractions never show.
5. **Nine new two-legged rules for 2027 and 2028** (section 3) cover Hormuz, the debt limit, AI and data-centre lending, Fed bill buying, Taiwan, Fed independence in court, middle powers under US licence conditions, the 10 January 2027 China cliff and a first test for S3. Each rule has a break leg and a no-break leg sized so the expected move is zero, so the odds move on schedule whether or not anything happens.
6. **Scorecard.** All 58 scored predictions: Brier 0.124. Under 20%: 0.009 (14 items, all no). 20 to 39: 0.151 (6). 40 to 59: 0.253 (9, worse than a coin). 60 to 79: 0.227 (16). 80 and above: 0.019 (13, all yes). The near-certain group scores 0.014, which reproduces reader E. The 0.051 in CURIOSITY.md and FRAME_R26.md could not be reproduced. The uncertain group scores 0.220, and 0.246 if the two disputed rules from Round 20 go against the Desk. Against markets (16 items) the Desk leads 0.081 to 0.099, but without the one thin French market the market leads 0.051 to 0.054.
7. **Unseen mode has never been scored.** Round 10 holds exactly 20 inferred links (2 at I1, 14 at I2, none at I3, 4 at I4). About 12 have passed a named reveal date. Nobody checked them. One can be scored provisionally (I2, the yen carry trade has not unwound: the yen stayed above 161 per dollar after the Bank of Japan's 18 December rise). One more is consistent so far (I1, Japan's 2026 Treasury fall was official selling).
8. **What the Desk never predicts on.** No prediction tests S1 to S4, the debt limit, Taiwan, AI credit default, Hormuz reopening, gold or Bitcoin prices, the ringgit, recession, long yields, or anything after 2028. 99 of 127 predictions resolve within 90 days of being written.

## 1. Fork ledger

How to read the move column. A rule says "if X breaks, move m points from Sa to Sb". If the Desk gave X a probability p over a window, and the window passes without a break, conservation of expected evidence says the odds should move m × p / (1 - p) points the other way (from Sb to Sa). If X breaks, the move is the full m. A plus sign means toward S1, a minus sign toward the other scenario named. Windows still open are booked only for the part that has passed (p scaled by elapsed days). "Imputed" means the Desk wrote no size and this lane used the size the Desk gave its comparable forks, so the court can replace it.

### 1.1 Sized rules (written with a number of points)

| # | Set | Rule as written | Horizon | Window | p used | What happened (source) | Implied move |
|---|---|---|---|---|---|---|---|
| F1 | R3, 2026-10-22 | If China's Announcement 70 suspension lapses with no replacement on 10 Nov 2026, move 2 points S1 to S4 | H0 | to 10 Nov 2026 | 0.12 (R3C, court) | MOFCOM and GAC Announcement No. 58 of 2026, dated 9 Nov, extends the suspension to 10 Jan 2027. Scope "all six" rests on press write-ups, the MOFCOM text was never opened (https://www.prcwire.org/posts/2026-11-11-ministry-commerce-extends-rare-earth-export-pause/, R20A, VERIFY_R20 RF-14) | +0.27 (S4 to S1) |
| F2 | R4, kept R5 | C1a: OAT-Bund above 200bp for five closes without TPI, 2 points S1 to S4 | H0 | open to 2028. Registered window 26 Oct to 30 Nov (P5-64) | 0.09 (P5-64) | Peak about 174.6bp on 22 Oct, 139.1bp on 30 Nov, never 200bp (https://www.ideal-investisseur.fr/marches/macro/spread-oat-bund.html, R24C-6) | +0.20 |
| F3 | R4, kept R5 | C1b: above 250bp for ten sessions, or 200bp for five with BTP-Bund above 150bp, 4 points S1 to S4 (replaces C1a) | H0 | open to 2028 | not registered | Not triggered (same source) | not computable, folded into F2. With any p it would add a few hundredths |
| F4 | R4, kept R5 | C2: National Rally president in May 2027 and first budget rejected or breaking EU rules, 2 points S1 to S4 | H0 | May 2027 onward | not due | Not yet due | 0 |
| F5 | R4, kept R5 | C3: a euro sovereign crisis by end 2028, H1 S1 +2, S2a +1, S4 -3 | H1 | to end 2028 | not registered | No crisis by the court's definition so far. France: S&P A+ with negative outlook on 27 Nov (https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/3668694) | 0 |
| F6 | R4, kept R5 | C4: Supreme Court or Congress ends Fed governor tenure protection, or the US taxes or freezes foreign official Treasuries, 3 points from S1 in H1 and H2 (2 to S2b, 1 to S4) | H1, H2 | open | not registered | Not triggered as far as the stack shows. Cook is still on the Board roster (https://www.federalreserve.gov/aboutthefed/bios/board/default.htm, read 23 Dec). No court ruling found in the stack (not checked outside it) | 0, not computable |
| F7 | R4, kept R5 | C5: EU joint bonds above 1 trillion euros a year, or COFER dollar share below 54% in any 2027 print | H1, H2 | 2027 and the 2028 to 2034 budget | not due | Not yet due. COFER Q3 2026 is a 2026 print | 0 |
| F8 | R5 | C7: an FOMC, joint or refunding statement names a Treasury yield level, ceiling or target before 2029, 3 points S1 to S4 in H1 | H1 | to end 2028, two meetings passed | 0.02 a meeting (P5-06), or 3% by end 2028 (DEBATE_R5 section 4) | 28 Oct and 9 Dec statements name no yield (https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm, R24C-7). The New York Fed restarted bill buying on 11 Dec, as reported, which the Desk's own Round 3 wording counts as reserve management, not a trigger | +0.12 in H1 on the per-meeting number, +0.01 on the 3% number |
| F9 | R5 | C7 reverse leg: a joint statement on a smaller, shorter Fed portfolio with Treasury managing duration, 1 point S4 to S1 in H1 | H1 | open | not registered | No such statement | 0, not computable |
| F10 | R5 | C8: a US dollar line with a GCC state with published non-monetary conditions, 1 point S1 to S2a in H1 | H1 | open. Registered window to 31 Dec 2026 (P5-44) | 0.035 (half of P5-44's 7%, for "with conditions"), scaled to 61 of 69 days | No line announced in the stack. The UAE asked in April (R3A) | +0.03 in H1 (S2 to S1) |
| F11 | R5 | C9: Japan draws FIMA above $10B during an intervention, 1 point S4 to S1 | H0 | registered window to 31 Dec 2026 (P5-41, P5-42) | 0.08 (P5-42, FIMA above $1B, an upper bound), scaled to 61 of 69 days | Japan's MOF reports zero intervention from 29 Sep to 26 Nov (https://www.mof.go.jp/english/policy/international_policy/reference/feio/monthly/20261130e.html). December figures not out | -0.08 (S1 to S4) |
| F12 | R5 | C10: WGC 2027 survey shows more than 12% of central banks raising domestic gold storage, 1 point S1 to S2a in H1 | H1 | June 2027 | not due | Not yet due | 0 |
| F13 | R5 | C11: two of Moody's, S&P and Fitch rate France in the BBB band, 1 point S1 to S4 | H0 | registered window 27 Nov 2026 to 31 Jan 2027 (P20-14) | 0.02 (P20-14), scaled to 26 of 65 days | S&P affirmed A+ with a negative outlook on 27 Nov. Moody's held on 23 Oct. Fitch moved its outlook on 30 Oct, as reported (VERIFY_R20 RF-12). No BBB rating | +0.01 |

### 1.2 Unsized tripwires and forks that bear on the odds

| # | Set | Tripwire as written | What happened (source) | Status | Implied move |
|---|---|---|---|---|---|
| F14 | R3 table r3-t-trip and ls-12 | Hormuz normal before 2028 (market) at 48 to 49%. "Below 30% keeps the oil path to S4 live" | Kalshi KXHORMUZNORM "Before Jan 1, 2028": bid 0.29, ask 0.30, last 0.29 (https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHORMUZNORM, read 23 Dec). Polymarket "by December 31, 2027": 0.285 (https://polymarket.com/event/strait-of-hormuz-traffic-returns-to-normal-byptptpt). UKMTO counts about 80% fewer crossings than before the war on 10 to 16 Dec (R24A-25). US blockade of Iran in force again since 14 Jul (R24A, Wikipedia-based, hedged) | Broken, narrowly (both venues at or below 30) | Imputed m = 2: -2.00 (S1 to S4) |
| F15 | R3 (H0 reason), R3E | "Markets price little Fed capture", which the Desk set against Hormuz. Cook out by 31 Dec 2026 priced about 8% | Cook still on the Board roster. The White House panel held a closed hearing on 14 Dec and was still drafting findings on 16 Dec (https://latintimes.com/trump-panel-hearing-lisa-cook-fed-removal-602839). Polymarket "Cook out by December 31" now 0.0025 (https://polymarket.com/event/lisa-cook-officially-out-as-fed-governor-byptptpt-20260807214943167). Warsh out by 30 Jun 2027 fell from 9.5 to 6.5 (https://polymarket.com/event/warsh-out-as-fed-chair-by-20260723173321450) | Passed without breaking | Imputed m = 1: +0.09 |
| F16 | R3 table | US recession starting 2027 above 30 after Q3 GDP (Kalshi 20 to 21 in October) | Polymarket "US recession by end of 2027?" 0.305, about $77,000 traded (https://polymarket.com/event/us-recession-by-end-of-2027-20260807185409760). The deeper Kalshi series returned no markets today | Undetermined (thin venue at the line, deep venue not read) | 0 |
| F17 | R3 table | USD/JPY 160 to 164 intervention zone | Dollar to yen closed above 160 for the first time on 2 Dec, high close 162.14 on 17 Dec, 161.90 on 23 Dec (Yahoo JPY=X). No intervention known through 26 Nov | Hit, no size or direction written | 0 |
| F18 | R3 table, ls-12 | Foreign official Treasuries in Fed custody below $2.5T | $2,522.4B on 9 Dec (low), $2,551.2B on 16 Dec (https://fred.stlouisfed.org/series/WMTSECL1) | Not hit, close | 0 |
| F19 | R3 table, R3E | MOVE above 120 | 84.3 on 23 Dec, highest close in three months 113.6 (Yahoo ^MOVE) | Not hit | 0 |
| F20 | R3 table, Db-02, ls-12 | Stablecoins above 10% of bills | About $281B on 26 Nov against about $7.1T of bills, about 4% (R20, DefiLlama) | Not hit | 0 |
| F21 | R3 table, ls-12 | Fed long-end buying or yield-cap language. Restarting reserve purchases does not count | No long-end buying or yield language. Bills held outright rose from $571.5B (28 Oct) to $598.9B (16 Dec) (https://fred.stlouisfed.org/series/WSHOBL) | Not hit | 0 |
| F22 | R3 table, ls-12 | Net interest above 25% of receipts (19.46% in FY2026) | Not refreshed by any round | Unknown | 0 |
| F23 | ls-12 | Bills above 25% of marketable debt (22.36% at R3) | Not refreshed. P5-20 (above 22.37% at end December, Desk 60) is pending | Unknown | 0 |
| F24 | R3 table | US labor share below 52% | 52.7% in Q3 2026, the lowest in the series, but above 52 (https://www.bls.gov/news.release/archives/prod2_12082026.htm) | Not hit | 0 (H2 indicator) |
| F25 | R3, r3-t-china | Gallium, germanium and antimony pause extended by 27 Nov (80%) | Extended to 27 Jan 2027 by MOFCOM Announcement No. 59, as reported (https://www.spglobal.com/energy/en/news-research/latest-news/metals/112426-china-extends-pause-on-us-minerals-ban-to-january-2027) | Passed | 0, no size |
| F26 | ls-12 | GENIUS rules 18 Jan 2027, Fed turnover early 2028, G20 central bank discloses Bitcoin, CBDC ban sunset 2030 | Not yet due. No G20 central bank Bitcoin disclosure found in the stack | Future | 0 |
| F27 | R1 L3 section 6 (13 rows) | Compute futures open interest above $1B, GPU-secured debt above $50B in 2026 (tracker $48.4B at 10 Oct), PJM auction at cap, PJM retail power up double digits, IEA 2030 data-centre use above 1,000 TWh, miners' AI revenue above 50%, US solar cells above 20 GW by 2028, Musk solar filings, a kWh or compute stablecoin above $1B, energy-indexed bonds, Saudi TIC below $120B, yuan share of Gulf oil above 10%, laws indexing transfers to energy | CME compute futures launch still not confirmed in the stack (REDTEAM_R25 RT-03). The GPU tracker was never updated after 10 Oct (single source, the court did not check it in Round 25). The other rows were not re-checked by any round | Mostly unchecked. None has a size | 0. These bear on whether S3 is present, not on the dominant-regime odds |
| F28 | R5 section 8 (22 dated rows) | Dated watch list, 27 Oct 2026 to January 2028 | The rows that touch the odds are F1, F2, F8, F11, F13 and F26. The rest became predictions and are scored in section 4 | Covered elsewhere | 0 |

### 1.3 Risks that grew after October and never got a rule
The Desk wrote no conditional rule for: the US blockade of Iran (back in force since 14 July 2026), the 2027 debt limit (flagged by the Round 20 court, item 9), AI and data-centre credit (Round 20 court, item 17), the Fed buying bills in the week it raised rates (RT-04, Round 24), Taiwan, US licence conditions on middle powers such as Malaysia, or the China truce cliff of 10 January 2027 (the 10 November rule was never rolled forward). Section 3 proposes rules for all seven.

## 2. Implied total move

### 2.1 H0 (now to 2028), sized rules only
Formula for a passed window: m × h / (1 - h), with h the probability of a break in the part of the window that has passed.
- F1 China: 2 × 0.12 / 0.88 = 0.2727 toward S1, from S4
- F2 C1a: 2 × 0.09 / 0.91 = 0.1978 toward S1, from S4
- F13 C11: h = 0.02 × 26 / 65 = 0.0080, move 1 × 0.0080 / 0.9920 = 0.0081 toward S1, from S4
- F11 C9: h = 0.08 × 61 / 69 = 0.0707, move 1 × 0.0707 / 0.9293 = 0.0761 toward S4, from S1
- Sum: 0.2727 + 0.1978 + 0.0081 - 0.0761 = **0.4025 points from S4 to S1**
- H0 after booking: S1 62 + 0.40 = 62.40, S2 15, S3 1, S4 22 - 0.40 = 21.60. Rounded: 62/15/1/22, the printed numbers.

### 2.2 H0, adding the unsized forks at imputed sizes
- F15 Fed capture (Cook out by year end), imputed m = 1, p = 0.08: 1 × 0.08 / 0.92 = 0.0870 toward S1. The size is 1 because the Desk put its formal Fed rule (C4) in H1, not H0.
- F14 Hormuz, broken, imputed m = 2 (the size of every other main H0 fork: F1, F2, C2): 2.00 toward S4.
- Net: 0.4025 + 0.0870 - 2.00 = **1.51 points from S1 to S4**
- H0 after booking: S1 60.49, S2 15, S3 1, S4 23.51.
- Sensitivity to the Hormuz size: m = 1 gives 0.51 toward S4 (61.49/15/1/22.51). m = 3 gives 2.51 toward S4 (59.49/15/1/24.51).

### 2.3 H1 (2028 to 2035)
- F8 C7, reading A (P5-06's 2% a meeting): 2 meetings × 3 × 0.02 / 0.98 = 0.1224 toward S1, from S4
- F8 C7, reading B (3% by end 2028 spread over 18 meetings, about 0.17% a meeting): 3 × 0.0033 / 0.9967 = 0.0100
- F10 C8: h = 0.035 × 61 / 69 = 0.0309, move 0.0319 toward S1, from S2a
- Sum: 0.15 (reading A) or 0.04 (reading B) toward S1. Rounds to no change.
- The two Desk numbers behind C7 do not agree with each other. 2% a meeting over the 18 meetings from October 2026 to December 2028 implies 1 - 0.98^18 = 30.5% by end 2028, ten times the Desk's own 3%.

### 2.4 Against the actual zero
| Booking | H0 S1 | H0 S4 | Move | Visible at whole numbers? |
|---|---|---|---|---|
| Printed since 22 Oct 2026 | 62 | 22 | 0 | |
| Sized rules only | 62.40 | 21.60 | 0.40 to S1 | No |
| Plus Hormuz at 1 point and Cook | 61.49 | 22.51 | 0.51 to S4 | Borderline (rounds to 61/23) |
| Plus Hormuz at 2 points and Cook | 60.49 | 23.51 | 1.51 to S4 | Yes (60 or 61 / 23 or 24) |
| Plus Hormuz at 3 points and Cook | 59.49 | 24.51 | 2.51 to S4 | Yes |

What this says, and does not say.
1. The written rules alone justify the zero. The Round 20 court said "the oil and France legs eased, which argues for a small cut to S4". The arithmetic agrees: 0.4 points.
2. The zero holds only because the one fork that broke had no size. Any size of 1 point or more for Hormuz flips the sign of the net move.
3. Hormuz is a knife edge: Kalshi bid 0.29 and ask 0.30, Polymarket 0.285, both thin (about 154,000 Kalshi contracts and about $81,000 on Polymarket over the life of the lines). Part of the fall is time passing without a reopening, which is itself the evidence.
4. Five of six sized H0 rules move S1 to S4 on a break (F1, F2, F3, F4, F13) and only C9 moves the other way. Under consistent booking, quiet months lower S4 slowly and only breaks raise it. That asymmetry is a design choice nobody wrote down.
5. The Desk prints whole numbers. A ledger with one decimal would show the drift and stop "no visible change" from meaning "no change".
6. None of this is a new estimate. The blind re-estimate and the court decide the odds.

## 3. New conditional rules for 2027 and 2028

Design. Each rule has a break leg and a no-break leg. The no-break leg is m × p / (1 - p), with p fixed at registration from the deepest matching market, or from the curiosity sweep's first guess where no market exists. The p values below are inputs the court should confirm or replace. They are not Desk odds. The scorekeeper books no-break legs on the booking date without a court sitting, and the court may override only with a written reason. Suggested cap: H0 moves from N1, N2, N3, N5, N6 and N8 together at most 6 points in one calendar quarter unless the court rules otherwise.

| id | Rule (if X by date D, move N points from Sa to Sb) | Horizon | p at registration and source | No-break leg and booking date | Data that decides it |
|---|---|---|---|---|---|
| N1 Hormuz and the Iran blockade | If the IMF PortWatch 7-day average of transit calls through Hormuz is above 60 on any day before 1 July 2027, move 2 points from S4 to S1 | H0 | 0.155 (Kalshi "Before Jul 1, 2027", bid 0.15, ask 0.16, about 1.76 million contracts, read 23 Dec. Polymarket 30 June 2027 line 0.155) | 2 × 0.155 / 0.845 = 0.37 points from S1 to S4, booked 1 July 2027 | IMF PortWatch, the Kalshi rule text |
| N2a Debt limit, bill market | If on any day in 2027 the Treasury bill maturing first after the X-date named by Treasury or CBO yields at least 50bp more than the average of the bills maturing about two weeks before and two weeks after it, move 1 point from S1 to S4 | H0 | 0.25 (reader E's first guess, C-E Q10). No market found | 1 × 0.25 / 0.75 = 0.33 points from S4 to S1, booked 31 Dec 2027 | Treasury daily bill rates, Treasury letters to Congress, CBO X-date estimate |
| N2b Debt limit, payment | If any payment of principal or interest on a marketable Treasury security is not made on its due date before 1 January 2029, move 10 points from S1 to S4 (one of the Desk's own S4 marks) | H0 | 0.03 (readers A and E, "under 3%"), spread evenly over 8 quarters | 10 × 0.00375 / 0.99625 = 0.04 points from S4 to S1 at the end of each quarter of 2027 and 2028 | Treasury and Fedwire notices. Today: debt subject to the limit $40,666.3B against a limit of $41,104.0B, headroom $437.7B, cash balance $916.2B (21 Dec 2026) |
| N3 AI and data-centre lending | If a loan, bond or asset-backed deal of $1 billion or more secured mainly on AI chips or on a data centre's lease income is in payment default, restructured with losses, or its borrower files for bankruptcy before 31 December 2027, move 1 point from S1 to S4. If within 90 days a US bank, insurer or money fund reports a loss above $1 billion from it, or the Fed opens a facility that accepts such collateral, move 2 more points from S1 to S4 | H0 | 0.30 for the first leg (reader B's first guess). Floor from one name: Polymarket CoreWeave default before 2028 0.195 (P25-011). Second leg: court to set | 1 × 0.30 / 0.70 = 0.43 points from S4 to S1, booked 31 Dec 2027 | Court filings, rating agency default notices, bank and insurer 10-Q filings, Fed facility notices |
| N4 Fed buying bills while raising rates | If by 31 December 2027 the Fed holds more than 12% of marketable bills outstanding (H.4.1 bills held outright over the Treasury's monthly bills total), or any FOMC statement, minutes or implementation note ties the size of bill purchases to Treasury financing or bill supply, while the target range has not been cut below 4.00 to 4.25%, move 1 point from S1 to S4 | H1 | 0.25 (this lane's placeholder, court to set. Reader A gives 50% for purchases above $150B in 2027, which would leave the share near 10 to 11%) | 1 × 0.25 / 0.75 = 0.33 points from S4 to S1, booked 31 Dec 2027 | FRED WSHOBL ($598.9B on 16 Dec 2026, about 8% of roughly $7.1T of bills, derived), Treasury MSPD, FOMC texts |
| N5 Taiwan | If before 31 December 2028 Chinese forces stop or inspect commercial shipping to or from Taiwan for 7 days or more, or an armed clash between Chinese forces and Taiwanese or US forces causes deaths, move 2 points from S1 to S4 and 1 point from S1 to S2 | H0 | Per half-year from the widest matching market. Nearest today: Polymarket "China invade Taiwan by June 30, 2027" 0.043, a lower bound for this wider rule. Clash before 2027: 0.0065 | 3 × 0.043 / 0.957 = 0.13 points back to S1 (0.09 from S4, 0.04 from S2), booked 30 June 2027, then each half-year at the market price on the booking date | News, US and Taiwan defence statements, ship-tracking data. Note: in 2008 and 2020 the dollar became more central in a crisis. The court should weigh whether a Taiwan shock is S4 or S1 before adopting the direction |
| N6 Fed independence in court or law | If by 31 July 2027 the Supreme Court rules that a President may remove a Fed governor without cause, or Congress enacts a law ending for-cause protection, or Governor Cook is removed and the removal is in force on 31 July 2027, move 2 points from S1 to S4 (C4's H1 and H2 moves apply as well) | H0 | 0.165 (Polymarket "Cook out by June 30, 2027", about $300 traded, very thin) | 2 × 0.165 / 0.835 = 0.40 points from S4 to S1, booked 31 July 2027, or at once if the Court affirms for-cause protection | Supreme Court opinions, Federal Register, the Fed Board roster |
| N7 Middle powers under US licence conditions | If by 31 December 2027 Malaysia loses US licence access to advanced AI chips for its data centres (a licence denied or revoked, or an allocation cap that halts shipments), move 1 point from S1 to S2 (S2b, multipolar). Second leg: if a Southeast Asian or Gulf state accepts published US conditions on chips or a dollar facility and within 6 months cuts a China payment link (leaves mBridge, lets a yuan swap lapse, leaves CIPS), move 1 point from S2 to S1. If it widens one (new or larger yuan swap, joins CIPS directly or mBridge), move 1 point from S1 to S2 | H1 | 0.15 for Malaysia's loss (half of the 30% complement of reader C's "keeps both through 2027" at 70%). The two directions of the second leg are taken as equally likely, so its no-break leg is zero | 1 × 0.15 / 0.85 = 0.18 points from S2 to S1, booked 31 Dec 2027 | BIS (Commerce) licence notices, Federal Register, MITI statements, PBoC swap list, CIPS member list, BIS mBridge page |
| N8 China truce cliff | If the six suspended export-control measures lapse with no numbered extension or revocation by 10 January 2027 (Beijing time), move 2 points from S1 to S4 (the Round 3 rule, rolled forward) | H0 | 0.15 (markets about 85% for a roll, P23-07). The Desk's own P20-15 (70% keeps or revokes) would imply 0.30 | 2 × 0.15 / 0.85 = 0.35 points from S4 to S1, booked 11 Jan 2027 (0.86 on the Desk's 70) | MOFCOM announcements, opened in Chinese this time |
| N9 A first test for S3 | If by 31 December 2028 a G20 central bank names compute capacity, AI-chip rental contracts or power purchase contracts as eligible collateral in a standing facility, or a sovereign or utility issues a bond of $1 billion or more with principal indexed to kWh or GPU-hours, move 1 point from S1 to S3 in H1 and 1 point from S1 to S3 in H2 | H1, H2 | 0.05 by end 2028 (half of reader A's 10% by 2030) | 1 × 0.05 / 0.95 = 0.05 points from S3 to S1 in each horizon, booked 31 Dec 2028 | Central bank collateral schedules, bond prospectuses |

Note on N1. It replaces the unsized Hormuz tripwire. If the court books F14 now, N1 should be registered after that booking, with p read on the registration day.

## 4. Scorecards

### 4.1 Brier score by confidence band (58 scored predictions, run of 23 Dec 2026)
Source: every round*/prereg.json, the same data as tools/score_prereg.py (overall 0.124 on 58, matches the tool).

| Desk band | n | Yes | Mean Desk p | Share that happened | Desk Brier | Items with a market | Desk on those | Market on those |
|---|---|---|---|---|---|---|---|---|
| Under 20 | 14 | 0 | 8.1 | 0% | 0.009 | 4 | 0.007 | 0.006 |
| 20 to 39 | 6 | 1 | 25.8 | 17% | 0.151 | 3 | 0.064 | 0.078 |
| 40 to 59 | 9 | 5 | 48.9 | 56% | 0.253 | 1 | 0.250 | 0.176 |
| 60 to 79 | 16 | 10 | 67.9 | 63% | 0.227 | 4 | 0.197 | 0.279 |
| 80 and above | 13 | 13 | 87.2 | 100% | 0.019 | 4 | 0.010 | 0.007 |
| Near-certain (under 20 or 80+) | 27 | 13 | | | 0.014 | 8 | 0.009 | 0.006 |
| Uncertain (20 to 79) | 31 | 16 | | | 0.220 | 8 | 0.154 | 0.191 |
| All | 58 | 29 | | | 0.124 | 16 | 0.081 | 0.099 |

Readings.
1. The near-certain group scores 0.014. That matches reader E (C-E). The 0.051 in CURIOSITY.md Part 1 and FRAME_R26.md could not be reproduced with any band edge this lane tried. The uncertain figure of 0.220 does reproduce.
2. The 40 to 59 band scores 0.253, slightly worse than always saying 50 (0.250). The 60 to 79 band is a little over-confident (said 68, happened 63).
3. With the two Round 20 disputed rules (P5-14 headline PCE at exactly 3.6%, P5-18 long-end buybacks) scored against the Desk, all 58 score 0.138 and the uncertain 31 score 0.246, a coin flip.
4. Calibration is good, discrimination comes from the easy items. Murphy split over ten-point bins: reliability 0.011, resolution 0.135, uncertainty 0.250 (29 of 58 came true).
5. Against markets the Desk leads 0.081 to 0.099 on 16 items. One thin French downgrade market (P5-72: Desk 70, market 90.5, no downgrade) decides it. Without P5-72 the market leads 0.051 to 0.054 on 15. On the 8 uncertain items with a market the Desk leads 0.154 to 0.191, again mostly from P5-72.
6. If the scope of China's November extension turns out narrower than "all six" (VERIFY_R20 RF-14), P5-29 flips to no and the overall score rises to 0.132.

### 4.2 Unseen mode: the inference grades I1 to I4 against outcomes

Round 10 has 20 inferred links. None has been scored in any file. PLAN 4.7 says the caps (I1 80, I2 60, I3 45, I4 30) are reset after 20 scored links. Today the count is 0 scored in the files, 1 provisional below.

| Link | Grade, p | Claim (short) | Reveal named in the hole file | Reveal passed by 23 Dec? | Outcome as of 23 Dec | Brier |
|---|---|---|---|---|---|---|
| H3-02 L4 | I2, 0.50 | The yen carry trade has not unwound at scale in 2026 | BoJ 18 Dec, CFTC yen positions the week after | BoJ yes (raised to about 1.5%, R24C-11). CFTC not yet out | Provisionally right: the yen stayed weak, 161.50 on 18 Dec and 161.90 on 23 Dec (Yahoo JPY=X), no sign of the sharp yen rise an unwind brings | 0.25 provisional |
| H3-02 L3 | I1, 0.70 | Japan's 2026 Treasury fall is mostly official selling for intervention | TIC September (18 Nov), MOF data to 2 Feb 2027 | Partly | Consistent so far: with no intervention, Japan's holdings rose to $1,094.0B in October and foreign official holdings to $3,700.7B (R24C-9). A $5.2B fall in September with no intervention is small. Not decisive until February | not scored |
| H1-01 L3 | I1, 0.70 | China takes about a third of Gulf crude, not most | China customs by origin, about 20 Nov | Yes | Not checked by any round | not scored |
| H1-03 L4 | I2, 0.55 | Gulf funds did not buy shares instead of Treasuries | 13F for 30 Sep, due 16 Nov | Yes | Not checked | not scored |
| H2-01 L3 | I2, 0.25 | The "three kinds" box predicts the holder mix better | Next pass, no later than Round 11 | Yes | Round 11 did not run the pass. Missed | not scored |
| H2-01 L5 | I2, 0.25 | The box predicts crisis behaviour better | Next pass, then the next crisis | Partly | Missed | not scored |
| H2-02 L4 | I2, 0.55 | The plain lens explains the holder mix as well as the box | Full 19-country table by Round 11 | Yes | Missed | not scored |
| H3-01 L4 | I2, 0.55 | Money funds supply the cash behind custody-centre holdings | OFR monthly, Z.1 Q3 (December), year-end repo | Partly | Not checked. Year end still ahead | not scored |
| H3-04 L3 | I2, 0.55 | States no longer fund the growth in Treasuries | Z.1 Q3 (about 11 Dec), TIC survey February 2027 | Partly | Not checked | not scored |
| H1-02 L2 | I2, 0.45 | "30% of Gulf oil in yuan" is a relabelled trade-settlement share | SWIFT monthly, Aramco report March 2027 | Partly | SWIFT file blocked (P5-48). Not decisive | not scored |
| H4-01 L5 | I2, 0.50 | The US, Saudi and Chinese states share an interest in reopening Hormuz | Statements in the next escalation, China customs | Yes | Not checked | not scored |
| H4-02 L5 | I2, 0.55 | Overlapping interests, no secret channel needed | China customs, about 20 Nov | Yes | Not checked | not scored |
| H4-04 L4 | I2, 0.50 | Part of the third-country trade rise is relabelled Chinese content | China customs and US Census, November | Yes | Not checked | not scored |
| H1-02 L3 | I2, 0.55 | Gulf yuan plumbing is too small for 30% | BIS locational statistics, late January 2027 | No | Pending | |
| H3-03 L3 | I2, 0.60 | The 15 trillion offshore dollars is debt, about 0.63 times M2 | BIS GLI, late January 2027 | No | Pending | |
| H1-04 L4 | I2, 0.55 | What remains of 1974 is security for investment, not a duty to hold Treasuries | Monthly TIC through 2027 | Running | Saudi line not checked | |
| H2-01 L6 | I4, 0.15 | The box shows whom the state answers to | No fixed date | No | Pending | |
| H4-01 L6 | I4, 0.03 | A secret three-way arrangement | No date (class L) | No | Pending | |
| H4-03 L4 | I4, 0.20 | Saudi Arabia's mBridge exit was a term of the May 2025 package | No fixed date | No | Pending | |
| H4-04 L7 | I4, 0.03 | Named finance firms pushed the tariffs to shift trade to China | LD-2 filings, 20 Jan 2027 | No | Pending | |

Readings.
1. Grade mix: I1 2, I2 14, I3 0, I4 4. No link uses I3, so the "pattern" grade and its 45% cap have never been used, even though engine/BASE_RATES.md exists to support it.
2. About 12 links reached a named reveal by today. One is provisionally right, one consistent so far, ten unchecked or missed. The failure is in the practice, not the outcomes: nobody owns the reveal calendar.
3. With one provisional score there is nothing to say about over-confidence. Reader E's guess (I1 and I2 over-confident by 10 to 20 points) cannot be tested yet. The cheapest next step is China's customs tables by origin, which would score four links (H1-01 L3, H4-01 L5, H4-02 L5, H4-04 L4) at once.

### 4.3 Predictions by topic and horizon
Horizon is days from the round's date (R5 2026-10-23, R20 2026-11-27, R21 2026-12-01, R23 2026-12-02, R24 and R25 2026-12-23) to the resolution date. Topic tags are this lane's.

| Topic | n | 0 to 30 days | 31 to 90 | 91 to 180 | 181 to 365 | Over 1 year | Scored | Brier |
|---|---|---|---|---|---|---|---|---|
| France and euro area | 21 | 5 | 14 | 2 | 0 | 0 | 10 | 0.159 |
| US macro data, housing, profits | 15 | 11 | 2 | 2 | 0 | 0 | 11 | 0.099 |
| Fed policy and balance sheet | 12 | 10 | 2 | 0 | 0 | 0 | 11 | 0.061 |
| Geopolitics, war, diplomacy, security | 11 | 4 | 0 | 5 | 2 | 0 | 1 | 0.006 |
| Reserves, gold, official Treasury holders | 10 | 7 | 3 | 0 | 0 | 0 | 7 | 0.251 |
| China export controls and US-China truce | 9 | 4 | 3 | 0 | 1 | 1 | 4 | 0.040 |
| US Treasury financing and tax | 8 | 5 | 1 | 0 | 1 | 1 | 5 | 0.161 |
| Fed independence (Cook) | 7 | 1 | 6 | 0 | 0 | 0 | 3 | 0.255 |
| Malaysia and Asia trade | 6 | 1 | 1 | 2 | 2 | 0 | 0 | |
| Ownership, platforms, dividends | 6 | 2 | 2 | 1 | 1 | 0 | 1 | 0.122 |
| Oil and fuel prices | 5 | 3 | 1 | 1 | 0 | 0 | 1 | 0.062 |
| Japan, yen, BoJ | 4 | 3 | 1 | 0 | 0 | 0 | 3 | 0.049 |
| AI, chips, data-centre power | 4 | 0 | 0 | 3 | 1 | 0 | 0 | |
| Dollar lines (FIMA, swaps, Gulf) | 4 | 1 | 2 | 0 | 0 | 1 | 1 | 0.002 |
| Stablecoins | 3 | 0 | 3 | 0 | 0 | 0 | 0 | |
| Yuan payments share | 2 | 0 | 1 | 0 | 1 | 0 | 0 | |
| All | 127 | 57 | 42 | 16 | 9 | 3 | 58 | 0.124 |

By resolution year: 84 in 2026, 41 in 2027, 2 in 2028 (P5-28, P5-45), none later.

The weakest scored topics are the ones closest to the Desk's thesis: reserves and gold (0.251) and Fed independence (0.255), both near a coin flip.

**Topics the Desk never predicts on** (no prereg item, checked against all 127 events):
- The S1 to S4 label itself, at any horizon
- The 2027 US debt limit (extraordinary measures, X-date, bill yields)
- Taiwan (blockade, clash, chip supply)
- AI and data-centre credit (any default, CoreWeave, GPU-backed loans, private credit losses)
- Hormuz reopening (only the blockade's end, P24-03)
- Gold price, Bitcoin price, any official Bitcoin purchase or disclosure
- The ringgit, the dollar index, the yen level (only interventions)
- US recession, unemployment, payrolls
- Long Treasury yields, the term premium, auction tails, MOVE
- Repo stress, the Fed's standing repo use, bank reserves
- COFER after Q3 2026 (only the Q3 print)
- Bills share after December 2026, net interest as a share of receipts
- Energy or compute units, compute futures, power prices (PJM), data-centre power use beyond one Malaysian schedule
- mBridge, CIPS, BRICS payment links, Gulf pegs
- EPF flows other than the 2026 dividend, Malaysian household debt, young people's balance sheets
- Agent payments, quantum risk to wallets, CBDCs and the digital euro
- Anything that resolves after 2028

## 5. Ledger

| id | claim | tier | status | source URL | source date | as-of date | falsifier |
|---|---|---|---|---|---|---|---|
| R26B-1 | Kalshi "Hormuz 7-day average above 60 before 1 Jan 2028": bid 0.29, ask 0.30, last 0.29, against 48 to 49 on 22 Oct 2026 (R3E-10) | I1 | confirmed | https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHORMUZNORM | 2026-12-23 | 2026-12-23 | Kalshi history shows the line above 0.32 on 23 Dec |
| R26B-2 | Kalshi "before 1 Jul 2027" line: bid 0.15, ask 0.16, about 1.76 million contracts traded | I1 | confirmed | https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHORMUZNORM | 2026-12-23 | 2026-12-23 | Kalshi data differ |
| R26B-3 | Polymarket Hormuz normal by 31 Jan 2027 0.0205, 31 Mar 0.07, 30 Jun 0.155, 31 Dec 2027 0.285 | I1 | confirmed | https://polymarket.com/event/strait-of-hormuz-traffic-returns-to-normal-byptptpt | 2026-12-23 | 2026-12-23 | Gamma API shows other prices for the same time |
| R26B-4 | The Hormuz tripwire (below 30% for normal before 2028) is broken, narrowly, on both venues | I1 | derived | https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXHORMUZNORM | 2026-12-23 | 2026-12-23 | Either line trades above 0.30 on a later read before the court rules |
| R26B-5 | Polymarket Cook out by 31 Dec 2026 0.0025, by 30 Jun 2027 0.165 (about $300 traded) | I1 | confirmed | https://polymarket.com/event/lisa-cook-officially-out-as-fed-governor-byptptpt-20260807214943167 | 2026-12-23 | 2026-12-23 | Gamma API shows other prices |
| R26B-6 | Polymarket Warsh out as Fed chair by 30 Jun 2027 0.065 (9.5 on 22 Oct) | I1 | confirmed | https://polymarket.com/event/warsh-out-as-fed-chair-by-20260723173321450 | 2026-12-23 | 2026-12-23 | Gamma API shows another price |
| R26B-7 | Polymarket US recession by end 2027 0.305, about $77,000 traded | I1 | single | https://polymarket.com/event/us-recession-by-end-of-2027-20260807185409760 | 2026-12-23 | 2026-12-23 | Gamma API shows another price |
| R26B-8 | Polymarket China invades Taiwan by 30 Jun 2027 0.043, China and Taiwan clash before 2027 0.0065 | I1 | confirmed | https://polymarket.com/event/will-china-invade-taiwan-by-june-30-2027 | 2026-12-23 | 2026-12-23 | Gamma API shows other prices |
| R26B-9 | Polymarket US announces end of the Iran blockade by 31 Dec 2026 0.013 | I1 | confirmed | https://polymarket.com/event/us-announces-end-of-iranian-blockade-byptptpt-20260713152715080 | 2026-12-23 | 2026-12-23 | The blockade end is announced by 31 Dec |
| R26B-10 | Debt subject to the limit $40,666.3B against a statutory limit of $41,104.0B on 21 Dec 2026, headroom $437.7B (public debt plus intragovernmental, less unamortized discount, FFB and other debt) | I0 | derived | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/debt_subject_to_limit | 2026-12-22 | 2026-12-21 | Daily Treasury Statement table III-C shows another total |
| R26B-11 | Total public debt outstanding $40,866.8B on 21 Dec 2026 | I0 | confirmed | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny | 2026-12-22 | 2026-12-21 | Debt to the Penny revised |
| R26B-12 | Treasury General Account closed at $916.2B on 21 Dec 2026 | I0 | confirmed | https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance | 2026-12-22 | 2026-12-21 | DTS table I shows another balance |
| R26B-13 | Fed custody of Treasuries for foreign official accounts $2,551.2B on 16 Dec, low $2,522.4B on 9 Dec, so the $2.5T tripwire was not hit | I0 | confirmed | https://fred.stlouisfed.org/series/WMTSECL1 | 2026-12-17 | 2026-12-16 | H.4.1 shows a Wednesday below $2,500B since 22 Oct |
| R26B-14 | Fed bills held outright $598.9B on 16 Dec against $571.5B on 28 Oct (up $27.4B) | I0 | confirmed | https://fred.stlouisfed.org/series/WSHOBL | 2026-12-17 | 2026-12-16 | H.4.1 shows other levels |
| R26B-15 | MOVE closed 84.3 on 23 Dec, highest close in three months 113.6, so the 120 line was not hit | I1 | confirmed | https://finance.yahoo.com/quote/%5EMOVE/history | 2026-12-23 | 2026-12-23 | ICE data show a close at or above 120 since 22 Oct |
| R26B-16 | Dollar to yen first closed above 160 on 2 Dec 2026, high close 162.14 on 17 Dec, 161.90 on 23 Dec | I1 | confirmed | https://finance.yahoo.com/quote/JPY%3DX/history | 2026-12-23 | 2026-12-23 | Fed H.10 noon rates show no close above 160 in December |
| R26B-17 | Booking the four passed H0 windows of sized rules (F1, F2, F11, F13) by conservation of expected evidence gives 0.40 points from S4 to S1 | I2 | derived | local: round26/lanes/R26B-forks.md section 2.1 | 2026-12-23 | 2026-12-23 | An arithmetic error, or a different p registered by the Desk for any of the four |
| R26B-18 | Adding Hormuz at an imputed 2 points and Cook at 1 point gives a net 1.51 points from S1 to S4 in H0 | I2 | derived | local: section 2.2 | 2026-12-23 | 2026-12-23 | The court sizes Hormuz at under 0.5 points |
| R26B-19 | The Desk's 2% a meeting for yield-level text (P5-06) implies 30.5% over 18 meetings to end 2028, against its own 3% by end 2028 | I2 | derived | local: round5/prereg.json, round5/DEBATE_R5.md section 4 | 2026-10-23 | 2026-12-23 | The two numbers refer to different events by the Desk's own wording |
| R26B-20 | Brier on 58 scored predictions: 0.124. Under 20: 0.009 (14). 20 to 39: 0.151 (6). 40 to 59: 0.253 (9). 60 to 79: 0.227 (16). 80+: 0.019 (13) | I0 | derived | local: round*/prereg.json | 2026-12-23 | 2026-12-23 | A rerun of tools/score_prereg.py on the same files differs |
| R26B-21 | Near-certain Brier 0.014 (27 items) reproduces reader E. The 0.051 in CURIOSITY.md and FRAME_R26.md is not reproduced | I0 | derived | local: round26/curiosity/C-E.md, round26/curiosity/CURIOSITY.md | 2026-12-23 | 2026-12-23 | A stated band rule that yields 0.051 on the same 58 items |
| R26B-22 | Uncertain Brier 0.220 (31 items), 0.246 with P5-14 and P5-18 scored against the Desk | I0 | derived | local: round*/prereg.json, round20/DEBATE_R20.md | 2026-12-23 | 2026-12-23 | Rerun differs |
| R26B-23 | Desk against market on 16 items: 0.081 to 0.099. Without P5-72: 0.054 to 0.051 (market ahead) | I0 | derived | local: round*/prereg.json | 2026-12-23 | 2026-12-23 | Rerun differs |
| R26B-24 | Murphy split of the 58: reliability 0.011, resolution 0.135, uncertainty 0.250 | I0 | derived | local: round*/prereg.json | 2026-12-23 | 2026-12-23 | Rerun with ten-point bins differs |
| R26B-25 | Round 10 has 20 inferred links (I1 2, I2 14, I3 0, I4 4) and none is scored in any file | I0 | confirmed | local: round10/holes/H*.json | 2026-11-12 | 2026-12-23 | A file with link scores is found |
| R26B-26 | H3-02 L4 (I2, yen carry trade not unwound) is provisionally right: the yen stayed at 161 to 162 per dollar after the BoJ rise of 18 Dec | I2 | provisional | https://finance.yahoo.com/quote/JPY%3DX/history | 2026-12-23 | 2026-12-23 | CFTC data for the week after 18 Dec show a large cut in net yen shorts |
| R26B-27 | Of 127 predictions, 84 resolve in 2026, 41 in 2027, 2 in 2028, none later, and none tests the S1 to S4 label | I0 | confirmed | local: round*/prereg.json | 2026-12-23 | 2026-12-23 | A prereg item on the label or after 2028 is found |
| R26B-28 | 99 of 127 predictions resolve within 90 days of the round that wrote them | I0 | derived | local: round*/prereg.json | 2026-12-23 | 2026-12-23 | Different round dates change the count |
| R26B-29 | Of the Desk's six sized H0 rules, five move S1 to S4 on a break and one (C9) moves S4 to S1 | I0 | derived | local: round5/DEBATE_R5.md section 5, round3/DEBATE_R3.md section 4 | 2026-10-23 | 2026-12-23 | Another sized H0 rule toward S1 is found |

## 6. Blocked

- Kalshi recession series (KXRECSSNBER): the API returned no markets today, by both the markets and the events endpoints. F16 stays undetermined.
- SWIFT Global Currency Tracker: HTTP 403 in Round 24, not retried. P5-48 and H1-02 L2 stay open.
- Japan MOF intervention data for 27 Nov to 26 Dec: not published until about 30 December.
- CFTC yen positions for the week after 18 December: not published by 23 December.
- FIMA repo usage by week: the FRED series read (WORAL) covers all repo, not FIMA alone. C9 status for December rests on the absence of any reported intervention.

## 7. Not verified

- China customs crude and export data by origin and destination for October and November (would score four Unseen links and question 5 of CURIOSITY.md).
- Fed Z.1 for Q3 2026 and OFR money fund data (H3-01 L4, H3-04 L3).
- The GPU-backed loan tracker after 10 October 2026, and whether CME compute futures launched.
- Net interest as a share of receipts for FY2027 to date, and the bills share of marketable debt at end December.
- Any Supreme Court ruling or pending case on Fed governor removal in this timeline (not in the stack, not searched).
- Any announced or published Gulf dollar line in December (P5-44 due 31 December).
- The scope of China's Announcement No. 58 ("all six" measures), still resting on press write-ups.
- The size of the imputed moves (F14, F15). They follow the Desk's own sizes for comparable forks, but only the court can set them.
- The p values in section 3 marked as first guesses or placeholders (N2a, N2b, N3, N4, N7, N9). They come from the curiosity sweep or this lane and need the court's confirmation before registration.
