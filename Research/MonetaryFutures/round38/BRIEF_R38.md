# Round 38 brief: the storyline forecast, issue 1 (plan)

Written 2 January 2027 by the Desk, on the owner's go (REQ-040, kept word for word in vault/requests/REQ-040.md). The design is the proposal of REQ-036 (engine/PROPOSAL_2027-01-02_FORECAST.md), which becomes plan version 7.1 (PLAN.md section 8.11). Tier: Full. Not financial advice.

## 1. What issue 1 is

- A prediction section on the quarter page, under a new Prediction view, picked with the same quarter menu as the progress log.
- One voice, in plain English for 18-year-old readers with English as a second language, told like a film in three acts.
- Frozen on 31 December 2026. It looks at January to December 2027.
- Act 1 runs to 31 March 2027, Act 2 to 30 June 2027 (the 6-month horizon) and Act 3 to 31 December 2027 (the 12-month horizon).
- Thirteen sections: the twelve industries and geopolitics. Before them, "The great game" tells the whole story in one breath. After them, "The scoreboard" lists every call.
- "Previously on", the scorecard of the last issue, starts with issue 2.

## 2. The Desk's choices on the owner's open points (proposal section 13)

The owner left these to the Desk. Each one is easy to change for issue 2.

| Point | Choice for issue 1 |
|---|---|
| Go or wait | Go (REQ-040) |
| Horizons | Quarter ends: 30 June 2027 and 31 December 2027 |
| Calls per theme | Seven registered calls per theme, 91 in all (section 4) |
| News accounts for thin themes | None added. Thin themes lean on records |
| Replay test | Not run for issue 1. It can run beside issue 2 |
| Drafts for X | None unless the owner asks |
| Plain against expert prompts | Not measured in issue 1 |

## 3. How the X headline timeline is used

The owner left this to the Desk too. The timeline is what the public was told happened. It is used three ways, and never as evidence:
1. The signal seat counts attention per theme per week, scaled by each account's usual volume, and flags jumps, spread across accounts and new words (tools/x_signal.py).
2. The originality test. A twist counts as an original insight only if its core claim is absent from the timeline up to 31 December 2026, it rests on records the headlines did not dissect, and it moves a number by 15 points or more against the market or the consensus (R-ORIGINAL).
3. The crowd lens reads the attention counts, to ask how the narrative itself may change what it describes.

Headline text stays out of the repository. Only counts and test results appear in the round's files and on the page.

## 4. What gets registered (seven calls per theme)

| Slot | Id | What | Due |
|---|---|---|---|
| 01 | P38-t01 | Waypoint: what the main storyline says we should see by then | 31 March 2027 |
| 02, 03 | P38-t02, P38-t03 | Two calls for the 6-month horizon | by 30 June 2027 |
| 04 | P38-t04 | The twist: the bold call with its chain of logic and its math | by 30 June or 31 December 2027 |
| 05 | P38-t05 | Ending A, the main storyline | 31 December 2027 |
| 06, 07 | P38-t06, P38-t07 | Endings B and C, the two other endings | 31 December 2027 |

"t" is the theme number from 1 to 13, so P38-501 is the energy waypoint and P38-1305 is the main geopolitics ending. The three endings of a theme are one question with three answers that cannot both happen and that cover every case, so their numbers add up to 100.

Theme numbers and lane letters:

| t | Theme | Lane |
|---|---|---|
| 1 | Financial services and insurance | R38A |
| 2 | Retail and e-commerce | R38B |
| 3 | Healthcare and medicine | R38C |
| 4 | Construction and real estate | R38D |
| 5 | Energy (oil, gas and power) | R38E |
| 6 | Cars and mobility | R38F |
| 7 | Information technology and AI | R38G |
| 8 | Food, drink and farming | R38H |
| 9 | Manufacturing and heavy industry | R38I |
| 10 | Telecoms | R38J |
| 11 | Logistics, shipping and supply chains | R38K |
| 12 | Travel, tourism and hospitality | R38L |
| 13 | Geopolitics (the great game) | R38M |

## 5. The run, step by step

