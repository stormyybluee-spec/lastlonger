#!/usr/bin/env python3
"""The gauge board of the Fault Line seat (plan version 7.0, Phase 5, REQ-031).

Usage, from the MonetaryFutures folder:
  python3 -I tools/fault_scan.py . fetch --raw DIR
      Download the current series the board reads (FRED graph files, no key needed), one at a
      time, into DIR, with a record of each fetch (address, time, HTTP code, size, SHA-256) in
      DIR/records.jsonl. A busy answer (429 or 503) stops the run, so the next try asks for less.
  python3 -I tools/fault_scan.py . board --base DIR1 --raw DIR2 [--date YYYY-MM-DD]
      DIR1 holds the long files of the Phase 4 batch 1 test (engine/methods/records/INDEX.json
      gives each address and hash). DIR2 holds the files from fetch. Runs the self-checks, then
      writes engine/faultlines/BOARD_<date>.json and BOARD_<date>.md.
  python3 -I tools/fault_scan.py . check --base DIR1
      The self-checks only: the board's code must give back the forecasts that the time machine
      test logged for its last dates (engine/methods/forecasts/A3.csv, B1.csv to B4.csv, C1.csv
      and D2.csv to D4.csv).
  python3 -I tools/fault_scan.py . page engine/faultlines/FL_<date>.json
      Writes the readable page of a seat file (a pressure scan or a full run) next to it, as
      SCAN_<date>.md. Check the file first with tools/check_faultlines.py.

The board keeps its gauges in kinds that are never averaged together (engine/CASE_2008.md,
sections 4 and 7): slow (the system is fragile, no date), fast (a break may be near), condition
(a background state with no timing), consensus (what forecasters expect) and ranges (honest
ranges for growth). Methods in use (engine/scorecards/METHODS.md) may feed the Desk's odds.
Methods on trial and the case file's thresholds are context only and are labelled so. No gauge
moves a Desk number by itself: a number moves only in a round, under the Desk's rules.
Information, not instruction.
"""
import datetime as dt
import hashlib
import json
import math
import pathlib
import subprocess
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import method_trial as mt  # noqa: E402
from method_trial import np, pd  # noqa: E402

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else ".").resolve()
CMD = sys.argv[2] if len(sys.argv) > 2 else "check"
ARGS = sys.argv[3:]
OUT = ROOT / "engine" / "faultlines"
FC = ROOT / "engine" / "methods" / "forecasts"
INDEX1 = ROOT / "engine" / "methods" / "records" / "INDEX.json"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id="
DISCLAIMER = "Information, not instruction."

SERIES = {
    "NFCI": "Chicago Fed National Financial Conditions Index (weekly)",
    "DGS10": "10-year Treasury yield, constant maturity (daily)",
    "DTB3": "3-month Treasury bill, secondary market (daily)",
    "DGS3MO": "3-month Treasury yield, constant maturity (daily)",
    "VIXCLS": "Cboe VIX (daily)",
    "CSUSHPINSA": "S&P Cotality US national home price index (monthly)",
    "CUSR0000SEHA": "Consumer price index, rent of primary residence (monthly)",
    "DRSFRMACBS": "Delinquency rate on single-family mortgages, all commercial banks (quarterly)",
    "DRCCLACBS": "Delinquency rate on credit card loans, all commercial banks (quarterly)",
    "DRCRELEXFACBS": "Delinquency rate on commercial real estate loans, excluding farmland, all commercial banks (quarterly)",
    "DRTSCLCC": "Net share of banks tightening standards on credit card loans (quarterly survey)",
    "STDSAUTO": "Net share of banks tightening standards on auto loans (quarterly survey)",
    "STDSOTHCONS": "Net share of banks tightening standards on other consumer loans (quarterly survey)",
    "CMDEBT": "Households and nonprofits, debt securities and loans, Financial Accounts Z.1 (quarterly)",
    "GDP": "Nominal GDP, annual rate (quarterly)",
    "GDPC1": "Real GDP, annual rate (quarterly)",
    "BAA10Y": "Moody's Baa corporate bond yield minus the 10-year Treasury (daily)",
    "BAMLH0A0HYM2": "ICE BofA US high yield index, option-adjusted spread (daily)",
    "SOFR": "Secured overnight financing rate (daily)",
    "IORB": "Interest on reserve balances (daily)",
    "RRPONTSYD": "Overnight reverse repurchase agreements at the New York Fed (daily)",
    "WRESBAL": "Reserve balances with Federal Reserve Banks (weekly)",
}


def arg(name, default=None):
    return ARGS[ARGS.index(name) + 1] if name in ARGS else default


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def utc_now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def r4(x):
    if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))):
        return None
    return round(float(x), 4)


# ----------------------------------------------------------------------------------------------
# Fetch

def cmd_fetch():
    raw = pathlib.Path(arg("--raw", ""))
    if not str(raw):
        sys.exit("give --raw DIR")
    raw.mkdir(parents=True, exist_ok=True)
    rec_path = raw / "records.jsonl"
    with rec_path.open("a", encoding="utf-8") as fh:
        for sid, what in SERIES.items():
            out = raw / f"fred_{sid}.csv"
            url = FRED + sid
            t0 = utc_now()
            p = subprocess.run(["curl", "-sS", "-L", "-m", "90", "-o", str(out), "-w",
                                "%{http_code} %{size_download} %{content_type}", url],
                               capture_output=True, text=True)
            parts = (p.stdout.strip().split(" ", 2) + ["0", "0", ""])[:3]
            code = int(parts[0]) if parts[0].isdigit() else 0
            rec = {"name": out.name, "url": url, "fetched": t0, "http": code, "type": parts[2],
                   "bytes": int(float(parts[1] or 0)), "sha256": sha(out) if out.exists() else None,
                   "what": what}
            if p.stderr.strip():
                rec["error"] = p.stderr.strip()[:300]
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print(f"{sid}: http {code}, {rec['bytes']} bytes")
            if code in (429, 503):
                print("busy answer: the run stops here, so the next try asks for less")
                break
            if code in (403, 405, 407):
                print("refused: not retried (PLAN 8.7)")
                break
            time.sleep(1.0)


# ----------------------------------------------------------------------------------------------
# Readers

def fred(raw, sid):
    d = pd.read_csv(raw / f"fred_{sid}.csv")
    d.columns = ["date", "v"]
    d["date"] = pd.to_datetime(d["date"])
    d["v"] = pd.to_numeric(d["v"], errors="coerce")
    return d.dropna().set_index("date")["v"].sort_index()


def month_index(ts):
    return ts.year * 12 + ts.month - 1


def mlabel(t):
    return f"{t // 12}-{t % 12 + 1:02d}"


def gsw_frame(base):
    """The zero-coupon curve file (Gurkaynak, Sack and Wright). Its only missing code is -999.99."""
    g = pd.read_csv(base / mt.FILES["gsw"], skiprows=9)
    g["Date"] = pd.to_datetime(g["Date"])
    for c in ("BETA0", "BETA1", "BETA2", "BETA3", "TAU1", "TAU2"):
        g[c] = pd.to_numeric(g[c], errors="coerce")
        g.loc[g[c].round(2) == -999.99, c] = np.nan
    return g


