"""BANKONLY (docs/PREREG_PAYROUTE_20261230.md, part 3, description only): plan C when every payout waits until it is at least $500, so that it can go by bank transfer or Rise
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.bankonly_20261230"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

from scripts.simready import init

SEEDS = range(2863, 2867)
A = {"the plan: asked from $100 of profit, card or crypto": {},
     "every payout only from $500 for you ($625 profit), pause at +3%": dict(m1=.0625, m2=.0625, m3=.0625),
     "the same, pause at +6.25%": dict(m1=.0625, m2=.0625, m3=.0625, pause=.0625, p2=.0625),
     "first payout from $100 of profit, later ones only from $500": dict(m2=.0625, m3=.0625),
     "first payout from $100 of profit, later ones only from $500, then pause at +6.25%": dict(m2=.0625, m3=.0625, p2=.0625),
     "first payout only from $500, later ones from $100 of profit": dict(m1=.0625)}


def one(j):
    k, q, sd = j
    b = replace(T.V[C.FP][1], er=.014, rf00=.014, cc=.5, **A[k])
    out = []
    for p in T.paths_y(q, sd, 1000, 105):
        w = C.World(p, None, b, "66", None)
        w.first, w.rule, w.ea = True, None, None
        e = w.run()
        e = ([(t, x * (1.025 if x < 0 else 1.)) for t, x in e[0]], *e[1:])
        v, d, g = T.money(e, 154.5)
        y = v[(d < 365) & (v > 50)]                                     # the reset discount comes in as a few dollars back: not a payout
        out.append((v[d < 365].sum(), d[g[0]] if len(g) else 9999, v[g[0]] if len(g) else np.nan, (y < 479.5).sum(), len(y)))
    return j, np.array(out, float)


if __name__ == "__main__":
    G = init()
    T, C, N = G.T, G.C, G.N
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(one, [(k, q, x) for k in A for q in N.POOLS for x in SEEDS], chunksize=1))
    for q in N.POOLS:
        o = np.concatenate([r[next(iter(A)), q, x] for x in SEEDS])
        for k in A:
            x = np.concatenate([r[k, q, s] for s in SEEDS])
            f = x[x[:, 1] < 730]
            print(f"{q} {k:84s} first year {x[:, 0].mean():6,.0f} ({x[:, 0].mean() / o[:, 0].mean() - 1:+.1%}, noise of the gap {(x[:, 0] - o[:, 0]).std() / len(o) ** .5 / o[:, 0].mean():.1%}), typical {np.median(x[:, 0]):6,.0f} | first payout day {np.median(f[:, 1]):3.0f}, ${np.median(f[:, 2]):3.0f}, "
                  f"$480 or more after costs {np.mean(f[:, 2] >= 479.5):.0%} | paid by day 60 / 90 / 365: {np.mean(x[:, 1] <= 60):.0%} / {np.mean(x[:, 1] <= 90):.0%} / {np.mean(x[:, 1] <= 365):.1%} | below zero {np.mean(x[:, 0] < 0):.0%} | "
                  f"payouts in the first year {x[:, 4].mean():.1f}, under $500 {x[:, 3].sum() / x[:, 4].sum():.0%}")
