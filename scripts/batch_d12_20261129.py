"""Batch D12 #776: durable test of #397 cascade-day reversal (docs/PREREG_BATCH_D12_20261129.md).

    uv run python -m scripts.batch_d12_20261129 | tee docs/jx_runs/batch_d12_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_wk_20261128 as WK

T = WK.T


def events(cd, lo, hi, fee, share=0.25, wick=0.15, hold=3):
    """Same logic as scripts/uncharted_wave3_20261125.cascade (registered rule), returning the event table."""
    cd = cd.sort_values(["coin", "day"]).copy()
    cd["prev"] = cd.groupby("coin")["c"].shift()
    cd["age"] = (cd["day"] - cd.groupby("coin")["day"].transform("min")).dt.days
    elig = cd[(cd["age"] >= 30) & cd["prev"].notna() & (cd["day"] >= lo) & (cd["day"] <= hi)].copy()
    elig["wicked"] = elig["l"] <= elig["prev"] * (1 - wick)
    C = cd.pivot(index="day", columns="coin", values="c")
    g = elig.groupby("day")["wicked"].mean()
    res, busy = [], None
    for d in sorted(g[g >= share].index):
        if busy is not None and d <= busy:
            continue
        ex = d + pd.Timedelta(days=hold)
        if ex not in C.index:
            continue
        coins = elig[(elig["day"] == d) & elig["wicked"]]["coin"].tolist()
        r = (C.loc[ex, coins] / C.loc[d, coins] - 1).dropna()
        res.append({"day": d, "n_coins": len(r), "share": float(g[d]), "ret": float(r.mean()) - 2 * fee})
        busy = ex
    return pd.DataFrame(res, columns=["day", "n_coins", "share", "ret"])


def summ(t):
    if t.empty:
        return "no events"
    tst = t["ret"].mean() / (t["ret"].std(ddof=1) / np.sqrt(len(t))) if len(t) > 1 else np.nan
    return f"events {len(t)}, mean {t['ret'].mean():+.2%}, median {t['ret'].median():+.2%}, t {tst:.2f}, positive {(t['ret'] > 0).mean():.0%}"


def main():
    sp = pd.read_parquet(WK.PUB / "batchd4_binance_spot_1d.parquet")
    sp = sp[sp["sym"].str.endswith("USDT")].rename(columns={"sym": "coin"})
    sp["day"] = pd.to_datetime(sp["t"], unit="s", utc=True).dt.normalize()
    sp = sp.drop_duplicates(["coin", "day"])
    a = events(sp, T("2018-01-01"), T("2019-12-31"), 0.001)
    print(f"#397 durable test\n(a) Binance spot USDT pairs 2018-2019 ({sp['coin'].nunique()} pairs): {summ(a)}")
    if len(a):
        print("    " + "; ".join(f"{r.day.date()} ({r.n_coins}, {r.share:.0%}) {r.ret:+.1%}" for r in a.itertuples()))
    pp = pd.read_parquet(WK.PUB / "uncharted_389_binance_ohlc.parquet").rename(columns={"sym": "coin"})
    pp["day"] = pd.to_datetime(pp["t"], unit="s", utc=True).dt.normalize()
    b = events(pp.drop_duplicates(["coin", "day"]), T("2020-01-01"), T("2026-10-31"), 0.00045)
    print(f"(b) Binance USD-M perps 2020-01..2026-10 (check vs Stage 2: 72 events, +3.73%, t 2.69): {summ(b)}")
    bad = []
    for y, g in b.groupby(b["day"].dt.year):
        print(f"    {y}: {summ(g)}")
        if len(g) >= 3 and g["ret"].mean() < -0.02:
            bad.append(y)
    ok_a = len(a) >= 5 and a["ret"].mean() >= 0.02 and (a["ret"] > 0).mean() >= 0.6
    if len(a) < 5:
        v = "NOT TESTABLE in 2018-19 (fewer than 5 events)" + ("; perps years OK" if not bad else f"; bad perps years {bad}")
    else:
        v = "DURABLE" if ok_a and not bad else f"NOT DURABLE ((a) {'ok' if ok_a else 'fails'}; years below -2%: {bad or 'none'})"
    print(f"VERDICT {v}")


if __name__ == "__main__":
    main()