def zero_yield(g, m):
    """The Svensson zero-coupon yield at maturity m years, from the file's parameters."""
    f1 = (1 - np.exp(-m / g["TAU1"])) / (m / g["TAU1"])
    v = g["BETA0"] + g["BETA1"] * f1 + g["BETA2"] * (f1 - np.exp(-m / g["TAU1"]))
    f2 = (1 - np.exp(-m / g["TAU2"])) / (m / g["TAU2"])
    return v + (g["BETA3"] * (f2 - np.exp(-m / g["TAU2"]))).fillna(0)


def b_frame(base, fresh=None):
    """The monthly frame of the US recession tests, built as in method_trial.family_b. With fresh,
    the NFCI comes from the fresh download (one vintage for all months, because the index is
    re-estimated each week), and months after the last H.15 month take their spread from the
    daily yields (DGS10 minus DTB3, averaged over the days of the month)."""
    import zipfile
    import re
    z = zipfile.ZipFile(base / mt.FILES["h15"])
    xml = z.read("H15_data.xml").decode("utf-8", "ignore")
    h15 = {}
    for name in ("RIFLGFCY10_N.M", "RIFSGFSM03_N.M"):
        i = xml.find(f'SERIES_NAME="{name}"')
        block = xml[i:xml.find("</kf:Series>", i)]
        ser = {}
        for v, y, m in re.findall(r'OBS_VALUE="([^"]*)" TIME_PERIOD="(\d{4})-(\d{2})-\d{2}"', block):
            try:
                ser[mt.mi(y, m)] = float(v)
            except ValueError:
                pass
        h15[name] = ser
    g = gsw_frame(base)

    def zy(m):
        return zero_yield(g, m)

    g["fwd"] = (1.75 * zy(1.75) - 1.5 * zy(1.5)) / 0.25
    g["mi"] = g["Date"].dt.year * 12 + g["Date"].dt.month - 1
    fwd = g.groupby("mi")["fwd"].mean().dropna().to_dict()
    e = pd.read_csv(base / mt.FILES["ebp"])
    e["d"] = pd.to_datetime(e["date"])
    ebp = dict(zip(e["d"].dt.year * 12 + e["d"].dt.month - 1, e["ebp"]))
    n = pd.read_csv(base / mt.FILES["nfci"])
    n["d"] = pd.to_datetime(n["Friday_of_Week"], format="%m/%d/%Y")
    nfci = n.groupby(n["d"].dt.year * 12 + n["d"].dt.month - 1)["NFCI"].mean().to_dict()
    partial = set()
    spread_extra, bill_extra = {}, {}
    info = {"h15_last": mlabel(max(h15["RIFLGFCY10_N.M"])), "nfci_base_last": str(n["d"].max().date()),
            "gsw_last": str(g["Date"].max().date()), "ebp_last": mlabel(max(ebp))}
    if fresh is not None:
        nf = fred(fresh, "NFCI")
        nfci = nf.groupby(month_index(nf.index)).mean().to_dict()
        info["nfci_fresh_last"] = str(nf.index.max().date())
        d10, b3 = fred(fresh, "DGS10"), fred(fresh, "DTB3")
        last_h15 = max(h15["RIFLGFCY10_N.M"])
        both = pd.concat([d10.rename("y10"), b3.rename("b3")], axis=1).dropna()
        mm = both.groupby(month_index(both.index)).mean()
        for t, row in mm.iterrows():
            if t > last_h15:
                spread_extra[t] = float(row["y10"] - row["b3"])
                bill_extra[t] = float(row["b3"])
                partial.add(t)
        info["daily_yields_last"] = str(both.index.max().date())
    cycles = mt.load_nber(base)
    rec = set()
    for pk, tr in cycles:
        rec.update(range(pk + 1, tr + 1))
    last_month = mt.mi(2026, 12)
    months = list(range(mt.mi(1934, 1), last_month + 1))
    df = pd.DataFrame({"t": months})
    df["spread"] = df["t"].map(h15["RIFLGFCY10_N.M"]) - df["t"].map(h15["RIFSGFSM03_N.M"])
    if spread_extra:
        df["spread"] = df["spread"].fillna(df["t"].map(spread_extra))
    bill = df["t"].map(h15["RIFSGFSM03_N.M"])
    if bill_extra:
        bill = bill.fillna(df["t"].map(bill_extra))
    df["ntfs"] = df["t"].map(fwd) - bill
    df["ebp"] = df["t"].map(ebp)
    df["nfci"] = df["t"].map(nfci)
    df["y"] = [int(any((t + k) in rec for k in range(1, 13))) for t in df["t"]]
    df["avail"] = df["t"]
    df["known"] = df["t"] + 36
    return df, cycles, partial, info


B_SPECS = {
    "B1": ("MM-288", "the yield curve (10-year minus 3-month)", ["spread"], mt.mi(1953, 4), None),
    "B2": ("MM-289", "the near-term forward spread", ["ntfs"], mt.mi(1961, 6), None),
    "B3": ("MM-261", "the excess bond premium with the yield curve", ["spread", "ebp"], mt.mi(1973, 1), ["spread"]),
    "B4": ("MM-263", "the NFCI with the yield curve", ["spread", "nfci"], mt.mi(1971, 1), ["spread"]),
}


def b_at(df, tid, T):
    _, _, cols, start, bcols = B_SPECS[tid]
    sub = df[df["t"] >= start].dropna(subset=cols)
    fc = sub[sub["t"] == T]
    if fc.empty:
        return None
    tr = mt.train_asof(sub, T)
    br = float(tr["y"].mean())
    par = mt.fit_binary(tr["y"], tr[cols], "probit")
    pm = br if par is None else float(mt.pred_binary(par, fc[cols], "probit")[0])
    out = {"month": mlabel(T), "odds": pm, "base_rate": br, "n_fit": int(len(tr)),
           "inputs": {c: float(fc[c].iloc[0]) for c in cols}}
    if bcols is not None:
        parb = mt.fit_binary(tr["y"], tr[bcols], "probit")
        out["benchmark"] = br if parb is None else float(mt.pred_binary(parb, fc[bcols], "probit")[0])
    return out


def spf_frames(base):
    first, latest = mt.load_rout(base)
    r = pd.read_excel(base / mt.FILES["spf"], sheet_name="RECESS")
    r["p"] = pd.to_numeric(r["RECESS2"], errors="coerce") / 100
    r = r.dropna(subset=["p"]).copy()
    r["p"] = r["p"].clip(0, 1)
    r["s"] = r["YEAR"].astype(int) * 4 + r["QUARTER"].astype(int) - 1
    r["y"] = r["s"].map(lambda s: float(first[s + 1] < 0) if (s + 1) in first else np.nan).astype(float)
    mean = r.groupby("s").agg(p=("p", "mean"), med=("p", "median"), y=("y", "first"), n=("p", "size"))
    return first, latest, mean


