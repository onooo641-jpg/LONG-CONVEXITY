"""News-wait fix: do the settings in use still beat the earlier ones, and does the wait still pay? (docs/PREREG_CFDLOCK_20261225.md, last section)
uv run python -u -m scripts.newsfix_20261225 fp | wsf | bright"""
import json
import sys
from dataclasses import replace

import numpy as np

import scripts.fp10k_20261225 as N

SS = range(601, 613)


def report(name, cells):
    bad, gap = [], []
    for (t, q), (a, b, c) in cells.items():
        for lab, o in zip("ABC", (a, b, c)):
            print(f"{name} | {t:5s} | {q} | {lab} | {N.line(o)}")
        m = lambda o: (o[:, 0].mean(), N.med(o[:, 2]), N.med(o[:, 3]), N.med(o[:, 3], .95))
        x, y = m(a), m(c)
        bad += [f"{t} {q} {n}" for n, no in (("days", x[1] >= y[1]), ("profit", x[0] < y[0]), ("own cash", x[2] > y[2] + .5), ("95% own cash", x[3] > 1.02 * y[3])) if no]
        gap.append(m(b)[0] / x[0] - 1)
        print(f"{'':>10s}profit of A against C {x[0] / y[0] - 1:+.1%}; without the wait {gap[-1]:+.1%}, days {m(b)[1] - x[1]:+.0f}")
    print(f"RESULT {name}: settings {'STAY' if not bad else 'GO BACK: ' + '; '.join(bad)} | wait {'STAYS' if np.mean(gap) <= .02 else 'GOES'} (without it {np.mean(gap):+.1%} on average)")


if __name__ == "__main__":
    M = sys.argv[1]
    T = ("slow", "quick")
    if M == "fp":
        from scripts.cfdlock_20261225 import BASE
        N.load()
        arms = (BASE, replace(BASE, nwait=False), N.Arm())
        f = lambda a, t: replace(a, **(N.QUICK if t == "quick" else {}))
        r = N.many([(f(a, t), "66", q, s) for a in arms for t in T for q in N.POOLS for s in SS])
        report("FundingPips $10K", {(t, q): [np.concatenate([r[(f(a, t), "66", q, s)] for s in SS]) for a in arms] for t in T for q in N.POOLS})
    else:
        import scripts.firms_rules_20261225 as R
        R.load()
        n = {"wsf": "WSFunded Ultra", "bright": "BrightFunded"}[M]
        x = [x for x in open("docs/jx_runs/firms_stage1_20261225.txt") if f" ARM {n} " in x][0]
        A = R.Arm(**json.loads(x.split("|")[1]))
        A = replace(A, er=1.2) if M == "wsf" else A
        print(A)
        arms = (A, replace(A, nwait=False), R.Arm())
        r = R.many([(n, replace(a, end=z), "66", q, s) for a in arms for z in (0, 1) for q in N.POOLS for s in SS])
        report(n, {(t, q): [np.concatenate([r[(n, replace(a, end=z), "66", q, s)] for s in SS]) for a in arms] for z, t in enumerate(T) for q in N.POOLS})
