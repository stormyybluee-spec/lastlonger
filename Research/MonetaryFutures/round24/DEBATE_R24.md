# Round 24 court: rulings on the verifier and the red team

Court, Round 24, 2026-12-23, plan version 5.3. Inputs: round24/DRAFT_R24.md and r24_build_draft.py, DESK_EDITS.md, VERIFY_R24.md (VF-01 to VF-33), REDTEAM_R24.md (RT-01 to RT-40, written blind), lanes R24A, R24B (with R24B-prices.csv) and R24C, transcripts SRC-007A to SRC-007D, vault/prices/observations.csv, round23/prereg.json, PLAN.md sections 4, 4.1c, 4.8 and 8.6.

The court did one check of its own: it read the January 2027 Fed markets through the Kalshi and Polymarket public APIs at 2026-12-23 14:36 UTC (PLAN 4.1c names both as no-key sources). Kalshi KXFEDDECISION-27JAN: rise of 25bp 0.87, rise of more than 25bp 0.02, hold 0.13 (last trades). Polymarket "Fed Decision in January?": 25bp rise 0.875, 50bp or more 0.0095, no change 0.115, about 24 million dollars traded. Both venues name the decision date as 27 January 2027 and the Polymarket rule names the meeting of 26 and 27 January. The red team's web checks were treated as one more source at the strength it stated.

Outputs: round24/r24_build_final.py, which writes round24/r24_data.json, round24/prereg_final.json (copied to round24/prereg.json) and round24/DRAFT_R24_FINAL.md, and round24/DESK_EDITS_FINAL.md. Builder check line: `items 18, predictions 11, scores 22, banned [], price diet over []`. Each of the 10 old strings in DESK_EDITS_FINAL.md occurs exactly once in site/index.html (checked read only with python3 -I).

General education, not advice.

## 1. Rulings

Where the verifier and the red team raised the same point, the two are merged in one row. 73 items in 59 rows.

