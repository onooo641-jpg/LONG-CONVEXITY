"""ROLLSTART2026 addendum C: month-by-month cash for one Lucid account opened 1 Jan 2024 / 2025 / 2026.

    uv run python -m scripts.monthly3y_20261210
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
YEARS = {"2024": "2024-12", "2025": "2025-12", "2026": "2026-11"}


def months(args):
    strat, late, year = args
    start, end = f"{year}-01-01", YEARS[year]
    key = f"Y{strat}{int(late)}{year}"
    M.WIN[key] = (start, str((pd.Period(end, "M") + 1).start_time.date()))
    t = FF._B[(strat, 1300, late)]
    st = [x for x in [M.capped(M.window(C850.recost(t, "A"), key), 1200)] if len(x)]
    rows, _, _ = L.plan(st, False, True, True)
    r = pd.Series(rows["delta"].to_numpy(), index=pd.DatetimeIndex(rows["ts"]))
    m = r.groupby(r.index.strftime("%Y-%m")).sum()
    idx = pd.period_range(f"{year}-01", end, freq="M").strftime("%Y-%m")
    return args, (m.reindex(idx, fill_value=0.0) - CT)


def pocket(net):
    run, low, out = 0.0, 0.0, []
    for v in net:
        run += v
        need = max(0.0, low - run) if run < 0 else 0.0
        low = min(low, run)
        out.append(need)
    return out


def main() -> int:
    specs = [("friend", s, (1300, lt)) for s in ("W", "Z") for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (_, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    jobs = [(s, lt, y) for s in ("W", "Z") for lt in (False, True) for y in YEARS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(months, jobs, chunksize=1))
    print("ONE Lucid account at $1,300 opened 1 Jan, on-time entry; net cash per month (payouts minus fees/resets and\n"
          "CrossTrade $49/mo); running total; 'pocket' = new money needed that month\n")
    for y in YEARS:
        print(f"Account opened {y}-01-01")
        print(f"  {'month':<9}{'Z':>9}{'Z run':>9}{'Z pocket':>10}{'W':>9}{'W run':>9}{'W pocket':>10}")
        z, w = R[("Z", False, y)], R[("W", False, y)]
        zp, wp = pocket(z), pocket(w)
        for i, mo in enumerate(z.index):
            print(f"  {mo:<9}{z[mo]:>9,.0f}{z.iloc[:i + 1].sum():>9,.0f}{zp[i]:>10,.0f}"
                  f"{w[mo]:>9,.0f}{w.iloc[:i + 1].sum():>9,.0f}{wp[i]:>10,.0f}")
        print(f"  {'total':<9}{z.sum():>9,.0f}{'':>9}{sum(zp):>10,.0f}{w.sum():>9,.0f}{'':>9}{sum(wp):>10,.0f}")
        print(f"  late entry totals: Z {R[('Z', True, y)].sum():,.0f}, W {R[('W', True, y)].sum():,.0f}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
