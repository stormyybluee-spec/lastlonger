# Plan version 7.0, proposed (27 December 2026): see the cracks before they break (REQ-031)

Status: PROPOSED. Nothing in this file is in force. The owner asked for a plan first. Phases 1 to 7 start only on the owner's yes. The new rules in Phase 6 need a second yes after the pilot, as with versions 6.1 and 6.2.

---

## 1. What the owner asked (paraphrased, the full text is in vault/requests/REQ-031.md)

In the 2008 subprime crisis, the story told in the film The Big Short, a few investors bet against the housing market and won, while most big banks, many officials and the public did not see the break coming, and the few who saw it were called fools. The owner wants the stack to find that kind of early signal as often as sound methods allow. The creative and curiosity seats were added for this reason: to make the stack connect more than it did.

The owner proposed one route and asked for the Desk's own routes first:
- find up to 300 world-class experts, self-taught ones included, in prediction math, forecasting theory and hedge fund math
- then map the proven math of the last 20 years, judge which results could become working theories, and give the Desk's reasoning a set of working math and physics tools beside its judgment

## 2. Where the stack stands, from its own record

What it has:
- Collection: deep collection and the search protocol (PLAN 8.8), the blocked-source route and the browse list (8.7).
- Judgment: the blind estimator, base rates, distributions for thresholds, failure paths for calls near the edges, dated belief records (8.9).
- Ideas: the Creative seat with 14 operators and 5 lenses, among them Minsky's financial instability and Borio's financial cycle (8.9.3), and the curiosity seat (8.10).
- Record: 70 scored predictions, Brier 0.131. The odds are honest (reliability 0.012) but separate what happens from what does not too weakly (resolution 0.125). All 16 calls at 80 or above happened (engine/scorecards/FORECAST_2026-12-25.md).

What is missing for the owner's goal:
1. No tested numbers for fragility. The crisis lenses are words, not gauges.
2. No list of who has a real record of calling breaks, and of who dissents today.
3. No method has been tested on past crises with the data as it was known at the time.
4. Most predictions are near-term events and data releases. None names a break with a clock and a window.
5. No guard against fooling ourselves when many theories are tried at once.

## 3. What the 2008 record suggests (to be checked in Phase 1)

This section is from the Desk's general knowledge and is not yet checked against the records. Phase 1 replaces it with sourced lines.

The few who won did not guess. They:
1. Read the raw material others skipped, such as loan-level pool data and bond prospectuses.
2. Found a clock: the dates when low starting rates on adjustable mortgages would reset higher.
3. Checked the models' assumptions. Ratings and prices assumed house prices would not fall across the whole country and that defaults would not move together.
4. Mapped who was paid to look away, such as lenders who sold the loans on and rating firms paid by the issuers.
5. Found a cheap way to be right: insurance on mortgage bonds that the market priced as very unlikely to pay.
6. Survived being early. Several lost money and investors for a year or more first.
7. Stood against a strong consensus and ridicule.

Most others failed through short data in their models, leverage, pay that rewarded volume, and herding. Officials largely described the problem as contained in early 2007. Some banks hedged early and most did not.

Two warnings for the Desk:
- Many people who bet against housing early gave up or lost before 2007. Looking only at the winners hides them (survivorship).
- Some famous crisis callers also called many crises that never came. So the Desk scores false alarms as hard as misses.

## 4. The plan

The Desk's own routes are the case file (Phase 1), the time machine test (Phase 4), the Fault Line seat with its clocks, tail gaps and dissent radar (Phase 5) and the false-find guard (Phases 4 and 6). The owner's route becomes the expert map (Phase 2) and the math and physics map (Phase 3), which feed the method library (Phase 4).

### Phase 1. The 2008 case file: who saw what, when, and from which data

Records to read:
- the Financial Crisis Inquiry Commission report (2011)
- the US Senate Permanent Subcommittee on Investigations report on the crisis (2011)
- the FOMC meeting transcripts for 2006 to 2008, released after five years
- official testimony and speeches of 2006 and 2007
- court and regulator filings, such as the SEC's 2010 case on a mortgage bond deal
- banks' own reports on their losses
- BIS annual reports for 2003 to 2007
- early public warnings by academics and investors, each with its date

The film is a drama with renamed people. The Desk uses it only as a map of real people to look up, from a legal copy if one is used at all. Unofficial copies of the script are not legal open sources.

Output: engine/CASE_2008.md, a dated table. For each signal it gives:
- the first date the public could see it
- who saw it and what data showed it
- who said the opposite

It answers the owner's question about officials and banks from the record. The table is also the test bank for Phase 4.

Size: about 30 records, 1 session.

### Phase 2. The expert map (up to 300 people)

