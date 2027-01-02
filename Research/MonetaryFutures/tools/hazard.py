#!/usr/bin/env python3
"""Odds per quarter and odds over a window, for the Fault Line seat (plan version 7.0, Phase 5).

A break has a clock. The seat writes its odds as a hazard for each quarter ahead: the chance that
the break happens in that quarter if it has not happened before. This tool turns those numbers
into the chance by the end of each quarter, and back, scores a path so that being early costs
points (the R-CLOCK proposal), and combines blind numbers.

Usage, from the MonetaryFutures folder (all chances in percent):
  python3 -I tools/hazard.py window H1 H2 ...
      Per-quarter hazards in, then for each quarter: the chance it first happens in that quarter,
      and the chance it has happened by the end of that quarter.
  python3 -I tools/hazard.py spread P N
      A chance P over a window of N quarters, spread as one constant hazard per quarter.
  python3 -I tools/hazard.py rate K M Q [N]
      A base rate of K events in M windows of Q quarters, as a hazard per quarter, and the chance
      over N quarters (default Q).
  python3 -I tools/hazard.py score H1 H2 ... --event K|none
      Score a hazard path against what happened: K is the quarter of the break (1 = the first
      quarter of the path), or none. Gives the Brier score of each live quarter, their mean, the
      Brier score of the whole window, and the share of the first-break odds placed before the
      break (how early the path was).
  python3 -I tools/hazard.py combine P1 P2 ... [--a A] [--others S1 S2 ...]
      Blind numbers: the mean of their log odds, extremized with factor A (the MM-290 form,
      p^A / (p^A + (1-p)^A), A = 1 leaves it as it is). With --others (each estimator's guess of
      the average number the others will give, in the same order), it adds the surprise used by the
      surprisingly popular trial (MM-292). The trial only logs the surprise: it moves no number.
  python3 -I tools/hazard.py check
      Self-check.

Information, not instruction.
"""
import math
import sys

EPS = 1e-9


def _p(x):
    """A percent from the command line as a chance between 0 and 1."""
    v = float(x) / 100.0
    if not 0.0 <= v <= 1.0:
        raise ValueError(f"{x} is not a percent from 0 to 100")
    return v


def window(h):
    """Hazards in, (first, by_end) out: the chance the break first happens in quarter k, and the
    chance it has happened by the end of quarter k."""
    surv, first, by_end = 1.0, [], []
    for x in h:
        first.append(surv * x)
        surv *= 1.0 - x
        by_end.append(1.0 - surv)
    return first, by_end


def spread(p, n):
    """One constant hazard per quarter that gives chance p over n quarters."""
    if n < 1:
        raise ValueError("a window needs at least one quarter")
    return 1.0 - (1.0 - p) ** (1.0 / n)


def rate(k, m, q):
    """K events in M windows of Q quarters, as a hazard per quarter. Also the Jeffreys value,
    (K + 0.5) / (M + 1), which keeps a rate of 0 of M from reading as impossible."""
    if m <= 0 or q <= 0 or not 0 <= k <= m:
        raise ValueError("need 0 <= K <= M, M > 0 and Q > 0")
    raw = k / m
    jeff = (k + 0.5) / (m + 1.0)
    return spread(raw, q), spread(jeff, q), raw, jeff


def score(h, event):
    """Score a hazard path. event is the quarter of the break (1-based) or None.
    The quarters scored are the live ones: up to and including the break, or all of them."""
    n = len(h)
    live = n if event is None or event > n else event
    per = []
    for k in range(live):
        y = 1.0 if (event is not None and k + 1 == event) else 0.0
        per.append((h[k] - y) ** 2)
    first, by_end = window(h)
    hit = 1.0 if (event is not None and event <= n) else 0.0
    out = {
        "quarters_scored": live,
        "brier_per_quarter": per,
        "brier_mean": sum(per) / len(per) if per else float("nan"),
        "window_chance": by_end[-1] if by_end else 0.0,
        "window_brier": ((by_end[-1] if by_end else 0.0) - hit) ** 2,
        "happened": bool(hit),
    }
    if hit:
        before = sum(first[: event - 1])
        out["early_share"] = before / by_end[-1] if by_end[-1] > EPS else float("nan")
        out["late_share"] = (by_end[-1] - before - first[event - 1]) / by_end[-1] if by_end[-1] > EPS else float("nan")
    return out


