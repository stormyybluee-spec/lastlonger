"""One-off: apply the plan upgrade to version 5.3 (2026-12-23, the Vault) to PLAN.md, engine/ROLES.md and engine/SOURCES.md.
Each insertion point must occur exactly once, every new text is checked after apply, and banned characters stop the run.
Usage: python3 -I tools/upgrade_v53.py <research_root>"""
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


HEAD_OLD = "Version 5.2. Last updated 2026-12-11. "
HEAD_NEW = ("Version 5.3. Last updated 2026-12-23. Version 5.3 adds the Vault (section 8.6), the background store of the Intelligence stack: "
            "every owner request and every pasted source kept whole, a price table that holds the venue record so the Desk can stay light, "
            "court decisions stamped with the rules they relied on, a rule registry with dates, a link graph, a sweep that flags old decisions "
            "when a rule changes, and two tools to build and ask it. It also adds the speech-claim grading scale (engine/SOURCES.md). "
            "The full list of what changed from version 5.2 is in the round log under \"Plan upgrade to version 5.3\". "
            "Earlier versions, kept for the record: Version 5.2. Last updated 2026-12-11. ")

QS_OLD = "1. Read this whole file. Then read `REPORT.md`, then the latest round folder.\n"
QS_NEW = QS_OLD + ("1b. Ask the Vault before any new research (section 8.6): run `python3 -I tools/build_vault.py .`, read `vault/INDEX.md` "
                   "(open carry-over from the owner's requests, decisions to re-check after rule changes, cards over the price diet), then "
                   "`python3 -I tools/ask_vault.py . \"<question>\"`. Store a new owner request whole in `vault/requests/` before you summarize it.\n")

MAP_OLD = "| `round9/` | Round 9: owner input"
MAP_NEW = ("| `vault/` | The Vault (section 8.6): `requests/` (owner requests, verbatim), `sources/` (pasted transcripts and chats, whole, hashed), "
           "`prices/observations.csv` (every price reading with venue, session and kind), `decisions.jsonl`, `rules.json`, `rechecks.jsonl`, "
           "and the built `graph.json` and `INDEX.md` |\n"
           "| `tools/build_vault.py`, `tools/ask_vault.py` | Check, link and sweep the Vault, then ask it: `python3 -I tools/build_vault.py .`, "
           "`python3 -I tools/ask_vault.py . \"<words>\"`, `--id <id>`, `--text \"<phrase>\"` |\n") + MAP_OLD

LENS4_OLD = "Pass: price rows carry venue and session, and a move is called lasting only with a second dated reading."
LENS4_NEW = LENS4_OLD + (" Version 5.3: the record lives in the Vault price table (`vault/prices/observations.csv`, section 8.6), not on the page. "
                         "The Desk prints only the prices that carry the argument (the price diet), and each one can be traced to its Vault row.")

STEP11_OLD = "11. Publish: rebuild the ledger and the site, then the AI reading pack"
STEP11_NEW = ("10b. Vault (version 5.3): add every price reading to `vault/prices/observations.csv`, every court decision to `vault/decisions.jsonl` "
              "with its rules and plan version, update `vault/requests/index.json` (where the request landed, what was left out), then run "
              "`tools/build_vault.py`. It must exit clean. Clear sweep flags only by a real re-check written to `vault/rechecks.jsonl`.\n") + STEP11_OLD

