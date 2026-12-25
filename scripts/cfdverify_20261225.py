"""CFDVERIFY (docs/PREREG_CFDVERIFY_20261225.md): Finotive's payout cuts, WSFunded's days, CMC's commission.  uv run python -u -m scripts.cfdverify_20261225 cmc | fin | wsf"""
import sys
from dataclasses import replace

import numpy as np

MODE = sys.argv[1:]
import scripts.cfdstate_20261225 as C

R, N = C.R, C.N
SS = range(1361, 1369)
CMC = .00005 * 29919.25                                                     # $25 per $1M each way


def go(cells):
    """cells: (label, account, arm)"""
    r = R.many([(n, a, "66", q, s) for _, n, a in cells for q in N.POOLS for s in SS])
    for t, n, a in cells:
        for q in N.POOLS:
            print(f"{t:46s} {q} {C.show(np.concatenate([r[(n, a, '66', q, s)] for s in SS]))}", flush=True)


def main():
    R.load()
    now = R.setup()
    F = R.FIRMS
    if MODE[0] == "cmc":
        for n in ("CMC Direct 10K", "CMC Direct"):
            F[n + " $0"] = replace(F[n], com=0.)
            F[n + " fee"] = replace(F[n], com=CMC)
            F[n + " fee+1"] = replace(F[n], com=CMC + 1)
        go([(n + v, n + v, now[n]) for n in ("CMC Direct 10K", "CMC Direct") for v in (" $0", " fee", " fee+1")])
    if MODE[0] == "fin":
        n = "Finotive 1-Phase 10K"
        go([(f"{n} {p:.0%} of payouts cut to {x:.0%}", n, replace(now[n], cut=(p, x) if p else ())) for p, x in ((0, .1), (.1, .1), (.25, .1), (.5, .1), (1., .1), (.25, 0.), (.5, 0.))])
    if MODE[0] == "wsf":
        n = "WSFunded Ultra 10K"
        q = F[n]
        ph = tuple((t, dl, m, md, 4) for t, dl, m, md, _ in q.evals)
        F[n + " phase"] = replace(q, evals=ph)
        F[n + " both"] = replace(q, evals=ph, pdays=4)
        F[n + " open5"] = replace(q, wait=(5, 1))
        go([(t, n + v, a) for v, w in (("", "today"), (" open5", "opens after 5 days"), (" phase", "4 winning days a phase"), (" both", "4 winning days a phase and a payout")) for t, a in ((f"WSF 8x, {w}", now[n]),)])
        print("size cap now", now[n].lv or q.lev)


main()
