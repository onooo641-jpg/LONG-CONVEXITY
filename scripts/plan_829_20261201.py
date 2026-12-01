"""Account plans after #829 (information, no pass/fail): Lucid 5 own session streams (#829 P5) + n Topstep accounts on the
friend's strategy (identical trades), anti-hedge across every account. 2021-26, holdout, and start-month risk.

    uv run python -m scripts.plan_829_20261201 | tee docs/jx_runs/plan_829_20261201.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402

LR, LD = M.PRODUCTS["Lucid"]
TR, TD = M.PRODUCTS["Topstep"]


def main() -> int:
    raw = P.book({"NQ": D.load("1m"), "ES": bars_for("ES")})
    allacc, sk = no_cross_hedge({**raw, "friend": M.all_trades()[M.FRIEND]})
    print("Plans after #829 (anti-hedge across all accounts; skipped " + ", ".join(f"{a} {n}" for a, n in sk.items()) + ")\n")
    own = lambda w: sum(M.series(allacc[a], LR, LD, w) for a in raw)  # noqa: E731
    fr = lambda w: M.series(allacc["friend"], TR, TD, w)  # noqa: E731
    plans = {"Lucid 5 own only": lambda w: own(w),
             "Lucid 5 own + Topstep 1 friend": lambda w: own(w) + fr(w),
             "Lucid 5 own + Topstep 3 friend": lambda w: own(w) + 3 * fr(w),
             "Lucid 5 own + Topstep 5 friend": lambda w: own(w) + 5 * fr(w)}
    for name, fn in plans.items():
        j, h = M.pstats(fn("JUDGED"), "JUDGED"), M.pstats(fn("HOLDOUT"), "HOLDOUT")
        dips, n12 = [], []
        for st in pd.date_range("2016-01-01", "2025-10-01", freq="MS"):
            key = f"S{st:%Y%m}"
            M.WIN[key] = (f"{st:%Y-%m-%d}", M.HI)
            x = fn(key)
            peak = x.cummax().clip(lower=0)
            dips.append(min(float((x - peak).min()), float(min(0.0, x.min()))))
            one = x[x.index < pd.Timestamp(st, tz="UTC") + pd.DateOffset(months=12)]
            n12.append(float(one.iloc[-1]) if len(one) else 0.0)
        d, n = np.array(dips), np.array(n12)
        print(f"  {name:<32} 2021-26 ${j[1]:>7,.0f}/yr (cash ${j[2]:>6,.0f}) | holdout ${h[1]:>7,.0f}/yr | start dip worst ${d.min():>7,.0f}, "
              f"1 in 10 ${np.percentile(d, 10):>7,.0f} | 12-month median ${np.median(n):>7,.0f}, losing {np.mean(n < 0):.0%}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
