"""CFDAGREE (docs/PREREG_CFDAGREE_20261225.md): take the opening trade only when something else confirms it.
uv run python -u -m scripts.cfdagree_20261225 stage1 | stage2 RULE [quick]"""
import glob
import multiprocessing as mp
import sys
from dataclasses import replace

import numpy as np
import pandas as pd

import scripts.fp10k_20261225 as N
from scripts.cfdlock_20261225 import BASE
from scripts.fp10k_speed_20261225 import checks

M = {}                                                                      # rule -> rows of the trade table that are taken


def opening(files, nq=None):
    """per New York day: price at 08:30, 09:30, first six minutes, last minute, previous 15:55 close, median range"""
    b = nq if nq is not None else pd.concat([pd.read_parquet(f) for f in files]).drop_duplicates("ts").sort_values("ts")
    b = b[b.ts >= "2014-06-01"]
    t = b.ts.dt.tz_convert("America/New_York")
    b = b.assign(day=t.dt.date.to_numpy(), m=(t.dt.hour * 60 + t.dt.minute).to_numpy())
    r = b[(b.m >= 570) & (b.m < 956)].groupby("day").agg(h=("high", "max"), l=("low", "min"), c=("close", "last"), n=("close", "size"))
    r = r[r.n >= 200]
    f = b[(b.m >= 570) & (b.m <= 575)].groupby("day").agg(o=("open", "first"), c=("close", "last"), h=("high", "max"), l=("low", "min"), v=("volume", "sum"))
    f["last"] = b[b.m == 575].groupby("day").apply(lambda x: x.close.iloc[-1] - x.open.iloc[0], include_groups=False)
    f["pre"] = f.o - b[(b.m >= 510) & (b.m < 570)].groupby("day").open.first()
    f["med"] = (r.h - r.l).rolling(20).median().shift(1).reindex(f.index)
    f["night"] = f.o - r.c.shift(1).reindex(f.index)
    f["vmed"] = f.v.rolling(20).median().shift(1)
    f["mv"] = f.c - f.o
    return f


def rules():
    from ict import data as D
    p = N.load()
    q = opening(None, D.load("1m", False)).reindex(p["real"].day)
    o = {k: opening(sorted(glob.glob(f"data/raw/{k}_v_0_1m_*.parquet"))).reindex(p["real"].day) for k in ("ES", "YM", "RTY")}
    d = np.sign(q.mv.to_numpy())
    same = lambda x: np.where(np.isfinite(x), np.sign(x) == d, True)
    a, b, c = (same(o[k].mv.to_numpy()) for k in ("ES", "YM", "RTY"))
    eff = (q.mv.abs() / (q.h - q.l)).to_numpy()
    rel = (q.mv.abs() / q.med).to_numpy(), (o["ES"].mv.to_numpy() * d / o["ES"].med.to_numpy())
    M.update({"a ES agrees": a, "b YM agrees": b, "c RTY agrees": c, "d two of three": a.astype(int) + b + c >= 2, "e all three": a & b & c,
              "f 08:30-09:30 same": same(q.pre.to_numpy()), "g 08:30-09:30 opposite": ~same(q.pre.to_numpy()), "h overnight same": same(q.night.to_numpy()),
              "i overnight opposite": ~same(q.night.to_numpy()), "j clean 0.5": ~(eff < .5), "k clean 0.7": ~(eff < .7), "l last minute": same(q["last"].to_numpy()),
              "m stronger than ES": ~(rel[0] < rel[1]), "n volume": ~(q.v < q.vmed).to_numpy()})
    return p, d


def job(j):
    n, a, e, q, s = j
    t = M[n].tolist() if n else None
    return j, np.array([N.stats(N.run(p if t is None else [x for x in p if t[x[0]]], a, e)) for p in N.paths(q, s)])


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, sorted(set(jobs), key=str), chunksize=1))


def stage1():
    p, d = rules()
    r, y = p["real"], np.array([str(x)[:4] for x in p["real"].day])
    R = (r.pts / r.S).to_numpy()
    m = (y >= "2016") & (y < "2024")
    m3 = lambda k: (R[k].mean(), R[k].std() / np.sqrt(k.sum()))
    side = np.array([1 if x > 0 else -1 for x in d])
    print(f"trades 2016-23 {m.sum()}, average {R[m].mean():+.3f} stops; opening move known on {np.mean(d[m] != 0):.1%}; up signals {np.mean(side[m] > 0):.0%}")
    SS = (701, 702, 703)
    o = many([(n, BASE, "66", "16-23", s) for n in (None, *M) for s in SS])
    al = lambda n: np.concatenate([o[(n, BASE, "66", "16-23", s)] for s in SS])
    b = al(None)
    print("today", N.line(b))
    for n, k in M.items():
        (x, sx), (z, sz) = m3(m & k), m3(m & ~k)
        t = (x - z) / np.hypot(sx, sz)
        h = [R[g & k].mean() - R[g & ~k].mean() for g in (m & (y < "2020"), m & (y >= "2020"))]
        w = al(n)
        g = w[:, 0].mean() / b[:, 0].mean() - 1
        bad = checks(w, b, None, None) + (["days"] if N.med(w[:, 2]) > N.med(b[:, 2]) else []) + (["+5%"] if g < .05 else []) + (["t"] if t < 2 or min(h) <= 0 else [])
        print(f"{n:24s} taken {k[m].mean():4.0%} | taken {x:+.3f}, skipped {z:+.3f}, t {t:+.1f}, halves {h[0]:+.2f} {h[1]:+.2f} | {g:+6.1%} | {N.line(w)} | {bad or 'ok'}")


def stage2(n, quick, SS=range(711, 723)):
    rules()
    n = next(x for x in M if x.startswith(n))
    a = replace(BASE, **(N.QUICK if quick else {}))
    r = many([(k, a, e, q, s) for k in (None, n) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
    for e in ("66", "full", "bad"):
        for q in N.POOLS:
            b, w = (np.concatenate([r[(k, a, e, q, s)] for s in SS]) for k in (None, n))
            print(f"{'quick' if quick else 'slow'} | {e:4s} | {q} | today {N.line(b)}\n{n:>28s} {N.line(w)} | profit {w[:, 0].mean() / b[:, 0].mean() - 1:+.1%} | {checks(w, b, None, None) or 'ok'}")


if __name__ == "__main__":
    A = sys.argv[1:]
    stage1() if A[0] == "stage1" else stage2(A[1], "quick" in A)
