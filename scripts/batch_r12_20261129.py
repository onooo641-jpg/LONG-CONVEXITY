"""Batch R12 #773: venue order limits vs #529 on Hyperliquid, dYdX and Paradex (docs/PREREG_BATCH_R12_20261129.md).

    uv run python -m scripts.batch_r12_20261129 | tee docs/jx_runs/batch_r12_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_nf35_20261128 as N35
import scripts.batch_r1_20261128 as R1
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK

LO, HI = R9.LO, R9.HI
YRS = R9.yrs(LO, HI)
MIN_USD = 10.0


def orders(cd):
    """Planner order count per eligible coin-day, with priority = previous-day USD volume."""
    out = []
    for coin, g in cd.groupby("coin"):
        g = g.sort_values("day").reset_index(drop=True)
        if len(g) < 32:
            continue
        prev = g["c"].shift()
        x = (4 * g["c"].pct_change().rolling(30).std().shift()).clip(0.05, 0.30)
        ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & x.notna() & prev.notna()
        h = g[ok]
        out.append(pd.DataFrame({"coin": coin, "day": h["day"], "n": np.where(x[ok] <= 0.15, 1, 2),
                                 "prio": g["usdvol"].shift()[ok].fillna(0.0)}))
    o = pd.concat(out, ignore_index=True)
    return o[(o["day"] >= LO) & (o["day"] <= HI)]


def raw(d, costs, thr, cm):
    return D1.combined(R1._fills(d, "389", costs, thr, cm), R1._fills(d, "522", costs, thr, cm))


def capped(f, o, k):
    o = o.sort_values(["day", "prio"], ascending=[True, False]).copy()
    o["cum"] = o.groupby("day")["n"].cumsum()
    keep = set(map(tuple, o.loc[o["cum"] <= k, ["coin", "day"]].astype(str).to_numpy()))
    m = f[["coin", "day"]].astype(str).apply(tuple, axis=1).isin(keep)
    return f[m]


def book(f):
    f = f[(f["day"] >= LO) & (f["day"] <= HI) & (f["size"] >= MIN_USD)]
    return D1.pot(f.copy())


def usd(f):
    return f["pnl"].sum() / YRS if len(f) else 0.0


def main():
    hl = WK.load_hl("uncharted_385_candles", "coin")
    v = N35.venues()
    res = {}
    for name, d, costs in (("hyperliquid", hl, R9.HL_COST), ("dydx", v["dydx"], R9.VENUE_COST)):
        o = orders(d)
        per = o.groupby("day")["n"].sum()
        fb, fs = raw(d, costs, 0.005, 1.0), raw(d, costs, 0.02, 3.0)
        allf = fs[(fs["day"] >= LO) & (fs["day"] <= HI)]
        small = (allf["size"] < MIN_USD).mean() if len(allf) else 0.0
        b, s = book(fb), book(fs)
        print(f"{name}: orders per day median {per.median():.0f}, 95th pct {per.quantile(0.95):.0f}, max {per.max():.0f}; "
              f"harsh fills below ${MIN_USD:.0f}: {small:.1%}")
        print(f"   uncapped: base ${usd(b):,.0f}/yr, S5 ${usd(s):,.0f}/yr")
        r = {"per": per, "s5": usd(s), "o": o, "fs": fs, "s": s}
        for k in ((1000,) if name == "hyperliquid" else (100, 10)):
            c = book(capped(fs, o, k))
            print(f"   cap {k} orders/day: S5 ${usd(c):,.0f}/yr ({usd(c) / usd(s):.0%} of uncapped), days at cap {(per > k).mean():.1%}")
            r[k] = usd(c)
        res[name] = r
    # HL action budget (stress)
    h = res["hyperliquid"]
    act = h["per"].sort_index().cumsum()
    traded = (2 * h["s"]["size"] * np.minimum(1.0, WK.POT / h["s"].groupby("day")["size"].transform("sum"))).groupby(h["s"]["day"]).sum()
    traded = traded.reindex(act.index, fill_value=0.0).cumsum().shift(fill_value=0.0)
    allow = 10_000 + traded
    short = act > allow
    print(f"hyperliquid action budget: actions/yr {h['per'].sum() / YRS:,.0f}, traded/yr ${traded.iloc[-1] / YRS:,.0f}; "
          f"days over budget {int(short.sum())} (first {short[short].index.min().date() if short.any() else 'none'})")
    # Paradex
    p = R9.paradex_daily().rename(columns={"v_usd": "usdvol"})
    p["usdvol"] = p["usdvol"] * p["c"]
    po = orders(p)
    pp = po.groupby("day")["n"].sum()
    print(f"paradex (#636, 1 order/market/day): markets per day median {po.groupby('day').size().median():.0f}, max {po.groupby('day').size().max()}; "
          f"max orders per market per day 1 (limit 100); total per day max {po.groupby('day').size().max()} (limit 48,000/min)")
    hl_ok = (h["per"].max() <= 1000 or h[1000] >= 0.9 * h["s5"]) and short.sum() < 30
    d = res["dydx"]
    dy_ok = d[100] * 0.71 >= 10_000 and d[100] >= 0.75 * d["s5"]
    print(f"\nVERDICT hyperliquid {'PASS' if hl_ok else 'FAIL'}; dydx (cap 100) {'PASS' if dy_ok else 'FAIL'} "
          f"(real-fill scaled ${d[100] * 0.71:,.0f}/yr; cap 10 would give ${d[10] * 0.71:,.0f}/yr); paradex PASS (desk)")


if __name__ == "__main__":
    main()
