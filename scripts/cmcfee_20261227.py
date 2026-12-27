"""CMCBOT: CMC's figures with the fee paid back at the pass and the real smallest request. uv run python -u -m scripts.cmcfee_20261227
Lines without "before" / "quick" are read by jx_table."""
import multiprocessing as mp
import sys
from dataclasses import replace

sys.argv = ["x"]
import numpy as np

import scripts.cfdlimits_20261226 as L

R, N = L.R, L.N


def job(j):
    n, lab, z, q, s = j
    F, a = V[n]
    if lab == "before":
        F = replace(F, pback=(), minpay=.005 if n.endswith("10K") else .0005)
    return j, np.array([N.stats(R.run_l(p, F, replace(a, end=z))) for p in N.paths(q, s)])


if __name__ == "__main__":
    R.load()
    now = R.setup()
    V = {n: (R.FIRMS[n], now[n]) for n in ("CMC Direct 10K", "CMC Direct")}
    SS = range(311, 315)
    J = [(n, lab, z, q, s) for n in V for lab, z in (("now", 0), ("before", 0), ("now", 1)) for q in N.POOLS for s in SS]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, J))
    for n in V:
        for lab, z in (("now", 0), ("before", 0), ("now", 1)):
            for q in N.POOLS:
                x = np.concatenate([r[(n, lab, z, q, s)] for s in SS])
                d = [N.med(x[:, 2], v) for v in (.1, .25, .75, .9)]
                print(f"{n} | {q} | {('slow', 'quick')[z]} | {lab} | {x[:, 0].mean():,.0f}/yr | first money day {N.med(x[:, 2]):.0f} (10/25/75/90%: {'/'.join(f'{v:.0f}' for v in d)}) | first payout {np.nanmedian(x[:, 6]):.0f} | own cash {N.med(x[:, 3]):.0f} / {N.med(x[:, 3], .95):.0f} | year 1 {np.median(x[:, 4]):,.0f} / - | red {100 * np.mean(x[:, 4] < 0):.1f}% | fees/yr {x[:, 5].mean():,.0f}")