def c1_at(mean, s):
    """Extremizing (MM-290) as in method_trial.family_c: the factor a is fitted on past quarters
    whose outcome was known at survey s, then applied to the mean of survey s."""
    known = [x for x in mean.index if x + 2 <= s and pd.notna(mean.loc[x, "y"])]
    mt.guard([x + 2 for x in known], s, "C outcome")
    tp = mean.loc[known, "p"].to_numpy()
    ty = mean.loc[known, "y"].to_numpy().astype(float)
    grid = np.round(np.arange(0.2, 5.0001, 0.01), 2)
    losses = [float(np.mean((mt.ext(tp, a) - ty) ** 2)) for a in grid]
    a = float(grid[int(np.argmin(losses))])
    pbar = float(mean.loc[s, "p"])
    return {"survey": mt.qlabel(s), "target": mt.qlabel(s + 1), "mean": pbar, "median": float(mean.loc[s, "med"]),
            "forecasters": int(mean.loc[s, "n"]), "a": a, "extremized": float(mt.ext(pbar, a)), "n_fit": len(known)}


def d_ranges(first, fmed, upto):
    """The range methods as in method_trial.family_d, run through every survey up to upto,
    including surveys whose outcome is not known yet (their misses are simply not counted)."""
    z80 = 1.2816
    errs = {s: first[s + 1] - fmed[s] for s in fmed if (s + 1) in first}
    last_known = max(first)
    surveys = [s for s in sorted(fmed) if mt.qi(1985, 1) <= s + 1 and s <= upto and
               ((s + 1) in first or s + 1 > last_known)]
    alpha, q3, eta, miss = 0.2, None, None, {}
    out = {}
    for s in surveys:
        past = [(x, e) for x, e in errs.items() if x + 2 <= s]
        mt.guard([x + 2 for x, _ in past], s, "D errors")
        ae = np.abs(np.array([e for _, e in past]))
        n = len(ae)
        f = fmed[s]
        rmse = math.sqrt(float(np.mean(np.array([e for _, e in past]) ** 2)))
        bench = (f - z80 * rmse, f + z80 * rmse)
        k = int(math.ceil(0.8 * (n + 1)))
        qs = float(np.sort(ae)[min(k, n) - 1])
        if q3 is None:
            q3, eta = qs, 0.25 * rmse
        if (s - 2) in miss:
            m2 = miss[s - 2]
            alpha = alpha + 0.05 * (0.2 - m2["D2"])
            q3 = max(0.0, q3 + eta * (m2["D3"] - 0.2))
        lvl = 1 - alpha
        qa = float(np.max(ae)) if lvl >= 1 else (0.0 if lvl <= 0 else float(np.quantile(ae, lvl, method="higher")))
        ages = np.array([(s + 1) - (x + 1) for x, _ in past], float)
        q4, _ = mt.wquant(ae, 0.95 ** ages, 0.8)
        ivals = {"D1": (f - qs, f + qs), "D2": (f - qa, f + qa), "D3": (f - q3, f + q3), "D4": (f - q4, f + q4),
                 "normal": bench}
        out[s] = {"forecast": f, **{k_: v for k_, v in ivals.items()}}
        if (s + 1) in first:
            y = first[s + 1]
            miss[s] = {kname: float(not (lo <= y <= hi)) for kname, (lo, hi) in ivals.items()}
    return out


def a3_frame(base):
    """The household debt frame as in method_trial.family_a (trial A3)."""
    j = pd.read_excel(base / mt.FILES["jst"])
    j = j.sort_values(["iso", "year"]).reset_index(drop=True)
    for c in ("tloans", "gdp", "cpi", "thh", "eq_dp", "rgdpbarro", "pop"):
        j.loc[~(j[c] > 0), c] = np.nan

    def L(col, k):
        return j.groupby("iso")[col].shift(k)
    j["infl"] = j["cpi"] / L("cpi", 1) - 1
    j["hyper"] = (j["infl"] > 1.0).astype(float)
    j["lgdp"] = np.log(j["rgdpbarro"] * j["pop"])
    j["h"] = 100 * j["thh"] / j["gdp"]

    def any_in(col, offsets):
        m = np.zeros(len(j), bool)
        for k in offsets:
            m |= L(col, -k).fillna(0).to_numpy() > 0
        return m

    def war_in(offsets):
        m = np.zeros(len(j), bool)
        for k in offsets:
            m |= (j["year"] + k).isin(mt.WAR).to_numpy()
        return m
    a3 = pd.DataFrame({"iso": j["iso"], "t": j["year"], "avail": j["year"], "known": j["year"] + 3,
                       "y": 100 * (L("lgdp", -3) - j["lgdp"]), "x1": j["h"] - L("h", 3),
                       "x2": 100 * (j["lgdp"] - L("lgdp", 3))})
    a3 = a3[~any_in("hyper", range(-2, 4)) & ~war_in([1, 2, 3])].dropna(subset=["y", "x1", "x2"])
    return a3, j


# ----------------------------------------------------------------------------------------------
# Self-checks: the board must give back the logged forecasts of the time machine test

def logged(name):
    return pd.read_csv(FC / f"{name}.csv")


def self_checks(base):
    out = []

    def add(what, got, want, tol):
        ok = got is not None and abs(got - want) <= tol
        out.append({"what": what, "got": r4(got), "logged": r4(want), "ok": bool(ok)})

    # The curve formula must give back the file's own fitted yields on every day. This check would
    # have caught the missing-code error fixed on 30 December 2026 (TRIAL_PLAN.md, section 11).
    g = gsw_frame(base)
    for m, col in ((1.0, "SVENY01"), (2.0, "SVENY02")):
        ref = pd.to_numeric(g[col], errors="coerce")
        ok_rows = ref.notna() & (g["Date"] >= "1985-01-01")
        err = float((zero_yield(g, m)[ok_rows] - ref[ok_rows]).abs().max())
        out.append({"what": f"curve formula against the file's {col} on every day since 1985 (largest gap)",
                    "got": r4(err), "logged": 0.0, "ok": bool(err <= 0.001)})
    df, _, _, _ = b_frame(base)
    T = mt.mi(2023, 12)
    for tid in ("B1", "B2", "B3", "B4"):
        row = logged(tid).iloc[-1]
        res = b_at(df, tid, T)
        add(f"{tid} ({B_SPECS[tid][0]}) odds for {row['forecast_month']}", res["odds"], float(row["method"]), 1e-5)
        if tid in ("B3", "B4"):
            add(f"{tid} benchmark for {row['forecast_month']}", res["benchmark"], float(row["benchmark"]), 1e-5)
    first, latest, mean = spf_frames(base)
    row = logged("C1").iloc[-1]
    s = mt.qi(int(row["target_quarter"][:4]), int(row["target_quarter"][-1])) - 1
    c = c1_at(mean, s)
    add(f"C1 (MM-290) extremized odds for {row['target_quarter']}", c["extremized"], float(row["method"]), 1e-5)
    add(f"C1 plain mean for {row['target_quarter']}", c["mean"], float(row["benchmark"]), 1e-5)
    fmed = mt.spf_median(base)
    rng = d_ranges(first, fmed, s)
    for tid in ("D2", "D3", "D4"):
        row = logged(tid).iloc[-1]
        lo, hi = rng[s][tid]
        add(f"{tid} range low for {row['target_quarter']}", lo, float(row["method_low"]), 1e-3)
        add(f"{tid} range high for {row['target_quarter']}", hi, float(row["method_high"]), 1e-3)
    a3, _ = a3_frame(base)
    tr, fc = mt.train_asof(a3, 2017), mt.rows_at(a3, 2017)
    bm = mt.ols_fit(tr["y"], tr[["x1", "x2"]])
    bb = mt.ols_fit(tr["y"], tr[["x2"]])
    us = fc[fc["iso"] == "USA"]
    row = logged("A3")
    row = row[(row["forecast_year"] == 2017) & (row["iso"] == "USA")].iloc[0]
    add("A3 (MM-254) forecast for the US, 2017", float(mt.lin_pred(bm, us[["x1", "x2"]])[0]), float(row["method"]), 1e-3)
    add("A3 benchmark for the US, 2017", float(mt.lin_pred(bb, us[["x2"]])[0]), float(row["benchmark"]), 1e-3)
    return out