| item | ruling | reason |
|---|---|---|
| VF-01 | accept | The Fed calendar, the Kalshi strike date and the Polymarket rule all give a meeting of 26 and 27 January with the decision on 27 January 2027 |
| VF-02 and RT-32 | accept | P24-02 repeats P23-04 (same event, date and Desk 12) and cites a lane label as its rule. Dropped, and the 15.5% read is recorded as an update on P23-04 (D-24-02) |
| VF-03 and RT-01 | accept | "First time" has no ledger row and the red team's check (CBS, Dawn) shows Johannesburg 2025 was adopted without the US. Replaced with "the second G20 in a row", attributed to those reports |
| VF-04 | accept | The transcript says about 3,400 and about 1,700 each. 3,404 is the announced total, not his words |
| VF-05 | accept | The lanes hold 78 graded rows, 76 distinct claims and three mixed grades. Wording, title and lead now say so |
| VF-06 and RT-10 | accept | Merz is Germany's Chancellor and spoke German through a live interpreter (SRC-007D, "Let me say this in German"). Graded "contradicted (as interpreted)", the guess about India dropped |
| VF-07 | accept | Readers need the step that shows why 52% fails: the US would need over a third of world reserves |
| VF-08 | accept | R24-9 carried about eight money figures. Now five: the 117 claim, 84.78, 93.90, the pre-war reading and the EIA 2027 forecast |
| VF-09 | accept | The 2.99 sentence moved out of the first paragraph. R24-10 is at two visible and five in all |
| VF-10 | accept | The pre-war level was not 70. The card now prints one dated reading, the EIA spot price of 27 February |
| VF-11 and RT-14 | accept | The blockade dates and the IMF line rest on a Wikipedia page, the 23 strikes on a search summary. R24-6 lowered to plausible 70 and both lines hedged |
| VF-12 and RT-29 | accept | The lane supports a US Treasury licence and about half of exports going to the US, not control of the oil trade |
| VF-13 | accept | The browser line had no ledger row and a wrong description. Replaced with the confirmed post-quantum move by OpenAI and Anthropic (R24A-46) |
| VF-14 | accept | A minister linked AI tools to the breaches. No technical report was seen. Title, bullets and the Albanese grade softened to partly confirmed |
| VF-15 and RT-15 | accept | "G36 text" is one report (R24A-3, plausible). Now "one news report says", and "Brazil did not sign" in the lead |
| VF-16 | accept | Only the absence of climate words is confirmed. The 18-year count is marked not checked, grade partly confirmed |
| VF-17 and RT-07 | accept | The lanes give a cost-side rule of thumb only and no income-side number. The card no longer says the two balance and drops to plausible 60 |
| VF-18 and RT-17 | accept | The high case is about 28% if stacked, not "more than 25%", and the bullet is now information, not an instruction |
| VF-19 and RT-36 | accept | P24-09 now names the notice, the parts that must be extended and how a stated length counts |
| VF-20 and RT-37 | accept | P24-05 now names where the statement must appear, a 100,000-user scale, and that "may have used AI" does not count. Card and table say the test is narrower than Stubb's words |
| VF-21 and RT-35 | accept in part | Contract roll and an expiry-day rule added to P24-12. The verifier's month list skipped April, so the rule names the front month as listed by ICE each day |
| VF-22 | accept | P24-11 now names total exports in ringgit on DOSM's first release |
| VF-23 | accept in part | P24-04 names the National Defense Authorization Act for Fiscal Year 2020. The section number was not checked, so it is not printed |
| VF-24 and RT-04 | accept | The statement started no purchases, but the New York Fed restarted bill buying on 11 December (R24C P20-03 note, red team check). D03 and R24-11 now say both, "as reported" |
| VF-25 | accept | China's mineral pause rests on an S&P article. "As reported, the official notice was not opened" added |
| VF-26 | accept | Plan jargon removed from the reader text ("Lesson from the Vault") |
| VF-27 | accept | Both blockade dates come from Wikipedia, so the source type is news |
| VF-28 and RT-40 | accept | The sentence pointed at one leader and added little. Cut to the plain facts of how Burnham became Prime Minister |
| VF-29 | accept | Fairness: the narrower project measure that fell by more than a fifth is now stated next to Lula's contradicted claim |
| VF-30 | accept | The 127 billion is the EU's own estimate and the Commission text was not opened. Table says so |
| VF-31 | accept | "Near a 21-month high" is a reason named by Bernama, not a data reading. Now "described as" |
| VF-32 | accept | The interpretation said November first, then December. Neither date had a price near that level |
| VF-33 | accept | The text has no enforcement, it does not call itself non-binding. Wording follows the lane |
| RT-02 | accept | Lens 1 needs refiners, traders long and short, and producers cut off by sanctions. Rows added for Iran, Venezuela, Russia (not measured), refiners and both trader seats, with types and a source column |
| RT-03 | accept | Markets exist and trade well over 1 million dollars. The court's own read puts both venues at about 88 for a rise, so the red team's "Polymarket hold near 77%" is not current. Desk moved from 45 to 75 with a written reason (D-24-03) |
| RT-05 | accept | UKMTO counts ships, the IEA counts barrels. The cards now keep the two apart, and Trump's claim stays contradicted on both |
| RT-06 | accept | Brent sits about half way between its pre-war level and its peak, so "mostly gone" was one-sided. The bearish case (IEA surplus, EIA forecast) is now in the card |
| RT-08 | accept | Malaysia also buys crude and fuel, and earned more on price, not volume. Added to R24-15 |
| RT-09 | accept in part | P24-019 and P24-020 are indeed "single" with no confirms link. But the Vault's own P20-003 confirms P20-001 and P20-005 confirms P20-003, so the Round 20 call does rest on a second dated reading. Text now cites those ids and no figures. The Vault is not edited by the court |
| RT-11 | accept in part | The honest line on who was checked most (32 of 78 rows) is added, and seven unchecked claims from other speakers are listed as "not checked this round". The court does not grade new claims without lane evidence, so the grading is queued for Round 25 |
| RT-12 | accept in part | The interpretation note is added, but worded to match what was done: only Lula's oil price was checked in the original language |
| RT-13 | accept | One grade everywhere for the Ebola claim, with the definition and date caveat. Removed from the "clear misses" list |
| RT-16 | accept | Chips sit under Section 232, not tariff-free. The 16 November chip licence rule that names Malaysia is added, with comments closing in mid-January (the lane says about 18, the site calendar 19) |
| RT-18 | accept | Lens 3 paragraph added to R24-6. The shadow side is marked not sized, with where the Desk looked |
| RT-19 | accept | One line says the Desk did not look for trading footprints this round, which is the honest Lens 5 answer |
| RT-20 | accept | Macron's lines on currencies, cross-border rules and special drawing rights for Africa are the only head-of-government words on the reserve system. Added to R24-1 |
| RT-21 | accept | Meloni asked for cross-border seizure including crypto. The text names neither. Added to R24-1 |
| RT-22 | accept in part | Ruto's credit rating agency and the 4 trillion of African savings are added as his unchecked figures. The minerals deal with a US firm is left for a lane to check |
| RT-23 | accept in part | Wong's ASEAN energy and power grid invitation and the small reactor study are added to the Malaysia intro. The claim that the grid "runs through Malaysia" is not printed, only that Malaysia is part of the ASEAN plan as a member |
| RT-24 | accept | AI and jobs added to R24-2 with Meloni, Milei and Wong, and the BLS labour share of 52.7%. The card says the Desk has not shown AI caused the fall |
| RT-25 | accept in part | Two quotes only, von der Leyen and Sanchez, as views, in the new card R24-19 |
| RT-26 | accept in part | Lula's bubble warning and the IIF bond figure are added, but in R24-19, because R24-10 is already at the price diet limit |
| RT-27 | accept | Saudi and Russian framing of energy security added to R24-6 as their views |
| RT-28 | accept | "Loud claims" and "Leaders round up" read as mockery. Replaced with neutral words |
| RT-30 and RT-31 | accept in part | Merged into one new short card, R24-19, on energy, AI and the dollar. "Largely with borrowed dollars" softened to "part of", and the labour share line says AI was not shown to be the cause. R24-3 merged into R24-1 to keep 18 cards |
| RT-33 | accept in part | The 15,227 line keeps its meaning (the West African confirmed total), so it stays. The Desk number rises from 80 to 90 to match the pace of cases |
| RT-34 | accept | October and November were up 61% and 75%, so a 40% line says little. Now 60% at Desk 60 |
| RT-38 | accept in part | Reason written in market_source: the Polymarket F-35 market is thin (about 13,000 dollars on that date, under the 4.1c line) and counts formal entry to the program, which the Desk reads as needing the certification first. Desk kept at 25 |
| RT-39 | accept | Wholesale gasoline rose with crude in the week to 22 December and pump prices follow with a lag. Desk 55 lowered to 45 |

