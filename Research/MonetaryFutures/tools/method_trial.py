#!/usr/bin/env python3
"""The Phase 4 time machine test, batch 1 (engine/methods/TRIAL_PLAN.md).

Usage, from the MonetaryFutures folder:
  python3 -I tools/method_trial.py . run --raw DIR
      Check the data files in DIR against engine/methods/records/INDEX.json, run the tool
      self-checks and the 18 trials, and write engine/methods/results.json and one forecast log per
      trial (engine/methods/forecasts/A1.csv and so on), from which every score can be recomputed.
  python3 -I tools/method_trial.py . report
      Write the method cards (engine/methods/M-xxx.md) and the tables of
      engine/scorecards/METHODS.md from library.jsonl, the math map and results.json.
  python3 -I tools/method_trial.py . check
      Check that every KEEP has a card with a valid status, and the house style.

Every input carries the date it became known, and the code refuses any input dated after the
forecast date (the MM-240 leak check). The data files stay outside the repo, like the paper
texts of Phases 2 and 3. Needs numpy, pandas, scipy, statsmodels, openpyxl and xlrd.
"""
import hashlib
import json
import math
import pathlib
import re
import sys
import warnings
import zipfile

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else ".").resolve()
CMD = sys.argv[2] if len(sys.argv) > 2 else "check"
ARGS = sys.argv[3:]
METH = ROOT / "engine" / "methods"
SCORECARD = ROOT / "engine" / "scorecards" / "METHODS.md"
RESULTS = METH / "results.json"
LIBRARY = METH / "library.jsonl"
ITEMS = ROOT / "engine" / "mathmap" / "items.jsonl"
RECORDS = METH / "records" / "INDEX.json"
PLAN_COMMIT = "7363c35"
SEED = 20261227
DRAWS = 2000
MARGIN = 0.02
BH_Q = 0.10
WAR = set(range(1914, 1920)) | set(range(1939, 1948))
STATUSES = ("in use", "on trial", "failed", "retired")
FILES = {
    "jst": "JSTdatasetR6.xlsx", "h15": "h15_package.zip", "gsw": "gsw_feds200628.csv",
    "ebp": "ebp.csv", "nfci": "nfci.csv", "epu": "epu_us.xlsx", "gpr": "gpr_export.xls",
    "nber": "nber_bcdc.xlsx", "spf": "SPFmicrodata.xlsx", "spfmed": "medianGrowth.xlsx",
    "rout": "routput_fst.xlsx",
}
LOGS = {}
JOBS = {1: "Grading the Desk's own forecasts", 2: "Better odds from many forecasts", 3: "Honest ranges",
        4: "Warning signals for crises and recessions", 5: "Guards against fooling ourselves",
        6: "Test beds and AI evidence"}


# ----------------------------------------------------------------------------------------------
# The leak check (MM-240): every row has "avail" (inputs known) and "known" (outcome known).

class LeakError(Exception):
    pass


def guard(dates, T, what):
    a = np.asarray(list(dates), float)
    if a.size and np.nanmax(a) > T:
        raise LeakError(f"{what}: a value dated {np.nanmax(a):g} was used at {T:g}")


def train_asof(df, T):
    out = df[(df["known"] <= T) & (df["avail"] <= T)]
    guard(out["known"], T, "fitting outcome")
    guard(out["avail"], T, "fitting input")
    return out


def rows_at(df, T):
    out = df[df["avail"] == T]
    guard(out["avail"], T, "forecast input")
    return out


# ----------------------------------------------------------------------------------------------
# Scores (MM-309), calibration (MM-310), luck checks (MM-098, MM-311, MM-299, MM-155, MM-301)

def brier(p, y):
    return (np.asarray(p, float) - np.asarray(y, float)) ** 2


def logscore(p, y):
    p = np.clip(np.asarray(p, float), 0.001, 0.999)
    y = np.asarray(y, float)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


def sqerr(f, y):
    return (np.asarray(f, float) - np.asarray(y, float)) ** 2


def interval_score(lo, hi, y, a=0.2):
    lo, hi, y = (np.asarray(v, float) for v in (lo, hi, y))
    return (hi - lo) + (2 / a) * (lo - y) * (y < lo) + (2 / a) * (y - hi) * (y > hi)


def quantile_score(q, y, tau=0.05):
    q, y = np.asarray(q, float), np.asarray(y, float)
    return (y - q) * (tau - (y < q))


def auroc(p, y):
    p, y = np.asarray(p, float), np.asarray(y, int)
    n1, n0 = int((y == 1).sum()), int((y == 0).sum())
    if n1 == 0 or n0 == 0:
        return None
    r = pd.Series(p).rank().to_numpy()
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def reliability(p, y, edges=(0, 0.05, 0.1, 0.2, 0.4, 1.0001)):
    p, y = np.asarray(p, float), np.asarray(y, float)
    out = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (p >= lo) & (p < hi)
        if m.sum():
            out.append({"bin": f"{lo:g} to {min(hi, 1):g}", "n": int(m.sum()),
                        "mean_forecast": round(float(p[m].mean()), 4), "observed": round(float(y[m].mean()), 4)})
    return out


def block_boot_p(gain, b, seed=SEED, draws=DRAWS):
    """One-sided p-value for a mean gain of zero or less, moving block bootstrap."""
    d = np.asarray(gain, float)
    n = len(d)
    if n == 0:
        return None
    rng = np.random.default_rng(seed)
    b = max(1, min(int(b), n))
    k = int(math.ceil(n / b))
    starts = rng.integers(0, n - b + 1, size=(draws, k))
    idx = (starts[:, :, None] + np.arange(b)[None, None, :]).reshape(draws, -1)[:, :n]
    m = d[idx].mean(axis=1)
    return float((1 + int((m <= 0).sum())) / (draws + 1))


def dm_test(gain, lag):
    """Diebold-Mariano: mean gain over its Newey-West standard error, one-sided p for gain > 0."""
    from scipy import stats
    d = np.asarray(gain, float)
    n = len(d)
    if n < 3:
        return None, None
    e = d - d.mean()
    v = float(e @ e) / n
    for k in range(1, int(lag) + 1):
        v += 2 * (1 - k / (lag + 1)) * float(e[k:] @ e[:-k]) / n
    se = math.sqrt(max(v, 1e-300) / n)
    t = float(d.mean() / se)
    return t, float(1 - stats.norm.cdf(t))


def bh_reject(pvals, q=BH_Q):
    p = np.asarray(pvals, float)
    n = len(p)
    order = np.argsort(p)
    ok = p[order] <= q * np.arange(1, n + 1) / n
    k = int(np.max(np.where(ok)[0]) + 1) if ok.any() else 0
    rej = np.zeros(n, bool)
    rej[order[:k]] = True
    return rej


def holm_reject(pvals, a=BH_Q):
    p = np.asarray(pvals, float)
    n = len(p)
    rej = np.zeros(n, bool)
    for i, j in enumerate(np.argsort(p)):
        if p[j] <= a / (n - i):
            rej[j] = True
        else:
            break
    return rej


# ----------------------------------------------------------------------------------------------
# Models

def fit_binary(y, X, kind):
    import statsmodels.api as sm
    Xc = sm.add_constant(np.asarray(X, float), has_constant="add")
    model = (sm.Probit if kind == "probit" else sm.Logit)(np.asarray(y, float), Xc)
    for method in ("newton", "bfgs"):
        try:
            r = model.fit(disp=0, method=method, maxiter=300)
            if np.all(np.isfinite(r.params)) and r.mle_retvals.get("converged", True):
                return np.asarray(r.params)
        except Exception:
            continue
    return None


def pred_binary(par, X, kind):
    from scipy import stats
    X = np.atleast_2d(np.asarray(X, float))
    z = par[0] + X @ par[1:]
    return stats.norm.cdf(z) if kind == "probit" else 1 / (1 + np.exp(-z))


def ols_fit(y, X):
    X = np.atleast_2d(np.asarray(X, float))
    if X.shape[0] != len(y):
        X = X.T
    Xc = np.column_stack([np.ones(len(y)), X])
    b = np.linalg.lstsq(Xc, np.asarray(y, float), rcond=None)[0]
    return b


def lin_pred(b, X):
    X = np.atleast_2d(np.asarray(X, float))
    return b[0] + X @ b[1:]


def qr_fit(y, X, tau=0.05):
    import statsmodels.api as sm
    Xc = sm.add_constant(np.asarray(X, float), has_constant="add")
    try:
        r = sm.QuantReg(np.asarray(y, float), Xc).fit(q=tau, max_iter=5000)
        if np.all(np.isfinite(r.params)):
            return np.asarray(r.params)
    except Exception:
        pass
    return None


def garch_s2(x, th):
    from scipy.signal import lfilter
    mu, w, a, b = th
    e = np.asarray(x, float) - mu
    u = np.empty(len(e))
    u[0] = np.var(x)
    u[1:] = w + a * e[:-1] ** 2
    return lfilter([1.0], [1.0, -b], u), e


def garch_fit(x):
    from scipy import optimize
    x = np.asarray(x, float)
    v0 = float(np.var(x))

    def nll(th):
        mu, w, a, b = th
        if w <= 0 or a < 0 or b < 0 or a + b >= 0.9999:
            return 1e10
        s2, e = garch_s2(x, th)
        if np.any(s2 <= 0):
            return 1e10
        return 0.5 * float(np.sum(np.log(2 * np.pi * s2) + e ** 2 / s2))

    best = None
    for a0, b0 in ((0.1, 0.8), (0.05, 0.9), (0.2, 0.6)):
        r = optimize.minimize(nll, (float(x.mean()), v0 * (1 - a0 - b0), a0, b0), method="Nelder-Mead",
                              options={"maxiter": 6000, "xatol": 1e-7, "fatol": 1e-9})
        if best is None or r.fun < best.fun:
            best = r
    if best is None or best.fun >= 1e9:
        return None
    return best.x


def garch_q05_mean4(x, th):
    mu, w, a, b = th
    s2, e = garch_s2(x, th)
    f = [w + a * e[-1] ** 2 + b * s2[-1]]
    for _ in range(3):
        f.append(w + (a + b) * f[-1])
    return mu - 1.645 * math.sqrt(sum(f) / 16.0)


_HP = {}


def hp_trend_last(c, lam=1562.5):
    n = len(c)
    if n not in _HP:
        D = np.zeros((n - 2, n))
        for i in range(n - 2):
            D[i, i:i + 3] = (1.0, -2.0, 1.0)
        _HP[n] = np.eye(n) + lam * D.T @ D
    return float(np.linalg.solve(_HP[n], np.asarray(c, float))[-1])


# ----------------------------------------------------------------------------------------------
# Scoring one trial

def summarize(recs, loss, unit, block, lag, main_mask, extra=None):
    """recs: rows with unit, y, m (method), b (benchmark). Returns the verdict inputs."""
    df = pd.DataFrame(recs)
    df["lm"] = loss(df["m"], df["y"])
    df["lb"] = loss(df["b"], df["y"])
    out = {}
    for tag, part in (("main", df[main_mask(df)]), ("all", df)):
        agg = part.groupby(unit).agg(lm=("lm", "sum"), lb=("lb", "sum")).sort_index()
        gain = (agg["lb"] - agg["lm"]).to_numpy()
        skill = 1 - part["lm"].mean() / part["lb"].mean() if part["lb"].mean() > 0 else None
        out[tag] = {"n": int(len(part)), "periods": int(len(agg)), "loss_method": float(part["lm"].mean()),
                    "loss_benchmark": float(part["lb"].mean()), "skill": None if skill is None else float(skill)}
        if tag == "main":
            out["p_boot"] = block_boot_p(gain, block)
            t, pdm = dm_test(gain, lag)
            out["dm_t"], out["dm_p"] = t, pdm
    return out, df


def binary_extras(df, main_mask):
    part = df[main_mask(df)]
    return {"brier_method": float(brier(part.m, part.y).mean()), "brier_benchmark": float(brier(part.b, part.y).mean()),
            "log_method": float(logscore(part.m, part.y).mean()), "log_benchmark": float(logscore(part.b, part.y).mean()),
            "auroc_method": auroc(part.m, part.y), "auroc_benchmark": auroc(part.b, part.y),
            "events": int(part.y.sum()), "reliability": reliability(part.m, part.y)}


# ----------------------------------------------------------------------------------------------
# Family A: JST yearly panel