# ----------------------------------------------------------------------------------------------
# The board

def pct_rank(series, value):
    s = pd.Series(series).dropna()
    return float((s <= value).mean()) if len(s) else None


def runs_of(mask):
    """Runs of True in a boolean series with a date index: list of (start, end, length)."""
    runs, start, prev, n = [], None, None, 0
    for d, v in mask.items():
        if v:
            if start is None:
                start, n = d, 0
            n += 1
            prev = d
        elif start is not None:
            runs.append((start, prev, n))
            start = None
    if start is not None:
        runs.append((start, prev, n))
    return runs


def us_household(base, fresh, coef, coef_b):
    """MM-254 for the US today. The test used the Macrohistory database, whose US household loans
    are a narrower measure than the Financial Accounts. The change in the Financial Accounts ratio
    is put on the test's scale with the ratio of the two measures over the years both cover."""
    _, j = a3_frame(base)
    us = j[j["iso"] == "USA"].set_index("year")
    debt, gdp, rgdp = fred(fresh, "CMDEBT"), fred(fresh, "GDP"), fred(fresh, "GDPC1")
    q = pd.concat([debt.rename("debt"), gdp.rename("gdp"), rgdp.rename("rgdp")], axis=1).dropna()
    q["gdp4"] = q["gdp"].rolling(4).mean()
    q["rgdp4"] = q["rgdp"].rolling(4).mean()
    q["ratio"] = 100 * (q["debt"] / 1000.0) / q["gdp4"]  # debt in millions of dollars, GDP in billions
    q = q.dropna()
    scale = []
    for yr in range(2000, 2021):
        d4 = q[(q.index.year == yr) & (q.index.month == 10)]
        if len(d4) and yr in us.index and pd.notna(us.loc[yr, "h"]):
            scale.append(float(us.loc[yr, "h"]) / float(d4["ratio"].iloc[0]))
    r = float(np.mean(scale))
    now = q.index.max()
    then = now - pd.DateOffset(years=3)
    if then not in q.index:
        return None
    x1_fa = float(q.loc[now, "ratio"] - q.loc[then, "ratio"])
    x1 = r * x1_fa
    x2 = 100 * float(np.log(q.loc[now, "rgdp4"]) - np.log(q.loc[then, "rgdp4"]))
    m = float(coef[0] + coef[1] * x1 + coef[2] * x2)
    b = float(coef_b[0] + coef_b[1] * x2)
    ql = f"{now.year}Q{(now.month - 1) // 3 + 1}"
    tl = f"{then.year}Q{(then.month - 1) // 3 + 1}"
    return {"as_of": ql, "from": tl, "ratio_now_fa": float(q.loc[now, "ratio"]), "change_fa": x1_fa,
            "scale_test_to_fa": r, "scale_range": [min(scale), max(scale)], "x1_test_scale": x1,
            "past_growth_3y": x2, "forecast_3y_growth": m, "benchmark_3y_growth": b, "debt_part": m - b}