1. **Freeze** (main loop, scripts). A pack for each theme from the Vault: checked claims and cards, the Round 37 readings, the Desk's open questions in the theme (their words and dates, without the Desk's odds), the Landscape without odds, and a 12-month calendar of forcing events. Nothing dated after 31 December 2026 goes in, except the Round 37 reads of December data made on 1 and 2 January 2027, which are marked.
2. **Signal seat and dot-finder** (scripts). tools/x_signal.py for the attention counts. tools/dot_finder.py for bridges in the Vault graph, inputs shared by three or more themes, and topics where records move while headlines stay flat, or the other way round. Output: 20 to 40 candidate dots.
3. **Creative seat, pass C1** (one helper) on this brief, before the experts. Its leads go to the experts as questions to test.
4. **Thirteen theme experts** (helpers, in waves of three, PLAN 6.4b). Each gets the shared contract and its own prompt (proposal 15.0 to 15.13), its pack, its dots and the signal counts. Each writes: the decider map, the leverage map, the escalation ladders with capability ceilings and rule prices, the three acts, the twist with its chain, three endings, signposts, the seven calls with their resolution rules, a claims table of every fact it used (lane R38A to R38M), the records it read, and a blind file with its own number for each call, written before it sees any market or Desk number. The geopolitics expert also writes the follow-through table: every aim or threat the US government stated since January 2025, whether it became action, and how fast.
5. **Three blind seats** (helpers, one wave). The seven lenses of the proposal, grouped so each seat has one way of seeing. They price all 91 calls without seeing the experts' work, the Desk's odds or any market.
   - Seat 1, deciders: game theory and the politics of survival.
   - Seat 2, mechanics: flows and chokepoints, balance sheets and physical limits.
   - Seat 3, outside view: history and base rates, and the crowd (it reads the signal counts).
6. **Creative seat, pass C2** (the same helper) on the experts' claims tables, before the court.
7. **Curiosity seat**: checkpoint 1 after the first wave of experts, checkpoint 2 before the court (tools/curiosity_watch.py).
8. **Court** (main loop). The pool is the average of the log odds of the expert and the three seats. For endings, each seat's three numbers are scaled to 100 first, the log odds are averaged, and the result is scaled back to 100. Then the markets are read, then the final numbers are written. A final number 15 points or more from the pool gets a written reason. A gap of 10 points or more from a market gets a why_differ line (R-DISAGREE). Every chain shows its math. A chain whose product is under 50 is never called likely.
9. **Red team** (one helper, then the main loop). A pre-mortem ("twelve months on, this was wrong: why?"), fairness to every leader, people and faith, hindsight (nothing dated after the freeze), "story too good" (a chain of four or more links called likely goes back), and house style.
10. **Register, then publish.** The blind files and prereg.json are committed before the page goes live. The commit time is the public timestamp.
11. **Build.** The Prediction view on the quarter page (round38/storyline.json, tools/build_site.py), the Vault, the quarter log, the AI pack, the round gate with a new storyline check.

## 6. Rules for this issue (plan version 7.1, PLAN 8.11)

- R-STORY-REG: every line about the future on the page points to a registered call, or sits in a box marked "view, not scored".
- R-CHAIN: every bold call lists its links with the odds of each, given the one before, and the product.
- R-ENDINGS: each theme has a main storyline and two other endings that cannot both happen, cover every case and add up to 100, with signposts.
- R-WAYPOINT: each storyline registers a dated waypoint that is scored before its endings.
- R-DECIDER-TAG: each call is tagged decider-driven or crowd-driven.
- R-ORIGINAL: a twist is marked as an original insight only if it passes the three tests of section 3.
- R-NARRATIVE-BASELINE: the X headline timeline is a record of the public narrative, never evidence, and its text stays out of the repository.

The rules of versions 6.1 and 6.2 still apply: a blind number first, a distribution for every threshold on a number, failure paths for every call at 75 or above or 25 or below, a belief record for every call due within 120 days, the Creative seat and the curiosity seat.

## 7. Helpers and budgets

| Helper | Runs | Searches each | Sees | Never sees |
|---|---|---|---|---|
| Creative seat | C1 and C2 | 8 | This brief, the packs, the experts' claims tables (C2) | Any odds |
| Theme experts | 13 | 15 (geopolitics 25) | Its pack, its dots, the signal counts, its prompt | Markets, the Desk's odds, other experts |
| Blind seats | 3 | 10 | The 91 questions, the shared facts, its lens cards | The experts' work, the Desk's odds, markets |
| Red team | 1 | 5 | The draft page, prereg.json, the court file | Nothing is hidden |

All helpers run on the main loop's model. Waves of at most three at once. Each helper saves the records it relies on and writes its files section by section, so a stopped helper can be resumed.

## 8. Honest limits for issue 1

- The Desk's record is weakest in the middle range, where storylines live, and no call of 3 months or longer has been scored yet.
- Healthcare, cars, food, retail and travel are thin in the Desk's records and in the headline accounts. Their experts lean on public records found in this round.
- The model the Desk runs on was trained on data up to June 2026. Everything after that comes from the Desk's dated records and records read in this round, never from memory.
- Ninety-one calls is a lot. The scoreboard will show if quality drops, and issue 2 can cut the number.

## 9. Files

round38/: ROUND.json, BRIEF_R38.md (this file), freeze/ (the packs), signal/ (counts only), DOTS_R38.md, CREATIVE_R38.json, experts/ (thirteen drafts), blind/ (thirteen expert files), seats/ (three seat files), lanes/ (R38A to R38M claims tables), records/ (with INDEX.json and checksums), COURT_R38.md, prereg.json, storyline.json, VERIFY_R38.md, REDTEAM_R38.md.
