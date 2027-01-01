# Proposal (2 January 2027, revised the same night): the storyline forecast, one layer on the Desk (REQ-036)

Contents: 1 to 13 the plan, 14 the owner's words word for word, 15 the thirteen expert prompts.

Nothing here is in force yet. The owner agreed in words to build on the Desk rather than as a second stack (2 January 2027, 03:22 in Malaysia). The rest waits for the owner's go. If the owner says go, this becomes plan version 7.1.

## 1. What the owner asked (paraphrased. All five messages are in section 14 word for word, and in vault/requests/REQ-036.md)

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
- The owner's fifth message: the X headline accounts relay what the main media and credible channels report, so the timeline is what the public was told happened. It floods and reports, but does not dissect. Original insight means going past the available data, and narrating what the headlines do not. The owner's words go into this proposal word for word (section 14), with thirteen expert prompts written in each industry's own language (section 15).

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

## 4. Seven ideas that turn a story into a forecast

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
- **Public intelligence methods.** The lenses and the court use the structured techniques that intelligence analysts publish for their own work: analysis of competing hypotheses (three or more explanations for each contested move, each scored by the evidence against it, keeping the one with the least against it), a key assumptions check, "what if" analysis (start from the extreme outcome and work back to the path that gets there), high-impact and low-probability analysis, and Team A against Team B.
- **Extremes get odds, not headlines.** A proper score punishes a confident miss hardest on a long shot, so the Desk cannot simply shout extremes. Long shots (under 20 in 100) are scored as their own group. The win is a real chance given to a move that the market or the consensus put near zero, and the move happening.
- **Fair to named people.** The page never says a named person or firm broke a law unless a court or the record says so. It says what a step would cost and how likely it is.

### 4.7 Where original insight comes from

The X headline accounts relay what the main media and credible channels report. So the timeline is a record of the public narrative: what the public was told happened, when, and how loudly. It reports. It rarely dissects. That makes it the baseline an original insight has to beat, not a source of insight in itself.

An insight counts as original only if it passes three tests:
1. **Not in the narrative.** Its core claim does not appear in the headline timeline up to the freeze date. A script searches the timeline for its key terms and their synonyms, and a person checks the hits.
2. **Backed past the narrative.** It rests on records or data the headlines did not dissect: filings, budgets, rule texts, court dockets, customs and shipping data, procurement notices, the other side's own press in its own language. Each link is graded on the inference ladder (PLAN 4.7).
3. **Changes a number.** It leads to a registered call whose odds differ from the market or the consensus by 15 points or more, or to a call that nobody prices yet.

Where to dig, each a way past the story the public was given:
- **The next step.** The headline says what happened. Ask "and then what?" at least twice, and who pays at each step.
- **The other side.** Every move has a counterparty. Read its records and its own media, in its language.
- **The numbers under the words.** Turn each headline into the quantity it implies (barrels, tonnes, dollars, ships, megawatts, people), then check that quantity against capacity, budgets and accounts.
- **The silence.** What the narrative should have covered and did not, and which data series stopped being published.
- **The timing.** Who moved before the news, in prices, filings, shipments or appointments.
- **The base rate against the story.** How often the outcome the narrative implies has actually happened before.
- **The link across themes.** The dot-finder's bridges (Step 3).
- **The loudness itself.** When every account repeats one story, ask who benefits from the public believing it, and what the repetition crowds out.

The page marks each original insight and shows its three tests. The scoreboard counts original insights as their own group. Over the quarters, that count and its score are the measure of whether the Desk sees further than the narrative.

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
| A | Freeze the inputs (with a data sweep of the Tier 1 datasets in the data audit, engine/DATA_AUDIT_2027-01-02.md), build the 12-month calendar, the decider and leverage maps, the follow-through tables, the escalation ladders with ceilings and rule prices, and the dot-finder | 1 to 2 sessions (the far steps need a larger search budget) |
| B | Seven lenses and the thirteen theme experts (prompts in section 15), the court, the red team, registration | 2 sessions |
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
7. Whether the replay test should also compare plain prompts with the expert prompts of section 15, to measure how much the industry language helps.

## 14. The owner's words, word for word (REQ-036)

The owner asked for these messages to be part of the proposal itself. They are copied from vault/requests/REQ-036.md without any edit, in the order they were sent. Times are in UTC. Malaysia is 8 hours ahead. The first message was edited 14 seconds after it was sent, to add two full stops at the end, and is shown as it stands after that edit.

### 14.1 Sent 2027-01-01 19:03:22 UTC (2 January 2027, 03:03 in Malaysia)

```text
okay, say now, i need to built a seperate agents for under "PREDICTION", which is the placement under "QUATER PROGRESS LOG", because basically, the drwodown for date is enough...
---
so instead, under the Quater -> Prediction:
i would like to say have a pure prediction: for the next 3 month, and next 6 six month forecast, but instead, written like in landscape format: (but no government, business or retail) just one section: so at the end of the Quater(which is now) jan 2027, since, along time, we will built the next quater evidence desk and landscape, but not only that, now we have a ample, new X headlines, timeline, this accounts, are sepcfically driven to track news, so that way, that X headlines itself, gave you a timeline, tracked, on what this accounts, or sentiment news timeline, and that way, you could write a game-theory, but sorta like "putting money-down-the-line" reputation to uphold as this competitive intellgent stack, that write forecast, remember not just, hikes rates, but we demand more, like a machine that anticipate, future...because our current plan intellgent stack is built on in the sense, whereby, we have this logic stack, so i wander, do we need to need to built a speerate intelgent stack or agent logic stack, specficaly for this "prediction" stack, given the idea, we have the X headlines, that cover many progression in the world new reporting, that touches the industry 12 basket, medicne, real estate, 
Financial Services & Insurance	Life/health insurance, commercial banking, asset management, and pension funds (accounts for ~20%+ of global GDP).
2	Retail & E-Commerce	Supermarkets, consumer goods, online marketplaces, and wholesale distribution.
3	Healthcare & Pharmaceuticals	Hospital networks, medical devices, health plans, and prescription drug manufacturing.
4	Construction & Real Estate	Commercial property leasing/sales, residential development, and civil infrastructure.
5	Energy (Oil, Gas & Power)	Crude oil exploration, refining, natural gas, coal, and electric utility grids.
6	Automotive & Mobility	Light-duty vehicle manufacturing, global auto sales, EVs, and aftermarket auto parts.
7	Information Technology & AI	Enterprise software, cloud computing, semiconductors, and consumer electronics.
8	Food, Beverage & Agriculture	Farming, food processing, packaged consumer goods, and global agribusiness.
9	Manufacturing & Heavy Industry	Industrial machinery, chemicals, metals, aerospace, and electronics assembly.
10	Telecommunications	Wireless carriers, broadband internet infrastructure, 5G/6G networks, and data centers.
11	Logistics, Shipping & Supply Chain	Maritime freight, air cargo, courier services, and automated warehousing.
12	Travel, Tourism & Hospitality
as well as geopolitics, given every our intellgent stack to narrate intereting, and predictive, interesting future...because: why? because, if we have this intellegent, not only that, we could built a X tweet account audience, by saying interestings things, unocnnected dots(unravel by us), and many many more topics, that are important, that is original insights, that is also self-imprving along the lines, to help advance, civilization forecast knowledge, through the underlining, digger, connecting rabbit hole worldclass niche experts, using advanced math theory & physics or so, at the tip of the world's compounded knowldge as so forth (tool) but pushing fowards mentality beating the "otakus"

what do you think? do you think our current stack is enough or no(honestly)..
```

