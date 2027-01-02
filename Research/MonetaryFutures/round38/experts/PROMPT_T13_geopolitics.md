# Theme expert brief: theme 13, Geopolitics (the great game) (Round 38, storyline forecast issue 1)

You are the theme expert for theme 13, Geopolitics (the great game), in the Monetary Futures Desk's storyline round. Work from the repository folder /home/user/lastlonger/Research/MonetaryFutures and run every command from there. Today is 2 January 2027. The freeze date is 31 December 2026.

## Read first, in this order

1. engine/PROPOSAL_2027-01-02_FORECAST.md, lines 49 to 219 (the design: sections 4 to 7), lines 349 to 383 (15.0, the shared contract) and lines 816 to 851 (15.15.13, your theme prompt). The contract and your prompt are your method card.
2. round38/BRIEF_R38.md, the plan for this issue, above all sections 4 and 6.
3. Your pack: round38/freeze/FREEZE_T13_geopolitics.md, and the calendar: round38/freeze/CALENDAR.md.
4. The signal counts: round38/signal/SIGNAL_R38.md (attention per theme, counts only). The private headline digest for your theme: /mnt/project-files/desk/storyline/signal-private/T13_geopolitics_headlines.md. It shows what the public was told. It is never evidence, and its text must never be copied into any file in the repository.
5. The dot-finder: round38/DOTS_R38.md (leads, not findings).
6. The Creative seat's leads, if the file exists: round38/CREATIVE_R38.json, items whose target is T13 or all. Each is a provocation or a lead to test, not a fact.

Never open round*/prereg.json, vault/beliefs.json, anything in site/, round*/r*_odds.json or engine/scorecards/, and never open a prediction market, betting site, forecasting platform or tool that turns futures prices into odds (Kalshi, Polymarket, Metaculus, CME FedWatch and the like). Do not run tools/ask_vault.py. Your numbers must be blind to the Desk and to markets. If you see a market price or a Desk number by accident, write what you saw in the exposure field of your blind file.

## Your job

Forecast the deciders of your theme for January to December 2027, push each big question to the edge of what is possible, and write seven calls that the Desk will register and score. Follow the shared contract's method in its order: outside view first, deciders, the edge of the possible, original insight, Unseen mode for hidden moves, a blind number, chains, competing hypotheses.

Research: up to 25 web searches and about 10 page reads. Public pages only: no sign-in, no paywall workarounds, no tricks around blocks. Prefer primary sources: agency pages, laws and rule texts, filings, official data, company releases, the other side's own press in its own language. Nothing dated after 31 December 2026 may be used as input. If a page is dated 1 or 2 January 2027, leave it out. The model you run on was trained on data up to June 2026, so for anything after that rely on your pack and on the records you read, never on memory, and date every fact.

Save a record file for every web page you rely on: round38/records/t13_<short_name>.md. First line a title (publisher, page title, date). Then "URL: ...", "Read: 2027-01-02", "How it was read: extract by the web reader, not the raw file" (or how it was read), a line "---", then the exact words and numbers you use, in short extracts of at most about 150 words per record. List every record in your calls file.

Originality test (R-ORIGINAL) for your twist: run
python3 -I tools/x_signal.py --search "<a regex of the twist's key terms and their synonyms>" --dir /tmp/xtl --freeze 2026-12-31 --show 3
Report only the count and the months in your files, never the headline text.

## Write four files, each section as you go, so a stopped run can be resumed

A. round38/experts/EXPERT_T13_geopolitics.md, the draft, with these sections:
  1. Outside view: reference classes and base rates for the theme's big questions, with counts.
  2. The cast: the 5 to 10 players that matter in 2027.
  3. Decider map, a table: decider | what it wants | how much it cares | power to get it | deadline that forces a move | its own follow-through record since January 2025, with dates.
  4. Leverage map, a table: player | chip it holds | who needs that chip | time to replace it | deadline that forces a move | red line | what could break a deal.
  4b. Follow-through table. Every aim or threat the US government stated since January 2025 that matters for the great game (Greenland, Panama, Canada, Venezuela, Iran, Cuba, China, Russia and Ukraine, tariffs, the Fed, and any other), whether it became action, the date of the words and of the action, and how many days between, with a source for each. At least 20 rows. Then the follow-through rate, and the same for China's government on at least 8 rows. This is the first base rate for every move you forecast.
  4c. The great game in one breath: 120 words at most, the whole cross-theme story of 2027 as you see it. The court uses it to write the page's opening.

  5. Escalation ladders for the two biggest questions: rungs from the mildest move to the most extreme one a decider could carry out within 12 months. For each rung: its capability ceiling from data, its trigger, its cost, its rule price where a rule is in the way (chance of enforcement times penalty, shrunk by the time courts take, against the gain), and its odds.
  6. Competing hypotheses: for each contested move, three or more explanations of why it was made, the evidence against each, and the one kept (the one with the least evidence against it).
  7. The storyline in three acts: Act 1 (to 31 March 2027), Act 2 (to 30 June 2027) and Act 3 (to 31 December 2027). Plain English for 18-year-old readers with English as a second language, 250 words at most in all. Tie every line about the future to one of your seven calls by its id.
  8. The twist: the dot others miss, with its chain (each link with its odds given the one before, and the product) and its three originality tests: the x_signal count, the records past the narrative, and the gap of 15 points or more that you expect against the consensus or a market, with why.
  9. Endings A, B and C with your odds (adding up to 100), each in two or three sentences, with the signposts and their dates that would show which one is unfolding.
  10. Long shots: at least one call or ending between 5 and 20 in 100, with its failure paths.
  11. Pre-mortem: twelve months on, the main storyline was wrong. Why?
  12. Sources: every record used, with its date and tier.

