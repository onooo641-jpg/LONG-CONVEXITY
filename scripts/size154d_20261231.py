"""SIZE154 desk check, exact rules where they decide: DayTraders 25K Static as first account and both tries (rules as listed on propfirmmap.com, 28 October 2026)
$40 + $5 after the pass, target $2,500, static loss limit $750, no daily limit; funded: 8 days of at least $100 and best day at most 30% before a payout, at least $500 a payout, 100% to the trader.
Left out in its favour: best day at most 50% in the challenge, at most $1,000 a payout, whole micro contracts, commission.  SOCKET=.. python3 -I scripts/simrun.py scripts.size154d_20261231"""
import multiprocessing as mp

import numpy as np

import scripts.size154p_20261231 as P


def one(j):
    sd, n = j
    out = []
    for p in P.T.paths_y("16-23", sd, n, P.A.WEEKS):
        evs = [P.G.first(P.G.FP, p, "66", False, P.A.never)[0]] + [P.R.run_h(p, F, a, "66", quit=P.A.never)[0] for F, a in OPT]
        out.append([P.A.totals(sorted(ev, key=lambda v: v[0]), P.lo(), P.BUDGET) for ev in evs])
    return np.array(out, float)


if __name__ == "__main__":
    P.setup()
    P.R = P.Y.R
    k = dict(first=1, every=1, refund=False, act=5., wait=(1, 1), arrive=(2, 1), minpay=.02)
    rules = {"as listed": dict(pdays=8, cons=.30), "without the 8 days and the best-day rule": {}}
    O = {(r, c, f): P.gen(25e3, 40., c, f, w, ((.10, 1., .03, 0, 0),), 1., .03, 1., **k, **x) for r, x in rules.items() for c in (.005, .0075, .010, .015) for f in (.004, .006, .0075, .010) for w in (9.,)}
    OPT = list(O.values())
    with mp.get_context("fork").Pool(4) as w:
        r = np.concatenate(w.map(one, [(s, 100) for s in range(2993, 3001)]))
    print(len(r), "histories 2016-23, slow\nplan C".ljust(60), P.line(r[:, 0]))
    for g in rules:
        I = [i for i, x in enumerate(O) if x[0] == g]
        for i in sorted(I, key=lambda i: -r[:, 1 + i, 0].mean())[:3]:
            _, c, f = list(O)[i]
            print(f"{g}: {c:.2%} / {f:.2%}".ljust(58), P.line(r[:, 1 + i]))
