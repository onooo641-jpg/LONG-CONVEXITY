"""D7 addendum 1: majors dip ladder on a point-in-time universe (top 7 by trailing-30-day Binance volume each month).

    uv run python -m scripts.batch_d7_pit_20261128 | tee docs/jx_runs/batch_d7_pit_20261128.txt
"""
from __future__ import annotations

import pandas as pd

import scripts.batch_d7_20261128 as D7
import scripts.batch_wk_20261128 as WK

T = WK.T
STABLES = {"USDCUSDT", "BUSDUSDT", "TUSDUSDT", "PAXUSDT", "USDPUSDT", "FDUSDUSDT", "DAIUSDT", "USTUSDT", "EURUSDT", "USDSUSDT", "USDSBUSDT"}


def load_all():
    sp = pd.read_parquet(WK.PUB / "batchd4_binance_spot_1d.parquet")
    sp["day"] = pd.to_datetime(sp["t"], unit="s", utc=True).dt.normalize()
    sp = sp[sp["sym"].str.endswith("USDT") & (sp["day"] < T("2020-01-01"))].assign(era="spot")
    pp = pd.read_parquet(WK.PUB / "uncharted_389_binance_ohlc.parquet")
    pp["day"] = pd.to_datetime(pp["t"], unit="s", utc=True).dt.normalize()
    pp = pp[pp["day"] >= T("2020-01-01")].assign(era="perp")
    d = pd.concat([sp, pp], ignore_index=True)
    d = d[~d["sym"].isin(STABLES)].drop_duplicates(["sym", "day"]).sort_values(["sym", "day"]).reset_index(drop=True)
    return d


def main():
    d = load_all()
    v = d.pivot(index="day", columns="sym", values="qvol").fillna(0.0).rolling(30, min_periods=20).sum()
    members = {}
    for m in pd.date_range("2017-09-01", "2026-10-01", freq="MS", tz="UTC"):
        prev = v.loc[:m - pd.Timedelta(days=1)]
        if prev.empty:
            continue
        top = prev.iloc[-1].nlargest(7)
        members[m] = set(top[top > 0].index)
    d["m"] = d["day"].dt.to_period("M").dt.to_timestamp().dt.tz_localize("UTC")
    keep = [s in members.get(m, set()) for s, m in zip(d["sym"], d["m"])]
    # keep each member's full history for the previous-close lookups, but only allow fills inside membership months
    d["member"] = keep
    ever = sorted({s for ss in members.values() for s in ss})
    print(f"point-in-time members over time: {len(ever)} coins, e.g. {ever[:20]}")
    lunas = [m.strftime('%Y-%m') for m, ss in members.items() if any(x.startswith(('LUNA', 'FTT')) for x in ss)]
    print(f"months with LUNA/FTT in the top 7: {lunas}\n")
    dd = d[d["sym"].isin(ever)].copy()
    for num, hold, lab in (("#710-PIT", 0, "exit same close"), ("#711-PIT", 1, "exit next close"), ("#712-PIT", 3, "exit close 3 days later")):
        f, f15 = D7.fills(dd, hold), D7.fills(dd, hold, 1.5)
        mem = dd.set_index(["sym", "day"])["member"]
        f = f[[bool(mem.get((s, dy), False)) for s, dy in zip(f["sym"], f["day"])]] if len(f) else f
        f15 = f15[[bool(mem.get((s, dy), False)) for s, dy in zip(f15["sym"], f15["day"])]] if len(f15) else f15
        if len(f):
            import numpy as np
            f["pnl"] = f["size"] * np.minimum(1.0, D7.POT / f.groupby("day")["size"].transform("sum")) * f["ret"]
        D7.report(num, f"point-in-time top-7 dip ladder, {lab}", f, f15)


if __name__ == "__main__":
    main()
