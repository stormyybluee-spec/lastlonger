# The Vault: index (built 2026-12-23)

Built by tools/build_vault.py. Do not edit by hand. Ask the Vault with `python3 -I tools/ask_vault.py . "your question"`.

## What is stored

| kind | count |
|---|---|
| claim | 2673 |
| decision | 10 |
| prediction | 112 |
| price | 7 |
| request | 7 |
| round | 26 |
| rule | 24 |
| source | 6 |
| links | 2860 |

## Open carry-over from owner requests (what was asked but not yet done)

- REQ-002 (2026-11-16, Each of the seven questions becomes its own deeper chapter): Round 19 draft, review and publish / Round 22 the lever / Epilogue revision grading the owner's four points
- REQ-006 (2026-12-11, Lioness S1 AI Mode conversation: oil, market plumbing, briefing tiers): Four leads in PLAN 5.8 still to verify: 23/5 US stock trading, relabelled Malaysian crude mirror-data test, supply-shock base rates, off-hours oil volume / No fact from the conversation went to the Desk

## Rule-change sweep: decisions to re-check

A flag means a rule this decision relied on has changed since, or a new rule now covers the same ground. Re-check the decision under today's rules, then add a line to vault/rechecks.jsonl to clear the flag.

| decision | made | rule | since | why flagged |
|---|---|---|---|---|
| D-20-01 | 2026-12-01 (plan 5.1) | R-LENS-SEAT | 2026-12-11 | new rule since the decision (Lens 1, whose seat: winners and losers table, Malaysia always a row), same scope |
| D-20-01 | 2026-12-01 (plan 5.1) | R-LENS-TWO-MARKETS | 2026-12-11 | new rule since the decision (Lens 3, track the official and the shadow market side by side), same scope |
| D-20-01 | 2026-12-01 (plan 5.1) | R-LENS-PRICE-VENUE | 2026-12-11 | new rule since the decision (Lens 4, every price records venue, session and kind, a move counts as lasting only after a second dated reading), same scope |
| D-20-01 | 2026-12-01 (plan 5.1) | R-PRICE-DIET | 2026-12-23 | new rule since the decision (Price diet: the visible part of a Desk card (headline, question, first paragraph) carries at most two prices or money figures, the whole card at most five, every other reading lives in the Vault), same scope |
| D-21-02 | 2026-12-02 (plan 5.1) | R-LENS-ACTOR | 2026-12-11 | new rule since the decision (Lens 2, what kind of actor, not only which nation), same scope |
| D-21-02 | 2026-12-02 (plan 5.1) | R-SPEECH-CLAIM | 2026-12-23 | new rule since the decision (A number said in a speech or video is a claim by the speaker, graded confirmed, partly confirmed, contradicted, not found or opinion), same scope |

## Price diet check (PLAN 8.6: at most two prices or money figures in the visible part of a Desk card, five in the whole card)

Cards made before version 5.3 are listed so they can be slimmed when next touched.

- round2/r2_data.json item Q2: 6 visible, 13 in the whole card
- round2/r2_data.json item M1: 6 visible, 11 in the whole card
- round2/r2_data.json item M2: 6 visible, 13 in the whole card
- round2/r2_data.json item Q4: 2 visible, 12 in the whole card
- round2/r2_data.json item Q5: 3 visible, 3 in the whole card
- round2/r2_data.json item M10: 4 visible, 6 in the whole card
- round2/r2_data.json item M11: 13 visible, 20 in the whole card
- round2/r2_data.json item Q8: 6 visible, 9 in the whole card
- round2/r2_data.json item M14: 6 visible, 10 in the whole card
- round2/r2_data.json item M17: 3 visible, 4 in the whole card
- round20/r20_data.json item R20-4: 3 visible, 3 in the whole card
- round20/r20_data.json item R20-5: 5 visible, 12 in the whole card
- round20/r20_data.json item R20-6: 7 visible, 13 in the whole card
- round20/r20_data.json item R20-7: 10 visible, 19 in the whole card
- round20/r20_data.json item R20-8: 3 visible, 8 in the whole card
- round20/r20_data.json item R20-11: 4 visible, 8 in the whole card
- round20/r20_data.json item R20-12: 8 visible, 9 in the whole card
- round20/r20_data.json item R20-13: 7 visible, 12 in the whole card
- round20/r20_data.json item R20-15: 4 visible, 5 in the whole card
- round23/r23_data.json item R23-12: 3 visible, 7 in the whole card
- round3/r3_data.json item R3-1: 6 visible, 14 in the whole card
- round3/r3_data.json item R3-9: 7 visible, 13 in the whole card
- round3/r3_data.json item R3-3: 5 visible, 9 in the whole card
- round3/r3_data.json item R3-8: 6 visible, 6 in the whole card
- round3/r3_data.json item R3-11: 2 visible, 12 in the whole card
- round4/r4_data.json item R4-2: 3 visible, 8 in the whole card
- round4/r4_data.json item R4-12: 6 visible, 8 in the whole card
- round4/r4_data.json item R4-6: 3 visible, 3 in the whole card
- round4/r4_data.json item R4-7: 1 visible, 12 in the whole card
- round4/r4_data.json item R4-9: 3 visible, 5 in the whole card
- round5/r5_data.json item R5-4: 9 visible, 12 in the whole card
- round5/r5_data.json item R5-1: 9 visible, 12 in the whole card
- round5/r5_data.json item R5-5: 8 visible, 14 in the whole card
- round5/r5_data.json item R5-6: 4 visible, 13 in the whole card
- round5/r5_data.json item R5-14: 0 visible, 10 in the whole card
- round5/r5_data.json item R5-17: 5 visible, 10 in the whole card
- round5/r5_data.json item R5-18: 0 visible, 9 in the whole card

## Latest reading per instrument

| instrument | value | kind | venue | as of | status | id |
|---|---|---|---|---|---|---|
| Brent crude | 91.98 USD per barrel | close | ICE Futures Europe | 2026-11-20 | confirmed | P20-005 |
| WTI crude | 83.21 USD per barrel | close | NYMEX | 2026-11-20 | confirmed | P20-006 |

## Warnings

- link to unknown node round22 (REQ-002 fed round22)
