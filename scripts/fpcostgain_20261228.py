"""FPCOSTGAIN (docs/PREREG_FPCOSTGAIN_20261228.md): COSTLIM=1 uv run python -u -m scripts.fpcostgain_20261228"""
import multiprocessing as mp

import numpy as np

import scripts.cfdhidden_20261226 as H

if __name__ == "__main__":
    H.R.load()
    fa, H.BASE = H.C.arms()[H.FP], H.N._P["FRAC"]
    A = {"as charged": 0., "measured cost": (2.04 - 2.97) * 29919.25 / 27403}
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(H.cost, [(H.FP, fa, q, s, (0., (), v)) for v in A.values() for q in H.N.POOLS for s in range(871, 877)]))
    for q in H.N.POOLS:
        m = {}
        for k, v in A.items():
            x = np.concatenate([r[(H.FP, q, s, (0., (), v))] for s in range(871, 877)])
            m[k] = x[:, 0].mean()
            print(f"FundingPips $10K {q} {k:14s} {v:+.2f} points: {m[k]:,.0f}/yr, first money day {H.N.med(x[:, 2]):.0f}, own cash {H.N.med(x[:, 3]):.0f}")
        g = m["measured cost"] - m["as charged"]
        print(f"   gain {g:+,.0f}/yr ({g / m['as charged']:+.1%})")
