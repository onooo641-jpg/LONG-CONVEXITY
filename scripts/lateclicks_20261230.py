"""Description for docs/PREREG_REMIND_20261230.md: what late clicks cost plan C (FundingPips $10K, two tries, $154) in the first year. The same histories in every line.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.lateclicks_20261230"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

from scripts.simready import init

SEEDS = range(2831, 2835)
A = {"the plan": ({}, 0), "payouts asked only from +3% (what the PC said until today)": (dict(m1=.03, m2=.03), 0), "every payout asked 1 day late": ({}, 1), "3 days late": ({}, 3), "7 days late": ({}, 7),
     "funded account started 1 working day late": (dict(wait=5), 0), "3 working days late": (dict(wait=7), 0), "5 working days late": (dict(wait=9), 0)}


def one(j):
    k, q, sd = j
    ch, late = A[k]
    N.LATE = late * 1440
    b = replace(T.V[C.FP][1], er=.014, rf00=.014, cc=.5, **ch)
    out = []
    for p in T.paths_y(q, sd, 500, 105):
        w = C.World(p, None, b, "66", None)
        w.first, w.rule, w.ea = True, None, None
        e = w.run()
        e = ([(t, x * (1.025 if x < 0 else 1.)) for t, x in e[0]], *e[1:])
        v, d, g = T.money(e, 154.5)
        out.append((v[d < 365].sum(), d[g[0]] if len(g) else 9999, v[g[0]] if len(g) else np.nan))
    return j, np.array(out, float)


if __name__ == "__main__":
    G = init()
    T, C, N = G.T, G.C, G.N
    s = C.gen_fp()
    n = s.count("t0 >= due") + s.count("t1 >= due")
    assert n >= 4, n
    exec(s.replace("t0 >= due", "t0 >= due + LATE").replace("t1 >= due", "t1 >= due + LATE"), N.__dict__)
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(one, [(k, q, x) for k in A for q in N.POOLS for x in SEEDS], chunksize=1))
    for q in N.POOLS:
        o = np.concatenate([r["the plan", q, x] for x in SEEDS])
        for k in A:
            x = np.concatenate([r[k, q, s] for s in SEEDS])
            f = x[x[:, 1] < 730]
            print(f"{q} {k:58s} first year {x[:, 0].mean():6,.0f} ({x[:, 0].mean() / o[:, 0].mean() - 1:+.1%}), typical {np.median(x[:, 0]):6,.0f} | first payout day {np.median(f[:, 1]):3.0f}, ${np.median(f[:, 2]):3.0f} | "
                  f"paid by day 60 / 90 / 365: {np.mean(x[:, 1] <= 60):.0%} / {np.mean(x[:, 1] <= 90):.0%} / {np.mean(x[:, 1] <= 365):.1%} | below zero {np.mean(x[:, 0] < 0):.0%}")
