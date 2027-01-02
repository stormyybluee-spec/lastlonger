# C-E: curiosity sweep, reader E (forecaster and philosopher of evidence)

Written 2026-12-23 for REQ-010. My lens: superforecasting, base rates, scenario planning, Bayesian updating, how institutions fool themselves, unknown unknowns, and the long record of failed predictions about money (gold bugs, dollar collapse calls, Bitcoin targets). These are questions and priors, not findings. Not advice.

## 0. What I read, and what surprised me

**Read.** REPORT.md (all rounds). PLAN.md sections 2 to 2D, 3, 4.1 to 4.8, 5.1 to 5.8, 8.6, 8.7 and 9. site/ai/intelligence.md (the Desk, thesis cards Da, Db, Dc, Dd). round3/scen.json. round1/debates/Db-us-strategy-reserves.md section 6.3 (the scenario definitions and the second table) and Da-energy-money.md (Da-03, Da-04). round5/DEBATE_R5.md sections 4 and 5 (odds and the conditionals C1 to C11). round20/DEBATE_R20.md (odds ruling, debt limit). round24/REDTEAM_R24.md (RT-04 to RT-08). round25/DEBATE_R25.md. Every prereg.json (round5, round20, round21, round23, round24, round25, 127 items) and the output of `python3 -I tools/score_prereg.py .`. engine/BASE_RATES.md, engine/AI_BRIEF.md, engine/SOURCES.md. vault/INDEX.md and all 32 rows of vault/decisions.jsonl. round10/DEBATE_R10.md and the 14 hole files in round10/holes/. site/ai/landscape/ls-12.md (fork points). Searches with tools/ask_vault.py and grep over claims.json (2,826 claims) for each gap below.

**Three things that surprised me most.**

1. **The headline odds have never moved.** H0 (now to 2028) has read 62/15/1/22 since Round 1 on 2026-10-22. Six rounds of rulings kept it (DEBATE_R3 section 4, DEBATE_R5 section 4, DEBATE_R20 line 18, and Rounds 24 and 25 made no scenario ruling at all). In that time: a US blockade of Iran with Iranian sea exports at zero, attacks on Saudi energy sites, two Fed hikes, a Fed that restarted bill buying in the same week it hiked (RT-04, Round 24), a Democratic Congress facing a debt limit about $0.3T away, and US licences now deciding who may use top AI chips in Malaysia. Every ruling says the evidence "roughly cancels". That may be true. But a process in which it is always true is a process that cannot move.

2. **The Desk's skill is almost all on easy items.** I split the 58 scored predictions myself. The 27 items the Desk put under 20% or at 80% and above have a Brier score of 0.014 (all 14 low ones came out no, all 13 high ones came out yes). The 31 items between 20% and 79% have a Brier score of 0.220, against 0.250 for a coin flip. So on the questions that were truly uncertain, the Desk has barely beaten a coin so far (small sample, n = 31). The scenario odds are exactly that kind of question, and they are never scored.

3. **The Desk has no base rates for its own forecast class.** engine/BASE_RATES.md is a careful table of secrets that later came out. There is no table for monetary regime breaks, reserve currency handovers, or how often famous calls of dollar collapse, a return to gold or a Bitcoin takeover came true. Also: 125 of the 127 predictions resolve by the end of 2027, two in 2028, none later, and none on the S1 to S4 label itself. The Desk writes odds to 2050 and checks itself to 2027.

## 1. Candidate questions

### Q1. In January 2029, how exactly will anyone decide whether S1, S2, S3 or S4 described the world at the end of 2028?

