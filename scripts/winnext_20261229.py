"""WINNEXT: does the past win rate say anything about the next months. docs/PREREG_WINNEXT_20261229.md"""
import numpy as np

import scripts.cfdrelay_20261226 as C

C.R.load()
P = C.N._P
S, X, ent = (np.array(v, float) for v in (P["t"]["full"]["S"], P["t"]["full"]["pts"], P["ent"]))
yr = ent.astype("int64").astype("datetime64[m]").astype("datetime64[Y]").astype(int) + 1970
ok = (yr >= 2016) & (yr <= 2026) & np.isfinite(X)
o = np.argsort(ent[ok])
R, Y = (X / S)[ok][o], yr[ok][o]
W = (R > 0).astype(float)
g = np.random.default_rng(1)
years = lambda w: np.array([w[Y == y].mean() for y in range(2016, 2027)])
real, sim = years(W), np.array([years(g.permutation(W)) for _ in range(10000)])
print(f"{len(R)} trades, {W.mean():.1%} win | years {real.min():.0%} to {real.max():.0%}, spread {real.std():.2%}; pure chance: spread {sim.std(axis=1).mean():.2%}, usual lowest year {np.median(sim.min(axis=1)):.0%}, highest {np.median(sim.max(axis=1)):.0%}, at least this spread in {np.mean(sim.std(axis=1) >= real.std()):.0%}")
print(f"chance alone puts a year of 250 trades under 18%: {np.mean(g.binomial(250, W.mean(), 100000) < 45):.0%}")
for k in (60, 125):
    m = lambda w: np.convolve(w, np.ones(k) / k, "valid")
    w, r = m(W), m(R)
    a, b, br = w[:-k], w[k:], r[k:]
    lo = a < .18
    B = W[:len(W) // k * k].reshape(-1, k).mean(axis=1)
    c = np.corrcoef(B[:-1], B[1:])[0, 1]
    p = np.mean([abs(np.corrcoef(x[:-1], x[1:])[0, 1]) >= abs(c) for x in (g.permutation(B) for _ in range(10000))])
    print(f"last {k} trades under 18% ({lo.mean():.0%} of the time): next {k} win {b[lo].mean():.1%}, {br[lo].mean():+.2f} stops | 18% or more: next win {b[~lo].mean():.1%}, {br[~lo].mean():+.2f} stops | correlation {c:+.2f}, chance gives that in {p:.0%}")
