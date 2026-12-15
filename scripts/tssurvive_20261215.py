# ruff: noqa: I001  (zideas imports P879 first: it sets the #877/AUDITW model flags)
"""TSSTATS addendum A: cash needed to survive, Z $900 at Topstep 50K, one account (docs/PREREG_TSSTATS_20261215.md).

    uv run python -m scripts.tssurvive_20261215 | tee docs/jx_runs/tssurvive_20261215.txt
"""
from __future__ import annotations

import math
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.zideas_20261215 as ZI
import scripts.compare_892_20261208 as C892
from backtest.recycle import Policy, recycle

RULES = C892.TS_RULES
API_MO = 14.50
MPA = 0.6  # months per attempt, TSSTATS 2024-26 (1 min late)
END = pd.Timestamp("2026-10-29", tz="UTC")
_T: dict = {}


def one(s0):
    t = _T["t"]
    t = t[t["entry_ts"] >= s0].sort_values("exit_ts").reset_index(drop=True)
    r = recycle(t, RULES, policy=Policy.LOCK_FIRST)
    tl = pd.DataFrame(r["timeline"])
    months = (pd.DatetimeIndex(tl["ts"]).tz_convert("UTC") - s0).days / 30.44 + 1
    net = tl["net"].to_numpy() - API_MO * np.ceil(months)
    end_net = r["net"] - API_MO * math.ceil((END - s0).days / 30.44)
    return s0, {"hole": min(0.0, float(net.min())), "yr": end_net / ((END - s0).days / 365.25)}


def main() -> int:
    _T["t"] = ZI.C875._book(ZI.C875._bars(), {}, 900.0, True)
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz="UTC"))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(one, starts, chunksize=4))
    print("TSSURVIVE: Z $900, Topstep 50K Consistency, ONE account, 1 min late; fees $49/mo + $149 activation + API $14.50/mo\n")
    print("A. By pass rate (arithmetic): cash for a given chance of at least one pass")
    print(f"{'pass rate':>10}" + "".join(f"{f'{c:.0%} chance':>16}" for c in (0.5, 0.75, 0.9, 0.99)))
    for p in (0.25, 0.5, 0.75, 1.0):
        row = []
        for c in (0.5, 0.75, 0.9, 0.99):
            k = 1 if p >= 1 else max(1, math.ceil(math.log(1 - c) / math.log(1 - p)))
            row.append(f"${k * MPA * (49 + API_MO) + 149:,.0f} ({k})")
        print(f"{p:>10.0%}" + "".join(f"{x:>16}" for x in row))
    print("  (k) = attempts needed; 0.6 months per attempt measured 2024-26\n")
    print("B. Real data: one account started each month; cash that covers the deepest hole")
    for lab, ss in (("all starts 2016-01..2025-10", starts), ("2024-25 starts", [s for s in starts if s.year >= 2024])):
        h = -np.array([R[s]["hole"] for s in ss])
        y = np.array([R[s]["yr"] for s in ss])
        print(f"  {lab} ({len(ss)}): cash for 50% of starts ${np.quantile(h, 0.5):,.0f}, 75% ${np.quantile(h, 0.75):,.0f}, "
              f"90% ${np.quantile(h, 0.9):,.0f}, 100% ${h.max():,.0f}; median net/yr ${np.median(y):+,.0f}; "
              f"starts ending positive {np.mean(y > 0):.0%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