def build_board(base, fresh, date):
    checks = self_checks(base)
    board = {"date": date, "made_by": "tools/fault_scan.py", "plan": "7.0 Phase 5 (REQ-031)",
             "self_checks": checks, "self_checks_ok": all(c["ok"] for c in checks)}
    if not board["self_checks_ok"]:
        return board
    df, cycles, partial, info = b_frame(base, fresh)
    board["data_dates"] = info
    # latest month with every input of B4, and the latest full month before it
    have = df.dropna(subset=["spread", "nfci"])
    T_full = int(max(t for t in have["t"] if t not in partial))
    T_part = int(max(have["t"]))
    in_use, on_trial, thresholds, pipes = [], [], [], []

    def warn_line(res):
        return res["odds"] >= 2 * res["base_rate"]

    b4 = b_at(df, "B4", T_full)
    b4p = b_at(df, "B4", T_part) if T_part != T_full else None
    in_use.append({
        "id": "MM-263", "kind": "fast", "name": "US recession in the next 12 months: the yield curve with the NFCI",
        "use": "in use as a check on false alarms next to the yield curve, not as an early warning (METHODS.md, batch 1 point 3)",
        "reading": {"month": b4["month"], "odds": r4(b4["odds"]), "yield_curve_alone": r4(b4["benchmark"]),
                    "base_rate": r4(b4["base_rate"]), "spread": r4(b4["inputs"]["spread"]), "nfci": r4(b4["inputs"]["nfci"]),
                    "warning_line": r4(2 * b4["base_rate"]), "crossed": bool(warn_line(b4)),
                    "partial_month": None if b4p is None else {"month": b4p["month"], "odds": r4(b4p["odds"]),
                                                                "yield_curve_alone": r4(b4p["benchmark"]),
                                                                "spread": r4(b4p["inputs"]["spread"]),
                                                                "nfci": r4(b4p["inputs"]["nfci"])}},
    })
    for tid in ("B1", "B2", "B3"):
        res = b_at(df, tid, T_full)
        if res is None:
            # the input of this test ends earlier: use its last month
            sub = df.dropna(subset=B_SPECS[tid][2])
            res = b_at(df, tid, int(sub["t"].max()))
        on_trial.append({"id": B_SPECS[tid][0], "kind": "slow" if tid in ("B1", "B2") else "fast",
                         "name": f"US recession in the next 12 months: {B_SPECS[tid][1]}",
                         "reading": {"month": res["month"], "odds": r4(res["odds"]), "base_rate": r4(res["base_rate"]),
                                     "warning_line": r4(2 * res["base_rate"]), "crossed": bool(warn_line(res)),
                                     **{k: r4(v) for k, v in res["inputs"].items()}}})
    first, latest, mean = spf_frames(base)
    s_last = int(max(mean.index))
    c = c1_at(mean, s_last)
    in_use.append({"id": "MM-290", "kind": "consensus", "name": "Forecasters' odds that US real GDP falls next quarter, extremized",
                   "use": "in use: the plain mean of the survey's odds, pushed away from 50 by a factor fitted on past quarters",
                   "reading": {k: (r4(v) if isinstance(v, float) else v) for k, v in c.items()}})
    fmed = mt.spf_median(base)
    s_rng = max(s for s in fmed if s <= s_last)
    rng = d_ranges(first, fmed, s_rng)[s_rng]
    in_use.append({"id": "MM-314, MM-315, MM-066", "kind": "ranges",
                   "name": f"80 percent ranges for US real GDP growth in {mt.qlabel(s_rng + 1)} (annual rate, first release)",
                   "use": "in use for growth ranges. In 2007Q4 to 2009Q2 the two narrowest covered 4 and 3 of 7 quarters, and every range missed 3 of the 4 quarters of 2020",
                   "reading": {"survey": mt.qlabel(s_rng), "median_forecast": r4(rng["forecast"]),
                               "MM-314": [r4(rng["D2"][0]), r4(rng["D2"][1])], "MM-315": [r4(rng["D3"][0]), r4(rng["D3"][1])],
                               "MM-066": [r4(rng["D4"][0]), r4(rng["D4"][1])],
                               "normal_range": [r4(rng["normal"][0]), r4(rng["normal"][1])],
                               "MM-313_on_trial": [r4(rng["D1"][0]), r4(rng["D1"][1])]}})
    a3, _ = a3_frame(base)
    tr = mt.train_asof(a3, 2019)
    coef = mt.ols_fit(tr["y"], tr[["x1", "x2"]])
    coef_b = mt.ols_fit(tr["y"], tr[["x2"]])
    hh = us_household(base, fresh, coef, coef_b)
    in_use.append({"id": "MM-254", "kind": "slow", "name": "US real growth over the next three years, with household debt",
                   "use": "in use: a number, not a flag. The fit uses 18 countries and every year whose three-year outcome ended by 2019",
                   "fit": {"years": f"{int(tr['t'].min())} to {int(tr['t'].max())}", "pairs": int(len(tr)),
                           "const": r4(coef[0]), "per_point_of_debt": r4(coef[1]), "per_point_of_past_growth": r4(coef[2])},
                   "reading": None if hh is None else {k: (r4(v) if isinstance(v, float) else ([r4(x) for x in v] if isinstance(v, list) else v))
                                                       for k, v in hh.items()},
                   "training_share_with_less_debt_growth": None if hh is None else r4(pct_rank(tr["x1"], hh["x1_test_scale"]))})

    # Thresholds written in the case file before any test (engine/CASE_2008.md, section 7). Untested.
    hp, rent = fred(fresh, "CSUSHPINSA"), fred(fresh, "CUSR0000SEHA")
    yoy = (hp / hp.shift(12) - 1).dropna()
    thresholds.append({"id": "T1", "kind": "slow", "rule": "House prices up 10 percent or more in a year",
                       "now": f"{100 * yoy.iloc[-1]:.1f} percent in the year to {yoy.index[-1]:%Y-%m}",
                       "on": bool(yoy.iloc[-1] >= 0.10), "value": r4(100 * yoy.iloc[-1]), "as_of": f"{yoy.index[-1]:%Y-%m}"})
    pr = pd.concat([hp.rename("hp"), rent.rename("rent")], axis=1).dropna()
    ratio = pr["hp"] / pr["rent"]
    dev = float(ratio.iloc[-1] / ratio.mean() - 1)
    thresholds.append({"id": "T2", "kind": "slow", "rule": "Prices 15 percent or more above their long-run ratio to rents",
                       "now": f"{100 * dev:.1f} percent above the average ratio of {ratio.index[0]:%Y-%m} to {ratio.index[-1]:%Y-%m}",
                       "on": bool(dev >= 0.15), "value": r4(100 * dev), "as_of": f"{ratio.index[-1]:%Y-%m}"})
    d10, m3 = fred(fresh, "DGS10"), fred(fresh, "DGS3MO")
    yc = pd.concat([d10.rename("y10"), m3.rename("m3")], axis=1).dropna()
    inv = yc["y10"] < yc["m3"]
    runs = [r_ for r_ in runs_of(inv) if r_[2] >= 10]
    tail = 0
    for v in reversed(inv.tolist()):
        if not v:
            break
        tail += 1
    last_run = runs[-1] if runs else None
    thresholds.append({"id": "T3", "kind": "slow", "rule": "10-year Treasury below the 3-month on 10 trading days in a row",
                       "now": (f"10-year minus 3-month {100 * (yc['y10'].iloc[-1] - yc['m3'].iloc[-1]):.0f} basis points on {yc.index[-1]:%Y-%m-%d}. "
                               + (f"The last run of 10 or more days ended {last_run[1]:%Y-%m-%d}" if last_run else "No such run in the data")),
                       "on": bool(tail >= 10), "value": r4(100 * (yc["y10"].iloc[-1] - yc["m3"].iloc[-1])),
                       "as_of": f"{yc.index[-1]:%Y-%m-%d}", "last_run_end": None if not last_run else f"{last_run[1]:%Y-%m-%d}"})
    dq = fred(fresh, "DRSFRMACBS")
    low3 = float(dq.iloc[-12:].min())
    thresholds.append({"id": "T4", "kind": "fast", "rule": "Bank mortgage delinquency 0.5 point above its lowest point of the past three years",
                       "now": f"{dq.iloc[-1]:.2f} percent in {dq.index[-1].year}Q{(dq.index[-1].month - 1) // 3 + 1}, against a three-year low of {low3:.2f}",
                       "on": bool(dq.iloc[-1] - low3 >= 0.5), "value": r4(dq.iloc[-1] - low3),
                       "as_of": f"{dq.index[-1].year}Q{(dq.index[-1].month - 1) // 3 + 1}"})
    vix = fred(fresh, "VIXCLS")
    last_year = vix.iloc[-252:]
    calm = float((last_year < 12).mean())
    thresholds.append({"id": "T5", "kind": "condition", "rule": "VIX below 12 on more than half the days of a year (a condition only)",
                       "now": f"below 12 on {100 * calm:.0f} percent of the last 252 trading days. Last close {vix.iloc[-1]:.2f} on {vix.index[-1]:%Y-%m-%d}",
                       "on": bool(calm > 0.5), "value": r4(100 * calm), "as_of": f"{vix.index[-1]:%Y-%m-%d}"})
    thresholds.append({"id": "T6", "kind": "slow", "rule": "Credit to GDP gap above 10 points",
                       "now": "not read: the BIS data service is closed to this machine (BLK-035)", "on": None, "value": None, "as_of": None})
    tight = {}
    for sid in ("DRTSCLCC", "STDSAUTO", "STDSOTHCONS"):
        s_ = fred(fresh, sid)
        tight[sid] = (float(s_.iloc[-1]), f"{s_.index[-1].year}Q{(s_.index[-1].month - 1) // 3 + 1}")
    tmax = max(v for v, _ in tight.values())
    thresholds.append({"id": "T7", "kind": "fast", "rule": "A net 20 percent or more of banks tightening standards on any household loan type",
                       "now": ("credit cards {:.1f}, auto loans {:.1f}, other consumer loans {:.1f} (net percent, {}). "
                               "Mortgages are not in this pull").format(tight["DRTSCLCC"][0], tight["STDSAUTO"][0],
                                                                         tight["STDSOTHCONS"][0], tight["DRTSCLCC"][1]),
                       "on": bool(tmax >= 20), "value": r4(tmax), "as_of": tight["DRTSCLCC"][1]})
    thresholds.append({"id": "T8", "kind": "fast", "rule": "Two or more specialist lenders fail in one quarter",
                       "now": "read by hand from filings and news in each Full round, not by this tool", "on": None, "value": None, "as_of": None})

    # Pipes: raw readings with their place in their own history
    sofr, iorb = fred(fresh, "SOFR"), fred(fresh, "IORB")
    fu = pd.concat([sofr.rename("sofr"), iorb.rename("iorb")], axis=1).dropna()
    fu["bp"] = 100 * (fu["sofr"] - fu["iorb"])
    last60 = fu["bp"].iloc[-60:]
    pipes.append({"id": "P-FUND", "kind": "fast", "name": "Repo funding: SOFR minus interest on reserves",
                  "now": f"{fu['bp'].iloc[-1]:+.0f} basis points on {fu.index[-1]:%Y-%m-%d}, mean of the last 20 days {fu['bp'].iloc[-20:].mean():+.1f}, "
                         f"highest of the last 60 days {last60.max():+.0f}, days above zero in the last 60: {int((last60 > 0).sum())}",
                  "value": r4(fu["bp"].iloc[-1]), "percentile": r4(pct_rank(fu["bp"], fu["bp"].iloc[-1])),
                  "history_from": f"{fu.index[0]:%Y-%m-%d}", "as_of": f"{fu.index[-1]:%Y-%m-%d}"})
    rrp, res_ = fred(fresh, "RRPONTSYD"), fred(fresh, "WRESBAL")
    pipes.append({"id": "P-CUSHION", "kind": "condition", "name": "Cash cushions: the Fed's overnight reverse repo and bank reserves",
                  "now": f"reverse repo {rrp.iloc[-1]:.1f} billion dollars on {rrp.index[-1]:%Y-%m-%d}, reserves {res_.iloc[-1] / 1000:.0f} billion on {res_.index[-1]:%Y-%m-%d}",
                  "value": r4(rrp.iloc[-1]), "percentile": r4(pct_rank(rrp, rrp.iloc[-1])),
                  "history_from": f"{rrp.index[0]:%Y-%m-%d}", "as_of": f"{rrp.index[-1]:%Y-%m-%d}"})
    for sid, pid, name in (("BAA10Y", "P-CREDIT", "Company credit: Baa bond yield minus the 10-year Treasury"),
                           ("BAMLH0A0HYM2", "P-JUNK", "High yield bonds: spread over Treasuries")):
        s_ = fred(fresh, sid)
        short = (s_.index[-1] - s_.index[0]).days < 3700
        pipes.append({"id": pid, "kind": "fast", "name": name,
                      "now": f"{s_.iloc[-1]:.2f} percentage points on {s_.index[-1]:%Y-%m-%d}"
                             + (". The free file holds only the last three years, so its share of history is not a long-run reading" if short else ""),
                      "value": r4(s_.iloc[-1]), "percentile": r4(pct_rank(s_, s_.iloc[-1])),
                      "history_from": f"{s_.index[0]:%Y-%m-%d}", "as_of": f"{s_.index[-1]:%Y-%m-%d}"})
    for sid, pid, name in (("DRCCLACBS", "P-CARDS", "Households: credit card delinquency at banks"),
                           ("DRCRELEXFACBS", "P-CRE", "Commercial property: loan delinquency at banks")):
        s_ = fred(fresh, sid)
        low = float(s_.iloc[-12:].min())
        q_ = f"{s_.index[-1].year}Q{(s_.index[-1].month - 1) // 3 + 1}"
        pipes.append({"id": pid, "kind": "fast", "name": name,
                      "now": f"{s_.iloc[-1]:.2f} percent in {q_}, three-year low {low:.2f}",
                      "value": r4(s_.iloc[-1]), "percentile": r4(pct_rank(s_, s_.iloc[-1])),
                      "history_from": f"{s_.index[0]:%Y-%m-%d}", "as_of": q_})
    if hh is not None:
        pipes.append({"id": "P-HOUSEHOLD", "kind": "slow", "name": "Households: debt as a share of a year's GDP (Financial Accounts)",
                      "now": f"{hh['ratio_now_fa']:.1f} percent in {hh['as_of']}, {hh['change_fa']:+.1f} points since {hh['from']}",
                      "value": r4(hh["ratio_now_fa"]), "percentile": None, "history_from": None, "as_of": hh["as_of"]})
    board.update({"in_use": in_use, "on_trial": on_trial, "thresholds": thresholds, "pipes": pipes})
    flags = [("in use", x["id"], x["kind"], x["reading"]["crossed"]) for x in in_use if x["id"] == "MM-263"]
    flags += [("on trial", x["id"], x["kind"], x["reading"]["crossed"]) for x in on_trial]
    flags += [("threshold", x["id"], x["kind"], x["on"]) for x in thresholds if x["on"] is not None]
    summ = {}
    for kind in ("slow", "fast", "condition"):
        fl = [f for f in flags if f[2] == kind]
        summ[kind] = {"on": [f[1] for f in fl if f[3]], "off": [f[1] for f in fl if not f[3]]}
    board["summary"] = summ
    return board


