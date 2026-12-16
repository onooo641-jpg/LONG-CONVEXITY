"""TFWPRICE (docs/PREREG_TFWPRICE_20261216.md): The Funded Way Instant Rapid PRO Way on its own rules.
Independent simulator (no recycle()), one account at a time, random brackets (structure) and N3 (turn of month).

    uv run python -m scripts.tfw_price_20261216 | tee docs/jx_runs/tfw_price_20261216.txt
"""
from __future__ import annotations

import itertools as it
import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

import scripts.cfdnew_indep_20261216 as G

C = G.C
FX = 0.015
WIN = G.WIN
SIZES = {50_000: (733.0, 439.0), 100_000: (1133.0, 679.0)}   # size -> (list fee, fee with the live 40% code)
LEV = 10          # indices 1:10 on Rapid Pro Way (TFW instant-sizes page)
SEEDS = range(1, 21)
SK = ((15, 1), (15, 2), (15, 4), (30, 1), (30, 2), (30, 4), (60, 1), (60, 2), (60, 4))
RISKS = (.005, .0075, .009)
LS = (0.5, 1, 2, 3, 5)


def sim(t, size, fee, lo, hi, after="lock", order="pessimistic", cost_mult=1.0, float1=True):
    """t: trades (entry_ts, exit_ts, mae_usd, mfe_usd, net_pnl, gross_pnl). Returns ($/yr after FX, worst dip, buys, pays).
    Rapid PRO Way: 3% daily (from the higher of balance/equity at 00:00; one trade per day -> balance), Smart Drawdown 6%
    trailing the equity peak until 3% below start, then locked; reward on demand when >= 5 qualifying days (closed day
    >= +0.5% of size) since the last reward, profit >= 5% (threshold) and >= 1% (min request); first two rewards per
    account capped at min(10% size, $5,000), excess removed; 80% split. after='lock': after a reward the floor stays
    where it was (relative to start); 'reset': floor goes back to -6% trailing."""
    lo, hi = pd.Timestamp(lo, tz="UTC"), pd.Timestamp(hi, tz="UTC")
    t = t[(t.entry_ts >= lo) & (t.entry_ts < hi)]
    ex = t.exit_ts.to_numpy()
    mae, mfe = t.mae_usd.to_numpy(), t.mfe_usd.to_numpy()
    net = (t.net_pnl - (cost_mult - 1.0) * (t.gross_pnl - t.net_pnl)).to_numpy()
    fl = mae + (t.gross_pnl - net).to_numpy()   # floating loss incl. spread/costs, for the 1% floating-loss rule
    ev = [(lo, -fee)]
    bal = 0.0
    peak = 0.0
    locked = False
    qd = 0
    nrew = 0
    buys, pays = 1, 0
    d6, d3, dd = .06 * size, .03 * size, .03 * size

    def floor():
        return -d3 if locked else max(-d6, peak - d6)

    for i in range(len(ex)):
        f0 = floor()
        if order == "pessimistic":
            peak = max(peak, bal + mfe[i])
            if peak - d6 >= -d3:
                locked = True
            f = floor()
        else:
            f = f0
        if bal - mae[i] <= f or mae[i] >= dd or (float1 and fl[i] >= .01 * size):
            ev.append((ex[i], -fee))
            buys += 1
            bal = peak = 0.0
            locked = False
            qd = nrew = 0
            continue
        if order != "pessimistic":
            peak = max(peak, bal + mfe[i])
            if peak - d6 >= -d3:
                locked = True
        bal += net[i]
        peak = max(peak, bal)
        if peak - d6 >= -d3:
            locked = True
        if net[i] >= .005 * size:
            qd += 1
        if qd >= 5 and bal >= .05 * size:
            amt = min(bal, .10 * size, 5000.0) if nrew < 2 else bal
            ev.append((ex[i], .8 * amt))
            pays += 1
            nrew += 1
            bal = 0.0
            qd = 0
            if after == "reset":
                peak = 0.0
                locked = False
            # 'lock': a reward needs >= 5% profit, so the Smart Drawdown has already locked at -3%; it stays there.
    yrs = (hi - lo).days / 365.25
    ev.sort(key=lambda x: x[0])
    s = np.concatenate([[0.0], np.cumsum([a for _, a in ev])])
    dip = max(-float((s - np.maximum.accumulate(np.maximum(s, 0))).min()), 0.0)
    yr = s[-1] / yrs
    return (yr * (1 - FX) if yr > 0 else yr), dip, buys, pays


