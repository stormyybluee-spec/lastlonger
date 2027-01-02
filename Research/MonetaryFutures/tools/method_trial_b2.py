#!/usr/bin/env python3
"""The Phase 4 time machine test, batch 2 (engine/methods/TRIAL_PLAN_2.md).

Usage, from the MonetaryFutures folder:
  python3 -I tools/method_trial_b2.py . run --raw DIR2 --raw1 DIR1
      Check the batch 2 files in DIR2 against engine/methods/records/INDEX_2.json and the batch 1 files
      it reuses in DIR1 against engine/methods/records/INDEX.json, run the new self-checks, the 12 trials
      and the event checks, and write engine/methods/results_2.json and one forecast log per trial
      (engine/methods/forecasts/F1.csv and so on).
  python3 -I tools/method_trial_b2.py . selfcheck
      Run only the self-checks of the new tools (no data needed).

The method cards and the scorecard tables come from tools/method_trial.py . report, which reads both
results files. Scores, luck checks, the leak check and the batch 1 models are imported from
tools/method_trial.py, so both batches use the same code for them.
"""
import io
import multiprocessing
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import method_trial as mt  # noqa: E402
from method_trial import (np, pd, math, json, re, zipfile, LeakError, guard, train_asof, rows_at, brier,  # noqa: E402
                          logscore, sqerr, interval_score, quantile_score, auroc, reliability, block_boot_p,
                          dm_test, bh_reject, holm_reject, fit_binary, pred_binary, ols_fit, lin_pred, qr_fit,
                          summarize, binary_extras, load_rout, qi, qlabel, mi, mlabel, sha, SEED, DRAWS,
                          MARGIN, BH_Q, WAR)

METH = mt.METH
ARGS = mt.ARGS
RESULTS2 = METH / "results_2.json"
RECORDS2 = METH / "records" / "INDEX_2.json"
PLAN2_COMMIT = "19c2fe2"
FILES2 = {"ff": "ff_factors_daily.zip", "ind": "ind49_daily.zip", "oecd": "oecd_house_prices.csv",
          "rout_v": "rtdsm_ROUTPUTQvQd.xlsx", "p_v": "rtdsm_PQvQd.xlsx", "boe": "boe_glcnominal_daily.zip"}
FILES1 = {k: mt.FILES[k] for k in ("jst", "h15", "nfci", "rout")}
FIN4 = ["Banks", "Insur", "RlEst", "Fin"]
LOGS2 = {}
COVID = ("2020-02-20", "2020-03-23")

TRIALS2 = {
    "F1": ("MM-248", "Bubble test on house prices (Phillips, Shi and Yu)", "the 2 standard deviation rule"),
    "F2": ("MM-248", "Bubble test on stock prices (Phillips, Shi and Yu)", "the 2 standard deviation rule"),
    "F3": ("MM-247", "LPPLS bubble indicator (Sornette and others)", "the base rate"),
    "G1": ("MM-282", "Delta CoVaR of banks (Adrian and Brunnermeier)", "rolling volatility"),
    "G2": ("MM-280", "Granger network of financial industries (Billio and others)", "rolling volatility"),
    "G3": ("MM-287", "Early warning signals of a tipping point", "rolling volatility"),
    "G4": ("MM-285", "Power law tails (Clauset, Shalizi and Newman)", "historical simulation"),
    "G5": ("MM-314", "Adaptive ranges for daily stock returns (Gibbs and Candes)", "the fixed-level range"),
    "G6": ("MM-284", "Marginal expected shortfall (Acharya and others)", "market beta"),
    "H1": ("MM-253", "Recession depth after credit booms (Jorda, Schularick and Taylor)", "the first year's fall alone"),
    "I1": ("MM-108", "Bayesian VAR with the Minnesota prior", "a four-lag autoregression"),
    "E3": ("MM-265", "Growth at risk with the NFCI, against a harder benchmark", "an AR(1)-GARCH(1,1) model"),
}
HINDSIGHT2 = {
    "F1": "today's values of house prices, not first releases",
    "F2": "today's values of history, not first releases",
    "H1": "today's values of history, not first releases",
    "F3": "past stock returns are almost never revised",
    "G3": "past stock returns are almost never revised",
    "G4": "past stock returns are almost never revised",
    "G5": "past stock returns are almost never revised",
    "G1": "past stock returns are almost never revised, but the industry groups use today's codes",
    "G2": "past stock returns are almost never revised, but the industry groups use today's codes",
    "G6": "past stock returns are almost never revised, but the industry groups use today's codes",
    "I1": "none known, the data are as they were known at the time",
    "E3": "the NFCI is re-estimated with later data",
}


# ----------------------------------------------------------------------------------------------
# Small tools

def inv3(A):
    """Inverse of many 3 by 3 matrices at once (cofactors over the determinant)."""
    a, b, c = A[..., 0, 0], A[..., 0, 1], A[..., 0, 2]
    d, e, f = A[..., 1, 0], A[..., 1, 1], A[..., 1, 2]
    g, h, i = A[..., 2, 0], A[..., 2, 1], A[..., 2, 2]
    out = np.empty_like(A)
    out[..., 0, 0] = e * i - f * h
    out[..., 1, 0] = -(d * i - f * g)
    out[..., 2, 0] = d * h - e * g
    out[..., 0, 1] = -(b * i - c * h)
    out[..., 1, 1] = a * i - c * g
    out[..., 2, 1] = -(a * h - b * g)
    out[..., 0, 2] = b * f - c * e
    out[..., 1, 2] = -(a * f - c * d)
    out[..., 2, 2] = a * e - b * d
    det = a * out[..., 0, 0] + b * out[..., 1, 0] + c * out[..., 2, 0]
    return out / det[..., None, None]


def adf_prefix(Y):
    """Prefix sums for the ADF regression dy_j = a + rho y_(j-1) + phi dy_(j-1), rows j >= 2.
    Y has shape (paths, n). Returns P_ZZ (paths, n+1, 3, 3), P_ZW (paths, n+1, 3), P_WW (paths, n+1),
    where P[k] sums rows 0 to k-1."""
    Y = np.atleast_2d(np.asarray(Y, float))
    p, n = Y.shape
    dy = np.full_like(Y, np.nan)
    dy[:, 1:] = np.diff(Y, axis=1)
    Z = np.zeros((p, n, 3))
    W = np.zeros((p, n))
    Z[:, 2:, 0] = 1.0
    Z[:, 2:, 1] = Y[:, 1:-1]
    Z[:, 2:, 2] = dy[:, 1:-1]
    W[:, 2:] = dy[:, 2:]
    zz = np.einsum("pni,pnj->pnij", Z, Z)
    zw = Z * W[:, :, None]
    pad = lambda C: np.concatenate([np.zeros((p, 1) + C.shape[2:]), np.cumsum(C, axis=1)], axis=1)
    return pad(zz), pad(zw), pad(W * W)


def bsadf_series(Y, w0):
    """Backward sup ADF statistic at every end point e (windows [s, e] at least w0 long, s from 0).
    Y has shape (paths, n). Returns (paths, n) with NaN before w0 - 1. Uses data up to e only."""
    Y = np.atleast_2d(np.asarray(Y, float))
    p, n = Y.shape
    PZZ, PZW, PWW = adf_prefix(Y)
    out = np.full((p, n), np.nan)
    for e in range(w0 - 1, n):
        s = np.arange(0, e - w0 + 2)
        A = PZZ[:, e + 1][:, None] - PZZ[:, s + 2]
        bv = PZW[:, e + 1][:, None] - PZW[:, s + 2]
        ww = PWW[:, e + 1][:, None] - PWW[:, s + 2]
        nobs = (e - s - 1)[None, :]
        inv = inv3(A)
        beta = np.einsum("psij,psj->psi", inv, bv)
        ssr = ww - np.einsum("psi,psi->ps", beta, bv)
        s2 = np.maximum(ssr, 1e-300) / (nobs - 3)
        t = beta[..., 1] / np.sqrt(np.maximum(s2 * inv[..., 1, 1], 1e-300))
        out[:, e] = np.nanmax(np.where(np.isfinite(t), t, -np.inf), axis=1)
    return out


_CV = {}


def bsadf_cv(nmax, w0, seed, paths=2000):
    """95 percent critical values of the BSADF statistic for every series length, from driftless random walks."""
    key = (nmax, w0, seed, paths)
    if key not in _CV:
        rng = np.random.default_rng(seed)
        Y = np.cumsum(rng.normal(size=(paths, nmax)), axis=1)
        st = bsadf_series(Y, w0)
        _CV[key] = np.nanquantile(st, 0.95, axis=0)  # index e: length e + 1
    return _CV[key]


_HPM = {}


def hp_last(c, lam):
    """One-sided Hodrick-Prescott trend: the last point of the filter on data up to now."""
    c = np.asarray(c, float)
    n = len(c)
    key = (n, lam)
    if key not in _HPM:
        D = np.zeros((n - 2, n))
        for i in range(n - 2):
            D[i, i:i + 3] = (1.0, -2.0, 1.0)
        _HPM[key] = np.eye(n) + lam * D.T @ D
    return float(np.linalg.solve(_HPM[key], c)[-1])


def runs(values):
    """Split an array with NaN into (start, stop) runs of finite values."""
    ok = np.isfinite(np.asarray(values, float))
    out, i, n = [], 0, len(ok)
    while i < n:
        if ok[i]:
            j = i
            while j < n and ok[j]:
                j += 1
            out.append((i, j))
            i = j
        else:
            i += 1
    return out


def flags_for(x, w0, lam, cv):
    """Real-time bubble flag (BSADF above its critical value) and the 2 standard deviation rule, per point."""
    x = np.asarray(x, float)
    n = len(x)
    stat = np.full(n, np.nan)
    fb = np.full(n, np.nan)
    f2 = np.full(n, np.nan)
    for a, b in runs(x):
        seg = x[a:b]
        if len(seg) < w0:
            continue
        st = bsadf_series(seg[None, :], w0)[0]
        gaps = []
        for e in range(w0 - 1, len(seg)):
            stat[a + e] = st[e]
            fb[a + e] = float(st[e] > cv[e])
            g = seg[e] - hp_last(seg[:e + 1], lam)
            if len(gaps) >= 8:
                f2[a + e] = float(g > 2 * np.std(gaps, ddof=1))
            gaps.append(g)
    return stat, fb, f2