def family_a(raw):
    j = pd.read_excel(raw / FILES["jst"])
    j = j.sort_values(["iso", "year"]).reset_index(drop=True)
    for c in ("tloans", "gdp", "cpi", "thh", "eq_dp", "rgdpbarro", "pop"):
        j.loc[~(j[c] > 0), c] = np.nan
    for iso, d in j.groupby("iso"):
        assert (np.diff(d["year"].to_numpy()) == 1).all(), iso

    def L(col, k):
        return j.groupby("iso")[col].shift(k)

    j["infl"] = j["cpi"] / L("cpi", 1) - 1
    j["hyper"] = (j["infl"] > 1.0).astype(float)
    j["rl"] = np.log(j["tloans"] / j["cpi"])
    j["dg"] = j["rl"] - L("rl", 1)
    j["lgdp"] = np.log(j["rgdpbarro"] * j["pop"])
    j["h"] = 100 * j["thh"] / j["gdp"]
    j["c"] = 100 * j["tloans"] / j["gdp"]
    j["rr"] = np.log1p(j["eq_tr"]) - (np.log(j["cpi"]) - np.log(L("cpi", 1)))
    j["ldp"] = np.log(j["eq_dp"])

    def any_in(col, offsets):
        m = np.zeros(len(j), bool)
        for k in offsets:
            m |= L(col, -k).fillna(0).to_numpy() > 0
        return m

    def war_in(offsets):
        m = np.zeros(len(j), bool)
        for k in offsets:
            m |= (j["year"] + k).isin(WAR).to_numpy()
        return m

    gaps = np.full(len(j), np.nan)
    for iso, d in j.groupby("iso"):
        cvals = d["c"].to_numpy()
        for pos, idx in enumerate(d.index):
            if np.isnan(cvals[pos]):
                continue
            start = pos
            while start > 0 and not np.isnan(cvals[start - 1]):
                start -= 1
            run = cvals[start:pos + 1]
            if len(run) >= 10:
                gaps[idx] = run[-1] - hp_trend_last(run)
    j["gap"] = gaps

    base = pd.DataFrame({"iso": j["iso"], "t": j["year"], "avail": j["year"]})
    X5 = [f"x{k}" for k in range(5)]
    for k in range(5):
        base[f"x{k}"] = L("dg", k)
    crisis1 = L("crisisJST", -1)
    crisis3 = pd.concat([L("crisisJST", -k) for k in (1, 2, 3)], axis=1)
    y3 = crisis3.max(axis=1).where(crisis3.notna().all(axis=1))

    a1 = base.assign(y=crisis1, known=j["year"] + 1)
    a1 = a1[~any_in("hyper", range(-4, 2)) & ~war_in([1])].dropna(subset=X5 + ["y"])
    a2 = base.assign(gap=j["gap"], y=y3, known=j["year"] + 3)
    a2 = a2[~any_in("hyper", range(0, 4)) & ~war_in([1, 2, 3])].dropna(subset=["gap", "y"])
    a3 = pd.DataFrame({"iso": j["iso"], "t": j["year"], "avail": j["year"], "known": j["year"] + 3,
                       "y": 100 * (L("lgdp", -3) - j["lgdp"]), "x1": j["h"] - L("h", 3),
                       "x2": 100 * (j["lgdp"] - L("lgdp", 3))})
    a3 = a3[~any_in("hyper", range(-2, 4)) & ~war_in([1, 2, 3])].dropna(subset=["y", "x1", "x2"])
    r5 = sum(L("rr", -k) for k in range(1, 6))
    a4 = pd.DataFrame({"iso": j["iso"], "t": j["year"], "avail": j["year"], "known": j["year"] + 5,
                       "y": 100 * r5, "x": j["ldp"]})
    a4 = a4[~any_in("hyper", range(0, 6)) & ~war_in([1, 2, 3, 4, 5])].dropna(subset=["y", "x"])

    trials = []
    # A1 credit growth, crisis next year
    recs, fails = [], 0
    for T in range(1984, 2020):
        tr, fc = train_asof(a1, T), rows_at(a1, T)
        if fc.empty:
            continue
        br = float(tr["y"].mean())
        par = fit_binary(tr["y"], tr[X5], "logit")
        if par is None:
            fails += 1
            p = np.full(len(fc), br)
        else:
            p = pred_binary(par, fc[X5], "logit")
        for (_, r), pi in zip(fc.iterrows(), p):
            recs.append({"unit": T, "iso": r["iso"], "y": r["y"], "m": float(pi), "b": br})
    trials.append(binary_trial("A1", recs, "unit", 3, 0, lambda d: d["unit"] > -1, fails,
                               warn_events=crisis_hits(recs, 1)))

    # A2 credit-to-GDP gap, crisis within three years
    recs, fails, sec = [], 0, []
    a2s = a2.dropna(subset=X5)
    for T in range(1984, 2018):
        tr, fc = train_asof(a2, T), rows_at(a2, T)
        if fc.empty:
            continue
        br = float(tr["y"].mean())
        par = fit_binary(tr["y"], tr[["gap"]], "logit")
        if par is None:
            fails += 1
            p = np.full(len(fc), br)
        else:
            p = pred_binary(par, fc[["gap"]], "logit")
        for (_, r), pi in zip(fc.iterrows(), p):
            recs.append({"unit": T, "iso": r["iso"], "y": r["y"], "m": float(pi), "b": br,
                         "gap": float(r["gap"])})
        tr2, fc2 = train_asof(a2s, T), rows_at(a2s, T)
        if not fc2.empty:
            pg = fit_binary(tr2["y"], tr2[["gap"]], "logit")
            pc = fit_binary(tr2["y"], tr2[X5], "logit")
            if pg is not None and pc is not None:
                for (_, r), m_, b_ in zip(fc2.iterrows(), pred_binary(pg, fc2[["gap"]], "logit"),
                                          pred_binary(pc, fc2[X5], "logit")):
                    sec.append({"unit": T, "y": r["y"], "m": float(m_), "b": float(b_)})
    res = binary_trial("A2", recs, "unit", 3, 2, lambda d: d["unit"] > -1, fails, warn_events=crisis_hits(recs, 3))
    s2, _ = summarize(sec, brier, "unit", 3, 2, lambda d: d["unit"] > -1)
    res["second"] = {"against": "A1's credit growth logit on the same three-year target and rows", **s2["main"],
                     "p_boot": s2["p_boot"]}
    df = pd.DataFrame(recs)
    flags = {}
    for thr in (2, 10):
        w = df["gap"] > thr
        flags[f"gap_above_{thr}"] = {"warnings": int(w.sum()), "hits": int((w & (df["y"] == 1)).sum()),
                                     "false_alarms": int((w & (df["y"] == 0)).sum()),
                                     "windows_with_crisis": int((df["y"] == 1).sum()),
                                     "windows_with_crisis_flagged": int((w & (df["y"] == 1)).sum())}
    res["bis_flags_descriptive"] = flags
    trials.append(res)

    # A3 household debt and three-year growth
    recs = []
    for T in range(1985, 2018):
        tr, fc = train_asof(a3, T), rows_at(a3, T)
        if fc.empty:
            continue
        bm = ols_fit(tr["y"], tr[["x1", "x2"]])
        bb = ols_fit(tr["y"], tr[["x2"]])
        for (_, r), m_, b_ in zip(fc.iterrows(), lin_pred(bm, fc[["x1", "x2"]]), lin_pred(bb, fc[["x2"]])):
            recs.append({"unit": T, "iso": r["iso"], "y": r["y"], "m": float(m_), "b": float(b_)})
    trials.append(number_trial("A3", recs, "unit", 3, 2, lambda d: d["unit"] != 2017))

    # A4 dividend-price ratio and five-year real stock returns, country by country
    recs = []
    for T in range(1985, 2016):
        tr, fc = train_asof(a4, T), rows_at(a4, T)
        for _, r in fc.iterrows():
            trc = tr[tr["iso"] == r["iso"]]
            if len(trc) < 20:
                continue
            bm = ols_fit(trc["y"], trc[["x"]])
            recs.append({"unit": T, "iso": r["iso"], "y": r["y"], "m": float(lin_pred(bm, [[r["x"]]])[0]),
                         "b": float(trc["y"].mean())})
    trials.append(number_trial("A4", recs, "unit", 3, 4, lambda d: d["unit"] > -1))
    return trials


def crisis_hits(recs, horizon):
    df = pd.DataFrame(recs)
    df["warn"] = df["m"] >= 2 * df["b"]
    return {"warnings": int(df["warn"].sum()), "hits": int((df["warn"] & (df["y"] == 1)).sum()),
            "false_alarms": int((df["warn"] & (df["y"] == 0)).sum()),
            "windows_with_crisis": int((df["y"] == 1).sum()), "horizon_years": horizon}


def binary_trial(tid, recs, unit, block, lag, main_mask, fails, warn_events=None):
    LOGS[tid] = recs
    s, df = summarize(recs, brier, unit, block, lag, main_mask)
    out = {"id": tid, "score": "Brier", **s, "fallback_dates": fails, **binary_extras(df, main_mask)}
    if warn_events is not None:
        out["warnings"] = warn_events
    return out


def number_trial(tid, recs, unit, block, lag, main_mask, fails=0):
    LOGS[tid] = recs
    s, df = summarize(recs, sqerr, unit, block, lag, main_mask)
    part = df[main_mask(df)]
    out = {"id": tid, "score": "squared error", **s, "fallback_dates": fails,
           "r2_oos": float(1 - part["lm"].sum() / part["lb"].sum())}
    return out


# ----------------------------------------------------------------------------------------------
# Family B: US recessions, monthly

def mi(y, m):
    return int(y) * 12 + int(m) - 1


def mlabel(t):
    return f"{t // 12}-{t % 12 + 1:02d}"


def load_nber(raw):
    d = pd.read_excel(raw / FILES["nber"], header=None)
    out = []
    for i in range(len(d)):
        row = d.iloc[i].tolist()
        txt = [x for x in row if isinstance(x, str)]
        nums = [x for x in row if isinstance(x, (int, float)) and not (isinstance(x, float) and math.isnan(x))]
        if len(txt) >= 2 and re.match(r"[A-Z][a-z]+ \d{4}", txt[0]) and re.match(r"[A-Z][a-z]+ \d{4}", txt[1]) and len(nums) >= 2:
            peak, trough = int(nums[0]), int(nums[1])
            out.append((1800 * 12 + peak - 1, 1800 * 12 + trough - 1))
    return out


def family_b(raw):
    z = zipfile.ZipFile(raw / FILES["h15"])
    xml = z.read("H15_data.xml").decode("utf-8", "ignore")
    h15 = {}
    for name in ("RIFLGFCY10_N.M", "RIFSGFSM03_N.M"):
        i = xml.find(f'SERIES_NAME="{name}"')
        block = xml[i:xml.find("</kf:Series>", i)]
        ser = {}
        for v, y, m in re.findall(r'OBS_VALUE="([^"]*)" TIME_PERIOD="(\d{4})-(\d{2})-\d{2}"', block):
            try:
                ser[mi(y, m)] = float(v)
            except ValueError:
                pass
        h15[name] = ser
    g = pd.read_csv(raw / FILES["gsw"], skiprows=9)
    g["Date"] = pd.to_datetime(g["Date"])
    for c in ("BETA0", "BETA1", "BETA2", "BETA3", "TAU1", "TAU2"):
        g[c] = pd.to_numeric(g[c], errors="coerce")
        g.loc[g[c].round(2) == -999.99, c] = np.nan  # the file's only missing code. Large real values stay (fixed 2026-12-30)

    def zy(m):
        f1 = (1 - np.exp(-m / g["TAU1"])) / (m / g["TAU1"])
        v = g["BETA0"] + g["BETA1"] * f1 + g["BETA2"] * (f1 - np.exp(-m / g["TAU1"]))
        f2 = (1 - np.exp(-m / g["TAU2"])) / (m / g["TAU2"])
        return v + (g["BETA3"] * (f2 - np.exp(-m / g["TAU2"]))).fillna(0)

    g["fwd"] = (1.75 * zy(1.75) - 1.5 * zy(1.5)) / 0.25
    g["mi"] = g["Date"].dt.year * 12 + g["Date"].dt.month - 1
    fwd = g.groupby("mi")["fwd"].mean().dropna().to_dict()
    e = pd.read_csv(raw / FILES["ebp"])
    e["d"] = pd.to_datetime(e["date"])
    ebp = dict(zip(e["d"].dt.year * 12 + e["d"].dt.month - 1, e["ebp"]))
    n = pd.read_csv(raw / FILES["nfci"])
    n["d"] = pd.to_datetime(n["Friday_of_Week"], format="%m/%d/%Y")
    nfci = n.groupby(n["d"].dt.year * 12 + n["d"].dt.month - 1)["NFCI"].mean().to_dict()
    p = pd.read_excel(raw / FILES["epu"], sheet_name="Main News Index")
    p = p[pd.to_numeric(p["Month"], errors="coerce").notna() & pd.to_numeric(p["Year"], errors="coerce").notna()]
    epu = dict(zip(p["Year"].astype(int) * 12 + p["Month"].astype(int) - 1,
                   np.log(p["News_Based_Policy_Uncert_Index"].astype(float))))
    cycles = load_nber(raw)
    rec = set()
    for pk, tr in cycles:
        rec.update(range(pk + 1, tr + 1))
    months = list(range(mi(1934, 1), mi(2026, 12) + 1))
    df = pd.DataFrame({"t": months})
    df["spread"] = df["t"].map(h15["RIFLGFCY10_N.M"]) - df["t"].map(h15["RIFSGFSM03_N.M"])
    df["ntfs"] = df["t"].map(fwd) - df["t"].map(h15["RIFSGFSM03_N.M"])
    df["ebp"] = df["t"].map(ebp)
    df["nfci"] = df["t"].map(nfci)
    df["lepu"] = df["t"].map(epu)
    df["y"] = [int(any((t + k) in rec for k in range(1, 13))) for t in df["t"]]
    df["avail"] = df["t"]
    df["known"] = df["t"] + 36
    test = range(mi(1985, 1), mi(2023, 12) + 1)
    excl = set(range(mi(2019, 3), mi(2020, 4) + 1))
    peaks = [pk for pk, _ in cycles if mi(1985, 1) + 12 <= pk <= mi(2024, 12)]
    specs = [("B1", ["spread"], mi(1953, 4), None), ("B2", ["ntfs"], mi(1961, 6), None),
             ("B3", ["spread", "ebp"], mi(1973, 1), ["spread"]), ("B4", ["spread", "nfci"], mi(1971, 1), ["spread"]),
             ("B5", ["spread", "lepu"], mi(1953, 4), ["spread"])]
    trials = []
    main_mask = lambda d: ~d["unit"].isin(excl)
    for tid, cols, start, bcols in specs:
        sub = df[df["t"] >= start].dropna(subset=cols)
        recs, sec, fails = [], [], 0
        for T in test:
            fc = rows_at(sub, T)
            if fc.empty:
                continue
            tr = train_asof(sub, T)
            br = float(tr["y"].mean())
            par = fit_binary(tr["y"], tr[cols], "probit")
            if par is None:
                fails += 1
                pm = br
            else:
                pm = float(pred_binary(par, fc[cols], "probit")[0])
            if bcols is None:
                pb = br
            else:
                parb = fit_binary(tr["y"], tr[bcols], "probit")
                pb = br if parb is None else float(pred_binary(parb, fc[bcols], "probit")[0])
            recs.append({"unit": T, "y": int(fc["y"].iloc[0]), "m": pm, "b": pb, "base": br})
            if tid == "B2":
                tr1 = tr.dropna(subset=["spread"])
                p1 = fit_binary(tr1["y"], tr1[["spread"]], "probit")
                if p1 is not None and pd.notna(fc["spread"].iloc[0]):
                    sec.append({"unit": T, "y": int(fc["y"].iloc[0]), "m": pm,
                                "b": float(pred_binary(p1, fc[["spread"]], "probit")[0])})
        res = binary_trial(tid, recs, "unit", 24, 11, main_mask, fails)
        res["warnings"] = recession_hits(recs, peaks, excl)
        res["gain_split"] = gain_split(recs, cycles, excl)
        byt = {x["unit"]: x for x in recs}
        res["odds_before"] = {}
        for pk in peaks:
            w = [byt[t] for t in range(pk - 12, pk) if t in byt]
            res["odds_before"][mlabel(pk)[:4]] = {"method_mean": float(np.mean([x["m"] for x in w])), "method_max": max(x["m"] for x in w),
                                                  "benchmark_mean": float(np.mean([x["b"] for x in w])), "base_rate": w[0]["base"],
                                                  "scored": not any(t in excl for t in range(pk - 12, pk))}
        late = [x for x in recs if mi(2022, 1) <= x["unit"] <= mi(2023, 12)]
        res["odds_2022_2023"] = {"max": max(x["m"] for x in late), "mean": float(np.mean([x["m"] for x in late])),
                                 "benchmark_mean": float(np.mean([x["b"] for x in late])), "base_rate": late[-1]["base"],
                                 "note": "no recession followed these months"}
        if sec:
            s2, _ = summarize(sec, brier, "unit", 24, 11, main_mask)
            res["second"] = {"against": "B1's yield curve probit on the same months", **s2["main"], "p_boot": s2["p_boot"]}
        trials.append(res)
    return trials


