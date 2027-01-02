#!/usr/bin/env python3
"""Check a Fault Line seat file (plan version 7.0, Phase 5, REQ-031).

Usage, from the MonetaryFutures folder:
  python3 -I tools/check_faultlines.py engine/faultlines/FL_<date>.json [--root .]

A file is either a pressure scan (the short scan at every Desk round, and the seat's dry run) or
a full run (every Full round). The checker tests:
  - fields: every line has a crack in plain words, pipes, a clock, the other side, gauges, a price
    check, consensus heat, evidence for and against, what would prove the Desk wrong, tripwires
    and its gaps
  - clocks: ISO dates, a kind, a source, and a flag for whether the date is confirmed by a record.
    A line listed as a fault line needs at least one confirmed clock inside the horizon (the
    R-CLOCK proposal: a break names its trigger and its window)
  - sources: every source is a Desk card (claims.json), a record of this file, or a gauge on the
    board file it names
  - order of numbers (R-BLIND-FIRST): a pressure scan writes no Desk odds and registers nothing.
    A full run needs blind odds and the Desk's odds for each quarter of the horizon, whole numbers
    from 0 to 99, registered predictions for each listed line, and tail gaps with reasons
  - privacy (D-FL-02): no name from the private expert map, dissenters by id only, no email
  - house style: no dashes, no semicolons, no gendered pronouns, no AI model names, and the
    disclaimer
Exit code 0 when the file passes.
"""
import datetime as dt
import json
import pathlib
import re
import sys

STYLE_BAD = re.compile(r"[\u2013\u2014\x3b]")
PRON = re.compile(r"\b(he|she|his|her|him|hers|himself|herself)\b", re.I)
AI_NAMES = re.compile(r"\b(GPT|ChatGPT|Claude|Gemini|Llama|LLaMA|Mistral|Mixtral|Grok|DeepSeek|Qwen|Sonnet|Opus|Haiku|Copilot|Bard|PaLM)\b")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")
QLAB = re.compile(r"^\d{4}Q[1-4]$")
EXID = re.compile(r"^EX-\d{3}$")
KINDS = {"pressure scan", "full"}
STATUSES = {"listed", "watch", "candidate", "dropped"}
CLOCK_KINDS = {"maturity", "reset", "refinancing", "legal", "policy", "auction", "expiry", "data", "earnings", "vote", "redemption", "deadline"}
STARTS = {"Quick run", "Standard run", "Full round"}
GAUGE_USE = {"in use", "on trial", "untested", "raw"}
LINE_FIELDS = ("id", "name", "crack", "status", "rank", "why_rank", "pipes", "clock", "other_side", "gauges",
               "price_check", "consensus", "evidence_for", "evidence_against", "wrong_if", "tripwires", "gaps",
               "odds", "predictions")
DISCLAIMER = "Information, not instruction."


def quarters_from(date, n):
    y, q = date.year, (date.month - 1) // 3 + 1
    out = []
    for _ in range(n):
        q += 1
        if q == 5:
            y, q = y + 1, 1
        out.append(f"{y}Q{q}")
    return out


def quarter_end(label):
    y, q = int(label[:4]), int(label[-1])
    m = q * 3
    nxt = dt.date(y + (m == 12), (m % 12) + 1, 1)
    return nxt - dt.timedelta(days=1)


