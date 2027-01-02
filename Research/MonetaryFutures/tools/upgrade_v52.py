"""One-off: apply the plan upgrade to version 5.2 (2026-12-11, Case 4) to PLAN.md, engine/ROLES.md and engine/SOURCES.md.
Each insertion point must occur exactly once, every new text is checked after apply, and banned characters stop the run.
Usage: python3 -I tools/upgrade_v52.py <research_root>"""
import pathlib, sys

root = pathlib.Path(sys.argv[1])
fail = []

def edit(path, pairs):
    p = root / path
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if s.count(old) != 1:
            fail.append(f"{path}: anchor found {s.count(old)} times: {old[:60]!r}")
            continue
        s = s.replace(old, new)
    for _, new in pairs:
        if new not in s:
            fail.append(f"{path}: new text missing after apply: {new[:60]!r}")
    return p, s

HEAD_OLD = "Version 5.1. Last updated 2026-11-11. "
HEAD_NEW = ("Version 5.2. Last updated 2026-12-11. Version 5.2 adds Case 4 (section 2D, the owner's fiction-to-mechanism test), "
            "five perspective and market-plumbing lenses in the intel flow (section 4.8), a standing world-events lane for every Desk round "
            "(section 6.5 and engine/ROLES.md), new footprint rows for shadow supply and trading around the clock (section 8.4), "
            "a source rule for fiction and AI search summaries (engine/SOURCES.md) and a queue of unverified leads (section 5.8). "
            "The full list of what changed from version 5.1 is in the round log under \"Plan upgrade to version 5.2\". "
            "Earlier versions, kept for the record: ")

CASE4 = """## 2D. Case 4: the fiction-to-mechanism test, the owner's fourth brief (2026-12-11, keep in full)

### 2D.1 What the owner brought
The owner shared a long AI search conversation about a television drama, Special Ops: Lioness, season 1, episodes 6 and 8. In the story a CIA supervisor tips her husband, a financier, that removing an oil magnate who acts as "a bank for terrorists" would put about 80 billion dollars of black-market oil back on the open market. He answers: "You're assuming putting it back on the open market is a good thing." She asks "whose perspective?" and he says she is now asking the wrong questions. In the finale the target is killed, the husband reports Brent crude down 8 dollars before the open, and asks her to "ask me who rings the bell". The owner then pushed the AI search answers with their own market knowledge: does news like this price in at once or over time, crude futures trade nearly around the clock so "the bell" is loose, daily settlement and margin cut-offs matter, large players deal through prime brokers and banks rather than retail screens, and wealthy investors build legal private intelligence networks from former officials, political intelligence firms and satellite and ship-tracking data. The owner asked to add this knowledge to the plan and the agents' tasks, to increase the intelligence stack, and to list it as a new version.

### 2D.2 What the owner got right
The owner's own corrections matched how markets work, and were sharper than the AI search answers they were checking. Oil futures trade almost 24 hours a day on five days, so there is no frozen overnight price waiting for a bell. Every venue still has a daily cut-off where positions are marked, margins are called and swaps roll. Prices move in two phases: a fast move on the expected change in supply, then slower discovery as physical barrels, offsetting producers and policy respond. Size buys access: large holders trade through prime brokers, banks and over-the-counter desks, at hours and in sizes a retail account cannot.

### 2D.3 What the engine lacked
1. Whose seat. The desk asks what happened and what it means for the dollar. It rarely sets out, for each shock, who wins and who loses and from whose seat a change looks good. Rounds 20 and 23 reported Brent's fall from about 110 to about 92 dollars as an energy-thesis item without a winners and losers table: producers, importers such as Malaysia, budgets, airlines and shippers, holders long and short.
2. Actor type. Lanes default to nations ("which nation?"). Groups of firms (a parent and many subsidiaries), trading houses, shipping networks and armed groups are named less often, although section 6 and ROLES already say a bloc is a label and not an actor.
3. Two markets. The desk counts official supply. Sanctioned and illicit barrels move in a second market with its own prices and discounts. Removing a bottleneck can move barrels from one market to the other, and the official price reacts to the expectation long before the barrels arrive.
4. Where and when a price is set. The desk dates prices but rarely records the venue, the session and whether a figure is a settlement or an intraday print. Weekend gaps, off-hours trading and daily cut-offs change what a "move" means.
5. Who knows first. Section 8.4 lists the footprints of trading ahead of news, but the flow has no step that asks who could know before the public, through which legal or illegal channel, and what mark that would leave.

### 2D.4 Where the specimen fails (each one is now a guard)
| Specimen move | Why it fails | Guard |
|---|---|---|
| Numbers from a drama (80 billion dollars, 8 dollars a barrel) | Fiction is written to make a point. Its numbers are props | Fiction is a hypothesis generator only (source class F in engine/SOURCES.md). Its numbers are never printed as facts |
| AI search answers with fluent citations | They mixed true market structure with claims no one had checked (episode details, dates, a launch date for 23-hour stock trading, a mayor's clearance) and some links pointed at pages that did not hold the claim | AI search summaries are T5 until each claim is fetched from the cited page. The citation must hold the number |
| "The people who control the bell" | A rule no observation can contradict slides into a control story (section 2C, the inversion rule) | Log it as a hypothesis with what would reveal it. Measure access and influence (Round 21) and say what the numbers cannot show |
| Insider tips between a spouse and a trader | Trading on classified or material non-public information is a crime in the United States | The desk describes legal channels, enforcement and the footprints of trading ahead of news. It never accuses a named person without a documented case, and never gives instructions |

### 2D.5 The lesson in one line
For every shock, ask whose seat you are sitting in: map who wins, who loses, who knew first, and where and when the price is set, before calling the shock good or bad.

---

## 3. The owner's thesis"""

