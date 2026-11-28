"""Batch D6 #705: #529 risk profile on Binance spot 2018-19 and perps 2020-23 (docs/PREREG_BATCH_D6_20261128.md).

    uv run python -m scripts.batch_d6_20261128 | tee docs/jx_runs/batch_d6_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_d4_20261128 as D4
import scripts.batch_wk_20261128 as WK


def profile(label, f):
    f = D1.pot(f).copy()
    f["m"] = f["day"].dt.tz_localize(None).dt.to_period("M")
    mon = f.groupby("m")["pnl"].sum()
    full = pd.period_range(mon.index.min(), mon.index.max(), freq="M")
    mon = mon.reindex(full, fill_value=0.0)
    cum = mon.cumsum()
    dd = (cum - cum.cummax()).min()
    losing = (mon < 0).astype(int)
    run = losing.groupby((losing != losing.shift()).cumsum()).cumsum().max()
    day = f.groupby("day")["pnl"].sum()
    notional = f.groupby("day")["size"].sum().clip(upper=WK.POT)
    print(f"{label}: months {len(mon)}, fills {len(f)}")
    print(f"   monthly P&L mean ${mon.mean():,.0f}, median ${mon.median():,.0f}, worst ${mon.min():,.0f} ({mon.idxmin()}), best ${mon.max():,.0f}")
    print(f"   losing months {(mon < 0).mean():.0%}; longest losing run {int(run)} months; max drawdown ${dd:,.0f}; worst day ${day.min():,.0f}")
    print(f"   largest one-day fill notional ${notional.max():,.0f} (capital: spot 1x ${notional.max():,.0f}; perps at 3x ${notional.max() / 3:,.0f})")
    return mon, dd


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    bn = bn[bn["day"] <= D1.WIN[1] + pd.Timedelta(days=2)]
    perps = D1.combined(D1.fills389(bn, D1.BN), D1.fills_k(bn, 4, D1.BN, 1))
    perps = perps[(perps["day"] >= D1.WIN[0]) & (perps["day"] <= D1.WIN[1])]
    sd, _ = D4.load()
    spot = D1.combined(D1.fills389(sd, D4.SPOT), D1.fills_k(sd, 4, D4.SPOT, 1))
    spot = spot[(spot["day"] >= D4.WIN[0]) & (spot["day"] <= D4.WIN[1])]
    m1, d1 = profile("Binance spot 2018-01..2019-12", spot)
    m2, d2 = profile("Binance perps 2020-01..2023-05", perps)
    allm = pd.concat([m1, m2])
    cum = allm.cumsum()
    dd = (cum - cum.cummax()).min()
    worst = allm.min()
    lose = (allm < 0).mean()
    print(f"\ncombined 2018-01..2023-05: months {len(allm)}, mean ${allm.mean():,.0f}/month, worst month ${worst:,.0f}, "
          f"losing months {lose:.0%}, max drawdown ${dd:,.0f}")
    ok = worst >= -3000 and dd >= -6000 and lose <= 0.35 and allm.mean() >= 500
    print(f"VERDICT {'TOLERABLE for a $15K account' if ok else 'NOT TOLERABLE as registered'}")


if __name__ == "__main__":
    main()
