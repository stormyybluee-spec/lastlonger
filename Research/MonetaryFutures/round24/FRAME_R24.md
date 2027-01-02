# Round 24 frame (2026-12-23): the G20 Miami summit, and the Desk from 2 to 23 December 2026

Stack: Intelligence (Desk). Numbering: Round 19 (the gate) and Round 22 (the lever) stay reserved for Level 3, so this Desk round is 24. Plan version 5.3 (the Vault) is built in the same session, so this is the first round that writes prices and decisions into the Vault.

## Owner's ask (2026-12-23, request REQ-007, kept whole in vault/requests/REQ-007.md)
The owner pasted four White House transcripts of the G20 summit held at Doral, Miami, in December 2026 (vault/sources/SRC-007A to SRC-007D). Their words: "use what information given, so you understand the G20 updates, and you can update the geopolitical, tension, concerns, and economics, future directions. Take with a sense of salt."

## What "with salt" means here
A summit transcript is a record of what leaders SAID, not of what is true. Every number and every "we did" in a speech is a claim by that speaker. The lanes grade each claim the Desk might use:
- confirmed (a primary source or two independent reliable sources agree),
- partly confirmed (true in part, or true with a different number, date or scope),
- contradicted (good sources say otherwise),
- not found (no source either way),
- opinion or plan (a view or a promise, not a checkable fact).
The speaker's role matters: a host praising their own year, a leader at war, an exporter praising oil. Quote neutrally. No blame on any people, nation or faith.

## Order of the four transcripts (from internal references)
- SRC-007D (transcript 4): day 1 opening and plenary session 1, growth and deregulation.
- SRC-007C (transcript 3): day 2 morning, signing of the Trump Route Accords Declaration (Erdogan in SRC-007B says it was signed "this morning").
- SRC-007B (transcript 2): day 2, energy abundance session.
- SRC-007A (transcript 1): day 2, energy and innovation (AI) statements, handover of the presidency to the United Kingdom.
The lanes confirm the exact dates.

## Jobs
1. What the summit agreed: the Doral Declaration and any other adopted texts (the Carolina Principles, AI prosperity goals, clean cooking, critical minerals), with what is binding, voluntary, or only spoken. Who was absent and why (South Africa). The 2027 UK presidency (Manchester) and 2028 Korea presidency.
2. Tension map as of 23 December 2026: Russia and Ukraine (the announced holiday ceasefires and prisoner exchange), Iran and the Strait of Hormuz (the naval blockade, shipping, Houthi attacks), Venezuela, Israel, Gaza, the DRC Ebola outbreak, the South Caucasus (the Trump Route), US and China (the dinner, the AI guardrail talks, purchases, the refinery idea).
3. Economics and future direction: oil and gas prices (with the Version 5.2 price-venue rule, see below), growth claims, debt and the cost of capital for poorer countries, trade deals announced at or around the summit (US with India and Vietnam, EU with China and others), AI investment and bubble warnings, AI and cyber risk claims, the 10 January 2027 US and China cliff and the Section 301 docket.
4. Malaysia's seat in all of this: oil and gas prices, exports, chips, trade deals, ASEAN (Singapore chairs ASEAN in 2027), the MH17 references.
5. Dated predictions with clear rules for the next round to score.

## The price rule for this round (Plan 4.8 Lens 4, refined by Plan version 5.3)
Every price a lane finds goes into a price table, one row per reading, in the Vault format below. The Desk will print only the one or two prices that carry an argument. The rest live in the Vault. Columns:
`id,instrument,value,unit,venue,contract,session,kind,observed_at_utc,as_of,source_url,source_date,quoted_by,round,confirms,status,note`
- kind is one of: settle, close, intraday, fix, assessment, monthly_avg, retail_avg, claim (a number said by a speaker, not a market reading).
- confirms names the id of an earlier reading this one confirms, if any. status is one of: single, confirmed, conflicting, claim-unverified, claim-confirmed, claim-contradicted.

## Lanes
- R24A (strong): the summit texts, security and diplomacy, AI and cyber risk claims. Output round24/lanes/R24A-world.md.
- R24B (strong): prices, growth, debt, trade deals, AI money, Malaysia. Output round24/lanes/R24B-money.md and round24/lanes/R24B-prices.csv.

## Rules
Every figure and event dated and sourced, primary sources first. Ledger rows in the standard format: `| id | claim | tier | status | source URL | source date | as-of date | falsifier |`. Memory rows are not printed. Neutral words on leaders. Not advice. Plain English for an 18-year-old reader with English as a second language. No em-dashes, no en-dashes, no semi-colons anywhere.
