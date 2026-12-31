# Round 36 red team: attack on the claim tables, the register and the cards

Red team, Round 36, written 2026-12-31. One agent covering the voices below (light tier, as in Rounds 32 and 34). The same agent wrote the claim tables, which makes this a weaker check than an independent red team. Inputs read: the three lane files, QUESTIONS_R36.md, VERIFY_R36.md and r36_data.json. General education, not advice.

## Verdict

Ready after fixes. Every quote is in a saved record and every number recomputes (VERIFY_R36.md). The main risks were two. First, the quantum cards: a post's claim that agencies told everyone to drop some encryption at once could pass through the Desk as fact, so the cards now say the NSA list is for national security systems and that the 30 December statement is unverified. Second, fairness: the round checks posts by private people, so it names none, credits what they got right and marks errors without mockery.

## Findings

| finding | voice | where | attack | severity | fix | status |
|---|---|---|---|---|---|---|
| RT-01 | Source critic | R36A-01 to R36A-04, R36C-10 to R36C-17 | Many rows rest on headlines in saved search results. A headline is not the record. | medium | Each such row is at depth D1 and graded B or C, and each card says where only news reports could be read. 29 of 51 rows are at D2 or D3 | kept (marked on each card) |
| RT-02 | Source critic | R36C-15, card R36-24 | The 65 billion barrels comes from one channel's headline about a deal whose terms the Desk did not read. | medium | The card calls it a report and says the terms were not read | kept |
| RT-03 | Statistician | QUESTIONS_R36 tally, register table | Results by main claim hide mixed posts. EV-013 holds five claims with different results. | low | The tally note says a post gets the result of its main claim, and the cards give the parts | kept |
| RT-04 | Statistician | R36B-03, card R36-8 | The trade paper's headline says losses rose 48%, while its body says almost 45% on a year. Which one did the Desk use? | medium | The body's figure on a year, which matches 486 against 337.1. The 48% in the headline is probably a change on the quarter and was not checked | answered |
| RT-05 | Statistician | R36B-07, card R36-14 | One price index is a weak test of living like a carpenter. Home prices rose faster than the index. | medium | The verdict is limited to the usual price measure, and the card says homes, health care and college would need their own records | kept |
| RT-06 | Security engineer | Register EV-054, card R36-2 | The register called EV-054 unverified while the card on the same claim says partly confirmed. | high | EV-054 is now partly confirmed: its list of methods is in the NSA advisory of 2 December, and the 30 December statement is not confirmed. EV-058, whose main claim is the 30 December ranking, stays unverified. The tally and the lead were rebuilt (15 partly confirmed, 3 unverified) | fixed |
| RT-07 | Security engineer | Card R36-2 | The NSA advisory covers national security systems. Read alone, the card could suggest a rule for every firm, which is the posts' error. | high | The first paragraph now says the list is for national security systems | fixed |
| RT-08 | Central banker | Card R36-11 | The card said one central bank did sell right after naming Russia's fall of 19 tonnes. | medium | Reworded: the Reserve Bank of Australia also sold | fixed |
| RT-09 | Central banker | Card R36-6 | An old Bank of England note keeps its value only if the Bank still exchanges it. | low | The Bank's page says there is no deadline to exchange old notes with it, and the card quotes that | kept |
| RT-10 | Energy analyst | R36C-08, card R36-22 | Congress has also ordered sales from the reserve by law, which the card leaves out. | low | The post's claim is about the floor, and the card makes no claim about other sales | answered |
| RT-11 | Lawyer | Card R36-20 | An unsigned bill becomes law after ten days, Sundays excepted, only if Congress has not adjourned. A pocket veto is possible when one Congress ends on 3 January. | high | The Governance note now states the rule from Article I, Section 7, including the adjournment case. The card keeps the reports' expectation as reported | fixed |
| RT-12 | Foreign-policy neutrality reviewer | Cards R36-19 and R36-24 | The US account comes first and Cuba's denial second, and the word captured is used for Maduro. | medium | Both sides' statements are given as the records give them, and captured is the word in the reports read. No card judges the strike | kept |
| RT-13 | Foreign-policy neutrality reviewer | Card R36-16 | A card on Israel bonds could read as taking a side. | medium | The card gives ICIJ's facts both ways (billions and no open market, but investment grade in July 2024) and no view on the policy | kept |
| RT-14 | Privacy officer | Register table, EV-038 | A post calls an unnamed company's shares a scam with a story about private talks. Repeating it could harm, even unnamed. | medium | Described in neutral words, with no company named (D-36-03). No X account is named anywhere in the round | fixed |
| RT-15 | Privacy officer | QUESTIONS_R36, r36_data.json | Could a claim description identify a private author? | low | Descriptions give the claim only, not the author, the handle or the post's own words. The post links stay in SRC-034A as before (D-XEV-01) | kept |
| RT-16 | Plain-language editor | Cards R36-2 and R36-9 | Deprecated, disallowed and M2 are not explained for a reader new to the subject. | medium | Added: deprecated means still allowed but to be replaced, and M2 is a broad count of money | fixed |
| RT-17 | Fairness-to-poster reviewer | R36C-06, card R36-21 | The 3,800 tonnes may come from an older USGS edition, so partly confirmed is harsh. | low | The card says this edition gives 3,450 and calls the share of about 1% right | kept |
| RT-18 | Fairness-to-poster reviewer | R36A-11, card R36-3 | The SNB post had the date wrong by five days. Is confirmed fair? | low | The paper, its authors and its idea match. The date is corrected on the card | kept |
| RT-19 | Crypto supporter | Card R36-17 | The Business line about miners shutting machines down reads as a warning on bitcoin. | low | It is a general point about mining costs. The card makes no claim about today's price against the cost | kept |
| RT-20 | Methodologist | All lanes | One claim per post may skip the claim that matters most. | medium | The main claim is the post's headline claim. Side claims that a record could test are on the cards (EV-008, EV-013, EV-018, EV-032) | kept |
| RT-21 | Owner-rule checker | R36A-14 to R36A-16 | Every fact must be dated, but the Fed, Bank of England and ECB pages carry no date. | low | The claim tables mark them undated and give the read date as the as-of date | kept |
| RT-22 | Consistency checker | Lead paragraph, QUESTIONS_R36, D-36-01 | After the EV-054 change, the counts must agree everywhere. | medium | The lead, the questions file and the decision were rebuilt from the same tally: 11, 15, 5, 3, 2, 10 and 12 | fixed |
| RT-23 | Fairness-to-poster reviewer | R36A-09, card R36-2 | The specialist site that reports the 30 December statement also says NIST set new dates that day. Leaving that out makes the reply look weaker than its best source. | medium | The claim row and the card now say so, and keep the verdict unverified because no NIST record read shows the dates | fixed |

## Voices used

Central banker, Consistency checker, Crypto supporter, Energy analyst, Fairness-to-poster reviewer, Foreign-policy neutrality reviewer, Lawyer, Methodologist, Owner-rule checker, Plain-language editor, Privacy officer, Security engineer, Source critic, Statistician. 14 voices, 23 findings, all answered.
