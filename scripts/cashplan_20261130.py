"""Combined cash plan: Topstep + LucidFlex + #529 $5K pilot, per monthly start (docs/PREREG_CASHPLAN_20261130.md).

    uv run python -m scripts.cashplan_20261130 | tee docs/jx_runs/cashplan_20261130.txt
"""
from __future__ import annotations

import sys

import contextlib
import dataclasses as dc
import io

import numpy as np
import pandas as pd

with contextlib.redirect_stdout(io.StringIO()):
    import scripts.audit_pre_live_20261126 as A
    from scripts.manual_my_20261123 import m
import scripts.batch_d1_20261128 as D1  # noqa: E402
import scripts.batch_r1_20261128 as R1  # noqa: E402
import scripts.batch_wk_20261128 as WK  # noqa: E402
from backtest.recycle import recycle  # noqa: E402

R = dc.replace


def prop_series(rules, dll, s0, grid):
    t = A.prep(A.T, dll)
    ch = t[pd.DatetimeIndex(t["entry_ts"]) >= s0].reset_index(drop=True)
    tl = pd.DataFrame(recycle(ch, rules, policy=A.pol(rules))["timeline"])
    s = pd.Series(tl["net"].to_numpy(), index=pd.to_datetime(tl["ts"]).dt.tz_convert("UTC").dt.normalize()).groupby(level=0).last()
    return s.reindex(grid).ffill().fillna(0.0)


def main():
    ts_rules, _, ts_dll = A.PRODUCTS["Topstep 50K Consistency path"]
    with contextlib.redirect_stdout(io.StringIO()):
        lf, _ = m("lucidflex50")
    lf_rules, lf_dll = R(lf, one_time_price=80.5, reset=80.0, monthly=0.0, realtime_mll=False), 1200.0
    WK.POT, WK.CAP_FILL = 5_000.0, 500.0
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    if "--rule522" in sys.argv:   # #522 alone (docs/PREREG_529_EXECUTOR_20261201.md v3b): no look-ahead merge
        f = R1._fills(bn, "522", D1.BN, 0.02, 3.0)
    else:
        f = D1.combined(R1._fills(bn, "389", D1.BN, 0.02, 3.0), R1._fills(bn, "522", D1.BN, 0.02, 3.0))
    f = D1.pot(f[(f["day"] >= WK.T("2020-01-01")) & (f["day"] <= WK.T("2026-10-28"))].copy())
    w529 = f.groupby("day")["pnl"].sum()
    rows = []
    s0 = pd.Timestamp("2020-01-01", tz="UTC")
    end = pd.Timestamp("2026-10-28", tz="UTC")
    while s0 <= pd.Timestamp("2025-10-01", tz="UTC"):
        grid = pd.date_range(s0, end, freq="D")
        a = prop_series(ts_rules, ts_dll, s0, grid)
        b = prop_series(lf_rules, lf_dll, s0, grid)
        c = w529.reindex(grid).fillna(0.0).cumsum()
        tot = a + b + c
        y1 = grid < s0 + pd.DateOffset(months=12)
        rows.append({"start": s0, "comb": min(0.0, tot.min()), "ts": min(0.0, a.min()), "lf": min(0.0, b.min()), "w": min(0.0, c.min()),
                     "y1": float(tot[y1].iloc[-1]), "y1_ts": float(a[y1].iloc[-1]), "y1_lf": float(b[y1].iloc[-1]), "y1_w": float(c[y1].iloc[-1])})
        s0 += pd.DateOffset(months=1)
    r = pd.DataFrame(rows)
    q = lambda s: f"median ${s.median():,.0f} | 1 in 4 ${s.quantile(.25):,.0f} | 1 in 10 ${s.quantile(.10):,.0f} | worst ${s.min():,.0f}"  # noqa: E731
    print(f"Combined cash plan, {len(r)} monthly starts {r['start'].min().date()}..{r['start'].max().date()} (data to 2026-10-28)")
    for k, lab in (("ts", "Topstep 50K Consistency"), ("lf", "LucidFlex 50K"), ("w", "#529 $5K pot (Binance, harsh)"), ("comb", "COMBINED")):
        print(f"   deepest cash loss, {lab:<30} {q(r[k])}")
    naive = r["ts"] + r["lf"] + r["w"]
    print(f"   sum of the parts' own deepest losses (naive):  1 in 10 ${naive.quantile(.10):,.0f} | worst ${naive.min():,.0f}")
    for k, lab in (("y1_ts", "Topstep"), ("y1_lf", "LucidFlex"), ("y1_w", "#529 $5K"), ("y1", "COMBINED")):
        print(f"   12-month net, {lab:<10} median ${r[k].median():,.0f}; losing {np.mean(r[k] < 0):.0%}; worst ${r[k].min():,.0f}")
    p10 = r["comb"].quantile(.10)
    print(f"\nCash to set aside (combined 1-in-10 deepest loss, rounded up to $500): ${int(np.ceil(-p10 / 500) * 500):,}; "
          f"worst case ${-r['comb'].min():,.0f}; plus the $5K #529 pot")


if __name__ == "__main__":
    main()
