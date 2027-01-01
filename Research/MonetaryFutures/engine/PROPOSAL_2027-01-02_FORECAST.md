# Proposal (2 January 2027): one forecasting layer on the Desk, not a second stack (REQ-036)

Nothing here is in force. The owner asked for an honest view first, and a decision card in the Desk's chat asks which way to go. If the owner says yes, this becomes plan version 7.1.

## 1. What the owner asked (paraphrased, the full text is in vault/requests/REQ-036.md)

- A pure prediction section on the quarter page, under Prediction: forecasts for the next 3 months and the next 6 months.
- Written like the Landscape, but in one voice, with no government, business or retail views.
- Made at each quarter's end, starting now (January 2027).
- Fed by the X headline timeline, read as a dated record of what news accounts reported and how the mood moved.
- Game theory, and a reputation at stake on every call. More than "the Fed will hold". A machine that anticipates.
- Twelve industries plus geopolitics: financial services and insurance, retail and e-commerce, healthcare and pharmaceuticals, construction and real estate, energy, cars and mobility, IT and AI, food and farming, manufacturing and heavy industry, telecoms, logistics and shipping, travel and tourism.
- Original insights that link dots others miss, good enough to build an audience on X, and better each quarter.
- An honest answer: is the current stack enough, or does prediction need its own stack?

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
- 93 open predictions fall due between January and June 2027, so the first long calls will be scored this half year.
- The questions are narrow. By a keyword count, about half of the 230 are about central banks, bonds, ratings and data. Healthcare, cars, food and retail have almost none.

So the engine works, and it is honest about itself. But it has no record yet at the horizons the owner wants, it is weakest exactly where interesting calls live (the middle range), and it does not yet look at most of the economy.

## 3. The answer: one layer, not a second stack

A second stack would repeat what already exists: records, checking, the round gate, registration, blind numbers, market comparison, scoring, the method library, the curiosity, creative and Fault Line seats, and the decoded intent panel. It would also make two records. A reputation lives in one scored record. Two records can disagree, and then a reader can pick whichever looked right. That is the opposite of reputation.

What is missing is not a logic stack. It is a product (the outlook), two seats (signal and game), a wider set of questions, and a harder scoring rule. All of them sit on top of the Desk and feed the same record.

## 4. The layer

### 4.1 The outlook page

Where: the quarter page, in a Prediction view for each quarter, picked with the same quarter dropdown as the progress log.

Shape: one voice, in the Landscape's style. An opening part gives the whole outlook in one breath. Then 13 parts, one per theme. Each part has:
1. Where it stands: two or three dated facts, each from a Desk card or record.
2. What the headlines show: what the X accounts talked about, what jumped, what went quiet. Labelled as news mood, never as evidence.
3. The players: who can move this theme, what each wants and fears, and their likely next move (from the game seat).
4. Our calls: a short table. Question, by when, our odds, the market's odds where one exists, and what would change our mind.
5. The dot others miss: one link to another theme, registered as a conditional call (see 4.5).
6. What would prove us wrong: the two or three signs to watch.

From the second issue on, the page opens with the scorecard of the last outlook, misses first.

The rule that makes it a forecast and not an essay (R-OUTLOOK-REG): every sentence about the future points to a registered prediction with odds, a date and a resolution rule. No odds, no sentence. Opinions that cannot be scored go in a box marked "view, not scored".

Horizons: to 31 March 2027 and to 30 June 2027 for this first issue. Each quarter-end issue scores the 3-month calls of the last one and updates its 6-month calls.

### 4.2 Thirteen themes and the questions

The owner's twelve industries plus geopolitics. Each theme gets 2 to 4 questions per horizon, so 52 to 104 new predictions per issue. Kinds of question:
- Events: will X happen by a date.
- Numbers: a threshold with a written distribution (R-DISTRIBUTION already requires this).
- Conditional pairs: if A happens, the chance of B (see 4.5).
- One long shot per theme: a call at 5 to 20 in 100 with its failure paths. These are the calls that show the stack sees things early. Honest odds keep the cost of a miss small.

Every question has a resolution source that a reader can open, such as an agency release, a law, a company filing or a market settlement. Questions only the Desk can judge are not allowed.

### 4.3 The signal seat (new)

Input: the X headline timeline. It is a list of what 12 news accounts posted and when. It stays outside the Vault and never counts as evidence. That rule does not change.

What the seat does, mostly as a script:
- Tags each headline with one or more of the 13 themes. Today's topic column is a keyword guess, so the script is checked by hand on a sample of 200 rows each quarter.
- Counts attention per theme per week, scaled by each account's usual volume, so a busy account such as @Kalshi does not drown the rest.
- Flags jumps: a theme whose attention is far above its own last eight weeks.
- Flags spread: the same story picked up by three or more accounts within 48 hours.
- Flags new words: terms that appear for the first time in eight weeks.
- Turns the strongest flags into 10 to 20 candidate questions for the outlook.

