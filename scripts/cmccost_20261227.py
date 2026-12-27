"""CMCBOT: CMC $100K after card and payout costs (cfdhidden100 for one firm). COSTLIM=1 uv run python -u -m scripts.cmccost_20261227"""
import multiprocessing as mp

import numpy as np

import scripts.cfdhidden_20261226 as H

R, N = H.R, H.N

if __name__ == "__main__":
    assert H.C.COSTLIM
    R.load()
    now = R.setup()
    H.V, H.BASE = {"CMC Direct": (R.FIRMS["CMC Direct"], now["CMC Direct"])}, N._P["FRAC"]
    K = ("A today", "B realistic")
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(H.cost, [("CMC Direct", H.V["CMC Direct"], q, s, H.SC[k]) for q in N.POOLS for s in range(311, 315) for k in K]))
    for q in N.POOLS:
        a, b = (np.concatenate([r["CMC Direct", q, s, H.SC[k]] for s in range(311, 315)]) for k in K)
        print(f"CMC Direct 100K {q}: before costs {a[:, 0].mean():,.0f} | after {b[:, 0].mean():,.0f} a year | own cash {N.med(a[:, 3]):.0f} -> {N.med(b[:, 3]):.0f}")