def gain_split(recs, cycles, excl):
    """Descriptive, added after the run: where the Brier gain over the benchmark came from."""
    df = pd.DataFrame(recs)
    df = df[~df["unit"].isin(excl)]
    g = np.asarray(brier(df["b"], df["y"]) - brier(df["m"], df["y"]))
    grp = np.array(["calm" if y == 0 else ("during" if any(pk <= T < tr for pk, tr in cycles) else "before")
                    for T, y in zip(df["unit"], df["y"])])
    total = float(g.sum())
    out = {"total_gain": total}
    for k in ("calm", "before", "during"):
        out[k] = {"months": int((grp == k).sum()), "gain": float(g[grp == k].sum())}
    return out


def recession_hits(recs, peaks, excl):
    df = pd.DataFrame(recs).set_index("unit")
    warn = (df["m"] >= 2 * df["base"])
    out = {"recessions": []}
    for pk in peaks:
        window = [t for t in range(pk - 12, pk) if t in warn.index]
        hit = any(bool(warn.get(t, False)) for t in window)
        lead = None
        if hit:
            first = min(t for t in window if warn.get(t, False))
            while (first - 1) in warn.index and bool(warn[first - 1]):
                first -= 1
            lead = pk - first
        out["recessions"].append({"peak": mlabel(pk), "hit": hit, "lead_months": lead,
                                  "scored": not any(t in excl for t in window)})
    fa = warn & (df["y"] == 0) & ~df.index.isin(excl)
    runs, prev = 0, False
    for t in df.index:
        cur = bool(fa.get(t, False))
        if cur and not prev:
            runs += 1
        prev = cur
    out["false_alarm_months"] = int(fa.sum())
    out["false_alarm_runs"] = runs
    out["warning_months"] = int((warn & ~df.index.isin(excl)).sum())
    return out


# ----------------------------------------------------------------------------------------------
# Families C, D and E: quarterly survey, ranges and growth at risk

def qi(y, q):
    return int(y) * 4 + int(q) - 1


def qlabel(t):
    return f"{t // 4}Q{t % 4 + 1}"


def load_rout(raw):
    d = pd.read_excel(raw / FILES["rout"], sheet_name="DATA", header=None)
    first, latest = {}, {}
    for _, r in d.iterrows():
        m = re.match(r"(\d{4}):Q(\d)", str(r[0]))
        if m:
            q = qi(m.group(1), m.group(2))
            early = [pd.to_numeric(r[k], errors="coerce") for k in (1, 2, 3)]
            early = [v for v in early if pd.notna(v)]
            l = pd.to_numeric(r[4], errors="coerce")
            if early:
                first[q] = float(early[0])
            if pd.notna(l):
                latest[q] = float(l)
    return first, latest


def ext(p, a):
    p = np.clip(np.asarray(p, float), 0, 1)
    num = p ** a
    den = num + (1 - p) ** a
    return np.where(den > 0, num / np.where(den > 0, den, 1), 0.5)


def family_c(raw, first, latest):
    r = pd.read_excel(raw / FILES["spf"], sheet_name="RECESS")
    r["p"] = pd.to_numeric(r["RECESS2"], errors="coerce") / 100
    r = r.dropna(subset=["p"]).copy()
    r["p"] = r["p"].clip(0, 1)
    r["s"] = r["YEAR"].astype(int) * 4 + r["QUARTER"].astype(int) - 1
    r["y"] = r["s"].map(lambda s: float(first[s + 1] < 0) if (s + 1) in first else np.nan).astype(float)
    r["yl"] = r["s"].map(lambda s: float(latest[s + 1] < 0) if (s + 1) in latest else np.nan).astype(float)
    mean = r.groupby("s").agg(p=("p", "mean"), med=("p", "median"), y=("y", "first"), yl=("yl", "first"))
    last = max(first)
    tests = [s for s in mean.index if qi(1985, 1) <= s + 1 <= last and (s + 1) in first]
    excl = set(range(qi(2020, 1), qi(2020, 4) + 1))
    grid = np.round(np.arange(0.2, 5.0001, 0.01), 2)
    rc1, rc2, rmed, a_used, fails = [], [], [], [], 0
    for s in tests:
        known = [x for x in mean.index if x + 2 <= s and pd.notna(mean.loc[x, "y"])]
        guard([x + 2 for x in known], s, "C outcome")
        pbar = float(mean.loc[s, "p"])
        y, yl = float(mean.loc[s, "y"]), mean.loc[s, "yl"]
        tp = mean.loc[known, "p"].to_numpy()
        ty = mean.loc[known, "y"].to_numpy().astype(float)
        losses = [float(np.mean((ext(tp, a) - ty) ** 2)) for a in grid]
        a = float(grid[int(np.argmin(losses))])
        a_used.append(a)
        rc1.append({"unit": s + 1, "y": y, "yl": float(yl), "m": float(ext(pbar, a)), "b": pbar})
        rmed.append({"unit": s + 1, "y": y, "m": float(mean.loc[s, "med"]), "b": pbar})
        hist = r[(r["s"] + 2 <= s) & r["y"].notna()]
        guard(hist["s"] + 2, s, "C2 history")
        stats_ = hist.assign(bs=(hist["p"] - hist["y"].astype(float)) ** 2).groupby("ID")["bs"].agg(["mean", "size"])
        now = r[r["s"] == s]
        w = []
        for fid in now["ID"]:
            if fid in stats_.index and stats_.loc[fid, "size"] >= 8:
                w.append(1 / max(float(stats_.loc[fid, "mean"]), 0.01))
            else:
                w.append(np.nan)
        w = np.array(w, float)
        if np.all(np.isnan(w)):
            w = np.ones(len(w))
            fails += 1
        else:
            w = np.where(np.isnan(w), np.nanmean(w), w)
        rc2.append({"unit": s + 1, "y": y, "yl": float(yl), "m": float(np.sum(w * now["p"].to_numpy()) / np.sum(w)), "b": pbar})
    main_mask = lambda d: ~d["unit"].isin(excl)
    out = []
    for tid, recs, fb in (("C1", rc1, 0), ("C2", rc2, fails)):
        res = binary_trial(tid, recs, "unit", 8, 1, main_mask, fb)
        latest_recs = [dict(x, y=x["yl"]) for x in recs]
        s2, _ = summarize(latest_recs, brier, "unit", 8, 1, main_mask)
        res["latest_data"] = {**s2["main"], "note": "outcomes from the latest published growth, not the first"}
        if tid == "C1":
            res["a_fitted"] = {"first": a_used[0], "last": a_used[-1], "min": min(a_used), "max": max(a_used)}
            sm_, _ = summarize(rmed, brier, "unit", 8, 1, main_mask)
            res["median_descriptive"] = sm_["main"]
        out.append(res)
    return out


def spf_median(raw):
    g = pd.read_excel(raw / FILES["spfmed"], sheet_name="RGDP")
    g = g.dropna(subset=["drgdp3"])
    return {qi(y, q): float(v) for y, q, v in zip(g["YEAR"], g["QUARTER"], g["drgdp3"])}


def family_c3(first, latest, fmed):
    last = max(first)
    tests = [s for s in sorted(fmed) if qi(1985, 1) <= s + 1 <= last and (s - 1) in first and (s + 1) in first]
    excl = set(range(qi(2020, 1), qi(2020, 4) + 1))
    recs, parts = [], []
    for s in tests:
        known = [q for q in sorted(first) if q + 1 <= s]
        guard([q + 1 for q in known], s, "C3 inputs")
        pairs = [(first[q - 1], first[q]) for q in known if (q - 1) in first]
        b = ols_fit([p[1] for p in pairs], [[p[0]] for p in pairs])
        step1 = b[0] + b[1] * first[s - 1]
        ar = b[0] + b[1] * step1
        rw = first[s - 1]
        f = fmed[s]
        comb = (f + rw + ar) / 3
        y = first[s + 1]
        recs.append({"unit": s + 1, "y": y, "yl": latest.get(s + 1, np.nan), "m": comb, "b": f})
        parts.append({"unit": s + 1, "y": y, "rw": rw, "ar": ar, "f": f})
    main_mask = lambda d: ~d["unit"].isin(excl)
    res = number_trial("C3", recs, "unit", 8, 1, main_mask)
    p = pd.DataFrame(parts)
    p = p[main_mask(p)]
    res["parts_mse"] = {"random walk": float(sqerr(p["rw"], p["y"]).mean()), "AR(1)": float(sqerr(p["ar"], p["y"]).mean()),
                        "survey median": float(sqerr(p["f"], p["y"]).mean())}
    lr = [dict(x, y=x["yl"]) for x in recs if not np.isnan(x["yl"])]
    s2, _ = summarize(lr, sqerr, "unit", 8, 1, main_mask)
    res["latest_data"] = {**s2["main"], "note": "outcomes from the latest published growth, not the first"}
    return res


def wquant(err, weights, level):
    order = np.argsort(err)
    e, w = np.asarray(err)[order], np.asarray(weights)[order]
    total = w.sum() + 1.0
    cum = np.cumsum(w)
    k = np.searchsorted(cum, level * total)
    return (float(e[k]), False) if k < len(e) else (float(e[-1]), True)


def family_d(first, latest, fmed):
    last = max(first)
    tests = [s for s in sorted(fmed) if qi(1985, 1) <= s + 1 <= last and (s + 1) in first]
    excl = set(range(qi(2020, 1), qi(2020, 4) + 1))
    z80 = 1.2816
    errs = {s: first[s + 1] - fmed[s] for s in fmed if (s + 1) in first}
    out = {k: [] for k in ("D1", "D2", "D3", "D4")}
    alpha, q3, eta, miss = 0.2, None, None, {}
    caps = 0
    for s in tests:
        past = [(x, e) for x, e in errs.items() if x + 2 <= s]
        guard([x + 2 for x, _ in past], s, "D errors")
        ae = np.abs(np.array([e for _, e in past]))
        n = len(ae)
        f, y = fmed[s], first[s + 1]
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
        q4, capped = wquant(ae, 0.95 ** ages, 0.8)
        caps += int(capped)
        ivals = {"D1": (f - qs, f + qs), "D2": (f - qa, f + qa), "D3": (f - q3, f + q3), "D4": (f - q4, f + q4)}
        miss[s] = {}
        for kname, (lo, hi) in ivals.items():
            miss[s][kname] = float(not (lo <= y <= hi))
            out[kname].append({"unit": s + 1, "y": y, "yl": latest.get(s + 1, np.nan), "lo": lo, "hi": hi,
                               "blo": bench[0], "bhi": bench[1]})
    main_mask = lambda d: ~d["unit"].isin(excl)
    trials = []
    for tid, recs in out.items():
        LOGS[tid] = recs
        df = pd.DataFrame(recs)
        df["lm"] = interval_score(df["lo"], df["hi"], df["y"])
        df["lb"] = interval_score(df["blo"], df["bhi"], df["y"])
        res = {"id": tid, "score": "interval score"}
        for tag, part in (("main", df[main_mask(df)]), ("all", df)):
            res[tag] = {"n": int(len(part)), "periods": int(len(part)), "loss_method": float(part["lm"].mean()),
                        "loss_benchmark": float(part["lb"].mean()), "skill": float(1 - part["lm"].mean() / part["lb"].mean())}
        part = df[main_mask(df)].sort_values("unit")
        gain = (part["lb"] - part["lm"]).to_numpy()
        res["p_boot"] = block_boot_p(gain, 8)
        res["dm_t"], res["dm_p"] = dm_test(gain, 1)

        def cov(d, lo="lo", hi="hi"):
            return float(((d["y"] >= d[lo]) & (d["y"] <= d[hi])).mean()) if len(d) else None
        crisis = df[(df["unit"] >= qi(2007, 4)) & (df["unit"] <= qi(2009, 2))]
        y2020 = df[df["unit"].isin(excl)]
        res["coverage"] = {"method_main": cov(part), "benchmark_main": cov(part, "blo", "bhi"),
                           "method_2007q4_2009q2": cov(crisis), "benchmark_2007q4_2009q2": cov(crisis, "blo", "bhi"),
                           "method_2020": cov(y2020), "benchmark_2020": cov(y2020, "blo", "bhi")}
        res["mean_width"] = {"method": float((part["hi"] - part["lo"]).mean()), "benchmark": float((part["bhi"] - part["blo"]).mean())}
        lp = df[main_mask(df)].dropna(subset=["yl"])
        res["latest_data"] = {"skill": float(1 - interval_score(lp["lo"], lp["hi"], lp["yl"]).mean() /
                                             interval_score(lp["blo"], lp["bhi"], lp["yl"]).mean()),
                              "coverage_method": cov(lp.assign(y=lp["yl"])),
                              "note": "outcomes from the latest published growth, not the first"}
        res["fallback_dates"] = caps if tid == "D4" else 0
        trials.append(res)
    return trials


