# The Vault

The background store of the Intelligence stack (PLAN.md section 8.6, version 5.3). The reading pages stay light. Everything behind them is kept here, whole and linked.

- `requests/` every owner request word for word, and `index.json`: what was asked, where it landed, what was left out.
- `sources/` every pasted transcript or chat, whole, with a hash.
- `prices/observations.csv` every price reading: venue, contract, session, kind (settle, close, intraday, fix, assessment, averages, or a speaker's claim), source, and which earlier reading it confirms.
- `decisions.jsonl` every court decision, with the rule ids and plan version it relied on and what would reopen it.
- `rules.json` every rule, with its start date, scope and later changes.
- `rechecks.jsonl` re-checks done after a rule changed.
- `graph.json` and `INDEX.md` are built by `python3 -I tools/build_vault.py .` Do not edit them by hand.

Ask it before new work: `python3 -I tools/ask_vault.py . "words"`, `--id P23-01`, or `--text "exact phrase"`.

Owner requests and pasted sources stay in this private repo. Only prices, decisions, rules and the index go into the public AI reading pack.