def pc(x):
    """A chance as whole percent, with small values shown as under 1."""
    return "under 1" if x < 0.005 else f"{100 * x:.0f}"


def f1(x):
    """One decimal, never a negative zero."""
    v = round(float(x), 1)
    return f"{0.0 if v == 0 else v:.1f}"


def md_board(b):
    L = []
    L.append(f"# Gauge board, {b['date']}")
    L.append("")
    L.append("Made by `tools/fault_scan.py` for the Fault Line seat (plan version 7.0, Phase 5, REQ-031). "
             "Every number below is computed by code from the files listed in the board's JSON file, with their hashes. "
             "The gauges sit in kinds that are never averaged together: slow (the system is fragile, no date), "
             "fast (a break may be near), condition (a background state), consensus (what forecasters expect) and ranges. "
             "Methods in use may feed the Desk's odds. Methods on trial and the case file's thresholds are context only. "
             "No gauge moves a Desk number by itself.")
    L.append("")
    L.append("## Self-checks")
    L.append("")
    ok = sum(c["ok"] for c in b["self_checks"])
    L.append(f"The board's code gave back {ok} of {len(b['self_checks'])} forecasts that the time machine test logged "
             "(engine/methods/forecasts), so it runs the tested methods as they were tested.")
    L.append("")
    if not b.get("self_checks_ok"):
        L.append("The self-checks failed, so the board was not built.")
        return "\n".join(L) + "\n"
    L.append("## Methods in use")
    L.append("")
    L.append("| Method | Kind | Reading | How the Desk may use it |")
    L.append("|---|---|---|---|")
    for x in b["in_use"]:
        r = x["reading"]
        if x["id"] == "MM-263":
            txt = (f"{pc(r['odds'])} percent for {r['month']} (yield curve alone {pc(r['yield_curve_alone'])}, "
                   f"base rate {pc(r['base_rate'])}, warning line {pc(r['warning_line'])}). Spread {r['spread']:+.2f} points, NFCI {r['nfci']:+.2f}")
            if r.get("partial_month"):
                pm = r["partial_month"]
                txt += f". {pm['month']} so far: {pc(pm['odds'])} (alone {pc(pm['yield_curve_alone'])})"
        elif x["id"] == "MM-290":
            txt = (f"Survey {r['survey']}, {r['forecasters']} forecasters: mean {100 * r['mean']:.1f} percent that GDP falls in {r['target']}, "
                   f"median {100 * r['median']:.1f}, extremized {100 * r['extremized']:.1f} (factor {r['a']:.2f})")
        elif x["id"].startswith("MM-314"):
            txt = (f"Median forecast {f1(r['median_forecast'])} percent. MM-314 {f1(r['MM-314'][0])} to {f1(r['MM-314'][1])}, "
                   f"MM-315 {f1(r['MM-315'][0])} to {f1(r['MM-315'][1])}, MM-066 {f1(r['MM-066'][0])} to {f1(r['MM-066'][1])}. "
                   f"Normal range {f1(r['normal_range'][0])} to {f1(r['normal_range'][1])}")
        elif x["id"] == "MM-254" and r:
            txt = (f"Household debt {r['change_fa']:+.1f} points of GDP from {r['from']} to {r['as_of']} "
                   f"({r['x1_test_scale']:+.1f} on the test's narrower measure). Three-year growth forecast "
                   f"{r['forecast_3y_growth']:.1f} percent against {r['benchmark_3y_growth']:.1f} from past growth alone, "
                   f"so household debt adds {r['debt_part']:+.1f} points")
        else:
            txt = "not read"
        L.append(f"| {x['id']}: {x['name']} | {x['kind']} | {txt} | {x['use']} |")
    L.append("")
    L.append("## Methods on trial (context only, never for odds)")
    L.append("")
    L.append("| Method | Kind | Reading |")
    L.append("|---|---|---|")
    for x in b["on_trial"]:
        r = x["reading"]
        extra = ", ".join(f"{k} {v:+.2f}" for k, v in r.items() if k in ("spread", "ntfs", "ebp"))
        L.append(f"| {x['id']}: {x['name']} | {x['kind']} | {pc(r['odds'])} percent for {r['month']} "
                 f"(base rate {pc(r['base_rate'])}, warning line {pc(r['warning_line'])}, "
                 f"{'crossed' if r['crossed'] else 'not crossed'}). {extra} |")
    L.append("")
    L.append("## Thresholds from the case file (written before any test, untested, context only)")
    L.append("")
    L.append("| Id | Kind | Rule | Now | On |")
    L.append("|---|---|---|---|---|")
    for x in b["thresholds"]:
        on = "not read" if x["on"] is None else ("on" if x["on"] else "off")
        L.append(f"| {x['id']} | {x['kind']} | {x['rule']} | {x['now']} | {on} |")
    L.append("")
    L.append("## Pipes (raw readings, with their place in their own history)")
    L.append("")
    L.append("| Id | Kind | What | Now | Share of history at or below |")
    L.append("|---|---|---|---|---|")
    for x in b["pipes"]:
        pr = "" if x["percentile"] is None else f"{100 * x['percentile']:.0f} percent (since {x['history_from'][:7]})"
        L.append(f"| {x['id']} | {x['kind']} | {x['name']} | {x['now']} | {pr} |")
    L.append("")
    L.append("## In short, by kind (only flags written down before today count)")
    L.append("")
    for kind in ("slow", "fast", "condition"):
        s = b["summary"][kind]
        L.append(f"- {kind.capitalize()}: on {', '.join(s['on']) or 'none'}. Off {', '.join(s['off']) or 'none'}.")
    L.append("")
    L.append("Data dates: " + ", ".join(f"{k} {v}" for k, v in b["data_dates"].items()) + ".")
    L.append("")
    L.append(DISCLAIMER)
    return "\n".join(L) + "\n"


