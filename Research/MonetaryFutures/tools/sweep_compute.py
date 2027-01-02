#!/usr/bin/env python3
"""Recompute every derived number of a data sweep round from its saved records (REQ-039, Round 37).

Usage: python3 -I tools/sweep_compute.py <research_root> [--round 37]

Reads round<N>/records (the files exactly as the publishers served them) and writes
round<N>/sweep_computed.json, then prints a short table. Nothing here is fetched from the network,
so anyone can check a reading in vault/data/readings.csv against the saved file.

What it computes
  cot      CFTC disaggregated (commodities) and Traders in Financial Futures rows: net positions for
           managed money, producers, leveraged funds and asset managers on the newest report date, their
           value four reports earlier and at the end of September 2026, and where the newest net (as a
           share of open interest) ranks in the last 156 reports. Each row is checked: the long side and
           the short side (with spreads) must both add up to the printed open interest, and so must the
           reportable total plus the non-reportable positions.
  ust      Treasury futures face value: net contracts times face per contract (200,000 dollars for the
           2-year note, 100,000 for the others), summed over six contracts, per report date.
  mof      Japan MOF weekly securities flows (100 million yen): each net is checked against acquisition
           minus disposition, then summed for 2025, for 2026 to date and for the weeks from 27 September.
  eia930   EIA-930 daily US Lower 48 demand (megawatthours), summed by year, with the peak day.
  wpsr     EIA weekly stocks table: crude with SPR equals commercial crude plus SPR.
  fred     year-on-year change of the FRED series saved in the records.
  Second pass (2 January 2027, after the owner allowed seven more hosts):
  portwatch  IMF PortWatch daily chokepoint transits: every chokepoint has one row per day with no gap,
           and the December means (1 to 27 December 2026 and 2025) and the February 2026 mean match the
           readings (D37-082 to D37-091).
  cfets    CFETS USD/CNY central parity: the two half-year files join without a gap, and the 30 and
           31 December 2026 values and the change over 2026 match the readings (D37-092 to D37-094).
  h41      Fed H.4.1 release of 31 December 2026: repo with foreign official accounts (FIMA) is 0 for the
           week ended 30 December, the same as the FRED series used to score P5-42 (D-37-04).
  cbc      Taiwan central bank page file: the four quarterly net purchases match D37-035 to D37-038.
  Browse pass (2 January 2027, the owner's browser, records kept as notes of figures):
  jmic     JMIC annex: Bab el-Mandeb cargo vessels and tankers add up to 97 for 27 to 30 December, no Hormuz
           cargo transit, and the facilitated count against the baseline and PortWatch's 2025 average (D37-099 to D37-103).
  opec     OPEC Table 5 - 7: members and partners add up to the totals within rounding, the November rows
           match D37-105 to D37-111, and (a)-(b) in Tables 10 - 1 and 10 - 2 gives the demand for DoC crude (D37-112).
  aramco   Argaam's two tables: Arab Light to Asia -8.00 and -7.00 (D37-113, D37-114), every Asia grade down 1.00.
  mops     MOPS rows: each printed percent recomputed from the revenue columns (MOPS cuts percents to two
           decimals rather than rounding them), D37-115 to D37-122, and the TSMC row equals D37-064.
  cifer    Register counts add up (744 = 702 + 41 + 1) and match D37-123 to D37-126. When the private row list
           is on this machine, its checksum and counts are checked too.
"""
import csv, io, json, re, sys
from collections import defaultdict
from pathlib import Path

root = Path(sys.argv[1])
N = sys.argv[sys.argv.index("--round") + 1] if "--round" in sys.argv else "37"
R = root / f"round{N}" / "records"
out = {"round": int(N), "checks": []}
I = lambda r, k: int(float(r.get(k, 0) or 0))


def check(name, ok, detail):
    out["checks"].append({"check": name, "ok": bool(ok), "detail": detail})