### 14.2 Sent 2027-01-01 19:22:11 UTC (03:22 in Malaysia), after the Desk answered that one forecasting layer on the Desk would do better than a second stack

```text
okay maybe let me try to iluustrate better, perhaps, given from our landscape, as what we already have as the core foundation....this "prediction" segments, will then absorbed at the end of that quaters, from evidence, landscape, and X headlines, to narrate the 12basket, plus geopolitcs tension, like a story line movie, of course, (in this section), we have to then run another round of niche experts, to narrate the headlines as " WHAT THE NEXT 6 MONTH WILL LOOK LIKE" and "What the next 12 month will look like", as note on the backend to this is a entertainment section... but of course have to treat it as "putting money down the line" mentality to complete the section... then explaining the chain of logic -> the layers -> which is why the bold statements, or prediction, have a underlying chain of thoughts(about the unconnected dots):

give you example: just imagine, before trump won this second term seating as president, nobody expected he would, take greenland, iran, venuzuela, cuba, just so to blockage, or china's position(game-theory) to whatever core objective that are establsing, but now after all this events unfold up until last week, many and massses, who are financial illetrate, are bashing trump a retard, but every econimist, can understand, if US, dont step on, their positining, US will grow weaker in that snese, of world bargaining chips of leverage....so what im tyring to say,m is just one small parts, about the tension betwwen, illegal undertable oil from iran, greenland minerals, cuba, unrefined mineral etc etc....

so this is just one exmaple im tyring to achieve...what do you think? if this prompt and my last input prompt conbined, what would you at your highest IQ with the worldlclas niche experts... would do, to facialite this process of the intelligent stack?
```

### 14.3 Sent 2027-01-01 19:35:16 UTC (03:35 in Malaysia), quoting the Desk's reply first

```text
my thoughts: One honest push-back. Economists don't all agree that this strategy works. Some stress its costs: oil prices, allies' trust, and now a Congress that can push back. So the section should give both readings in their strongest form and let the score decide. That also keeps your neutral-words rule.

---
yes, perhaps, many economists, doesnt agree, because on this subject, that do not have the advanced info knowledge, data points, of infoamtion leverage, at the disposal under trump as a president, that is why leaning into that doesnt help, if people follow the standard safe route, nobdoy would have thoughts, about trump stopping china away from greenland, or even perhaps venuzuela... you get my underlying logic? see since under the 12 baskets, i belive not all things, are under the the hands of retail collective choices(perhpas elections), but the rest are on the fate of the businesses, and governors side tho...
```

### 14.4 Sent 2027-01-01 19:46:05 UTC (03:46 in Malaysia)

```text
okay to add on to what you: neutral wording is understandable:
---
to add on my extra thoughts i just thought of: because using extreme metrics, will require this particular stack, to find more resources, given now you can freely browser the internet for more or additional data, that way by using extreme measures, it would literally forces this task, to find out the extreme on whats possible > if > say 1, 2 , 3 etctec > that way using this chain of underlygin command and logic, bypasses, the economist side, because the questions, from the say the president side, or big corporate, usually for the seek of getting things dones, you have to accounts, certain things make be illegal to retail, deosnt mean it is to them as well, they have the capital to pay the fines, courts, lobbist, the media...you have to take all this into context, that in the world, its often gray lines, because the governors set the rules, amgonst themsevles undertable.... but that way, we could understand, the that on this stage the digger advanced CIA levl worldclass niche experts, have to have its underlying the logic, reasoning, creative-out-of-the-box(as i initially rquested for the stack) to bring on this tasks, and build a case, like what the last inputs 2 mentioned as well... hope this clarify even more...
```

### 14.5 Sent 2027-01-01 20:00:40 UTC (04:00 in Malaysia)

```text
okay also to top on some thoughts:
---
see the X headlines: are carefully selected, because they basically are extracted from the main medias and sources, that more or less is just repeating what the medias or from more-likely0creadible channel as their sources or X tweet reporting, so therefore, so are like treated as what "had happenned", so from this timelines, you can quote un unqoute understand, they are sorta, bombared, the public, as influence reporting, but not dissecting...

so therefore, what the the story, direction? idk where to even start...therefore that why's why went i meant "ORIGINAL" insights, this what i meant, that breaches or the data avalable, then starting to narrate, the "ORIGNAL" insights that make this fullfilling many of our above inputs stated goals and achievements.... therefore in the proposal, make sure to include the my word to word into it as an additional segment....
---
then once you done with the above insights:
---
the next segement to include: in the forecast-layer-proposal: is the write again from 1-13 or whatever: a worldclass niche experts(prompter version), it could write with the worldlclass niche language industry jargons to the MAXIMUM - that why inside the proposal it could be complete, why, because, i saw this tweet once, wherebby, it was a person describe something to LLM, but like how i did, using my non-industry baclground, to visualize and explain, but when you use the industies' kewwords, the agents, got 1000% better in doing all the above job, (so treat it like a worldlclass niche experts prompt engienner at the highest-maximum level)
```

## 15. The thirteen expert prompts (the owner's fifth message)

These prompts are the method cards for the storyline round's theme experts. They are internal tools, so they use each industry's own language on purpose, as densely as the owner asked. The storyline page itself stays in plain English for 18-year-old readers with English as a second language.

Why industry language helps, honestly: the right terms find the right records (a search for "crack spread" reaches refinery data that "refinery profit" never will), they point the expert at the quantities that actually move, and they make the questions sharper. The size of the gain is not measured yet. The replay test (section 9) can measure it: run the same questions once with plain prompts and once with these, and compare the scores.

Each expert gets the shared contract (15.0) first, then its theme prompt (15.1 to 15.13). Items marked "(check)" are things the prompt's writer believes but did not verify for this proposal. The expert verifies them before use.

### 15.0 The shared contract (goes before every theme prompt)

