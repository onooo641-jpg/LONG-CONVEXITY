"""CFDSTEADYPICK (docs/PREREG_CFDSTEADYPICK_20261224.md): ways to pick a setting whose edge survives better.
uv run python -u -m scripts.cfdsteadypick_20261224"""
import itertools
import multiprocessing as mp

import numpy as np

import scripts.cfdproof_20261224 as P

G, BOT = P.GRID, P.BOT


def main():
    P.NQ = P.L.tables("NQ")
    with mp.get_context("fork").Pool(4) as p:
        R = p.map(P.cell, G, chunksize=6)
    ys = np.arange(2013, 2027)
    A, A2, N = (np.zeros((len(ys), len(G))) for _ in range(3))
    for j, (d, r) in enumerate(R):
        k = (d >= np.datetime64("2013-01-01")) & (d < np.datetime64("2026-10-29"))
        y, x = d[k].astype("datetime64[Y]").astype(int) + 1970 - 2013, r[k]
        A[:, j], A2[:, j], N[:, j] = (np.bincount(y, w, 14) for w in (x, x * x, np.ones(len(x))))
    ax = [sorted({g[i] for g in G}) for i in range(3)]
    pos = np.array([[ax[i].index(g[i]) for i in range(3)] for g in G])
    near = np.abs(pos[:, None] - pos[None]).max(2) <= 1
    for nm, use in (("all 210 settings", np.ones(len(G), bool)), ("stops of at least 0.10 (140 settings)", np.array([g[1] >= .1 for g in G]))):
        ix = np.flatnonzero(use)
        nb = near[np.ix_(ix, ix)].astype(float)
        nb /= nb.sum(1, keepdims=True)
        e = np.array([G[i][0] == 575 for i in ix])
        res = {}
        for h in itertools.combinations(range(14), 7):
            a = np.zeros(14, bool)
            a[list(h)] = True
            n = N[a][:, ix].sum(0)
            m = A[a][:, ix].sum(0) / n
            t = m / (A2[a][:, ix].sum(0) / n - m ** 2) ** .5 * n ** .5
            o = A[~a][:, ix].sum(0) / N[~a][:, ix].sum(0)
            s = np.argsort(-t)
            for w, q in (("TOP1", s[:1]), ("TOP5", s[:5]), ("TOP10", s[:10]), ("TOP20", s[:20]), ("SMOOTH", [np.argmax(nb @ t)]), ("ALL0935", np.flatnonzero(e)), ("BOT", np.flatnonzero(ix == BOT))):
                res.setdefault(w, []).append((m[q].mean(), o[q].mean()))
        n = N[:, ix].sum(0)
        m = A[:, ix].sum(0) / n
        t = m / (A2[:, ix].sum(0) / n - m ** 2) ** .5 * n ** .5
        z = nb @ t
        print(f"{nm}: SMOOTH on all 14 years picks {G[ix[np.argmax(z)]]} (average {m[np.argmax(z)]:+.3f}); the bot's setting ranks {1 + (z > z[ix == BOT][0]).sum()} of {len(ix)} there")
        print(f"{nm}: way to pick | picking half | other half | survives | other half <= 0")
        for w, v in res.items():
            v = np.array(v)
            print(f"  {w:8s} | {v[:, 0].mean():+.3f} | {v[:, 1].mean():+.3f} | {v[:, 1].mean() / v[:, 0].mean():.0%} | {np.mean(v[:, 1] <= 0):.1%}")


if __name__ == "__main__":
    main()