# ---------- COT
def cot(fname, longs, shorts, spreads, groups):
    rows = json.loads((R / fname).read_text())
    by = defaultdict(dict)
    for r in rows:
        by[r["cftc_contract_market_code"]][r["report_date_as_yyyy_mm_dd"][:10]] = r
    res = {}
    bad = []
    for code, d in sorted(by.items()):
        dates = sorted(d)
        for dt in dates:  # check every row, not only the newest
            r = d[dt]
            oi = I(r, "open_interest_all")
            L = sum(I(r, k) for k in longs) + sum(I(r, k) for k in spreads)
            S = sum(I(r, k) for k in shorts) + sum(I(r, k) for k in spreads)
            T = I(r, "tot_rept_positions_long_all") + I(r, "nonrept_positions_long_all")
            if not (oi == L == S == T):
                bad.append(f"{code} {dt}")
        last = dates[-1]
        r = d[last]
        oi = I(r, "open_interest_all")
        prev4 = dates[-5] if len(dates) >= 5 else dates[0]
        q3 = max([x for x in dates if x <= "2026-09-30"] or [dates[0]])
        e = {"name": r["market_and_exchange_names"], "date": last, "open_interest": oi, "reports": len(dates)}
        for lab, lk, sk in groups:
            net = lambda x: I(d[x], lk) - I(d[x], sk)
            hist = [net(x) / max(I(d[x], "open_interest_all"), 1) for x in dates[-156:]]
            e[lab] = {"net": net(last), "net_pct_oi": round(100 * net(last) / oi, 1), "net_4_reports_ago": net(prev4), "date_4_reports_ago": prev4,
                      "net_end_sep_2026": net(q3), "date_end_sep_2026": q3,
                      "rank_pct_156": round(100 * sum(1 for v in hist if v <= net(last) / oi) / len(hist)),
                      "min_156": min(net(x) for x in dates[-156:]), "max_156": max(net(x) for x in dates[-156:])}
        res[code] = e
    check(f"cot sums {fname}", not bad, f"{sum(len(v) for v in by.values())} rows, open interest matches long, short and reportable totals" + (f", mismatches: {bad[:5]}" if bad else ""))
    return res


out["cot_disaggregated"] = cot("cftc_disagg_2024_2026.json",
    ["prod_merc_positions_long", "swap_positions_long_all", "m_money_positions_long_all", "other_rept_positions_long", "nonrept_positions_long_all"],
    ["prod_merc_positions_short", "swap__positions_short_all", "m_money_positions_short_all", "other_rept_positions_short", "nonrept_positions_short_all"],
    ["swap__positions_spread_all", "m_money_positions_spread", "other_rept_positions_spread"],
    [("managed_money", "m_money_positions_long_all", "m_money_positions_short_all"), ("producers", "prod_merc_positions_long", "prod_merc_positions_short"),
     ("swap_dealers", "swap_positions_long_all", "swap__positions_short_all")])
out["cot_tff"] = cot("cftc_tff_2024_2026.json",
    ["dealer_positions_long_all", "asset_mgr_positions_long", "lev_money_positions_long", "other_rept_positions_long", "nonrept_positions_long_all"],
    ["dealer_positions_short_all", "asset_mgr_positions_short", "lev_money_positions_short", "other_rept_positions_short", "nonrept_positions_short_all"],
    ["dealer_positions_spread_all", "asset_mgr_positions_spread", "lev_money_positions_spread", "other_rept_positions_spread"],
    [("leveraged_funds", "lev_money_positions_long", "lev_money_positions_short"), ("asset_managers", "asset_mgr_positions_long", "asset_mgr_positions_short"),
     ("dealers", "dealer_positions_long_all", "dealer_positions_short_all")])

# ---------- Treasury futures face value
FACE = {"042601": 200000, "044601": 100000, "043602": 100000, "043607": 100000, "020601": 100000, "020604": 100000}
tot = defaultdict(lambda: [0, 0, 0])
for r in json.loads((R / "cftc_tff_2024_2026.json").read_text()):
    c = r["cftc_contract_market_code"]
    if c in FACE:
        d = r["report_date_as_yyyy_mm_dd"][:10]
        tot[d][0] += (I(r, "lev_money_positions_long") - I(r, "lev_money_positions_short")) * FACE[c]
        tot[d][1] += (I(r, "asset_mgr_positions_long") - I(r, "asset_mgr_positions_short")) * FACE[c]
        tot[d][2] += 1
ds = sorted(tot)
lev = [tot[d][0] for d in ds]
out["ust_face"] = {"contracts": sorted(FACE), "latest": ds[-1],
                   "by_date": {d: {"leveraged_funds_net_bn": round(tot[d][0] / 1e9, 1), "asset_managers_net_bn": round(tot[d][1] / 1e9, 1), "contracts": tot[d][2]}
                               for d in ds[-8:] + ["2026-09-29", "2026-06-30", "2025-12-30", "2024-12-31"] if d in tot},
                   "most_short_3y": {"date": ds[lev.index(min(lev))], "bn": round(min(lev) / 1e9, 1)},
                   "least_short_3y": {"date": ds[lev.index(max(lev))], "bn": round(max(lev) / 1e9, 1)},
                   "reports": len(ds), "reports_as_short_or_shorter_than_latest": sum(1 for v in lev if v <= tot[ds[-1]][0])}