VAULT = """## 8.6 The Vault: the background store of the intelligence stack (version 5.3, 2026-12-23)
Why (the owner's request of 2026-12-23, REQ-007, kept whole in `vault/requests/REQ-007.md`): the owner wants the price-venue rule of Lens 4 but not a Desk crowded with prices. They noticed that the work behind each answer was often summarized and the rest lost, so the same work had to be done twice. And they asked for a store where all the work is kept and linked, so a future question can be answered from the stack, and so that when a rule changes, the reason for an old decision is still on record and can be re-checked under the new rule.

What was measured before building it (2026-12-23): 37 Desk cards carry more than two prices or money figures in their visible part or more than five in the whole card (Round 20 card R20-7 carries 19). Owner requests before this version lived only as summaries in the round log, and the pasted transcripts were not kept anywhere in the repo. Court decisions did not record which rules they relied on.

What it is. A folder, `vault/`, plus two scripts.
| Part | What it holds | Rule |
|---|---|---|
| `vault/requests/REQ-nnn.md` and `index.json` | Every owner request word for word, and for each: the asks, the rounds it fed, where it landed, what was left out | R-VERBATIM: store first, summarize after. "Left out" is never empty by accident: it is the carry-over list |
| `vault/sources/SRC-nnn.md` and `index.json` | Every pasted transcript, chat or document, whole, with a hash so any later change shows | A speech or video is a claim by the speaker (R-SPEECH-CLAIM, engine/SOURCES.md) |
| `vault/prices/observations.csv` | One row per price reading: instrument, value, unit, venue, contract, session, kind (settle, close, intraday, fix, assessment, monthly average, retail average, or claim), time, as-of date, source, who said it, round, which earlier reading it confirms, status | Lens 4 lives here. A move is lasting only when a later row confirms an earlier one |
| `vault/decisions.jsonl` | Every court decision: what was decided, why, the rule ids and plan version it relied on, its scope, its inputs, and what would reopen it | R-DECISION-STAMP |
| `vault/rules.json` | Every rule with an id, where it is written, the version and date it began, its scope, and each later change | Change a rule here and in the plan together |
| `vault/rechecks.jsonl` | Re-checks done after a rule change: decision, rule, date of the change, result | Only a real re-check clears a flag |
| `vault/graph.json`, `vault/INDEX.md` | Built by `tools/build_vault.py`: every request, source, round, claim, prediction, price, decision and rule as a node, with typed links (fed, contains, in, relied_on, used, confirms) | Never edit by hand |

How it answers "why did we decide that?". Every decision carries the rules it used and the date. When a rule changes, or a new rule with the same scope arrives, `tools/build_vault.py` lists every earlier decision it touches in `vault/INDEX.md` under "Rule-change sweep". The next round re-checks each one under today's rules and writes the result to `vault/rechecks.jsonl`, so the old reason and the new verdict sit side by side. A decision is never silently rewritten.

How it saves double work. Before any lane starts, the orchestrator runs `tools/ask_vault.py` on the question (R-VAULT-FIRST). Matches come back with everything linked to them: the claim, its round, the decision that used it, the rule behind that decision, and the price rows. A lane is briefed with what the Vault already holds and asked only for what is new or stale.

The price diet (R-PRICE-DIET). The visible part of a Desk card (headline, question, first paragraph) carries at most two prices or money figures, and the whole card at most five. Every other reading goes to the Vault. `tools/build_vault.py` lists cards over the limit. Cards made before version 5.3 are slimmed when next touched, not all at once.

Why links and not only files. The owner's image: in data with many dimensions, the structure lives in how things connect, and "geometry is part of the substrate, not an afterthought". The plain version used here: the links are data. Two items are close when they share a source, a rule, a round or a decision, not when they share words. A rule change travels along its links to every decision it touches. No claim is made that the Vault computes curved geometry. It is a graph with dated, typed links, which is the part of that idea this project needs.

What stays private. The Vault lives in the repo. Owner requests and pasted sources are not copied into the public AI reading pack. The pack carries the price table, the decisions, the rules and the index (section 8.5).

Limits, stated plainly. Requests before 2026-11-16 exist only as summaries in this plan (section 2 and the round log), because the conversation that held them is gone. Decisions before version 5.3 were backfilled for Rounds 20 to 23 and version 5.2 only. Price rows before Round 24 were backfilled from Round 20's oil readings only.

---

## 9. Continuous mode"""

LOG_ANCHOR = "### Plan upgrade to version 5.2 (2026-12-11): Case 4, whose seat, and market plumbing"
LOG53 = """### Plan upgrade to version 5.3 (2026-12-23): the Vault
The owner's request (REQ-007, verbatim in `vault/requests/REQ-007.md`): keep the price-venue rule but out of the reading view, keep every request and all the work so nothing is lost to summaries, link it so the stack can answer later questions, and keep the reason behind each decision so a rule change can be re-checked. Built in the same session as Round 24.

What changed from version 5.2:
| Area | Version 5.2 | Version 5.3 |
|---|---|---|
| Owner requests | Summarized in the round log | Stored word for word in `vault/requests/`, with asks, where each landed and what was left out (7 backfilled from 2026-11-16) |
| Pasted sources | Not kept in the repo | Stored whole and hashed in `vault/sources/` (6 so far, including the four G20 Miami transcripts) |
| Price venue record (Lens 4) | Printed with each price on the page | Kept in `vault/prices/observations.csv`. The page prints only prices that carry the argument |
| Price load on the Desk | No limit | The price diet: two in the visible part of a card, five in the whole card, checked by script |
| Court decisions | In debate files, without the rules they used | Also in `vault/decisions.jsonl`, stamped with rule ids and plan version (10 backfilled) |
| Rules | Spread across the plan and engine files | Also in `vault/rules.json` with start date, scope and change history (24 rules) |
| Rule changes | No record of which old decisions they touch | The sweep in `tools/build_vault.py` lists them, re-checks go to `vault/rechecks.jsonl` |
| Finding past work | `tools/xref.py` (regex over ledger and pages) | Also `tools/ask_vault.py`: ranked matches with their links, by id, or over the full stored text |
| Speech and video claims | Graded as ordinary sources | Graded confirmed, partly confirmed, contradicted, not found, or opinion (engine/SOURCES.md) |
| Round steps (6.6) | 12 steps | Step 1b ask the Vault, step 10b write to the Vault |
Unchanged: the evidence ladder, the seven moves, Unseen mode, the five lenses, the two stacks, the pipeline and its tiers.

""" + LOG_ANCHOR

