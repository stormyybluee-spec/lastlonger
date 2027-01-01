# Proposal (2 January 2027, revised the same night): the storyline forecast, one layer on the Desk (REQ-036)

Nothing here is in force yet. The owner agreed in words to build on the Desk rather than as a second stack (2 January 2027, 03:22 in Malaysia). The rest waits for the owner's go. If the owner says go, this becomes plan version 7.1.

## 1. What the owner asked (paraphrased, the full text of both messages is in vault/requests/REQ-036.md)

- A prediction section on the quarter page, under its Prediction view, picked with the same quarter dropdown as the progress log.
- Two horizons: what the next 6 months will look like, and what the next 12 months will look like.
- Written like the Landscape, but in one voice, with no government, business or retail views.
- Made at each quarter's end. It absorbs the Evidence Desk, the Landscape and the X headline timeline, and narrates twelve industries and geopolitical tension like a film's storyline.
- A round of niche experts behind it.
- Entertaining on the surface, but with money down the line: a reputation at stake on every call.
- Every bold call explains its chain of logic, layer by layer, so a reader sees the dots it connects.
- The owner's example: US moves on Greenland, Iran, Venezuela and Cuba, and China's position, read as a contest over bargaining chips that many people misread.
- Twelve industries plus geopolitics: financial services and insurance, retail and e-commerce, healthcare and medicine, construction and real estate, energy, cars and mobility, IT and AI, food and farming, manufacturing and heavy industry, telecoms, logistics and shipping, travel and tourism.
- Original insights that could build an audience on X, and get better each quarter.
- The owner's steer (third message): forecast the deciders, not consensus opinion. Many economists lack the information a president has, the safe consensus route would have missed moves such as Greenland and Venezuela, and most of the twelve industries are decided by businesses and governments rather than by voters or retail choices.
- The owner's fourth message: push each question to the extreme edge of what is possible, step by step, so the stack must search wider. For governments and large firms some rules are a cost rather than a limit (they can pay fines, fight in court, lobby and reach the media), and some rules are set among themselves out of public view. The experts need intelligence-grade reasoning and creative thinking to build each case.

## 2. Where the stack stands, from its own record

From engine/scorecards/FORECAST_2026-12-31.md (every number computed by tools/forecast_diag.py):

| Measure | Value |
|---|---|
| Predictions registered | 230 |
| Scored | 70 |
| Brier score (0 is perfect, always saying 50 scores 0.25) | 0.131 |
| Skill against the plain baseline | 0.47 |
| Head to head with markets, 19 items | Desk 0.084, markets 0.093, but the Desk saw the price first |
| Near-certain calls (under 20 or 80 and above), 32 items | 0.041 |
| Middle calls (20 to 79), 38 items | 0.207 |
| Data releases in the middle range, 12 items | 0.261, worse than the Desk's own odds promised (0.226) |

Three more facts, counted for this proposal:
- All 70 scored items were short calls that resolved inside 2026 Q4. No call of 3 months or longer has been scored yet.
- 93 open predictions fall due between January and June 2027.
- By a keyword count, about half of the 230 questions are about central banks, bonds, ratings and data. Healthcare, cars, food and retail have almost none.

The engine works and is honest about itself. It has no record yet at 6 or 12 months, it is weakest in the middle range where interesting calls live, and it does not yet look at most of the economy.

## 3. Why one layer and not a second stack

A second stack would repeat the records, the checking, the round gate, registration, blind numbers, market comparison, scoring, the method library and the seats. It would also make two records. A reputation lives in one scored record. Two records can disagree, and a reader can then pick whichever looked right.

## 4. Six ideas that turn a story into a forecast

### 4.1 Story on top, ledger underneath (R-STORY-REG)

The page reads like a film. Underneath, every bold line is a chain of registered predictions, each with odds, a date, a resolution rule and a source a reader can open. The story explains why. The ledger keeps score. A line about the future with no registered call behind it goes in a box marked "view, not scored".

### 4.2 Show the chain math (R-CHAIN)

A story feels more likely the more detail it has, but every extra link is one more thing that must go right. So each bold claim lists its links with the odds of each, and the page multiplies them. This is the chain arithmetic Unseen mode already uses (PLAN 4.7), carried over to forecasts. Three links at 70, 60 and 50 in 100 make about 21 in 100. A chain whose product is under 50 may not be called likely, however good the story sounds. Where links are not independent, the court writes the odds of each link given the one before it.

### 4.3 One main storyline and two other endings

The future has no single plot. Each section gives a main storyline and two other endings, with odds that add up to 100, and the signposts that would show which one is unfolding. When a signpost appears, the odds move, and the move is recorded as a dated update in vault/beliefs.json.

### 4.4 Waypoints, so the score builds every month