Fields:
- F1. Forecasting science and judgment.
- F2. Crowds, prediction markets and ways to draw out hidden knowledge.
- F3. Crisis and bubble research and financial history.
- F4. Quantitative finance and risk: hedge fund math, tails, sizing, testing hygiene.
- F5. Complexity and statistical physics: networks and tipping points.
- F6. Machine and AI forecasting.
- A cross list of documented early callers: people who warned of a named crisis in public before it came, with the date, the data they used and their false alarms.

Entry rule:
- A person needs a public method and public evidence that it worked out of sample, such as a track record, a tournament result or a replicated test. Fame alone does not count.
- Self-taught people count when their record is public.
- Only people known through their public work are named (D-31-04).

Tiers:
- A (about 30): the key work read in full.
- B (about 100): the main result and method read.
- C (up to 170): listed with field and method, for later.

Each entry holds:
- the method in one line
- the evidence and the known failures
- what the Desk can borrow
- their current public view where it differs from the consensus (the dissent radar)

Where to find them:
- prize and fellowship lists
- the editorial boards and most-cited authors of the main forecasting and finance journals
- forecasting competition winners, such as the M competitions, public tournaments and benchmarks of AI forecasters
- crisis research groups at central banks and universities
- the Phase 1 case file

Output: vault/experts.jsonl, checked by a new tools/check_experts.py, and engine/EXPERTS.md.

Size: 2 sessions, or 1 with helpers.

### Phase 3. The math and physics map, 2006 to 2026

The net: every result on the main prize and landmark lists, plus the method papers the expert map points to. The lists are:
- the Fields, Abel, Breakthrough, Shaw and Wolf prizes
- the Nobel prizes in physics and economics
- the Turing award
- the main statistics and forecasting prizes

Hundreds of thousands of math papers came out in 20 years, so reading them all is impossible. The lists are the net, and every item on them gets a line.

The filter, three questions:
1. Could it change a probability the Desk gives?
2. Can the Desk get the data it needs, legally and free?
3. Is there evidence it works on real data out of sample?

Every item ends as KEEP (it goes to Phase 4) or DROP with the reason. Most pure math, such as results on prime numbers or sphere packing, will drop, and the map says so.

Candidate methods the Desk expects to test (to be checked, not yet facts):
- Scoring and calibration: strictly proper scoring rules, distribution-free prediction intervals (conformal prediction), forecast combination, making averaged odds more extreme.
- Hidden knowledge: the surprisingly popular answer and the Bayesian truth serum, which can find a right minority answer. Also prediction market math and its known biases.
- Crisis warning: crisis odds from fast credit growth together with fast asset price growth, the credit to GDP gap, growth at risk, credit market mood, the yield curve.
- Physics of tipping points: early warning signals before sudden shifts (rising autocorrelation and variance), bubble tests (the log-periodic power law), dragon kings, sound tests for power laws.
- Networks and contagion: how shocks spread through financial networks, and systemic risk measures built from public market data.
- Correlation: random matrix tools, the absorption ratio (how tightly markets move together) and turbulence measures.
- Events that set off more events: Hawkes processes.
- Runs: global games, which model when a bank run or a currency attack starts.
- Stories that spread: narrative economics and uncertainty indexes built from news text.
- Causes: invariant causal prediction and synthetic control.
- Guards: the probability of backtest overfitting, deflated scores, and false discovery control when many factors are tried.
- Sizing: the Kelly rule, used only to check how strongly an edge is stated, never as trading advice.

Output: engine/MATHMAP_2006-2026.md, with KEEP or DROP for every item.

Size: 1 to 2 sessions, or 1 with helpers.

### Phase 4. The method library and the time machine test

Each KEEP becomes a method card (engine/methods/M-xxx.md). The card says:
- what the method measures, in plain words
- its inputs and their sources
- its output: a warning level, an interval or a change in odds
- its evidence and how it fails

