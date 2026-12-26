"""FundingPips $10K with a hard limit of $154 own money: stop for good when the next fee does not fit (description only).
COSTLIM=1 uv run python -m scripts.fp_budget154_20261226"""
import itertools
import multiprocessing as mp
import sys
from dataclasses import replace

import numpy as np

ARGS = sys.argv[1:]

import scripts.cfdrelay_20261226 as C

N, CAP = C.N, 154.5
G = list(itertools.product((.017, .0155, .014, .012), (.014, .011, .008)))


def job(j):
    q, s, z, (er, rf), *e = j
    a, out = replace(C.ends(None, V, z), er=er, rf00=rf), []
    for p in N.paths(q, s):
        ev, _, lo = C.World(p, None, a, (e or ["66"])[0], None).run()
        x, d = np.array([v for _, v in ev]), np.array([(m - lo) // N.DAY for m, _ in ev])
        c = np.cumsum(x)
        stop = np.flatnonzero(c < -CAP)
        x, d = (x[:stop[0]], d[:stop[0]]) if len(stop) else (x, d)          # the fee that does not fit is never paid
        w = np.flatnonzero(x > 0)
        y = x[d <= 365].sum()
        out.append((len(w) > 0, d[w[0]] if len(w) else np.nan, x[w[0]] if len(w) else np.nan, y, len(stop) > 0 and d[-1] <= 365 and d[-1] >= 0 and stop[0] <= np.searchsorted([m for m, _ in ev], lo + 365 * N.DAY)))
    return j, np.array(out, float)


C.R.load()
V = C.arms()[C.FP][1]
if ARGS:                                                                    # confirm (docs/PREREG_CFD154_20261226.md)
    SS, H, fail = range(1581, 1585), ((.017, .014), (.014, .014)), []
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(q, s, z, g, e) for q in N.POOLS for s in SS for z in (0, 1) for g in H for e in ("66", "full", "bad")]))
    for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full", "bad")):
        o, w = (np.concatenate([r[(q, s, z, g, e)] for s in SS]) for g in H)
        for lab, x in (("1.7%", o), ("1.4%", w)):
            by = ", ".join(f"day {d} {np.mean(x[:, 1] <= d):.0%}" for d in (30, 45, 60, 90))
            print(q, ("slow", "quick")[z], e.ljust(4), lab, f"| payout {x[:, 0].mean():.1%}, typical day {np.nanmedian(x[:, 1]):.0f}, ${np.nanmedian(x[:, 2]):.0f} | paid by {by} | after a year: average ${x[:, 3].mean():,.0f}, typical ${np.median(x[:, 3]):,.0f}, below zero {np.mean(x[:, 3] < 0):.0%}")
        bad = [f"{q} {z} {e}"] if w[:, 3].mean() < o[:, 3].mean() or e == "66" and w[:, 0].mean() - o[:, 0].mean() < .05 else []
        fail += bad
    print("RESULT", "FAIL " + "; ".join(fail) if fail else "PASS")
elif __name__ == "__main__":
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(q, s, z, g) for q in N.POOLS for s in (1571, 1572, 1573) for z in (0, 1) for g in G]))
    for z, q in itertools.product((0, 1), N.POOLS):
        for g in G:
            o = np.concatenate([r[(q, s, z, g)] for s in (1571, 1572, 1573)])
            print(q, ("slow", "quick")[z], f"challenge {g[0]:.2%} funded {g[1]:.1%} | payout before the $154 is gone {o[:, 0].mean():.0%} | if so: typical day {np.nanmedian(o[:, 1]):.0f}, ${np.nanmedian(o[:, 2]):.0f} | after a year: average ${o[:, 3].mean():,.0f}, typical ${np.median(o[:, 3]):,.0f}, below zero {np.mean(o[:, 3] < 0):.0%}")