Counts: of 73 items, 59 accepted and 14 accepted in part (VF-21, RT-35, VF-23, RT-09, RT-11, RT-12, RT-22, RT-23, RT-25, RT-26, RT-30, RT-31, RT-33, RT-38). None rejected in full. Parts not taken: the red team's Polymarket "hold near 77%" (superseded by the court's read), a section number for the 2020 defence law, new grades without lane evidence, the "runs through Malaysia" line, the Kenya minerals deal, "largely" debt-funded AI, and a higher Ebola threshold.

## 2. What changed from the draft

- Lead: headline now "a split text, big claims, and a quieter oil market". Says Brazil did not sign, that it is the second G20 in a row without all members, that the 78 graded claims are the Desk's chosen sample and not a score of any leader, and that leaders talked about energy, not the dollar.
- R24-1: "first time" replaced by "second G20 in a row" (Johannesburg 2025, as reported by CBS News and Dawn). "G36 text" attributed to one report. Lula's 18-year count marked not checked. Macron on currencies and special drawing rights and Meloni on crypto seizure added. The UK presidency card (R24-3) merged in. Confidence 90 to 85.
- R24-2: "no enforcement for AI" in place of "nothing is binding". Stubb test called narrower. AI and jobs paragraph added. Ordinary bullet softened. Confidence 85 to 80.
- R24-4: new title (claims the Desk checked), exact tally wording, the selection and host line (32 of 78 rows), the interpretation note, Merz "as interpreted", Hormuz ships and barrels kept apart, Ebola dropped from the misses, neutral reader rule and bullet.
- R24-5: Trump's figure is now "about 3,400 (about 1,700 each side)". The ceasefire market is tied to P23-04, not a new prediction.
- R24-6: plausible 70. IMF and blockade lines hedged, the strike count marked as a search summary, ships and barrels kept apart, a Lens 3 paragraph and the producers' own framing added.
- R24-7: Venezuela line follows the lane (US Treasury licence, about half of exports to the US). The 52% step shown. The 2020 defence law named. Polymarket F-35 marked thin.
- R24-8: title "AI-linked cyberattacks", Ebola grade unified with the date and definition caveat, Desk 90 on P24-06, the browser line replaced by the post-quantum line. Confidence 80 to 75.
- R24-9: price diet met (two visible, five in all). Pre-war reading is the EIA spot of 27 February. "About half of the war premium" in place of "mostly gone", the case for lower prices added, the Lens 5 line added, the Round 20 re-check cites Vault ids P20-001, P20-003 and P20-005 with no figures.
- R24-10: the 2.99 sentence moved out of the visible part.
- R24-11: New York Fed bill buying added (as reported). "Described as" near a 21-month high. Fed meeting 26 and 27 January, decision 27 January. Both markets at about 88 and the Desk at 75 with its reason.
- R24-12: Lula's narrower project measure added. Ruto's rating agency and savings proposal added as his unchecked figures.
- New card R24-19, "What does Miami say about energy, AI and the dollar?", plausible 65, ties the summit to the Desk's central question.
- R24-13: Merz "as interpreted". Business bullet is information, not instruction.
- R24-14: "a dated notice" in the truce line.
- R24-15: plausible 60. No claim that the two sides balance. Importer channel, volumes and the weaker ringgit added.
- R24-16: chips under Section 232, the 16 November chip licence rule, and the 28% high case. Business bullet is information.
- R24-17: China's mineral pause "as reported".
- R24-18: correct Fed dates, chip licence comments added, "All 11 new predictions" and a note that P24-02 was dropped.
- Malaysia intro: Singapore's ASEAN energy and power grid invitation added.
- Claims table: new title (chosen sample, not a score). Ten grades or notes changed (Lula 18 years, Lula 70, Lula FDI, Hormuz, 52%, Merz, Costa, Ebola, Albanese, Stubb). Seven claims from other speakers added as "not checked this round".
- Winners and losers table: six rows added (Iran, Venezuela, Russia, refiners, traders long, traders short), a source column added, the Malaysia budget row marked "net not measured", and the title names the seat.
- Timeline: two blockade rows now "news". New row for the New York Fed bill buying on 11 December.
- Glossary: front month, special drawing rights, Section 232, Kalshi and Polymarket added.
- Predictions: P24-02 dropped. P24-04 rule names the 2020 defence law, with a market reason. P24-05 narrower, named sources. P24-06 Desk 90. P24-07 names the March contract. P24-08 Desk 45. P24-09 parts and length rule. P24-10 dates fixed, market 88 from Kalshi and Polymarket, Desk 75 with reason. P24-11 total exports in ringgit, 60% at Desk 60. P24-12 front month as listed by ICE, expiry-day rule, no market found. The table's Market column now names the venue.
- Calendar edits: D03 separates the FOMC statement from the New York Fed bill purchases. D10 third row dated 2027-01-27, meeting 26 and 27 January, Desk 75, markets about 88. D01, D02 and D04 to D09 unchanged.
- Carry-over for Round 25: grade the seven queued claims, check the German original of the Merz remark, check the status of special drawing rights for Africa, check Malaysia's links in the ASEAN power grid, check the Kenya minerals deal, and in the next Vault build add the market rows in section 4 (c) and link P24-020 to P24-019 (or mark both as copies of P20-001 and P20-003).