LENSES = """
### 4.8 Perspective and plumbing lenses (version 5.2, 2026-12-11)
Built from Case 4 (section 2D). The seven moves stay. These five lenses are checks inside them. A lens is required when the question involves a price shock, a supply change, sanctions or an intelligence-style claim. Each lens has a pass test.

**Lens 1. Whose seat (inside Move 3).** For any shock, draw a winners and losers table before judging it: actor, direction (gains or loses), channel, rough size and source. The minimum rows for an oil shock are producing states and their budgets, importing states (always Malaysia), refiners, airlines and shippers, consumers through inflation, central banks through inflation and rates, and holders long and short. Pass: the table exists, and the answer names whose seat any "good" or "bad" is said from.

**Lens 2. What kind of actor (inside Moves 1 and 3).** Replace "which nation?" with "what kind of actor?": state, state agency, state-owned firm, private group (parent and subsidiaries), trading house, shipping or financial network, armed group, or an individual. For a group, use the cap table duty (engine/ROLES.md) to separate legal owner, beneficial owner and controller. Pass: every actor in the answer carries a type, and no people or faith is ever an actor.

**Lens 3. Two markets (inside Move 5).** For a commodity, map the official market and the shadow market side by side: who supplies each, at what discount, through which footprints (section 8.4: dark periods of ship transponders, ship-to-ship transfer areas, mirror trade data, sanctioned grade discounts). Say which barrels would move between the two markets if a bottleneck were removed or added, and how fast. Pass: the shadow side is sized or bounded, or marked unknown with where the desk looked.

**Lens 4. Where and when the price is set (inside Moves 4 and 6).** For every price the desk prints, record the venue, the session, and whether it is a settlement, a close or an intraday print, with its time zone. Separate the expectation move (futures and options) from the physical move (barrels loaded and delivered). Check offsetting actors before calling a move lasting (for oil: OPEC+ quotas, strategic stocks, the shadow market). Pass: price rows carry venue and session, and a move is called lasting only with a second dated reading.

**Lens 5. Who knows first (inside Move 7).** Ask who could know before the public, through which channel: official briefing tiers (the executive, then the congressional leaders and intelligence committees, then other members), legal private intelligence (former officials, political intelligence firms, satellite and ship-tracking data), and illegal channels (leaks, insider trading). Then name the footprint each would leave (section 8.4: options volume and open interest before the event, positioning reports, off-hours volume, enforcement actions). Pass: the answer says what the footprints show, or that none was found. It never names a person as trading on secret information without a documented case.
"""

RUNNING = """- Standing world-events lane (version 5.2): every Desk round gets a lane for summits, diplomacy, trade, sanctions and shocks in its window, with a winners and losers table (section 4.8, Lens 1) for each price shock. Rounds 20 and 23 showed that without it, major events are missed (Round 20 missed the summits and trade talks of its window).
- Handoff contract:"""

