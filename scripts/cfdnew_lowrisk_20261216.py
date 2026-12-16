"""CFDNEW Addendum H: OFP Classic/Plus at 0.5% and 1% risk per trade (independent simulator), S/k chosen on 2016-20.

    uv run python -m scripts.cfdnew_lowrisk_20261216 | tee docs/jx_runs/cfdnew_lowrisk_20261216.txt
"""
from __future__ import annotations

import multiprocessing as mp
import sys

import numpy as np

import scripts.cfdnew_indep_20261216 as G

C = G.C


def cell(args):
    name, S, k, rk, seed = args
    fee, floor, daily, cons, mindays, minw = G.CASES[name][:6]
    b = C.base(C.random_rows(seed, S, k))
    t = C.book(b, lambda x: np.full(len(x), rk * G.SIZE / (S * 2.0)), G.SIZE, G.LEV, G.PTS, 0.0)
    return args, {w: G.indep(t, fee, floor, daily, cons, mindays, minw, lo, hi) for w, (lo, hi) in G.WIN.items()}


def main() -> int:
    C.init()
    jobs = [(n, S, k, rk, s) for n in G.CASES for S in (15, 30, 60) for k in (1, 2, 4) for rk in (.005, .01)
            for s in G.SEEDS]
    with mp.Pool() as pool:
        res = pool.map(cell, jobs)
    print("CFDNEW Addendum H: OFP live rules at 0.5% / 1% risk per trade, independent simulator, median of 20 seeds.\n")
    for n in G.CASES:
        for rk in (.005, .01):
            best = None
            for S in (15, 30, 60):
                for k in (1, 2, 4):
                    rows = [o for a, o in res if a[:4] == (n, S, k, rk)]
                    med = {w: float(np.median([o[w][0] for o in rows])) for w in G.WIN}
                    cash = float(np.median([o["24-26"][1] for o in rows]))
                    buys = float(np.median([o["24-26"][2] for o in rows]))
                    if best is None or med["16-20"] > best[1]["16-20"]:
                        best = ((S, k), med, cash, buys)
            (S, k), med, cash, buys = best
            print(f"{n:<13} risk {rk:.1%}  S={S} k={k}  16-20 {med['16-20']:>8,.0f}  21-23 {med['21-23']:>8,.0f}  "
                  f"24-26 {med['24-26']:>8,.0f}  cash 24-26 {cash:>7,.0f}  accounts bought 24-26 {buys:.0f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
