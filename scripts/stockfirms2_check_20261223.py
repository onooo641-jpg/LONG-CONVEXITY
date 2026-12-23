"""Checks for STOCKFIRSTLOSS Addendum A: the account simulator against known odds, and options at almost no cost.

    uv run --with numba python -u -m scripts.stockfirms2_check_20261223
"""
import multiprocessing as mp

import numpy as np

import scripts.stockfirms2_20261223 as Y
import scripts.stockfirstloss_20261223 as X

BIG = 1e9


def odds():
    rng = np.random.default_rng(1)
    N = 1_500_000
    s = rng.choice([-1., 1.], N)
    tr = np.c_[np.arange(N) / 1000, s, (s < 0) * 1., (s > 0) * 1., np.ones(N)]      # fair coin, $100 a step (0.05 of $2,000)
    for nm, tgt, kind, exp in (("static loss 2,000, target 3,000", 3000, 0, 2 / 5), ("closed-balance trailing 2,000 locking at start, target 3,000", 3000, 2, None)):
        p = np.array([1000., 0, 0, 1e6, tgt, kind, kind, 2000, BIG, BIG, BIG, 0, 0, 1., 1, 0, 1., BIG, 1., 7, 1, 1, 1, 1, BIG, BIG, 0.])
        r = np.empty(4)
        Y.sim(tr, 0., N / 1000, p, .05, .5, .25, 1., r)
        passes = -(r[0] + 1000 * r[2]) / 1e6                                       # each pass costs 1,000,000, each account 1,000
        if exp is None:                                                            # reach +2,000 before a 2,000 drop from the high (steps of 100), then +1,000 before -2,000
            exp = (20 / 21) ** 20 * 2 / 3
        print(f"  {nm}: passes {passes / r[2]:.1%} of {int(r[2]):,} accounts, theory {exp:.1%}")


def cheap(a):
    tr, out = Y.trades(a), {}
    for n in Y.P:
        if Y.P[n][0] == "o":
            b = max(((min(X.score(Y.run(n, w, tr, ce, 1 / 3)) for w in ("2016-20", "2021-23")), ce) for ce in Y.it.product(Y.RK, Y.RK, Y.KEEP)))
            out[n] = (b[0], b[1], [Y.run(n, w, tr, b[1], 1 / 3) for w in ("2024-26", "2021-23", "2016-20")])
    return a, out


def main():
    print("Simulator against theory (fair coin):")
    odds()
    for m in ("NQ", "ES", "RTY"):
        A, u, M = X.days(m)
        r = np.diff(np.c_[A[0][:, 0], A[3]], axis=1)
        rv = Y.pd.Series((r ** 2).sum(1)).rolling(20).mean().shift(1).to_numpy()
        prof = (r ** 2 / (r ** 2).sum(1, keepdims=True)).mean(0)
        Y._G[m] = (A, u, M, np.sqrt(rv), np.r_[prof[::-1].cumsum()[::-1], 0.])
    J = list(Y.it.product(Y._G, X.TS, (1, -1), ("0.3", "0.5", "1.0"), Y.OTGT))
    cheap(J[0])
    with mp.get_context("fork").Pool(4) as p:
        R = dict(p.imap_unordered(cheap, J, chunksize=8))
    print("Options with no price markup and a third of the cost (0.5% round trip):")
    for n in (x for x in Y.P if Y.P[x][0] == "o"):
        rk = sorted(R, key=lambda a: (-round(R[a][n][0], 4), str(a)))[:20]
        a = rk[0]
        w = R[a][n][2]
        print(f"  {n:28s} {a} | 2024-26 {w[0][0]:,.0f} 2021-23 {w[1][0]:,.0f} 2016-20 {w[2][0]:,.0f} | cash {w[0][1]:,.0f} | top-20 median {np.median([R[q][n][2][0][0] for q in rk]):,.0f}")


if __name__ == "__main__":
    main()
