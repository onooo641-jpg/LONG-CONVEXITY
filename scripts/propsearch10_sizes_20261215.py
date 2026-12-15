# ruff: noqa: I001  (P879 first: it sets the #877/AUDITW model flags)
"""PROPSEARCH10 Addendum B: 100K/150K accounts at Lucid, TTP Prime and Elevate X for Z
(docs/PREREG_PROPSEARCH10_20261215.md, Addendum B).

    uv run python -m scripts.propsearch10_sizes_20261215 | tee docs/jx_runs/propsearch10_sizes_20261215.txt
"""
from __future__ import annotations

import contextlib
import dataclasses as dc
import io
import math
import multiprocessing as mp
import sys

import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import scripts.lucid_levers_879_20261208 as P879
    import scripts.firmfit_20261208 as FF
    import scripts.ps9_elevate_20261209 as EL
    import scripts.ttp_reopen_20261209 as TT
sys.argv = sys.argv[:1]

L, C850, M, P877 = P879.L, P879.C850, FF.M, FF.P877
WINS = ("VALIDATE", "HOLDOUT")
RISKS = (1300, 1950, 2925)
N = 5
FEES_YR = 12 * 49.0          # CrossTrade, one per firm here (as Stage A)
TOPSTEP_ROI = 0.49           # Stage A: Topstep Z $1,300 x5
INF = math.inf

# TTP Prime (thetradingpit.com/futures, official): size -> (price, reset, drawdown, daily pause, target, eval micros,
# earning ladder, reward cap)
TTP = {
    50: (99.0, 79.0, 2000.0, 1000.0, 3000.0, 50, ((2500.0, 20), (5000.0, 30), (INF, 40)), 2000.0),
    100: (189.0, 149.0, 3000.0, 2000.0, 6000.0, 100, ((2500.0, 30), (5000.0, 40), (INF, 50)), 2500.0),
    150: (289.0, 229.0, 4500.0, 3000.0, 9000.0, 150, ((2500.0, 50), (5000.0, 70), (INF, 100)), 3000.0),
}
TTP_BASE = TT.RULES
# Elevate X Titan TrueEdge (elevatexfutures.com, official): size -> (target, trailing loss, DLL, monthly, reset,
# activation, payout per session, cap per account, max micros). None = not shown officially -> size not priced.
ELEV = {
    50: (3000.0, 2000.0, 1000.0, 28.60, 53.0, 53.0, 2000.0, 10000.0, 40),
    100: None,
    150: None,
}


def lucid(size, risk, late, w):
    dll = P879.set_size(size, "base")
    st = [t for t in (M.capped(M.window(C850.recost(t, "A"), w), dll) for t in FF.accounts("Z", risk, late)[:N]) if len(t)]
    rows, _, _ = L.plan(st, False, True, True)
    s = L.series(rows, w)
    _, yr, _ = M.pstats(s, w)
    days = np.asarray((s.index - s.index[0]).days, dtype=float)
    _, _, cash = M.pstats(s - FEES_YR / 365.25 * days, w)
    return P877.fx(yr) - FEES_YR, cash


def ttp(size, risk, late, w):
    price, reset, dd, pause, tgt, emax, ladder, cap = TTP[size]
    TT.RULES = dc.replace(TTP_BASE, one_time_price=price, reset=reset, profit_target=tgt, loss_limit=dd,
                          funded_loss_limit=dd, mll_locks_at=dd, combine_max_contracts=emax, ladder=ladder, payout_cap=cap)
    TT.DAILY_PAUSE = pause
    TT.MODE["dll"] = True
    return TT.price("Z", risk, late, w, N)


def elevate(size, risk, late, w):
    tgt, ll, dll, monthly, reset, act, per, cap, emax = ELEV[size]
    rules = dc.replace(EL.STD, profit_target=tgt, loss_limit=ll, funded_loss_limit=ll, mll_locks_at=ll,
                       payout_buffer=ll, payout_cap=per, max_paid_per_xfa=cap, monthly=monthly, reset=reset,
                       activation=act, combine_max_contracts=emax)
    EL.DLL = dll
    return EL.price(FF.accounts("Z", risk, late), w, N, rules)


FIRMS = {"Lucid": lucid, "TTP Prime": ttp, "Elevate X": elevate}


def sizes(firm):
    return [s for s in (50, 100, 150) if firm != "Elevate X" or ELEV[s] is not None]


def job(args):
    firm, size, risk, late, w = args
    return args, FIRMS[firm](size, risk, late, w)


def main() -> int:
    specs = [("friend", "Z", (r, lt)) for r in RISKS for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (_, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    cells = [(f, s, r) for f in FIRMS for s in sizes(f) for r in ((1300,) if s == 50 else RISKS)]
    jobs = [(f, s, r, lt, w) for f, s, r in cells for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))

    def cell(f, s, r):
        v = {w: min(R[(f, s, r, lt, w)][0] for lt in (False, True)) for w in WINS}
        cash = max(R[(f, s, r, lt, w)][1] for lt in (False, True) for w in WINS)
        return v, cash, (v["HOLDOUT"] / cash if cash > 0 else float("nan"))

    print("PROPSEARCH10 Addendum B: Z on 50K/100K/150K, 5 accounts per firm; worse of on-time and 1 min late; net $/yr\n"
          "after firm costs, FX and CrossTrade; cash = max hole 2021-26 (incl. CrossTrade); ROI = 2024-26 $/yr / cash\n")
    print(f"{'firm':<11}{'size':>6}{'risk':>7}{'2021-23':>10}{'2024-26':>10}{'cash':>9}{'ROI':>7}")
    for f, s, r in cells:
        v, cash, roi = cell(f, s, r)
        print(f"{f:<11}{str(s) + 'K':>6}{r:>7,}{v['VALIDATE']:>10,.0f}{v['HOLDOUT']:>10,.0f}{cash:>9,.0f}{roi:>7.0%}")
    if any(ELEV[s] is None for s in (100, 150)):
        print("\nElevate X 100K/150K not priced: target/loss/DLL not shown on an official page (prereg rule).")
    print("\nVerdict (bigger size+risk chosen by 2021-23; PASS: 2021-23 >= 0, 2024-26 above the firm's 50K, ROI >= 49%)")
    for f in FIRMS:
        big = [(s, r) for s in sizes(f) if s > 50 for r in RISKS]
        if not big:
            print(f"  {f:<11} no bigger size priced")
            continue
        s, r = max(big, key=lambda x: cell(f, *x)[0]["VALIDATE"])
        v, cash, roi = cell(f, s, r)
        v50, c50, roi50 = cell(f, 50, 1300)
        ok = v["VALIDATE"] >= 0 and v["HOLDOUT"] > v50["HOLDOUT"] and roi >= TOPSTEP_ROI
        print(f"  {f:<11} {s}K ${r:,}: 2021-23 {v['VALIDATE']:>8,.0f}, 2024-26 {v['HOLDOUT']:>8,.0f}, cash {cash:>7,.0f},"
              f" ROI {roi:>5.0%} | 50K: {v50['HOLDOUT']:>8,.0f} on {c50:>7,.0f} ({roi50:.0%}) -> {'PASS' if ok else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
