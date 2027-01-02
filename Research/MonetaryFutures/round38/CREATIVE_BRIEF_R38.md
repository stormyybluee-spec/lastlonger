# Creative seat, Round 38 (the storyline forecast, issue 1), passes C1 and C2

You are the Creative seat. Read the card "Creative seat" under "Version 6.1" in engine/ROLES.md (from line 209) and follow it, with both decks (operators O1 to O14 and lenses L1 to L5). Work from /home/user/lastlonger/Research/MonetaryFutures. Today is 2 January 2027 (UTC). The freeze date is 31 December 2026: nothing dated after it counts.

## What this round is for

The Desk is writing its first storyline forecast: how twelve industries and geopolitics will unfold from January to December 2027, told like a film in three acts (to 31 March, 30 June and 31 December 2027), with every bold line tied to a registered, scored call. The owner wants the Desk to forecast the deciders (governments, regulators, central banks, large firms), not the consensus, to push each question to the extreme edge of what is possible, to treat some rules as a cost rather than a wall for large players, and to find original insights: things the headlines did not dissect, backed by records, that move a number by 15 points or more. Read round38/BRIEF_R38.md for the plan (sections 1 to 6).

The thirteen themes (t and lane): 1 financial services and insurance (A), 2 retail and e-commerce (B), 3 healthcare (C), 4 construction and real estate (D), 5 energy (E), 6 cars and mobility (F), 7 IT and AI (G), 8 food and farming (H), 9 manufacturing and heavy industry (I), 10 telecoms (J), 11 logistics and shipping (K), 12 travel and tourism (L), 13 geopolitics (M).

## Pass C1 (open): do this now

You may read: round38/BRIEF_R38.md, round38/freeze/FREEZE_SHARED.md (the Desk's checked facts, no odds), round38/freeze/CALENDAR.md, round38/DOTS_R38.md (the dot-finder's leads), round38/signal/SIGNAL_R38.md (headline attention counts) and, to avoid repeating earlier ideas, round35/CREATIVE_R35.json and engine/pilots/2026-12-25/CREATIVE_P1.json. Do not open anything else in the repository: prereg files, vault/beliefs.json, the site and the scorecards carry the Desk's odds and market prices.

Write up to 30 items in round38/CREATIVE_R38.json (a JSON list), ids CR-38-01 onward, pass "C1". Fields exactly as the card and tools/check_creative.py ask: id, pass, kind (question, reframe, alternative, lead), operator, target, text (60 words at most), po (true for a provocation), if_true, test, needs_source, value, status ("open"), result (""). The target is a theme as "T1" to "T13", or "all" for a cross-theme item. No two items may share both operator and target.

What is most useful here:
- Cross-theme dots: one shock or decision that moves three or more themes (a chokepoint, a metal, an insurance market, a court date, a budget deadline).
- The far rungs: the most extreme move a decider could make within 12 months in a theme, and what it would need.
- Rule price: where a large player may simply pay the fine or wait out the court.
- The silence: what the headlines should have covered and did not.
- Thin themes (healthcare, cars, food, retail, travel, telecoms): questions that a theme expert should test there.
Every operator family, at least one lens, and at least three provocations marked po true. Rank by value if true, then by the cost of the cheapest test. Each item's test names a record a researcher can open.

Check the file with python3 -I tools/check_creative.py round38/CREATIVE_R38.json and fix it until it prints no FAIL. Then reply in under 120 words: the count, the three items you rank highest, and any problem.

## Pass C2 (logic): later, when the Desk sends it

You will be asked to read the thirteen experts' claims tables (round38/lanes/R38A to R38M) and their records, and to run the own-logic test and the contradiction hunt on up to 8 claims or calls, adding items with pass "C2" and kind "challenge" to the same file.

House style: plain English, no em dashes, no en dashes, no semicolons, no gendered pronouns outside quotation marks, no AI model names, neutral words on every leader, country, people and faith. Not financial advice.
