"""FINPRO Addendum B: 200 resampled histories (4-week blocks of whole weeks), same histories for every setting.

CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.finpro_boot_20261223
"""
from __future__ import annotations

import datetime as dt
import multiprocessing as mp

import numpy as np

import scripts.finpro_20261223 as F

CUR = ("risk", .02, .0125)
CELLS = [("current + perks", "1-Step Pro", CUR, {}), ("current, no perks", "1-Step Pro", CUR, dict(perks=False)),
         ("1-Step risk-sized 1.5/1.5 + perks (context)", "1-Step Pro", ("risk", .015, .015), {})]
CELLS += [(f"{p} fixed {r:.2%}", p, ("fixed", r), {}) for p in F.PLANS for r in (.0075, .01, .0125, .015)]
CELLS += [(f"{p} fixed 1.50% +2pt", p, ("fixed", .015), dict(extra=2.0)) for p in F.PLANS] + [("current + perks +2pt", "1-Step Pro", CUR, dict(extra=2.0))]
POOLS = {"24-26": ("2024-01-01", F.END), "16-23": ("2016-01-01", "2024-01-01")}
LO, HI = "2024-01-01", F.END
_G = {}


def paths(a, lo, hi, n=200, block=4, seed=1):
    wk = np.array([F.week(d) for d in a["day"]])
    lo, hi = dt.date.fromisoformat(lo), dt.date.fromisoformat(hi)
    w = [x for x in sorted(set(wk)) if lo <= x < hi]
    ix = {x: np.where(wk == x)[0] for x in w}
    slot = [F.week(dt.date.fromisoformat(LO)) + dt.timedelta(7 * k) for k in range(148)]
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        s = [w[(j + b) % len(w)] for j in rng.integers(0, len(w), len(slot) // block + 1) for b in range(block)][:len(slot)]
        idx, day = [], []
        for t, x in zip(slot, s):
            for i in ix[x]:
                idx.append(i)
                day.append(t + (a["day"][i] - x))
        o = {k: a[k][idx] for k in a if k != "day"}
        o["day"] = np.array(day, dtype=object)
        out.append(o)
    return out


def job(j):
    pool, c = j
    _, plan, z, kw = CELLS[c]
    r = [F.replay(p, plan, LO, HI, z, **kw)[:2] for p in _G[pool]]
    return j, np.array(r)


def main():
    real, _, _ = F.load()
    a = F.arr(real)
    for k, (lo, hi) in POOLS.items():
        _G[k] = paths(a, lo, hi)
    with mp.get_context("fork").Pool(4) as p:
        R = dict(p.imap_unordered(job, [(k, c) for k in POOLS for c in range(len(CELLS))]))
    for k in POOLS:
        b = R[(k, 0)]
        print(f"\n{k} pool, 200 histories of 2.8 years: $/yr mean, 5%, 50%, 95%, share losing | cash median, 90%, 99% | vs current: $ x, cash50 x, cash90 x")
        for c, (nm, *_r) in enumerate(CELLS):
            y, d = R[(k, c)].T
            print(f"  {nm:46s} {y.mean():>8,.0f} {np.percentile(y, 5):>8,.0f} {np.median(y):>8,.0f} {np.percentile(y, 95):>8,.0f} {np.mean(y < 0):>5.1%} | "
                  f"{np.median(d):>7,.0f} {np.percentile(d, 90):>7,.0f} {np.percentile(d, 99):>7,.0f} | {y.mean() / b[:, 0].mean():.2f} "
                  f"{np.median(d) / np.median(b[:, 1]):.2f} {np.percentile(d, 90) / np.percentile(b[:, 1], 90):.2f}")


if __name__ == "__main__":
    main()
