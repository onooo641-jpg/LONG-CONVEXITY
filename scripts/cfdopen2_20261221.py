"""CFDOPEN2 (docs/PREREG_CFDOPEN2_20261221.md): the US100 opening-drive rule on DAX, FTSE and Nikkei at their own opens.

stage1: needs data/cache/duka1m/<INS>_1m.parquet (Actions); writes data/public/cfdopen2_trades.csv and prints the
        kill-only table (-> docs/jx_runs/cfdopen2_stage1.txt).
stage2: local firm simulator on the surviving indices (-> docs/jx_runs/cfdopen2_stage2.txt).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

COST_FRAC = 0.000075
F, K = 0.125, 8
IDX = {  # name: (Dukascopy instrument, tz, open local minutes, flat local minutes = first minute NOT held)
    "DAX": ("DEUIDXEUR", "Europe/Berlin", 9 * 60, 14 * 60 + 25),
    "FTSE": ("GBRIDXGBP", "Europe/London", 8 * 60, 13 * 60 + 25),
    "NIKKEI": ("JPNIDXJPY", "Asia/Tokyo", 9 * 60, 14 * 60 + 55),
}
TRADES = Path(os.environ.get("CFDOPEN2_TRADES", "data/public/cfdopen2_trades.csv"))


def pseudo_bars(df, tz, open_m, flat_m):
    """Local-time bars mapped so the cash open is 09:30 (570) for the US100 setup code; bars from the flat minute on are
    dropped, so the setup code's last bar is the bar before the flat minute."""
    loc = df.ts.dt.tz_convert(tz)
    m = loc.dt.hour * 60 + loc.dt.minute
    keep = (loc.dt.dayofweek < 5) & (m >= open_m - 60) & (m < flat_m)
    b = df[keep].copy()
    b["minutes_from_midnight"] = (m[keep] - open_m + 570).astype(int)
    b["trading_date"] = loc[keep].dt.date
    return b.reset_index(drop=True)


def stage1():
    import scripts.cfdbest_20261217 as B
    import scripts.cfdscale_20261217 as SC
    rows = []
    for name, (ins, tz, om, fm) in IDX.items():
        df = pd.read_parquet(f"{os.environ.get('CFDOPEN2_CACHE', 'data/cache/duka1m')}/{ins}_1m.parquet")
        b = pseudo_bars(df, tz, om, fm)
        st, arrs, M = B.family_setups(b)
        spread = b.spread.to_numpy(float)
        tsn = arrs[3]
        for s in st[("OD", 575)]:
            m = M.get(pd.Timestamp(s["day"]), np.nan)
            if not np.isfinite(m) or m <= 0:
                continue
            S = F * m
            t = B.R.one_trade(s, arrs, s["drive"], S, K)
            jx = int(np.searchsorted(tsn, np.datetime64(t["ex"])))
            cost = max(COST_FRAC * t["px"], spread[s["e"]], spread[min(jx, len(spread) - 1)])
            rows.append(dict(index=name, day=pd.Timestamp(s["day"]).date(), ent=t["ent"], ex=t["ex"], d=s["drive"],
                             px=t["px"], S=S, pts=t["pts"], mae=t["mae"], mfe=t["mfe"], cost=cost))
        print(f"  {name}: {len(df):,} minutes {df.ts.min():%Y-%m-%d}..{df.ts.max():%Y-%m-%d}; median price by year "
              + ", ".join(f"{y}:{v:,.0f}" for y, v in df.groupby(df.ts.dt.year).close.median().items()), flush=True)
    t = pd.DataFrame(rows)
    TRADES.parent.mkdir(parents=True, exist_ok=True)
    t.to_csv(TRADES, index=False, float_format="%.6g")
    print("\nCFDOPEN2 Stage 1 (kill-only): opening-drive rule, f 0.125, k 8, stop S, flat before the US open.")
    print("KILL if 2016-23 mean R at cost x2 < +0.03 or t < 1.0. 2024-26 shown only.\n")
    t["yr"] = pd.to_datetime(t.day).dt.year
    for name, g in t.groupby("index", sort=False):
        out = []
        for cm in (1, 2):
            g = g.assign(**{f"R{cm}": (g.pts - cm * g.cost) / g.S})
        ins = g[(g.yr >= 2016) & (g.yr <= 2023)]
        oos = g[g.yr >= 2024]
        mu, sd, n = ins.R2.mean(), ins.R2.std(), len(ins)
        tt = mu / (sd / np.sqrt(n)) if n > 1 and sd > 0 else np.nan
        print(f"  {name:7s} 2016-23 n {n:4d}  mean R cost x1 {ins.R1.mean():+.3f}  cost x2 {mu:+.3f} (t {tt:.2f})"
              f"  win {np.mean(ins.R2 > 0):.0%}  target hits {np.mean(ins.pts >= K * ins.S * 0.999):.1%}"
              f"  median cost/S {np.median(ins.cost / ins.S):.3f}   | 2024-26 n {len(oos)} mean R x2 {oos.R2.mean():+.3f}")
        out.append("  per year (cost x2): " + "  ".join(f"{y}:{v:+.2f}" for y, v in g.groupby("yr").R2.mean().items()))
        print("\n".join(out))
        print(f"  -> {name}: {'KILLED' if (mu < 0.03 or not tt >= 1.0) else 'SURVIVES to Stage 2'}", flush=True)


if __name__ == "__main__":
    {"stage1": stage1}[sys.argv[1]]()
