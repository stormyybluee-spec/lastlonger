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
