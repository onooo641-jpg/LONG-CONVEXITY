"""How long losing runs got, and how few wins a stretch of trades had (description). COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.whenweird_20270101"""
import numpy as np

import scripts.split_20261230 as Q
from scripts.simready import init

G = Q.G = Q.A.G = init()
Q.N = Q.A.N = G.N
Q.A.T, Q.A.C = G.T, G.C
b = Q.prepare()
r = (b[:, 2] - Q.N._P["FRAC"] * b[:, 1]) / b[:, 0]
yr = np.array([int(str(x)[:4]) for x in Q.N._P["real"].day])
rng = np.random.default_rng(3053)
for g, m in (("all mornings", yr >= 2016), ("clean mornings", (yr >= 2016) & (b[:, 6] > 0))):
    w = r[m] > 0
    e = np.flatnonzero(np.r_[True, w, True])
    runs = np.sort(np.diff(e) - 1)[::-1]
    print(f"\n{g} 2016-26: {m.sum()} trades, {w.mean():.1%} win; longest losing runs {runs[:8].tolist()}")
    p = w.mean()
    for k in (4, 7, 10, 15, 20, 25, 30):
        print(f"  next {k} all lose: {(1 - p) ** k:.1%}; runs of {k} or more in the past: {(runs >= k).sum()}")
    for n in (20, 40, 60, 100):
        c = np.convolve(w, np.ones(n, int), "valid")
        s = np.convolve(r[m], np.ones(n), "valid")
        q = rng.binomial(n, p, 200000)
        print(f"  {n} trades: wins usually {np.percentile(c, 5):.0f} to {np.percentile(c, 95):.0f}, fewest ever {c.min()}; worst sum {s.min():+.1f} stops; stretches that lost money {(s < 0).mean():.0%}; pure chance 1 in 100: {np.percentile(q, 1):.0f} or fewer")