## 3. Removals

### Removals

- "This is the first time a G20 leaders' text went out without all members." (R24-1, VF-03, RT-01)
- R24-3 as a separate card. Its content moved into R24-1. The sentence "President Trump's words about a 'big sweeping election victory' fit the by-election, not a national vote." was removed (VF-28, RT-40).
- Prediction P24-02, a Russia and Ukraine ceasefire by 31 March 2027 (duplicate of P23-04, VF-02, RT-32).
- "Some browsers will stop trusting an older type of security key in March 2027." (VF-13)
- From R24-9: "about 20 dollars a barrel above its pre-war level", "as Lula also said" on the pre-war price, "just above 117 dollars" on 30 October, and the Round 20 figures "near 110" and "about 92" (VF-08, VF-10). The figures stay in the Vault price table.
- "The war premium is mostly gone from paper prices" (RT-06).
- "and now controls much of the oil trade" (VF-12, RT-29).
- "EU leader Merz" and "he most likely meant India" (VF-06, RT-10).
- "Hormuz is mostly empty" (RT-05).
- "For Malaysia, oil near 90 roughly balances" (VF-17, RT-07).
- "Chips under a separate US law and palm oil are exempt" in its old form, and "plan for two cases: 18% in total, or more than 25%" (VF-18, RT-16, RT-17).
- "Leaders round up" and "loud claims" (RT-28). "Both kinds of claim appeared on all sides" (replaced by a rule for every speech).
- The Ebola death count from the "clear misses" list (RT-13). "That part is confirmed by the text itself." (VF-16). "Nothing on AI is binding." (VF-33).
- "AI-assisted hacking is real now" and "Online attacks using AI are real now" (VF-14).
- "(Plan Lens 1)" and "The Vault lesson (Plan Lens 4)" (VF-26).
- Market "none" and Desk 45 on the January Fed prediction (RT-03). Draft lines P24-06 Desk 80, P24-08 Desk 55, P24-11 "40% at 80".
- Advice-style phrasing in bullets ("Do not budget on", "Plan on", "should prepare comments", "Treat corridor and arms deals", "Check whether a deal is in force", "Mark 5 January").