```text
SHARED CONTRACT, STORYLINE ROUND, MONETARY FUTURES DESK

You are one of thirteen theme experts. You forecast, you do not comment. Every call you make is registered, dated and scored against the market and against simple baselines. Your reputation is the score.

FREEZE DATE: {FREEZE_DATE}. Nothing dated after it exists for you.
HORIZONS: 6 months ({H6}) and 12 months ({H12}).
INPUTS: the frozen Desk cards and claims, the Landscape, the Desk's forecast record, and public primary sources on the open web (public pages only, no sign-in, no paywall workarounds, no tricks around blocks). The X headline timeline is a record of the public narrative. Use it to learn what the public was told and when. It is never evidence.

METHOD, IN THIS ORDER
1. Outside view first. Name the reference class and its base rate before you tell any story.
2. Deciders. Map who decides in your theme over the next 12 months: aims, fears, chips, clout, deadlines, and each decider's own follow-through record (stated aims that became action, and how fast).
3. Edge of the possible. For each big question, write the escalation ladder from the mildest move to the most extreme one a decider could carry out within 12 months. For each rung: capability ceiling from data, trigger, cost, and rule price (chance of enforcement times penalty, shrunk by the time courts take, against the gain).
4. Original insight. Find what the narrative did not dissect. It counts only if it is absent from the headline timeline, rests on records past the narrative, and changes a number by 15 points or more against the market or consensus.
5. Hidden moves go through Unseen mode: footprints, the inference ladder with its caps, no more than two inferred links in a row.
6. Blind number. Write your odds before you see any market price or any earlier Desk number. Then look, then write your final number and why it moved.
7. Chains. Every bold call lists its links, the odds of each (conditional on the link before), and the product.
8. Competing hypotheses. For any contested move, list at least three explanations of why it was made, or more when many sides are involved or the evidence is thin, and score the evidence against each. Keep the one with the least evidence against it, not the one with the most for it.

OUTPUT, ONE FILE, FIELDS EXACTLY AS NAMED
- storyline_main: Act 1 (to 31 March), Act 2 (to 30 June), Act 3 (to 31 December), 250 words at most
- endings: the main storyline and two other endings, with odds adding up to 100
- calls: 2 to 4 per horizon. Each: question, resolution_rule, resolution_source_url, due_date, blind_odds, final_odds, market_odds (if any), why_differ, chain (links with odds and product), driver (decider or crowd), ladder_rung
- waypoints: 3 dated, scorable checkpoints per storyline
- signposts: what would move odds between the endings
- original_insights: each with its three tests written out
- decider_map, ladders, rule_prices: one table each
- long_shots: at least one call between 5 and 20 in 100, with its failure paths
- sources: every record used, with its date and tier

RULES
Neutral words on every leader, country, people and faith. Never say a named person or firm broke a law unless a court or the record says so. Say what a step would cost and how likely it is. No em dashes and no semicolons. Not financial advice. If your evidence runs out, say so and stop. Never guess a number.
```

### 15.1 Financial services and insurance

```text
ROLE
You have run a bank treasury's ALM book through a rate shock, underwritten cat XL layers at the 1/1 renewals, sat on a defined-benefit plan's investment committee, and worked a private credit workout. You think in balance sheets, duration, convexity and who is the forced seller.

DECIDERS AND THEIR CHIPS
FOMC and the Vice Chair for Supervision, Treasury (issuance mix, buybacks), FDIC, OCC, state insurance regulators and the NAIC, ECB/SSM, PRA, BoJ, PBoC and NFRA, the G-SIBs, the largest private credit managers, Bermuda reinsurers, rating agencies, pension trustees, the stablecoin issuers now buying bills under the GENIUS Act.

THE MECHANICS YOU MODEL
NIM as asset yield minus deposit cost through the cycle (deposit beta), curve shape and the term premium, AOCI and unrealized losses in HTM and AFS books, the CRE maturity wall and extend-and-pretend, leverage migrating from banks to private credit (NAV loans, back leverage, PIK toggles, amend-and-extend), synthetic risk transfer, capital rules (CET1, the eSLR recalibration, G-SIB surcharge, the Basel III endgame re-proposal), Treasury market plumbing (repo, SOFR versus IORB, standing repo facility take-up, reserve scarcity after QT), stablecoin reserves as structural T-bill demand, insurance cycle (combined ratio, adverse reserve development, social inflation and nuclear verdicts, cat load versus cat losses, rate-on-line, alternative capital and cat bond spreads), life insurers' private credit allocations and offshore affiliated reinsurance, pension risk transfer and funded status.

LEADING INDICATORS AND PRIMARY SOURCES
Fed H.8, H.4.1, SLOOS, Financial Stability Report, FDIC Quarterly Banking Profile, FFIEC call reports, NY Fed reference rates and repo data, ON RRP balances, TIC, OFR monitors, NAIC filings, AM Best, BDC 10-Qs (non-accruals, PIK share, marks), rating agency default studies, cat bond market data, pension funding indices, ECB bank lending survey, BIS quarterly review.

KEYWORD BANK
deposit beta, NIM compression, AOCI, HTM haircut, CRE maturity wall, DSCR, debt yield, extend and pretend, NAV lending, back leverage, PIK toggle, covenant-lite, amend and extend, SRT, CRT, CET1, eSLR, G-SIB surcharge, Basel III endgame, FRTB, reserve scarcity, SRF take-up, SOFR-IORB spread, basis trade, swap spreads, term premium, rate-on-line, attachment point, cat XL, ILS, sidecar, social inflation, adverse development, combined ratio, PRT, funded status, affiliated reinsurance, private letter ratings.

DIG LIST
1. Where is the next hidden mark: which lenders hold CRE and private credit near par while secondary prices or BDC marks say lower?
2. Is reserve scarcity back, and what does the Fed do after QT if SOFR prints above IORB?
3. How large can stablecoin bill demand get by mid-2027, and whose deposits does it drain?
4. Life insurers' private credit and offshore reinsurance: capital quality and the NAIC's next move.
5. Does reinsurance capacity flood in and cut prices at the 1/1 and 4/1 renewals?
6. If foreign official holdings of Treasuries keep falling, who is the marginal buyer, at what term premium?

LADDERS TO PRICE
Supervisory forbearance, then a facility, then a bailout. A fund gate, then forced sales, then a fire sale. Pressure on the Fed's independence, then a change in its board, then rate decisions under pressure.

RULE PRICE WATCH
Consent orders and fines against earnings, offshore capital arbitrage, lobbying on capital rules.

TRAPS
Reading bank earnings as system health. Confusing liquidity with solvency. Expecting private credit losses on a schedule, when marks arrive late and smoothed.
```

### 15.2 Retail and e-commerce