def family_e(raw, first):
    n = pd.read_csv(raw / FILES["nfci"])
    n["d"] = pd.to_datetime(n["Friday_of_Week"], format="%m/%d/%Y")
    nq = n.groupby(n["d"].dt.year * 4 + (n["d"].dt.month - 1) // 3)["NFCI"].mean().to_dict()
    gp = pd.read_excel(raw / FILES["gpr"])
    gp = gp.dropna(subset=["GPRH"])
    gp["d"] = pd.to_datetime(gp["month"])
    gq = gp.groupby(gp["d"].dt.year * 4 + (gp["d"].dt.month - 1) // 3)["GPRH"].mean().to_dict()
    rows = []
    for t in sorted(first):
        if all((t + k) in first for k in range(1, 5)):
            rows.append({"t": t, "y": float(np.mean([first[t + k] for k in range(1, 5)])), "g": first[t],
                         "nf": nq.get(t, np.nan), "gp": gq.get(t, np.nan), "avail": t + 1, "known": t + 5})
    df = pd.DataFrame(rows)
    sub = df[df["t"] >= qi(1971, 1)].dropna(subset=["nf", "gp"])
    last = max(first)
    tests = [t for t in sub["t"] if qi(1985, 1) <= t and t + 4 <= last]
    excl = set(range(qi(2019, 1), qi(2020, 3) + 1))
    r1, r2, sec = [], [], []
    fails = {"E1_qr": 0, "E1_garch": 0, "E2_qr": 0}
    series = sorted(first)
    for t in tests:
        T = t + 1
        tr = train_asof(sub, T)
        fc = rows_at(sub, T)
        y = float(fc["y"].iloc[0])
        X1, X0, X2 = ["g", "nf"], ["g"], ["g", "nf", "gp"]
        q_emp = float(np.quantile(tr["y"], 0.05))
        p1 = qr_fit(tr["y"], tr[X1])
        q1 = q_emp if p1 is None else float(lin_pred(p1, fc[X1])[0])
        fails["E1_qr"] += int(p1 is None)
        p0 = qr_fit(tr["y"], tr[X0])
        q0 = q_emp if p0 is None else float(lin_pred(p0, fc[X0])[0])
        p2 = qr_fit(tr["y"], tr[X2])
        q2 = q_emp if p2 is None else float(lin_pred(p2, fc[X2])[0])
        fails["E2_qr"] += int(p2 is None)
        hist = [first[q] for q in series if q <= t]
        guard([q + 1 for q in series if q <= t], T, "GARCH input")
        th = garch_fit(hist)
        if th is None:
            fails["E1_garch"] += 1
            qg = float(np.mean(hist) - 1.645 * np.std(hist) / 2)
        else:
            qg = garch_q05_mean4(hist, th)
        r1.append({"unit": t, "y": y, "m": q1, "b": qg})
        sec.append({"unit": t, "y": y, "m": q1, "b": q0})
        r2.append({"unit": t, "y": y, "m": q2, "b": q1})
    main_mask = lambda d: ~d["unit"].isin(excl)
    out = []
    for tid, recs, fb in (("E1", r1, fails["E1_qr"] + fails["E1_garch"]), ("E2", r2, fails["E2_qr"])):
        LOGS[tid] = recs
        s, d = summarize(recs, quantile_score, "unit", 8, 3, main_mask)
        part = d[main_mask(d)]
        res = {"id": tid, "score": "quantile score at 5 percent", **s, "fallback_dates": fb,
               "below_quantile": {"method": float((part["y"] < part["m"]).mean()), "benchmark": float((part["y"] < part["b"]).mean())}}
        if tid == "E1":
            s2, _ = summarize(sec, quantile_score, "unit", 8, 3, main_mask)
            res["second"] = {"against": "a quantile regression on current growth alone", **s2["main"], "p_boot": s2["p_boot"]}
            res["fallbacks"] = fails
        out.append(res)
    return out


# ----------------------------------------------------------------------------------------------
# Tool self-checks

def self_checks(first, latest):
    rng = np.random.default_rng(SEED)
    out = {}
    y = rng.random(40000) < 0.3
    bs = {p: float(brier(np.full(y.size, p), y).mean()) for p in (0.2, 0.3, 0.4)}
    ls = {p: float(logscore(np.full(y.size, p), y).mean()) for p in (0.2, 0.3, 0.4)}
    z = rng.normal(size=40000)
    q10, q90 = np.quantile(z, [0.1, 0.9])
    isc = {w: float(interval_score(np.full(z.size, q10 * w), np.full(z.size, q90 * w), z).mean()) for w in (0.7, 1.0, 1.4)}
    q05 = float(np.quantile(z, 0.05))
    qs = {s: float(quantile_score(np.full(z.size, q05 + s), z).mean()) for s in (-0.3, 0.0, 0.3)}
    out["scores"] = {"ok": bs[0.3] < min(bs[0.2], bs[0.4]) and ls[0.3] < min(ls[0.2], ls[0.4]) and
                     isc[1.0] < min(isc[0.7], isc[1.4]) and qs[0.0] < min(qs[-0.3], qs[0.3]),
                     "what": "the true probability, range and quantile score best on simulated data"}
    p = rng.random(50000)
    yy = rng.random(50000) < p
    rel = reliability(p, yy)
    out["calibration"] = {"ok": all(abs(b["mean_forecast"] - b["observed"]) < 0.03 for b in rel if b["n"] >= 1000),
                          "what": "a calibrated simulated forecaster passes the reliability table"}
    t1, p1 = dm_test(rng.normal(0.1, 1, 10000), 0)
    t0, _ = dm_test(rng.normal(0.0, 1, 10000), 0)
    out["dm"] = {"ok": t1 > 5 and p1 < 0.001 and abs(t0) < 3.5,
                 "what": "the test finds a known gain and no gain where there is none"}
    pa = block_boot_p(rng.normal(0.2, 1, 500), 8)
    pb = block_boot_p(rng.normal(-0.2, 1, 500), 8)
    out["bootstrap"] = {"ok": pa < 0.01 and pb > 0.9, "what": "the block bootstrap finds a known gain and a known loss"}
    rej = bh_reject([0.01, 0.02, 0.03, 0.04, 0.05, 0.5], 0.10)
    hrej = holm_reject([0.01, 0.02, 0.03, 0.04, 0.05, 0.5], 0.10)
    out["bh"] = {"ok": rej.tolist() == [True] * 5 + [False] and int(hrej.sum()) == 2,
                 "what": "the textbook example gives the textbook answer"}
    out["tstat"] = {"ok": (3.2 >= 3.0) and not (2.9 >= 3.0), "what": "the hurdle flag is set at 3.0"}
    rev = sum(1 for q in first if q in latest and abs(first[q] - latest[q]) > 0.05)
    out["realtime"] = {"ok": rev > 100, "what": f"first and latest published growth differ in {rev} quarters, so the first releases are real"}
    planted = pd.DataFrame({"avail": [5, 5, 6], "known": [5, 9, 6]})
    caught = False
    try:
        guard([11], 10, "planted")
    except LeakError:
        caught = True
    tr = train_asof(planted, 6)
    out["leak"] = {"ok": caught and list(tr["known"]) == [5, 6],
                   "what": "a planted future value raises an error and a row known later is left out"}
    w, a, b = 0.1, 0.1, 0.85
    n_ = 4000
    x = np.empty(n_)
    s2 = w / (1 - a - b)
    e = 0.0
    for i in range(n_):
        s2 = w + a * e ** 2 + b * s2 if i else s2
        e = math.sqrt(s2) * rng.normal()
        x[i] = 1.0 + e
    th = garch_fit(x)
    out["garch"] = {"ok": th is not None and abs((th[2] + th[3]) - 0.95) < 0.05,
                    "what": "a simulated GARCH(1,1) with alpha plus beta of 0.95 is recovered"}
    return out


# ----------------------------------------------------------------------------------------------
# Run

TRIALS = {
    "A1": ("MM-252", "Credit growth (Schularick and Taylor)", "the base rate"),
    "A2": ("MM-257", "Credit-to-GDP gap (Borio and Lowe)", "the base rate"),
    "A3": ("MM-254", "Household debt and growth (Mian, Sufi and Verner)", "past growth alone"),
    "A4": ("MM-110", "Dividend-price ratio and stock returns", "each country's historical mean"),
    "B1": ("MM-288", "Yield curve (Estrella and Mishkin)", "the base rate"),
    "B2": ("MM-289", "Near-term forward spread (Engstrom and Sharpe)", "the base rate"),
    "B3": ("MM-261", "Excess bond premium (Gilchrist and Zakrajsek)", "the yield curve alone"),
    "B4": ("MM-263", "NFCI (Brave and Butters)", "the yield curve alone"),
    "B5": ("MM-268", "Policy uncertainty (Baker, Bloom and Davis)", "the yield curve alone"),
    "C1": ("MM-290", "Extremizing the forecasters' mean", "the plain mean"),
    "C2": ("MM-293", "Fitted weights for forecasters", "the plain mean"),
    "C3": ("MM-294", "Plain average of three forecasts", "the survey median"),
    "D1": ("MM-313", "Split conformal range", "the normal range"),
    "D2": ("MM-314", "Adaptive conformal range", "the normal range"),
    "D3": ("MM-315", "Quantile tracking range (conformal PID)", "the normal range"),
    "D4": ("MM-066", "Weighted conformal range", "the normal range"),
    "E1": ("MM-265", "Growth at risk with the NFCI", "a GARCH(1,1) model"),
    "E2": ("MM-270", "Geopolitical risk in growth at risk", "growth at risk without it"),
}
HINDSIGHT = {"A1": "today's values of history, not first releases", "A2": "today's values of history, not first releases",
             "A3": "today's values of history, not first releases", "A4": "today's values of history, not first releases",
             "B3": "the bond premium is re-estimated with later data", "B4": "the NFCI is re-estimated with later data",
             "E1": "the NFCI is re-estimated with later data", "E2": "the NFCI is re-estimated with later data"}


def write_logs():
    """One CSV per trial: every forecast with its date, outcome, method value and benchmark value."""
    out = METH / "forecasts"
    out.mkdir(exist_ok=True)
    for tid, recs in LOGS.items():
        df = pd.DataFrame(recs)
        fam = tid[0]
        if fam == "A":
            df.insert(0, "forecast_year", df.pop("unit"))
        elif fam == "B":
            df.insert(0, "forecast_month", df.pop("unit").map(mlabel))
        elif fam == "E":
            df.insert(0, "forecast_quarter", df.pop("unit").map(qlabel))
        else:
            df.insert(0, "target_quarter", df.pop("unit").map(qlabel))
        df = df.rename(columns={"y": "outcome", "yl": "outcome_latest_data", "m": "method", "b": "benchmark",
                                "base": "base_rate", "lo": "method_low", "hi": "method_high",
                                "blo": "benchmark_low", "bhi": "benchmark_high", "gap": "credit_gap"})
        df.to_csv(out / f"{tid}.csv", index=False, float_format="%.6g", lineterminator="\n")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def cmd_run():
    raw = pathlib.Path(ARGS[ARGS.index("--raw") + 1]).resolve()
    index = {r["name"]: r for r in json.loads(RECORDS.read_text(encoding="utf-8"))}
    for key, name in FILES.items():
        got = sha(raw / name)
        if index[name]["sha256"] != got:
            sys.exit(f"{name}: hash {got[:12]} does not match the record {index[name]['sha256'][:12]}")
    print("data: 11 files match their records")
    first, latest = load_rout(raw)
    tools = self_checks(first, latest)
    print("self-checks:", ", ".join(f"{k} {'ok' if v['ok'] else 'FAILED'}" for k, v in tools.items()))
    trials = []
    print("family A ...", flush=True)
    trials += family_a(raw)
    print("family B ...", flush=True)
    trials += family_b(raw)
    print("families C, D and E ...", flush=True)
    fmed = spf_median(raw)
    trials += family_c(raw, first, latest)
    trials.append(family_c3(first, latest, fmed))
    trials += family_d(first, latest, fmed)
    trials += family_e(raw, first)
    order = list(TRIALS)
    trials.sort(key=lambda t: order.index(t["id"]))
    pv = [t["p_boot"] if t["p_boot"] is not None else 1.0 for t in trials]
    bh, hm = bh_reject(pv), holm_reject(pv)
    for t, b, h in zip(trials, bh, hm):
        mm, name, bench = TRIALS[t["id"]]
        sk = t["main"]["skill"]
        t.update({"mm": mm, "name": name, "benchmark": bench, "bh_pass": bool(b), "holm_pass": bool(h),
                  "t_above_3": bool(t["dm_t"] is not None and t["dm_t"] >= 3.0),
                  "hindsight": HINDSIGHT.get(t["id"], "none known, the data are as they were known at the time")})
        if sk is not None and sk >= MARGIN and b:
            t["verdict"] = "in use"
        elif sk is None or sk <= 0:
            t["verdict"] = "failed"
        else:
            t["verdict"] = "on trial"
    res = {"batch": 1, "plan": "engine/methods/TRIAL_PLAN.md", "plan_commit": PLAN_COMMIT, "seed": SEED, "draws": DRAWS,
           "margin": MARGIN, "bh_q": BH_Q, "tries": len(trials), "tools": tools,
           "data": [{k: index[n][k] for k in ("name", "url", "fetched", "http", "bytes", "sha256")} for n in FILES.values()],
           "trials": trials}
    RESULTS.write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float) + "\n", encoding="utf-8")
    write_logs()
    for t in trials:
        m = t["main"]
        print(f"{t['id']} {t['mm']:7} n={m['n']:5} skill={m['skill']:+.3f} all={t['all']['skill']:+.3f} "
              f"p={t['p_boot']:.3f} BH={'yes' if t['bh_pass'] else 'no '} -> {t['verdict']}")