def warn_counts(on, y):
    on = np.asarray(on, bool)
    y = np.asarray(y, float)
    return {"warnings": int(on.sum()), "hits": int((on & (y == 1)).sum()), "false_alarms": int((on & (y == 0)).sum())}


def logit_panel(tid, df, sig_m, sig_b, unit, block, lag, excl, kind="logit", flag_warn=False):
    """Pooled logit trial: method on sig_m, benchmark on sig_b (empty list: the base rate).
    df rows: unit, avail, known, y and signals. Fitted at each test date on rows known by then."""
    cols = sorted(set(sig_m) | set(sig_b))
    d = df.dropna(subset=cols + ["y"]).reset_index(drop=True)
    recs, fails = [], {"method": 0, "benchmark": 0}
    for T in sorted(d.loc[d["test"], "avail"].unique()):
        tr = train_asof(d, T)
        fc = rows_at(d, T)
        fc = fc[fc["test"]]
        if len(fc) == 0:
            continue
        base = float(tr["y"].mean()) if len(tr) else float("nan")
        if len(tr) < 20 or tr["y"].nunique() < 2:
            pm = pb = np.full(len(fc), base)
            fails["method"] += 1
            fails["benchmark"] += int(bool(sig_b))
        else:
            pa = fit_binary(tr["y"], tr[sig_m], kind)
            if pa is None:
                pm = np.full(len(fc), base)
                fails["method"] += 1
            else:
                pm = pred_binary(pa, fc[sig_m], kind)
            if sig_b:
                pb_ = fit_binary(tr["y"], tr[sig_b], kind)
                if pb_ is None:
                    pb = np.full(len(fc), base)
                    fails["benchmark"] += 1
                else:
                    pb = pred_binary(pb_, fc[sig_b], kind)
            else:
                pb = np.full(len(fc), base)
        for k, (_, r) in enumerate(fc.iterrows()):
            rec = {"unit": int(r[unit]), "y": float(r["y"]), "m": float(pm[k]), "b": float(pb[k]), "base": base}
            for extra in ("iso",) + tuple(cols):
                if extra in fc.columns:
                    rec[extra] = r[extra]
            recs.append(rec)
    LOGS2[tid] = recs
    main_mask = lambda x: ~x["unit"].isin(excl)
    s, dd = summarize(recs, brier, "unit", block, lag, main_mask)
    out = {"id": tid, "score": "Brier", **s, "fallback_dates": fails, **binary_extras(dd, main_mask)}
    part = dd[main_mask(dd)]
    out["auroc_signals"] = {c: auroc(part[c], part["y"]) for c in cols}  # each signal alone, described
    g = part.groupby("unit").agg(base=("base", "mean"), rate=("y", "mean"))
    out["base_rate_event_corr"] = float(g["base"].corr(g["rate"])) if len(g) > 2 else None  # described, see plan section 13
    if flag_warn:  # plan section 3.6: for a bubble flag, the warning is the flag
        out["warnings"] = warn_counts(part["fm"] == 1, part["y"])
        out["benchmark_warnings"] = warn_counts(part["fb"] == 1, part["y"])
        out["warning_rule"] = "the flag"
    else:
        out["warnings"] = warn_counts(part["m"] >= 2 * part["base"], part["y"])
        if sig_b:
            out["benchmark_warnings"] = warn_counts(part["b"] >= 2 * part["base"], part["y"])
        out["warning_rule"] = "a probability at least twice the base rate of the fitting data"
    return out, dd


# ----------------------------------------------------------------------------------------------
# Loaders

def load_french(raw):
    def lines(zn):
        z = zipfile.ZipFile(raw / zn)
        return z.read(z.namelist()[0]).decode("latin-1").splitlines()

    def block(t, h):
        cols = [c.strip() for c in t[h].split(",")[1:]]
        rows = []
        for l in t[h + 1:]:
            p = l.split(",")
            k = p[0].strip()
            if len(k) != 8 or not k.isdigit():
                break
            rows.append([k] + [float(v) for v in p[1:]])
        d = pd.DataFrame(rows, columns=["date"] + cols)
        d["date"] = pd.to_datetime(d["date"], format="%Y%m%d")
        return d.set_index("date")

    t = lines(FILES2["ff"])
    ff = block(t, next(i for i, l in enumerate(t) if l.startswith(",Mkt-RF")))
    mkt = (ff["Mkt-RF"] + ff["RF"]) / 100.0
    t = lines(FILES2["ind"])
    ind = block(t, next(i for i, l in enumerate(t) if "Average Value Weighted Returns -- Daily" in l) + 1)
    ind = ind.mask(ind <= -99.99) / 100.0
    return mkt, ind.reindex(mkt.index)


class Market:
    """The US market total return index (French daily data), month ends, the crash target."""

    def __init__(self, mkt, ind):
        self.r = mkt.to_numpy()
        self.d = mkt.index
        self.n = len(self.r)
        self.lp = np.log1p(self.r).cumsum()
        self.P = np.exp(self.lp - self.lp.max())
        ym = np.asarray(self.d.year * 12 + self.d.month - 1)
        self.ym = ym
        self.me = np.flatnonzero(np.r_[ym[1:] != ym[:-1], True])
        self.ind = ind
        cd = np.flatnonzero((self.d >= COVID[0]) & (self.d <= COVID[1]))
        self.covid = cd

    def event(self, i, h=252, drop=0.2):
        if i + h > self.n - 1:
            return None
        seg = self.P[i:i + h + 1]
        return float((seg / np.maximum.accumulate(seg)).min() <= 1 - drop)

    def covid_window(self, i, h=252):
        return bool(((self.covid > i) & (self.covid <= i + h)).any())

    def frame(self, start="1960-01"):
        """One row per month end: unit (month index), avail (day position), known, y, test flag, log volatility."""
        x = np.log1p(self.r)
        rows = []
        t0 = pd.Period(start).year * 12 + pd.Period(start).month - 1
        for i in self.me:
            if i < 62:
                continue
            y = self.event(i)
            rows.append({"unit": int(self.ym[i]), "avail": int(i), "known": int(i + 252), "y": y,
                         "test": bool(self.ym[i] >= t0 and y is not None), "covid": self.covid_window(i),
                         "logvol": float(np.log(np.std(x[i - 62:i + 1], ddof=1)))})
        df = pd.DataFrame(rows)
        df["y"] = pd.to_numeric(df["y"])
        return df

    def bears(self, start="1960-01-01", drop=0.2):
        """Falls of at least 20 percent from a peak: (peak, trough, recovery) positions, peak from start on."""
        P, out = self.P, []
        pk = int(np.searchsorted(self.d, pd.Timestamp(start)))
        j = pk + 1
        while j < self.n:
            if P[j] > P[pk]:
                pk = j
            elif P[j] <= (1 - drop) * P[pk]:
                rec = np.flatnonzero(P[j:] > P[pk])
                end = j + int(rec[0]) if rec.size else self.n
                tr = pk + 1 + int(np.argmin(P[pk + 1:end]))
                out.append((pk, tr, end))
                if end >= self.n:
                    break
                pk, j = end, end
            j += 1
        return out


def load_oecd(raw):
    d = pd.read_csv(raw / FILES2["oecd"], usecols=["REF_AREA", "FREQ", "MEASURE", "TIME_PERIOD", "OBS_VALUE"])
    d = d[(d["FREQ"] == "Q") & d["MEASURE"].isin(["RHP", "HPI_RPI"])].copy()
    d["q"] = [qi(s[:4], s[-1]) for s in d["TIME_PERIOD"]]
    out = {}
    for (c, m), g in d.groupby(["REF_AREA", "MEASURE"]):
        out.setdefault(c, {})[m] = g.set_index("q")["OBS_VALUE"].astype(float).sort_index()
    return out


def load_vintages(raw, key, prefix):
    d = pd.read_excel(raw / FILES2[key], sheet_name=0)
    d["q"] = [qi(*re.match(r"(\d{4}):Q(\d)", str(s)).groups()) for s in d["DATE"]]
    d = d.set_index("q")
    out = {}
    for c in d.columns:
        m = re.match(prefix + r"(\d\d)Q(\d)$", str(c))
        if m:
            yy = int(m.group(1))
            out[qi(1900 + yy if yy >= 65 else 2000 + yy, m.group(2))] = pd.to_numeric(d[c], errors="coerce")
    return out