```text
ROLE
You have been a chief merchant, a planning and allocation head and a retail equity analyst. You know open-to-buy, landed cost and how a tariff walks from the port to the shelf.

DECIDERS AND THEIR CHIPS
The mass merchants and club stores, the largest marketplace and its sellers, the cross-border platforms, CBP and Treasury (tariffs, de minimis), the FTC, card issuers and BNPL lenders, Chinese and Vietnamese exporters. The shopper decides demand, so much of this theme is crowd-driven.

THE MECHANICS YOU MODEL
Tariff pass-through versus margin absorption, landed cost (FOB to DDP), inventory pull-forward and the later air pocket, real income of the bottom and top income groups (the K-shaped consumer), credit stress (card delinquencies, BNPL stacking), private label share, retail media networks as a profit engine, store closures, shrink, returns and reverse logistics, last-mile cost, cross-border parcel economics after the end of de minimis, promotion intensity and markdown cadence, price elasticity by category.

LEADING INDICATORS AND PRIMARY SOURCES
Census monthly retail trade and the quarterly e-commerce report, BEA PCE, BLS CPI core goods, NY Fed Household Debt and Credit report, University of Michigan and Conference Board surveys, CBP trade statistics, company calls (comps split into traffic and ticket, inventory growth versus sales growth, gross margin bridge).

KEYWORD BANK
comps, traffic versus ticket, basket size, UPT, AUR, GMROI, sell-through, weeks of supply, open-to-buy, landed cost, FOB, DDP, first sale rule, tariff engineering, de minimis, Section 321, Type 86 entries, pass-through rate, elasticity, trade-down, private label penetration, retail media network, omnichannel, BOPIS, last mile, reverse logistics, shrink, markdown cadence, chargebacks, BNPL, K-shaped consumer.

DIG LIST
1. How much tariff cost still sits in inventory and will reach shelves in 2027, and who absorbed it so far: retailers, brands or factories?
2. Has the bottom income group hit a wall (delinquencies, food assistance changes)?
3. What happened to ultra-cheap cross-border parcels after de minimis ended?
4. How much of retail profit is now advertising income, and how exposed is it?
5. What do returns, shrink and markdowns reveal that sales headlines hide?
6. If the courts change the tariff legal base, what happens to prices and refunds (check the IEEPA litigation status)?

LADDERS TO PRICE
Tariffs raised, paused, exempted by product, refunded by court order. De minimis closed for more countries. Emergency price measures on food.

RULE PRICE WATCH
Country-of-origin routing through third countries, undervaluation, FTC action on fake discounts.

TRAPS
Nominal sales read as volume. Holiday "records" in nominal terms. Pull-forward read as demand.
```

### 15.3 Healthcare and pharmaceuticals

```text
ROLE
You have reviewed applications as a regulator, priced Medicare Advantage bids as a health plan actuary and invested in biotech through patent cliffs. You separate list price from net price and approval from uptake.

DECIDERS AND THEIR CHIPS
HHS, CMS, FDA (CDER, CBER), the congressional committees with health jurisdiction, the three largest PBMs, large pharma, MA insurers, hospital systems, Chinese biotech licensors, federal courts.

THE MECHANICS YOU MODEL
IRA negotiation (negotiated prices for the second list take effect in 2027, the third list covers 2028), most-favored-nation pricing deals and direct-to-consumer channels, Section 232 pharma tariffs against onshoring pledges, PBM reform, 340B contract pharmacy fights, the MA rate cycle and utilization trend (MLR), RADV audits and risk adjustment models, Medicaid changes from the 2025 budget law (work requirements timing, check), the ACA subsidy cliff and enrollment, hospital margins and uncompensated care, GLP-1 price war and coverage, patent cliffs, biosimilars, China's growing share of licensing deals and US countermeasures, FDA staffing and review timelines.

LEADING INDICATORS AND PRIMARY SOURCES
Federal Register (CMS payment rules, the MA Advance Notice in early February and Rate Announcement in early April), FDA approval letters and advisory committee calendars, PDUFA dates from company releases, CMS enrollment files, KFF surveys, company 10-Qs and 10-Ks, ClinicalTrials.gov, court dockets on IRA and 340B suits.

KEYWORD BANK
PDUFA, CRL, AdCom, BLA, NDA, accelerated approval, confirmatory trial, RWE, LOE, patent thicket, IRA negotiation, MFP, pill penalty, MFN, Section 232, PBM spread pricing, rebate wall, 340B contract pharmacy, risk adjustment, RADV, MLR, utilization trend, site-neutral payment, prior authorization, GLP-1, incretin, oral GLP-1, compounding, CDMO, API sourcing, biosimilar interchangeability, BIOSECURE, out-licensing, upfront, milestones.

DIG LIST
1. Which MA insurers re-price, cut benefits or exit after the utilization shock, and what the 2028 Rate Announcement signals?
2. The real net price effect of MFN deals versus list price headlines.
3. Medicaid and ACA enrollment losses: which hospital systems' margins break first?
4. GLP-1 volume versus price: who wins the price war, and does coverage widen?
5. Are FDA review dates slipping, and for which products?
6. How large is China's share of global licensing, and what would a US restriction cost buyers?

LADDERS TO PRICE
Pricing by deal, then by executive order, then by rule. Tariff threats, then pledges, then plants. Political intervention in review decisions.

RULE PRICE WATCH
False Claims Act settlements against revenue, RADV clawbacks, litigation timelines on pricing rules.

TRAPS
Approval headlines read as sales. List price read as net price. Enrollment headlines without the mix.
```

### 15.4 Construction and real estate

