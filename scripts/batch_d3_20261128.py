"""Batch D3 #680-#681: #536 and #569 durability on Binance 2020-01..2023-05 (docs/PREREG_BATCH_D3_20261128.md).

    uv run python -m scripts.batch_d3_20261128 | tee docs/jx_runs/batch_d3_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_nf14_20261128 as B14
import scripts.batch_nf15_20261128 as B15
import scripts.batch_wk_20261128 as WK

T = WK.T
WIN, YEARS = D1.WIN, D1.YEARS


def durability(num, label, f, f15, reg, delayed=None):
    """f: DataFrame with day (tz-aware), ret, size."""
    f = f[(f["day"] >= WIN[0]) & (f["day"] <= WIN[1])].copy()
    print(f"{num} {label}")
    if f.empty:
        print("   no trades\n")
        return
    f = D1.pot(f)
    s = WK.summ(f, WIN)
    print(WK.fmt(f"pooled {WIN[0].date()}..{WIN[1].date()}", s))
    f15 = f15[(f15["day"] >= WIN[0]) & (f15["day"] <= WIN[1])]
    print(f"   costs x1.5 mean {f15['ret'].mean():+.2%}")
    yrs_ok = True
    for lab, a, b in YEARS:
        y = D1.stats(f[(f["day"] >= a) & (f["day"] <= b)])
        yrs_ok &= bool(y["n"] and y["m"] > 0)
        print(f"   {lab}: trades {y['n']}, mean {y['m']:+.2%} (t {y['t']:.2f})")
    rmap = pd.Series(reg.to_numpy(), index=pd.DatetimeIndex(reg.index).tz_localize(None) if getattr(reg.index, "tz", None) else pd.DatetimeIndex(reg.index))
    rg = f.assign(reg=f["day"].dt.tz_localize(None).dt.normalize().map(rmap).fillna("n/a"))
    flag = []
    for k, g in rg.groupby("reg"):
        st = D1.stats(g)
        if k != "n/a" and st["m"] <= 0:
            flag.append(k)
        print(f"   regime {k}: trades {st['n']}, mean {st['m']:+.2%} (t {st['t']:.2f})")
    dok = True
    if delayed is not None:
        dd = delayed[(delayed["day"] >= WIN[0]) & (delayed["day"] <= WIN[1])].dropna(subset=["d"])
        t = dd["d"].mean() / (dd["d"].std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 1 else np.nan
        dok = bool(len(dd) and dd["d"].mean() > 0)
        print(f"   one-hour-delayed entry: n {len(dd)}, mean {dd['d'].mean():+.2%} (t {t:.2f})")
    ok = s["m"] >= 0.003 and s["t"] >= 2 and s["ex"] > 0 and yrs_ok and not flag and dok
    print(f"   VERDICT {'DURABLE' if ok else 'NOT DURABLE'}" + (f" (regimes <= 0: {flag})" if flag else "") + "\n")


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    reg = D1.btc_regime(bn)
    d = bn.rename(columns={"usdvol": "v_usd"})[["coin", "day", "o", "h", "l", "c", "v_usd"]].copy()
    d = d[d["day"] <= WIN[1] + pd.Timedelta(days=2)].sort_values(["coin", "day"]).reset_index(drop=True)
    d["venue"] = "binance"
    B14.MK, B14.TK = D1.BN
    f = B14.wick(d, "new")
    f15 = B14.wick(d, "new", 1.5)
    durability("#680", "#536 new-listing wick bids (first 30 days, bid at prev close x 0.85)", f, f15, reg)

    p = WK.PUB / "batchd3_binance_1h.parquet"
    if not p.exists():
        print("#681 #569 hourly cascade reversal: hourly data not available yet\n")
        return
    raw = pd.read_parquet(p)
    raw = raw.assign(t=raw["t"].astype("int64"))
    g = B15.prep(raw)
    sig = (g["r"] <= -B15.K * g["sig"]) & (g["h"] > g["l"]) & (g["v_usd"] >= B15.MINVOL) & g["exit_c"].notna()
    e = g[sig].copy()
    cost = 2 * 0.0005
    e["ret"] = e["exit_c"] / e["c"] - 1 - cost
    e["size"] = np.minimum(B15.CAP, B15.SHARE * e["v_usd"])
    e = B15.one_per_market(e)
    e["day"] = e["ts"]
    e15 = e.assign(ret=e["ret"] - 0.5 * cost)
    idx = g.set_index(["coin", "ts"])
    dl = []
    for _, r in e.iterrows():
        k = (r["coin"], r["ts"] + pd.Timedelta(hours=1))
        if k in idx.index and idx.at[k, "v_usd"] > 0 and pd.notna(idx.at[k, "exit_c"]) and idx.at[k, "c"] > 0:
            dl.append(float(idx.at[k, "exit_c"]) / float(idx.at[k, "c"]) - 1 - cost)
        else:
            dl.append(np.nan)
    durability("#681", "#569 hourly cascade reversal (<= -5 sigma, buy close, sell +4h)", e[["day", "ret", "size"]],
               e15[["day", "ret", "size"]], reg, delayed=e.assign(d=dl)[["day", "d"]])


if __name__ == "__main__":
    main()