FOOT = """| Something that stopped | A series discontinued, a report delayed, a breakdown merged into "other" | The release calendar and archive of the publishing agency |"""
FOOT_NEW = FOOT + """
| Shadow oil supply (version 5.2) | Tankers with transponder dark periods, ship-to-ship transfers in known areas, a country's reported crude imports from a partner far above that partner's own exports or output, sanctioned grades sold at a discount | UN Comtrade and national customs (mirror data), tanker and AIS trackers, sanctions designations of vessels (OFAC, the EU and the UK), price reporting agency discount quotes |
| Trading around the clock (version 5.2) | Volume and price moves outside regular hours, weekend gaps at the Sunday open, the daily settlement price | Exchange session calendars (ICE, CME, Nasdaq, NYSE), settlement prices, CFTC Commitments of Traders |
| Who was briefed, and when (version 5.2) | Statutory notification rules, committee hearing records, declassified briefing records | Congress.gov and CRS reports on intelligence notification, committee calendars, the CIA Reading Room |"""

QUEUE_OLD = "### 5.4 Options backlog"
QUEUE_NEW = """### 5.8 Leads from Case 4 (unverified, for the next Desk round's lanes)
These came from an AI search conversation the owner shared on 2026-12-11. Each is T5 until a lane fetches it.
- 23-hour stock trading: the conversation said Nasdaq and NYSE Arca began trading US stocks 23 hours a day, five days a week, in early December 2026, with a one-hour daily pause for clearing. If true, it changes who can trade when and belongs on the Desk. Verify from the exchanges' own notices.
- Relabelled crude through Southeast Asian waters: test with mirror data whether a large buyer's reported crude imports "from Malaysia" exceed Malaysia's own reported crude exports and output, by year, and what share of the gap other sources attribute to sanctioned origins. Malaysian readers will care. Use neutral words and name only documented cases.
- Base rates for supply shocks: how far and how long Brent moved after past removals or returns of supply (for example the 2019 attack on Abqaiq, Libyan outages and returns, sanctions waivers). Add the cases to engine/BASE_RATES.md, so Lens 4 can test "lasting" against history.
- Off-hours price formation in oil: what share of Brent and WTI volume trades outside London and New York working hours, from exchange data.

### 5.4 Options backlog"""

LOG = """

### Plan upgrade to version 5.2 (2026-12-11): Case 4, whose seat, and market plumbing
Owner's brief (Case 4, section 2D): the owner shared an AI search conversation about a television drama in which a covert operation moves oil prices, tested its market claims with their own knowledge, and asked to add the useful knowledge to the plan and the agents' tasks, mention what changed, and list it as a new version.
What changed from version 5.1:
| Where | Version 5.1 | Version 5.2 |
|---|---|---|
| Section 2D (new) | Three origin cases | Case 4 kept in full: what the owner brought, what they got right, five gaps in the engine, four guards, the lesson in one line |
| Section 4.8 (new) | The seven moves and Unseen mode | Five lenses with pass tests: whose seat (winners and losers table), what kind of actor, two markets (official and shadow), where and when a price is set, who knows first. Published on the site through ai/method.md |
| Section 5.8 (new) | No queue for this topic | Four unverified leads for the next Desk round: 23-hour stock trading, relabelled crude and mirror data, supply-shock base rates, off-hours oil trading |
| Section 6.5 | Lanes chosen per round | A standing world-events lane in every Desk round, with a winners and losers table for each price shock |
| Section 8.4 | 14 footprint rows | 17 rows: shadow oil supply, trading around the clock, who was briefed and when |
| engine/ROLES.md | Role cards version 5.0 | Version 5.2 duties: the framer asks whose seat and what kind of actor, the Data lane records venue and session, the Ledger lane maps two markets, a new World-events lane card, the red team speaks from five seats, the verifier blocks fiction and unfetched AI search rows, the court requires a winners and losers table for price shocks |
| engine/SOURCES.md | Cards for named sources | Two source classes: fiction (F, hypothesis only) and AI search summaries (T5 until each claim is fetched) |
Not done, on purpose: no research was run on the conversation's factual claims, and nothing from it is printed on the Desk. The leads in section 5.8 wait for the next Desk round. Nothing in this upgrade is a finding about the world.
"""