check("ust face six contracts", all(tot[d][2] == 6 for d in ds), f"all {len(ds)} report dates have all six Treasury contracts, so the most-short figure compares like with like")
report_dates = sorted({r["report_date_as_yyyy_mm_dd"][:10] for r in json.loads((R / "cftc_tff_2024_2026.json").read_text())})
out["cot_report_dates_dec_2026"] = [d for d in report_dates if d >= "2026-12-01"]

# ---------- Japan MOF weekly flows
t = (R / "mof_week.csv").read_bytes().decode("cp932")
H = ["period", "res_eq_acq", "res_eq_disp", "res_eq_net", "res_ltd_acq", "res_ltd_disp", "res_ltd_net", "res_sub_net", "res_std_acq", "res_std_disp", "res_std_net", "res_tot_net",
     "nr_eq_acq", "nr_eq_disp", "nr_eq_net", "nr_ltd_acq", "nr_ltd_disp", "nr_ltd_net", "nr_sub_net", "nr_std_acq", "nr_std_disp", "nr_std_net", "nr_tot_net"]
num = lambda s: int(s.replace(",", "").strip()) if s.strip() not in ("", "-") else None
data = [dict(zip(H, [r[0]] + [num(x) for x in r[1:23]])) for r in csv.reader(io.StringIO(t)) if r and re.match(r"\d{4}．", r[0])]
start = lambda d: tuple(int(x) for x in re.match(r"(\d{4})．\s*(\d+)．\s*(\d+)", d["period"]).groups())
bad = [d["period"] for d in data[-60:] for p in ("res_eq", "res_ltd", "res_std", "nr_eq", "nr_ltd", "nr_std")
       if d[p + "_acq"] is not None and abs(d[p + "_acq"] - d[p + "_disp"] - d[p + "_net"]) > 1]
check("mof net equals acquisition minus disposition", not bad, f"last 60 weeks, six flows each, mismatches {len(bad)}")
S = lambda k, f: sum(d[k] or 0 for d in data if f(start(d)))
out["mof_weekly"] = {"unit": "100 million yen", "latest_week": data[-1]["period"], "latest": {k: data[-1][k] for k in ("res_ltd_net", "res_eq_net", "nr_eq_net", "nr_ltd_net", "nr_std_net")},
                     "sums": {k: {"2025": S(k, lambda s: s[0] == 2025), "2026_to_date": S(k, lambda s: s[0] == 2026), "weeks_from_2026-09-27": S(k, lambda s: s >= (2026, 9, 27)),
                                  "same_weeks_2025": S(k, lambda s: (2025, 9, 28) <= s <= (2025, 12, 21))} for k in ("res_ltd_net", "res_eq_net", "nr_eq_net", "nr_ltd_net", "nr_std_net")},
                     "weeks_2026": sum(1 for d in data if start(d)[0] == 2026)}

# ---------- EIA-930 daily demand
x = json.loads((R / "eia930_us48_daily_demand.json").read_text())[0]["data"][0]["VALUES"]
dates, vals = x["DATES"], [float(v) if v not in (None, "") else None for v in x["DATA"]]
imp = x.get("DATA_IMPUTED") or []
yr = lambda y: [v for dt, v in zip(dates, vals) if dt.startswith(y) and v is not None]
out["eia930"] = {"unit": "TWh", "years": {y: round(sum(yr(y)) / 1e6, 1) for y in ("2024", "2025", "2026")}, "days": {y: len(yr(y)) for y in ("2024", "2025", "2026")},
                 "change_2026_vs_2025_pct": round(100 * (sum(yr("2026")) / sum(yr("2025")) - 1), 1),
                 "peak_2026": max((v, dt) for dt, v in zip(dates, vals) if v is not None and dt.startswith("2026")),
                 "peak_2025": max((v, dt) for dt, v in zip(dates, vals) if v is not None and dt.startswith("2025")),
                 "imputed_values_2026": sum(1 for dt, v in zip(dates, imp) if dt.startswith("2026") and v not in (None, "", 0, "0", 0.0))}

