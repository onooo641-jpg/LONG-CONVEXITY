"""FIRSTMONTH: does the first month predict the rest? (docs/PREREG_FIRSTMONTH_20261210.md)

    uv run python -m scripts.firstmonth_20261210
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.rollstart2_20261209 as R2

FF, M = R2.FF, R2.M
CELLS = ["Lucid Z $1,300", "Lucid W $1,300"]


def one(args):
    name, start, late = args
    strat, risk, firm = R2.CELLS[name]
    key = f"R{start:%Y%m}"
    M.WIN[key] = (f"{start:%Y-%m-%d}", M.HI)
    t = FF.accounts(strat, risk, late)[0]
    raw = R2.curve(firm, t, key).ffill().fillna(0.0)
    raw.index = pd.to_datetime(raw.index)
    days = pd.date_range(start, M.HI, freq="D")
    raw = raw.reindex(raw.index.union(days)).ffill().fillna(0.0).reindex(days)
    d = np.arange(len(days), dtype=float)
    s = raw - 49.0 * 12 / 365.25 * d
    at = lambda k: float(s.iloc[min(k, len(s) - 1)])
    rup = raw.iloc[:31].diff().fillna(0.0)
    paid = bool((rup > 0.5).any())
    resets = int((rup < -0.5).sum()) - 1  # first drop is the eval purchase
    return args, (at(30), at(395) - at(30), at(len(s) - 1) - at(30), paid, max(resets, 0))


def main() -> int:
    specs = [("friend", s, (r, lt)) for s, r in {R2.CELLS[n][:2] for n in CELLS} for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (kind, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    jobs = [(n, s, lt) for n in CELLS for s in R2.STARTS for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(one, jobs, chunksize=1))
    print("FIRSTMONTH: Lucid one account, 58 starts 2021-01..2025-10, to 2026-10; fees, resets, CrossTrade $49/mo\n")
    for n in CELLS:
        for late in (False, True):
            df = pd.DataFrame([R[(n, s, late)] for s in R2.STARTS], index=R2.STARTS,
                              columns=["m1", "next12", "to_end", "paid", "resets"])
            if late:
                print(f"  [late check] Spearman m1 vs next12 {df.m1.corr(df.next12, method='spearman'):+.2f}, "
                      f"vs to_end {df.m1.corr(df.to_end, method='spearman'):+.2f}\n")
                continue
            print(f"{n} (on-time)")
            print(f"  month-1 cash: median ${df.m1.median():,.0f}, best ${df.m1.max():,.0f}, worst ${df.m1.min():,.0f}")
            print(f"  Spearman m1 vs next12 {df.m1.corr(df.next12, method='spearman'):+.2f}, "
                  f"vs to_end {df.m1.corr(df.to_end, method='spearman'):+.2f}")
            grp = np.where(df.paid, "payout in month 1", np.where(df.resets > 0, ">=1 reset in month 1", "no payout, no reset"))
            for g in ("payout in month 1", "no payout, no reset", ">=1 reset in month 1"):
                x = df.next12[grp == g]
                if len(x):
                    print(f"  {g:<24} n={len(x):>2}  next 12 mo mean ${x.mean():>7,.0f}  median ${x.median():>7,.0f}  "
                          f">0 {100 * (x > 0).mean():>3.0f}%")
            stop = df.m1 < -200
            a, b = df.next12[stop], df.next12[~stop]
            print(f"  stop rule (m1 < -$200): stopped n={len(a)} later mean ${a.mean() if len(a) else float('nan'):,.0f}; "
                  f"continued n={len(b)} later mean ${b.mean():,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