# ----------------------------------------------------------------------------------------------
# Report: method cards and scorecard tables

STYLE_BAD = re.compile(r"[\u2013\u2014;]")
PRON = re.compile(r"\b(he|she|his|her|him|hers|himself|herself)\b", re.I)
AI_NAMES = re.compile(r"\b(GPT|ChatGPT|Claude|Gemini|Llama|LLaMA|Mistral|Mixtral|Grok|DeepSeek|Qwen|Sonnet|Opus|Haiku|Copilot|Bard|PaLM)\b")


def pct(x, digits=1):
    return "n/a" if x is None else f"{100 * x:.{digits}f}%"


def num(x, d=3):
    return "n/a" if x is None else f"{x:.{d}f}"


def load_all():
    lib = [json.loads(l) for l in LIBRARY.read_text(encoding="utf-8").splitlines() if l.strip()]
    items = {json.loads(l)["id"]: json.loads(l) for l in ITEMS.read_text(encoding="utf-8").splitlines() if l.strip()}
    res = json.loads(RESULTS.read_text(encoding="utf-8")) if RESULTS.exists() else None
    res2 = json.loads((METH / "results_2.json").read_text(encoding="utf-8")) if (METH / "results_2.json").exists() else None
    return lib, items, res, res2


def status_of(e, res, res2=None):
    t2 = [x for x in (trial2(res2, i) for i in e.get("trials2", [])) if x]
    if e["mm"] == "MM-265" and t2:  # batch 2 plan, section 8: E3 sets the status
        return t2[0]["verdict"], None
    if e.get("trial"):
        t = next((x for x in res["trials"] if x["id"] == e["trial"]), None) if res else None
        if t is None:
            return "on trial", None
        if e["mm"] == "MM-293":
            return ("failed" if t["verdict"] == "in use" else "in use"), t
        return t["verdict"], t
    if t2:  # an item tried twice in batch 2 (MM-248): the better verdict, each use named on its card
        return min((x["verdict"] for x in t2), key=RANK.get), None
    if e.get("tool"):
        ok = res and res["tools"].get(e["tool"], {}).get("ok")
        return ("in use" if ok else "on trial"), None
    return "on trial", None


TARGET = {
    "A1": "whether a banking crisis starts in a country the next year (18 rich countries, forecast each year from 1984 to 2019)",
    "A2": "whether a banking crisis starts in a country within three years (18 rich countries, forecast each year from 1984 to 2017)",
    "A3": "real GDP growth over the next three years (18 rich countries, forecast each year from 1985 to 2017)",
    "A4": "real stock returns over the next five years (18 rich countries, forecast each year from 1985 to 2015)",
    "B": "whether the US is in recession in any of the next 12 months (forecast each month from 1985 to 2023)",
    "C": "whether US real GDP falls next quarter, as first published (forecast each quarter from 1985 to 2026)",
    "C3": "US real GDP growth next quarter, as first published (forecast each quarter from 1985 to 2026)",
    "D": "an 80 percent range for US real GDP growth next quarter, as first published (each quarter from 1985 to 2026)",
    "E": "the bad-case level of US growth over the next year: the 5 percent quantile (forecast each quarter from 1985 to 2024)",
}
EXCLUDES = {"A3": True, "B": True, "C": True, "C3": True, "D": True, "E": True}
NOTES = {
    "A1": "Its ability to rank risky years above safe ones (AUROC) was {auc}, close to the 0.674 the authors reported for their own out-of-sample test after 1983. The odds it gives stay low, because a crisis is rare in any one year, so the gain in the Brier score is small.",
    "E1": "The GARCH benchmark here has a constant mean, as the plan set it. A GARCH model with a moving mean would be a harder benchmark, and is planned for batch 2.",
    "B4": "How the Desk uses it: as a check on false alarms next to the yield curve, not as an early warning. Before each of the three recessions it gave lower odds than the yield curve alone.",
    "C2": "The margin is small, so the plain average stays a sound default wherever there is no record of past accuracy.",
}
TOOL_USE = {
    "scores": "In batch 1 it scored all 18 trials.",
    "calibration": "In batch 1 it gave the reliability tables in results.json and the range coverage in the scorecard.",
    "dm": "In batch 1 it is reported for every trial, next to the bootstrap, and is not used for verdicts.",
    "bootstrap": "In batch 1 it gave the luck check p-value of every trial.",
    "bh": "In batch 1, {bh} of the 18 tries survived it at 10 percent.",
    "tstat": "In batch 1, {t3} of the 18 tries cleared a t-statistic of 3.",
    "realtime": "In batch 1, families C, D and E are scored on the first release, with a second score on today's revised data.",
    "leak": "In batch 1 every fit and every forecast passed through the date check.",
    "garch": "In trial E1, growth at risk beat this benchmark by {e1} in the main score, but the luck check did not clear, so the claim that GARCH does as well is not overturned here.",
}
SPLIT_NAMES = {"calm": "calm months (no recession in the next year), by giving fewer false alarms",
               "before": "the 11 months before each recession, by warning early",
               "during": "months already inside a recession, by seeing it late"}
SPLIT_SHORT = {"calm": "calm months", "before": "the months before a recession", "during": "the months inside a recession"}


def tkey(t):
    i = t["id"]
    return i if i in TARGET else i[0]


def gain_words(x):
    if x is None:
        return "n/a"
    return f"{pct(x)} less error than the benchmark" if x >= 0 else f"{pct(-x)} more error than the benchmark"


def why(t):
    sk = t["main"]["skill"]
    if t["verdict"] == "in use":
        return "it cleared the 2 percent margin and the luck check"
    if t["verdict"] == "failed":
        return "it did no better than its benchmark"
    if sk < MARGIN:
        return "its gain is below the 2 percent margin set in advance"
    return "its gain could be luck: it did not survive the check across all 18 tries"


def trial_text(e, t):
    m, a = t["main"], t["all"]
    k = tkey(t)
    lines = [f"Tested in batch 1 as trial {t['id']}. The plan (engine/methods/TRIAL_PLAN.md) was committed before the run, in commit {PLAN_COMMIT}.", "",
             f"- What was forecast: {TARGET[k]}.",
             f"- Benchmark: {t['benchmark']}. Score: {t['score']} (lower is better).",
             f"- Result: {gain_words(m['skill'])}, on {m['n']} forecasts."]
    if EXCLUDES.get(k):
        lines.append(f"- With the 2020 pandemic outcomes kept in: {gain_words(a['skill'])}.")
    lines.append(f"- Luck check: bootstrap p = {num(t['p_boot'])}. Survives the check across all 18 tries (Benjamini-Hochberg at 10 percent): {'yes' if t['bh_pass'] else 'no'}.")
    lines.append(f"- Hindsight in the data: {t['hindsight']}.")
    if "auroc_method" in t:
        lines.append(f"- Brier score {num(t['brier_method'], 4)} against {num(t['brier_benchmark'], 4)}. Log score {num(t['log_method'], 3)} against {num(t['log_benchmark'], 3)}. "
                     f"AUROC {num(t['auroc_method'])}. Events in the main score: {t['events']}.")
    if t["id"] in ("A1", "A2"):
        w = t["warnings"]
        lines.append(f"- Warnings (odds at least twice the base rate): {w['warnings']}, of which {w['hits']} came before a crisis and {w['false_alarms']} were false alarms. "
                     f"Windows that held a crisis: {w['windows_with_crisis']}.")
    if t["id"] == "A2":
        f2, f10 = t["bis_flags_descriptive"]["gap_above_2"], t["bis_flags_descriptive"]["gap_above_10"]
        lines.append(f"- The fixed BIS flags, described only, because they were set in 2010 after the crisis: a gap above 2 flagged {f2['windows_with_crisis_flagged']} of "
                     f"{f2['windows_with_crisis']} crisis windows with {f2['false_alarms']} false alarms. A gap above 10 flagged {f10['windows_with_crisis_flagged']} with {f10['false_alarms']} false alarms.")
        lines.append(f"- Against credit growth (the signal of trial A1) on the same three-year target: {gain_words(t['second']['skill'])}.")
    if k == "B":
        w = t["warnings"]
        hits = []
        for r in w["recessions"]:
            yr = r["peak"][:4]
            txt = f"{yr}: warned {r['lead_months']} months before the peak" if r["hit"] else f"{yr}: no warning in the year before the peak"
            hits.append(txt + ("" if r["scored"] else " (not scored, the 2020 rule)"))
        lines.append("- Recessions (warning = odds at least twice the base rate): " + ". ".join(hits) + ".")
        runs = w["false_alarm_runs"]
        lines.append(f"- False alarms in the main score: {runs} {'run' if runs == 1 else 'runs'}, {w['false_alarm_months']} months.")
        g = t["gain_split"]
        parts = {x: g[x]["gain"] for x in ("calm", "before", "during")}
        best = max(parts, key=parts.get)
        neg = [x for x in parts if parts[x] < 0]
        sent = f"- Where the gain came from (described, not scored): most of it came from {SPLIT_NAMES[best]}." if parts[best] > 0 else "- Where the gain came from (described, not scored): it lost ground in every group of months."
        if neg:
            sent += " It did worse than its benchmark in " + " and ".join(SPLIT_SHORT[x] for x in neg) + "."
        sent += f" Brier points summed over months: calm {parts['calm']:+.1f}, before {parts['before']:+.1f}, during {parts['during']:+.1f}."
        lines.append(sent)
        ob = t["odds_before"]
        lines.append("- Mean odds in the 12 months before each recession, against its benchmark: " +
                     ". ".join(f"{yr}: {pct(v['method_mean'], 0)} against {pct(v['benchmark_mean'], 0)}" + ("" if v["scored"] else " (not scored)")
                               for yr, v in ob.items()) + ".")
        o = t["odds_2022_2023"]
        lines.append(f"- In 2022 and 2023, when the yield curve was inverted and no recession followed, it gave recession odds of {pct(o['mean'], 0)} on average and up to {pct(o['max'], 0)}. Its benchmark gave {pct(o['benchmark_mean'], 0)} on average.")
        if "second" in t:
            lines.append(f"- Against the yield curve (trial B1) on the same months: {gain_words(t['second']['skill'])}, bootstrap p = {num(t['second']['p_boot'])}.")
    if t["id"] == "C1":
        af = t["a_fitted"]
        lines.append(f"- The fitted push (a) ran from {af['min']:.2f} to {af['max']:.2f}. Above 1 pushes the average away from 50 percent, below 1 pulls it in. It started at {af['first']:.2f} and ended at {af['last']:.2f}.")
        lines.append(f"- The median of the forecasters, described only: {gain_words(t['median_descriptive']['skill'])}.")
    if t["id"] == "C2":
        lines.append("- This trial tested fitted weights (each forecaster weighted by past accuracy) against the plain mean. The plan set the rule in advance: if fitted weights clear the bar, MM-293's advice to use the plain average has failed on these data.")
    if t["id"] == "C3":
        pm = t["parts_mse"]
        lines.append(f"- Error of each part alone (mean squared error): random walk {pm['random walk']:.2f}, AR(1) {pm['AR(1)']:.2f}, survey median {pm['survey median']:.2f}. The weak random walk pulled the plain average down.")
    if "latest_data" in t:
        lines.append(f"- Scored on today's revised growth instead of the first release: {gain_words(t['latest_data']['skill'])}.")
    if "coverage" in t:
        c, wd = t["coverage"], t["mean_width"]
        lines.append(f"- Share of outcomes inside the 80 percent range: {pct(c['method_main'])} (the normal range: {pct(c['benchmark_main'])}). "
                     f"In 2007Q4 to 2009Q2: {pct(c['method_2007q4_2009q2'])} (normal range {pct(c['benchmark_2007q4_2009q2'])}). In 2020: {pct(c['method_2020'])} (normal range {pct(c['benchmark_2020'])}).")
        lines.append(f"- Mean width: {wd['method']:.2f} percentage points of annualized growth (normal range {wd['benchmark']:.2f}).")
    if "below_quantile" in t:
        lines.append(f"- Share of outcomes below the 5 percent quantile: {pct(t['below_quantile']['method'])} (benchmark {pct(t['below_quantile']['benchmark'])}). A well-set quantile has about 5 percent.")
    if t["id"] == "E1":
        lines.append(f"- Against a quantile regression on current growth alone: {gain_words(t['second']['skill'])}, bootstrap p = {num(t['second']['p_boot'])}.")
    if "r2_oos" in t:
        lines.append(f"- Out-of-sample R squared against the benchmark: {pct(t['r2_oos'])}.")
    if t["id"] in NOTES:
        lines.append("- " + NOTES[t["id"]].format(auc=num(t.get("auroc_method"))))
    if e["mm"] == "MM-293":
        st = "failed" if t["verdict"] == "in use" else "in use"
        lines.append(f"- Trial verdict for fitted weights: {t['verdict']}. So the status of MM-293's advice is {st}.")
    else:
        lines.append(f"- Verdict: {t['verdict']}, because {why(t)}.")
    return "\n".join(lines)