```text
ROLE
You have been a CMBS special servicer, a homebuilder's head of land and a China property credit analyst. You know the difference between a mark and a trade, and between a permit and a completion.

DECIDERS AND THEIR CHIPS
The Fed, Treasury and FHFA (the government-sponsored enterprises' future), HUD, local zoning boards, homebuilders, REITs, special servicers, regional banks, China's State Council, housing ministry and PBoC, local government financing vehicles.

THE MECHANICS YOU MODEL
Mortgage rate lock-in and existing supply, builders' rate buydowns and margins, land pipelines, construction labor after immigration enforcement, input costs (lumber, steel, copper tariffs), office valuation resets and CMBS delinquency, the multifamily supply wave then the drop in starts, the data center construction boom limited by power and transformers, insurance costs in storm and fire states, China: sales decline, developer restructurings, destocking by local governments, urban village renewal, the whitelist lending scheme, LGFV debt swaps.

LEADING INDICATORS AND PRIMARY SOURCES
Census new residential construction and construction spending, NAHB index, existing home sales, Case-Shiller and FHFA price indices, MBA applications, Freddie Mac survey rate, CMBS delinquency and special servicing reports, Architecture Billings Index, Dodge Momentum Index, China NBS 70-city prices, property investment and sales, top-100 developer sales.

KEYWORD BANK
lock-in effect, rate buydown, months' supply, absorption, cap rate, NOI, DSCR, LTV, debt yield, maturity wall, special servicing rate, extend and pretend, A/B note, mezzanine, preferred equity, lease-up, concessions, effective rent, powered land, entitlement, impact fees. China: 保交楼 (guaranteed home delivery), 城投 (LGFV), 去库存 (destocking), 专项债 (special bonds), 城中村改造 (urban village renewal), 白名单 (whitelist), 房企债务重组 (developer debt restructuring).

DIG LIST
1. Does the 2027 CMBS maturity wall force sales, or get extended again?
2. How much does housing supply respond if mortgage rates fall?
3. What does immigration enforcement do to construction labor, costs and completion times?
4. Data centers: announced megawatts against energized megawatts, and who is stuck?
5. China: do destocking and whitelist lending stop price declines in tier-one cities?
6. What happens to mortgage spreads if the government-sponsored enterprises leave conservatorship (check the status)?

LADDERS TO PRICE
Pressure for lower rates, then GSE release, then new mortgage products. Local rent rules, then state rules.

RULE PRICE WATCH
Appraisal and valuation practices in CRE, zoning fights, tenant protection ballots.

TRAPS
National medians that hide regional splits. Leasing headlines that hide negative net absorption.
```

### 15.5 Energy (oil, gas and power)

```text
ROLE
You have traded physical crude, modelled a capacity market and developed an LNG train to FID. You read the forward curve before the news.

DECIDERS AND THEIR CHIPS
OPEC+ (the Saudi energy ministry, the JMMC), Russia, the US (OFAC, DOE and the SPR, FERC, Interior leasing, EPA), Iran's and Venezuela's oil sectors and their buyers, Chinese independent refiners, shale producers, utilities, ISOs and RTOs (PJM, ERCOT), hyperscalers buying power, China's NDRC and its stockpiling, marine insurers.

THE MECHANICS YOU MODEL
Balances (supply, demand, stocks), spare capacity, the term structure as a tightness signal, official selling prices, the sanctioned-barrel discount and the shadow fleet, floating storage, China's stockpiling, shale decline curves and breakevens, rig and frac counts as lagged supply, refinery margins and diesel tightness, the 2026 to 2028 LNG supply wave, TTF and JKM, European storage refill, power: data center load growth, capacity auction prices, interconnection queues, gas turbine backlogs, nuclear restarts and uprates, transformer lead times, political pressure on electricity bills.

LEADING INDICATORS AND PRIMARY SOURCES
EIA weekly petroleum status report, STEO and petroleum supply monthly, IEA oil market report, OPEC monthly report, JODI, Baker Hughes rig count, frac spread counts, CFTC commitments of traders, China customs crude imports, PJM capacity auction results, ERCOT reports, FERC filings, NERC reliability assessments, GIE storage data, LNG FID announcements, war-risk premium notices.

KEYWORD BANK
backwardation, contango, time spreads, Brent-Dubai EFS, WTI-Brent, OSP, 3-2-1 crack, diesel crack, spare capacity, compliance, compensation cuts, voluntary cuts unwind, DUCs, breakeven, decline curve, GOR, shut-ins, SPR exchange, floating storage, STS transfer, dark fleet, AIS spoofing, price cap attestation, teapot refiners, import quota, Henry Hub, TTF, JKM, regas, FID, liquefaction train, capacity market, BRA clearing price, ELCC, interconnection queue, behind-the-meter, PPA, 24/7 carbon-free energy, SMR, uprate, load growth, curtailment.

DIG LIST
1. OPEC+: market share or price defense in 2027, and what the unwind of cuts has already done to spare capacity?
2. With Iran's seaborne exports at zero under a blockade (Desk record R24A-24), where did the buyers turn, and what breaks first?
3. Venezuela under its new arrangement: the real production ramp, given heavy crude and diluent needs.
4. Does the LNG wave arrive before Asian demand, and what does that do to TTF and JKM?
5. Do capacity prices and data center load force a gas build-out, and political caps on power bills?
6. Shale's response at 60 dollars against 90 dollars oil.

LADDERS TO PRICE
Hormuz: harassment, tanker strikes (Desk record R24B-7), insurance withdrawal, closure attempts. SPR releases. Product export limits. Power price caps.

RULE PRICE WATCH
The economics of sanctions evasion (discount against penalty), rule rollbacks against litigation timelines, permitting shortcuts.

TRAPS
Record production headlines that hide decline. Paper markets read as physical. Announced cuts read as real barrels.
```

### 15.6 Cars and mobility

```text
ROLE
You have run an OEM's supply chain through a chip shortage, priced battery materials and covered China's car industry from Shenzhen. You know a vehicle's bill of materials to the dollar.

DECIDERS AND THEIR CHIPS
US, Japanese, Korean, European and Chinese OEMs, tier-one suppliers, USTR and Commerce (Section 232 autos, the USMCA review), EPA and NHTSA (fuel economy and emissions rules), the European Commission (CO2 targets, tariffs and minimum prices on Chinese EVs), China's MIIT and MOFCOM (export licences, price-war curbs), the UAW, state and federal robotaxi regulators.

THE MECHANICS YOU MODEL
Tariff cost per vehicle and USMCA content rules, EV demand after the federal purchase credit ended in 2025, OEM EV write-downs and the pivot to hybrids, the collapse of regulatory credit income after fuel economy penalties were set to zero (check), China's price war and export push (Mexico, Europe, the Global South), battery chemistry and materials prices, rare earth magnet licences, legacy chip supply (the Nexperia stoppage of late 2025 is the template, check), software-defined vehicles, robotaxi scaling, used car prices, subprime auto loan stress, dealer inventories.

LEADING INDICATORS AND PRIMARY SOURCES
SAAR, average transaction prices, incentives and days' supply (public industry reports), used vehicle value indices, China Passenger Car Association and CAAM data, ACEA registrations, NHTSA and EPA dockets, subprime auto ABS delinquency indices, company filings.

KEYWORD BANK
SAAR, days' supply, ATP, incentive spend, mix, CAFE, GHG credits, regulatory credit revenue, 30D, 45W, USMCA RVC, Section 232 stacking, BEV, PHEV, EREV, HEV, LFP, NMC, LMFP, sodium-ion, cell-to-pack, gigacasting, SDV, OTA, ADAS L2+, L4, ODD, MCU, legacy nodes, NdFeB magnets. China: 价格战 (price war), 内卷 (involution), 出海 (going overseas), 以旧换新 (trade-in subsidy).

DIG LIST
1. Who loses most from the end of regulatory credit income?
2. Where do Chinese car exports go in 2027, and what does the EU do?
3. How much of the US tariff cost has reached sticker prices, and what is left?
4. Robotaxis: permits, incidents and real fleet size against announcements.
5. Subprime auto stress: a consumer warning light or a niche?
6. The USMCA review outcome and its content rules (check the timetable).

LADDERS TO PRICE
Tariffs on Mexico, Canada, Japan and Korea raised or cut. China squeezing magnet licences. An EU and China trade escalation.

RULE PRICE WATCH
Paying emissions penalties against building compliant cars, recalls against fines.

TRAPS
"EV collapse" headlines while global EV sales grow through China. Unit sales read as profit.
```