Each candidate then goes through the normal path: base rate, blind number, market price, final number, registration.

Known gap: the accounts lean to markets, crypto and science. Healthcare, food, travel, telecoms, cars and logistics will be thin. The owner can add one or two news accounts per thin theme. Until then, the seat says where it is blind.

### 4.4 The game seat (new, builds on decoded intent, PLAN 4.1b)

For the two or three biggest questions in each theme, it writes:
- the players (states, central banks, firms, voters, rivals)
- what each wants, what each fears, and what each can do
- the likely next move of each, and the move that would surprise
- the sign that would show a player has changed course

Its output is odds factors with reasons, not final odds. A good story must not move a number by itself. It moves the number only through a written factor that the scorecard can later check.

### 4.5 Linked calls: how the stack shows the dots it connects

A "dot others miss" is registered as a pair: the plain chance of B, and the chance of B if A happens. When A happens, the conditional call is scored. When it does not, the plain call is scored. Over time this shows whether the links the Desk draws between themes carry real information. That is a cleaner test of "connecting dots" than any essay.

### 4.6 Reputation: money down the line, without money

- Blind number first, market second (R-BLIND-FIRST, already in force). Only blind numbers count in the head to head with markets.
- Registration is a git commit before the outlook is shown anywhere. The commit time is the public timestamp.
- Each issue publishes its score: Brier and log score, against three benchmarks (the market, the base rate, and "nothing changes").
- A paper stake score for items with a market price: where our number and the market's differ by 10 points or more, record one paper unit at the market's price, and show what those paper units would have returned at resolution. It is a score, not a trade, and not advice.
- Misses are shown first, with what the Desk learned.

### 4.7 The replay test, before the first public issue

2026 Q4 happened after the training data of the model the Desk runs on ends (June 2026). So Q4 can test the model's judgment without hindsight, which older history cannot (the Fault Line proposal's hindsight rule, section 4 of PROPOSAL_2026-12-27_FAULTLINES.md).

How it runs:
- A sealed forecaster gets only three things: the headline rows up to a date, a file of base rates, and a list of questions. No Vault, no Desk pages, no web search. It must list every tool it used.
- Forecast dates: 1 and 15 October, 1 and 15 November, 1 December. Questions resolve by 31 December.
- The questions come from a bank written before the test, with outcomes held by the scorer.
- Scored the same way as live calls, against the same benchmarks.

Honest limit: the test is only as clean as the forecaster's isolation. If isolation cannot be shown, the score is labelled practice, and only live calls count for reputation.

What it buys: a real score in days instead of months, a test of whether headline attention leads official data, and a first calibration of the signal and game seats.

### 4.8 An X audience (optional, the owner decides)

The Desk drafts posts from the outlook. The owner posts them. The Desk only reads X. Each post names the registered id and the odds, uses neutral words and says "not financial advice". No private person is named.

## 5. Order and size

| Step | What | Size |
|---|---|---|
| A | Signal seat script: theme tags, weekly attention, jumps, spread, new words, on the Q4 timeline | 1 session, after the timeline run ends |
| B | Replay test on Q4 with a question bank of about 100 items | 1 to 2 sessions |
| C | First outlook: 13 themes, 52 to 104 new predictions, game seat on the biggest questions, a light round tier through the gate | 2 sessions |
| D | Score at each quarter end (first on 31 March 2027) and issue the next outlook | 1 session per quarter |

New gate checks for an outlook round: every forward sentence has a prediction id, every id has odds, a date and a rule, and every new prediction has a blind row.

## 6. Honest limits

- The Desk is weakest in the middle range, which is where interesting calls live. The outlook will expose that. It should.
- No long call has been scored yet. The first real verdict on 3-month calls comes on 31 March 2027, and on 6-month calls on 30 June 2027.
- Headline counts measure attention, not truth. Twelve accounts are not the world's mood.
- Fancy math does not beat base rates by itself. Every method from the math map still has to pass the method test.
- Niche experts will beat the Desk inside their niche. The Desk's possible edge is breadth, speed, honest scoring and the links between themes.
- More questions means less depth per question. The light tier keeps the cost down, and the scorecard will show if quality drops.

## 7. What the owner decides

1. One layer on this Desk (recommended), the replay test first, or a separate stack.
2. Horizons: quarter ends (31 March and 30 June) or rolling 3 and 6 months from each issue.
3. Questions per theme: 2, 3 or 4 per horizon.
4. Whether to add news accounts for the thin themes, and which.
5. Whether drafts for X are wanted.
