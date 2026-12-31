"""TENONLY, description only: how big the first payout is and when the own cash is back, plan C against FXC One Phase (setting chosen in stage 2).
SOCKET=.. python3 -I scripts/simrun.py scripts.tenonly_first_20261231"""
import sys

import numpy as np

sys.argv = ["tenonly", "none"]
import scripts.tenonly_20261231 as Z

Z.setup()
G, Q, R, X = Z.G, Z.Q, Z.R, Z.X
BEST = (.024, .010, .014, 9.)


def hist(j):
    x, q, sd, n = j
    out = []
    for p in G.T.paths_y(q, sd, n, 105 if x is None else 54):
        if x is None:
            ev, lo = G.first(G.FP, p, "66", False, Q.A.never)[::2]
        else:
            c, f0, f1, w = (*(.95 * v for v in x[:3]), x[3])
            F = X.Firm(42., (R.E1(.10, .05, .10, 3, 0),), .04, .08, .8, (.01, .01), (15., 15.), 14, first=0, size=1e4, days=3, wait=(2, 1), pwait=(1, 0), proc=(1, 0), arrive=(5, 2), minpay=.001, lo=.002)
            ev, lo = R.run_q(p, F, R.Arm(tab=((c,) * 4 + (0.,) * 4,), rf=f1 / .01, rf0=f0 / f1, cf=.5, cf2=.5, pause=w, ask=True, st=1, lv=(15., 15.), end=0), "66")[::2]
            i = next((i for i, (_, v) in enumerate(ev) if v > 0), None)
            if i is not None:
                ev = [*ev[:i], (ev[i][0], min(ev[i][1], .98 * 400. - 10.)), *ev[i + 1:]]
        s, first, day, back = 0., np.nan, 999., 999.
        for m, v in ev:
            d = (m - lo) / 1440
            if d >= 365:
                break
            s += v * (1.025 if v < 0 else 1.)
            if s < -Z.BUDGET:                                               # $154 spent: no further try
                break
            if v > 0 and day == 999.:
                first, day = float(v), d
            if s >= 0 and v > 0 and back == 999.:
                back = d
        out.append((first, day, back))
    return j, np.array(out, float)


if __name__ == "__main__":
    import multiprocessing as mp
    J = [(x, q, sd, 250) for x in (None, BEST) for q in ("16-23", "24-26") for sd in (2983, 2984, 2985, 2986)]
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(hist, J, chunksize=1))
    for q in ("16-23", "24-26"):
        for x in (None, BEST):
            a = np.concatenate([r[x, q, sd, 250] for sd in (2983, 2984, 2985, 2986)])
            f = a[~np.isnan(a[:, 0]), 0]
            print(q, "plan C" if x is None else "FXC   ", f"| first payout: typical {np.median(f):.0f}, lowest tenth {np.quantile(f, .1):.0f}, highest tenth {np.quantile(f, .9):.0f} | paid {np.mean(a[:, 1] < 365):.1%}, typical day {np.median(a[:, 1]):.0f} | money back within the year {np.mean(a[:, 2] < 365):.1%}, typical day {np.median(a[:, 2]):.0f}")
