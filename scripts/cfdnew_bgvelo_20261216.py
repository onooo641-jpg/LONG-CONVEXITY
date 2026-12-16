"""CFDNEW Addendum E (docs/PREREG_CFDNEW_20261216.md): Blue Guardian Instant Standard and Velotrade 1-Step on their own
rules: random brackets (structure) and N3.

    uv run python -m scripts.cfdnew_bgvelo_20261216 | tee docs/jx_runs/cfdnew_bgvelo_20261216.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp
import sys

import numpy as np

import scripts.cfdnew_ofp_20261216 as O
import scripts.cfdsweep_real_20261216 as REAL

C, M, P = O.C, O.M, O.P
SIZE = 100_000
# key -> (rules(fee), leverage, cost fn(entry price array) in index points per round trip, swap per night, shield)
VELO_FUND = 0.0003


def bg(fee):
    return dc.replace(REAL.bg(fee), payout_every_days=None)


def velo(fee):
    return P.prod(SIZE, .10, .04, .07, fee, .80)


FIRMS = {"BG Instant Standard 100K": (bg, 10, lambda px: 1.5, 0.07 / 360, True, (779.0,)),
         "VELO 1-Step 100K (QQQ 5x)": (velo, 5, lambda px: 0.00027 * px, VELO_FUND, False, (300.0, 500.0, 800.0))}
FEES_ALL = sorted({f for v in FIRMS.values() for f in v[5]})


def shield(t):
    lim = .01 * SIZE
    hit = t.mae_usd.to_numpy() >= lim
    t = t.copy()
    cost = (t.gross_pnl - t.net_pnl).to_numpy()
    t.loc[hit, "gross_pnl"] = -lim
    t.loc[hit, "net_pnl"] = -lim - cost[hit]
    t.loc[hit, "mae_usd"] = lim
    return t


def series2(t, firm):
    mk = FIRMS[firm][0]
    out = {}
    for w in O.WS:
        try:
            s0 = M.series(t, mk(0.0), None, w)
            s1 = M.series(t, mk(1000.0), None, w)
        except (ValueError, AttributeError, IndexError):
            s0 = s1 = None
        out[w] = (s0, s1)
    return out


def cell(args):
    firm, kind, a, b, rk_or_L, mult, seed = args
    _, lev, costfn, swap, sh, fees = FIRMS[firm]
    if kind == "R":
        base = C.base(C.random_rows(seed, a, b))
        units = lambda x: np.full(len(x), rk_or_L * SIZE / (a * 2.0))
        sw = 0.0
    else:
        base = C._S2["N3"]
        units = lambda x: rk_or_L * SIZE / (x.entry_price.to_numpy() * 2.0)
        sw = swap
    t = C.book(base, units, SIZE, lev, mult * costfn(base.entry_price.to_numpy()), sw)
    if sh:
        t = shield(t)
    ss = series2(t, firm)
    return args, {f: {w: O.stat(ss, w, f) for w in O.WS} for f in fees}


def main() -> int:
    C.init()
    C._S2["N3"] = C.base(C.strat_rows("N3"))
    print("CFDNEW Addendum E: Blue Guardian Instant Standard and Velotrade 1-Step on own rules; one account, 100K.\n")
    jobs = [(f, "R", s, k, rk, m, seed) for f in FIRMS for s in (15, 30, 60) for k in (1, 2, 4)
            for rk in (.0025, .005, .0075, .01, .02) for m in (1, 2) for seed in range(1, 21)]
    jobs += [(f, "N3", 0, 0, L, m, 0) for f in FIRMS for L in C.LS for m in (1, 2)]
    with mp.get_context("fork").Pool(4) as pool:
        raw = dict(pool.imap_unordered(cell, jobs, chunksize=4))
    R = {}
    for (f, kind, a, b, x, m, seed), v in raw.items():
        R.setdefault((f, kind, a, b, x, m), []).append(v)
    RM = {k: {fee: {w: (float(np.median([z[fee][w][0] for z in vs])), float(np.median([z[fee][w][1] for z in vs])))
                    for w in O.WS} for fee in FIRMS[k[0]][5]} for k, vs in R.items()}
    hdr = f"{'fee':>6}{'cell':>24}{'16-20':>9}{'21-23':>9}{'24-26':>9}{'cash':>8}{'ROI':>6}{'2x cost':>9}{'nbrs':>6}  verdict"
    for f in FIRMS:
        for kind, grid in (("R", (.0025, .005, .0075, .01, .02)), ("N3", C.LS)):
            print(f"\n{f} - {'random brackets (median of 20 seeds)' if kind == 'R' else 'N3 turn of month'}\n{hdr}")
            for fee in FIRMS[f][5]:
                keys = [k for k in RM if k[0] == f and k[1] == kind and k[5] == 1]
                res = O.judge(RM, keys, lambda k: (*k[:5], 2),
                              lambda k: [(*k[:4], grid[j], 1) for j in (grid.index(k[4]) - 1, grid.index(k[4]) + 1)
                                         if 0 <= j < len(grid)], fee)
                if res is None:
                    print(f"{fee:>6,.0f}   no cell with 2016-20 >= 0  KILL")
                    continue
                k, o, c, roi, c2, nb, ok = res
                lab = f"S={k[2]} k={k[3]} {k[4]:.2%}" if kind == "R" else f"L={k[4]}"
                print(f"{fee:>6,.0f}{lab:>24}{o['SEARCH'][0]:>9,.0f}{o['VALIDATE'][0]:>9,.0f}{o['HOLDOUT'][0]:>9,.0f}"
                      f"{c:>8,.0f}{roi:>6.0%}{c2:>9,.0f}{'ok' if nb else 'no':>6}  {'PASS' if ok else 'fail'}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