def logit(p):
    p = min(max(p, EPS), 1.0 - EPS)
    return math.log(p / (1.0 - p))


def inv_logit(z):
    return 1.0 / (1.0 + math.exp(-z))


def extremize(p, a):
    p = min(max(p, 0.0), 1.0)
    num = p ** a
    den = num + (1.0 - p) ** a
    return num / den if den > 0 else 0.5


def combine(ps, a=1.0, others=None):
    """Mean of log odds, then the MM-290 extremizing form. With others, the surprise for the
    surprisingly popular trial: the actual mean and vote share against what the estimators
    guessed the others would give."""
    if not ps:
        raise ValueError("no numbers to combine")
    lo = inv_logit(sum(logit(p) for p in ps) / len(ps))
    out = {"n": len(ps), "logodds_mean": lo, "extremized": extremize(lo, a), "a": a,
           "plain_mean": sum(ps) / len(ps)}
    if others is not None:
        if len(others) != len(ps):
            raise ValueError("give one guess about the others for each estimator")
        actual_mean = sum(ps) / len(ps)
        guessed_mean = sum(others) / len(others)
        surprise = actual_mean - guessed_mean
        out.update({
            "actual_mean": actual_mean, "guessed_mean": guessed_mean, "surprise_mean": surprise,
            "lean": "up" if surprise > 0.005 else ("down" if surprise < -0.005 else "none"),
            "note": "trial only (MM-292): logged, never used to move a number",
        })
    return out


def sp_votes(votes_yes, n, predicted_yes_shares):
    """The surprisingly popular answer for a yes or no question (the method of a 2017 Nature paper on the single-question crowd wisdom problem, MM-292):
    the answer that is more popular than people predicted."""
    actual = votes_yes / n
    pred = sum(predicted_yes_shares) / len(predicted_yes_shares)
    if abs(actual - pred) < EPS:
        return "tie", actual, pred
    return ("yes" if actual > pred else "no"), actual, pred


# ----------------------------------------------------------------------------------------------

def _fmt(x):
    return f"{100 * x:.1f}"


def _quarter_args(args):
    hs = []
    for a in args:
        if a.startswith("--"):
            break
        hs.append(_p(a))
    return hs


def cmd_check():
    errs = []
    # 1. A constant hazard from spread() gives back the window chance.
    for p, n in ((0.30, 4), (0.05, 8), (0.9, 2)):
        h = spread(p, n)
        _, by_end = window([h] * n)
        if abs(by_end[-1] - p) > 1e-12:
            errs.append(f"spread and window disagree for {p} over {n}")
    # 2. First-break chances add up to the chance by the end.
    first, by_end = window([0.02, 0.05, 0.10, 0.03])
    if abs(sum(first) - by_end[-1]) > 1e-12:
        errs.append("first-break chances do not add up")
    # 3. The Desk's scenario base rate (6 of 28 two-year windows) as a hazard per quarter.
    h, hj, raw, jeff = rate(6, 28, 8)
    if abs(raw - 6 / 28) > 1e-12 or abs(h - (1 - (1 - 6 / 28) ** (1 / 8))) > 1e-12 or not hj > h:
        errs.append("rate() is wrong")
    # 4. A perfect path scores 0, a path that is one quarter early scores worse than an on-time one.
    perfect = score([0.0, 0.0, 1.0, 0.0], 3)
    if perfect["brier_mean"] > 1e-12 or perfect["window_brier"] > 1e-12:
        errs.append("a perfect path does not score 0")
    early = score([0.0, 0.9, 0.1, 0.0], 3)
    ontime = score([0.0, 0.1, 0.9, 0.0], 3)
    if not early["brier_mean"] > ontime["brier_mean"] or not early["early_share"] > ontime["early_share"]:
        errs.append("being early is not scored worse")
    # 5. A false alarm costs its window chance squared.
    fa = score([0.2, 0.2], None)
    if abs(fa["window_brier"] - (1 - 0.8 * 0.8) ** 2) > 1e-12 or fa["quarters_scored"] != 2:
        errs.append("a false alarm is scored wrong")
    # 6. Combining: identical numbers give the same number, a = 1 changes nothing, a > 1 pushes out.
    c = combine([0.3, 0.3, 0.3])
    if abs(c["logodds_mean"] - 0.3) > 1e-9 or abs(c["extremized"] - 0.3) > 1e-9:
        errs.append("combine() changes identical numbers")
    if not combine([0.3], a=2.0)["extremized"] < 0.3 or not combine([0.7], a=2.0)["extremized"] > 0.7:
        errs.append("extremizing does not push away from 50")
    # 7. The surprisingly popular answer: the classic test where most say yes but predict even more
    #    yes, and a minority knows the answer is no.
    ans, actual, pred = sp_votes(13, 20, [0.85] * 13 + [0.6] * 7)
    if ans != "no":
        errs.append(f"surprisingly popular test gave {ans}, expected no")
    s = combine([0.2, 0.25, 0.6], others=[0.2, 0.2, 0.2])
    if not abs(s["surprise_mean"] - (0.35 - 0.2)) < 1e-12 or s["lean"] != "up":
        errs.append("surprise in combine() is wrong")
    print("hazard self-check:", "OK" if not errs else f"{len(errs)} problems")
    for e in errs:
        print("problem:", e)
    return 1 if errs else 0


