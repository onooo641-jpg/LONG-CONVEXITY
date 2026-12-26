"""Audacity with its real commission: $10 a lot at contract size 10 = 1 point (docs/PREREG_CFDSPECS_20261226.md). COSTLIM=1 uv run python -m scripts.audacity_com_20261226"""
import multiprocessing as mp
from dataclasses import replace

import numpy as np

import scripts.cfdlimits_20261226 as L

C, R, N, big = L.C, L.R, L.N, L.big
COM = 1. * 29919.25 / 27800                                                 # 1 point at today's index, as a share of price like every other cost

if __name__ == "__main__":
    R.load()
    now = R.setup()
    V = C.arms()
    V.update({n: (R.FIRMS[n], now[n]) for n in now if not n.endswith("10K")})
    V = {n + t: (F and replace(F, com=c), a) for n, (F, a) in V.items() if "Audacity" in n for t, c in (("", COM), (" no commission", 0.))}
    L.V = V
    SS = range(311, 315)
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(big, [(n, q, s) for n in V for q in N.POOLS for s in SS]))
    for n in V:
        for q in N.POOLS:
            x = np.concatenate([r[(n, q, s)] for s in SS])
            d = [N.med(x[:, 2], v) for v in (.1, .25, .75, .9)]
            print(f"{n} | {q} | slow | now | {x[:, 0].mean():,.0f}/yr | first money day {N.med(x[:, 2]):.0f} (10/25/75/90%: {'/'.join(f'{v:.0f}' for v in d)}) | first payout {np.nanmedian(x[:, 6]):.0f} | own cash {N.med(x[:, 3]):.0f} / {N.med(x[:, 3], .95):.0f} | year 1 {np.median(x[:, 4]):,.0f} / - | red {100 * np.mean(x[:, 4] < 0):.1f}% | fees/yr {x[:, 5].mean():,.0f}", flush=True)