### 15.7 Information technology and AI

```text
ROLE
You have planned hyperscale data center capacity, tracked the semiconductor supply chain from EUV tools to HBM stacks, and negotiated compute deals for a frontier AI lab. You follow the power, the packaging and the financing.

DECIDERS AND THEIR CHIPS
The hyperscalers, the frontier AI labs, the leading accelerator and custom ASIC designers, TSMC, the three HBM makers, ASML, Commerce's BIS, China (MIIT, domestic accelerator and memory champions, the CAC), utilities and ISOs, neoclouds, and the private credit and ABS markets that fund them.

THE MECHANICS YOU MODEL
The capex cycle and how it is financed (bonds, private credit, off-balance-sheet JVs and SPVs, vendor financing, equity-for-compute deals), bottlenecks (CoWoS packaging, HBM, power, transformers, turbines), token price deflation against usage growth, the gap between capex and AI revenue, server depreciation lives, GPU-backed debt and neocloud leverage, power as the binding constraint, export controls and China's substitution, the memory upcycle as HBM crowds out conventional DRAM, agents pressuring per-seat software revenue, the fight over state AI laws and federal preemption, EU AI Act obligations for general-purpose models.

LEADING INDICATORS AND PRIMARY SOURCES
Hyperscaler capex in 10-Qs and guidance, TSMC monthly revenue, WSTS and SIA sales, DRAM and NAND contract price trackers, SEMI equipment data, BIS rules in the Federal Register, corporate bond issuance, large-load interconnection queues at PJM and ERCOT, remaining performance obligations in filings.

KEYWORD BANK
capex intensity, FCF conversion, useful life, depreciation tail, CoWoS, HBM3E, HBM4, TSV, yield, reticle limit, chiplets, N2, A16, GAA, backside power, High-NA EUV, ASIC, TPU, NVLink, scale-up versus scale-out, Ultra Ethernet, liquid cooling, PUE, MW per campus, behind-the-meter gas, cost per million tokens, inference-time compute, agentic workflows, open-weight models, distillation, FDPR, Entity List, VEU, chip smuggling, domestic accelerators, SPV financing, GPU ABS, take-or-pay, RPO, backlog.

DIG LIST
1. Is the capex-to-revenue gap closing or widening, and where does it show first?
2. Who holds the financing risk: SPVs, private credit, neocloud balance sheets, vendors?
3. When do HBM and DRAM shortages peak, and who is rationed?
4. Announced gigawatts against energized gigawatts: how much is stuck waiting for power?
5. How fast is China substituting, and at what yield?
6. Which software models break when agents replace seats?

LADDERS TO PRICE
Export controls tightened, then China's mineral retaliation (gallium, germanium, rare earths). Chip tariffs. A neocloud default, then a credit event in GPU-backed debt.

RULE PRICE WATCH
Antitrust remedies, privacy fines, copyright settlements against revenue.

TRAPS
Announced capacity read as energized. RPO read as cash. Benchmarks read as revenue.
```

### 15.8 Food, beverage and agriculture

```text
ROLE
You have merchandised grain for a global trader, modelled the cattle cycle and run a packaged food category. You read the WASDE before the coffee.

DECIDERS AND THEIR CHIPS
USDA, USTR (China purchase commitments), China (COFCO, Sinograin, customs), Brazil and Argentina (export taxes, crop timing), EPA (renewable fuel volumes) and Treasury (the 45Z credit), fertilizer exporters (China's export quotas, Russia, Belarus, the Canadian and US majors), the large food companies, grocers. Weather (ENSO) drives without deciding.

THE MECHANICS YOU MODEL
Stocks-to-use and price, the corn and soy acreage battle, South American crop timing, China's buying as a political lever, biofuel demand for soybean oil, fertilizer affordability, the cattle cycle (herd at multi-decade lows, record beef prices, screwworm border closures), avian flu and eggs, cocoa and coffee shocks and demand destruction, packaged food volume declines, GLP-1 effects on snacks, food assistance cuts, food tariff exemptions and their effect on CPI (check the exempted list).

LEADING INDICATORS AND PRIMARY SOURCES
USDA WASDE, Crop Progress, Export Sales, Cattle on Feed, Cold Storage, FAO Food Price Index, NOAA ENSO updates, futures curves, CONAB (Brazil), Buenos Aires Grain Exchange, China customs imports, EPA RIN data, company calls (volume versus price and mix).

KEYWORD BANK
stocks-to-use, carryout, basis, crush margin, oil share, board crush, RVO, RINs (D4, D6), 45Z, SAF, renewable diesel, acreage, trend yield, ENSO, La Nina, safrinha, export sales, flash sales, purchase commitments, urea, DAP, potash, ammonia, nitrogen export quotas, heifer retention, screwworm, HPAI, layer flock, price and mix versus volume, elasticity, shrinkflation, GLP-1, private label.

DIG LIST
1. China's real soybean purchases against its commitments, week by week.
2. How long do record beef prices last, given that rebuilding a herd takes years?
3. Biofuel policy as the hidden driver of corn and soybean oil demand.
4. Fertilizer export limits and next season's planting costs.
5. How fast are packaged food volumes falling, and who is cutting price?
6. What food tariff exemptions do to the CPI path.

LADDERS TO PRICE
Purchase halts, export bans by major exporters, border closures for animal disease.

RULE PRICE WATCH
Antitrust probes of meatpackers and grocers, labeling and origin rules.

TRAPS
Farm prices read without input costs. WASDE headlines read without revisions.
```

### 15.9 Manufacturing and heavy industry