def inputs_index(base, fresh):
    rows = []
    idx = json.loads(INDEX1.read_text(encoding="utf-8")) if INDEX1.exists() else {}
    entries = idx.get("files", idx) if isinstance(idx, dict) else idx
    need = set(mt.FILES[k] for k in ("h15", "gsw", "ebp", "nfci", "nber", "spf", "spfmed", "rout", "jst"))
    for name in sorted(need):
        p = base / name
        rec = None
        if isinstance(entries, list):
            rec = next((e for e in entries if e.get("name") == name), None)
        elif isinstance(entries, dict):
            rec = entries.get(name)
        rows.append({"name": name, "from": "Phase 4 batch 1 download", "sha256": sha(p) if p.exists() else None,
                     "url": (rec or {}).get("url"), "fetched": (rec or {}).get("fetched")})
    recs = {}
    rp = fresh / "records.jsonl"
    if rp.exists():
        for line in rp.read_text(encoding="utf-8").splitlines():
            if line.strip():
                d = json.loads(line)
                recs[d["name"]] = d
    for sid in SERIES:
        name = f"fred_{sid}.csv"
        p = fresh / name
        d = recs.get(name, {})
        rows.append({"name": name, "from": "fresh download", "sha256": sha(p) if p.exists() else None,
                     "url": d.get("url"), "fetched": d.get("fetched"), "http": d.get("http")})
    return rows


