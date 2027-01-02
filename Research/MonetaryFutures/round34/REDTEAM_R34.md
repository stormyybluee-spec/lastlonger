# Round 34 red team: attack on the four lanes, the answers file, the predictions and the cards

Red team, Round 34, written 2026-12-24. One agent covering the voices below (PLAN 4.1, Standard tier). The same agent wrote the lanes, which makes this a weaker check than an independent red team. Inputs read: round34/BRIEF_R34.md, REQS_R34.md, the four lane files, VERIFY_R34.md, QUESTIONS_R34.md, prereg.json, r34_data.json and site/r34_odds.json. General education, not advice.

## Verdict

Ready to register after fixes. The numbers are strong (20 recomputed checks and 28 quotes found in the saved records, see VERIFY_R34.md). The biggest risk in a round built on one interview is fairness to the speaker: the Desk must not turn a loose remark into a "gotcha", and it must not let a famous pioneer's word stand in for a record. The cards say what the record shows, credit what the speaker got right (the history, the Adam Smith point, the deepfake risk), and mark the one clear error (the switchboard claim) without mockery. The second risk is the time frame: 2026 was a bad year for Bitcoin, and the cards say "in 2026" every time.

## Findings

| finding | voice | where | attack | severity | fix | status |
|---|---|---|---|---|---|---|
| RT-01 | Bitcoin supporter | R34B-01, R34B-02, B2 | "One bad year says nothing. Over ten years Bitcoin beat gold and the dollar." | high | Every row and card says "in 2026". The Desk holds no Bitcoin prices before 2025 in this round, so the long run is not judged | kept (time frame stated) |
| RT-02 | Crypto critic | R34B-06, R34B-09 | "Below 1% is a trick of the denominator: trading volume is huge, so any crime looks small." | medium | R34B-09 calls the speaker's point right on share and incomplete, and gives the record total (USD 154 billion at least) and the 162% rise | kept |
| RT-03 | Statistician | R34B-02 | Daily swings for Bitcoin (every day) and gold (working days) are not on the same clock | medium | R34B-02 now also gives the yearly figures (about 50.4% against 28.8%). The ranking does not change | fixed |
| RT-04 | Statistician | P34-01 | Replaying 2026's moves carries the year's downtrend into the next week | medium | The why_differ gives both: 66% with no trend, 77% with the replay. The Desk takes 70 between them | kept |
| RT-05 | Monetary economist | R34C-03 | "Deflationary" has one meaning in economics: prices fall in that money's terms. The Desk's "two readings" muddle it | medium | The verdict tests both readings because the speaker's words fit either, and says the long run fits the economist's reading while "gradually" fails both | kept |
| RT-06 | Energy analyst | R34C-01, R34C-02 | Home prices include taxes and grid fees. An energy money would use wholesale energy | medium | R34C-04 shows wholesale prices too, and they swing far more (minus 499.00 to 936.87 euros) | kept |
| RT-07 | Historian | R34C-06, R34C-07 | Ford's energy dollar is known from newspaper reports and later retellings. Details vary | low | Both rows are T5 plausible, with the 1921 newspaper named and the Library of Congress block logged (BLK-026) | kept |
| RT-08 | Labour economist | R34D-03 | Census "gainful workers" are not "positions". Farming may not count as one job title | medium | "Farmers (owners and tenants)" is one line in the census table, and it alone is 33.6 times the operators. The Desk checked only the farm rows, which is enough to refute the claim | kept |
| RT-09 | Labour economist | R34D-04 | O*NET counts wage and salary jobs only, so 38,900 understates people who answer phones | low | Stated in the gaps. The point (not zero, far below 1930) holds | kept |
| RT-10 | AI researcher | R34D-05, B6 | "Not yet" is too calm. A 19% gap for young workers is how job loss starts | medium | The answer and the cards call the gap the warning sign, and P34-11 sets a test for 2027 | kept |
| RT-11 | Quantum researcher | R34A-12, P34-02 | NIST's dates are for US federal systems, not a forecast of when a quantum computer can break Bitcoin | medium | R34A-12 says the dates are for federal systems. P34-02 uses them only as a sign that experts plan for the 2030s | kept |
| RT-12 | Market trader | P34-02 | The market at 31 may know something: Arkham could mislabel an address that then moves | medium | The why_differ names this risk. The Desk's 5 allows for it | kept |
| RT-13 | Bitcoin developer | R34A-07 | 20,129,475 is the most coins that could exist, not the coins that exist. Some were never claimed and some are lost | medium | The row now calls the schedule an upper bound | fixed |
| RT-14 | Source critic | R34B-06 | Chainalysis sells tracing tools and benefits from attention to crime | low | Graded B2 (a specialist firm), and paired with the Treasury's own review (T2) | kept |
| RT-15 | Conflict of interest reviewer | R34A-11, R34D-12, Q16 | The speaker's answer to deepfakes is the speaker's own product, and the kWh project seeks partners | medium | Said once, neutrally, at the top of the lanes and the answers. No product claim is graded | kept |
| RT-16 | Privacy officer | BRIEF_R34.md, R34D-11 | The first brief named the firm in the Hong Kong case, which no saved record names | medium | Name removed from the brief and the plan. The case is described from the government's reply | fixed |
| RT-17 | Privacy officer | all files | The owner's own words, the speaker's contact details | low | The owner's request is paraphrased, the transcript stays in vault/sources (not published), and no contact detail is copied | no change |
| RT-18 | Ethics reviewer | R34C-08 | The Iran row could read as blaming a nation for evading sanctions | medium | The row reports the speaker's claim and the data neutrally, and the card says what the record shows (energy turned into money under sanctions), not a judgement | no change |
| RT-19 | Plain-language editor | all cards | "Merkle tree", "proof of stake", "soft fork", "standard deviation", "ECDSA" are hard words for 18-year-old readers | medium | Each card explains the hard word in one short sentence or avoids it | fixed |

## Voices used

Bitcoin supporter, crypto critic, statistician, monetary economist, energy analyst, historian, labour economist, AI researcher, quantum researcher, market trader, Bitcoin developer, source critic, conflict of interest reviewer, privacy officer, ethics reviewer, plain-language editor (16 voices).