# ---------- EIA weekly stocks
h = (R / "eia_wpsr_stocks_2026-12-30.htm").read_text(encoding="utf-8", errors="replace")
cols = re.findall(r'<th class="Series5"[^>]*>([^<]+)</th>', h)
rows = {}
for m in re.finditer(r'<td class="DataStub1">(.*?)</td>.*?</table>\s*</td>(.*?)</tr>', h, re.S):
    vals = [v.strip().replace(",", "") for v in re.findall(r'<td[^>]*class="(?:DataB|Current2)"[^>]*>([^<]*)</td>', m.group(2))]
    rows[re.sub(r"<[^>]+>", "", m.group(1)).strip()] = [int(v) if v.isdigit() else None for v in vals]
c, s, a = rows["Commercial Crude Oil (Excl. Lease Stock)"], rows["SPR"], rows["Crude Oil (Including SPR)"]
check("wpsr crude incl SPR = commercial + SPR", all(c[i] + s[i] == a[i] for i in range(len(a))), f"{len(a)} weeks ending {cols[0]} to {cols[-1]}")
out["wpsr"] = {"unit": "thousand barrels", "weeks": cols, "commercial_crude": c, "spr": s, "distillate": rows["Distillate Fuel Oil"], "gasoline": rows["Total Motor Gasoline"]}

# ---------- second pass (2 January 2027): compare with the readings table
import datetime as _dt
import html as _html
RD = {r["id"]: r for r in csv.DictReader((root / "vault/data/readings.csv").open(encoding="utf-8"))}
plain = lambda p: re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", "", p.read_text(encoding="utf-8", errors="replace"), flags=re.S))))

# ---------- IMF PortWatch chokepoints
pwf = R / "pw_chokepoints_daily_2025-01-01_2026-12-27.json"
if pwf.exists():
    feats = [f["attributes"] for f in json.loads(pwf.read_text())["features"]]
    byp = defaultdict(dict)
    for a in feats:
        byp[a["portid"]][a["date"]] = a
    gaps = [p for p, d in byp.items() if len(d) != (_dt.date.fromisoformat(max(d)) - _dt.date.fromisoformat(min(d))).days + 1]
    check("portwatch one row per day, no gap", not gaps and len(feats) == sum(len(d) for d in byp.values()),
          f"{len(byp)} chokepoints, {len(feats)} rows, {min(min(d) for d in byp.values())} to {max(max(d) for d in byp.values())}")
    def pmean(p, a, b, k="n_total"):
        xs = [v[k] for dt, v in byp[p].items() if a <= dt <= b]
        return round(sum(xs) / len(xs), 1)
    DEC, DEC25, FEB = ("2026-12-01", "2026-12-27"), ("2025-12-01", "2025-12-27"), ("2026-02-01", "2026-02-28")
    want = {"D37-082": ("chokepoint6", DEC, "n_total"), "D37-083": ("chokepoint6", DEC, "n_tanker"), "D37-084": ("chokepoint6", FEB, "n_total"),
            "D37-085": ("chokepoint4", DEC, "n_total"), "D37-086": ("chokepoint1", DEC, "n_total"), "D37-087": ("chokepoint7", DEC, "n_total"),
            "D37-088": ("chokepoint5", DEC, "n_total"), "D37-089": ("chokepoint11", DEC, "n_total"), "D37-090": ("chokepoint17", DEC, "n_total"),
            "D37-091": ("chokepoint2", DEC, "n_total")}
    bad = [i for i, (p, (a, b), k) in want.items() if i not in RD or round(float(RD[i]["value"]), 1) != pmean(p, a, b, k)]
    # each December row's note gives the same days of 2025, so check that figure too
    bad += [i + " note" for i, (p, _, k) in want.items() if k == "n_total" and i != "D37-084" and i in RD
            and f"1 to 27 December 2025: {pmean(p, *DEC25)} a day" not in RD[i]["note"]]
    check("portwatch means match readings", not bad, f"{len(want)} readings and their 2025 comparisons, mismatches: {', '.join(bad) or 'none'}")
    out["portwatch"] = {p: {"name": next(iter(d.values()))["portname"], "dec2026": pmean(p, *DEC), "dec2025": pmean(p, *DEC25), "feb2026": pmean(p, *FEB),
                            "dec2026_tankers": pmean(p, *DEC, "n_tanker"), "dec2025_tankers": pmean(p, *DEC25, "n_tanker")} for p, d in sorted(byp.items())}