ROLES_OLD = "## Pathfinder (Unseen mode only, top tier)"
ROLES_NEW = """## Duties added in version 5.2 (Case 4, PLAN section 2D and 4.8)
- Cold framer: for any price shock, supply change or sanctions question, write the "whose seat" question into the brief (Lens 1) and give every actor a type (Lens 2). Ask "what kind of actor?", never only "which nation?".
- Data lane: every price row carries venue, session, and settlement or intraday, with time zone (Lens 4). Separate the expectation move from the physical move. A move is called lasting only with a second dated reading.
- Ledger lane: for a commodity, map the official and the shadow market side by side, with the footprints used to size or bound the shadow side (Lens 3, PLAN 8.4).
- Red team: add a "five seats" pass for any price shock: a producing state's budget office, an importing state (Malaysia), a refiner or airline, a trader long and a trader short. Each says whether the change is good from its seat and why.
- Verifier: a row whose only source is fiction (class F) or an AI search summary that was not fetched (T5) is never printed. Check that each cited page actually holds the number.
- Court: a price shock may not be called good or bad without a winners and losers table. Rule on Lens 5 claims (who knew first) only on footprints, never on motive alone.

## Standing lane: World events (every Desk round, version 5.2)
Purpose: no summit, trade deal, sanctions action or supply shock in the round's window goes unrecorded (Rounds 20 and 23).
Do:
1. List the window's leaders' meetings, trade measures, sanctions actions and supply shocks, each with date, place, who, and whether it was agreed, announced or proposed, from official texts first.
2. For each price shock, a winners and losers table (PLAN 4.8, Lens 1), with Malaysia always as a row.
3. For each owner recollection or popular claim, grade it part by part: confirmed, partly confirmed, not found, with the closest real events.
Output: roundN/lanes/RNx-world.md with a ledger in the standard format. Mid tier. Budget as other standing lanes.

## Pathfinder (Unseen mode only, top tier)"""

SRC_ROW_ANCHOR = "| Official sources (Fed, Treasury, BIS, IMF) |"
SRC_NEW_ROWS = """| Fiction (class F, version 5.2): films, series, novels | Studios and audiences. Written to make a point and to entertain | A story | Case 4: the drama's market logic matched real mechanisms in outline, its numbers are props | Numbers chosen for drama, compressed timing | That a scene is simplified | 2026-12-11 |
| AI search summaries (version 5.2): for example a search engine's AI mode | The search provider. Rewarded for a fluent, complete-looking answer | Summaries with links | Case 4: market structure mostly right, several unchecked dates and details, some links did not hold the claim | Confident gap-filling, citations that do not hold the number | "I could not find this" | 2026-12-11 |
"""

p1, s1 = edit("PLAN.md", [(HEAD_OLD, HEAD_NEW), ("---\n\n## 3. The owner's thesis", "---\n\n" + CASE4),
                          ("\n---\n\n## 5. ", LENSES + "\n---\n\n## 5. "), ("- Handoff contract:", RUNNING),
                          (FOOT, FOOT_NEW), (QUEUE_OLD, QUEUE_NEW)])
s1 = s1.rstrip("\n") + LOG
p2, s2 = edit("engine/ROLES.md", [("# Engine role cards (version 5.0, 2026-11-11)", "# Engine role cards (version 5.2, 2026-12-11. Version 5.0 cards unchanged, 5.2 duties added below)"),
                                  (ROLES_OLD, ROLES_NEW)])
p3 = root / "engine/SOURCES.md"
s3 = p3.read_text(encoding="utf-8")
k = s3.find(SRC_ROW_ANCHOR)
if k < 0 or s3.count(SRC_ROW_ANCHOR) != 1:
    fail.append("SOURCES.md anchor")
else:
    s3 = s3[:k] + SRC_NEW_ROWS + s3[k:]

for name, text in (("PLAN.md additions", HEAD_NEW + CASE4 + LENSES + RUNNING + FOOT_NEW + QUEUE_NEW + LOG),
                   ("ROLES.md additions", ROLES_NEW), ("SOURCES.md additions", SRC_NEW_ROWS)):
    bad = [c for c in ("—", "–", ";") if c in text]
    if bad:
        fail.append(f"{name}: banned characters {bad}")
if fail:
    sys.exit("FAILED, nothing written:\n  " + "\n  ".join(fail))
p1.write_text(s1, encoding="utf-8"); p2.write_text(s2, encoding="utf-8"); p3.write_text(s3, encoding="utf-8")
print("version 5.2 applied and verified")
