"""CFDYEARS: why are some years weak? Descriptive per-year stats of the steady CFD settings on NQ (no selection)."""
import numpy as np
import pandas as pd

import scripts.cfdbest_20261217 as B

SETS = {"FundingPips OD575 f.125 k8": (("OD", 575), .125, 8), "Funded Squad OD590 f.125 k8": (("OD", 590), .125, 8),
        "Goat ORB615 f.15 k3": (("ORB", 615), .15, 3)}


def main():
    B.setup_rules()
    b = B.bars("NQ", "2015-01-01", "2026-10-29")
    c = B.mcache(b)
    # daily RTH shape: trend-ness = |close - open| / (high - low)
    rth = b[(b.minutes_from_midnight >= 570) & (b.minutes_from_midnight < 960)]
    g = rth.groupby("trading_date")
    day = pd.DataFrame({"o": g["open"].first(), "h": g["high"].max(), "l": g["low"].min(), "c": g["close"].last()})
    day["rng_pct"] = (day.h - day.l) / day.o * 100
    day["trend"] = (day.c - day.o).abs() / (day.h - day.l)
    day["yr"] = pd.to_datetime(day.index).year
    print("NQ RTH by year: median range %, mean trend-ness |close-open|/range, share of trend days (>0.6)")
    for y, d in day.groupby("yr"):
        if y < 2016:
            continue
        print(f"  {y}  range {d.rng_pct.median():.2f}%  trend {d.trend.mean():.2f}  trend-days {(d.trend > .6).mean():.0%}  n {len(d)}")
    for name, (fam, f, k) in SETS.items():
        w = B.walk(c["st"].get(fam, []), c["arrs"], c["M"], f, k)
        rows = [(pd.Timestamp(t["ent"]).year, t["pts"] / S) for t, S in w]
        df = pd.DataFrame(rows, columns=["yr", "R"])
        print(f"\n{name}: per year trades, win %, avg R, total R, best-5 trades share of total R, total R without best 5")
        for y, d in df.groupby("yr"):
            if y < 2016:
                continue
            tot = d.R.sum()
            b5 = d.R.nlargest(5).sum()
            print(f"  {y}  n {len(d):>3}  win {(d.R > 0).mean():.0%}  avgR {d.R.mean():+.3f}  totR {tot:+7.1f}  best5 {b5:6.1f}  rest {tot - b5:+7.1f}")


if __name__ == "__main__":
    main()