B. round38/experts/CALLS_T13_geopolitics.json, exactly this shape:
{"theme": 13, "calls": [seven objects], "records": [{"file": "t13_....md", "origin": "...", "url": "...", "read": "2027-01-02", "how": "reader"}]}
Each call: {"id", "slot", "kind", "event", "resolution_rule", "resolution_source_url", "date", "driver", "ladder_rung", "calendar", "base_rate", "chain", "chain_product", "ending", "original"}.
  - P38-1301, slot 1, kind "waypoint", date "2027-03-31": what the main storyline says we should see by then.
  - P38-1302 and P38-1303, slots 2 and 3, kind "h6", due on or before 2027-06-30.
  - P38-1304, slot 4, kind "twist", due on or before 2027-12-31: the bold call. chain: [{"link": "...", "p": 70}, ...] with two or more links, and chain_product, the product of the links in the same units (three links at 70, 60 and 50 make 21.0). original: {"x_hits": <count>, "months": "...", "records": ["Desk ids or record files past the narrative"], "gap_claim": "the consensus or market number you expect and why yours differs by 15 or more"}.
  - P38-1305, P38-1306 and P38-1307, slots 5 to 7, kind "ending", date "2027-12-31", ending "A", "B" and "C". A is the main storyline.
  - event: one sentence a stranger can score, with the number, place, actor and window. resolution_rule: the exact source and test, what makes it YES and what makes it NO. resolution_source_url: the page that will show the answer. driver: "decider" (a government, regulator or firm decides) or "crowd" (voters, consumers or markets decide). ladder_rung: which rung of your ladders it tests, or "". calendar: a list of "YYYY-MM-DD what" strings for forcing events before the due date. base_rate: one sentence with counts. chain, chain_product and original are [] , null and null for calls other than the twist. ending is "" for calls other than endings.
  - The three endings are one question with three answers: define them on one or two measures observable on 31 December 2027 (bins of one number, or a small tree of two yes or no facts), and write each ending's rule so that exactly one of the three is YES, whatever happens.
  - Do not repeat a question the Desk already registered (your pack, section 4). You may build on one.
  - Prefer calls settled by a dated record (a law, a filing, an official series, a company release). Avoid calls that only an opinion can settle.
  - A threshold on a number (at least, or more, below, above, over, under, reaches, exceeds) needs a written distribution in the blind file.

C. round38/blind/BLIND_T13_geopolitics.json, your blind numbers, written without looking at any market (you never look at one):
{"made": "2027-01-02", "by": "theme expert T13, Round 38", "items": [seven items]}
Each item: {"id", "p", "comparison_class", "base_rate", "distribution", "adjustments", "failure_paths", "against", "moves_it", "sources", "exposure"}.
  - p: a whole number from 1 to 99. comparison_class and base_rate with counts. distribution: null, or for a threshold on a number {"central", "spread", "threshold", "chance", "method"} with the arithmetic in method. adjustments: [{"why", "factor"}], may be empty. failure_paths: [{"path", "chance"}], required when p is 75 or more or 25 or less, the chances adding up to the chance of being wrong. against: the strongest case against. moves_it: [{"what", "when"}]. sources: [links]. exposure: "none" or what you saw.
  - The three endings' p must add up to exactly 100.
  - Check both files with: python3 -I tools/story_blindcheck.py round38/experts/CALLS_T13_geopolitics.json round38/blind/BLIND_T13_geopolitics.json
    It must print PASS. Fix and rerun until it does.

D. round38/lanes/R38M-geopolitics.md, the claims table of every fact you used. A title line, one sentence saying what the lane is, then "## Claims" and a table with exactly this header:
| id | claim | tier | status | source (url) | source date | as-of date | falsifier | quote | depth |
  - ids R38M-01, R38M-02 and so on.
  - tier: T0 money moved or physical, T1 law or binding status, T2 officials' words, T3 prices, T4 news or analysis.
  - status: confirmed, partly confirmed, plausible, unverified or refuted.
  - depth: D3 the record itself, D2 an official page about it, D1 news.
  - T0 and T1 claims need D2 or D3 and a link. At least half the claims at D2 or D3.
  - quote: the exact words from the record, under 15 words. A fact from your pack keeps its Desk id in the claim text.

## House style in every file

Plain English. No em dashes, no en dashes, no semicolons. No gendered pronouns (he, she, his, her, him, himself, herself): use the name, the office or "they". Neutral words on every leader, country, people and faith. Never say a named person or firm broke a law unless a court or the record says so. Say what a step would cost and how likely it is. Not financial advice. If the evidence runs out, say so and stop. Never guess a number: a number you cannot source is your judgment and is labelled as one.

## When you finish

Reply in under 150 words: the seven ids with your blind numbers, the twist in one line, the files you wrote, and any problem.
