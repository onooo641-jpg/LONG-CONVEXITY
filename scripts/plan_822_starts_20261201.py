"""Start-month risk for the #822 account plans (information): for every monthly start 2016-01..2025-10, fresh accounts from
that month on; deepest cash dip, and net after 12 months. Anti-hedge across all accounts as in plan_822.

    uv run python -m scripts.plan_822_starts_20261201 | tee docs/jx_runs/plan_822_starts_20261201.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.own_portfolio_822_20261201 as M
from scripts.marketmix_20261120 import no_cross_hedge

OWN5 = ["silver_bullet", "turtle_soup", "ob_retest", "breaker_retest", "sfp_reversal"]


def main() -> int:
    tr = M.all_trades()
    f, _ = no_cross_hedge({n: tr[n] for n in [M.FRIEND] + OWN5})
    (tl, td), (ll, ld) = M.PRODUCTS["Topstep"], M.PRODUCTS["Lucid"]
    plans = {"A Topstep 1 x friend": lambda w: M.series(tr[M.FRIEND], tl, td, w),
             "B Topstep 1 x friend + Lucid 5 own": lambda w: M.series(f[M.FRIEND], tl, td, w) + sum(M.series(f[n], ll, ld, w) for n in OWN5),
             "D Topstep 5 x friend + Lucid 5 own": lambda w: 5 * M.series(f[M.FRIEND], tl, td, w) + sum(M.series(f[n], ll, ld, w) for n in OWN5)}
    starts = pd.date_range("2016-01-01", "2025-10-01", freq="MS")
    print("Start-month risk, #822 plans (fresh accounts from each month; 118 starts 2016-01..2025-10)\n")
    for name, fn in plans.items():
        dips, n12 = [], []
        for s in starts:
            key = f"S{s:%Y%m}"
            M.WIN[key] = (f"{s:%Y-%m-%d}", M.HI)
            x = fn(key)
            peak = x.cummax().clip(lower=0)
            dips.append(min(float((x - peak).min()), float(min(0.0, x.min()))))
            one = x[x.index < pd.Timestamp(s, tz="UTC") + pd.DateOffset(months=12)]
            n12.append(float(one.iloc[-1]) if len(one) else 0.0)
        d, n = np.array(dips), np.array(n12)
        print(f"  {name:<38} deepest dip: median ${np.median(d):>7,.0f} | 1 in 10 ${np.percentile(d, 10):>7,.0f} | worst ${d.min():>7,.0f}"
              f" || 12-month net: median ${np.median(n):>7,.0f} | share losing {np.mean(n < 0):.0%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
