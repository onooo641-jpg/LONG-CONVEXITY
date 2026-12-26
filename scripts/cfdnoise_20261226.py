"""CFDNOISE stage 1 (docs/PREREG_CFDNOISE_20261226.md): uv run python -u -m scripts.cfdnoise_20261226"""
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.cfdedge_20261226 as E

K = E.K


def extra(mk, late=0, cost=1., win=14, step=30):
    """-> per day: the bot's result, the second trade's result, and whether it followed a messy morning (stops, after costs; nan = none)"""
    days, a, _, _ = T[mk]
    o, h, l, c, v = a
    n = len(days)
    base = pd.Series(np.nanmax(h, 1) - np.nanmin(l, 1)).rolling(20, min_periods=20).median().shift(1).to_numpy()
    cl = pd.DataFrame(c).ffill(axis=1).to_numpy()
    sig = pd.DataFrame(np.abs(cl / o[:, [0]] - 1)).rolling(win, min_periods=win).mean().shift(1).to_numpy()
    pc = np.r_[np.nan, cl[:-1, 385]]
    up, dn = np.maximum(o[:, 0], pc)[:, None] * (1 + sig), np.minimum(o[:, 0], pc)[:, None] * (1 - sig)
    d = np.sign(c[:, 5] - o[:, 0])
    eff = np.abs(c[:, 5] - o[:, 0]) / (np.nanmax(h[:, :6], 1) - np.nanmin(l[:, :6], 1))
    ok = np.isfinite(base + o[:, 6] + o[:, 0] + c[:, 5] + c[:, 385] + pc + sig[:, 60])
    b, x, messy = np.full(n, np.nan), np.full(n, np.nan), np.zeros(n, bool)
    for i in np.flatnonzero(ok):
        S, first = E.F * base[i], 0
        messy[i] = d[i] == 0 or eff[i] < .5
        if d[i]:
            r, end = E.go(a, i, 6, d[i], S)
            b[i] = (r - cost * E.FRAC * o[i, 6]) / S
            if not messy[i]:
                if r > 0 or end >= 385:
                    continue
                first = end + 1
        for m in range(30, 361, step):
            if m < first or not np.isfinite(o[i, m + late]):
                continue
            s = 1 if cl[i, m - 1] > up[i, m - 1] else -1 if cl[i, m - 1] < dn[i, m - 1] else 0
            if s:
                x[i] = (E.go(a, i, m + late, s, S)[0] - cost * E.FRAC * o[i, m + late]) / S
                break
    return days, b, x, messy


def job(j):
    return j, extra(j[0], **dict(j[1]))


def say(nm, x):
    x = x[np.isfinite(x)]
    print(f"  {nm:34s} {len(x):5d} trades | average {x.mean():+.3f} | t {x.mean() / x.std(ddof=1) * len(x) ** .5:+.2f} | winners {np.mean(x > 0):.0%}")
    return x.mean(), x.mean() / x.std(ddof=1) * len(x) ** .5


if __name__ == "__main__":
    T = {m: E.tables(m) for m in ("NQ", "ES", "YM")}
    V = {"rule": (), "one minute later": (("late", 1),), "double cost": (("cost", 2.),), "25 days": (("win", 25),), "marks every 15 minutes": (("step", 15),)}
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [("NQ", v) for v in V.values()] + [("ES", ()), ("YM", ())]))
    W = {"2010-15 unseen": ("2010-01-01", "2016-01-01"), "2016-23 seen": ("2016-01-01", "2024-01-01"), "2024-26 unseen": ("2024-01-01", "2026-10-29")}
    for nm, v in V.items():
        days, b, x, messy = r["NQ", v]
        k = {w: (days >= np.datetime64(a)) & (days < np.datetime64(z)) for w, (a, z) in W.items()}
        print("NQ,", nm)
        q = {w: say(w, x[m]) for w, m in k.items()}
        u = k["2010-15 unseen"] | k["2024-26 unseen"]
        t = say("UNSEEN together", x[u])
        if nm == "rule":
            say("  messy mornings, unseen", x[u & messy]), say("  after a stop, unseen", x[u & ~messy])
            for y in range(2010, 2027):
                z = x[(days.astype("datetime64[Y]").astype(int) + 1970 == y) & np.isfinite(x)]
                print(f"    {y}: {z.sum():+6.1f} stops from {len(z)} trades; the bot {np.nansum(b[days.astype('datetime64[Y]').astype(int) + 1970 == y]):+6.1f}")
            print("STAGE 1:", "HOLDS" if min(q["2010-15 unseen"][0], q["2024-26 unseen"][0]) > 0 and t[1] >= 2 else "FAIL")
    for mk in ("ES", "YM"):
        print(mk), say("2010-26", r[mk, ()][2])