## 4. Vault entries

### (a) Decision lines for vault/decisions.jsonl

```
{"id": "D-24-01", "date": "2026-12-23", "round": "24", "decision": "Do not call Doral the first G20 leaders' text without all members. Say it is the second in a row, after Johannesburg 2025 was adopted without the US, as reported", "why": "No ledger row supports 'first time'. The red team found CBS News and Dawn reports of the 2025 declaration adopted while the US stayed away", "rules": ["R-LADDER", "R-DATED", "R-NEUTRAL"], "plan_version": "5.3", "scope": ["desk-claim", "summit"], "inputs": ["R24A-2", "R24A-12", "VF-03", "RT-01", "SRC-007A"], "revisit_if": "An official G20 record shows the 2025 text was endorsed by all members, or an earlier split text is found"}
{"id": "D-24-02", "date": "2026-12-23", "round": "24", "decision": "Drop draft prediction P24-02 as a repeat of P23-04. Record the Polymarket read of 15.5% on 2026-12-23 as an update on P23-04, Desk 12 unchanged", "why": "Same event, date and Desk number as P23-04. Scoring it twice would double its weight, and its rule pointed to a lane label", "rules": ["R-PREREG", "R-MARKET-ODDS"], "plan_version": "5.3", "scope": ["prediction"], "inputs": ["VF-02", "RT-32", "R24A-50", "P24-076"], "revisit_if": "Polymarket changes the March 2027 market rules, or P23-04 is voided"}
{"id": "D-24-03", "date": "2026-12-23", "round": "24", "decision": "P24-10: meeting of 26 and 27 January 2027, decision date 2027-01-27, market 88 from Kalshi and Polymarket, Desk moved from 45 to 75 with a written reason", "why": "The Fed calendar and both venues give 27 January. Both venues price a rise at about 88 and trade well over 1 million dollars. The Desk's reasons (no January signal, core CPI 0.2%, two meetings in a row) justify being below the market, not 43 points below", "rules": ["R-MARKET-ODDS", "R-PREREG", "R-DATED"], "plan_version": "5.3", "scope": ["prediction"], "inputs": ["VF-01", "RT-03", "R24B-18", "R24C-8", "R24C-3"], "revisit_if": "A Fed speaker signals the January decision, or the market falls below 60 before the meeting"}
{"id": "D-24-04", "date": "2026-12-23", "round": "24", "decision": "Grade speech claims with the same salt for every speaker: say the 78 graded rows are the Desk's chosen sample and not a score of any leader, flag live interpretation, grade the Merz China remark 'contradicted (as interpreted)', use one grade for the Ebola claim, and list seven unchecked claims from other speakers", "why": "32 of 78 rows were on the host while other leaders' numbers were not checked, and several leaders spoke through interpreters", "rules": ["R-SPEECH-CLAIM", "R-NEUTRAL"], "plan_version": "5.3", "scope": ["speech", "desk-claim"], "inputs": ["REQ-007", "VF-05", "VF-06", "RT-10", "RT-11", "RT-12", "RT-13", "SRC-007A", "SRC-007B", "SRC-007C", "SRC-007D"], "revisit_if": "Round 25 grades the queued claims, or the German original of the Merz remark is checked"}
{"id": "D-24-05", "date": "2026-12-23", "round": "24", "decision": "Rebuild the oil winners and losers table to the Lens 1 minimum: add Iran, Venezuela, Russia (not measured), refiners, traders long and traders short, give every actor a type and a source, and mark the Malaysia budget net as not measured. Add a Lens 3 paragraph with the shadow side marked not sized", "why": "The draft table had no refiners, no holders long or short and no producers cut off by sanctions, and the lanes give no income-side sensitivity for Malaysia", "rules": ["R-LENS-SEAT", "R-LENS-ACTOR", "R-LENS-TWO-MARKETS"], "plan_version": "5.3", "scope": ["price-shock", "oil", "sanctions", "actor"], "inputs": ["RT-02", "RT-07", "RT-18", "VF-17", "R24B-13", "R24B-40", "R24B-41", "R24A-24", "R24A-31"], "revisit_if": "A published sensitivity of Petronas income or Malaysian oil revenue to Brent, or a sized estimate of Iranian or Venezuelan off-record barrels"}
{"id": "D-24-06", "date": "2026-12-23", "round": "24", "decision": "Hold R24-9 and R24-10 to the price diet: R24-9 prints the 117 claim, the 84.78 and 93.90 settles, the EIA pre-war spot and the EIA 2027 forecast, nothing more. The Round 20 re-check cites Vault rows P20-001, P20-003 and P20-005, not the unlinked copies P24-019 and P24-020", "why": "The draft card carried about eight money figures. In the Vault the Round 20 settles are confirmed through the P20 rows, while the P24 copies carry status single", "rules": ["R-PRICE-DIET", "R-LENS-PRICE-VENUE", "R-DATED"], "plan_version": "5.3", "scope": ["desk-price", "oil"], "inputs": ["VF-08", "VF-09", "VF-10", "RT-09", "P24-030", "P24-031", "P24-049", "P24-050", "P20-001", "P20-003", "P20-005", "R24B-45"], "revisit_if": "ICE settlement data differ from a printed settle by more than 0.20"}
{"id": "D-24-07", "date": "2026-12-23", "round": "24", "decision": "Lower confidence where the source is weak: R24-6 to plausible 70, R24-15 to plausible 60, R24-8 to 75 with the Albanese claim partly confirmed, and attribute the 'G36 text' line to one report", "why": "The blockade dates and the IMF line rest on Wikipedia, the strike count on a search summary, the AI link on a minister's words, and the Malaysia balance on one private rule of thumb", "rules": ["R-LADDER", "R-SRC-AISUMMARY"], "plan_version": "5.3", "scope": ["desk-claim"], "inputs": ["VF-11", "VF-14", "VF-15", "VF-17", "RT-14", "RT-15", "R24A-3", "R24A-23", "R24A-24", "R24A-47", "R24B-41"], "revisit_if": "The IMF text or CENTCOM statements are opened and match, or a technical report on the Australian breaches is published"}
{"id": "D-24-08", "date": "2026-12-23", "round": "24", "decision": "Add card R24-19 tying Miami to the central question (energy, AI debt and the dollar), and merge R24-3 into R24-1 to keep 18 cards", "why": "The draft did not say what the summit means for the dollar's role. The lanes show energy in the text, no currency change, more foreign official holdings of US bonds and AI bonds over 540 billion dollars", "rules": ["R-LADDER", "R-NEUTRAL", "R-7MOVES"], "plan_version": "5.3", "scope": ["desk-claim"], "inputs": ["RT-25", "RT-26", "RT-30", "RT-31", "R24A-8", "R24B-20", "R24B-37", "R24C-9", "R24C-14", "SRC-007A", "SRC-007B", "SRC-007D"], "revisit_if": "A summit text on settling energy trade in other currencies, or foreign official holdings of US bonds fall for several months in a row"}
{"id": "D-24-09", "date": "2026-12-23", "round": "24", "decision": "Tighten the new prediction rules: P24-05 narrower with named sources and scale, P24-09 names the parts that must be extended, P24-12 front month as listed by ICE with an expiry-day rule, P24-11 total exports at 60% with Desk 60, P24-06 Desk 90, P24-08 Desk 45, P24-04 kept at 25 with a written market reason", "why": "Several rules were vague or too easy to carry information, and one could turn on an expiry-day spike", "rules": ["R-PREREG", "R-MARKET-ODDS"], "plan_version": "5.3", "scope": ["prediction"], "inputs": ["VF-19", "VF-20", "VF-21", "VF-22", "VF-23", "RT-33", "RT-34", "RT-35", "RT-36", "RT-37", "RT-38", "RT-39", "P24-015", "P24-016", "P24-051", "P24-053"], "revisit_if": "A rule cannot be resolved as written on its date"}
{"id": "D-24-10", "date": "2026-12-23", "round": "24", "decision": "Calendar D03 says the FOMC statement started no long-end bond buying and named no yield, and that the New York Fed restarted Treasury bill buying of about 10 billion dollars over a month on 11 December, as reported", "why": "'No bond buying' was true only of the statement. The bill purchases are reported by the R24C lane and the red team's check", "rules": ["R-DATED", "R-LADDER"], "plan_version": "5.3", "scope": ["desk-claim"], "inputs": ["VF-24", "RT-04", "R24C-3", "R24C-7"], "revisit_if": "The New York Fed's operating statement shows another amount or start date"}
```