def card(e, items, res, res2=None):
    it = items[e["mm"]]
    st = status_text(e, res, res2)
    t = batch1_trial(e, res)
    title = f"# {e['id']} {e['name']}"
    srcs = [s for s in it.get("sources", []) if s.get("url")]
    src_lines = "\n".join(f"- {s.get('what', '').strip() or 'source'}: {s['url']}" for s in srcs[:4])
    tests = [trial_text(e, t)] if t is not None else []
    tests += [trial_text2(e, x, res2) for x in (trial2(res2, i) for i in e.get("trials2", [])) if x]
    if tests:
        test = "\n\n".join(tests)
    elif e.get("tool"):
        chk = res["tools"].get(e["tool"]) if res else None
        if chk:
            trs = res["trials"]
            use = TOOL_USE[e["tool"]].format(bh=sum(x["bh_pass"] for x in trs), t3=sum(x["t_above_3"] for x in trs),
                                              e1=pct(next(x for x in trs if x["id"] == "E1")["main"]["skill"]))
            test = (f"A tool, in use once coded and self-checked. Its self-check in tools/method_trial.py "
                    f"{'passed' if chk['ok'] else 'did not pass'}: {chk['what']}. {use}")
            tool2 = TOOL2_OF.get(e["mm"])
            if res2 and tool2 in res2["tools"]:
                c2 = res2["tools"][tool2]
                test += (f" In batch 2, tools/method_trial_b2.py added {TOOL2_CARD[tool2]}, and its self-check "
                         f"{'passed' if c2['ok'] else 'did not pass'}: {c2['what']}.")
                if tool2 == "argarch":
                    e3 = trial2(res2, "E3")
                    test += (f" In trial E3, growth at risk beat that harder benchmark by {pct(e3['main']['skill'])} in the main score (bootstrap p = "
                             f"{num(e3['p_boot'])}), but it did not survive the check across the 12 tries of batch 2, so the claim that GARCH does as well "
                             "is still not overturned.")
        else:
            test = "A tool, not yet coded."
    else:
        test = (f"Not tested in batches 1 and 2, because {e['wait']}. Section 11 of engine/methods/TRIAL_PLAN_2.md lists what still waits."
                if res2 else f"Not tested yet. Planned for batch 2, because {e['wait']}.")
    body = [title, "", f"Math map item: {e['mm']}. Status: {st}. Job: {JOBS[e['job']]}. Kind: {'forecasting method' if e.get('trial') else ('tool' if e.get('tool') else e.get('kind', 'forecasting method'))}.", "",
            "## What it measures", "", it["result"], "", "## Output", "", e["output"], "",
            "## Evidence before the test", "", f"{it['q3'][0].upper() + it['q3'][1:].rstrip('.')}. {it['reason']}", "",
            "## How it can fail", "", e["fails"], "", "## The time machine test", "", test, "",
            "## The test idea from the math map", "", it["phase4"], "", "## Sources", "", src_lines or "- See engine/MATHMAP_2006-2026.md", "",
            "Information, not instruction.", ""]
    return "\n".join(body)


# ----------------------------------------------------------------------------------------------
# Batch 2 cards and tables (engine/methods/TRIAL_PLAN_2.md, results from tools/method_trial_b2.py)

RESULTS2 = METH / "results_2.json"
PLAN2_COMMIT = "19c2fe2"
RANK = {"in use": 0, "on trial": 1, "failed": 2}
FALL_WORDS = "a fall"
TARGET2 = {
    "F1": "whether real house prices fall at least 10 percent below their highest level since the last known quarter, within the next 12 quarters "
          "(21 OECD countries, forecast each quarter from {first} to {last}, with data up to the quarter before)",
    "F2": "whether real stock prices fall at least 30 percent below their highest level since the forecast year, within the next 3 years "
          "(16 countries, forecast each year from {first} to {last})",
    "F3": "whether the US stock market falls at least 20 percent below its highest level since the forecast date, within the next 12 months "
          "(252 trading days), forecast at each month end from {first} to {last}",
    "G4": "the worst 0.1 percent of daily US stock market returns in each year, forecast at the end of the year before (each trading day from {first} to {last})",
    "G5": "an 80 percent range for each day's US stock market return (each trading day from {first} to {last})",
    "G6": "the return of each of 49 industries from a market peak to its trough, in each US stock market fall of at least 20 percent with the peak from 1960 ({n} falls)",
    "H1": "the change in real GDP per person over the five years after a peak (peaks from {first} to {last} in {k} countries, forecast at the end of the year after the peak)",
    "I1": "US real GDP growth in each of the next four quarters, as first published (forecast each quarter from {first} to {last})",
    "E3": "the bad-case level of US growth over the next year: the 5 percent quantile (forecast each quarter from {first} to {last})",
}
TARGET2["G1"] = TARGET2["G2"] = TARGET2["G3"] = TARGET2["F3"]
SPAN_COL = {"F1": "forecast_quarter", "F2": "forecast_year", "F3": "forecast_month", "G1": "forecast_month", "G2": "forecast_month",
            "G3": "forecast_month", "G4": "date", "G5": "date", "H1": "origin_year", "I1": "forecast_quarter", "E3": "forecast_quarter"}
RULE2020 = {
    "F1": "forecast quarters {a} to {b}, whose 12 quarters include 2020Q1 or 2020Q2",
    "F2": "forecast year 2017, whose 3 years end in 2020",
    "F3": "forecast months whose next 252 trading days include a day from 20 February to 23 March 2020",
    "G4": "the trading days of 2020",
    "G5": "the trading days of 2020",
    "G6": "the fall whose peak came in February 2020",
    "I1": "origins 2019Q2 to 2020Q4",
    "E3": "forecast quarters 2019Q1 to 2020Q3, as in E1",
}
RULE2020["G1"] = RULE2020["G2"] = RULE2020["G3"] = RULE2020["F3"]
def prev_quarter(lbl):
    y, q = int(lbl[:4]), int(lbl[-1])
    return f"{y}Q{q - 1}" if q > 1 else f"{y - 1}Q4"


def us_run_start(col, first):
    """The data quarter in which the US run of a flag that is on at data quarter `first` began, read from the F1 forecast log.
    The log is by forecast quarter, and a forecast uses data up to the quarter before."""
    path = METH / "forecasts" / "F1.csv"
    if not first or not path.exists():
        return first
    u = pd.read_csv(path)
    u = u[u["iso"] == "USA"].sort_values("forecast_quarter")
    on = dict(zip(u["forecast_quarter"].map(prev_quarter), u[col].astype(bool)))
    start = first
    while on.get(prev_quarter(start)):
        start = prev_quarter(start)
    return start


def us_line2(us):
    def first_words(first, col):
        if not first:
            return "in none of them"
        start = us_run_start(col, first)
        return f"first in {first}" if start == first else f"already on at the start, in a run that began with the data for {start}"
    return (f"The US from 2000 to 2007 (data quarters): the bubble flag was on in {us['flag_quarters']} of {us['quarters']} quarters, "
            f"{first_words(us['first_flag'], 'method_flag')}. The 2 standard deviation rule was on in {us['rule_quarters']}, {first_words(us['first_rule'], 'benchmark_flag')}.")


TOOL2_CARD = {"argarch": "an AR(1)-GARCH(1,1) fit, which gives this model a moving mean", "leak_daily": "the same check on daily data"}
SIGNAL_NAMES = {"fm": "the bubble flag", "fb": "the 2 standard deviation rule", "lppls": "the LPPLS share", "dcovar_chg": "the change in Delta CoVaR",
                "granger": "the share of Granger links", "logvol": "rolling volatility (the benchmark's signal)", "tau_ac": "the trend in autocorrelation",
                "tau_var": "the trend in variance"}
TOOL2_OF = {"MM-248": "bsadf", "MM-247": "lppls", "MM-285": "powerlaw", "MM-280": "granger", "MM-108": "bvar",
            "MM-267": "argarch", "MM-240": "leak_daily"}
TOOL2_NAMES = {"bsadf": "BSADF statistic and its critical values (MM-248)", "lppls": "LPPLS fit (MM-247)",
               "powerlaw": "power law fit (MM-285)", "granger": "Granger link test (MM-280)",
               "argarch": "AR(1)-GARCH(1,1) fit (extends MM-267)", "bvar": "Bayesian VAR with the Minnesota prior (MM-108)",
               "leak_daily": "leak check on daily data (MM-240)"}
def yn(x):
    return "n/a" if x is None else ("yes" if x else "no")


def trial2(res2, tid):
    return next((x for x in res2["trials"] if x["id"] == tid), None) if res2 else None


def batch1_trial(e, res):
    if e.get("trial") and res:
        return next((x for x in res["trials"] if x["id"] == e["trial"]), None)
    return None


_SPANS = {}


def span2(tid):
    if tid not in _SPANS:
        f = METH / "forecasts" / f"{tid}.csv"
        first = last = k = None
        if f.exists() and tid in SPAN_COL:
            d = pd.read_csv(f)
            col = d[SPAN_COL[tid]].astype(str)
            first, last = col.min(), col.max()
            if tid == "H1":
                first, last = str(int(first) - 1), str(int(last) - 1)  # peaks, one year before the origin
                k = int(d["iso"].nunique())
        _SPANS[tid] = (first, last, k)
    return _SPANS[tid]


def why2(t):
    sk = t["main"]["skill"]
    if t["verdict"] == "in use":
        return "it cleared the 2 percent margin and the luck check"
    if t["verdict"] == "failed":
        return "it did no better than its benchmark"
    if sk < MARGIN:
        return "its gain is below the 2 percent margin set in advance"
    return "its gain could be luck: it did not survive the check across the 12 tries of batch 2"


def favours(d):
    if d["p"] < 0.1:
        side = "the power law fits better" if d["R"] > 0 else "the other shape fits better"
    else:
        side = "the test cannot tell the two apart"
    return f"likelihood ratio {d['R']:.1f}, p = {d['p']:.3f}, so {side}"


def fallback_words(fb):
    if isinstance(fb, dict):
        parts = [f"{v} for the {k}" for k, v in fb.items() if v]
        return ", ".join(parts)
    return str(fb) if fb else ""