A 12-month call is scored once a year, which is too slow to build a name. So each storyline sets waypoints: "if this story is right, by 31 March we should see this". Waypoints are registered and scored as they fall due. The storyline's record builds every month, and a story whose waypoints miss is revised in public.

### 4.5 Forecast the deciders, and score the consequences apart

Two questions hide inside every contested move. "What will they do next?" and "Will it work, and what will it cost?" Expert opinion on whether a move is wise is weak evidence about whether it will happen, and most of the thirteen themes are decided within a year by a small number of governments, regulators, central banks and large firms. So:
- Moves are forecast from the deciders: their aims, their chips, their deadlines and their own record (Step 2).
- Consequences (prices, allies' responses, what a legislature does, markets) are separate calls. The reading that the move builds leverage and the reading that it costs more than it gains both get registered there, and the score decides.
- Each call is tagged decider-driven (a government, regulator or firm decides) or crowd-driven (voters, consumers or markets decide), so the scorecard shows where the Desk is better.

Insiders may hold information the Desk cannot see. The Desk cannot read that information, only the moves it produces, so costly moves are read as signals (Step 2) and no move is assumed to succeed because its maker knows more.

### 4.6 Push to the edge of the possible, then price every step

A consensus view starts from what is normal. This pass starts from what is possible.
- **Escalation ladders.** For each decider and each big question, write every step from the mildest move to the most extreme one the decider could carry out within 12 months. For each step: what it needs, what it costs, what would trigger it, and its odds. The far steps force the search to find data it would otherwise skip.
- **Capability ceilings.** The outer edge comes from data, not from norms: ships, barrels, money, troops, factories, build times, and the legal powers a decider already holds, such as emergency powers. Unseen mode's first duty applies: bound it.
- **Rule price.** For a large government or firm, a rule can be a price rather than a wall. The price is the chance the rule is enforced, times the penalty, shrunk by the years a court takes, set against the gain. Inputs are public: past fines against revenue, how long such cases ran, who enforces and whether they have, lobbying disclosures and media reach. A move finished before a court rules is a fact on the ground.
- **Hidden deals go through Unseen mode (PLAN 4.7).** Footprints in money, paper, the physical world, people, prices and silence. Each inferred link is graded on the inference ladder (a structural link starts capped at 60 in 100, a conjecture at 30), no more than two inferred links in a row, and every hole ends in a finding, a dated test, a dead end or a question.
- **Public intelligence methods.** The lenses and the court use the structured techniques that intelligence analysts publish for their own work: analysis of competing hypotheses (which purpose best fits all the evidence for a move), a key assumptions check, "what if" analysis (start from the extreme outcome and work back to the path that gets there), high-impact and low-probability analysis, and Team A against Team B.
- **Extremes get odds, not headlines.** A proper score punishes a confident miss hardest on a long shot, so the Desk cannot simply shout extremes. Long shots (under 20 in 100) are scored as their own group. The win is a real chance given to a move that the market or the consensus put near zero, and the move happening.
- **Fair to named people.** The page never says a named person or firm broke a law unless a court or the record says so. It says what a step would cost and how likely it is.

## 5. The quarter-end run, step by step

### Step 1. Freeze the inputs

Everything is read as of the quarter's last day (31 December 2026 for the first issue):
- Desk cards and claims (checked facts)
- the Landscape (what happened, told from three seats)
- the X headline timeline (what news accounts said and when, never evidence)
- the Desk's forecast record (what it got right and wrong)
- market prices (Kalshi, Polymarket) where a question has one
- a 12-month calendar of forcing events: elections, summits, treaty and truce expiries, court dates, budget and debt deadlines, OPEC and central bank meetings. Deadlines are where players must move, so they are the acts of the story.

The model the Desk runs on was trained on data up to June 2026. Everything after that comes from the Desk's dated records, so the storyline cites records, never memory.

### Step 2. The leverage map (the game seat)

For each theme, and for one cross-theme "great game", a table:

| Player | Chip it holds | Who needs that chip | Time to replace it | Deadline that forces a move | Red line | What could break a deal |
|---|---|---|---|---|---|---|

Public frameworks the seat works from:
- Commitment and brinkmanship: a threat works only if it is believable, and players make threats believable by tying their own hands.
- Why bargaining fails: players fight or stall when they cannot see each other's strength, or cannot trust each other to keep a deal.
- Chokepoints in networks: a state that sits on a hub (a currency's clearing system, a shipping lane, a processing step) can squeeze everyone who passes through it.
- The politics of survival: leaders choose what keeps their coalition loyal, so a move that looks irrational to outsiders may be rational for the people a leader depends on.

Three more tools, for the deciders (4.5), then the ladders, ceilings and rule prices of 4.6:
- A decider map for each theme: who actually decides in the next 12 months, what each wants, how much each cares, and how much power each has to get it.
- The decider's own record as the first base rate. For example, a table of every aim or threat a government has stated since January 2025, whether it became action, and how fast. The next threat starts from that follow-through rate, not from a history-book average. A stated aim that was public for years (Greenland was raised in 2019, and in January 2025 force was not ruled out) is a signpost, not bluster, until the record says otherwise.
- Costly moves count more than words. A strike, a blockade or a deal that costs its maker something shows resolve, and often information the Desk cannot see.

The seat predicts moves from chips, deadlines and records, not from speeches. This builds on the decoded intent panel (PLAN 4.1b): politicians rarely state the plan.

### Step 3. The dot-finder

Three machines look for links that others miss:
- Bridges in the Vault graph. The Vault holds 4,797 linked items. A script looks for items that connect themes which rarely meet.
- Shared inputs. An input that appears in three or more themes (a metal, a shipping lane, an insurance market, a grid part) is a place where one shock spreads.
- Quiet but real, loud but empty. Topics where the records move while the X headlines stay flat, and topics the headlines shout about while the records stay still. The first kind are the best candidates for an early call. The second kind are the best candidates for "this will fade".

Output: 20 to 40 candidate dots, each with the records behind it.

### Step 4. Seven lenses, run blind to each other

Each lens is an agent with a short method card. None sees the others' work.

| Lens | Asks |
|---|---|
| Game theory | Who holds which chips, and what does each player's best move look like? |
| Flows and chokepoints | Where do oil, metals, goods, data and dollars pass, and who can block them? |
| Balance sheets | Who owes whom, who must sell, who must buy, and when? |
| Physical limits | What can energy, materials, factories and build times actually deliver in 12 months? |
| Politics of survival | What keeps each leader in power, and which moves does that rule in or out? |
| Crowd and reflexivity | How do markets and the headlines change the thing they describe? (reads the X timeline) |
| History and base rates | How often have moves like this worked before, and how long did they take? |

Each lens writes its own 6 and 12 month storyline and its top calls, with odds and the chain behind each. Independent views, averaged, usually beat any single one.

### Step 5. The storyline court

The court merges the lenses into one main storyline and two other endings for each theme. Odds are combined by averaging log odds. Where lenses split, the page says so and shows both sides. The court writes each chain (4.2), sets the waypoints (4.4) and the signposts (4.3).

### Step 6. The red team

- A pre-mortem: "Twelve months on, this was wrong. Why?"
- Fairness: neutral words on every leader, country, people and faith. A move is forecast from its deciders (4.5). Its consequences get the strongest supporting reading and the strongest critical reading, each registered as a call.
- Hindsight: nothing dated after the freeze.
- "Story too good": any chain of four or more links presented as likely is sent back.
- The usual checks: plain English, no em dashes or semicolons, the price diet, every fact dated and sourced, not financial advice.

### Step 7. Register, then publish

Every call is committed to git before the page goes live. The commit time is the public timestamp.

### Step 8. Score

- Waypoints: every month, as they fall due.
- Endings: at 6 months (30 June 2027) and at 12 months (31 December 2027).
- Bold calls: where the Desk's blind number and the market differ by 15 points or more. These get their own score. It is the truest test of "money down the line".
- Paper stake: on bold calls with a market price, one paper unit at the market's price, and what it would have returned. A score, not a trade, and not advice.
- Learning: after about 30 scored calls per lens, lenses are weighted by their record. Kinds of dots are scored through the calls they produced, so the Desk learns which links carry information.

## 6. The page

One voice, in the shape of a film, for 18-year-old readers with English as a second language:
1. Previously on: the scorecard of the last issue, misses first (from the second issue on).
2. The great game: the cross-theme storyline in one breath.
3. Thirteen sections, one per theme, each with the same parts:
   - The cast: the players that matter in this theme.
   - The chips: the leverage map in short.
   - Act 1 (to 31 March), Act 2 (to 30 June), Act 3 (to 31 December): the main storyline, with its waypoints.
   - The twist we see coming: the dot others miss, with its chain and the chain math.
   - Other endings: two alternatives, with odds adding to 100.
   - Signposts: what would tell a reader which ending is unfolding.
4. The scoreboard: every call in one table, with its id, odds, date and the market's number.

## 7. The owner's example, in this shape (records only, no odds yet)

The chips already sit in Desk records:

| Chip | Record | Desk id |
|---|---|---|
| Venezuelan oil | US forces captured Nicolas Maduro on 3 January 2026, and a later report describes an oil deal | R24A-30 (confirmed), R36C-15 (partly confirmed) |
| Iranian oil | The IMF said on 10 December 2026 that Iran's seaborne oil exports were zero, under a US blockade | R24A-24, R24A-23 (plausible) |
| Greenland's minerals | The US, Denmark and Greenland signed a deal on 22 September 2026 under which all three must approve sensitive investments | R36C-13 (confirmed) |
| Cuba | The US struck a military site in Havana on 28 December 2026. Cuba has the world's fifth largest cobalt reserves | R36C-02, R36C-05 (confirmed) |
| China's rare earths | Licences on seven medium and heavy rare earths since April 2025, and ten US firms put on China's export control list on 22 June 2026 | R2E-02, R2E-05 |
| The cost side | Brent near 94 dollars on 22 December 2026, and Hormuz war-risk cover at 3.5 to 7.5% of a ship's value per transit (a 2026 figure) | R24B-8, R2D-25 |
| A new limit | Democrats control both chambers of Congress from 3 January 2027 | R36C-01 (confirmed) |

What the storyline would do with them: write the decider map and the leverage map for the US and China (and the players around them), build the follow-through table of stated aims since January 2025, find the deadlines in the next 12 months where either side must move, and turn the main storyline into a chain of dated calls, with the chain math shown. The next moves are forecast from the deciders (4.5). The consequences are separate calls, with the leverage reading (the moves gather chips before the next bargaining round) and the cost reading (oil prices, allies' trust, legal limits and a Congress that can now push back) both registered, so the score shows which reading saw further.

## 8. The signal seat (the X timeline)

- Tags each headline with one or more of the 13 themes. Today's topic column is a keyword guess, so the tagging is checked by hand on a sample of 200 rows each quarter.
- Counts attention per theme per week, scaled by each account's usual volume, so a busy account does not drown the rest.
- Flags jumps (far above the theme's last eight weeks), spread (three or more accounts within 48 hours) and new words.
- Feeds the dot-finder's "quiet but real" test and the crowd lens.
- Never counts as evidence. That rule does not change.

Known gap: the accounts lean to markets, crypto and science. Healthcare, food, travel, telecoms, cars and logistics will be thin until the owner adds accounts for them.

## 9. The replay test (optional, before or beside the first issue)

2026 Q4 falls after the model's training data ends, so it can test judgment without hindsight. A sealed forecaster gets only the headline rows up to a date, a file of base rates and a question list, with no Vault, no Desk pages and no web search, and must list every tool it used. Forecast dates: 1 and 15 October, 1 and 15 November, 1 December. Questions resolve by 31 December and come from a bank written before the test. If isolation cannot be shown, the score is labelled practice.

## 10. An X audience (optional, the owner decides)

The Desk drafts posts from the storyline. The owner posts them. The Desk only reads X. Each post names the registered id and the odds, uses neutral words and says "not financial advice". No private person is named.

## 11. Order and size

| Step | What | Size |
|---|---|---|
| A | Freeze the inputs, build the 12-month calendar, the decider and leverage maps, the follow-through tables, the escalation ladders with ceilings and rule prices, and the dot-finder | 1 to 2 sessions (the far steps need a larger search budget) |
| B | Seven lenses, the court, the red team, registration | 2 sessions |
| C | Build the page on the quarter view, the scoreboard and the gate checks | 1 session |
| D | Monthly waypoint scoring (short), and a new issue at each quarter end | 1 short session a month, 1 session a quarter |

New gate checks for a storyline round: every forward line has a prediction id, every id has odds, a date and a rule, every chain shows its math, every set of endings adds up to 100, and every new prediction has a blind row.

## 12. Honest limits

- The Desk is weakest in the middle range, which is where storylines live. The page will expose that, and it should.
- No long call has been scored yet. The first 6-month verdict comes on 30 June 2027 and the first 12-month verdict on 31 December 2027. Waypoints give earlier, partial verdicts.
- A good story is the most persuasive way to be wrong. The chain math and the red team are there to stop that, but they cannot remove it.
- Headline counts measure attention, not truth. Twelve accounts are not the world's mood.
- Fancy math does not beat base rates by itself. Every method still has to pass the method test.
- Niche experts will beat the Desk inside their niche. The Desk's possible edge is breadth, speed, honest scoring and the links between themes.
- Thirteen themes at two horizons means many calls. The scorecard will show if quality drops.
- The search for the far steps is the costliest part. Each theme gets its own budget, and the gate records what was searched.
- Rule prices rest on past enforcement. A decider who changes the enforcers changes the price, so the red team checks that assumption first.

## 13. What the owner decides

1. Go or wait.
2. Horizons: 6 months to 30 June 2027 and 12 months to 31 December 2027 (quarter ends), or rolling from each issue's date.
3. Questions per theme: 2, 3 or 4 per horizon.
4. Whether to add news accounts for the thin themes, and which.
5. Whether to run the replay test before the first issue or beside it.
6. Whether drafts for X are wanted.
