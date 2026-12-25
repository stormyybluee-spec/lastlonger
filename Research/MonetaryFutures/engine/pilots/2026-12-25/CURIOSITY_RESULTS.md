# Curiosity seat pilot (25 December 2026, REQ-026)

What ran: one Desk-wide run of the curiosity seat (PLAN section 8.10), in the main loop, with no helpers and no round open. The orchestrator played the seat at the highest effort. The run had two checkpoints and three probes, and used 2 searches and 7 reads or data calls (one of them on the Desk's own files). The full log is `vault/curiosity.json` (run RUN-2026-12-25-P1), checked by `tools/check_curiosity.py` with 0 FAIL.

## Checkpoint 1: what the watch scored and what the seat did
`tools/curiosity_watch.py` scored 139 open predictions from the Desk's own files. The seat then read each candidate's record and decided.

| Item | Watch score | Seat's call | Why |
|---|---|---|---|
| P32-13 China's December exports | 4 | Routed to the collection manager | The surprise comes from the blind's reading of the customs table, so reading the table is faster than a probe |
| P24-10 Fed rise in January | 4 | Woke: CU-001 | Blind 20 against the Desk's 75 and markets at 88, and a second market can be read |
| P28-01 Extraordinary measures by 31 March | 4 | Not woken, seat score 1 | Its market prices a different event (a law raising the limit, a lower bound by its own note), so those points do not count |
| P31-07 Russia's capital outflow for 2026 | 3 | Routed | The surprise comes from the Bank of Russia's monthly table, which the Desk has not read itself |
| P21-03 US corporate profits | 3 | Routed | The surprise comes from BEA's third-quarter figure, which the Desk has not read itself |
| P33-06 Russia's fund under 3.4 trillion roubles | 2 | Woke at seat score 4: CU-003 | The Desk's open note names a record it has not read (the ministry's December operations), and the item is due within 30 days |
| P33-07 ECB profit for 2026 | 2 | Not woken | A blind gap only, and no record is due before the February accounts |
| P5-46 and P5-52 | 1 each | Not woken | One gap was explained in its market note, the other compared a later update with an old price |
| P24-12 Brent over 100 dollars | 1 | Woke at seat score 3: CU-002 | The Desk's 42 rests on a volatility nobody measured, and its own note asks for that measurement |

## The three probes
| Probe | First question | Other field | Steps | Ending | What moved |
|---|---|---|---|---|---|
| CU-001 (P24-10) | Does the Treasury bill curve price a rise on 27 January? | Money markets | 2 reads | SIDE | Nothing. P24-10 stays at 75 |
| CU-002 (P24-12) | What volatility do oil options price, and what chance of touching 100 dollars follows? | Options markets | 2 reads | FIT | 42 to 52 |
| CU-003 (P33-06) | What must Russia's Finance Ministry do before 1 January, and where is it recorded? | Russian-language reports and the ministry's own files | 2 searches, 3 reads | FIT, with 2 side notes | 30 to 22 |

CU-001. The bill curve cannot tell a January rise from a later one. The forward rate between the 1-month and 2-month bills sat 22 to 34 basis points above the 1-month bill before October's meeting, which brought no rise, 22 to 28 before December's, which brought one, and 22 to 28 in the week to 24 December. The effective funds rate rose to 3.88% on 17 September and to 4.14% on 10 December. The 1-year bill at 4.77% shows the money market expects more rises in 2027, but not when. Kept as a side note: it does not move the number, and it warns that bill spreads are not a clean read of one meeting in this period.

CU-002. Brent's daily moves since 1 September give realised volatility of about 72% a year, and oil options price about 38%. Brent was 93.05 dollars on 22 December after an 8.1% jump on 17 December, and reached 135.51 in the autumn. With 68 trading days to 31 March and a line checked on daily settles, the chance of touching 100 dollars is 46 to 61 at 35% to 38% volatility, for a front month between 90 and 93 dollars. The lower end applies when monthly rolls in backwardation pull the path down. The Desk moved to 52, near the middle. The options figure was used, not the higher realised one, because options price the months ahead.

CU-003. The ministry is buying, not selling: 176.5 billion roubles of currency and gold from 7 December to 14 January, after 312.63 billion in November. Its purchases do not reach the fund's ready money within the month: the end-November holdings priced at end-October Bank of Russia rates give 3,567.5 billion, within 11 billion of the ministry's 3,578.5 for end-October. On 9 December the ministry sold 1.5 trillion roubles of bonds in one day and met its borrowing plan for the year early, so a year-end draw is less likely. YES now rests mostly on prices: the fund's yuan and gold must lose about 2.0% in roubles by the rates for 31 December. Since October the basket has fallen that far in 10 of 56 four-day windows. The Desk moved to 22.

Side notes from CU-003 (listed on the Desk page, never used for odds):
- The Bank of Russia restarted one-month repo on 7 December and lent banks 2 trillion roubles two days before the bond sales. By an economist's count from the bank's own figures, its extra lending since the end of 2025 matched 57% of the ministry's borrowing. This belongs with central banks that fund their governments (the Pipes theme).
- The Urals price used for Russia's oil taxes fell by almost a third in November, to 70.82 dollars a barrel from 101.46 in October. It matches Brent's fall from its autumn high and is kept for the Energy theme.

## Checkpoint 2
After the probes, and with the watch tool's fixes below, the watch found nothing new to wake. P33-07 (2 points) and P28-01 (1 point) stay under watch. The three probed items and the three routed items are held for 14 days.

## Measured against the targets (PLAN 8.10.9)
| Measure | Target | Pilot |
|---|---|---|
| Probes that end FIT or SIDE | Half or more | 3 of 3 |
| Probes that end DROP | Under a third | 0 of 3 |
| Finds that move a number by 5 points or more | At least one a round on average | 2 (P24-12 up 10 points, P33-06 down 8) |
| Searches spent by the seat | Under 15% of the round's searches | Not measurable, as no round was open. The seat used 2 searches and 7 reads in all |

One run is too small to judge the trigger. The settings (wake at 3 points, the budgets) stay as they are until three rounds have run, and any change goes to the owner.

## Lessons, applied the same day
1. The watch counted a market that prices a different event (P28-01). Fixed: a market whose note says it is a bound or a proxy gives no conflict or market-gap points.
2. Market gaps compared a later Desk update with a price read at registration (P5-52), and missed a gap already explained in its market note (P5-46). Fixed: the gap uses the number registered with the price, and an explained gap counts as explained.
3. Open notes that ask to read or measure something were not counted as gaps (P24-12). Fixed: notes that start with Read, Measure, Check or Find count.
4. Items routed to the collection manager came back as wake candidates at the next checkpoint. Fixed: routed items are held for 14 days, like probed ones.
5. In two of the three probes the seat added signals the script could not see. Three of the script's five candidates were plain record reads. So the seat's own reading of each record matters more than the script's score, and the Plan says so.
6. The bill curve is a poor second market for one Fed meeting in this period. The lateral map now says to use it for the path over a year.
7. A probe can turn up sourced facts that answer nothing it asked. The log now keeps them as side notes on the probe, shown with the other side notes.

## What the Desk does next
- The collection manager reads the three routed records (China's customs table, the Bank of Russia's monthly table, BEA's third-quarter profits).
- P24-12: read the ICE front-month settle. P33-06: the Bank of Russia rates in force on 31 December and the ministry's January file.
- The seat runs at two checkpoints or more in every Standard and Full round from now on (R-CURIOSITY), and the round gate checks it.