# ---------- CFETS USD/CNY central parity
c1, c2 = R / "cfets_ccpr_usdcny_2025-12-24_2026-06-30.json", R / "cfets_ccpr_usdcny_2026-07-01_2026-12-31.json"
if c1.exists() and c2.exists():
    fx, tot, spans = {}, 0, []
    for f in (c1, c2):
        d = json.loads(f.read_text())
        tot += int(d["data"]["total"])
        spans.append((d["data"]["startDate"], d["data"]["endDate"]))
        for x in d["records"]:
            fx[x["date"]] = float(x["values"][0])
    seam = _dt.date.fromisoformat(spans[1][0]) - _dt.date.fromisoformat(spans[0][1]) == _dt.timedelta(days=1)
    check("cfets half-year files join without a gap", seam and len(fx) == tot, f"{spans[0][0]} to {spans[0][1]} and {spans[1][0]} to {spans[1][1]}, {len(fx)} fixing days")
    end25 = max(k for k in fx if k <= "2025-12-31")
    chg = round(100 * (fx["2026-12-31"] / fx[end25] - 1), 2)
    ok = all(i in RD for i in ("D37-079", "D37-092", "D37-093", "D37-094")) and fx["2026-12-30"] == float(RD["D37-092"]["value"]) == float(RD["D37-079"]["value"]) \
        and fx["2026-12-31"] == float(RD["D37-093"]["value"]) and chg == float(RD["D37-094"]["value"])
    check("cfets fixings match readings (and the second-hand D37-079)", ok, f"30 Dec {fx['2026-12-30']}, 31 Dec {fx['2026-12-31']}, {end25} {fx[end25]}, change {chg}%")
    y26 = {k: v for k, v in fx.items() if k >= "2026-01-01"}
    out["cfets"] = {"days_2026": len(y26), "end_2025": [end25, fx[end25]], "end_2026": fx["2026-12-31"], "change_pct": chg,
                    "strongest_2026": min(y26.items(), key=lambda t: t[1]), "weakest_2026": max(y26.items(), key=lambda t: t[1])}

# ---------- Fed H.4.1 release of 31 December 2026
h41 = R / "fed_h41_2026-12-31.htm"
if h41.exists():
    t = plain(h41)
    seg = t[t.find("Repurchase agreements"):]
    m = re.match(r"Repurchase agreements \d+ .*? Foreign official ([\d,]+) (?:[+-] )?([\d,]+) (?:[+-] )?([\d,]+) ([\d,]+) Others", seg)
    sw = re.search(r"Central bank liquidity swaps \d+ ([\d,]+) ", t)
    wk = re.search(r"Week ended ([A-Z][a-z]{2} \d+, \d{4})", t)
    fr = {a: b for a, b in csv.reader((R / "fred_H41RESPPALGTRFXAWNWW.csv").open()) if a[:2] == "20" and b not in ("", ".")}
    ok = bool(m and wk) and m.group(1) == "0" and m.group(4) == "0" and float(fr.get("2026-12-30", "nan")) == 0
    check("h41 FIMA repo 0 for the week ended 30 December, as in FRED", ok,
          f"week ended {wk.group(1) if wk else '?'}: week average {m.group(1) if m else '?'}, Wednesday {m.group(4) if m else '?'} (millions), FRED 2026-12-30 {fr.get('2026-12-30')}")
    out["h41"] = {"week_ended": wk.group(1) if wk else None, "fima_repo_week_avg_mn": m.group(1) if m else None,
                  "fima_repo_wednesday_mn": m.group(4) if m else None, "swap_lines_week_avg_mn": sw.group(1) if sw else None}

# ---------- Taiwan central bank page file
cbc = R / "cbc_taiwan_fx_net_lp-6305-1.html"
if cbc.exists():
    got = {f"{y} Q{q}": float(s + v) for y, q, s, v in re.findall(r"(\d{4})年 第(\d)季 ([+-]) ?([\d.]+)", plain(cbc))}
    rows_ = {"D37-035": "2026 Q2", "D37-036": "2026 Q1", "D37-037": "2025 Q4", "D37-038": "2025 Q3"}
    bad = [i for i, q in rows_.items() if i not in RD or got.get(q) != float(RD[i]["value"])]
    check("cbc page file matches the reader's quarterly figures", not bad and len(got) == 4, f"{got}, mismatches: {', '.join(bad) or 'none'}")
    out["cbc"] = got