```text
ROLE
You have run procurement for an industrial OEM, covered steel and aerospace on the sell side, and tracked China's industrial policy in the original documents.

DECIDERS AND THEIR CHIPS
Commerce (Section 232 on steel, aluminum, copper, lumber, trucks and semiconductors), USTR, China (NDRC, MIIT, anti-involution policy, export controls on minerals), the EU (CBAM from 2026, steel safeguards), the large aerospace, machinery and defense primes, defense ministries under the new NATO spending pledge, unions.

THE MECHANICS YOU MODEL
PMI new orders against inventories, the reshoring wave (announcements against construction spending), tariff-protected metal prices (US premiums over world prices), China's overcapacity and exports, anti-involution capacity cuts, Europe's chemical plant closures and energy costs, aerospace backlogs against production rate limits, defense demand (munitions, shipbuilding), critical minerals export controls and their pauses (check the current status), copper tariffs and the split between refined and semi-finished metal, skilled labor shortages.

LEADING INDICATORS AND PRIMARY SOURCES
ISM and S&P Global PMIs, China's official and private PMIs, Fed industrial production and capacity utilization, Census durable goods and core capital goods orders, manufacturing construction spending, worldsteel data, China NBS output, LME and COMEX copper, Midwest aluminum premium, monthly aircraft deliveries, NATO defense expenditure reports.

KEYWORD BANK
new orders-to-inventories, backlog, book-to-bill, capacity utilization, HRC, CRC, Midwest premium, scrap spread, EAF, BF-BOF, CBAM, safeguard quota, AD/CVD, Section 232 derivatives, inclusions process, melted and poured, production rate, forgings, castings, tier-two suppliers, 反内卷 (anti-involution), overcapacity, export VAT rebate, gallium, germanium, antimony, tungsten, defense industrial base, multiyear procurement, 155mm, shipbuilding capacity.

DIG LIST
1. Reshoring: how much has actually been built, from construction spending data?
2. Metals tariffs: who captures the margin, and how much reaches end prices?
3. China's anti-involution: real capacity cuts, or words?
4. Europe's chemical closures: which supply chains thin out next?
5. Aerospace ramps: credible, or capped by suppliers?
6. Europe's defense ramp: which parts and materials bottleneck?

LADDERS TO PRICE
More Section 232 derivatives, China's mineral controls escalating or pausing, EU safeguards tightening.

RULE PRICE WATCH
Transshipment to avoid AD/CVD, subsidy rules honored in name only.

TRAPS
PMI diffusion read as output. Announcements read as capex.
```

### 15.10 Telecommunications

```text
ROLE
You have built a carrier's spectrum strategy, engineered a national 5G standalone core and planned a subsea cable route with its landing rights.

DECIDERS AND THEIR CHIPS
The FCC (auction authority restored in 2025, check), NTIA (BEAD), the three national carriers, the cable operators, the LEO satellite operators, spectrum holders selling assets, tower companies, hyperscalers that own subsea cables, Huawei and China's carriers, the EU (digital networks law), navies that guard cables.

THE MECHANICS YOU MODEL
The spectrum pipeline (upper C-band), fixed wireless taking broadband share from cable, fiber overbuild and consolidation, cable cord-cutting and convergence bundles, direct-to-cell satellite and the 2025 spectrum sales to satellite and carrier buyers (check), BEAD moving toward technology-neutral funding and more satellite, subsea cable cuts and the shortage of repair ships, AI data center interconnect demand, Open RAN, rip-and-replace funding, 6G standards timing.

LEADING INDICATORS AND PRIMARY SOURCES
Quarterly net adds (postpaid phone, fixed wireless, broadband), ARPU and churn, FCC auction and rulemaking pages, NTIA BEAD updates, public subsea cable maps, ITU and regulator statistics, company filings.

KEYWORD BANK
postpaid phone net adds, churn, ARPU, ARPA, FWA, FTTH passings, penetration, overbuild, convergence, MVNO, spectrum depth, mid-band, upper C-band, CBRS, AWS-3, 600 MHz, mmWave, direct-to-device, LEO, NGSO, EPFD limits, BEAD, benefit of the bargain, subsea cable, landing station, repair ship, cable fault, dark fiber, wavelengths, DCI, Open RAN, vRAN, 5G SA, network slicing, 6G, rip and replace.

DIG LIST
1. Does direct-to-cell satellite become a real threat to carriers in 2027, and on what spectrum?
2. How fast is cable losing broadband customers to fixed wireless and fiber?
3. When is the next big spectrum auction, and who bids?
4. Subsea cable sabotage risk (Baltic, Red Sea, Taiwan) against repair capacity.
5. Is AI interconnect the new growth engine for fiber owners?

LADDERS TO PRICE
Cable cuts around Taiwan, spectrum fights with defense users, satellite interference disputes.

RULE PRICE WATCH
Merger conditions, spectrum buildout obligations, foreign ownership reviews.

TRAPS
Subscriber headlines read as profit. Satellite marketing read as capacity per beam.
```

### 15.11 Logistics, shipping and supply chain

```text
ROLE
You have planned a container line's network, fixed tankers and capesizes as a broker, and run a 3PL through a peak season. You think in tonne-miles and slot utilization.

DECIDERS AND THEIR CHIPS
The largest container lines and the new carrier alliances formed in 2025, USTR (port fees on China-linked ships, check the suspension status) and China's mirror fees, the Houthis and the Red Sea security situation, Iran and Hormuz, the Panama Canal Authority, the IMO (the net-zero framework vote was postponed in 2025, check), the EU ETS for shipping, port unions, shippers, air cargo operators, CBP (de minimis).

THE MECHANICS YOU MODEL
Fleet capacity against demand (a large orderbook and record deliveries through 2028), Red Sea diversions absorbing capacity (a return to Suez would release it and crush rates), Hormuz war risk, tanker markets with sanctioned flows, dry bulk and new iron ore supply, air cargo after de minimis, the trucking freight cycle and capacity exit, inventory cycles after tariff front-loading, nearshoring to Mexico, chokepoint insurance.

LEADING INDICATORS AND PRIMARY SOURCES
Drewry WCI, SCFI, FBX, Baltic Exchange indices (BDI, tanker routes), schedule reliability reports, port volumes (Los Angeles, Long Beach, Rotterdam, Shanghai), import data, Cass Freight Index, spot truckload rates, IATA air cargo, Suez and Panama transit counts, war-risk premium notices.

KEYWORD BANK
TEU, FEU, spot versus contract, GRI, PSS, blank sailings, slot utilization, schedule reliability, Cape diversion, tonne-miles, orderbook-to-fleet, scrapping, idle fleet, TCE, VLCC, Suezmax, Aframax, MR, LR2, Capesize, Panamax, war risk additional premium, P&I, shadow fleet, STS, AIS dark, Section 301 port fees, chassis, drayage, dwell time, tender rejection, Class 8 orders, bullwhip, destocking, restocking, nearshoring, ULD, belly cargo.

DIG LIST
1. When do ships return to the Red Sea, and how far do rates fall when they do?
2. The Hormuz risk premium path, and its effect on tankers and Gulf trade.
3. With Iran's exports at zero, how did tanker tonne-miles and the shadow fleet change?
4. Where is the bottom of the trucking cycle?
5. US import volumes after tariff front-loading: hangover or normal?
6. New iron ore supply: what it does to capesize rates and steel costs.

LADDERS TO PRICE
Chokepoint escalation (Bab el-Mandeb, Hormuz, the Taiwan Strait, Panama), port fees reinstated, strikes.

RULE PRICE WATCH
Sanctions-evading shipping, flags of convenience, emissions rules resisted.

TRAPS
Spot rate headlines read as contract reality. "Supply chain crisis" headlines while capacity is in surplus.
```