def load_h15_bill(raw1):
    z = zipfile.ZipFile(raw1 / FILES1["h15"])
    xml = z.read("H15_data.xml").decode("utf-8", "ignore")
    i = xml.find('SERIES_NAME="RIFSGFSM03_N.M"')
    block = xml[i:xml.find("</kf:Series>", i)]
    ser = {}
    for v, y, m in re.findall(r'OBS_VALUE="([^"]*)" TIME_PERIOD="(\d{4})-(\d{2})-\d{2}"', block):
        try:
            ser[mi(y, m)] = float(v)
        except ValueError:
            pass
    q = {}
    for k, v in ser.items():
        q.setdefault(k // 3, []).append(v)  # month index // 3 is the quarter index
    return {k: float(np.mean(v)) for k, v in q.items() if len(v) == 3}


# ----------------------------------------------------------------------------------------------
# Family F: bubble tests

def family_f1(oecd):
    aggregates = {"EA", "EA17", "OECD", "EU", "EU27_2020"}
    countries = sorted(c for c, v in oecd.items() if c not in aggregates and "HPI_RPI" in v and "RHP" in v
                       and v["HPI_RPI"].index.min() <= qi(1995, 1))
    w0 = 29
    nmax = max(len(oecd[c]["HPI_RPI"]) for c in countries) + 2
    cv = bsadf_cv(nmax, w0, SEED + 1)
    rows, flagtab = [], {}
    for c in countries:
        pr = oecd[c]["HPI_RPI"]
        rhp = oecd[c]["RHP"]
        qs = np.arange(pr.index.min(), pr.index.max() + 1)
        x = np.log(pr.reindex(qs).to_numpy())
        stat, fb, f2 = flags_for(x, w0, 400000.0, cv)
        sig = pd.DataFrame({"stat": stat, "fm": fb, "fb": f2}, index=qs)
        flagtab[c] = sig
        for t in range(qs[0] + 1, qs[-1] + 2):
            q = t - 1  # latest known quarter at the end of quarter t
            if q not in sig.index or not np.isfinite(sig.at[q, "fm"]):
                continue
            path = [rhp.get(k, np.nan) for k in range(t - 1, t + 12)]
            y = None
            if np.all(np.isfinite(path)):
                seg = np.asarray(path)
                y = float((seg[1:] / np.maximum.accumulate(seg)[1:]).min() <= 0.9)
            rows.append({"unit": t, "iso": c, "avail": t, "known": t + 12, "y": y, "fm": sig.at[q, "fm"],
                         "fb": sig.at[q, "fb"], "test": bool(t >= qi(1985, 1) and y is not None)})
    df = pd.DataFrame(rows)
    df["y"] = pd.to_numeric(df["y"])
    excl = set(range(qi(2017, 2), qi(2020, 2) + 1))  # plan section 13: the bracket said 2017Q3, the rule gives 2017Q2
    out, dd = logit_panel("F1", df, ["fm"], ["fb"], "unit", 8, 11, excl, flag_warn=True)
    s2, _ = summarize([{**r, "b": r["base"]} for r in LOGS2["F1"]], brier, "unit", 8, 11, lambda x: ~x["unit"].isin(excl))
    out["second"] = {"against": "the base rate", **s2["main"], "p_boot": s2["p_boot"]}
    out["countries"] = countries
    out["min_window"] = w0
    out["busts"] = house_busts(oecd, countries, flagtab, pd.DataFrame(LOGS2["F1"]))
    out["excluded_quarters"] = [qlabel(min(excl)), qlabel(max(excl))]
    us = flagtab.get("USA")
    if us is not None:
        sub = us.loc[qi(2000, 1):qi(2007, 4)]
        out["us_2000_2007"] = {"first_flag": next((qlabel(int(q)) for q, v in sub["fm"].items() if v == 1), None),
                               "flag_quarters": int((sub["fm"] == 1).sum()),
                               "rule_quarters": int((sub["fb"] == 1).sum()),
                               "first_rule": next((qlabel(int(q)) for q, v in sub["fb"].items() if v == 1), None),
                               "quarters": int(len(sub))}
    return out


def house_busts(oecd, countries, flagtab, log):
    out = []
    for c in countries:
        rhp = oecd[c]["RHP"].dropna()
        qs = rhp.index.to_numpy()
        P = rhp.to_numpy()
        pk, j = 0, 1
        while j < len(P):
            if P[j] > P[pk]:
                pk = j
            elif P[j] <= 0.9 * P[pk]:
                rec = np.flatnonzero(P[j:] > P[pk])
                end = j + int(rec[0]) if rec.size else len(P)
                tr = pk + 1 + int(np.argmin(P[pk + 1:end]))
                peak_q = int(qs[pk])
                if peak_q >= qi(1985, 1):
                    sig = flagtab[c]
                    win = sig.loc[peak_q - 12:peak_q - 1]
                    fm_q = [int(q) for q, v in win["fm"].items() if v == 1]
                    fb_q = [int(q) for q, v in win["fb"].items() if v == 1]
                    w = log[(log["iso"] == c) & (log["unit"] >= peak_q - 4) & (log["unit"] <= peak_q - 1)]
                    out.append({"iso": c, "peak": qlabel(peak_q), "trough": qlabel(int(qs[tr])),
                                "fall": round(float(1 - P[tr] / P[pk]), 4),
                                "flag_before": bool(fm_q), "first_flag_lead_quarters": (peak_q - fm_q[0]) if fm_q else None,
                                "rule_before": bool(fb_q), "first_rule_lead_quarters": (peak_q - fb_q[0]) if fb_q else None,
                                "mean_prob_4q_before": round(float(w["m"].mean()), 4) if len(w) else None,
                                "mean_prob_benchmark_4q_before": round(float(w["b"].mean()), 4) if len(w) else None})
                if end >= len(P):
                    break
                pk, j = end, end
            j += 1
    return out


def family_f2(jst):
    j = jst.sort_values(["iso", "year"])
    w0 = 24
    years = np.arange(1870, 2021)
    cv = bsadf_cv(len(years) + 2, w0, SEED + 2)
    rows = []
    for c, g in j.groupby("iso"):
        g = g.set_index("year").reindex(years)
        dp = pd.to_numeric(g["eq_dp"], errors="coerce").to_numpy()
        if not np.isfinite(dp).any():
            continue
        x = np.where(dp > 0, -np.log(np.where(dp > 0, dp, 1.0)), np.nan)
        stat, fb, f2 = flags_for(x, w0, 1562.5, cv)
        cg = pd.to_numeric(g["eq_capgain"], errors="coerce").to_numpy()
        cpi = pd.to_numeric(g["cpi"], errors="coerce").to_numpy()
        cpi = np.where(cpi > 0, cpi, np.nan)
        infl = np.r_[np.nan, cpi[1:] / cpi[:-1] - 1]
        for k, y in enumerate(years):
            if not np.isfinite(fb[k]) or k + 3 >= len(years):
                continue
            yrs = range(y, y + 4)
            if any(v in WAR for v in yrs) or np.nanmax(np.r_[infl[k:k + 4], -1]) > 1.0:
                continue
            rel = [1.0]
            ok = True
            for h in range(1, 4):
                if not (np.isfinite(cg[k + h]) and np.isfinite(cpi[k + h]) and np.isfinite(cpi[k])):
                    ok = False
                    break
                rel.append(rel[-1] * (1 + cg[k + h]) / (cpi[k + h] / cpi[k + h - 1]))
            yv = None
            if ok:
                rel = np.asarray(rel)
                yv = float((rel[1:] / np.maximum.accumulate(rel)[1:]).min() <= 0.7)
            rows.append({"unit": int(y), "iso": c, "avail": int(y), "known": int(y + 3), "y": yv,
                         "fm": fb[k], "fb": f2[k], "test": bool(1985 <= y <= 2017 and yv is not None)})
    df = pd.DataFrame(rows)
    df["y"] = pd.to_numeric(df["y"])
    out, dd = logit_panel("F2", df, ["fm"], ["fb"], "unit", 3, 2, {2017}, flag_warn=True)
    s2, _ = summarize([{**r, "b": r["base"]} for r in LOGS2["F2"]], brier, "unit", 3, 2, lambda x: ~x["unit"].isin({2017}))
    out["second"] = {"against": "the base rate", **s2["main"], "p_boot": s2["p_boot"]}
    out["min_window"] = w0
    part = dd[dd["unit"] != 2017]
    out["flags"] = {"flagged": int((part["fm"] == 1).sum()), "flag_hits": int(((part["fm"] == 1) & (part["y"] == 1)).sum()),
                    "rule_flagged": int((part["fb"] == 1).sum()), "rule_hits": int(((part["fb"] == 1) & (part["y"] == 1)).sum()),
                    "events": int(part["y"].sum()), "n": int(len(part))}
    us = dd[(dd["iso"] == "USA")]
    out["us_flags"] = sorted(int(u) for u in us.loc[us["fm"] == 1, "unit"])
    out["crashes"] = stock_crashes(j, pd.DataFrame(LOGS2["F2"]), df)
    return out


def stock_crashes(j, log, rows):
    """Falls of at least 30 percent in the real stock price from a peak year from 1985 (described, not scored)."""
    out = []
    for c, g in j.groupby("iso"):
        g = g.set_index("year").sort_index()
        cg = pd.to_numeric(g["eq_capgain"], errors="coerce")
        cpi = pd.to_numeric(g["cpi"], errors="coerce").where(lambda v: v > 0)
        step = (1 + cg) / (cpi / cpi.shift(1))
        yrs = [y for y in range(1975, 2021) if y in step.index]
        if not yrs or step.loc[yrs[1:]].isna().any():
            continue
        P = np.cumprod(np.r_[1.0, step.loc[yrs[1:]].to_numpy()])
        pk, k = 0, 1
        while k < len(P):
            if P[k] > P[pk]:
                pk = k
            elif P[k] <= 0.7 * P[pk]:
                rec = np.flatnonzero(P[k:] > P[pk])
                end = k + int(rec[0]) if rec.size else len(P)
                tr = pk + 1 + int(np.argmin(P[pk + 1:end]))
                py = yrs[pk]
                if py >= 1985:
                    w = log[(log["iso"] == c) & (log["unit"] == py - 1)]
                    f = rows[(rows["iso"] == c) & (rows["unit"] >= py - 3) & (rows["unit"] <= py - 1)]
                    out.append({"iso": c, "peak": int(py), "trough": int(yrs[tr]), "fall": round(float(1 - P[tr] / P[pk]), 4),
                                "prob_year_before": round(float(w["m"].iloc[0]), 4) if len(w) else None,
                                "prob_benchmark_year_before": round(float(w["b"].iloc[0]), 4) if len(w) else None,
                                "flag_in_3_years_before": bool((f["fm"] == 1).any()), "rule_in_3_years_before": bool((f["fb"] == 1).any())})
                if end >= len(P):
                    break
                pk, k = end, end
            k += 1
    return out


# LPPLS (F3)

def lppls_window(y):
    from scipy import optimize
    L = len(y)
    t = np.arange(L, dtype=float)
    t2 = L - 1.0
    y = np.asarray(y, float) - y[0]
    tcs = t2 + np.linspace(1.0, 0.2 * L, 10)
    ms = np.round(np.arange(0.1, 0.95, 0.1), 2)
    ws = np.arange(6.0, 13.5, 1.0)
    TC, M, W = (v.ravel() for v in np.meshgrid(tcs, ms, ws, indexing="ij"))
    ldt = np.log(TC[:, None] - t[None, :])
    f = np.exp(M[:, None] * ldt)
    X = np.stack([np.ones_like(f), f, f * np.cos(W[:, None] * ldt), f * np.sin(W[:, None] * ldt)], axis=2)
    XtX = np.einsum("kli,klj->kij", X, X) + 1e-12 * np.eye(4)
    Xty = np.einsum("kli,l->ki", X, y)
    b = np.linalg.solve(XtX, Xty[..., None])[..., 0]
    sse = float(y @ y) - np.einsum("ki,ki->k", b, Xty)
    k = int(np.argmin(sse))

    def lin(p):
        tc, m, w = p
        ld = np.log(tc - t)
        fx = np.exp(m * ld)
        Xm = np.column_stack([np.ones(L), fx, fx * np.cos(w * ld), fx * np.sin(w * ld)])
        bb = np.linalg.lstsq(Xm, y, rcond=None)[0]
        r = y - Xm @ bb
        return float(r @ r), bb

    def obj(p):
        tc, m, w = p
        if not (t2 + 1.0 <= tc <= t2 + 0.2 * L and 0.1 <= m <= 0.9 and 6.0 <= w <= 13.0):
            return 1e18
        return lin(p)[0]

    p0 = np.array([TC[k], M[k], W[k]])
    best = (obj(p0), p0)
    try:
        r = optimize.minimize(obj, p0, method="Nelder-Mead", options={"maxiter": 200, "xatol": 1e-4, "fatol": 1e-12})
        if r.fun < best[0]:
            best = (float(r.fun), np.asarray(r.x))
    except Exception:
        pass
    tc, m, w = best[1]
    _, bb = lin(best[1])
    B, C = bb[1], math.hypot(bb[2], bb[3])
    D = m * abs(B) / (w * C) if C > 0 else float("inf")
    O = (w / math.pi) * math.log(tc / (tc - t2))
    return {"valid": bool(B < 0 and D >= 0.5 and O >= 2.5), "tc_ahead": float(tc - t2), "m": float(m), "w": float(w),
            "B": float(B), "D": float(D), "O": float(O)}


_LP = None


def _lppls_month(i):
    lp = _LP
    if i + 1 < 756:
        return i, np.nan
    v = 0
    for L in (126, 252, 378, 504, 630, 756):
        seg = lp[i - L + 1:i + 1]
        if len(seg) != L:
            raise LeakError("LPPLS window does not end at the forecast date")
        v += lppls_window(seg)["valid"]
    return i, v / 6.0


def lppls_signal(mk):
    global _LP
    _LP = mk.lp
    idx = [int(i) for i in mk.me if i + 1 >= 756]
    with multiprocessing.get_context("fork").Pool(max(1, min(4, os.cpu_count() or 1))) as pool:
        res = dict(pool.map(_lppls_month, idx, chunksize=8))
    return res


def family_f3(mk, base):
    sig = lppls_signal(mk)
    df = base.copy()
    df["lppls"] = df["avail"].map(sig)
    excl = set(df.loc[df["covid"], "unit"])
    out, dd = logit_panel("F3", df, ["lppls"], [], "unit", 24, 11, excl)
    out["signal_months"] = int(df["lppls"].notna().sum())
    out["signal_on_share"] = float((df["lppls"].dropna() > 0).mean())  # among months with a signal
    return out, df[["unit", "avail", "lppls"]]


# ----------------------------------------------------------------------------------------------
# Family G: stress signals from daily stock and bank returns

def g_signals(mk):
    """Per month end: banks Delta CoVaR change (G1), Granger share (G2), Kendall taus (G3)."""
    import statsmodels.api as sm
    from scipy import stats
    r = mk.r
    banks = mk.ind["Banks"].to_numpy()
    out = {}
    size = {}
    for k, i in enumerate(mk.me):
        if i < 503:
            continue
        rm, rb = r[i - 503:i + 1], banks[i - 503:i + 1]
        if not np.all(np.isfinite(rb)):
            continue
        try:
            res = sm.QuantReg(rm, sm.add_constant(rb)).fit(q=0.05, max_iter=5000)
            beta = float(res.params[1])
        except Exception:
            continue
        dcovar = beta * (np.quantile(rb, 0.05) - np.median(rb))
        size[k] = -dcovar
    for k, i in enumerate(mk.me):
        if k in size and (k - 12) in size:
            out.setdefault(int(i), {})["dcovar_chg"] = size[k] - size[k - 12]
        if k in size:
            out.setdefault(int(i), {})["dcovar_size"] = size[k]
    # monthly returns of the four financial industries
    ind = mk.ind[FIN4]
    mret = (1 + ind).groupby(mk.ym).prod(min_count=1) - 1
    nan_any = ind.isna().groupby(mk.ym).any()
    mret = mret.mask(nan_any)
    units = list(mret.index)
    M = mret.to_numpy()
    tcrit_cache = {}
    for k, i in enumerate(mk.me):
        u = int(mk.ym[i])
        pos = units.index(u)
        if pos < 35:
            continue
        W = M[pos - 35:pos + 1]
        if not np.all(np.isfinite(W)):
            continue
        links = 0
        for a in range(4):
            for b in range(4):
                if a == b:
                    continue
                yv = W[1:, b]
                X = np.column_stack([np.ones(35), W[:-1, b], W[:-1, a]])
                beta, *_ = np.linalg.lstsq(X, yv, rcond=None)
                e = yv - X @ beta
                s2 = float(e @ e) / (35 - 3)
                cov = s2 * np.linalg.inv(X.T @ X)
                tval = beta[2] / math.sqrt(cov[2, 2])
                p = 2 * stats.t.sf(abs(tval), 32)
                links += int(p < 0.05)
        out.setdefault(int(i), {})["granger"] = links / 12.0
    x = pd.Series(np.log1p(r))
    ac = x.rolling(62).corr(x.shift(1)).to_numpy()
    vr = x.rolling(63).var().to_numpy()
    tt = np.arange(442)
    for i in mk.me:
        if i < 503:
            continue
        a, v = ac[i - 441:i + 1], vr[i - 441:i + 1]
        if not (np.all(np.isfinite(a)) and np.all(np.isfinite(v))):
            continue
        out.setdefault(int(i), {})["tau_ac"] = float(stats.kendalltau(tt, a)[0])
        out[int(i)]["tau_var"] = float(stats.kendalltau(tt, v)[0])
    return out


def odds_before(recs, peaks_units, months=12):
    d = pd.DataFrame(recs)
    out = []
    for pu, label in peaks_units:
        w = d[(d["unit"] >= pu - months) & (d["unit"] <= pu - 1)]
        if len(w) == 0:
            continue
        warn = w[w["m"] >= 2 * w["base"]]
        out.append({"peak": label, "mean_method": round(float(w["m"].mean()), 4), "mean_benchmark": round(float(w["b"].mean()), 4),
                    "warned": bool(len(warn)), "lead_months": int(pu - warn["unit"].min()) if len(warn) else None})
    return out


def family_g13(mk, base, sig):
    df = base.copy()
    for c in ("dcovar_chg", "granger", "tau_ac", "tau_var", "dcovar_size"):
        df[c] = df["avail"].map(lambda i: sig.get(int(i), {}).get(c, np.nan))
    excl = set(df.loc[df["covid"], "unit"])
    out = []
    for tid, s in (("G1", ["dcovar_chg"]), ("G2", ["granger"]), ("G3", ["tau_ac", "tau_var"])):
        res, dd = logit_panel(tid, df, ["logvol"] + s, ["logvol"], "unit", 24, 11, excl)
        out.append(res)
    return out, df


def family_g4(mk):
    from scipy import stats, optimize
    r = mk.r * 100.0
    d = mk.d
    recs = []
    tests = {}
    for Y in range(1959, 2026):
        upto = int(np.searchsorted(d, pd.Timestamp(f"{Y + 1}-01-01")))
        past = r[:upto]
        guard([upto - 1], upto - 1, "tail fit input")
        fit = powerlaw_fit(-past[past < 0])
        N = len(past)
        q_pl = -fit["xmin"] * (0.001 * N / fit["ntail"]) ** (-1.0 / (fit["alpha"] - 1.0))
        q_hs = float(np.quantile(past, 0.001))
        nxt = np.flatnonzero(d.year == Y + 1)
        for k in nxt:
            recs.append({"unit": int(k), "y": float(r[k]), "m": float(q_pl), "b": q_hs, "year": Y + 1})
        tests[Y + 1] = {"alpha": round(fit["alpha"], 3), "xmin": round(fit["xmin"], 3), "q_power_law": round(float(q_pl), 3),
                        "q_history": round(q_hs, 3)}
    LOGS2["G4"] = recs
    excl = set(k for k in np.flatnonzero(d.year == 2020))
    main_mask = lambda x: ~x["unit"].isin(excl)
    s, dd = summarize(recs, lambda q, y: quantile_score(q, y, 0.001), "unit", 252, 5, main_mask)
    part = dd[main_mask(dd)]
    out = {"id": "G4", "score": "quantile score at 0.1 percent", **s, "fallback_dates": 0,
           "below_quantile": {"method": float((part["y"] < part["m"]).mean()), "benchmark": float((part["y"] < part["b"]).mean())},
           "fits": {k: tests[k] for k in (1960, 1988, 2008, 2009, 2026) if k in tests}}
    out["vuong"] = {}
    for label, end in (("to 2007", "2008-01-01"), ("to 2025", "2026-01-01")):
        upto = int(np.searchsorted(d, pd.Timestamp(end)))
        L = -r[:upto]
        L = L[L > 0]
        fit = powerlaw_fit(L)
        x = L[L >= fit["xmin"]]
        out["vuong"][label] = {"alpha": round(fit["alpha"], 3), "xmin": round(fit["xmin"], 3), "n_tail": int(len(x)),
                               **vuong_tests(x, fit["xmin"], fit["alpha"])}
    return out


def powerlaw_fit(L):
    """Clauset, Shalizi and Newman: tail start by the smallest KS distance, exponent by maximum likelihood.
    Candidates between the 90th and 99.5th percentile of the losses."""
    L = np.sort(np.asarray(L, float))[::-1]
    lo, hi = np.quantile(L, [0.90, 0.995])
    lx = np.log(L)
    S = np.cumsum(lx)
    best = None
    ks = np.flatnonzero((L >= lo) & (L <= hi))
    for k in ks:
        n = k + 1
        if n < 10:
            continue
        xmin = L[k]
        den = S[k] - n * math.log(xmin)
        if den <= 0:
            continue
        a = 1.0 + n / den
        emp = np.arange(1, n + 1) / n
        fit = (L[:n] / xmin) ** (-(a - 1.0))
        D = float(np.max(np.abs(emp - fit)))
        if best is None or D < best[0]:
            best = (D, xmin, a, n)
    return {"ks": best[0], "xmin": float(best[1]), "alpha": float(best[2]), "ntail": int(best[3])}


def vuong_tests(x, xmin, a):
    from scipy import stats, optimize
    x = np.asarray(x, float)
    lp_pl = math.log(a - 1) - math.log(xmin) - a * np.log(x / xmin)
    lx = np.log(x)

    def nll_ln(p):
        mu, sg = p
        if sg <= 0.01:
            return 1e18
        tail = stats.norm.sf((math.log(xmin) - mu) / sg)
        if tail <= 1e-300:
            return 1e18
        return -float(np.sum(stats.norm.logpdf((lx - mu) / sg) - np.log(x * sg) - math.log(tail)))

    r1 = optimize.minimize(nll_ln, [float(lx.mean()), float(lx.std() + 0.1)], method="Nelder-Mead", options={"maxiter": 4000})
    mu, sg = r1.x
    lp_ln = stats.norm.logpdf((lx - mu) / sg) - np.log(x * sg) - math.log(stats.norm.sf((math.log(xmin) - mu) / sg))

    def nll_se(p):
        lam, be = np.exp(p)
        v = np.log(be) + np.log(lam) + (be - 1) * lx - lam * (x ** be - xmin ** be)
        return -float(np.sum(v)) if np.all(np.isfinite(v)) else 1e18

    r2 = optimize.minimize(nll_se, [math.log(1.0 / x.mean()), 0.0], method="Nelder-Mead", options={"maxiter": 4000})
    lam, be = np.exp(r2.x)
    lp_se = np.log(be) + np.log(lam) + (be - 1) * lx - lam * (x ** be - xmin ** be)
    out = {}
    for name, lp in (("lognormal", lp_ln), ("stretched_exponential", lp_se)):
        l = lp_pl - lp
        R = float(l.sum())
        z = R / (math.sqrt(len(l)) * float(l.std()) + 1e-300)
        out[name] = {"R": round(R, 3), "p": round(float(2 * stats.norm.sf(abs(z))), 4),
                     "favours": "power law" if R > 0 else "the other"}
    return out


def family_g5(mk):
    r = mk.r * 100.0
    d = mk.d
    n = len(r)
    s2 = np.full(n, np.nan)
    s2[1] = r[0] ** 2  # the first scale uses only the first day, known before day 1
    for k in range(2, n):
        s2[k] = 0.94 * s2[k - 1] + 0.06 * r[k - 1] ** 2
    sc = np.abs(r) / np.sqrt(s2)
    start = int(np.searchsorted(d, pd.Timestamp("1960-01-04")))
    a = 0.2
    kfix = math.ceil(0.8 * 1251)
    recs = []
    for k in range(start, n):
        cal = sc[k - 1250:k]
        if len(cal) != 1250 or not np.all(np.isfinite(cal)):
            raise LeakError("calibration window")
        srt = np.sort(cal)
        hb = srt[kfix - 1] * math.sqrt(s2[k])
        lev = 1 - a
        if lev >= 1:
            qa = srt[-1]
        elif lev <= 0:
            qa = 0.0
        else:
            qa = float(np.quantile(srt, lev, method="higher"))
        hm = qa * math.sqrt(s2[k])
        y = r[k]
        miss = float(abs(y) > hm)
        recs.append({"unit": k, "y": float(y), "lo": -hm, "hi": hm, "blo": -hb, "bhi": hb})
        a = a + 0.005 * (0.2 - miss)
    LOGS2["G5"] = recs
    df = pd.DataFrame(recs)
    excl = set(np.flatnonzero(d.year == 2020))
    df["lm"] = interval_score(df["lo"], df["hi"], df["y"])
    df["lb"] = interval_score(df["blo"], df["bhi"], df["y"])
    out = {"id": "G5", "score": "interval score (80 percent ranges)", "fallback_dates": 0}
    for tag, part in (("main", df[~df["unit"].isin(excl)]), ("all", df)):
        sk = 1 - part["lm"].mean() / part["lb"].mean()
        out[tag] = {"n": int(len(part)), "periods": int(len(part)), "loss_method": float(part["lm"].mean()),
                    "loss_benchmark": float(part["lb"].mean()), "skill": float(sk)}
        if tag == "main":
            gain = (part["lb"] - part["lm"]).to_numpy()
            out["p_boot"] = block_boot_p(gain, 252)
            out["dm_t"], out["dm_p"] = dm_test(gain, 5)
    inside_m = (df["y"] >= df["lo"]) & (df["y"] <= df["hi"])
    inside_b = (df["y"] >= df["blo"]) & (df["y"] <= df["bhi"])
    dd = d[df["unit"].to_numpy()]
    win = {"October 1987": (dd >= "1987-10-01") & (dd <= "1987-10-31"),
           "September 2008 to March 2009": (dd >= "2008-09-01") & (dd <= "2009-03-31"),
           "2020": dd.year == 2020, "2022": dd.year == 2022}
    out["coverage"] = {"all": {"method": float(inside_m.mean()), "benchmark": float(inside_b.mean())}}
    for k, m in win.items():
        m = np.asarray(m)
        out["coverage"][k] = {"method": float(inside_m[m].mean()), "benchmark": float(inside_b[m].mean()), "days": int(m.sum())}

    def longest(miss):
        best = cur = 0
        for v in miss:
            cur = cur + 1 if v else 0
            best = max(best, cur)
        return best

    out["longest_miss_run"] = {"method": longest(~inside_m.to_numpy()), "benchmark": longest(~inside_b.to_numpy())}
    out["mean_width"] = {"method": float((df["hi"] - df["lo"]).mean()), "benchmark": float((df["bhi"] - df["blo"]).mean())}
    return out


def family_g6(mk, eps):
    from scipy import stats
    r = mk.r
    ind = mk.ind
    recs, per = [], []
    for e, (pk, tr, _) in enumerate(eps):
        if pk < 251:
            continue
        pre = slice(pk - 251, pk + 1)
        rm = r[pre]
        worst = rm <= np.quantile(rm, 0.05)
        Rm = float(np.prod(1 + r[pk + 1:tr + 1]) - 1)
        label = str(mk.d[pk].date())
        ms, bs, ys = [], [], []
        for c in ind.columns:
            ri = ind[c].to_numpy()
            a, b = ri[pre], ri[pk + 1:tr + 1]
            if not (np.all(np.isfinite(a)) and np.all(np.isfinite(b))):
                continue
            beta = float(np.cov(a, rm)[0, 1] / np.var(rm, ddof=1))
            tb = float(a[worst].mean() / rm[worst].mean())
            Ri = float(np.prod(1 + b) - 1)
            recs.append({"unit": e, "episode": label, "industry": c, "y": 100 * Ri, "m": 100 * tb * Rm, "b": 100 * beta * Rm})
            ms.append(tb * Rm)  # the forecasts, so a positive rank correlation means the forecast ranked the industries well
            bs.append(beta * Rm)
            ys.append(Ri)
        per.append({"peak": label, "trough": str(mk.d[tr].date()), "market_return": round(100 * Rm, 1), "industries": len(ys),
                    "rank_corr_tail_beta": round(float(stats.spearmanr(ms, ys)[0]), 3) if len(ys) > 2 else None,
                    "rank_corr_beta": round(float(stats.spearmanr(bs, ys)[0]), 3) if len(ys) > 2 else None})
    LOGS2["G6"] = recs
    covid_e = {i for i, (pk, tr, _) in enumerate(eps) if str(mk.d[pk].date()).startswith("2020-02")}
    main_mask = lambda x: ~x["unit"].isin(covid_e)
    s, dd = summarize(recs, sqerr, "unit", 1, 0, main_mask)
    return {"id": "G6", "score": "squared error", **s, "fallback_dates": 0, "episodes": per}


# ----------------------------------------------------------------------------------------------
# Family H: recession depth after credit booms (MM-253)

def family_h1(jst):
    rows = []
    for c, g in jst.sort_values(["iso", "year"]).groupby("iso"):
        g = g.set_index("year")
        yrs = list(g.index)
        y = np.log(pd.to_numeric(g["rgdpbarro"], errors="coerce").where(lambda s: s > 0))
        ratio = 100 * pd.to_numeric(g["tloans"], errors="coerce") / pd.to_numeric(g["gdp"], errors="coerce").where(lambda s: s > 0)
        cpi = pd.to_numeric(g["cpi"], errors="coerce").where(lambda s: s > 0)
        infl = cpi / cpi.shift(1) - 1
        crisis = pd.to_numeric(g["crisisJST"], errors="coerce").fillna(0)
        peaks, troughs = [], []
        for t in yrs[1:-1]:
            a, b, cc = y.get(t - 1), y.get(t), y.get(t + 1)
            if any(pd.isna(v) for v in (a, b, cc)):
                continue
            if b > a and b > cc:
                peaks.append(t)
            if b < a and b <= cc:
                troughs.append(t)
        for t in peaks:
            if t + 5 > 2020:
                continue
            prev = [u for u in troughs if u < t]
            if not prev:
                continue
            tr = prev[-1]
            yrs6 = range(t, t + 6)
            if any(v in WAR for v in yrs6) or any(pd.isna(y.get(v)) for v in yrs6):
                continue
            if np.nanmax([infl.get(v, np.nan) for v in yrs6] + [-1]) > 1.0:
                continue
            if pd.isna(ratio.get(t)) or pd.isna(ratio.get(tr)):
                continue
            x = (ratio[t] - ratio[tr]) / (t - tr)
            f = float(crisis.loc[t - 2:t + 1].max() > 0)
            rows.append({"unit": t + 1, "iso": c, "peak": t, "avail": t + 1, "known": t + 5,
                         "y": 100 * (y[t + 5] - y[t]), "d1": 100 * (y[t + 1] - y[t]), "f": f, "x": float(x),
                         "test": bool(1984 <= t <= 2014)})
    df = pd.DataFrame(rows)
    recs, sec, fails = [], [], 0
    for T in sorted(df.loc[df["test"], "avail"].unique()):
        tr = train_asof(df, T)
        fc = rows_at(df, T)
        fc = fc[fc["test"]]
        if len(tr) < 10:
            fails += 1
            bm = bb = np.full(len(fc), tr["y"].mean())
        else:
            bm = lin_pred(ols_fit(tr["y"].to_numpy(), tr[["d1", "f", "x"]].to_numpy()), fc[["d1", "f", "x"]].to_numpy())
            bb = lin_pred(ols_fit(tr["y"].to_numpy(), tr[["d1"]].to_numpy()), fc[["d1"]].to_numpy())
        for k, (_, r) in enumerate(fc.iterrows()):
            recs.append({"unit": int(T), "iso": r["iso"], "y": float(r["y"]), "m": float(bm[k]), "b": float(bb[k]),
                         "crisis": r["f"], "excess_credit": r["x"], "first_year": r["d1"]})
            sec.append({"unit": int(T), "y": float(r["y"]), "m": float(bm[k]), "b": float(tr["y"].mean())})
    LOGS2["H1"] = recs
    allm = lambda x: x["unit"] > 0
    s, dd = summarize(recs, sqerr, "unit", 3, 2, allm)
    s2, _ = summarize(sec, sqerr, "unit", 3, 2, allm)
    return {"id": "H1", "score": "squared error", **s, "fallback_dates": fails,
            "r2_oos": float(1 - dd["lm"].sum() / dd["lb"].sum()), "peaks": int(len(dd)),
            "financial_peaks": int(sum(1 for r in recs if r["crisis"] == 1)),
            "second": {"against": "the plain mean of past five-year paths", **s2["main"], "p_boot": s2["p_boot"]}}


# ----------------------------------------------------------------------------------------------
# Family I: a Bayesian VAR on data as first published (MM-108)

def minnesota_bvar(Ymat, p=4, lam1=0.2, lam2=0.5, delta=(0.0, 1.0, 1.0)):
    """Equation by equation posterior mean. Ymat: (T, k). Returns coefficient matrix (1 + k p, k)."""
    T, k = Ymat.shape
    X = np.ones((T - p, 1 + k * p))
    for l in range(1, p + 1):
        X[:, 1 + (l - 1) * k:1 + l * k] = Ymat[p - l:T - l]
    Yd = Ymat[p:]
    sig = np.empty(k)
    for j in range(k):
        Xa = np.column_stack([np.ones(T - p)] + [Ymat[p - l:T - l, j] for l in range(1, p + 1)])
        bj = np.linalg.lstsq(Xa, Yd[:, j], rcond=None)[0]
        e = Yd[:, j] - Xa @ bj
        sig[j] = math.sqrt(float(e @ e) / max(1, (T - p - p - 1)))
    B = np.zeros((1 + k * p, k))
    for j in range(k):
        b0 = np.zeros(1 + k * p)
        v0 = np.empty(1 + k * p)
        v0[0] = (100 * sig[j]) ** 2
        for l in range(1, p + 1):
            for i in range(k):
                pos = 1 + (l - 1) * k + i
                sd = lam1 / l if i == j else lam1 * lam2 * sig[j] / (l * sig[i])
                v0[pos] = sd ** 2
        b0[1 + j] = delta[j]
        A = X.T @ X / sig[j] ** 2 + np.diag(1 / v0)
        rhs = X.T @ Yd[:, j] / sig[j] ** 2 + b0 / v0
        B[:, j] = np.linalg.solve(A, rhs)
    return B


def var_forecast(B, hist, steps, p=4):
    k = hist.shape[1]
    h = [row.copy() for row in hist[-p:]]
    out = []
    for _ in range(steps):
        x = np.r_[1.0, np.concatenate([h[-l] for l in range(1, p + 1)])]
        nxt = x @ B
        out.append(nxt)
        h.append(nxt)
    return np.asarray(out)


def ar_forecast(series, steps, p=4):
    s = np.asarray(series, float)
    T = len(s)
    X = np.column_stack([np.ones(T - p)] + [s[p - l:T - l] for l in range(1, p + 1)])
    b = np.linalg.lstsq(X, s[p:], rcond=None)[0]
    h = list(s[-p:])
    out = []
    for _ in range(steps):
        v = b[0] + sum(b[l] * h[-l] for l in range(1, p + 1))
        out.append(v)
        h.append(v)
    return np.asarray(out)


def family_i1(raw, raw1, first):
    yv = load_vintages(raw, "rout_v", "ROUTPUT")
    pv = load_vintages(raw, "p_v", "P")
    bill = load_h15_bill(raw1)
    recs, rec1, rec4, rw = [], [], [], []
    start = qi(1960, 1)
    for s in sorted(yv):
        if s < qi(1985, 1) or s not in pv:
            continue
        if not all((s + h) in first for h in range(4)):
            continue
        guard([s], s, "vintage date")
        Y = yv[s].dropna()
        Pp = pv[s].dropna()
        last = int(min(Y.index.max(), Pp.index.max(), s - 1))
        qs = np.arange(start, last + 1)
        if not all(q in bill for q in qs) or Y.index.min() > start - 1:
            continue
        g = 400 * np.diff(np.log(Y.reindex(np.arange(start - 1, last + 1)).to_numpy()))
        pi = 400 * np.diff(np.log(Pp.reindex(np.arange(start - 1, last + 1)).to_numpy()))
        i3 = np.array([bill[q] for q in qs])
        Ym = np.column_stack([g, pi, i3])
        if not np.all(np.isfinite(Ym)):
            continue
        steps = (s + 3) - last
        B = minnesota_bvar(Ym)
        fv = var_forecast(B, Ym, steps)[:, 0][-4:]
        fa = ar_forecast(g, steps)[-4:]
        out = np.array([first[s + h] for h in range(4)])
        recs.append({"unit": s, "y": 0.0, "m": float(np.mean((fv - out) ** 2)), "b": float(np.mean((fa - out) ** 2)),
                     "bvar_h1": fv[0], "ar_h1": fa[0], "bvar_h4": fv[3], "ar_h4": fa[3], "rw": g[-1],
                     "rw_mean_sq_error": float(np.mean((g[-1] - out) ** 2)), "out_h1": out[0], "out_h4": out[3]})
        rec1.append({"unit": s, "y": out[0], "m": fv[0], "b": fa[0]})
        rec4.append({"unit": s, "y": out[3], "m": fv[3], "b": fa[3]})
        rw.append({"unit": s, "y": 0.0, "m": float(np.mean((fv - out) ** 2)), "b": float(np.mean((g[-1] - out) ** 2))})
    LOGS2["I1"] = recs
    excl = set(range(qi(2019, 2), qi(2020, 4) + 1))
    main_mask = lambda x: ~x["unit"].isin(excl)
    ident = lambda f, y: np.asarray(f, float)  # the stored m and b are already the mean squared errors
    s, dd = summarize(recs, ident, "unit", 8, 3, main_mask)
    s1, _ = summarize(rec1, sqerr, "unit", 8, 0, main_mask)
    s4, _ = summarize(rec4, sqerr, "unit", 8, 3, main_mask)
    sr, _ = summarize(rw, ident, "unit", 8, 3, main_mask)
    return {"id": "I1", "score": "squared error, mean of 1 to 4 quarters ahead", **s, "fallback_dates": 0,
            "horizon_1": {**s1["main"], "p_boot": s1["p_boot"]}, "horizon_4": {**s4["main"], "p_boot": s4["p_boot"]},
            "against_random_walk": {**sr["main"], "p_boot": sr["p_boot"]}}


# ----------------------------------------------------------------------------------------------
# Trial E3: growth at risk against an AR(1)-GARCH(1,1) benchmark

def argarch_fit(x):
    from scipy import optimize
    from scipy.signal import lfilter
    x = np.asarray(x, float)
    X = np.column_stack([np.ones(len(x) - 1), x[:-1]])
    c0, ph0 = np.linalg.lstsq(X, x[1:], rcond=None)[0]
    v0 = float(np.var(x[1:] - X @ np.array([c0, ph0])))

    def resid(c, ph):
        return x[1:] - c - ph * x[:-1]

    def nll(th):
        c, ph, w, a, b = th
        if w <= 0 or a < 0 or b < 0 or a + b >= 1.5 or abs(ph) >= 1.5:  # wide box only, stationarity is checked after the fit
            return 1e10
        e = resid(c, ph)
        u = np.empty(len(e))
        u[0] = np.var(e)
        u[1:] = w + a * e[:-1] ** 2
        h = lfilter([1.0], [1.0, -b], u)
        if np.any(h <= 0):
            return 1e10
        return 0.5 * float(np.sum(np.log(2 * np.pi * h) + e ** 2 / h))

    best = None
    for a0, b0 in ((0.1, 0.8), (0.05, 0.9), (0.2, 0.6)):
        r = optimize.minimize(nll, (c0, ph0, v0 * (1 - a0 - b0), a0, b0), method="Nelder-Mead",
                              options={"maxiter": 8000, "xatol": 1e-7, "fatol": 1e-9})
        if best is None or r.fun < best.fun:
            best = r
    if best is None or best.fun >= 1e9:
        return None
    return best.x


def argarch_q05_mean4(x, th):
    c, ph, w, a, b = th
    x = np.asarray(x, float)
    e = x[1:] - c - ph * x[:-1]
    h = np.var(e)
    for k in range(1, len(e)):
        h = w + a * e[k - 1] ** 2 + b * h
    hs = [w + a * e[-1] ** 2 + b * h]
    for _ in range(3):
        hs.append(w + (a + b) * hs[-1])
    m, last = [], x[-1]
    for _ in range(4):
        last = c + ph * last
        m.append(last)
    var_sum = sum((sum(ph ** j for j in range(0, 4 - k))) ** 2 * hs[k] for k in range(4))
    return float(np.mean(m) - 1.645 * math.sqrt(var_sum / 16.0))


def trial_e3(raw1, first):
    n = pd.read_csv(raw1 / FILES1["nfci"])
    n["d"] = pd.to_datetime(n["Friday_of_Week"], format="%m/%d/%Y")
    nq = n.groupby(n["d"].dt.year * 4 + (n["d"].dt.month - 1) // 3)["NFCI"].mean().to_dict()
    rows = []
    for t in sorted(first):
        if all((t + k) in first for k in range(1, 5)):
            rows.append({"t": t, "y": float(np.mean([first[t + k] for k in range(1, 5)])), "g": first[t],
                         "nf": nq.get(t, np.nan), "avail": t + 1, "known": t + 5})
    df = pd.DataFrame(rows)
    sub = df[df["t"] >= qi(1971, 1)].dropna(subset=["nf"])
    last = max(first)
    tests = [t for t in sub["t"] if qi(1985, 1) <= t and t + 4 <= last]
    excl = set(range(qi(2019, 1), qi(2020, 3) + 1))
    recs, fails = [], {"qr": 0, "argarch": 0, "nonstationary": 0}
    series = sorted(first)
    for t in tests:
        T = t + 1
        tr = train_asof(sub, T)
        fc = rows_at(sub, T)
        y = float(fc["y"].iloc[0])
        q_emp = float(np.quantile(tr["y"], 0.05))
        p1 = qr_fit(tr["y"], tr[["g", "nf"]])
        q1 = q_emp if p1 is None else float(lin_pred(p1, fc[["g", "nf"]])[0])
        fails["qr"] += int(p1 is None)
        hist = [first[q] for q in series if q <= t]
        guard([q + 1 for q in series if q <= t], T, "AR-GARCH input")
        th = argarch_fit(hist)
        if th is not None and (abs(th[1]) >= 1 or th[3] + th[4] >= 1):
            fails["nonstationary"] += 1
            th = None
        elif th is None:
            fails["argarch"] += 1
        if th is None:
            qg = float(np.mean(hist) - 1.645 * np.std(hist) / 2)
        else:
            qg = argarch_q05_mean4(hist, th)
        recs.append({"unit": t, "y": y, "m": q1, "b": qg})
    LOGS2["E3"] = recs
    main_mask = lambda d: ~d["unit"].isin(excl)
    s, d = summarize(recs, quantile_score, "unit", 8, 3, main_mask)
    part = d[main_mask(d)]
    return {"id": "E3", "score": "quantile score at 5 percent", **s, "fallback_dates": sum(fails.values()),
            "fallbacks": fails,
            "below_quantile": {"method": float((part["y"] < part["m"]).mean()), "benchmark": float((part["y"] < part["b"]).mean())}}


# ----------------------------------------------------------------------------------------------
# Event checks (described, not scored)

def pct_rank(hist, v):
    hist = np.asarray([h for h in hist if np.isfinite(h)], float)
    if not len(hist) or not np.isfinite(v):
        return None
    return round(float((hist <= v).mean()), 3)


def event_banks_2023(mk, gdf, f3df):
    out = {"months": []}
    d = gdf.merge(f3df[["avail", "lppls"]], on="avail", how="left")
    probs = {}
    for tid in ("G1", "G2", "G3", "F3"):
        lg = pd.DataFrame(LOGS2[tid]).set_index("unit")
        probs[tid] = lg
    for u in range(mi(2022, 1), mi(2023, 2) + 1):
        row = d[d["unit"] == u]
        if row.empty:
            continue
        row = row.iloc[0]
        hist = d[d["unit"] <= u]
        rec = {"month": mlabel(u)}
        for c in ("dcovar_size", "dcovar_chg", "granger", "tau_ac", "tau_var", "lppls"):
            rec[c + "_pct"] = pct_rank(hist[c].to_numpy(), row[c])
        for tid, lg in probs.items():
            if u in lg.index:
                r = lg.loc[u]
                rec[tid + "_prob"] = round(float(r["m"]), 4)
                rec[tid + "_warn"] = bool(r["m"] >= 2 * r["base"])
        out["months"].append(rec)
    b = mk.ind["Banks"]
    idx = (1 + b.fillna(0)).cumprod()
    mkt = pd.Series(mk.P, index=mk.d)
    jf = (idx.index >= "2023-01-01") & (idx.index <= "2023-02-28")
    mm = (idx.index >= "2023-03-01") & (idx.index <= "2023-05-31")
    pk = idx[jf].idxmax()
    lo = idx[mm].idxmin()
    out["banks_fall"] = {"from": str(pk.date()), "to": str(lo.date()), "banks": round(float(idx[lo] / idx[pk] - 1), 4),
                         "market": round(float(mkt[lo] / mkt[pk] - 1), 4)}
    out["any_warning"] = {tid: any(m.get(tid + "_warn") for m in out["months"]) for tid in probs}
    return out


def event_gilts_2022(raw):
    from scipy import stats
    z = zipfile.ZipFile(raw / FILES2["boe"])
    parts = []
    for name in sorted(z.namelist()):
        if not re.search(r"(\d{4}) to (\d{4}|present)", name):
            continue
        book = pd.ExcelFile(io.BytesIO(z.read(name)))
        sheet = next(sh for sh in book.sheet_names if sh.lower().startswith("4.") and "spot curve" in sh.lower())
        x = book.parse(sheet, header=None)
        mats = x.iloc[3, 1:].to_numpy()
        col = 1 + int(np.flatnonzero(np.isclose(pd.to_numeric(mats, errors="coerce"), 20.0))[0])
        d = x.iloc[5:, [0, col]].copy()
        d.columns = ["date", "y20"]
        d["date"] = pd.to_datetime(d["date"], errors="coerce")
        d["y20"] = pd.to_numeric(d["y20"], errors="coerce")
        parts.append(d.dropna())
    s = pd.concat(parts).drop_duplicates("date").sort_values("date").set_index("date")["y20"]
    s = s[s.index <= "2022-08-31"]
    dy = s.diff().dropna() * 100  # basis points
    ac = dy.rolling(62).corr(dy.shift(1))
    vr = dy.rolling(63).var()
    vol = dy.rolling(63).std()
    ym = s.index.year * 12 + s.index.month - 1
    me = np.flatnonzero(np.r_[ym[1:] != ym[:-1], True])
    rows = []
    for i in me:
        dt = s.index[i]
        if dt < pd.Timestamp("1985-01-01"):
            continue
        k = dy.index.get_indexer([dt])[0]
        a, v = ac.iloc[max(0, k - 441):k + 1].to_numpy(), vr.iloc[max(0, k - 441):k + 1].to_numpy()
        ok = k >= 441 and np.all(np.isfinite(a)) and np.all(np.isfinite(v))
        prev = s[s.index <= dt - pd.DateOffset(years=1)]
        rows.append({"date": dt, "vol63": float(vol.iloc[k]), "chg12": float(s.iloc[i] - prev.iloc[-1]) if len(prev) else np.nan,
                     "tau_ac": float(stats.kendalltau(np.arange(442), a)[0]) if ok else np.nan,
                     "tau_var": float(stats.kendalltau(np.arange(442), v)[0]) if ok else np.nan})
    df = pd.DataFrame(rows)
    last = df.iloc[-1]
    return {"date": str(last["date"].date()), "yield_20y": round(float(s.iloc[-1]), 3),
            "vol63_bp": round(float(last["vol63"]), 2), "vol63_pct": pct_rank(df["vol63"], last["vol63"]),
            "chg12_pp": round(float(last["chg12"]), 3), "chg12_pct": pct_rank(df["chg12"], last["chg12"]),
            "tau_ac": round(float(last["tau_ac"]), 3), "tau_ac_pct": pct_rank(df["tau_ac"], last["tau_ac"]),
            "tau_var": round(float(last["tau_var"]), 3), "tau_var_pct": pct_rank(df["tau_var"], last["tau_var"]),
            "month_ends": int(len(df)), "first_month_end": str(df["date"].iloc[0].date()),
            "data_from": str(s.index[0].date())}


# ----------------------------------------------------------------------------------------------
# Self-checks of the new tools

def self_checks2():
    rng = np.random.default_rng(SEED + 7)
    out = {}
    w0 = 24
    cv = bsadf_cv(130, w0, SEED + 3, paths=1000)
    Y = np.cumsum(rng.normal(size=(400, 120)), axis=1)
    st = bsadf_series(Y, w0)[:, -1]
    rate = float((st > cv[119]).mean())
    ex = np.cumsum(rng.normal(size=90))
    yv = list(ex)
    lvl = 10.0
    for _ in range(30):
        lvl = 1.06 * lvl + rng.normal()
        yv.append(ex[-1] + lvl)
    st2 = bsadf_series(np.asarray(yv)[None, :], w0)[0, -1]
    out["bsadf"] = {"ok": 0.02 <= rate <= 0.09 and st2 > cv[119],
                    "what": f"random walks are flagged at the end {rate:.1%} of the time, and an explosive path is flagged"}
    L = 504
    t = np.arange(L, dtype=float)
    tc = L - 1 + 30
    ld = np.log(tc - t)
    f = np.exp(0.5 * ld)
    yl = 5 - 0.05 * f + 0.004 * f * np.cos(8 * ld) + rng.normal(0, 0.002, L)
    fit = lppls_window(yl)
    out["lppls"] = {"ok": fit["valid"] and abs(fit["tc_ahead"] - 30) <= 0.05 * L,
                    "what": f"a made-up bubble path ending 30 days ahead is found (fit: {fit['tc_ahead']:.0f} days ahead)"}
    body = rng.uniform(0.01, 1.0, 20000)
    tail = (1 - rng.random(20000)) ** (-1 / 2.0)  # Pareto with pdf exponent 3, xmin 1
    pf = powerlaw_fit(np.r_[body, tail])
    out["powerlaw"] = {"ok": 2.7 <= pf["alpha"] <= 3.3, "what": f"a Pareto tail with exponent 3 is found ({pf['alpha']:.2f})"}
    from scipy import stats
    hit = false = 0
    for _ in range(100):
        a = rng.normal(size=37)
        b = np.r_[0, 0.6 * a[:-1]] + rng.normal(size=37) * 0.6
        c = rng.normal(size=37)
        for xx, yy, key in ((a, b, "hit"), (c, b, "false")):
            X = np.column_stack([np.ones(36), yy[:-1], xx[:-1]])
            beta = np.linalg.lstsq(X, yy[1:], rcond=None)[0]
            e = yy[1:] - X @ beta
            se = math.sqrt(float(e @ e) / 33 * np.linalg.inv(X.T @ X)[2, 2])
            p = 2 * stats.t.sf(abs(beta[2] / se), 33)
            if key == "hit":
                hit += p < 0.05
            else:
                false += p < 0.05
    out["granger"] = {"ok": hit >= 70 and false <= 12, "what": f"a real lead is found in {hit} of 100 draws, a false one in {false}"}
    n_ = 3000
    x = np.empty(n_)
    h, e, prev = 0.2 / (1 - 0.9), 0.0, 2.0
    for k in range(n_):
        h = 0.2 + 0.1 * e ** 2 + 0.8 * h if k else h
        e = math.sqrt(h) * rng.normal()
        prev = 1.0 + 0.5 * prev + e
        x[k] = prev
    th = argarch_fit(x)
    out["argarch"] = {"ok": th is not None and abs(th[1] - 0.5) < 0.08 and abs(th[3] + th[4] - 0.9) < 0.08,
                      "what": "a simulated AR(1)-GARCH(1,1) path is recovered"}
    Ym = np.cumsum(rng.normal(size=(200, 3)), axis=0) * 0.1 + rng.normal(size=(200, 3))
    Bt = minnesota_bvar(Ym, lam1=1e-6)
    Bl = minnesota_bvar(Ym, lam1=1e6, lam2=1.0)
    Xo = np.ones((196, 13))
    for l in range(1, 5):
        Xo[:, 1 + (l - 1) * 3:1 + l * 3] = Ym[4 - l:200 - l]
    Bo = np.linalg.lstsq(Xo, Ym[4:], rcond=None)[0]
    prior = np.zeros((13, 3))
    prior[1 + 1, 1] = 1.0
    prior[1 + 2, 2] = 1.0
    out["bvar"] = {"ok": np.allclose(Bt[1:], prior[1:], atol=1e-3) and np.allclose(Bl, Bo, atol=1e-3),
                   "what": "a tight prior gives the prior mean and a loose prior gives least squares"}
    caught = False
    try:
        guard([501], 500, "planted daily value")
    except LeakError:
        caught = True
    caught2 = False
    try:
        _lppls_check_window()
    except LeakError:
        caught2 = True
    out["leak_daily"] = {"ok": caught and caught2, "what": "a planted future daily value and a window past the forecast date raise errors"}
    return out


def _lppls_check_window():
    lp = np.arange(100, dtype=float)
    i, L = 50, 60
    seg = lp[i - L + 1:i + 2]  # one day too many on purpose
    if len(seg) != L:
        raise LeakError("window does not end at the forecast date")


# ----------------------------------------------------------------------------------------------
# Run

def write_logs2(mk):
    out = METH / "forecasts"
    out.mkdir(exist_ok=True)
    for tid, recs in LOGS2.items():
        df = pd.DataFrame(recs)
        if tid == "F1" or tid in ("I1", "E3"):
            df.insert(0, "forecast_quarter", df.pop("unit").map(qlabel))
        elif tid == "F2":
            df.insert(0, "forecast_year", df.pop("unit"))
        elif tid == "H1":
            df.insert(0, "origin_year", df.pop("unit"))
        elif tid in ("F3", "G1", "G2", "G3"):
            df.insert(0, "forecast_month", df.pop("unit").map(mlabel))
        elif tid in ("G4", "G5"):
            df.insert(0, "date", [str(mk.d[k].date()) for k in df.pop("unit")])
            if tid == "G4":
                df["loss_method"] = quantile_score(df["m"], df["y"], 0.001)
                df["loss_benchmark"] = quantile_score(df["b"], df["y"], 0.001)
            else:
                df["loss_method"] = interval_score(df["lo"], df["hi"], df["y"])
                df["loss_benchmark"] = interval_score(df["blo"], df["bhi"], df["y"])
            df = df.drop(columns=["y"])
        elif tid == "G6":
            df = df.drop(columns=["unit"])
        if tid == "I1":
            df = df.drop(columns=["y"]).rename(columns={"m": "bvar_mean_sq_error", "b": "ar_mean_sq_error"})
        df = df.rename(columns={"y": "outcome", "m": "method", "b": "benchmark", "base": "base_rate", "fm": "method_flag",
                                "fb": "benchmark_flag", "lo": "method_low", "hi": "method_high", "blo": "benchmark_low",
                                "bhi": "benchmark_high"})
        df.to_csv(out / f"{tid}.csv", index=False, float_format="%.6g", lineterminator="\n")


def clean(o):
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if hasattr(o, "item") and not isinstance(o, (str, bytes)):
        o = o.item()
    if isinstance(o, float) and not math.isfinite(o):
        return None
    return o


def cmd_run():
    raw = pathlib.Path(ARGS[ARGS.index("--raw") + 1]).resolve()
    raw1 = pathlib.Path(ARGS[ARGS.index("--raw1") + 1]).resolve()
    idx2 = {}
    for r in json.loads(RECORDS2.read_text(encoding="utf-8")):
        if r.get("http") == 200:
            idx2[r["name"]] = r
    for name in FILES2.values():
        got = sha(raw / name)
        if idx2[name]["sha256"] != got:
            sys.exit(f"{name}: hash {got[:12]} does not match the record {idx2[name]['sha256'][:12]}")
    idx1 = {r["name"]: r for r in json.loads(mt.RECORDS.read_text(encoding="utf-8"))}
    for name in FILES1.values():
        got = sha(raw1 / name)
        if idx1[name]["sha256"] != got:
            sys.exit(f"{name}: hash {got[:12]} does not match the record {idx1[name]['sha256'][:12]}")
    print(f"data: {len(FILES2)} batch 2 files and {len(FILES1)} batch 1 files match their records", flush=True)
    tools = self_checks2()
    print("self-checks:", ", ".join(f"{k} {'ok' if v['ok'] else 'FAILED'}" for k, v in tools.items()), flush=True)
    jst = pd.read_excel(raw1 / FILES1["jst"])
    first, latest = load_rout(raw1)
    trials, events = [], {}
    print("family F1 (houses) ...", flush=True)
    oecd = load_oecd(raw)
    trials.append(family_f1(oecd))
    print("family F2 (stocks, yearly) ...", flush=True)
    trials.append(family_f2(jst))
    print("US market data ...", flush=True)
    mkt, ind = load_french(raw)
    mk = Market(mkt, ind)
    base = mk.frame("1960-01")
    eps = mk.bears("1960-01-01")
    peaks_units = [(int(mk.ym[pk]), str(mk.d[pk].date())) for pk, _, _ in eps]
    print("F3 (LPPLS) ...", flush=True)
    f3, f3df = family_f3(mk, base)
    f3["odds_before"] = odds_before(LOGS2["F3"], peaks_units)
    trials.append(f3)
    print("G1 to G3 ...", flush=True)
    sig = g_signals(mk)
    g13, gdf = family_g13(mk, base, sig)
    for t in g13:
        t["odds_before"] = odds_before(LOGS2[t["id"]], peaks_units)
    trials += g13
    print("G4 (tails) ...", flush=True)
    trials.append(family_g4(mk))
    print("G5 (daily ranges) ...", flush=True)
    trials.append(family_g5(mk))
    print("G6 (MES) ...", flush=True)
    trials.append(family_g6(mk, eps))
    print("H1, I1, E3 ...", flush=True)
    trials.append(family_h1(jst))
    trials.append(family_i1(raw, raw1, first))
    trials.append(trial_e3(raw1, first))
    print("event checks ...", flush=True)
    events["banks_2023"] = event_banks_2023(mk, gdf, f3df)
    events["gilts_2022"] = event_gilts_2022(raw)
    events["bear_markets"] = [{"peak": str(mk.d[pk].date()), "trough": str(mk.d[tr].date()),
                               "fall": round(float(1 - mk.P[tr] / mk.P[pk]), 4)} for pk, tr, _ in eps]
    order = list(TRIALS2)
    trials.sort(key=lambda t: order.index(t["id"]))
    pv = [t["p_boot"] if t["p_boot"] is not None else 1.0 for t in trials]
    bh, hm = bh_reject(pv), holm_reject(pv)
    for t, b, h in zip(trials, bh, hm):
        mm, name, bench = TRIALS2[t["id"]]
        sk = t["main"]["skill"]
        t.update({"mm": mm, "name": name, "benchmark": bench, "bh_pass": bool(b), "holm_pass": bool(h),
                  "t_above_3": bool(t.get("dm_t") is not None and t["dm_t"] >= 3.0), "hindsight": HINDSIGHT2[t["id"]]})
        if sk is not None and sk >= MARGIN and b:
            t["verdict"] = "in use"
        elif sk is None or sk <= 0:
            t["verdict"] = "failed"
        else:
            t["verdict"] = "on trial"
    b1 = json.loads(mt.RESULTS.read_text(encoding="utf-8"))
    allp = [(t["id"], t["p_boot"] if t["p_boot"] is not None else 1.0) for t in b1["trials"]] + list(zip([t["id"] for t in trials], pv))
    joint = bh_reject([p for _, p in allp])
    res = {"batch": 2, "plan": "engine/methods/TRIAL_PLAN_2.md", "plan_commit": PLAN2_COMMIT, "seed": SEED, "draws": DRAWS,
           "margin": MARGIN, "bh_q": BH_Q, "tries": len(trials), "tools": tools,
           "joint_bh_30": {k: bool(v) for (k, _), v in zip(allp, joint)},
           "data": [{k: idx2[n][k] for k in ("name", "url", "fetched", "http", "bytes", "sha256")} for n in FILES2.values()],
           "trials": trials, "events": events}
    RESULTS2.write_text(json.dumps(clean(res), indent=1, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    write_logs2(mk)
    for t in trials:
        m = t["main"]
        print(f"{t['id']} {t['mm']:7} n={m['n']:6} skill={m['skill']:+.3f} all={t['all']['skill']:+.3f} "
              f"p={t['p_boot']:.3f} BH={'yes' if t['bh_pass'] else 'no '} -> {t['verdict']}")


if __name__ == "__main__":
    if mt.CMD == "run":
        cmd_run()
    else:
        r = self_checks2()
        for k, v in r.items():
            print(k, "ok" if v["ok"] else "FAILED", "|", v["what"])