def main(argv):
    if not argv:
        print(__doc__)
        return 0
    cmd, args = argv[0], argv[1:]
    if cmd == "window":
        hs = _quarter_args(args)
        first, by_end = window(hs)
        print("quarter  hazard  first_in_quarter  by_end")
        for k, (h, f, b) in enumerate(zip(hs, first, by_end), 1):
            print(f"Q{k:<6} {_fmt(h):>6}  {_fmt(f):>16}  {_fmt(b):>6}")
        return 0
    if cmd == "spread":
        p, n = _p(args[0]), int(args[1])
        print(f"constant hazard per quarter: {_fmt(spread(p, n))} percent, for {_fmt(p)} percent over {n} quarters")
        return 0
    if cmd == "rate":
        k, m, q = int(args[0]), int(args[1]), int(args[2])
        n = int(args[3]) if len(args) > 3 else q
        h, hj, raw, jeff = rate(k, m, q)
        print(f"base rate {k} of {m} windows of {q} quarters = {_fmt(raw)} percent a window")
        print(f"hazard per quarter {_fmt(h)} percent, chance over {n} quarters {_fmt(1 - (1 - h) ** n)} percent")
        print(f"Jeffreys value {_fmt(jeff)} percent a window, hazard {_fmt(hj)}, over {n} quarters {_fmt(1 - (1 - hj) ** n)}")
        return 0
    if cmd == "score":
        hs = _quarter_args(args)
        ev = args[args.index("--event") + 1] if "--event" in args else "none"
        res = score(hs, None if ev == "none" else int(ev))
        print(f"quarters scored {res['quarters_scored']}, mean Brier per quarter {res['brier_mean']:.4f}")
        print(f"window chance {_fmt(res['window_chance'])} percent, window Brier {res['window_brier']:.4f}, happened {res['happened']}")
        if "early_share" in res:
            print(f"share of first-break odds before the break {_fmt(res['early_share'])} percent, after it {_fmt(res['late_share'])} percent")
        return 0
    if cmd == "combine":
        ps = _quarter_args(args)
        a = float(args[args.index("--a") + 1]) if "--a" in args else 1.0
        others = None
        if "--others" in args:
            others = [_p(x) for x in args[args.index("--others") + 1:] if not x.startswith("--")][: len(ps)]
        res = combine(ps, a, others)
        print(f"{res['n']} numbers: plain mean {_fmt(res['plain_mean'])}, log-odds mean {_fmt(res['logodds_mean'])}, "
              f"extremized with a = {a:g}: {_fmt(res['extremized'])}")
        if others is not None:
            print(f"surprise: actual mean {_fmt(res['actual_mean'])} against guessed {_fmt(res['guessed_mean'])}, "
                  f"{_fmt(res['surprise_mean'])} points, lean {res['lean']}. {res['note']}")
        return 0
    if cmd == "sp":
        yes, n = int(args[0]), int(args[1])
        shares = [_p(x) for x in args[2:]]
        if len(shares) != n or not 0 <= yes <= n:
            raise ValueError("give YES, N and N guessed shares")
        ans, actual, pred = sp_votes(yes, n, shares)
        print(f"yes share {_fmt(actual)} against guessed {_fmt(pred)}: the surprisingly popular answer is {ans}. "
              "Trial only (MM-292): logged, never used to move a number")
        return 0
    if cmd == "check":
        return cmd_check()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
