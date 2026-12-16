"""CFDNEW Addendum G (docs/PREREG_CFDNEW_20261216.md): independent simulator for OFP Classic/Plus live rules.
Does not call recycle() or M.series; compares with the engine on the same trades.

    uv run python -m scripts.cfdnew_indep_20261216 | tee docs/jx_runs/cfdnew_indep_20261216.txt
"""
from __future__ import annotations

import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

import scripts.cfdnew_ofp_20261216 as O
import scripts.cfdnew_ofp3_20261216 as O3

C = O.C
SIZE, LEV, PTS, FX = 100_000, 20, 1.5, 0.015
WIN = {"16-20": ("2016-01-01", "2021-01-01"), "21-23": ("2021-01-01", "2024-01-01"),
       "24-26": ("2024-01-01", C.M.WIN["HOLDOUT"][1])}
ENG_W = {"16-20": "SEARCH", "21-23": "VALIDATE", "24-26": "HOLDOUT"}
# name -> (fee, floor, daily, consistency, min days, min withdrawal, S, k, risk)
CASES = {"Classic $335": (335.0, .06, .03, .20, 0, 5000.0, 30, 1, .02),
         "Plus $670": (670.0, .05, .03, None, 5, 5000.0, 15, 4, .02)}
SEEDS = range(1, 21)


def indep(t, fee, floor, daily, cons, mindays, minw, lo, hi):
    lo, hi = pd.Timestamp(lo, tz="UTC"), pd.Timestamp(hi, tz="UTC")
    t = t[(t.entry_ts >= lo) & (t.entry_ts < hi)]
    step = pd.Timedelta(days=14)
    cash, flow = -fee, [(lo, -fee)]
    bal = best = 0.0
    ndays, start, rev = 0, None, None
    buys, pays = 1, 0

    def review(now):
        nonlocal rev, bal, best, ndays, cash, pays
        while rev is not None and rev <= now:
            ok = bal >= max(minw, 1e-9) and (cons is None or best <= cons * bal) and ndays >= mindays
            if ok:
                cash += 0.8 * bal
                flow.append((rev, 0.8 * bal))
                pays += 1
                bal = best = 0.0
                ndays = 0
            rev += step

    for r in t.itertuples():
        review(r.entry_ts)
        if start is None:
            start = r.entry_ts
            rev = start + step
        if bal - r.mae_usd <= -floor * SIZE or r.mae_usd >= daily * SIZE:
            cash -= fee
            flow.append((r.exit_ts, -fee))
            buys += 1
            bal = best = 0.0
            ndays, start, rev = 0, None, None
            continue
        bal += r.net_pnl
        best = max(best, r.net_pnl)
        ndays += 1
    review(hi)
    yrs = (hi - lo).days / 365.25
    s = pd.Series([f for _, f in flow]).cumsum()
    s = pd.concat([pd.Series([0.0]), s])
    dip = max(-float((s - s.cummax().clip(lower=0)).min()), 0.0)
    yr = cash / yrs
    return (yr * (1 - FX) if yr > 0 else yr), dip, buys, pays


def cell(args):
    name, seed = args
    fee, floor, daily, cons, mindays, minw, S, k, rk = CASES[name]
    b = C.base(C.random_rows(seed, S, k))
    t = C.book(b, lambda x: np.full(len(x), rk * SIZE / (S * 2.0)), SIZE, LEV, PTS, 0.0)
    out = {}
    for w, (lo, hi) in WIN.items():
        out[w] = indep(t, fee, floor, daily, cons, mindays, minw, lo, hi)
    if name.startswith("Classic"):
        rules = O3.rules("OFP-CLASSIC-LIVE (a) min withdrawal $5,000 [judged]", fee)
    else:
        import dataclasses as dc
        rules = dc.replace(C.inst(.05, .03, None, .80, fee, None), payout_review_days=14.0, payout_min=5000.0,
                           consistency_target=1e9, consistency_days=5)
    eng = {}
    for w in WIN:
        s = C.M.series(t, rules, None, ENG_W[w])
        _, yr, dip = C.M.pstats(s, ENG_W[w])
        eng[w] = ((yr * (1 - FX) if yr > 0 else yr), dip)
    return args, out, eng


def main() -> int:
    C.init()
    jobs = [(n, s) for n in CASES for s in SEEDS]
    with mp.Pool() as pool:
        res = pool.map(cell, jobs)
    print("CFDNEW Addendum G: independent simulator vs engine, OFP live rules, random brackets, 20 seeds.\n")
    for n in CASES:
        rows = [(a[1], o, e) for a, o, e in res if a[0] == n]
        print(f"{n}  (indep $/yr | engine $/yr | indep accounts bought, payouts)")
        for seed, o, e in rows:
            print(f"  seed {seed:>2}  " + "  ".join(
                f"{w} {o[w][0]:>8,.0f} | {e[w][0]:>8,.0f} ({o[w][2]:>2},{o[w][3]:>3})" for w in WIN))
        print("  MEDIAN   " + "  ".join(
            f"{w} {np.median([o[w][0] for _, o, _ in rows]):>8,.0f} | {np.median([e[w][0] for _, _, e in rows]):>8,.0f}"
            for w in WIN))
        print("  cash needed (median worst dip) 24-26: indep "
              f"{np.median([o['24-26'][1] for _, o, _ in rows]):,.0f} | engine {np.median([e['24-26'][1] for _, _, e in rows]):,.0f}")
        print("  seeds > 0 (indep): " + ", ".join(
            f"{w} {np.mean([o[w][0] > 0 for _, o, _ in rows]):.0%}" for w in WIN) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
