"""INSTMAP (docs/PREREG_INSTMAP_20261216.md): which instant-funding rule shapes pay a zero-edge strategy.
Independent simulator logic (CFDNEW Addendum G), array version; fee handled exactly (fees only add cash events).

    uv run python -m scripts.instmap_20261216 > docs/jx_runs/instmap_20261216.txt
"""
from __future__ import annotations

import itertools as it
import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

import scripts.cfdnew_indep_20261216 as G

C = G.C
SIZE = G.SIZE
SK = ((15, 4), (30, 1), (30, 2), (60, 2))
RISKS = (.01, .02)
SEEDS = range(1, 11)
FLOORS = (.04, .05, .06, .08, .10)
DAILY = (.03, .04, .05, None)
CONS = (None, .20, .35)
REVIEW = (7, 14, 30)
MINW = (0.0, .01, .05)
FEEGRID = tuple(range(100, 3001, 100))
SEL_FEE = 500.0
_T = {}


def trades(seed, S, k, rk):
    b = C.base(C.random_rows(seed, S, k))
    t = C.book(b, lambda x: np.full(len(x), rk * SIZE / (S * 2.0)), SIZE, G.LEV, G.PTS, 0.0)
    out = {}
    for w, (lo, hi) in G.WIN.items():
        lo_, hi_ = pd.Timestamp(lo, tz="UTC"), pd.Timestamp(hi, tz="UTC")
        x = t[(t.entry_ts >= lo_) & (t.entry_ts < hi_)]
        out[w] = (x.entry_ts.astype("int64").to_numpy() // 10**9 / 86400.0,
                  x.exit_ts.astype("int64").to_numpy() // 10**9 / 86400.0,
                  x.mae_usd.to_numpy(), x.net_pnl.to_numpy(),
                  lo_.value / 1e9 / 86400.0, hi_.value / 1e9 / 86400.0)
    return out


def sim(arr, floor, daily, cons, every, minw):
    """returns (payouts list of (day, amount), buy days list) with fee 0: first buy at window start."""
    ent, ext, mae, net, lo, hi = arr
    pays, buys = [], [lo]
    bal = best = 0.0
    nd = 0
    start = rev = None
    fl, dl, mw = floor * SIZE, (daily * SIZE if daily else 1e18), max(minw * SIZE, 1e-9)

    def review(now):
        nonlocal rev, bal, best, nd
        while rev is not None and rev <= now:
            if bal >= mw and (cons is None or best <= cons * bal):
                pays.append((rev, 0.8 * bal))
                bal = best = 0.0
                nd = 0
            rev += every

    for i in range(len(ent)):
        review(ent[i])
        if start is None:
            start = ent[i]
            rev = start + every
        if bal - mae[i] <= -fl or mae[i] >= dl:
            buys.append(ext[i])
            bal = best = 0.0
            nd = 0
            start = rev = None
            continue
        bal += net[i]
        if net[i] > best:
            best = net[i]
        nd += 1
    review(hi)
    return pays, buys


def score(pays, buys, fee, lo, hi):
    ev = sorted([(d, a) for d, a in pays] + [(d, -fee) for d in buys])
    s = np.concatenate([[0.0], np.cumsum([a for _, a in ev])])
    dip = max(-float((s - np.maximum.accumulate(np.maximum(s, 0))).min()), 0.0)
    yr = s[-1] / ((hi - lo) / 365.25)
    return (yr * (1 - G.FX) if yr > 0 else yr), dip


def init_worker():
    C.init()
    for seed, (S, k), rk in it.product(SEEDS, SK, RISKS):
        _T[(seed, S, k, rk)] = trades(seed, S, k, rk)


def shape_job(shape):
    floor, daily, cons, every, minw = shape
    res = {}
    for key, wins in _T.items():
        res[key] = {w: sim(a, floor, daily, cons, every, minw) + (a[4], a[5]) for w, a in wins.items()}
    out = []
    for rk in RISKS:
        def med(S, k, fee, w):
            vals = []
            for s in SEEDS:
                pays, buys, lo, hi = res[(s, S, k, rk)][w]
                vals.append(score(pays, buys, fee, lo, hi))
            return float(np.median([v[0] for v in vals])), float(np.median([v[1] for v in vals]))
        S, k = max(SK, key=lambda sk: med(sk[0], sk[1], SEL_FEE, "16-20")[0])
        maxfee, at = None, None
        for fee in FEEGRID:
            v = med(S, k, fee, "21-23")[0]
            h, cash = med(S, k, fee, "24-26")
            if v >= 0 and h >= 3000 and cash > 0 and h / cash >= 0.49:
                maxfee, at = fee, (med(S, k, fee, "16-20")[0], v, h, cash)
        out.append((shape, rk, (S, k), maxfee, at))
    return out


def fmt(v):
    return "none" if v is None else f"{v:.0%}"


def main() -> int:
    shapes = list(it.product(FLOORS, DAILY, CONS, REVIEW, MINW))
    with mp.Pool(initializer=init_worker) as pool:
        rows = [r for part in pool.imap(shape_job, shapes, chunksize=4) for r in part]
    print("INSTMAP: instant-funding rule shapes vs a zero-edge strategy (random brackets, 10 seeds, independent sim).")
    print("max fee = highest fee per 100K (grid $100-3,000) at which 2021-23 >= 0, 2024-26 >= $3K/yr, ROI >= 49%.")
    print("$/yr columns at that max fee (median). '-' = no fee passes.\n")
    print(f"{'floor':>5} {'daily':>5} {'cons':>5} {'rev':>4} {'minW':>5} {'risk':>5} {'S,k':>6} {'maxfee':>7}"
          f" {'16-20':>8} {'21-23':>8} {'24-26':>8} {'cash':>7}")
    for (fl, dl, cs, ev, mw), rk, (S, k), mf, at in sorted(rows, key=lambda r: -(r[3] or 0)):
        tail = (f"{mf:>7,}" + "".join(f" {x:>8,.0f}" for x in at[:3]) + f" {at[3]:>7,.0f}") if mf else f"{'-':>7}"
        print(f"{fl:>5.0%} {fmt(dl):>5} {fmt(cs):>5} {ev:>4} {mw:>5.0%} {rk:>5.0%} {S:>3},{k:<2} {tail}")
    # marginal summaries
    print("\nShare of shapes with any passing fee, and median max fee among them, by each rule:")
    for name, idx, vals in (("floor", 0, FLOORS), ("daily", 1, DAILY), ("consistency", 2, CONS),
                            ("review days", 3, REVIEW), ("min withdrawal", 4, MINW)):
        parts = []
        for v in vals:
            sel = [r for r in rows if r[0][idx] == v]
            ok = [r[3] for r in sel if r[3]]
            lab = fmt(v) if isinstance(v, float) or v is None else str(v)
            parts.append(f"{lab}: {len(ok) / len(sel):.0%} (${np.median(ok) if ok else 0:,.0f})")
        print(f"  {name:<15} " + " | ".join(parts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
