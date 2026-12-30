# Round 35 brief: the Fault Line seat's first Full round. Seven fault lines, odds for each quarter, and a map from methods to the data to dig

Request: REQ-032 (kept whole in vault/requests/REQ-032.md). Opened 30 December 2026. Tier: Full under plan version 7.0 (Phase 7 of the proposal in engine/PROPOSAL_2026-12-27_FAULTLINES.md, REQ-031). The round gate is required (R-ROUND-GATE). Run by the main loop at the highest effort, with four helpers named by the approved plan: three blind estimators and the Creative seat.

## 1. What the owner asked, in plain words

1. Start Phase 7: one Full round on today's fault lines, with the new seat and the tested methods in use.
2. Make the method general, not only about 2008: the math and theory side should tell the digging side which thesis to test, which data points to find and which search words to use, so that the Desk makes dated predictions that get scored.
3. Whenever the Desk needs the browsing chat to search or fetch, put the item on the Desk browse list, and mark items already tried once, so the next run knows.

## 2. How the Desk reads the ask

The Phase 5 pressure scan (engine/faultlines/FL_2026-12-30.json) ranked seven candidate lines but wrote no odds. This round adds the numbers in the order the rules set: the questions and break definitions first, blind numbers from three estimators who never see a price or a Desk number, then market prices, then the Desk's own numbers in a court, then registration.

The answer to the owner's second question is a map with two parts (engine/faultlines/DIGMAP.json, checked by tools/dig_map.py):
- A general part, true for any line: each theory or tested method names the thesis it tests, the pattern in the data that would show it, the exact data points and where they live, the search keys (with operators and the local language), and the kind of dated prediction it can make.
- A part for each line: its thesis, the methods that apply, the data the diggers must collect (with status: have, need, browse list, blocked), and the predictions, each tagged with the methods behind it. When predictions resolve, tools/dig_map.py score shows which methods earned their place.

## 3. Beliefs to check

| id | belief | test |
|---|---|---|
| B1 | Private credit funds are already in a slow run | Repurchase requests and payouts at the largest nontraded funds in 2026 |
| B2 | The Treasury market's plumbing is thinner than in 2023 | The reverse repo buffer, bank reserves, repo rates against the Fed's rate, the standing repo facility |
| B3 | Japan's bond market is the most likely place for a sudden move | 30-year yields, auction demand, intervention records, the yen's speed |
| B4 | China has moved its hidden local debt onto the state in time | The swap programme, special bond quotas, home prices in 70 cities |
| B5 | Commercial property losses are past their worst | Bank delinquency, office bond delinquency, maturities due in 2027 |
| B6 | The AI build-out is funded by debt that a slowdown would break | GPU cloud firm debt, bond yields and ratings, the Nasdaq's distance from its record |
| B7 | The crypto loss stays inside crypto | Stablecoin supply, Strategy's sales and dividends, the GENIUS Act start |

## 4. What a good answer has

- For each line: a break definition that a stranger can score, blind odds and Desk odds for each of the eight quarters of 2027 and 2028, a confirmed clock or a watch status, tripwires, the dig list, and predictions tagged with methods.
- The S4 ruling: whether the combined odds of a break move the Desk's 15 for a disorderly reset in H0.
- The browse list: every item the Desk needs from the browsing chat, with a column saying what was already tried, when, and what happened.

Not financial advice. Information, not instruction.
