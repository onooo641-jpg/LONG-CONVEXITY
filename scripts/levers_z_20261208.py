"""LEVERSZ: Z's start-up coverage vs cash on one LucidFlex 50K (docs/PREREG_LEVERSZ_20261208.md).

    uv run python -m scripts.levers_z_20261208 | tee docs/jx_runs/levers_z_20261208.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.budget_z_20261208 as BZ  # sets the #877 model flags first (via #879)

P877, C850, C875, M, L = BZ.P877, BZ.C850, BZ.C875, BZ.M, BZ.L
RISKS = (600, 900, 1100, 1300)
BUDGETS = (500, 750, 1000, 1500)
CT_YR = 49.0 * 12


def job(args):
    r, s0 = args
    return args, BZ.one(((r, "one"), s0))[1]


def yr(args):
    r, w = args
    t = M.window(BZ._BOOKS[r], w)
    rows, _, _ = L.plan([t], False, True, True)
    return args, P877.fx(M.pstats(L.series(rows, w), w)[1])


def main() -> int:
    bars = C875._bars()
    for r in RISKS:
        t = C875._book(bars, {}, r, True)
        BZ._BOOKS[r] = M.capped(C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True)
    tz = BZ._BOOKS[1300]["entry_ts"].dt.tz
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz=tz))
    with mp.get_context("fork").Pool(3) as pool:
        R = dict(pool.map(job, [(r, s) for r in RISKS for s in starts], chunksize=4))
        Y = dict(pool.map(yr, [(r, w) for r in RISKS for w in ("SEARCH", "HOLDOUT")], chunksize=1))
    print("LEVERSZ: Z on one LucidFlex 50K, certain-only fill bar, entries 1 minute late; 118 monthly starts 2016-01..2025-10\n")
    base = Y[(1300, "HOLDOUT")] - CT_YR
    cov = {}
    for ct, col in (("no CrossTrade", "worst"), ("with CrossTrade", "worst_ct")):
        print(f"{ct}: share of starts covered by budget (all starts | 2024-25 starts)")
        print(f"{'risk':>7}" + "".join(f"{'$' + format(b, ','):>16}" for b in BUDGETS) + f"{'50% needs':>11}{'75% needs':>11}")
        for r in RISKS:
            d = pd.DataFrame([R[(r, s)] for s in starts])
            d24 = pd.DataFrame([R[(r, s)] for s in starts if s.year >= 2024])
            cells = "".join(f"{(-d[col] <= b).mean():>8.0%} | {(-d24[col] <= b).mean():>4.0%}" for b in BUDGETS)
            cov[(ct, r)] = (-d[col] <= 1000).mean()
            print(f"{r:>7,}{cells}{-d[col].quantile(0.5):>11,.0f}{-d[col].quantile(0.25):>11,.0f}")
        print()
    print(f"{'risk':>7}{'2024-26 $/yr':>14}{'(with CT)':>11}{'2016-20 $/yr':>14}{'first payout':>14}")
    for r in RISKS:
        d = pd.DataFrame([R[(r, s)] for s in starts])
        print(f"{r:>7,}{Y[(r, 'HOLDOUT')]:>14,.0f}{Y[(r, 'HOLDOUT')] - CT_YR:>11,.0f}{Y[(r, 'SEARCH')]:>14,.0f}"
              f"{np.nanmedian(d.days):>10.0f} days")
    print("\n'Better start' rule: 2024-26 $/yr (with CrossTrade) >= 80% of $1,300's and coverage at $1,000 higher")
    for r in RISKS[:-1]:
        ok = (Y[(r, "HOLDOUT")] - CT_YR >= 0.8 * base
              and cov[("with CrossTrade", r)] > cov[("with CrossTrade", 1300)])
        print(f"  ${r:,}: {'BETTER START' if ok else 'no'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
