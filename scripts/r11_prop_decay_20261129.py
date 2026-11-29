"""R11 #772: prop recycling by era and under strategy-edge decay (docs/PREREG_R11_PROP_DECAY_20261129.md).

    uv run python -m scripts.r11_prop_decay_20261129 | tee docs/jx_runs/r11_prop_decay_20261129.txt
"""
from __future__ import annotations

import contextlib
import dataclasses as dc
import io

import numpy as np
import pandas as pd

from backtest.recycle import Policy, recycle

with contextlib.redirect_stdout(io.StringIO()):
    from scripts.portfolio_my_20261123 import P, T

R = dc.replace
LD = P["LucidDaily 50K EOD (promo $85.40)"][0]
PRODUCTS = {"Topstep 50K Consistency path": P["Topstep 50K Consistency path"][0],
            "LucidDaily 50K ($85.40, intraday-funded)": R(LD, intraday_trail_funded=True)}
ERAS = [("2016-2019", "2016-01-01", "2019-12-31"), ("2020-2022", "2020-01-01", "2022-12-31"), ("2023-2026", "2023-01-01", "2026-10-31"),
        ("recent 2024-2026", "2024-01-01", "2026-10-31")]


def pol(r):
    return Policy.IMMEDIATE if r.mll_locks_at is None else Policy.LOCK_FIRST


def run(t, rules):
    out = recycle(t.reset_index(drop=True), rules, policy=pol(rules))
    return out["net"], out["payouts"]


def main():
    ent = pd.DatetimeIndex(T["entry_ts"])
    mg = float(T["gross_pnl"].mean())
    print(f"friend's NQ trades: {len(T)}, mean gross ${mg:.2f}/trade, mean net ${T['net_pnl'].mean():.2f}/trade\n")
    robust = {}
    for name, rules in PRODUCTS.items():
        print(name)
        ok = True
        full, pay = run(T, rules)
        print(f"   full 2016-01..2026-10: net ${full:,.0f} ({pay} payouts)")
        for lab, a, b in ERAS:
            m = (ent >= pd.Timestamp(a, tz=ent.tz)) & (ent <= pd.Timestamp(b, tz=ent.tz) + pd.Timedelta(days=1))
            sub = T[m]
            yrs = (pd.Timestamp(b) - pd.Timestamp(a)).days / 365.25
            n, p = run(sub, rules)
            ok &= n > 0
            print(f"   {lab:<17}: trades {len(sub):>4}, net ${n:>8,.0f} = ${n / yrs:>7,.0f}/yr ({p} payouts)")
        for d in (0.25, 0.50, 1.00):
            c = d * mg
            t = T.assign(gross_pnl=T["gross_pnl"] - c, net_pnl=T["net_pnl"] - c, mae_usd=T["mae_usd"] + c,
                         mfe_usd=np.maximum(T["mfe_usd"] - c, 0.0))
            n, p = run(t, rules)
            if d == 0.25:
                ok &= n > 0
            print(f"   edge decay {d:.0%} (-${c:.2f}/trade): net ${n:>8,.0f} ({p} payouts)")
        robust[name] = ok
        print(f"   VERDICT {'ROBUST' if ok else 'NOT ROBUST'} (positive every era + recent window + at 25% decay)\n")


if __name__ == "__main__":
    main()