def expert_names(root):
    p = root / "vault" / "experts.jsonl"
    names = set()
    if not p.exists():
        return names
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        for k in ("name", "handle"):
            v = (d.get(k) or "").strip()
            if len(v) >= 4:
                names.add(v)
                last = v.split()[-1]
                if len(last) >= 5 and last[0].isupper():
                    names.add(last)
    return names


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    path = pathlib.Path(argv[0])
    root = pathlib.Path(argv[argv.index("--root") + 1]) if "--root" in argv else pathlib.Path(".")
    root = root.resolve()
    errs, warns = [], []
    text = path.read_text(encoding="utf-8")
    d = json.loads(text)

    # top level
    for k in ("id", "kind", "date", "board", "horizon_quarters", "quarters", "lines", "dissent_radar", "records", "costs", "notes"):
        if k not in d:
            errs.append(f"missing top-level field {k}")
    if errs:
        return report(path, errs, warns, d)
    if d["kind"] not in KINDS:
        errs.append(f"kind must be one of {sorted(KINDS)}")
    if not ISO.match(d["date"]):
        errs.append("date must be YYYY-MM-DD")
    date = dt.date.fromisoformat(d["date"])
    want_q = quarters_from(date, int(d["horizon_quarters"]))
    if d["quarters"] != want_q:
        errs.append(f"quarters must be the {d['horizon_quarters']} quarters after the scan date: {want_q}")
    horizon_end = quarter_end(want_q[-1])
    if DISCLAIMER not in d["notes"]:
        errs.append("notes must include the disclaimer")

    # sources the file may cite
    claims = json.loads((root / "claims.json").read_text(encoding="utf-8"))
    rows = claims["claims"] if isinstance(claims, dict) and "claims" in claims else claims
    card_ids = {r.get("id") for r in rows if isinstance(r, dict) and r.get("id")}
    rec_ids = {r.get("id") for r in d["records"]}
    for r in d["records"]:
        for k in ("id", "url", "fetched", "http", "what"):
            if k not in r:
                errs.append(f"record {r.get('id')}: missing {k}")
        if r.get("http") == 200 and not r.get("sha256"):
            errs.append(f"record {r.get('id')}: a record that answered needs its sha256")
    board_ids = set()
    bp = root / d["board"]
    if not bp.exists():
        errs.append(f"board file {d['board']} not found")
    else:
        b = json.loads(bp.read_text(encoding="utf-8"))
        for part in ("in_use", "on_trial", "thresholds", "pipes"):
            for x in b.get(part, []):
                for one in str(x["id"]).split(", "):
                    board_ids.add(one)

    def source_ok(s, where):
        if not s:
            errs.append(f"{where}: no source")
            return
        for one in re.split(r",\s*", s):
            one = one.strip()
            if one in rec_ids or one in board_ids or one in card_ids or one.startswith("BLK-"):
                continue
            errs.append(f"{where}: source {one!r} is not a record of this file, a gauge on the board or a Desk card")

    # lines
    ids = set()
    listed = 0
    for ln in d["lines"]:
        lid = ln.get("id", "?")
        for k in LINE_FIELDS:
            if k not in ln:
                errs.append(f"{lid}: missing {k}")
        if any(k not in ln for k in LINE_FIELDS):
            continue
        if lid in ids:
            errs.append(f"{lid}: id used twice")
        ids.add(lid)
        if ln["status"] not in STATUSES:
            errs.append(f"{lid}: status must be one of {sorted(STATUSES)}")
        if not 20 <= len(ln["crack"]) <= 500:
            errs.append(f"{lid}: the crack needs 20 to 500 characters of plain words")
        if not ln["pipes"]:
            errs.append(f"{lid}: no pipes")
        for i, p in enumerate(ln["pipes"]):
            if not p.get("who") or not p.get("stretch"):
                errs.append(f"{lid} pipe {i + 1}: needs who and stretch")
            source_ok(p.get("source"), f"{lid} pipe {i + 1}")
        confirmed_in = 0
        for i, c in enumerate(ln["clock"]):
            w = f"{lid} clock {i + 1}"
            if not ISO.match(str(c.get("date", ""))):
                errs.append(f"{w}: date must be YYYY-MM-DD")
                continue
            if c.get("kind") not in CLOCK_KINDS:
                errs.append(f"{w}: kind must be one of {sorted(CLOCK_KINDS)}")
            if not isinstance(c.get("confirmed"), bool):
                errs.append(f"{w}: confirmed must be true or false")
            if not c.get("what"):
                errs.append(f"{w}: says nothing")
            source_ok(c.get("source"), w)
            cd = dt.date.fromisoformat(c["date"])
            if c.get("confirmed") and date <= cd <= horizon_end:
                confirmed_in += 1
        if not ln["clock"]:
            errs.append(f"{lid}: no clock")
        if ln["status"] == "listed":
            listed += 1
            if confirmed_in == 0:
                errs.append(f"{lid}: a listed fault line needs a confirmed clock inside the horizon (R-CLOCK)")
        elif confirmed_in == 0:
            warns.append(f"{lid}: no confirmed clock inside the horizon yet")
        os_ = ln["other_side"]
        for k in ("paid_to_look_away", "takes_loss", "backstop"):
            if not isinstance(os_.get(k), list) or not os_.get(k):
                errs.append(f"{lid}: other_side.{k} needs at least one entry")
        for i, g in enumerate(ln["gauges"]):
            if g.get("use") not in GAUGE_USE:
                errs.append(f"{lid} gauge {i + 1}: use must be one of {sorted(GAUGE_USE)}")
            source_ok(g.get("id"), f"{lid} gauge {i + 1}")
        for i, p in enumerate(ln["price_check"]):
            if not p.get("what") or not p.get("market_says"):
                errs.append(f"{lid} price check {i + 1}: needs what and market_says")
            source_ok(p.get("source"), f"{lid} price check {i + 1}")
        con = ln["consensus"]
        if not isinstance(con.get("official_words"), list):
            errs.append(f"{lid}: consensus.official_words must be a list")
        for i, o in enumerate(con.get("official_words", [])):
            source_ok(o.get("source"), f"{lid} official words {i + 1}")
        dis = con.get("dissent", {})
        for k in ("mapped", "early_callers", "ids", "record"):
            if k not in dis:
                errs.append(f"{lid}: consensus.dissent.{k} missing")
        for x in dis.get("ids", []):
            if not EXID.match(str(x)):
                errs.append(f"{lid}: dissenters are named by id only (EX-000), found {x!r}")
        if not ln["wrong_if"]:
            errs.append(f"{lid}: wrong_if is empty")
        if not ln["evidence_for"] or not ln["evidence_against"]:
            errs.append(f"{lid}: needs evidence for and against")
        for i, t in enumerate(ln["tripwires"]):
            for k in ("indicator", "now", "trigger", "starts"):
                if not t.get(k):
                    errs.append(f"{lid} tripwire {i + 1}: missing {k}")
            if t.get("starts") and t["starts"] not in STARTS:
                errs.append(f"{lid} tripwire {i + 1}: starts must be one of {sorted(STARTS)}")
        if d["kind"] == "pressure scan":
            if ln["odds"] is not None or ln["predictions"]:
                errs.append(f"{lid}: a pressure scan writes no Desk odds and registers nothing (R-BLIND-FIRST)")
        else:
            o = ln["odds"] or {}
            for k in ("blind", "desk"):
                v = o.get(k)
                if not isinstance(v, list) or len(v) != len(want_q) or not all(isinstance(x, int) and 0 <= x <= 99 for x in v):
                    errs.append(f"{lid}: odds.{k} needs a whole number from 0 to 99 for each of the {len(want_q)} quarters")
            if ln["status"] == "listed" and not ln["predictions"]:
                errs.append(f"{lid}: a listed line in a full run registers predictions with windows")
    if d["kind"] == "full":
        for i, t in enumerate(d.get("tail_gaps", [])):
            if not t.get("reason"):
                errs.append(f"tail gap {i + 1}: needs a reason (R-TAIL-GAP)")
    rad = d["dissent_radar"]
    for k in ("private_file", "mapped_with_view", "coverage_note"):
        if k not in rad:
            errs.append(f"dissent_radar.{k} missing")
    if rad.get("private_file") and not str(rad["private_file"]).startswith("engine/experts/"):
        errs.append("dissent_radar.private_file must sit in engine/experts/, which git ignores")

    # privacy and style over the whole text
    for name in sorted(expert_names(root)):
        if re.search(r"\b" + re.escape(name) + r"\b", text):
            errs.append(f"a name from the private expert map appears in the file ({name[:2]}...), D-FL-02")
    if EMAIL.search(text):
        errs.append("an email address appears in the file")
    for label, rx in (("dash or semicolon", STYLE_BAD), ("gendered pronoun", PRON), ("AI model name", AI_NAMES)):
        for m in rx.finditer(text):
            errs.append(f"{label}: {text[max(0, m.start() - 40):m.end() + 40]!r}")
    return report(path, errs, warns, d, listed)


def report(path, errs, warns, d, listed=0):
    lines = d.get("lines", []) if isinstance(d, dict) else []
    clocks = sum(len(x.get("clock", [])) for x in lines)
    conf = sum(1 for x in lines for c in x.get("clock", []) if c.get("confirmed"))
    print(f"{path}: {len(lines)} lines ({listed} listed), {clocks} clock dates ({conf} confirmed by a record), "
          f"{len(d.get('records', []))} records")
    for w in warns:
        print("note:", w)
    for e in errs[:60]:
        print("problem:", e)
    print("OK" if not errs else f"{len(errs)} problems")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
