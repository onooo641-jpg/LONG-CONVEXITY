"""description only: one bigger account bought on day 100, what it returns and when; seeds 3007-3008"""
import numpy as np
import scripts.nextbig_20261231 as B
from scripts.nextbig_20261231 import *
B.setup(); B.weak()
G, N, T, C, R = B.G, B.N, B.T, B.C, B.R
DAY = 1440
import multiprocessing as mp
V = {"$10K 2% 1.67/1.4 $77": (1e4, 77, .02, .0167, .014), "$50K 2% 1.67/1.4 $269": (5e4, 269, .02, .0167, .014), "$50K 3% 2.4/1.4 $353": (5e4, 353, .03, .024, .014), "$50K 3% 2.4/2.4 $353": (5e4, 353, .03, .024, .024), "$25K 3% 2.4/2.4 $255": (25e3, 255, .03, .024, .024)}
O = {k: B.flex(*v) for k, v in V.items()}
for k in list(O):
    if k.startswith("$50K"):
        F, a = O[k]
        O[k + " monthly 100%"] = (G.X.firm(F, split=1., every=30), a)

def one(j):
    q, e, sd = j
    out = {k: [] for k in O}
    lo = B.lo()
    for p in T.paths_y(q, sd, 250, A.WEEKS):
        t0 = lo + 100 * DAY
        for k, o in O.items():
            ev, gone = B.big(p, t0, [(lo, -77.), (lo + 80 * DAY, 300.)], o, e, False)
            v = [(t, x) for t, x in ev if t > t0 and x > 0]
            f = v[0][0] if v else None
            out[k].append((len(v), sum(x for _, x in v), (f - t0) / DAY if f else np.nan, (gone[0] - t0) / DAY if gone else np.nan))
    return out

if __name__ == "__main__":
    J = [(q, e, s) for q in N.POOLS for e in ("66", "weak") for s in (3007, 3008)]
    with mp.get_context("fork").Pool(4) as w:
        r = dict(zip(J, w.map(one, J)))
    for q in N.POOLS:
        for e in ("66", "weak"):
            print("##", q, e)
            for k in O:
                x = np.array(sum((r[q, e, s][k] for s in (3007, 3008)), []), float)
                fee = float(k.split("$")[-1].split()[0])
                pay = x[:, 0] > 0
                print(f"  {k:38s} paid {pay.mean():.0%}, first payout after {np.nanmedian(x[:, 2]):3.0f} days, payouts if paid {x[pay, 0].mean():.1f}, returned {x[:, 1].mean():6,.0f} on average = {x[:, 1].mean() / fee:.1f}x the price; if paid typically {np.median(x[pay, 1]):6,.0f}; a failed one is gone after {np.nanmedian(x[~pay, 3]):3.0f} days")