# ---------- browse pass (2 January 2027, the owner's browser): records kept as notes of figures
def md_tables(p):
    out, cur = [], None
    for l in p.read_text(encoding="utf-8").splitlines():
        if l.startswith("|"):
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if cur is None:
                cur = [cells, []]
            elif not set("".join(cells)) <= set("-: "):
                cur[1].append(cells)
        elif cur is not None:
            out.append(cur)
            cur = None
    if cur is not None:
        out.append(cur)
    return out
num = lambda s: float(s.replace(",", "").replace("+ ", "+").replace("- ", "-"))
rv = lambda i: RD[i]["value"] if i in RD else None

jm = R / "jmic_update127_2026-12-31_browser.md"
if jm.exists():
    ann = {r[0]: [int(x) for x in r[1:]] for h, rows in md_tables(jm) if h[0] == "December 2026" for r in rows}
    bam = sum(ann["Cargo vessels, Bab el-Mandeb total"][3:]) + sum(ann["Tankers (all types), Bab el-Mandeb total"][3:])
    bam_early = (sum(ann["Cargo vessels, Bab el-Mandeb total"][:3]) + sum(ann["Tankers (all types), Bab el-Mandeb total"][:3])) / 3
    soh_cargo = ann["Cargo vessels, Strait of Hormuz total"]
    fac = round(100 * (157 / 4 / 138 - 1), 1)
    ok = bam == int(rv("D37-103")) and round(bam / 4) == 24 and round(bam_early) == 24 and set(soh_cargo) == {0} and rv("D37-101") == "0" \
        and ann["Tankers (all types), Strait of Hormuz total"] == [1, 0, 0, 0, 0, 0, 0] and float(rv("D37-100")) == fac
    msg = f"Bab el-Mandeb 27 to 30 Dec {bam} ({bam / 4} a day), 24 to 26 Dec {bam_early:.1f} a day, Hormuz cargo {soh_cargo}, facilitated against baseline {fac}%"
    if pwf.exists():
        pw25 = pmean("chokepoint6", "2025-01-01", "2025-12-31")
        pwfall = round(100 * (pmean("chokepoint6", *DEC) / pw25 - 1), 1)
        ok = ok and f"{pw25} a day" in RD["D37-099"]["note"] and f"fell {abs(pwfall)}%" in RD["D37-100"]["note"] \
            and f"about {round(-100 * (bam / 4 / 61 - 1) / 10) * 10}% below" in RD["D37-103"]["note"]
        msg += f", PortWatch 2025 Hormuz {pw25} a day and its fall {pwfall}%"
    check("jmic annex and traffic figures match readings", ok, msg)
    out["jmic"] = {"annex": ann, "bam_27_30": bam, "facilitated_vs_baseline_pct": fac}

