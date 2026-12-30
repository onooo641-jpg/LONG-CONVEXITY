"""SECONDVALUE (calculation, no market data tested): how good must a trade on the skipped (messy) mornings be to help the first year of the eleven $10K accounts?
On every messy morning the account gets a made-up trade: a random clean US100 trade of the same market period, thinned with extra losers until its average is m stops
(after costs and the 57% haircut). COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.secondvalue_20261230"""
import multiprocessing as mp

import numpy as np

from scripts import nexttry_20261230 as A
from scripts.simready import init

MEANS = (None, 0., .05, .10, .15, .20)


def pools():
    p = A.N._P
    day = np.array([(x - np.datetime64("1970-01-01")).astype(int) if isinstance(x, np.datetime64) else (np.datetime64(str(x)[:10]) - np.datetime64("1970-01-01")).astype(int) for x in p["real"].day])
    t = p["t"]["66"]
    r = (np.array(t["pts"]) - p["FRAC"] * np.array(t["px"])) / np.array(t["S"])
    eff, out = np.asarray(p["eff"], float)[:len(r)], {}
    for q, (a, b) in A.N.POOLS.items():
        k = (day >= np.datetime64(a).astype(int)) & (day < (np.datetime64(b).astype(int) if b else 10 ** 9))
        out[q] = (np.flatnonzero(k & (eff >= .5)), np.flatnonzero(k & (eff >= .5) & (r < 0)), r[k & (eff >= .5)].mean(), r[k & (eff >= .5) & (r < 0)].mean(), r[k & (eff < .5)].mean(), np.mean(eff[k] < .5))
    return day, eff, out


def swap(path, m, q, g):
    """the path with every messy morning replaced by a made-up trade that earns m stops on average"""
    good, lose, mg, ml = D[2][q][:4]
    w = (m - ml) / (mg - ml)
    u, a, b = g.random(len(path)), g.integers(0, len(good), len(path)), g.integers(0, len(lose), len(path))
    if m is None:
        return path
    out = []
    for k, (i, sh) in enumerate(path):
        if D[1][i] < .5:
            j = int(good[a[k]] if u[k] < w else lose[b[k]])
            i, sh = j, int(D[0][i] + sh - D[0][j])
        out.append((i, sh))
    return out


def job(j):
    n, q, s, m, k = j
    G, FP = A.G, A.G.FP
    out = []
    for h, p in enumerate(A.T.paths_y(q, s, k, A.WEEKS)):
        p = p if m is None else swap(p, m, q, np.random.default_rng((s, h)))
        out.append(A.totals(*(G.first(FP, p, "66", False, A.never)[::2] if n == FP else A.life(n, "B", p)), OWN[n]))
    return j, np.array(out, float)


if __name__ == "__main__":
    G = A.G = init()
    A.N, A.T, A.C = G.N, G.T, G.C
    D = pools()
    names = [G.FP] + [n for n in G.W if n != G.FP]
    OWN = {n: 154.5 if n == G.FP else 1.025 * ((84. if "FXIFY" in n else G.W[n][0].fee) + A.N.FEE2) + 10.5 for n in names}
    for q in A.N.POOLS:
        print(f"{q}: clean mornings {D[2][q][2]:+.3f} stops a trade after costs and haircut, messy {D[2][q][4]:+.3f}, messy share {D[2][q][5]:.0%}")
    seeds = range(2867, 2871)
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(job, [(n, q, s, m, 250 if n != G.FP else 500) for n in names for q in A.N.POOLS for m in MEANS for s in seeds], chunksize=1))
    for n in names:
        print(f"\n## {n}")
        for m in MEANS:
            x = {q: np.concatenate([r[n, q, s, m, 250 if n != G.FP else 500] for s in seeds]) for q in A.N.POOLS}
            f = lambda g: " / ".join(g(x[q]) for q in x)
            print(f"  {'as today' if m is None else f'second trade {m:+.2f}':18s} first year {f(lambda y: f'{y[:, 0].mean():6,.0f}')} (typical {f(lambda y: f'{np.median(y[:, 0]):6,.0f}')}) | first payout day "
                  f"{f(lambda y: f'{np.median(y[:, 1]):3.0f}')} | by day 45 {f(lambda y: f'{np.mean(y[:, 1] <= 45):.0%}')}, 90 {f(lambda y: f'{np.mean(y[:, 1] <= 90):.0%}')}, a year {f(lambda y: f'{np.mean(y[:, 1] <= 365):.0%}')} | "
                  f"own cash {f(lambda y: f'{y[:, 2].mean():3.0f}')} | below zero {f(lambda y: f'{np.mean(y[:, 0] < 0):.0%}')}")
