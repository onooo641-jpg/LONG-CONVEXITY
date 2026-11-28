"""Batch R2 #722-#723: #529 wick-volume size cap; #536 under R1 stresses (docs/PREREG_BATCH_R2_20261128.md).

    uv run python -m scripts.batch_r2_20261128 | tee docs/jx_runs/batch_r2_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_nf14_20261128 as B14
import scripts.batch_r1_20261128 as R1
import scripts.batch_wk_20261128 as WK

T = WK.T
HL_COST = (0.00015, 0.00045)
HL_WIN = (T("2023-06-01"), T("2026-10-31"))


def usd_yr(f, win):
    f = D1.pot(f[(f["day"] >= win[0]) & (f["day"] <= win[1])].copy())
    return len(f), f["ret"].mean(), f["pnl"].sum() / (((win[1] - win[0]).days + 1) / 365.25)


def r722(bn):
    f = D1.combined(R1._fills(bn, "389", D1.BN, 0.005, 1.0), R1._fills(bn, "522", D1.BN, 0.005, 1.0))
    f = f[(f["day"] >= D1.WIN[0]) & (f["day"] <= D1.WIN[1])].copy()
    low = bn.set_index(["coin", "day"])["l"]
    f["low"] = [float(low.get((c, d), np.nan)) for c, d in zip(f["coin"], f["day"])]
    f["lvl"] = f["low"] / (1 - f["depth"])
    h = pd.read_parquet(WK.PUB / "batchd3_binance_1h.parquet")
    h["day"] = pd.to_datetime(h["t"], unit="ms", utc=True).dt.normalize()
    h = h[h["coin"].isin(set(f["coin"]))]
    m = h.merge(f[["coin", "day", "lvl"]], on=["coin", "day"], how="inner")
    m = m[m["l"] <= m["lvl"]]
    agg = m.groupby(["coin", "day"]).agg(wick_vol=("v_usd", "sum"), hours=("v_usd", "size")).reset_index()
    f = f.merge(agg, on=["coin", "day"], how="left")
    hd = set(zip(h["coin"], h["day"]))
    has = np.array([(c, d) in hd for c, d in zip(f["coin"], f["day"])])
    print("#722 #529 wick-volume size cap, Binance USD-M 2020-01..2023-05")
    print(f"   fills {len(f)}; with hourly data {has.sum()} (dropped {int((~has).sum())}); "
          f"no hourly bar below the bid (daily/hourly mismatch) {int((has & f['wick_vol'].isna()).sum())}")
    f = f[has].copy()
    f["wick_vol"] = f["wick_vol"].fillna(0.0)
    n0, m0, u0 = usd_yr(f, D1.WIN)
    real = f.assign(size=np.minimum(f["size"], 0.10 * f["wick_vol"]))
    n1, m1, u1 = usd_yr(real, D1.WIN)
    one = (f["hours"] == 1).mean()
    binds = (0.10 * f["wick_vol"] < f["size"]).mean()
    print(f"   registered size: fills {n0}, mean {m0:+.2%}, ${u0:,.0f}/yr")
    print(f"   realistic size (<= 10% of volume while at/below the bid): ${u1:,.0f}/yr ({u1 / u0:.0%} of registered)")
    print(f"   wick lasted one hour only: {one:.0%} of fills; median hours below bid {f['hours'].median():.0f}; "
          f"median wick volume ${f['wick_vol'].median():,.0f}; cap binds on {binds:.0%} of fills")
    for y in (2020, 2021, 2022, 2023):
        a, b = f[f["day"].dt.year == y], real[real["day"].dt.year == y]
        print(f"   {y}: registered ${float((a['size'] * a['ret']).sum()):,.0f} vs realistic ${float((b['size'] * b['ret']).sum()):,.0f} (before pot cap)")
    ok = u1 >= 0.5 * u0 and u1 >= 10_000
    print(f"   VERDICT {'ROBUST' if ok else 'NOT ROBUST'} (realistic >= 50% of registered and >= $10,000/yr)\n")


def r723(bn, hl):
    print("#723 #536 new-listing wick bids under 2% through + costs x3")
    ok = True
    for name, d, costs, win in (("Binance USD-M 2020-01..2023-05", bn, D1.BN, D1.WIN), ("HL 2023-06..2026-10", hl, HL_COST, HL_WIN)):
        nd = d.rename(columns={"usdvol": "v_usd"})[["coin", "day", "o", "h", "l", "c", "v_usd"]].copy()
        nd = nd.sort_values(["coin", "day"]).reset_index(drop=True)
        nd["venue"] = name
        B14.MK, B14.TK = costs
        B14.THROUGH = 0.005
        n0, m0, u0 = usd_yr(B14.wick(nd, "new"), win)
        B14.THROUGH = 0.02
        n1, m1, u1 = usd_yr(B14.wick(nd, "new", 3.0), win)
        B14.THROUGH = 0.005
        good = bool(m1 > 0 and u1 >= 0.5 * u0)
        ok &= good
        print(f"   {name}: base fills {n0}, mean {m0:+.2%}, ${u0:,.0f}/yr | stressed fills {n1}, mean {m1:+.2%}, ${u1:,.0f}/yr "
              f"({u1 / u0:.0%}) -> {'keeps' if good else 'fails'}")
    print(f"   VERDICT {'ROBUST' if ok else 'NOT ROBUST'}\n")


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    bn = bn[bn["day"] <= D1.WIN[1] + pd.Timedelta(days=2)]
    hl = WK.load_hl("uncharted_385_candles", "coin")
    r722(bn)
    r723(bn, hl)


if __name__ == "__main__":
    main()