- **Why it pulls.** A forecast that cannot be scored is an opinion with a number on it. Tetlock's first rule for forecasting tournaments is a resolution rule written before the event. The Desk's central question (who replaces money's base, and what happens to the dollar) is carried by these four numbers, so if they cannot be scored, the Desk cannot learn on the question that matters most. The definitions also overlap: Db-09 says "S1 plumbing can be the tool of S4 repression", and ls-12 says an S4 for a household is "several years of prices rising faster than pay", which could happen inside S1 too.
- **Gap proof.** Definitions in round1/debates/Db-us-strategy-reserves.md section 6.3 are words only ("best describe the system", "a new arrangement follows"). Card Db-09 is graded Speculative 50 by the Desk itself. No prereg item names a scenario (I checked all 127). ls-12 lists tripwires toward each scenario but they move nothing and resolve nothing. Status: **untouched**.
- **First guess.** About 70% that two careful judges given the same 2028 facts would pick different labels if a mild repression episode happens. That would change if the Desk wrote a numeric rubric (for example: S4 needs at least one of a named Fed yield target, core inflation above 5% for 24 months, a failed or badly tailed auction, or a foreign official sale above a set size in six months, AND a new named arrangement).
- **How to answer.** Write the rubric now, have two blind agents apply it to the 2026 record, and measure their agreement. Checkable in 2027: yes, it is a writing and test task.
- **Type.** Never asked.

### Q2. If you apply the Desk's own S1 to S4 definitions to every two-year window from 1971 to 2025, how often would S4 have been the right label?

- **Why it pulls.** This is the outside view for the Desk's most important number. S4 at 22 for 2028 means "roughly one chance in five that a disorderly reset is the best description in two years". History can say whether that is high, low or about right for the US, once the definition is fixed. The answer also shows how much of the number comes from an unwritten definition rather than from evidence.
- **Gap proof.** engine/BASE_RATES.md has no regime-break rows. The Db historian table (Db file, around line 82 to 92) lists 1933, 1971 and 2008 to 2020 and concludes "every reserve transition took decades", but never counts windows. Claims R4A-16 and R4A-17 give the sterling to dollar timeline only. A further oddity: Db-09's second table puts "S4 episode occurs" by 2028 at 30, while the dominant-regime S4 is 22. That implies about 73% of S4 episodes become the system's best description within two years, while the same text calls a reset within two years "a tail event". Status: **touched but thin**, and the internal arithmetic is **answered but I doubt it**.
- **First guess.** With a strict reading (a crisis AND a new arrangement), about 2 or 3 of 27 windows (1971 to 1973, 1979 to 1981, perhaps 2008 to 2009), so about 10%. With a loose reading (overt repression or inflation well above target for years), 8 to 10 windows (1973 to 1981, 2008 to 2009, 2020 to 2023), so 30 to 35%. The Desk's 22 sits between, which tells me the number depends on wording more than on data. Being shown a clear rubric that gives 20% to 25% on history would change my mind.
- **How to answer.** Fed, BLS and Treasury histories, the 1978 foreign-currency "Carter bonds", Volcker 1979, QE 2008 and 2020. Pure archive work, checkable now.
- **Type.** Never asked.

### Q3. Are the 2028 odds unchanged since October because the evidence truly cancels, or because the Desk's process has no way to move them?

- **Why it pulls.** Good forecasters update often and in small steps. Institutions tend to update rarely and in jumps, usually after being embarrassed. Two mechanisms on this Desk push toward stickiness. First, the conditional rules C1 to C11 (DEBATE_R5 section 5) were written in October around October's risks: France spreads, a Fed yield accord, a Gulf dollar line, FIMA, COFER. None was written for the risks that grew since: the Iran blockade (Polymarket puts Hormuz back to normal by 31 March 2027 at 7%, Vault row P24-079), the debt limit (DEBATE_R20), AI credit (CoreWeave default before 2028 at 19.5%, P25-011), or a Fed that hikes and buys bills at once (RT-04, Round 24). Second, no bookkeeping for forks that passed. By conservation of expected evidence, if a lapse of China's export truce would have moved 2 points to S4 and the Desk gave a lapse 12%, then the extension (P5-29 to P5-32, all scored) should have moved roughly 0.3 points toward S1. France never closing above 150bp (P5-62 scored no) should have done the same. The Hormuz fork breaking toward S4 should have pushed the other way. None of this was booked.
- **Gap proof.** DEBATE_R20 line 18: "one month is not a trend ... so the odds stay". DEBATE_R5: "Four of five lanes proposed no change". Rounds 24 and 25 make no scenario ruling (grep of DEBATE_R24 for "scenario" finds nothing). ls-12 still lists the 10 November 2026 fork as future. Status: **answered but I doubt it**.
- **First guess.** 60% that a blind re-estimate lands within 3 points of 62/15/1/22, so the level may be fine. 80% that the process is sticky by design. What would change my mind: three blind agents, given only Round 24 facts, all landing near 22 for S4.
- **How to answer.** (a) A blind re-estimate by three independent agents who never see the current odds. (b) A fork ledger: every fork that passed, its prior odds and its implied small move, summed. (c) New conditionals for the blockade, the debt limit, AI credit and Fed bill buying. Checkable now.
- **Type.** Never asked.

### Q4. Is there a fifth future the four scenarios cannot name: the dollar stays on top, but only for countries and firms the US approves (a "club dollar")?

- **Why it pulls.** S1 treats dollar dominance as one thing. But an open dollar and a dollar you must be approved to use give very different winners and losers, and that difference matters most for a country like Malaysia. The Desk's own evidence points this way: the dollar framed as access that is "no longer unconditional" (Db-07), the Gulf line with non-monetary conditions (C8), the US licence rule for data centres serving China-headquartered firms that reaches Malaysia (D-25-04, card R25-5), and the AI chip licence rule (Round 23). The S2 split into gold or Bitcoin (S2a) and multipolar fiat (S2b) does not capture it either, because in a club dollar the dollar gets stronger, not weaker.
- **Gap proof.** No scenario or sub-scenario covers it. Scenario definitions in Db section 6.3. The pieces exist as cards but are never added up as a regime. Status: **touched but thin**.
- **First guess.** 55% that by 2030 at least one new US dollar or compute access instrument explicitly ties access for a Southeast Asian state to non-monetary conditions (chips, China ties, reporting). If the GENIUS comparability findings and swap lines end up unconditional and broad, I would drop this.
- **How to answer.** Count conditional access instruments per year from 2015 to 2027: swap lines with conditions, chip and data-centre licences, sanctions reach, stablecoin comparability findings. Then ask whether S1 should split into S1a (open) and S1b (club), each with its own odds. Partly checkable in 2027.
- **Type.** Never asked.

### Q5. What happens to the dollar, to the price of compute and to Malaysia's chip boom if there is a blockade or war around Taiwan before 2035?

- **Why it pulls.** This is the clearest unknown unknown missing from the stack, and it hits all four scenarios at once. Compute (the base of the S3 idea and of the watt-dollar thesis) depends on chips made and packaged mostly in Taiwan (red team RT-12, Round 25). A conflict could freeze reserves (the C4 trigger), split payment rails, and hit Malaysia, whose November exports rose 75.4% on AI chips (Round 24). The 2022 freeze of Russia's reserves is the nearest natural experiment, and my memory (to verify) is that central bank gold buying roughly doubled that year. So the counter-intuitive guess is: a war would lift the dollar in the short run (flight to safety, S1) and push the neutral layer in the long run (S2a).
- **Gap proof.** claims.json has 9 claims naming Taiwan, all history (R17B-31 to R17B-36, ITRI and TSMC). None on conflict, sanctions or chip supply loss. Status: **untouched**.
- **First guess.** A blockade, quarantine or war around Taiwan by 2035: 10% to 20%, my own unanchored prior. Conditional on it, the dollar index up in the first six months: 75%. The Desk should replace my number with a market or expert panel figure where one exists.
- **How to answer.** A what-if round (like round3/decode/WIF-whatif.md) with balance sheets for China's Treasury holdings, TSMC supply, Malaysian assembly and test, and the 2022 Russia case as precedent. Prediction market odds where they exceed the $1M rule (PLAN 4.1c). Checkable in 2027 as a model, not as an event.
- **Type.** Never asked.

### Q6. What single event in the next ten years would most embarrass the Desk, and is it more likely to be a crash or a boom?

- **Why it pulls.** The history of forecasts about money is a graveyard of crisis calls: gold bugs after the 1980 peak, the "dollar crisis" calls of 1987 and 2004 to 2008, forecasts that the euro would overtake the dollar, the BRICS currency of 2023, Bitcoin price targets. The Desk is careful, but its sources lean the same way (Mallers, Dixon, Saylor and owner pastes), and it puts S4 at 30 to 31 for 2028 to 2050. My candidate for the most embarrassing outcome is boring and good: AI lifts US productivity, real growth stays above 3% for five years, the debt ratio falls, and no S4 ever comes. The Desk lists "productivity above 3% without rising real rates" as an S1 signal (ls-12) but has never put a number on it. The second candidate is a sudden shock the stack never models (Q5).
- **Gap proof.** No prediction on productivity, the debt ratio or growth past 2028 (all 127 checked). Dc-03 (AI fixes the debt only if spending and real rates do not rise with growth, 75) is a conditional, not a forecast. ls-12's fork table has no upside fork. Status: **untouched**.
- **First guess.** US federal debt held by the public lower as a share of GDP in 2035 than in 2026: 15% to 20%. A dated CBO path that shows a falling ratio with AI growth would raise it.
- **How to answer.** Register long-dated predictions now against CBO series (debt ratio, net interest share of receipts, productivity), scored in 2030 and 2035. Write a pre-mortem for the core answer (confidence 65): "It is 2036 and the core answer was wrong. Why?" Checkable now as a register, resolving later.
- **Type.** Never asked.

### Q7. How often have famous public predictions of dollar collapse, a return to gold or a Bitcoin takeover come true, and does the Desk lean on forecasters who are usually wrong?

- **Why it pulls.** The owner's own beliefs came from this genre (PLAN section 3: gold times 10, Bitcoin times 10, printing "maxed out"). A scored record of the genre is the fairest way to show which voices to weigh, without calling anyone wrong in advance. The honest pattern may be "slow erosion right, collapse wrong": the dollar's reserve share did fall from about 71% to 56.70% (Round 4), while every dated collapse call I know of has missed.
- **Gap proof.** claims.json has zero claims containing "dollar collapse" or "hyperbitcoinization". engine/SOURCES.md has only 9 cards, and the "record on dated calls" field is empty for two of the three named commentators: Dixon "Not yet scored", Mallers "to fill". Status: **untouched**.
- **First guess.** Under 5% of dated public calls of "the dollar loses its top reserve role by year X" made since 1971 have come true (so far none). For dated Bitcoin price targets, I would guess under 20% hit on time. A dataset showing a better record would change my mind.
- **How to answer.** Build a table of about 50 dated public calls (author, date, claim, deadline, outcome), add it as section E of engine/BASE_RATES.md, and fill the empty source cards. Checkable now.
- **Type.** Never asked.

### Q8. Are the Desk's guesses about hidden things right as often as its own grades say (I1 at 80%, I2 at 60%, I3 at 45%, I4 at 30%)?

- **Why it pulls.** Unseen mode (PLAN 4.7) is the Desk's answer to the owner's point that secrets exist. Its caps are starting values to be "reset from the inference scorecard once 20 links have been scored". If nobody scores the links, Unseen mode becomes a confident story engine, which is the exact failure Case 3 warned against.
- **Gap proof.** "Inference scorecard" appears only in PLAN.md and the method page, never as a file. Of the 14 hole files in round10/holes/, most links have no reveal date. H1-02 and H4 links have reveal text but no dates ("No date" in H4-01). There is no round10/PATCHES.md. Status: **untouched in practice**.
- **First guess.** The I1 and I2 links are overconfident by 10 to 20 points, because structural reasoning about intent usually is. Twenty scored links near the caps would change my mind.
- **How to answer.** Give every link in the 14 holes a dated reveal (for example Aramco's 2026 annual report in March 2027, the monthly SWIFT tracker, China customs by origin), then score them as they land. Partly checkable in 2027.
- **Type.** Answered but should be reopened (the rule exists, the practice does not).

### Q9. Is AI getting more work out of each unit of electricity fast enough that power stops being the main limit?

- **Why it pulls.** The core answer ("energy is replacing gold's old job", confidence 65) rests on card Da-03, "energy is the binding real constraint", Confirmed 80. If efficiency (better chips, smaller models, smarter software) grows faster than power use, output stops scaling with watts, and the watt-dollar thesis weakens. This is the "physics" claim most open to a physics test. For Malaysia it decides whether Johor's data-centre power build (the RM89.64 per kilowatt connected load charge, D-25-03) is a lasting asset or an over-build.
- **Gap proof.** Da file line 152 says Altman's convergence test (price per token against price per MWh) was "L7 not run". claims.json has no series on tokens per kWh or compute per watt (zero hits for "per watt" and "energy per"). Da-03's own gaps list says "share of AI build delays attributed to power versus chips" is missing. Status: **touched but thin**, and **answered but I doubt it** for H1.
- **First guess.** 55% that from 2026 to 2030 the price of a fixed-quality AI task falls more than tenfold while data-centre electricity use grows less than threefold, which would mean efficiency, not watts, drives most output growth. A PJM capacity auction that again clears at the cap with a larger shortfall would push me toward the Desk.
- **How to answer.** Price per token at fixed benchmark quality (public trackers such as Epoch AI), IEA and EIA data-centre electricity, PJM capacity auctions, and run the price-per-token against price-per-MWh test. Checkable in 2027.
- **Type.** Asked by the owner (Elon's "energy is the new currency", PLAN section 3) but answered weakly on this point.

### Q10. When will the US hit its $41.1 trillion debt limit, and could a split Congress turn it into the first real S4 test in 2027?

- **Why it pulls.** This is the highest value of information question I found for the next twelve months. A debt-limit standoff is one of the few near-term events that could produce the S4 marks the Desk names (a payment scare, a failed or distorted auction, a bill market break) inside H0. It also tests the Desk's captive demand thesis (Db-01): stablecoin reserves must sit in short bills from 18 January 2027, the same bills a standoff would disrupt.
- **Gap proof.** DEBATE_R20 reports total debt at $40.79T against the $41.1T limit (24 November) and court item 9 says "Consider a dated prediction on it". No prediction was registered (no prereg item mentions the limit). No conditional rule covers it. Status: **touched but thin**.
- **First guess.** Treasury starts special accounting steps in the first half of 2027: about 70%. A missed payment on any Treasury security before 2029: under 3%. A standoff that lifts the yield of bills maturing near the X-date at least 50bp above nearby bills: about 25%. A clean early increase or suspension would lower these.
- **How to answer.** Treasury's Monthly Statement of the Public Debt, Treasury letters to Congress on extraordinary measures, bill yields around the X-date. Fully checkable in 2027.
- **Type.** Asked by the Desk's own court, unanswered.

### Q11. For a Malaysian saver, what would each of S1, S2, S3 and S4 actually mean for the ringgit, EPF savings and jobs?

- **Why it pulls.** Lens 1 says Malaysia is always a row (PLAN 4.8), and the owner and readers live there. But the scenario odds are US-centred and the "What it means" table in ls-12 speaks to American households (fixed-rate mortgages, zoning votes). A Malaysian reader cannot act on "S4 at 22" without knowing whether S4 is good or bad for the ringgit. History hints it is not obvious: the ringgit was floated in 1973 during a US inflation decade (R14A-23), and Malaysia kept prices calmer than the West in 2022 (Round 18).
- **Gap proof.** ls-12 contains no mention of Malaysia, the ringgit or EPF (grep finds none). Malaysia material is rich elsewhere (202 claims) but never tied to the scenario table. Status: **touched but thin**.
- **First guess.** Under S4-lite (US prices rising faster than US savings rates for years), 60% that the ringgit gains against the US dollar over the episode, and that EPF's overseas assets (about 39%, PLAN round log) lose in ringgit terms. A Taiwan-type shock (Q5) would be the worst case for Malaysian jobs.
- **How to answer.** Map analog periods (1971 to 1973, 1979 to 1981, 1997 to 1998, 2008, 2022) to USD/MYR, Malaysian inflation and EPF real dividends, then write one Malaysia line per scenario. Checkable now.
- **Type.** Asked by the owner in spirit (Malaysia always a row), unanswered for the scenarios.

### Q12. Is the Desk studying what matters most for its odds, or mostly what happened to be pasted into it?

- **Why it pulls.** Institutions fool themselves less by lying than by choosing what to look at. Most Desk rounds began from material the owner shared: Mallers (Round 0), Dixon (Round 10), a talk on a fourth sector (Round 21), White House transcripts (Round 24), an X post and an investor article (Round 25). Round 23 found the Desk "had not" tracked the autumn trade talks until the owner asked. Pasted material is vivid and leans to crisis and to intrigue. A value of information agenda would ask "which unknown, if answered, would move the scenario odds most?" and might pick dull items (the debt limit, Japan's holdings, US productivity data).
- **Gap proof.** REPORT.md round paragraphs show the origins. The weekly refresh and the Sentinel task are "not yet created" (PLAN 5.4 and 9). No file ranks open questions by how much they would move the odds. Status: **untouched**.
- **First guess.** 70% that a ranking by value of information would put at least three of its top five items outside anything the owner has pasted so far.
- **How to answer.** Tag each round by origin (owner paste, Desk schedule, scorekeeper). Then, for each open question, write the odds move if it breaks each way and its probability, and rank by expected absolute move. Checkable now.
- **Type.** Never asked.

## 2. My top 3, ranked

1. **Q1 with Q2 (write the resolution rule for S1 to S4, then test it on 1971 to 2025).** Without it the Desk's most important numbers can never be scored, and the retro test shows whether 22 is evidence or wording.
2. **Q3 (calibration or inertia).** The 2028 odds have not moved through a war, two hikes and a new Congress, and the Desk's skill on uncertain items (Brier 0.220 on 31 items, coin flip 0.250) is not yet shown, so a blind re-estimate and a fork ledger are the cheapest honest check.
3. **Q10 (the debt limit in 2027).** It has the highest value of information in the next year, it is the one near-term path to a real S4 test that the Desk's own court flagged, and it resolves cleanly from Treasury data.