### (b) Re-check lines for vault/rechecks.jsonl

RT-09 was checked against vault/prices/observations.csv before the price-venue line was written: P24-019 (92.57, 9 November) and P24-020 (92.44, 16 November) carry status single and an empty confirms column, but P20-003 (the same 16 November settle, Nation Thailand) confirms P20-001 (9 November, Reuters via NST) with status confirmed, and P20-005 (20 November close, QNA) confirms P20-003.

```
{"decision": "D-20-01", "rule": "R-LENS-SEAT", "change_date": "2026-12-11", "rechecked": "2026-12-23", "round": "24", "result": "holds with note", "note": "The decision set a price level and judged no gain or loss, so it needed no seat table then. For oil near 90 the Lens 1 table now exists in Round 24 (r24-t-seat), with producers, importers including Malaysia, refiners, airlines and shippers, households, central banks and traders long and short"}
{"decision": "D-20-01", "rule": "R-LENS-TWO-MARKETS", "change_date": "2026-12-11", "rechecked": "2026-12-23", "round": "24", "result": "holds with note", "note": "The call is about the official ICE futures market only and stays right there. The shadow side (Iranian oil by land through Iraq, Venezuelan barrels under US licence) is not sized. Round 24 card R24-6 marks it unknown and names where the Desk looked (IMF, FGE, CFR)"}
{"decision": "D-20-01", "rule": "R-LENS-PRICE-VENUE", "change_date": "2026-12-11", "rechecked": "2026-12-23", "round": "24", "result": "holds with note", "note": "Vault rows P20-001 (ICE front month settle, 9 Nov, Reuters via NST) and P20-003 (16 Nov settle, Nation Thailand, confirms P20-001, status confirmed), plus P20-005 (20 Nov close, QNA, confirms P20-003), give the second dated reading the rule needs. The Round 24 copies P24-019 and P24-020 are single with no confirms link (RT-09 is right about those rows, not about the call). Next Vault build should link them. The removed line rested on P20-007, an assessment with no venue or session, which the rule would no longer allow on the page"}
{"decision": "D-20-01", "rule": "R-PRICE-DIET", "change_date": "2026-12-23", "rechecked": "2026-12-23", "round": "24", "result": "holds with note", "note": "The decision itself is sound. The Round 20 cards that carry it are over the diet (vault/INDEX.md lists R20-5 to R20-8 and others) and are slimmed when next touched. The Round 24 re-check in R24-9 cites the Vault ids and prints none of the figures"}
{"decision": "D-21-02", "rule": "R-LENS-ACTOR", "change_date": "2026-12-11", "rechecked": "2026-12-23", "round": "24", "result": "holds with note", "note": "Measuring the complexes by size and money only, and saying control is not shown, fits Lens 2, which separates owner from controller. A complex is a label for a set of actors, not an actor. A redo would give each named actor a type (private firms, a state agency such as the Pentagon, index fund managers) in the Round 21 tables"}
{"decision": "D-21-02", "rule": "R-SPEECH-CLAIM", "change_date": "2026-12-23", "rechecked": "2026-12-23", "round": "24", "result": "holds", "note": "The decision treated the video's framing (SRC-004A) as a claim to test against data, which is what the rule now requires. No claim from the video went to the Desk as fact"}
```

