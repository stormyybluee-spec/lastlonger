# Pilot 1 of version 6.1: results (25 December 2026, trial)

What ran: two helpers on the main loop's model at high effort (the owner's yes of 25 December 2026, REQ-025), then the main loop tested their work against primary records. Nothing in `round*/prereg.json` was edited. Trial numbers live in `vault/beliefs.json`.

Files: `CREATIVE_BRIEF.md`, `CREATIVE_P1.json` (38 items, statuses and results filled in by the main loop), `BLIND_BRIEF.md`, `BLIND_P1.json` (20 blind estimates). Checkers: `tools/check_creative.py` 0 FAIL, 0 WARN. `tools/check_beliefs.py --blind` 0 FAIL, 0 WARN. Registry check 0 FAIL, 0 WARN.

## 1. The Creative seat

| Measure | Result |
|---|---|
| Items | 38: 30 in pass C1 (17 questions, 5 reframes, 5 alternatives, 3 leads), 8 challenges in pass C2 |
| Coverage | All five operator families, all five lenses, 3 provocations marked as such, 1 random draw per O8 item written down |
| Near repeats | 0 above the 0.6 overlap mark, so 38 of 38 kept |
| Order kept | C1 saved before the Landscape was read, as the brief required (the helper's own report) |
| Own searches | 0 of 10 allowed |
| Tested by the main loop | 11 |
| Found a record or upheld | 9 (CR-P1-01, 04, 08, 32, 33, 34, 35, 37, 38) |
| Tested, nothing found | 1 (CR-P1-31: no sign that the Treasury is holding back bills) |
| Rebutted | 1 (CR-P1-23: two linked numbers can each be right) |
| Left open for later rounds | 27, passed to the collection manager as leads |

What the seat changed:
1. Three errors in the published Landscape, all against the Desk's own cards, fixed in ten lines across the three views. (a) The Government view said the Fed "raised rates twice" between 4 November and 16 December. Only one rise, on 9 December, fell in that span. The Retail view's "twice in the autumn" became "in September and again in December". (b) "A Fed that shrinks its balance sheet while hiking" held only for October and November. Bill purchases restarted on 11 December. (c) Seven lines said stablecoin issuers "must buy" Treasury bills. The law also allows cash, deposits, overnight repo and government money funds (card R28-3).
2. One stale number found. Lead CR-P1-04 asked whether France would need a special budget law again. The record showed the opposite: the 2027 finance law was finally adopted on 18 December and must clear the Constitutional Council by 31 December. The Desk's scoring file of 24 December had noted the adoption, but the registered 40 for publication by 31 December (P5-52) had no way to move. That is the gap the proposed belief record fills. Trial update: 90.
3. Two belief updates traced to its items: P33-07 (ECB profit, 60 to 45, with the blind file) and P33-06 (Russia's fund, 25 to 30, from a price model the main loop computed with Bank of Russia rates).
4. Two card corrections queued for the next Desk round: card R30-11 gives the dates the rises took effect (17 September, 10 December), not the decision dates (16 September, 9 December). Card R4-12's odds that gold stays above 25% of reserves need a fresh look, because at about 3,608 dollars an ounce gold is now below the card's own breakeven of about 3,800.
5. One method lesson: CR-P1-34 showed the Desk's own premise (Japan sells Treasuries to pay for yen support, and its 2026 support came in the summer) did not predict the October fall the Desk bet on. Forecasts of a holder's Treasuries should name that holder's own reason to sell.

## 2. The blind estimator

| Measure | Result |
|---|---|
| Items | 20 open predictions due January to March 2027, with no Desk or market number shown |
| Searches and reads | 26 of 40 searches, about 19 of 40 page reads. Two sites refused and were not retried |
| Exposure | One search summary showed a Brent price (not a probability). Logged in both Brent items. It did not move the numbers |
| Distributions written | 15 of 20 (every threshold on a number) |
| Average gap from the Desk | 17.1 points. Blind minus Desk on average: +1.9, so no lean either way |
| Gaps of 15 points or more | 10 of 20. Nine of the ten are thresholds on a number or a dated legal step |
| Facts not yet in the Desk's numbers | The US and China truce extended on 23 December, Russia's monthly balance of payments to October, the 5.0% target in France's adopted budget law. The ECB's rate rises were known to the Desk but not weighed in its ECB profit call |
| Errors found by the main loop | One: P28-01 used about 274 billion dollars of room under the debt limit, which is total debt. The debt that counts was 471.1 billion below the limit on 23 December |
| On the two items with a market price | P24-10 (Fed in January): blind 20, Desk 75, market 88. P28-01: blind 85, Desk 75, market 35 |

The Desk's answer to each gap of 15 points or more (one line each, as the protocol asks):

| Item | Blind | Desk registered | Desk trial number | Why |
|---|---|---|---|---|
| P24-10 Fed rise in January | 20 | 75 | Kept at 75 | The blind's case (no back-to-back rises this cycle, a soft November CPI) was already weighed. A blend that weights the market four times gives 79. Trigger: the CPI on 13 January |
| P33-07 ECB profit for 2026 | 27 | 60 | 45 | The Desk's 60 leaned on the ECB's February outlook. Rates then rose three times in 2026 (checked on the ECB's data portal), and gold and dollar gains do not count as profit |
| P33-06 Russia's fund below 3.4 trillion roubles | 55 | 25 | 30 | Prices to 25 December cut about 15 of the 84 billion needed (Bank of Russia rates). The rest needs sales, and the Desk's card found November's fall came mostly from price |
| P31-07 Russia's capital outflow above 30 billion dollars | 25 | 55 | 45 | October's monthly figure was negative and the second half runs near 0.6 billion a month. A partial move until the Desk reads the monthly table |
| P5-57 France's 2027 deficit target at or below 5.0% | 92 | 65 | 88 | The adopted law states 5.0% |
| P32-03 New truce end date published in the window | 93 | 70 | 90 | Joint US statement of 23 December (checked in wire reports). The legal texts are due inside the window |
| P21-03 US profits at or above 14.5% of GDP | 83 | 60 | Kept at 60 | Until the Desk reads BEA's third-quarter table. On the blind's 14.85% it would be about 80 |
| P32-13 China's December exports up 20% or more | 90 | 70 | Kept at 70 | Until the Desk reads the customs table. On the blind's arithmetic it would be about 85 |
| P24-12 Brent above 100 dollars by 31 March | 52 | 35 | 42 | The Desk's 35 implies about 20% yearly volatility, half what the blind measured. A partial move until the Desk measures it |
| P20-15 China renews all six suspensions | 87 | 70 | 85 | The US extension of 23 December and two earlier renewals 1 to 3 days before expiry |

## 3. The distribution test on a live item

P33-01 (total US debt reaches 41 trillion dollars by 31 December, Desk 55, market 6.7) was not in the blind list, but it is the cleanest test of the proposed R-DISTRIBUTION. On 23 December debt was 40,833.9 billion, so the item needs 166.1 billion (0.41%) in six working days. In the nine half-year ends since 2018 with no binding debt limit, debt rose 0.24% to 0.48% over the same days (average 0.35%, spread about 0.08%). That gives about 26 in 100. The Desk's 55 was a reasonable read from 22 December, but a story-based number did not move when the 23 December figure fell by 31 billion. Trial update: 27. This item and P5-52 resolve on 31 December, so the first test of the trial updates comes within a week.

## 4. What the pilot says about the design

1. The two seats found different things. The creative seat found errors in the Desk's own published text and a stale prediction. The blind estimator brought facts the Desk had not yet put into its numbers. Neither would have come from the red team, which only reads the Desk's draft.
2. A blind estimator needs the same checks as a lane. Its numbers came with sources, but one input was wrong in a way no field check can catch. The main loop must check the arithmetic behind any blind number that moves a Desk number.
3. The Desk should not move a number on a fact it has not read itself. Two of ten big gaps stay open for that reason, and two moves are partial.
4. Gaps cluster on thresholds and dated legal steps, the same kinds that cost the Desk most in its record. The distribution rule is aimed at the right place.
5. The near-repeat check found no copies among 38 items, against about 5% unique at scale in the research. A short run with operators and quotas holds variety. Larger runs need the check against earlier files, which `tools/check_creative.py` does.

## 5. Cost

Two helpers, 74 steps at high effort on the main loop's model, both in checking seats (R-CHECKER-SEAT holds). Upper bound about 5 dollars at list rates. The whole REQ-025 session to this point, main loop included, about 24 dollars (`tools/agent_scorecard.py`).