op = R / "opec_momr_2026-12_browser.md"
if op.exists():
    tabs = md_tables(op)
    t57 = next(rows for h, rows in tabs if h[0] == "Secondary sources")
    T = {r[0]: [int(x.replace(",", "")) for x in r[1:]] for r in t57}
    mem = ["Algeria", "Congo", "Equatorial Guinea", "Gabon", "IR Iran", "Iraq", "Kuwait", "Libya", "Nigeria", "Saudi Arabia", "UAE", "Venezuela"]
    par = ["Azerbaijan", "Bahrain", "Brunei", "Kazakhstan", "Malaysia", "Mexico", "Oman", "Russia", "Sudan", "South Sudan"]
    rnd = all(abs(sum(T[m][j] for m in mem) - T["Total OPEC"][j]) <= 2 and abs(sum(T[m][j] for m in par) - T["Total Non-OPEC DoC"][j]) <= 2
              and abs(T["Total OPEC"][j] + T["Total Non-OPEC DoC"][j] - T["Total DoC"][j]) <= 2 for j in range(9))
    want = {"D37-105": "Total OPEC", "D37-106": "Saudi Arabia", "D37-107": "IR Iran", "D37-108": "Iraq", "D37-109": "Kuwait", "D37-110": "UAE", "D37-111": "Total DoC"}
    bad = [i for i, k in want.items() if i not in RD or float(RD[i]["value"]) != T[k][7] / 1000
           or f"{'up' if T[k][8] >= 0 else 'down'} {abs(T[k][8]) / 1000:.3f} on October" not in RD[i]["unit"]]
    for i, k in (("D37-107", "IR Iran"), ("D37-108", "Iraq"), ("D37-109", "Kuwait"), ("D37-110", "UAE")):
        pct = round(100 * (T[k][7] / T[k][1] - 1), 1)
        if i in RD and f"{abs(pct)}% {'higher' if pct > 0 else 'lower'}" not in RD[i]["note"]:
            bad.append(i + " note")
    bal = [(h, rows) for h, rows in tabs if h[0] == "Row"]
    diffs_ok = all(abs(float(a) - float(b) - float(d)) <= 0.11 for h, rows in bal
                   for a, b, d in zip(rows[0][1:], rows[1][1:], rows[2][1:]))
    y27 = float(bal[1][1][2][6])
    ok = rnd and not bad and diffs_ok and y27 == float(rv("D37-112")) and f"{round(y27 - T['Total DoC'][7] / 1000, 2)} above" in RD["D37-112"]["note"]
    check("opec tables add up and match readings", ok,
          f"members and partners add to the totals within 2 thousand b/d in all 9 columns: {rnd}. (a)-(b) within 0.1 in both balance tables: {diffs_ok}. 2027 demand for DoC crude {y27}. Mismatches: {', '.join(bad) or 'none'}")
    out["opec"] = {"nov26_tbd": {k: v[7] for k, v in T.items()}, "demand_doc_crude_2027_mbd": y27}

ar = R / "aramco_osp_argaam_2026-12_2027-01_browser.md"
if ar.exists():
    tabs = md_tables(ar)
    jan = {r[0]: r[1:] for h, rows in tabs if h[0] == "Region" for r in rows}
    dec = {r[0]: r[1:] for h, rows in tabs if h[0] == "Market" for r in rows}
    decs = dec["Asia"]  # the December heads are printed in the other order, so compare the columns by position (see the record)
    steps = [round(num(j) - num(d), 2) for j, d in zip(jan["Asia"], decs)]
    same = [round(num(jan[a][2]) - num(dec[b][2]), 2) for a, b in (("Northwest Europe", "Northwest Europe"), ("Europe (Mediterranean)", "Mediterranean"), ("North America", "North America"))]
    ok = num(jan["Asia"][2]) == float(rv("D37-113")) == float(rv("D37-056")) and num(dec["Asia"][2]) == float(rv("D37-114")) and set(steps) == {-1.0} and same == [-1.0, -1.0, 0.0]
    check("aramco tables match readings, every Asia grade down 1.00", ok, f"Asia changes {steps}, Arab Light Europe, Mediterranean and North America changes {same}")
    out["aramco"] = {"asia_jan2027": jan["Asia"], "asia_dec2026": decs, "asia_change": steps}

mp = R / "mops_t21sc03_115_11_browser.md"
if mp.exists():
    rows = next(rows for h, rows in md_tables(mp) if h[0] == "公司代號")
    bad, S = [], {}
    for r in rows:
        cur, last, ly, mom, yoy, ytd, ytd0, ych = [num(x) for x in r[2:10]]
        S[r[0]] = (cur, ly)
        cut = lambda x: int(100 * 100 * (x - 1)) / 100  # MOPS cuts percents to two decimals (toward zero), it does not round them
        if cut(cur / last) != mom or cut(cur / ly) != yoy or cut(ytd / ytd0) != ych:
            bad.append(r[0] + " percent")
    ids = {"2317": "D37-115", "2382": "D37-116", "3231": "D37-117", "6669": "D37-118", "2454": "D37-119", "3711": "D37-120", "2330": "D37-121"}
    bad += [i for c, i in ids.items() if i not in RD or round(S[c][0] / 1e6, 2) != float(RD[i]["value"])]
    six = ["2317", "2382", "3231", "6669", "2454", "3711"]
    s26, s25 = sum(S[c][0] for c in six), sum(S[c][1] for c in six)
    ok = not bad and round(s26 / 1e6, 2) == float(rv("D37-122")) and f"up {round(100 * (s26 / s25 - 1), 1)}% on a year" in RD["D37-122"]["unit"] \
        and round(S["2330"][0] / 1e6, 2) == float(rv("D37-064"))
    check("mops rows: percents recomputed, readings and TSMC's release match", ok,
          f"{len(rows)} rows, six-firm total {s26 / 1e6:.2f} billion against {s25 / 1e6:.2f}, mismatches: {', '.join(bad) or 'none'}")
    out["mops"] = {"six_firms_nov2026_bn": round(s26 / 1e6, 2), "six_firms_nov2025_bn": round(s25 / 1e6, 2)}