def cmd_board():
    base, fresh = pathlib.Path(arg("--base", "")), pathlib.Path(arg("--raw", ""))
    date = arg("--date", dt.date.today().isoformat())
    b = build_board(base, fresh, date)
    b["inputs"] = inputs_index(base, fresh)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"BOARD_{date}.json").write_text(json.dumps(b, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (OUT / f"BOARD_{date}.md").write_text(md_board(b), encoding="utf-8")
    print(f"self-checks {sum(c['ok'] for c in b['self_checks'])} of {len(b['self_checks'])} ok")
    for c in b["self_checks"]:
        if not c["ok"]:
            print("problem:", c)
    print("wrote", OUT / f"BOARD_{date}.json", "and .md")
    sys.exit(0 if b["self_checks_ok"] else 1)


def cmd_check():
    base = pathlib.Path(arg("--base", ""))
    checks = self_checks(base)
    for c in checks:
        print(("ok  " if c["ok"] else "FAIL"), c["what"], c["got"], c["logged"])
    print("OK" if all(c["ok"] for c in checks) else "problems")
    sys.exit(0 if all(c["ok"] for c in checks) else 1)


def md_scan(d):
    """The readable page of a Fault Line seat file."""
    def cell(x):
        return str(x).replace("|", "/")

    lines = sorted(d["lines"], key=lambda x: x["rank"])
    date = dt.date.fromisoformat(d["date"])
    end = d["quarters"][-1]
    out = [f"# Fault Line {'full run' if d['kind'] == 'full' else d['kind']}, {date.day} {date.strftime('%B %Y')}", "",
           f"Seat file: engine/faultlines/{d.get('file_stem', 'FL_' + d['date'])}.json. Gauge board: {d['board']}. Horizon: the {d['horizon_quarters']} quarters from {d['quarters'][0]} to {end}.", "",
           d["what_this_is"], "", f"How the rank works: {d['rank_rule']}", "",
           "## The lines at a glance", "",
           "| Rank | Line | Nearest confirmed date | Signs for | Heat | Has a confirmed date (R-CLOCK) |",
           "|---|---|---|---|---|---|"]
    for ln in lines:
        conf = sorted(c["date"] for c in ln["clock"] if c["confirmed"] and c["date"] >= d["date"])
        heat = ln["consensus"]["heat"].split(".")[0]
        out.append(f"| {ln['rank']} | {cell(ln['name'])} ({ln['id']}) | {conf[0] if conf else 'none'} | {len(ln['evidence_for'])} | {cell(heat)} | {'yes' if conf else 'no'} |")
    bg = d.get("background", {})
    if bg:
        out += ["", "## Background", ""] + [f"- {v}" for v in bg.values()]
    for ln in lines:
        out += ["", f"## {ln['rank']}. {ln['name']} ({ln['id']}), {ln['status']}", "",
                f"**The crack.** {ln['crack']}", "", f"**Why this rank.** {ln['why_rank']}", "", "**Pipes**", ""]
        out += [f"- {p['who']}: {p['stretch']} ({p['source']})" for p in ln["pipes"]]
        out += ["", "**Clock**", "", "| Date | Kind | What | Confirmed by a record | Source |", "|---|---|---|---|---|"]
        out += [f"| {c['date']} | {c['kind']} | {cell(c['what'])} | {'yes' if c['confirmed'] else 'no'} | {c['source']} |" for c in sorted(ln["clock"], key=lambda c: c["date"])]
        o = ln["other_side"]
        out += ["", "**The other side**", "", "- Paid to look away: " + ". ".join(o["paid_to_look_away"]) + ".",
                "- Takes the loss: " + ". ".join(o["takes_loss"]) + ".", "- Backstop: " + ". ".join(o["backstop"]) + "."]
        out += ["", "**Gauges**", ""] + ([f"- {g['id']} ({g['use']}): {g['reading']}" for g in ln["gauges"]] or ["- No tested gauge and no raw reading for this line yet."])
        out += ["", "**Price check**", ""] + [f"- {p['what']}: {p['market_says']} ({p['source']})" for p in ln["price_check"]]
        if ln["odds"]:
            o2 = ln["odds"]
            out += ["", "**Odds by quarter (blind, then the Desk)**", "", "| | " + " | ".join(d["quarters"]) + " |", "|---" * (len(d["quarters"]) + 1) + "|",
                    "| Blind | " + " | ".join(str(x) for x in o2["blind"]) + " |", "| Desk | " + " | ".join(str(x) for x in o2["desk"]) + " |"]
        c = ln["consensus"]
        dis = c["dissent"]
        rec = ", ".join(f"{k} {v}" for k, v in dis["record"].items() if v) or "none"
        out += ["", f"**Consensus heat.** {c['heat']}.", ""]
        out += [f"- Official words, {w['who']}: {w['says']} ({w['source']})" for w in c["official_words"]]
        out += [f"- Dissent: {dis['mapped']} mapped experts with a dated view, {dis['early_callers']} with a record of early calls, {dis.get('fresh_views', 0)} views from the past year. Ids: {', '.join(dis['ids']) or 'none'}. Past calls: {rec}. {dis['note']}."]
        out += ["", "**Evidence for**", ""] + [f"- {e}" for e in ln["evidence_for"]]
        out += ["", "**Evidence against**", ""] + [f"- {e}" for e in ln["evidence_against"]]
        out += ["", f"**What would prove this wrong.** {ln['wrong_if']}", "", "**Tripwires**", "",
                "| Indicator | Now | Trigger | Starts |", "|---|---|---|---|"]
        out += [f"| {cell(t['indicator'])} | {cell(t['now'])} | {cell(t['trigger'])} | {t['starts']} |" for t in ln["tripwires"]]
        out += ["", "**Gaps**", ""] + [f"- {g}" for g in ln["gaps"]]
        if ln["predictions"]:
            out += ["", "**Registered predictions**", ""] + [f"- {p}" for p in ln["predictions"]]
    cf = d.get("case_file_checks", {})
    if cf:
        out += ["", "## Case file checks (engine/CASE_2008.md, section 7)", "", "**Disclosure watch**", ""] + [f"- {x}" for x in cf["disclosure_watch"]]
        out += ["", "**Relief-rally rule**", ""] + [f"- {x}" for x in cf["relief_rally"]]
        out += ["", f"**Field check.** {cf['field_check']}"]
    r = d["dissent_radar"]
    out += ["", "## Dissent radar", "", r["coverage_note"], ""]
    if d.get("sp_trial"):
        out += ["## Surprisingly popular trial", "", d["sp_trial"], ""]
    if d.get("tail_gaps"):
        out += ["## Tail gaps", ""] + [f"- {t['what']}: {t['reason']}" for t in d["tail_gaps"]] + [""]
    out += ["## Records", "", "| Id | What | HTTP | Fetched (UTC) | Note |", "|---|---|---|---|---|"]
    out += [f"| {x['id']} | {cell(x['what'])} | {x['http']} | {x['fetched']} | {cell(x.get('note', ''))} |" for x in d["records"]]
    k = d["costs"]
    out += ["", f"Records: {k['records']} ({k['answered']} answered, {k['refused_or_busy']} refused or busy, {k['retries']} retries). Helpers: {k['helpers']}."]
    if d.get("blocked"):
        out += ["", "Blocked: " + ". ".join(d["blocked"]) + "."]
    out += ["", d["notes"], ""]
    return "\n".join(out)


def cmd_page():
    src = pathlib.Path(sys.argv[3])
    d = json.loads(src.read_text(encoding="utf-8"))
    # A full run gets its own page so it never overwrites the pressure scan page of the same day.
    dst = src.with_name(f"{'FULL' if d['kind'] == 'full' else 'SCAN'}_{d['date']}.md")
    d.setdefault("file_stem", src.stem)
    dst.write_text(md_scan(d), encoding="utf-8")
    print("wrote", dst)


if __name__ == "__main__":
    {"fetch": cmd_fetch, "board": cmd_board, "check": cmd_check, "page": cmd_page}.get(CMD, cmd_check)()