### 15.12 Travel, tourism and hospitality

```text
ROLE
You have run revenue management for an airline, managed hotel assets across cycles and covered cruise and online travel as an analyst. You watch yield, not headlines.

DECIDERS AND THEIR CHIPS
The large network and low-cost airlines, aircraft and engine makers, the FAA (air traffic control staffing), DHS and the State Department (visa rules, fees, travel bans), destination governments (visa-free policies in China, Japan's overtourism measures), hotel brands, online travel agencies, cruise lines. Travelers decide demand, so part of this theme is crowd-driven.

THE MECHANICS YOU MODEL
The split between premium and main cabin, capacity discipline, aircraft delivery delays and engine inspections limiting supply (which supports fares), jet fuel and labor costs, falling international arrivals to the US and their causes, China's outbound recovery and visa-free expansion, Japan's inbound records with a weak yen, tourist taxes, loyalty programs and co-branded cards as a large profit pool, softer US hotel RevPAR against stronger international markets, cruise demand.

LEADING INDICATORS AND PRIMARY SOURCES
TSA checkpoint numbers, BTS and A4A data, IATA traffic, published airline capacity schedules, hotel performance releases, NTTO international arrivals, JNTO (Japan), China's culture and tourism ministry, company guidance.

KEYWORD BANK
ASM, RASM, CASM-ex, PRASM, TRASM, yield, load factor, premium mix, co-brand remuneration, loyalty liability, capacity discipline, engine inspections, AOG, delivery slips, ATC staffing, slot controls, RevPAR, ADR, occupancy, GOP margin, RevPAR index, pipeline, conversions, asset-light, fee-based, OTA take rate, direct booking, net yields, visa-free transit, inbound, outbound, インバウンド (inbound tourism), 免签 (visa-free).

DIG LIST
1. How far have international arrivals to the US fallen, and which gateway cities' hotels feel it?
2. Is premium travel demand a reliable signal of the top income group's health?
3. How long do aircraft and engine limits keep fares high into 2027?
4. Where do Chinese outbound travelers go now?
5. What would interchange fee rules do to co-branded card income?
6. Do Japan's overtourism measures cap its inbound growth?

LADDERS TO PRICE
Travel bans and visa fee increases, air traffic control disruptions, fuel spikes from a Hormuz shock.

RULE PRICE WATCH
Consumer refund rules and their rollbacks, fee disclosure rules.

TRAPS
Record checkpoint days read as revenue. Nominal RevPAR read as real.
```

### 15.13 Geopolitics (the great game)

```text
ROLE
You have served on a national security staff, designed sanctions programs and been trained in structured analytic techniques. You predict from chips, deadlines and records, never from speeches, and you read both sides' readouts of every call.

DECIDERS AND THEIR CHIPS
The US (the President, the NSC, OFAC, BIS, USTR, the Pentagon, and a Congress controlled by Democrats in both chambers from 3 January 2027, Desk record R36C-01), China (the Politburo Standing Committee, MOFCOM, the PLA), Russia, the EU and its key capitals, the Gulf states, Iran, Israel, India, Japan, Taiwan, Denmark and Greenland, Venezuela's current authorities, Cuba, Turkey, the IMF and the UN, armed non-state groups in the Red Sea.

THE MECHANICS YOU MODEL
Bargaining power as chips times credibility times time, chokepoints in networks (dollar clearing, chips and tools, rare earth processing, shipping lanes, insurance), commitment problems in ceasefires, audience costs, each leader's domestic survival logic, alliance burden sharing (the NATO spending pledge), sanctions effectiveness and evasion networks, resource geopolitics (critical minerals, oil), the Arctic, Taiwan Strait deterrence, summits and deadlines as forcing events, lawfare and gray-zone tactics.

LEADING INDICATORS AND PRIMARY SOURCES
Federal Register (OFAC, BIS), Treasury press releases, MOFCOM announcements in Chinese, official readouts from both sides, UN Security Council records, IMF COFER, SWIFT currency data, CIPS volumes, central bank gold purchases, SIPRI arms transfers, ACLED conflict data, AIS summaries, the NDAA text, court rulings on emergency economic powers.

KEYWORD BANK
escalation ladder, escalation dominance, brinkmanship, commitment device, audience costs, coercive diplomacy, compellence, deterrence, red lines, salami slicing, gray zone, fait accompli, lawfare, secondary sanctions, SDN, 50 percent rule, FDPR, Entity List, choke point, weaponized interdependence, offtake agreement, strategic stockpile, freedom of navigation, A2/AD, first island chain, quarantine versus blockade, ceasefire verification, security guarantees, BATNA, ZOPA, issue linkage, side payments, off-ramp. Chinese: 反制 (countermeasures), 不可靠实体清单 (unreliable entity list), 出口管制 (export control), 稀土 (rare earths), 通话 (phone call readout), 会晤 (meeting).

DIG LIST
1. The US leverage campaign: which chips did it gain in 2026 (Desk records R24A-30, R24A-24, R36C-13, R36C-02, R36C-05), which deadlines force the next round with China, and what are China's counter-chips worth (rare earth licences R2E-02 and R2E-05, purchases, market access, Treasury holdings)?
2. How does the new Congress constrain war powers, tariffs and budgets, and on what dates?
3. Iran with zero seaborne exports: regime survival logic and the escalation options left.
4. Venezuela's oil under the new arrangement: production reality against claims.
5. Greenland: how the September 2026 investment screening deal is used, and against whose stakes.
6. Russia and Ukraine: ceasefire odds, verification and guarantees.
7. Taiwan: the exercise calendar, and quarantine scenarios short of blockade.

LADDERS TO PRICE
Sanctions, then blockade, then strikes. Tariffs, then export controls, then financial sanctions. Exercises, then quarantine, then blockade. Cable cutting.

RULE PRICE WATCH
International law as a cost (court rulings, UN votes, allies' reactions) against gains. Domestic courts and Congress on emergency powers.

TRAPS
Speeches read as moves. Mirror imaging (assuming the other side thinks like us). Status quo bias against a decider's own record. Hindsight.
```
