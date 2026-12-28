"""FP93: highest chance of a first payout, FundingPips $10K. docs/PREREG_FP93_20261229.md"""
import multiprocessing as mp
import sys
from dataclasses import replace
from itertools import product

ARGS = sys.argv[1:]

import numpy as np

import scripts.fpchance_year_20261228 as Y

C, N = Y.C, Y.N
BUD = (154.5, 222.5, 290.5)


def quick(w):
    """World.run for one account, stopped at the first payout request or once the biggest budget is gone"""
    ent, lo, hi = N._P["ent"], *(int(np.datetime64(N._P[k], "m").astype("int64")) for k in ("LO", "HI"))
    w.acc, w.bought, w.state = {0: w.mk(False)}, {0: 0}, {}
    next(w.acc[0])
    for i, sh in w.path:
        t0 = ent[i] + sh * N.DAY
        if t0 < lo or t0 >= hi:
            continue
        w.t = t0
        w.acc[0].send((i, sh, True))
        if w.paid < np.inf or sum(v for _, v in w.ev) < -BUD[-1]:
            break
    spent = -sum(v for _, v in w.ev if v < 0)
    return spent, (w.t - lo) // N.DAY if w.paid < np.inf else np.nan


def job(j):
    (er, rf, cc), q, s, full = j
    a = replace(V, er=er / 100, rf00=rf / 100, cc=cc)
    out = []
    for p in N.paths(q, s):
        w = C.World(p, None, a, "66", None)
        w.first = True
        if not full:
            out.append(quick(w))
            continue
        e = w.run()
        v0, d0 = np.array([y for _, y in e[0]]), np.array([(m - e[2]) // N.DAY for m, _ in e[0]])
        r = [N.stats(e)[0]]
        for b in BUD:
            z = np.flatnonzero(np.cumsum(v0) < -b)
            v, d = (v0[:z[0]], d0[:z[0]]) if len(z) else (v0, d0)
            g = np.flatnonzero(v > 0)
            r += [len(g) > 0, d[g[0]] if len(g) else np.nan, v[d <= 365].sum(), v[g[0]] if len(g) else np.nan]
        out.append(r)
    return j, np.array(out, float)


if __name__ == "__main__":
    assert C.COSTLIM
    C.R.load()
    V = C.arms()[C.FP][1]
    if ARGS[0] == "s1":
        G, SS = [(e, f, (.5, .6, .7)[int(ARGS[1])]) for e, f in product((1.4, 1.2, 1., .8, .6), (1.4, 1., .8, .6))], (2041, 2042)
    else:
        G, SS = list(eval(ARGS[1])), range(2051, 2055)
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(g, q, s, ARGS[0] == "s2") for g in G for q in N.POOLS for s in SS]))
    for g in G:
        t = f"challenge {g[0]:.1f}% funded {g[1]:.1f}% clean {g[2]} |"
        for q in N.POOLS:
            o = np.concatenate([r[g, q, s, ARGS[0] == "s2"] for s in SS])
            if ARGS[0] == "s1":
                ok = [~np.isnan(o[:, 1]) & (o[:, 0] < b) for b in BUD]
                t += f" {q}: " + " / ".join(f"{k.mean():.1%}" for k in ok) + f" day {np.median(o[ok[0], 1]):3.0f} |"
            else:
                t += f"\n   {q}: long run {o[:, 0].mean():6,.0f}/yr" + "".join(f" | ${b:.0f}: {o[:, k].mean():.1%} day {np.nanmedian(o[:, k + 1]):.0f} ${np.nanmedian(o[:, k + 3]):.0f}, year 1 {o[:, k + 2].mean():,.0f}" for b, k in zip(BUD, (1, 5, 9)))
        print(t, flush=True)
