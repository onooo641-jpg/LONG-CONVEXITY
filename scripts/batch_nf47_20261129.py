"""Batch NF47 #775: #529 wick bids on DEX-only spot tokens (docs/PREREG_BATCH_NF47_20261129.md).

    uv run python -m scripts.batch_nf47_20261129 | tee docs/jx_runs/batch_nf47_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_r1_20261128 as R1
import scripts.batch_wk_20261128 as WK

T = WK.T
SPLIT, END = T("2026-01-01"), T("2026-11-25")
EXCL = {"USDC", "USDT", "DAI", "USDE", "ETH", "WETH", "BTC", "WBTC", "CBBTC", "SOL", "WSOL", "BNB", "WBNB", "HYPE", "WHYPE", "USD1", "USDS",
        "FDUSD", "PYUSD", "USDC.E", "USDT0", "USDBC", "EURC", "SUSDE", "WEETH", "STETH", "WSTETH", "JITOSOL", "MSOL", "BSOL", "JUPSOL"}
COST_SIDE, EXIT_SLIP = 0.005, 0.005


def data():
    o = pd.read_parquet(WK.PUB / "batchnf47_ohlcv.parquet")
    hl = set(pd.read_parquet(WK.PUB / "uncharted_385_candles.parquet", columns=["coin"])["coin"].astype(str).str.upper())
    hl |= {c[1:] for c in hl if c.startswith("K")}
    sym = o["sym"].fillna("").astype(str).str.upper()
    keep = ~sym.isin(EXCL) & ~sym.isin(hl) & (o["c"] > 0) & (o["l"] > 0)
    d = o[keep].copy()
    d["coin"] = d["net"] + ":" + d["pool"]
    d["day"] = pd.to_datetime(d["t"], unit="s", utc=True).dt.normalize()
    d["usdvol"] = d["v_usd"]
    return d.drop_duplicates(["coin", "day"]).sort_values(["coin", "day"]).reset_index(drop=True), sym[~keep].nunique()


def stats(f, lo, hi):
    g = f[(f["day"] >= lo) & (f["day"] < hi)]
    if g.empty:
        return dict(n=0)
    g = D1.pot(g.copy())
    r = g["ret"]
    yrs = max((hi - lo).days, 1) / 365.25
    daily = g.groupby("day")["pnl"].sum().sort_values()
    return dict(n=len(g), m=r.mean(), t=r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan,
                usd=g["pnl"].sum() / yrs, ex1=daily.iloc[:-1].sum() / yrs, win=(r > 0).mean())


def main():
    d, n_excl = data()
    costs = (COST_SIDE, COST_SIDE + EXIT_SLIP)
    f = D1.combined(R1._fills(d, "389", costs, 0.02, 3.0), R1._fills(d, "522", costs, 0.02, 3.0))
    lo = d["day"].min()
    print(f"NF47 #775: {d['coin'].nunique()} DEX-only pools ({d.groupby('coin')['net'].first().value_counts().to_dict()}), "
          f"{lo.date()}..{d['day'].max().date()}; excluded symbols {n_excl}")
    a, b = stats(f, lo, SPLIT), stats(f, SPLIT, END + pd.Timedelta(days=1))
    fm = lambda s: (f"fills {s['n']}, mean {s['m']:+.2%} (t {s['t']:.2f}, win {s['win']:.0%}), ${s['usd']:,.0f}/yr, without best day ${s['ex1']:,.0f}/yr"
                    if s.get("n") else "no fills")
    print(f"   Stage 1 (before 2026, harsh): {fm(a)}")
    print(f"   Stage 2 (2026, harsh):        {fm(b)}")
    if a.get("n", 0) >= 30 and a["m"] <= 0:
        v = "KILL (Stage 1)"
    else:
        ok = b.get("n", 0) >= 30 and b["m"] >= 0.003 and b["t"] >= 2 and b["usd"] >= 3000 and b["ex1"] > 0
        v = "PASS (forward log only: survivorship)" if ok else "FAIL"
    print(f"   VERDICT {v}")


if __name__ == "__main__":
    main()