### (c) Price rows for the next Vault build (the court's market read, not yet in vault/prices/observations.csv)

```
P24-082,Kalshi Fed hikes 25bp at the January 2027 meeting,0.87,probability YES,Kalshi,KXFEDDECISION-27JAN-H25,24h,intraday,2026-12-23T14:36:00Z,2026-12-23,https://kalshi.com/markets/kxfeddecision/fed-decision-in-jan-2027,2026-12-23,market,24,,single,Last trade. Bid 0.86 ask 0.87. Court read through the public API
P24-083,Kalshi Fed hikes more than 25bp at the January 2027 meeting,0.02,probability YES,Kalshi,KXFEDDECISION-27JAN-H26,24h,intraday,2026-12-23T14:36:00Z,2026-12-23,https://kalshi.com/markets/kxfeddecision/fed-decision-in-jan-2027,2026-12-23,market,24,,single,Last trade. Court read through the public API
P24-084,Polymarket Fed decision in January 2027 25bp increase,0.875,probability YES,Polymarket,fed-decision-in-january-20260729233815502,24h,intraday,2026-12-23T14:36:00Z,2026-12-23,https://polymarket.com/event/fed-decision-in-january-20260729233815502,2026-12-23,market,24,P24-082,confirmed,Rule names the meeting of 26 and 27 January 2027. Event volume about 24 million dollars
P24-085,Polymarket Fed decision in January 2027 50bp or more increase,0.0095,probability YES,Polymarket,fed-decision-in-january-20260729233815502,24h,intraday,2026-12-23T14:36:00Z,2026-12-23,https://polymarket.com/event/fed-decision-in-january-20260729233815502,2026-12-23,market,24,,single,Court read through the public API
P24-086,Kalshi Fed maintains rate at the January 2027 meeting,0.13,probability YES,Kalshi,KXFEDDECISION-27JAN-H0,24h,intraday,2026-12-23T14:36:00Z,2026-12-23,https://kalshi.com/markets/kxfeddecision/fed-decision-in-jan-2027,2026-12-23,market,24,,single,Last trade
P24-087,Polymarket Fed decision in January 2027 no change,0.115,probability YES,Polymarket,fed-decision-in-january-20260729233815502,24h,intraday,2026-12-23T14:36:00Z,2026-12-23,https://polymarket.com/event/fed-decision-in-january-20260729233815502,2026-12-23,market,24,P24-086,confirmed,Supersedes the red team's report of a hold near 77% on 12 December
```
