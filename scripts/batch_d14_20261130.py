"""Batch D14 #798: NF51's favourite-longshot rule on Kalshi (docs/PREREG_BATCH_D14_20261130.md).

    uv run python -m scripts.batch_d14_20261130 | tee docs/jx_runs/batch_d14_20261130.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_nf51_20261130 as N51
import scripts.batch_wk_20261128 as WK

DAY = 86_400


def trades(mk, cd, days, thr, hs):
    by = {k: g.sort_values("t") for k, g in cd.groupby("ticker")}
    out = []
    for m in mk.itertuples(index=False):
        g = by.get(m.ticker)
        if g is None or len(g) < 3:
            continue
        last = g["t"].iloc[-1]
        pre = g[g["t"] <= last - days * DAY]
        if pre.empty:
            continue
        p = float(pre["p"].iloc[-1])
        if p >= thr:
            price, win = p, int(m.result == "yes")
        elif 1 - p >= thr:
            price, win = 1 - p, int(m.result == "no")
        else:
            continue
        fee = 0.07 * price * (1 - price)
        cost = min(price + fee + hs, 0.999)
        out.append({"end": pd.Timestamp(int(last), unit="s", tz="UTC"), "category": N51.category(m.category, m.title), "ret": (win - cost) / cost})
    return pd.DataFrame(out, columns=["end", "category", "ret"])


def main():
    mk = pd.read_parquet(WK.PUB / "d14_kalshi_markets.parquet")
    cd = pd.read_parquet(WK.PUB / "d14_kalshi_candles.parquet")
    n_ok = cd["ticker"].nunique()
    print(f"D14 Kalshi: settled markets (volume >= 10,000) {len(mk)}; with daily candles {n_ok}")
    if n_ok < 300:
        print("VERDICT NOT TESTABLE (fewer than 300 markets with candles)")
        return
    for k, (lab, days, thr) in N51.IDEAS.items():
        t = trades(mk, cd, days, thr, 0.02)
        r = t["ret"]
        n = len(r)
        tt = r.mean() / (r.std(ddof=1) / np.sqrt(n)) if n > 1 else np.nan
        cats = t.groupby("category")["ret"].agg(["size", "mean"])
        big = cats[cats["size"] >= 30]
        cat_ok = bool((big["mean"] > 0).all()) if len(big) else True
        ok = n >= 100 and r.mean() >= 0.005 and tt >= 2.5 and cat_ok
        print(f"#{k} on Kalshi ({lab}, harsh): n {n}, mean {r.mean():+.2%} (t {tt:.2f}); categories "
              + "; ".join(f"{c} n {int(x['size'])} {x['mean']:+.2%}" for c, x in big.iterrows()))
        print(f"   VERDICT {'DURABLE' if ok else 'NOT DURABLE'}")


if __name__ == "__main__":
    main()
