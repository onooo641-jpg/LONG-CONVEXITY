# ruff: noqa: I001
"""PROPSEARCH10 addendum A: Lucid + TTP + Elevate X run together on Z $1,300 (information).

    uv run python -m scripts.propsearch10_combo_20261215 | tee docs/jx_runs/propsearch10_combo_20261215.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np

import scripts.propsearch10_20261215 as PS
FF, M, EL, TT = PS.FF, PS.FF.M, PS.EL, PS.TT
P877, L, C850 = FF.P877, FF.L, FF.C850
CT = P877.CROSSTRADE
WINS = ("VALIDATE", "HOLDOUT")


def raw_series(firm, late, w):
    a = FF.accounts("Z", 1300, late)
    if firm == "Lucid":
        st = [t for t in (M.capped(M.window(C850.recost(t, "A"), w), 1200) for t in a) if len(t)]
        rows, _, _ = L.plan(st, False, True, True)
        return L.series(rows, w)
    if firm == "TTP":
        books, cost, rules, dll = TT.books("Z", 1300, late, 5), TT.cost, TT.RULES, None
    else:
        books, cost, rules, dll = a[:5], (lambda t: t), EL.STD, EL.DLL
    FF.PF.DAYS = FF.C892.DEFAULT_DAYS
    s = None
    for t in books:
        if len(M.window(t, w)) < 2:
            continue
        x = M.series(cost(t), rules, dll, w)
        s = x if s is None else s.add(x, fill_value=0.0)
    return s.ffill().fillna(0.0)


def job(args):
    late, w = args
    parts = {f: raw_series(f, late, w) for f in ("Lucid", "TTP", "Elevate X")}
    out = {}
    for f, s in parts.items():
        _, yr, cash = M.pstats(s, w)
        out[f] = (P877.fx(yr), cash)
    idx = None
    for s in parts.values():
        idx = s.index if idx is None else idx.union(s.index)
    tot = sum(s.reindex(idx).ffill().fillna(0.0) for s in parts.values())
    _, yr, _ = M.pstats(tot, w)
    days = np.asarray((tot.index - tot.index[0]).days, dtype=float)
    _, _, cash = M.pstats(tot - CT / 365.25 * days, w)
    out["Combined (one CrossTrade)"] = (P877.fx(yr) - CT, cash)
    return args, out


def main() -> int:
    specs = [("friend", "Z", (1300, lt)) for lt in (False, True)]
    with mp.get_context("fork").Pool(2) as pool:
        for (_, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, [(lt, w) for lt in (False, True) for w in WINS], chunksize=1))
    print("PROPSEARCH10 addendum A (information): Z $1,300, 5 accounts at each firm, run together. Per-firm rows are\n"
          "before CrossTrade; combined row pays CrossTrade once. Worse of on-time / 1 min late; cash = max hole.\n")
    print(f"{'':<28}{'2021-23 $/yr':>14}{'2024-26 $/yr':>14}{'cash 2024-26':>14}{'cash 2021-26':>14}")
    for f in R[(False, "HOLDOUT")]:
        v = {w: min(R[(lt, w)][f][0] for lt in (False, True)) for w in WINS}
        ch = max(R[(lt, "HOLDOUT")][f][1] for lt in (False, True))
        ca = max(R[(lt, w)][f][1] for lt in (False, True) for w in WINS)
        print(f"{f:<28}{v['VALIDATE']:>14,.0f}{v['HOLDOUT']:>14,.0f}{ch:>14,.0f}{ca:>14,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
