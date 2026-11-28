"""Batch D7 #710-#712: dip-buy ladder on the largest coins at full size, 2017-2026 (docs/PREREG_BATCH_D7_20261128.md).

    uv run python -m scripts.batch_d7_20261128 | tee docs/jx_runs/batch_d7_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_wk_20261128 as WK

T = WK.T
COINS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "ADAUSDT", "DOGEUSDT"]
RUNGS, RUNG_USD, POT, THRU = (0.93, 0.90, 0.85), 5000.0, 15000.0, 0.003
S1, S2 = (T("2017-08-01"), T("2022-01-01")), (T("2022-01-01"), T("2026-11-01"))


def load():
    sp = pd.read_parquet(WK.PUB / "batchd4_binance_spot_1d.parquet")
    sp["day"] = pd.to_datetime(sp["t"], unit="s", utc=True).dt.normalize()
    sp = sp[sp["sym"].isin(COINS) & (sp["day"] < T("2020-01-01"))].assign(era="spot")
    pp = pd.read_parquet(WK.PUB / "uncharted_389_binance_ohlc.parquet")
    pp["day"] = pd.to_datetime(pp["t"], unit="s", utc=True).dt.normalize()
    pp = pp[pp["sym"].isin(COINS) & (pp["day"] >= T("2020-01-01"))].assign(era="perp")
    d = pd.concat([sp, pp], ignore_index=True).drop_duplicates(["sym", "day"]).sort_values(["sym", "day"]).reset_index(drop=True)
    return d


def fills(d, hold, cost_mult=1.0):
    out = []
    for sym, g in d.groupby("sym"):
        g = g.reset_index(drop=True)
        for i in range(1, len(g)):
            prev, r = g.at[i - 1, "c"], g.iloc[i]
            j = i + hold
            if j >= len(g):
                continue
            exit_px = g.at[j, "c"]
            cost = cost_mult * ((0.001 + 0.001) if r["era"] == "spot" else (0.0002 + 0.0005))
            for k in RUNGS:
                lvl = prev * k
                if r["l"] <= lvl * (1 - THRU):
                    px = min(lvl, r["o"])
                    out.append({"sym": sym, "day": r["day"], "rung": k, "ret": exit_px / px - 1 - cost, "size": RUNG_USD})
    f = pd.DataFrame(out)
    if len(f):
        f["pnl"] = f["size"] * np.minimum(1.0, POT / f.groupby("day")["size"].transform("sum")) * f["ret"]
    return f


def report(num, label, f, f15):
    print(f"{num} {label}")
    if f.empty:
        print("   no fills\n")
        return
    for lab, (lo, hi) in (("Stage 1 2017-08..2021-12", S1), ("Stage 2 2022-01..2026-10", S2)):
        g = f[(f["day"] >= lo) & (f["day"] < hi)]
        if len(g) < 2:
            print(f"   {lab}: fills {len(g)}")
            continue
        r = g["ret"]
        yrs = (hi - lo).days / 365.25
        print(f"   {lab}: fills {len(g)} on {g['day'].nunique()} days | mean {r.mean():+.2%} (t {r.mean() / (r.std(ddof=1) / np.sqrt(len(r))):.2f}, "
              f"win {(r > 0).mean():.0%}) | ${g['pnl'].sum() / yrs:,.0f}/yr")
    b = f[(f["day"] >= S2[0]) & (f["day"] < S2[1])]
    b15 = f15[(f15["day"] >= S2[0]) & (f15["day"] < S2[1])]
    yrs_ok = True
    parts = []
    for y, g in f.groupby(f["day"].dt.year):
        if len(g) >= 5:
            yrs_ok &= g["ret"].mean() > 0
        parts.append(f"{y} n{len(g)} {g['ret'].mean():+.1%}")
    print("   by year: " + "; ".join(parts))
    mon = f.groupby(f["day"].dt.tz_localize(None).dt.to_period("M"))["pnl"].sum()
    print(f"   worst month ${mon.min():,.0f}; stress Stage 2 mean {b15['ret'].mean():+.2%}")
    r = b["ret"]
    usd = b["pnl"].sum() / ((S2[1] - S2[0]).days / 365.25)
    ok = (len(b) >= 10 and r.mean() >= 0.003 and r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) >= 2 and yrs_ok and mon.min() >= -3000
          and b15["ret"].mean() > 0 and usd >= 1000)
    print(f"   VERDICT {'DURABLE PASS' if ok else 'FAIL'} (Stage 2 ${usd:,.0f}/yr; target $10,000)\n")


def main():
    d = load()
    print(f"coins {d['sym'].nunique()}: {sorted(d['sym'].unique())}; {d['day'].min().date()}..{d['day'].max().date()}\n")
    for num, hold, lab in (("#710", 0, "exit same close"), ("#711", 1, "exit next close"), ("#712", 3, "exit close 3 days later")):
        report(num, f"majors dip ladder (-7/-10/-15%), {lab}", fills(d, hold), fills(d, hold, 1.5))


if __name__ == "__main__":
    main()
