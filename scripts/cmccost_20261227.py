"""CMCBOT: CMC $100K after card and payout costs (cfdhidden100 for one firm). COSTLIM=1 uv run python -u -m scripts.cmccost_20261227 [wsfunded | ftmo]        wsfunded: WSFunded Ultra without its old pause (29 Dec); ftmo: FTMO Swing with its real opening time (29 Dec)"""
import multiprocessing as mp
import sys
from dataclasses import replace

WSF, FTMO = "wsfunded" in sys.argv, "ftmo" in sys.argv

import numpy as np

import scripts.cfdhidden_20261226 as H

R, N = H.R, H.N

if __name__ == "__main__":
    assert H.C.COSTLIM
    R.load()
    now = R.setup()
    n = "WSFunded Ultra" if WSF else "FTMO Swing" if FTMO else "CMC Direct"
    H.V, H.BASE = {n: (replace(R.FIRMS[n], wait=(4, 1)) if FTMO else R.FIRMS[n], replace(now[n], pause=9.) if WSF else now[n])}, N._P["FRAC"]
    K = ("A today", "B realistic")
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(H.cost, [(n, H.V[n], q, s, H.SC[k]) for q in N.POOLS for s in range(311, 315) for k in K]))
    for q in N.POOLS:
        a, b = (np.concatenate([r[n, q, s, H.SC[k]] for s in range(311, 315)]) for k in K)
        print(f"{n} 100K {q}: before costs {a[:, 0].mean():,.0f} | after {b[:, 0].mean():,.0f} a year | own cash {N.med(a[:, 3]):.0f} -> {N.med(b[:, 3]):.0f}")