cf_ = R / "cifer_us_beef_2027-01-02_browser.md"
if cf_.exists():
    tabs = md_tables(cf_)
    st = {r[0]: r for h, rows in tabs if h[0] == "State" and h[1] == "Rows" for r in rows}
    ey = next(rows for h, rows in tabs if h[0] == "2027")[0]
    ry = next(rows for h, rows in tabs if h[0] == "2019")[0]
    sp = {r[0]: [int(x) for x in r[1:]] for h, rows in tabs if h[0] == "State" and h[1] == "about 5 years" for r in rows}
    n = {k: int(v[1]) for k, v in st.items()}
    ok = n["有效 (valid)"] + n["暂停进口 (import suspended)"] + n["注销 (cancelled)"] == n["All"] == 744 \
        and sum(map(int, ey[:-1])) == int(ey[-1]) == n["有效 (valid)"] and sum(map(int, ry[:-1])) == int(ry[-1]) == n["有效 (valid)"] \
        and sum(sp["valid"]) == n["有效 (valid)"] and sum(sp["import suspended"]) == n["暂停进口 (import suspended)"] \
        and int(rv("D37-123")) == n["有效 (valid)"] and int(rv("D37-124")) == n["暂停进口 (import suspended)"] \
        and rv("D37-125") == st["有效 (valid)"][2] and f"{sp['valid'][3] + sp['import suspended'][3]} registrations now run about ten years" in RD["D37-126"]["note"]
    msg = f"{n}, expiry years {ey}, registration years {ry}"
    priv = Path("/mnt/project-files/desk/records-private/round37-browse-pass/cifer_us_beef_2027-01-02_rows.csv")
    if priv.exists():
        import hashlib as _h
        pr = list(csv.DictReader(priv.open()))
        body = "".join(f"{x['row']},{x['reg_date']},{x['exp_date']},{x['state']}\n" for x in pr)
        v = [x for x in pr if x["state"] == "R"]
        ok = ok and _h.sha256(body.encode()).hexdigest() == "e6c754645f107368796ca7bbf7ab2715f3d61d91d7e6f1f7f1e1cc88ecbe9dc0" \
            and len(v) == n["有效 (valid)"] and sum(1 for x in pr if x["reg_date"] == "20260515") == int(rv("D37-126")) \
            and min(x["exp_date"] for x in v) == rv("D37-125").replace("-", "")
        msg += ", private row list checked (same checksum)"
    check("cifer counts add up and match readings", ok, msg)
    out["cifer"] = {"counts": n, "valid_expiry_years": ey}

# ---------- FRED year on year
fred = {}
for f in sorted(R.glob("fred_*.csv")):
    r = {a: b for a, b in csv.reader(f.open()) if a[:2] in ("19", "20") and b not in ("", ".")}
    last = max(r)
    ly = str(int(last[:4]) - 1) + last[4:]
    fred[f.stem[5:]] = {"date": last, "value": float(r[last]), "year_before": float(r[ly]) if ly in r else None,
                        "change_pct": round(100 * (float(r[last]) / float(r[ly]) - 1), 1) if ly in r else None}
out["fred"] = fred

(root / f"round{N}" / "sweep_computed.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"round{N}/sweep_computed.json written")
for ch in out["checks"]:
    print(("ok   " if ch["ok"] else "FAIL ") + ch["check"] + ": " + ch["detail"])
u = out["ust_face"]
print(f"Treasury futures, {u['latest']}: leveraged funds net {u['by_date'][u['latest']]['leveraged_funds_net_bn']} bn, asset managers {u['by_date'][u['latest']]['asset_managers_net_bn']} bn")
print("EIA-930:", out["eia930"]["years"], out["eia930"]["change_2026_vs_2025_pct"], "%")
print("MOF Q4 weeks:", {k: v["weeks_from_2026-09-27"] for k, v in out["mof_weekly"]["sums"].items()})
print("FRED:", {k: (v["date"], v["value"], v["change_pct"]) for k, v in fred.items()})
sys.exit(0 if all(ch["ok"] for ch in out["checks"]) else 1)