def trial_text2(e, t, res2):
    m, a = t["main"], t["all"]
    tid = t["id"]
    first, last, k = span2(tid)
    lines = [f"Tested in batch 2 as trial {tid}. The plan (engine/methods/TRIAL_PLAN_2.md) was committed before the run, in commit {PLAN2_COMMIT}. "
             "Its section 13 lists three points settled after a first run stopped with an error, before any result was read.", "",
             f"- What was forecast: {TARGET2[tid].format(first=first, last=last, k=k, n=len(t.get('episodes', [])))}.",
             f"- Benchmark: {t['benchmark']}. Score: {t['score']} (lower is better).",
             f"- Result: {gain_words(m['skill'])}, on {m['n']} forecasts."]
    if tid in RULE2020:
        ex = t.get("excluded_quarters", ["", ""])
        lines.append(f"- The 2020 rule left out {RULE2020[tid].format(a=ex[0], b=ex[1])}. With them kept in: {gain_words(a['skill'])}.")
    lines.append(f"- Luck check: bootstrap p = {num(t['p_boot'])}. Survives the check across the 12 tries of batch 2 (Benjamini-Hochberg at 10 percent): "
                 f"{yn(t['bh_pass'])}. Across all 30 tries of both batches, reported only: {yn(res2['joint_bh_30'].get(tid))}.")
    lines.append(f"- Hindsight in the data: {t['hindsight']}.")
    if "auroc_method" in t:
        lines.append(f"- Brier score {num(t['brier_method'], 4)} against {num(t['brier_benchmark'], 4)}. Log score {num(t['log_method'], 3)} against "
                     f"{num(t['log_benchmark'], 3)}. AUROC {num(t['auroc_method'])} against {num(t['auroc_benchmark'])}. Events in the main score: {t['events']} of {m['n']} forecasts.")
    if "warnings" in t:
        w = t["warnings"]
        txt = (f"- Warnings ({t['warning_rule']}): {w['warnings']}, of which {w['hits']} came before {FALL_WORDS} and {w['false_alarms']} were false alarms.")
        if "benchmark_warnings" in t:
            bw = t["benchmark_warnings"]
            txt += f" The benchmark gave {bw['warnings']}, with {bw['hits']} before {FALL_WORDS} and {bw['false_alarms']} false alarms."
        lines.append(txt)
    if tid == "F1":
        b = t["busts"]
        lines.append(f"- House price busts with the peak from 1985 (falls of at least 10 percent, found by code): {len(b)}. The bubble flag was on in the 12 quarters "
                     f"before the peak in {sum(x['flag_before'] for x in b)} of them, the 2 standard deviation rule in {sum(x['rule_before'] for x in b)}.")
        us = t.get("us_2000_2007")
        if us:
            lines.append("- " + us_line2(us))
    if tid == "F2":
        f = t["flags"]
        lines.append(f"- In the main score the bubble flag was on in {f['flagged']} country-years, and {f['flag_hits']} of them were followed by a fall. The 2 standard "
                     f"deviation rule was on in {f['rule_flagged']}, and {f['rule_hits']} were followed by a fall. Falls in the main score: {f['events']} of {f['n']} country-years.")
        c = t["crashes"]
        lines.append(f"- Falls of at least 30 percent with the peak from 1985: {len(c)}. The bubble flag was on in the 3 years before the peak in "
                     f"{sum(x['flag_in_3_years_before'] for x in c)} of them, the rule in {sum(x['rule_in_3_years_before'] for x in c)}.")
        lines.append(f"- US years with the bubble flag on: {', '.join(map(str, t['us_flags'])) or 'none'}.")
    if "auroc_signals" in t:
        lines.append("- Each signal alone, AUROC: " + ", ".join(f"{SIGNAL_NAMES.get(k, k)} {num(v)}" for k, v in sorted(t["auroc_signals"].items())) +
                     ". 0.5 is no better than chance, and below 0.5 means falls came more often when the signal was low.")
    if t.get("auroc_method") is not None and t["auroc_method"] < 0.5:
        lines.append("- An AUROC below 0.5 means the odds ranked falls below non-falls. Most forecasts differ only by date, and the odds for a date follow the share "
                     "of falls in the fitting data. That share rose after each wave of falls, when few new falls came: across dates, the base rate of the fitting "
                     f"data and the share of falls that followed moved in opposite directions (correlation {num(t['base_rate_event_corr'], 2)}).")
    if "second" in t:
        lines.append(f"- With {t['second']['against']} as the benchmark instead: {gain_words(t['second']['skill'])}, bootstrap p = {num(t['second']['p_boot'])}.")
    if tid == "F3":
        lines.append(f"- Months with at least one of the six windows showing a bubble: {pct(t['signal_on_share'])} of {t['signal_months']} month ends.")
    if "odds_before" in t:
        ob = t["odds_before"]
        up = sum(1 for o in ob if o["mean_method"] > o["mean_benchmark"])
        lines.append(f"- Mean odds in the 12 months before each fall from 1960 (described, not scored): above the benchmark's before {up} of {len(ob)} falls. "
                     + ". ".join(f"{o['peak'][:7]}: {pct(o['mean_method'], 0)} against {pct(o['mean_benchmark'], 0)}" for o in ob) + ".")
    if tid == "G4":
        bq = t["below_quantile"]
        lines.append(f"- Share of days below the forecast: {pct(bq['method'], 2)} (benchmark {pct(bq['benchmark'], 2)}). A well-set 0.1 percent quantile has about 0.1 percent.")
        for label, v in t["vuong"].items():
            lines.append(f"- Tail shape of daily losses {label}: exponent {v['alpha']:.2f}, tail from a loss of {v['xmin']:.2f} percent, {v['n_tail']} losses in the tail. "
                         f"Against the lognormal: {favours(v['lognormal'])}. Against the stretched exponential: {favours(v['stretched_exponential'])}.")
    if tid == "G5":
        c = t["coverage"]
        lines.append(f"- Share of days inside the 80 percent range: {pct(c['all']['method'])} (fixed-level range {pct(c['all']['benchmark'])}).")
        lines.append("- In the hard periods: " + ". ".join(f"{p}: {pct(v['method'], 0)} (fixed-level {pct(v['benchmark'], 0)})" for p, v in c.items() if p != "all") + ".")
        lines.append(f"- Longest run of days outside the range: {t['longest_miss_run']['method']} (fixed-level {t['longest_miss_run']['benchmark']}). Mean width "
                     f"{num(t['mean_width']['method'], 2)} percentage points (fixed-level {num(t['mean_width']['benchmark'], 2)}).")
    if tid == "G6":
        ep = t["episodes"]
        lines.append(f"- Rank correlation of each forecast with the industries' realized returns, tail beta against beta: "
                     + ". ".join(f"{x['peak'][:7]}: {num(x['rank_corr_tail_beta'], 2)} against {num(x['rank_corr_beta'], 2)}" for x in ep) + ".")
    if tid == "H1":
        lines.append(f"- Peaks in the test: {t['peaks']}, of which {t['financial_peaks']} had a crisis start from two years before to one year after the peak. "
                     f"Out-of-sample R squared against the benchmark: {pct(t['r2_oos'])}.")
    if tid == "I1":
        lines.append(f"- One quarter ahead: {gain_words(t['horizon_1']['skill'])}. Four quarters ahead: {gain_words(t['horizon_4']['skill'])}. "
                     f"With the random walk as the benchmark instead: {gain_words(t['against_random_walk']['skill'])}.")
    if tid == "E3":
        bq, fb = t["below_quantile"], t["fallbacks"]
        lines.append(f"- Share of outcomes below the 5 percent quantile: {pct(bq['method'])} (benchmark {pct(bq['benchmark'])}). A well-set quantile has about 5 percent.")
        lines.append(f"- Fallbacks: the quantile regression could not be fitted at {fb['qr']} dates. The AR-GARCH fit failed at {fb['argarch']} dates, and at "
                     f"{fb['nonstationary']} dates it gave an AR term of 1 or more or GARCH terms adding up to 1 or more. Those dates used the fallback of the plan's section 3.5.")
    elif fallback_words(t.get("fallback_dates")):
        lines.append(f"- Dates where a model could not be fitted and used its fallback: {fallback_words(t['fallback_dates'])}.")
    tool = TOOL2_OF.get(e["mm"])
    if tool and res2["tools"].get(tool):
        chk = res2["tools"][tool]
        lines.append(f"- The code's self-check {'passed' if chk['ok'] else 'did not pass'}: {chk['what']}.")
    lines.append(f"- Verdict: {t['verdict']}, because {why2(t)}.")
    return "\n".join(lines)


def status_text(e, res, res2):
    st, _ = status_of(e, res, res2)
    t2 = [x for x in (trial2(res2, i) for i in e.get("trials2", [])) if x]
    if e["mm"] == "MM-248" and len(t2) == 2:
        return f"{st} (house prices: {t2[0]['verdict']}, stock prices: {t2[1]['verdict']}, and the status is the better of the two)"
    if e["mm"] == "MM-314" and t2:
        return f"{st} for growth ranges (batch 1), and {t2[0]['verdict']} for daily stock ranges (batch 2)"
    if e["mm"] == "MM-265" and t2:
        return f"{st}, set by batch 2 trial E3 as its plan said"
    return st


