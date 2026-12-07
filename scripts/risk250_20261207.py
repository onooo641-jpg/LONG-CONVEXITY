"""RISK250 (docs/PREREG_RISK250_20261207.md): W on one account with a $250 budget, at lower fixed risk per trade.

    uv run python -m scripts.risk250_20261207 | tee docs/jx_runs/risk250_20261207.txt
"""
import multiprocessing as mp

import pandas as pd

import scripts.audit_w_20261207 as A
import scripts.budget_w_20261207 as B
from scripts.marketmix_corrected_20261126 import capped

RISKS = (500, 650, 900, 1100, 1300)


def job(args):
    risk, firm = args
    A.CONFIGS["W@"] = (A.CONFIGS["W"][0], risk)
    rules, dll = A.FIRMS_COST[firm]
    t = B.trades("W@")
    d = B.starts(capped(t, dll) if dll else t, rules)
    ev = A.evaluate(t, {firm: A.FIRMS_COST[firm]}, True)[firm]
    return args, (d, ev, len(t))


def main():
    from ict import data as D
    A._BARS = D.load("1m")
    jobs = [(r, f) for f in A.FIRMS_COST for r in RISKS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("RISK250: W, one account, 118 monthly starts 2016-01..2025-10, corrected model (C1-C5, strict)\n")
    best = {}
    for f in A.FIRMS_COST:
        print(f"== {f}")
        for r in RISKS:
            d, ev, n = R[(r, f)]
            print(f"  risk ${r:>5,} n={n:>5} | within $250 {(d.worst >= -250).mean():>4.0%}, $400 {(d.worst >= -400).mean():>4.0%}, "
                  f"$600 {(d.worst >= -600).mean():>4.0%} | first payout median {d.days.median():>4.0f} d | 12-mo net median "
                  f"${d.net12.median():>7,.0f}, below $0 {(d.net12 < 0).mean():>4.0%} | $/yr 2016-26 ${ev['2016-26']:>7,.0f}, "
                  f"HOLDOUT ${ev['HOLDOUT']:>7,.0f}")
        base = R[(1300, f)][0]
        ok = [r for r in RISKS if R[(r, f)][0].net12.median() >= 0.5 * base.net12.median()]
        pick = max(ok, key=lambda r: ((R[(r, f)][0].worst >= -250).mean(), r))
        gain = (R[(pick, f)][0].worst >= -250).mean() - (base.worst >= -250).mean()
        best[f] = (pick, gain)
        print(f"  decision: {'risk $' + format(pick, ',') + f' raises $250 coverage by {gain:.0%}' if gain >= 0.10 else 'lower risk does not help by >= 10 points; save more cash'}\n")


if __name__ == "__main__":
    main()