def rnd_trades(seed, S, k, rk, size):
    b = C.base(C.random_rows(seed, S, k))
    return C.book(b, lambda x: np.full(len(x), rk * size / (S * 2.0)), size, LEV, G.PTS, 0.0)


def n3_trades(L, size):
    return C.book(C._S2["N3"], lambda x: L * size / (x.entry_price.to_numpy() * 2.0), size, LEV, G.PTS, C.SWAP)


def job(args):
    kind, size, a, b, x, seed = args
    t = rnd_trades(seed, a, b, x, size) if kind == "R" else n3_trades(x, size)
    out = {}
    for fee_i, fee in enumerate(SIZES[size]):
        for after in ("lock", "reset"):
            for cm in (1.0, 2.0):
                out[(fee_i, after, cm)] = {w: sim(t, size, fee, lo, hi, after, "pessimistic", cm)
                                          for w, (lo, hi) in WIN.items()}
        out[(fee_i, "nofloat", 1.0)] = {w: sim(t, size, fee, lo, hi, "lock", "pessimistic", 1.0, False)
                                       for w, (lo, hi) in WIN.items()}
    return args, out


def init_worker():
    C.init()
    C._S2["N3"] = C.base(C.strat_rows("N3"))


def main() -> int:
    jobs = [("R", sz, S, k, rk, s) for sz in SIZES for (S, k) in SK for rk in RISKS for s in SEEDS]
    with mp.Pool(initializer=init_worker) as pool:
        res = dict(pool.map(job, jobs, chunksize=8))
    print("TFWPRICE: The Funded Way Instant Rapid PRO Way, own rules, one account at a time (independent simulator).")
    print("$/yr after fees, 80% split, FX 1.5%; cell chosen on 2016-20 at the list fee, 'lock' reading, 1x cost.")
    print("Addendum A: list fees $733/$1,133, current code $439/$679; a trade with MAE >= 1% of size loses the account "
          "('nofloat' rows ignore that rule).\n")
    for kind in ("R",):
        for sz in SIZES:
            cells = sorted({(a, b, x) for (k_, s_, a, b, x, _) in res if k_ == kind and s_ == sz})

            def med(cell, key, w, j):
                vals = [res[(kind, sz, *cell, s)][key][w][j] for s in (SEEDS if kind == "R" else (0,))]
                return float(np.median(vals))

            best = max(cells, key=lambda c: med(c, (0, "lock", 1.0), "16-20", 0))
            lab = f"S={best[0]} k={best[1]} risk {best[2]:.1%}" if kind == "R" else f"L={best[2]}"
            print(f"{'random brackets (median of 20 seeds)' if kind == 'R' else 'N3 turn of month'}  {sz // 1000}K  {lab}")
            print(f"  {'fee':>6} {'after reward':>12} {'cost':>4} {'16-20':>8} {'21-23':>8} {'24-26':>8} {'cash':>7} "
                  f"{'ROI':>5} {'buys/yr':>7} {'pays/yr':>7}")
            for (fi, after, cm) in list(it.product((0, 1), ("lock", "reset"), (1.0, 2.0))) + [(0, "nofloat", 1.0), (1, "nofloat", 1.0)]:
                key = (fi, after, cm)
                y = [med(best, key, w, 0) for w in WIN]
                cash = med(best, key, "24-26", 1)
                yrs = (pd.Timestamp(WIN["24-26"][1]) - pd.Timestamp(WIN["24-26"][0])).days / 365.25
                bu, pa = med(best, key, "24-26", 2) / yrs, med(best, key, "24-26", 3) / yrs
                print(f"  {SIZES[sz][fi]:>6,.0f} {after:>12} {cm:>4.0f}x" + "".join(f" {v:>8,.0f}" for v in y)
                      + f" {cash:>7,.0f} {y[2] / cash if cash else 0:>5.0%} {bu:>7.1f} {pa:>7.1f}")
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