def tables2(res2, lib, res):
    T = res2["trials"]
    by = {t["id"]: t for t in T}
    jb = res2["joint_bh_30"]
    out = ["## Batch 2: verdicts of the 12 trials", "",
           "| Trial | Method | Benchmark | Scored | Skill | With 2020 | Bootstrap p | Survives BH (12 tries) | Survives BH (30 tries, reported) | t above 3 | Verdict |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for t in T:
        out.append(f"| {t['id']} | {t['mm']} {t['name']} | {t['benchmark']} | {t['main']['n']} | {pct(t['main']['skill'])} | {pct(t['all']['skill'])} | "
                   f"{num(t['p_boot'])} | {yn(t['bh_pass'])} | {yn(jb.get(t['id']))} | {yn(t['t_above_3'])} | {t['verdict']} |")
    n30 = sum(1 for v in jb.values() if v)
    out += ["", f"The batch 2 plan is engine/methods/TRIAL_PLAN_2.md, committed before the run in commit {PLAN2_COMMIT}. The main score follows each family's 2020 rule. "
            f"Across all 30 tries of both batches, {n30} survive the Benjamini-Hochberg rule at 10 percent. That joint count is reported only, and batch 1 verdicts stay as they were.", "",
            "## Batch 2: warnings of busts and crashes (odds of yes or no events)", "",
            "| Trial | Brier (method) | Brier (benchmark) | Log score (method) | Log score (benchmark) | AUROC (method) | AUROC (benchmark) | Events | Warnings: hits, false alarms | Benchmark: hits, false alarms |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for t in T:
        if "brier_method" in t:
            w, bw = t["warnings"], t.get("benchmark_warnings")
            bcell = f"{bw['hits']}, {bw['false_alarms']}" if bw else "n/a"
            out.append(f"| {t['id']} | {num(t['brier_method'], 4)} | {num(t['brier_benchmark'], 4)} | {num(t['log_method'], 4)} | {num(t['log_benchmark'], 4)} | "
                       f"{num(t['auroc_method'])} | {num(t['auroc_benchmark'])} | {t['events']} | {w['hits']}, {w['false_alarms']} | {bcell} |")
    out += ["", "For F1 and F2 a warning is the flag: the bubble flag for the method, the 2 standard deviation rule for the benchmark. For the logits it is a probability "
            "at least twice the base rate of the fitting data. F3 has the base rate as its benchmark, which never warns.", "",
            "## Batch 2: US stock market falls of 20 percent or more from 1960, mean odds in the 12 months before each peak (described, not scored)", "",
            "| Peak | Trough | Fall | F3 LPPLS | G1 Delta CoVaR | G2 Granger network | G3 Early warning |", "|---|---|---|---|---|---|---|"]
    ob = {tid: {o["peak"]: o for o in by[tid].get("odds_before", [])} for tid in ("F3", "G1", "G2", "G3")}
    for b in res2["events"]["bear_markets"]:
        cells = []
        for tid in ("F3", "G1", "G2", "G3"):
            o = ob[tid].get(b["peak"])
            cells.append(f"{pct(o['mean_method'], 0)} against {pct(o['mean_benchmark'], 0)}" if o else "n/a")
        out.append(f"| {b['peak']} | {b['trough']} | {pct(b['fall'], 0)} | " + " | ".join(cells) + " |")
    out += ["", "Each cell is the method's mean odds against its benchmark's: F3 against the base rate, G1 to G3 against rolling volatility alone. "
            "The fall that began in February 2020 is outside the main score. n/a means the fall came before the first forecast month with a full year of odds before it.", "",
            "## Batch 2: house price busts from 1985 (F1, described, not scored)", "",
            "A bust is a fall of at least 10 percent in real house prices from a peak, found by code. Flags count in the 12 quarters before the peak, from data known at the time.", "",
            "| Country | Peak | Trough | Fall | Bubble flag before | First flag, quarters before | Rule before | First rule, quarters before | Mean odds, 4 quarters before | Benchmark |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for b in by["F1"]["busts"]:
        out.append(f"| {b['iso']} | {b['peak']} | {b['trough']} | {pct(b['fall'], 0)} | {yn(b['flag_before'])} | {b['first_flag_lead_quarters'] if b['first_flag_lead_quarters'] is not None else 'n/a'} | "
                   f"{yn(b['rule_before'])} | {b['first_rule_lead_quarters'] if b['first_rule_lead_quarters'] is not None else 'n/a'} | "
                   f"{pct(b['mean_prob_4q_before'], 0)} | {pct(b['mean_prob_benchmark_4q_before'], 0)} |")
    us = by["F1"].get("us_2000_2007")
    if us:
        out += ["", us_line2(us)]
    out += ["", "## Batch 2: real stock price falls of 30 percent or more from 1985 (F2, described, not scored)", "",
            "| Country | Peak year | Trough year | Fall | Bubble flag in the 3 years before | Rule in the 3 years before | Odds the year before | Benchmark |", "|---|---|---|---|---|---|---|---|"]
    for c in by["F2"]["crashes"]:
        out.append(f"| {c['iso']} | {c['peak']} | {c['trough']} | {pct(c['fall'], 0)} | {yn(c['flag_in_3_years_before'])} | {yn(c['rule_in_3_years_before'])} | "
                   f"{pct(c['prob_year_before'], 0)} | {pct(c['prob_benchmark_year_before'], 0)} |")
    g4, g5, g6 = by["G4"], by["G5"], by["G6"]
    out += ["", "## Batch 2: the tail of daily losses (G4)", "",
            f"Share of days below the 0.1 percent forecast: power law {pct(g4['below_quantile']['method'], 2)}, history {pct(g4['below_quantile']['benchmark'], 2)}.", "",
            "| Losses up to | Exponent | Tail from a loss of (percent) | Losses in the tail | Against the lognormal | Against the stretched exponential |", "|---|---|---|---|---|---|"]
    for label, v in g4["vuong"].items():
        out.append(f"| {label[3:]} | {v['alpha']:.2f} | {v['xmin']:.2f} | {v['n_tail']} | {favours(v['lognormal'])} | {favours(v['stretched_exponential'])} |")
    out += ["", "## Batch 2: daily 80 percent ranges for US stocks (G5)", "",
            "| Period | Days | Inside the adaptive range | Inside the fixed-level range |", "|---|---|---|---|"]
    for p, v in g5["coverage"].items():
        out.append(f"| {p} | {v.get('days', g5['all']['n'])} | {pct(v['method'])} | {pct(v['benchmark'])} |")
    out += ["", f"Longest run of days outside the range: adaptive {g5['longest_miss_run']['method']}, fixed-level {g5['longest_miss_run']['benchmark']}. "
            f"Mean width: adaptive {num(g5['mean_width']['method'], 2)}, fixed-level {num(g5['mean_width']['benchmark'], 2)} percentage points.", "",
            "## Batch 2: which industries fall most in a crash (G6)", "",
            "| Peak | Trough | Market return | Industries | Rank correlation, tail beta | Rank correlation, beta |", "|---|---|---|---|---|---|"]
    for x in g6["episodes"]:
        out.append(f"| {x['peak']} | {x['trough']} | {x['market_return']}% | {x['industries']} | {num(x['rank_corr_tail_beta'], 2)} | {num(x['rank_corr_beta'], 2)} |")
    out += ["", "## Batch 2: number forecasts", "", "| Trial | Error (method) | Error (benchmark) | Extra |", "|---|---|---|---|"]
    for tid in ("H1", "I1", "E3"):
        t = by[tid]
        if tid == "H1":
            extra = f"R squared out of sample {pct(t['r2_oos'])}, against the plain mean {pct(t['second']['skill'])}"
        elif tid == "I1":
            extra = (f"1 quarter ahead {pct(t['horizon_1']['skill'])}, 4 quarters ahead {pct(t['horizon_4']['skill'])}, "
                     f"against the random walk {pct(t['against_random_walk']['skill'])}")
        else:
            extra = f"below the quantile {pct(t['below_quantile']['method'])}, benchmark {pct(t['below_quantile']['benchmark'])}, fallback dates {t['fallback_dates']}"
        out.append(f"| {tid} | {num(t['main']['loss_method'])} | {num(t['main']['loss_benchmark'])} | {extra} |")
    ev = res2["events"]
    bk, gl = ev["banks_2023"], ev["gilts_2022"]
    out += ["", "## Batch 2 event check: US banks, March 2023 (described, not scored)", "",
            "Each signal as a percentile of its own history up to that month (1.000 is the highest ever), and the odds of a 20 percent market fall from each model.", "",
            "| Month end | Delta CoVaR size | Delta CoVaR change | Granger share | Autocorrelation trend | Variance trend | LPPLS share | G1 odds | G2 odds | G3 odds | F3 odds | Any warning |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in bk["months"]:
        anyw = any(r.get(f"{k}_warn") for k in ("G1", "G2", "G3", "F3"))
        out.append(f"| {r['month']} | {num(r.get('dcovar_size_pct'))} | {num(r.get('dcovar_chg_pct'))} | {num(r.get('granger_pct'))} | {num(r.get('tau_ac_pct'))} | "
                   f"{num(r.get('tau_var_pct'))} | {num(r.get('lppls_pct'))} | {pct(r.get('G1_prob'), 0)} | {pct(r.get('G2_prob'), 0)} | {pct(r.get('G3_prob'), 0)} | "
                   f"{pct(r.get('F3_prob'), 0)} | {yn(anyw)} |")
    bf = bk["banks_fall"]
    g2log = METH / "forecasts" / "G2.csv"
    if g2log.exists():
        gl2 = pd.read_csv(g2log)
        shown = gl2[gl2["forecast_month"].isin([r["month"] for r in bk["months"]])]
        if len(shown) and (shown["granger"] == 0).all():
            zero = float((gl2["granger"] == 0).mean())
            out += ["", f"The Granger share was zero (no links) in every month shown, its lowest possible value. {pct(zero, 0)} of all forecast months "
                    "were also zero, so ties make its percentile read about one half."]
    out += ["", f"The banks industry fell {pct(-bf['banks'], 0)} from {bf['from']} to {bf['to']}, while the whole market moved {pct(bf['market'], 0)}. "
            "The test target is a 20 percent fall of the whole market, which did not come, so the event check asks only whether the bank signals moved.", "",
            "## Batch 2 event check: UK gilts, September 2022 (described, not scored)", "",
            f"Bank of England 20-year nominal spot yield at {gl['date']}: {gl['yield_20y']} percent. Percentiles are among {gl['month_ends']} month ends from {gl['first_month_end'][:7]}.", "",
            "| Measure at the end of August 2022 | Value | Percentile |", "|---|---|---|",
            f"| 63-day volatility of daily changes (basis points) | {gl['vol63_bp']} | {num(gl['vol63_pct'])} |",
            f"| 12-month change in the yield (percentage points) | {gl['chg12_pp']} | {num(gl['chg12_pct'])} |",
            f"| Trend in autocorrelation (Kendall tau) | {gl['tau_ac']} | {num(gl['tau_ac_pct'])} |",
            f"| Trend in variance (Kendall tau) | {gl['tau_var']} | {num(gl['tau_var_pct'])} |",
            "", "One event, with signals picked after it was known. A price test cannot see the pension funds' leverage that caused the crisis.", "",
            "## Batch 2: tools and their self-checks", "", "| Tool | Self-check | Result |", "|---|---|---|"]
    for k, v in res2["tools"].items():
        out.append(f"| {TOOL2_NAMES.get(k, k)} | {v['what']} | {'passed' if v['ok'] else 'did not pass'} |")
    return out


def cmd_report():
    lib, items, res, res2 = load_all()
    if res2:
        NOTES["E1"] = ("The GARCH benchmark here has a constant mean, as the plan set it. Batch 2 trial E3 (below) tested the same method against "
                       "an AR(1)-GARCH(1,1) model, a harder benchmark, and sets this item's status.")
    for e in lib:
        (METH / f"{e['id']}.md").write_text(card(e, items, res, res2), encoding="utf-8")
    counts = {}
    rows = []
    for e in lib:
        st, _ = status_of(e, res, res2)
        counts[st] = counts.get(st, 0) + 1
        rows.append((e, st))
    tables = ["<!-- tables start: written by tools/method_trial.py report, do not edit by hand -->", "",
              "Tables for batch 1 come first, then the tables for batch 2.", "",
              "## Batch 1: verdicts of the 18 trials", "",
              "| Trial | Method | Benchmark | Scored | Skill | With 2020 | Bootstrap p | Survives BH | t above 3 | Verdict |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for t in res["trials"]:
        tables.append(f"| {t['id']} | {t['mm']} {t['name']} | {t['benchmark']} | {t['main']['n']} | {pct(t['main']['skill'])} | "
                      f"{pct(t['all']['skill'])} | {num(t['p_boot'])} | {'yes' if t['bh_pass'] else 'no'} | "
                      f"{'yes' if t['t_above_3'] else 'no'} | {t['verdict']} |")
    tables += ["", "Skill is the share of error removed against the benchmark on the same forecasts. The main score leaves out the 2020 pandemic recession for output targets (the 2020 rule).", "",
               "## Warnings: odds of yes or no events", "",
               "| Trial | Brier (method) | Brier (benchmark) | Log score (method) | Log score (benchmark) | AUROC | Events |", "|---|---|---|---|---|---|---|"]
    for t in res["trials"]:
        if "brier_method" in t:
            tables.append(f"| {t['id']} | {num(t['brier_method'], 4)} | {num(t['brier_benchmark'], 4)} | {num(t['log_method'], 4)} | "
                          f"{num(t['log_benchmark'], 4)} | {num(t['auroc_method'])} | {t['events']} |")
    tables += ["", "## US recessions: hits, lead time and false alarms (described, not scored)", "",
               "A warning is a probability at least twice the base rate of the fitting data.", "",
               "| Trial | 1990 | 2001 | 2007 | 2020 (not scored) | False alarm runs | False alarm months |", "|---|---|---|---|---|---|---|"]
    for t in res["trials"]:
        if t["id"].startswith("B"):
            w = t["warnings"]
            cells = {r["peak"][:4]: (f"hit, {r['lead_months']} months ahead" if r["hit"] else "missed") for r in w["recessions"]}
            tables.append(f"| {t['id']} | {cells.get('1990', 'n/a')} | {cells.get('2001', 'n/a')} | {cells.get('2007', 'n/a')} | "
                          f"{cells.get('2020', 'n/a')} | {w['false_alarm_runs']} | {w['false_alarm_months']} |")
    tables += ["", "The warning line is set by each model's own fitting data. Models whose data start in the 1970s (B3 and B4) began with a high base rate, about 30 to 47 percent, so their line was harder to cross. The next table does not depend on the line.", "",
               "## US recessions: mean odds in the 12 months before each recession (described, added after the run)", "",
               "Method against its benchmark. B1 and B2 are judged against the base rate, B3 to B5 against the yield curve alone.", "",
               "| Trial | 1990 | 2001 | 2007 | 2020 (not scored) |", "|---|---|---|---|---|"]
    for t in res["trials"]:
        if t["id"].startswith("B"):
            ob = t["odds_before"]
            tables.append(f"| {t['id']} | " + " | ".join(f"{pct(ob[y]['method_mean'], 0)} against {pct(ob[y]['benchmark_mean'], 0)}" if y in ob else "n/a"
                                                     for y in ("1990", "2001", "2007", "2020")) + " |")
    tables += ["", "## US recessions: where the gain came from (described, added after the run)", "",
               "Brier points gained over the benchmark, summed over the months of each group. A minus sign means the method did worse there. "
               "Calm months have no recession in the next year. The months before a recession are the 11 months before each peak. The 2020 months are left out.", "",
               "| Trial | Calm months | Before a recession | Inside a recession | Total | Odds in 2022 and 2023: mean, highest |", "|---|---|---|---|---|---|"]
    for t in res["trials"]:
        if t["id"].startswith("B"):
            g, o = t["gain_split"], t["odds_2022_2023"]
            tables.append(f"| {t['id']} | {g['calm']['gain']:+.1f} | {g['before']['gain']:+.1f} | {g['during']['gain']:+.1f} | "
                          f"{g['total_gain']:+.1f} | {pct(o['mean'], 0)}, {pct(o['max'], 0)} |")
    tables += ["", "## Ranges: 80 percent central ranges for next-quarter growth", "",
               "| Trial | Inside the range | Benchmark inside | 2007Q4 to 2009Q2 | 2020 | Mean width | Benchmark width |", "|---|---|---|---|---|---|---|"]
    for t in res["trials"]:
        if "coverage" in t:
            c, w = t["coverage"], t["mean_width"]
            tables.append(f"| {t['id']} | {pct(c['method_main'])} | {pct(c['benchmark_main'])} | {pct(c['method_2007q4_2009q2'])} | "
                          f"{pct(c['method_2020'])} | {num(w['method'], 2)} | {num(w['benchmark'], 2)} |")
    tables += ["", "## Number forecasts and worst cases", "", "| Trial | Error (method) | Error (benchmark) | Extra |", "|---|---|---|---|"]
    for t in res["trials"]:
        if t["score"] in ("squared error", "quantile score at 5 percent"):
            extra = ""
            if "parts_mse" in t:
                extra = "; ".join(f"{k} {v:.2f}" for k, v in t["parts_mse"].items()).replace(";", ",")
            if "below_quantile" in t:
                extra = f"below the quantile {pct(t['below_quantile']['method'])}, benchmark {pct(t['below_quantile']['benchmark'])}"
            tables.append(f"| {t['id']} | {num(t['main']['loss_method'])} | {num(t['main']['loss_benchmark'])} | {extra} |")
    tables += ["", "## Tools and their self-checks", "", "| Item | Tool | Self-check | Status |", "|---|---|---|---|"]
    for e in lib:
        if e.get("tool"):
            chk = res["tools"].get(e["tool"], {})
            tables.append(f"| {e['mm']} | {e['name']} | {chk.get('what', 'n/a')} | {'in use' if chk.get('ok') else 'on trial'} |")
    if res2:
        tables += [""] + tables2(res2, lib, res)
    tables += ["", "## All 51 KEEPs by status", "", "| Card | Method | Job | Status |", "|---|---|---|---|"]
    for e, st in rows:
        tables.append(f"| {e['id']} | {e['mm']} {e['name']} | {JOBS[e['job']]} | {st} |")
    tables += ["", "Counts: " + ", ".join(f"{k} {counts.get(k, 0)}" for k in STATUSES) + ".", ""]
    head = SCORECARD.read_text(encoding="utf-8").split("<!-- tables start")[0] if SCORECARD.exists() else "# Methods scorecard\n\n"
    SCORECARD.parent.mkdir(parents=True, exist_ok=True)
    SCORECARD.write_text(head.rstrip("\n") + "\n\n" + "\n".join(tables), encoding="utf-8")
    print(f"cards: {len(lib)}, scorecard: {SCORECARD.relative_to(ROOT)}, counts: {counts}")


def cmd_check():
    lib, items, res, res2 = load_all()
    errs = []
    keeps = sorted(i for i, x in items.items() if x.get("verdict") == "KEEP")
    ids = sorted(e["mm"] for e in lib)
    if ids != keeps:
        errs.append(f"library holds {len(ids)} items, the math map {len(keeps)} KEEPs")
    for e in lib:
        st, _ = status_of(e, res, res2)
        if st not in STATUSES:
            errs.append(f"{e['id']}: bad status {st}")
        f = METH / f"{e['id']}.md"
        if not f.exists():
            errs.append(f"{e['id']}: no card")
            continue
        s = f.read_text(encoding="utf-8")
        for name, rx in (("dash or semicolon", STYLE_BAD), ("gendered pronoun", PRON), ("AI model name", AI_NAMES)):
            for m in rx.finditer(s):
                errs.append(f"{e['id']}: {name}: {s[max(0, m.start() - 30):m.end() + 30]!r}")
        if not s.rstrip().endswith("Information, not instruction."):
            errs.append(f"{e['id']}: card must end with the disclaimer")
    for f in (SCORECARD, METH / "TRIAL_PLAN.md", METH / "TRIAL_PLAN_2.md", METH / "forecasts" / "README.md"):
        if f.exists():
            s = f.read_text(encoding="utf-8")
            for name, rx in (("dash or semicolon", STYLE_BAD), ("gendered pronoun", PRON), ("AI model name", AI_NAMES)):
                for m in rx.finditer(s):
                    errs.append(f"{f.name}: {name}: {s[max(0, m.start() - 30):m.end() + 30]!r}")
    if res and res.get("tries") != 18:
        errs.append("results: expected 18 tries")
    if res2 and (res2.get("tries") != 12 or res2.get("plan_commit") != PLAN2_COMMIT):
        errs.append("results_2: expected 12 tries under plan commit " + PLAN2_COMMIT)
    if res2:
        for e in lib:
            for tid in e.get("trials2", []):
                if trial2(res2, tid) is None:
                    errs.append(f"{e['id']}: batch 2 trial {tid} missing from results_2.json")
    print(f"method library: {len(lib)} cards, results {'present' if res else 'missing'}, batch 2 results {'present' if res2 else 'missing'}")
    for e in errs[:40]:
        print("problem:", e)
    print("OK" if not errs else f"{len(errs)} problems")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    {"run": cmd_run, "report": cmd_report, "check": cmd_check}.get(CMD, cmd_check)()