The time machine test:
- The method runs as code on data as it was known at the time, using dated vintages (for example from the St. Louis Fed's ALFRED archive).
- It runs across past episodes: 2000 to 2001, 2007 to 2009, the euro area in 2010 to 2012, the UK gilt crisis of 2022 and the US bank failures of 2023.
- It also runs across quiet years, to count false alarms. 2020 is a check that it should NOT have warned of, because the shock came from outside the financial system.
- It is scored on hits, false alarms, lead time and a proper score.

Rules of the test:
1. The test is written down before it runs.
2. The method is built on older years and judged on later years it never saw.
3. It must beat a simple benchmark by a margin set in advance.
4. Every method tried is counted, failures included, so the Desk does not mistake luck for skill.

The hindsight problem: Claude already knows how these crises ended. So tests on the past are always code on dated data, never Claude's judgment. Claude's own judgment is scored only on live predictions about events after its training.

Each method ends as one of:
- on trial
- in use
- failed (kept with its record)
- retired

Output: engine/methods/, tools/method_trial.py, and the scores in engine/scorecards/METHODS.md.

Size: 2 sessions.

### Phase 5. The Fault Line seat: the 2008 method as a working seat

A fault line is where pressure builds before an earthquake. This seat looks for them in money, debt and markets. It sits on the strong tier, on the same model as the main loop. It runs in every Full round, with a shorter pressure scan at every Desk round.

1. Pipes: where are debts and promises stretched? It reads primary records for households, companies, banks, other lenders, governments and crypto.
2. Clock: the dated triggers for each one, such as debts coming due, rate resets, refinancing needs and legal deadlines.
3. Other side: who is paid to look away, who takes the loss if it breaks, and who is the backstop.
4. Gauges: the methods in use from the library.
5. Price check: the odds that markets give, from prediction markets, option prices and credit spreads, against the Desk's own number. It lists two kinds of gap:
   - the cheapest tails: the market calls them very unlikely, and the Desk's evidence says they are much likelier
   - the fears that the evidence does not support
6. Consensus heat: how one-sided is the view, and which experts with a real record dissent now? As a trial, the blind estimator helpers also say what they think the others will answer, so the surprisingly popular method can pick out a right minority.
7. Output: the fault line list (top 5 to 10). Each line holds:
   - the crack in plain words and its clock
   - odds for each quarter ahead, and evidence for and against
   - what would prove the Desk wrong
   - registered predictions with windows

   Tripwires go to the Sentinel tables, and the gauges feed the scenario number for a disorderly reset (15 today).

### Phase 6. Wiring

New rules, adopted only on the owner's yes after the pilot:
- R-AS-OF: a test of a method on the past uses only data as known then, runs as code, and names the data dates.
- R-METHOD-BAR: a method is used only after a test written in advance, on years it never saw, beats a simple benchmark by the set margin. Every method tried is counted.
- R-CLOCK: a prediction about a break names its trigger and its window, with odds per quarter, so being early is scored and not hidden.
- R-TAIL-GAP: every Full round lists the biggest gaps in the tails between the Desk's odds and the market's, each with a reason.
- R-DISSENT-RECORD: a dissenting expert's view reaches the court with their record, hits and false alarms both, never on fame alone.
- R-FALSE-ALARM: warnings are scored like predictions, so crying wolf costs points.

Tools:
- tools/check_experts.py
- tools/method_trial.py
- tools/fault_scan.py (the gauge board)
- tools/hazard.py (turns odds per quarter into odds over a window)

Site: a Fault lines panel on the Desk with cracks, clocks and odds, plus the method library and the expert map in the AI pack. Information, not instruction.

Plan and roles: PLAN section 8.11, a round log entry, and a role card in engine/ROLES.md.

### Phase 7. Pilot and measure

One Full round on today's fault lines, with the new seat and the methods in use. Lines the seat may choose from:
- private credit
- the plumbing of the US Treasury market
- Japan's interest rates and the yen
- China's property sector and local government debt
- commercial property debts coming due
- the money behind the AI build-out
- crypto leverage

Its predictions are registered with windows and odds per quarter.

What is measured:
- At once: fault lines with a dated clock, tail gaps found, predictions registered.
- After 30 of the new predictions resolve:
  - resolution above 0.125 with reliability kept near 0.012
  - the score on calls near the edges
  - false alarms per warning

## 5. Order, size and cost

Order: Phase 1, then Phases 2 and 3 side by side, then 4, 5, 6 and 7. About 8 sessions in all.

Cost: at the list rate the Desk uses in its logs, recent sessions cost 6 to 30 dollars each. The whole program is roughly 120 to 250 dollars, an estimate.

Helpers: they can run the two wide scans (Phases 2 and 3) side by side. That is faster but costs more, and it is the owner's choice. Checking helpers stay on the same model at high effort or above (R-CHECKER-SEAT).

## 6. Honest limits

- No method times crises reliably. The aim is earlier, honest odds with clocks, scored so that misses and false alarms both count.
- More theories mean more false finds. The bar in Phase 4 is the price of a 300-person, 20-year scan.
- Claude cannot test its own judgment on the past, because it knows how the past ended.
- The Desk gives information, not trades.

## 7. What the owner decides

1. Go ahead with the plan as written, or first run a quick pilot of the Fault Line seat on a few well-known gauges, then the big scans.
2. Helpers for the two wide scans: yes or no.
3. Put the expert map and method library on the public site, or keep them in the Vault only.