ROLES_OLD = "## Standing lane: World events (every Desk round, version 5.2)"
ROLES_NEW = """## Duties added in version 5.3 (the Vault, PLAN section 8.6)
- Triage (orchestrator): store the owner's request whole in `vault/requests/` and any pasted material in `vault/sources/` before writing the frame. Run `tools/ask_vault.py` on the question and put what the Vault already holds into the brief, so lanes look only for what is new or stale.
- Every lane: a number said in a speech, video or interview is a claim by the speaker. Grade it confirmed, partly confirmed, contradicted, not found, or opinion, and name the speaker.
- Data lane: write every price reading to the round's price CSV in the Vault format (`id,instrument,value,unit,venue,contract,session,kind,observed_at_utc,as_of,source_url,source_date,quoted_by,round,confirms,status,note`). Speaker numbers go in with kind `claim`.
- Editor: keep each Desk card within the price diet (two prices or money figures in the visible part, five in the whole card). Cite the Vault for the rest.
- Court: write each ruling that changes the Desk to `vault/decisions.jsonl` with the rule ids and plan version it relied on and what would reopen it. Work through the "Rule-change sweep" in `vault/INDEX.md` for decisions in the round's area and record each re-check in `vault/rechecks.jsonl`.
- Scorekeeper: update `vault/requests/index.json` (where the request landed, what was left out) and run `tools/build_vault.py`, which must exit clean.

""" + ROLES_OLD

SRC_OLD = "| AI search summaries (version 5.2)"
SRC_NEW = ("| Speeches, summit videos and interviews (version 5.3) | The speaker's office. Rewarded for looking strong at home and abroad | Statements, numbers, promises | "
           "Round 24 (G20 Miami): many numbers were right in outline, some were rounded up, some referred to a different measure or date | "
           "Rounded or best-case numbers, own record praised, rivals' record blamed | What went wrong on their side | 2026-12-23 |\n") + SRC_OLD

p1, s1 = edit("PLAN.md", [(HEAD_OLD, HEAD_NEW), (QS_OLD, QS_NEW), (MAP_OLD, MAP_NEW), (LENS4_OLD, LENS4_NEW),
                          (STEP11_OLD, STEP11_NEW), ("---\n\n## 9. Continuous mode", VAULT), (LOG_ANCHOR, LOG53)])
p2, s2 = edit("engine/ROLES.md", [(ROLES_OLD, ROLES_NEW),
                                  ("# Engine role cards (version 5.2, 2026-12-11. Version 5.0 cards unchanged, 5.2 duties added below)",
                                   "# Engine role cards (version 5.3, 2026-12-23. Version 5.0 cards unchanged, 5.2 and 5.3 duties added below)")])
p3, s3 = edit("engine/SOURCES.md", [(SRC_OLD, SRC_NEW)])

for name, text in (("PLAN.md additions", HEAD_NEW + QS_NEW + MAP_NEW + LENS4_NEW + STEP11_NEW + VAULT + LOG53),
                   ("ROLES.md additions", ROLES_NEW), ("SOURCES.md additions", SRC_NEW)):
    for ch, label in (("\u2014", "em-dash"), ("\u2013", "en-dash"), (";", "semi-colon")):
        if ch in text:
            fail.append(f"{name}: contains {label}")
if fail:
    sys.exit("FAILED, nothing written:\n  " + "\n  ".join(fail))
for p, s in ((p1, s1), (p2, s2), (p3, s3)):
    p.write_text(s, encoding="utf-8")
print("version 5.3 applied")
