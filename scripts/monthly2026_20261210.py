"""ROLLSTART2026 addendum B: month-by-month net cash for one Lucid account in 2026 (W and Z, $1,300).

    uv run python -m scripts.monthly2026_20261210
"""
from __future__ import annotations

import multiprocessing as mp
import sys

import pandas as pd

sys.argv = [sys.argv[0], "ff"]
import scripts.rollstart2_20261209 as R2  # noqa: E402

FF, M, L, C850 = R2.FF, R2.M, R2.L, R2.C850
M.HI = "2026-12-02"
CT = 49.0


def months(args):
    strat, late, start = args
    key = f"M{strat}{int(late)}{start}"
    M.WIN[key] = (start, M.HI)
    t = FF._B[(strat, 1300, late)]
    st = [x for x in [M.capped(M.window(C850.recost(t, "A"), key), 1200)] if len(x)]
    rows, _, _ = L.plan(st, False, True, True)
    r = pd.Series(rows["delta"].to_numpy(), index=pd.DatetimeIndex(rows["ts"]))
    m = r.groupby(r.index.strftime("%Y-%m")).sum()
    idx = pd.period_range(start[:7], "2026-11", freq="M").strftime("%Y-%m")
    return args, (m.reindex(idx, fill_value=0.0) - CT)


def main() -> int:
    specs = [("friend", s, (1300, lt)) for s in ("W", "Z") for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (_, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    jobs = [(s, lt, st) for s in ("W", "Z") for lt in (False, True) for st in ("2026-01-01", "2026-11-01")]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(months, jobs, chunksize=1))
    print("Month-by-month net cash, ONE Lucid account at $1,300, payouts minus fees/resets and CrossTrade $49/mo\n")
    print("Account opened 2026-01-01:")
    cols = [(s, lt) for s in ("W", "Z") for lt in (False, True)]
    print(f"  {'month':<9}" + "".join(f"{s + (' late' if lt else ' on-time'):>12}" for s, lt in cols))
    for mo in R[("W", False, "2026-01-01")].index:
        print(f"  {mo:<9}" + "".join(f"{R[(s, lt, '2026-01-01')][mo]:>12,.0f}" for s, lt in cols))
    print(f"  {'total':<9}" + "".join(f"{R[(s, lt, '2026-01-01')].sum():>12,.0f}" for s, lt in cols))
    print("\nAccount opened 2026-11-01, November:")
    print("  " + "".join(f"{s + (' late' if lt else ' on-time'):>12}" for s, lt in cols))
    print("  " + "".join(f"{R[(s, lt, '2026-11-01')].sum():>12,.0f}" for s, lt in cols))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
