"""#830 robustness (reported; verdict stands): late entries, full 2016-26 by year, start-month risk. Executable book.

    uv run python -m scripts.stacking_830_robust_20261201 | tee docs/jx_runs/stacking_830_robust_20261201.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stacking_830_20261201 as S  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for  # noqa: E402

RULES, DLL = M.PRODUCTS["Lucid"]


def port(acc, w):
    return sum(M.series(t, RULES, DLL, w) for t in acc.values())


def line(lab, s, w):
    net, py, cash = M.pstats(s, w)
    print(f"  {lab:<36} ${py:>7,.0f}/yr | cash on hand ${cash:>7,.0f}")


def main() -> int:
    bars = {"NQ": D.load("1m"), "ES": bars_for("ES")}
    base = S.accounts(P.book(bars))
    print("#830 robustness: 5 Lucid accounts x 2 session streams, 2021-01..2026-10 unless stated\n")
    line("registered", port(base, "JUDGED"), "JUDGED")
    for d in (1, 3):
        line(f"entries {d} min late", port(S.accounts(P.book(bars, d)), "JUDGED"), "JUDGED")
    M.WIN["FULL"] = ("2016-01-01", M.HI)
    s = port(base, "FULL")
    y = s.groupby(s.index.year).last().diff()
    y.iloc[0] = s.groupby(s.index.year).last().iloc[0]
    print("\nby year (2016-20 in-sample for the choice of L): " + ", ".join(f"{a} ${v:,.0f}" for a, v in y.items()))
    line("full 2016-26", s, "FULL")
    dips, n12 = [], []
    for st in pd.date_range("2016-01-01", "2025-10-01", freq="MS"):
        key = f"S{st:%Y%m}"
        M.WIN[key] = (f"{st:%Y-%m-%d}", M.HI)
        x = port(base, key)
        peak = x.cummax().clip(lower=0)
        dips.append(min(float((x - peak).min()), float(min(0.0, x.min()))))
        one = x[x.index < pd.Timestamp(st, tz="UTC") + pd.DateOffset(months=12)]
        n12.append(float(one.iloc[-1]) if len(one) else 0.0)
    d, n = np.array(dips), np.array(n12)
    print(f"\nstart-month risk: deepest dip median ${np.median(d):,.0f}, 1 in 10 ${np.percentile(d, 10):,.0f}, worst ${d.min():,.0f}; "
          f"12-month net median ${np.median(n):,.0f}, share losing {np.mean(n < 0):.0%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
