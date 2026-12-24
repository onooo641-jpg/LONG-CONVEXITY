"""Least money to reach the FIRST PAYOUT, per CFD firm and account size: fees paid in until then, days, size of the payout. A measurement, nothing is chosen.
List prices, +1 point, one account at a time, re-bought after each failure; the bot's 3% (10K: 5%) pause at FundingPips up to 50K.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv LEAN_SEED=1 uv run python -u -m scripts.cfdfirstpay_20261224
"""
import datetime as dt
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdsecond_20261224 as S

K, E, W, C, G, A = S.K, S.E, S.W, S.C, S.G, S.A


def job(j):
    k, z, q = j
    R, lev, risk, skip = W.rules(k, z)
    if k == "fpips" and z < 100:
        R["funded"]["coast"] = .05 if z == 10 else .03
    tf, te = W.frames(k, R, lev, risk, 1.)
    sk, u, o = G["skip"] if skip else None, z / W.FULL[k], []
    for p in G["paths"][q]:
        ev = sorted(G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk), events=True)[4], key=lambda e: e[0])
        i = next((i for i, e in enumerate(ev) if e[1] > 0), None)
        if i is None:
            o.append((np.nan, -sum(e[1] for e in ev) * u, np.nan))
            continue
        d = ev[i][0] - ev[0][0]
        o.append((d.days if isinstance(d, dt.timedelta) else d / np.timedelta64(1, "D"), -sum(e[1] for e in ev[:i]) * u, ev[i][1] * u))
    return j, np.array(o, float)


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    K.engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    seed = int(os.environ.get("LEAN_SEED", "1"))
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(seed)
    C.lay_paths()
    np.random.default_rng = old
    jobs = [(k, z, q) for k in W.F for z in W.F[k][1] if z <= 100 for q in ("24-26", "16-23")]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, jobs))
    print(f"seed {seed}. account | first fee | paid in until the first payout, typical / 4 in 5 (never paid counts as more) | days typical / 4 in 5 | first payout typical | never; 2024-26 || 2016-23")
    for k in W.F:
        for z in W.F[k][1]:
            if z > 100:
                continue
            t = []
            for q in ("24-26", "16-23"):
                a = r[(k, z, q)]
                n = np.isnan(a[:, 0])
                c, d = np.where(n, np.inf, a[:, 1]), np.where(n, np.inf, a[:, 0])
                pc = lambda v, x: np.sort(v)[int(np.ceil(x * len(v))) - 1]
                t.append(f"{pc(c, .5):6,.0f} / {pc(c, .8):6,.0f} | {pc(d, .5):4.0f} / {pc(d, .8):4.0f} | {np.nanmedian(a[:, 2]):6,.0f} | {n.mean():4.0%}")
            print(f"  {k:6s} {z:3d}K | {W.F[k][1][z][0]:4.0f} + {W.F[k][1][z][1]:4.0f} | {t[0]} || {t[1]}")


if __name__ == "__main__":
    main()
