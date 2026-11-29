"""Batch NF47 #775: #529 wick bids on DEX-only spot tokens (docs/PREREG_BATCH_NF47_20261129.md, addendum 1).

    uv run python -m scripts.batch_nf47_20261129 | tee docs/jx_runs/batch_nf47_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_wk_20261128 as WK

T = WK.T
SPLIT, END = T("2026-01-01"), T("2026-11-25")
EXCL = {"USDC", "USDT", "DAI", "USDE", "ETH", "WETH", "BTC", "WBTC", "CBBTC", "SOL", "WSOL", "BNB", "WBNB", "HYPE", "WHYPE", "USD1", "USDS",
        "FDUSD", "PYUSD", "USDC.E", "USDT0", "USDBC", "EURC", "SUSDE", "WEETH", "STETH", "WSTETH", "JITOSOL", "MSOL", "BSOL", "JUPSOL"}
COST_SIDE, EXIT_SLIP = 0.005, 0.005
THROUGH, CMULT = 0.02, 3.0
VOL_FLOOR, VOL_MULT, MIN_BARS = 50_000.0, 100.0, 60
DAY = pd.Timedelta(days=1)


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
    d = d.drop_duplicates(["coin", "day"]).sort_values(["coin", "day"]).reset_index(drop=True)
    n = d.groupby("coin")["day"].transform("size")
    return d[n >= MIN_BARS].reset_index(drop=True), int(sym[~keep].nunique())


def fills(cd, kind, costs):
    """#389 / #522 fills with addendum-1 rules: contiguous previous day (and 31 contiguous bars for #522), next-day exit bar for #522,
    fill-day USD volume >= max($50K, 100 x size)."""
    mk, tk = costs
    out = []
    for coin, g in cd.groupby("coin"):
        g = g.sort_values("day").reset_index(drop=True)
        if len(g) < 32:
            continue
        contig = g["day"].diff().eq(DAY)
        prev = g["c"].shift()
        if kind == "389":
            lvl, hold = prev * 0.85, 0
            ok = contig & prev.notna() & (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30))
        else:
            x = (4 * g["c"].pct_change().rolling(30).std().shift()).clip(0.05, 0.30)
            lvl, hold = prev * (1 - x), 1
            run31 = contig.astype(int).rolling(31).sum().eq(31)  # this day and the 30 before each follow the previous calendar day
            ok = run31 & x.notna() & prev.notna()
        size = np.minimum(WK.CAP_FILL, WK.VOL_SHARE * g["usdvol"])
        deep = g["usdvol"] >= np.maximum(VOL_FLOOR, VOL_MULT * size)
        hit = ok & deep & (g["l"] <= lvl * (1 - THROUGH))
        for i in np.flatnonzero(hit.to_numpy()):
            j = i + hold
            if j >= len(g) or (hold and g["day"].iloc[j] - g["day"].iloc[i] != DAY):
                continue
            r = g.iloc[i]
            px = min(float(lvl.iloc[i]), float(r["o"]))
            if px > 0:
                out.append({"coin": coin, "net": r["net"], "day": r["day"], "ret": float(g["c"].iloc[j]) / px - 1 - CMULT * (mk + tk),
                            "size": float(size.iloc[i])})
    return pd.DataFrame(out, columns=["coin", "net", "day", "ret", "size"])


def stats(f, lo, hi):
    g = f[(f["day"] >= lo) & (f["day"] < hi)]
    if g.empty:
        return {"n": 0}
    g = D1.pot(g.copy())
    r = g["ret"]
    yrs = max((hi - lo).days, 1) / 365.25
    daily = g.groupby("day")["pnl"].sum().sort_values()
    top10 = g["pnl"].nlargest(10).sum() / g["pnl"].sum() if g["pnl"].sum() > 0 else np.nan
    return {"n": len(g), "m": r.mean(), "t": r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan,
            "usd": g["pnl"].sum() / yrs, "ex1": daily.iloc[:-1].sum() / yrs, "win": (r > 0).mean(), "top10": top10, "g": g}


def main():
    d, n_excl = data()
    costs = (COST_SIDE, COST_SIDE + EXIT_SLIP)
    f = D1.combined(fills(d, "389", costs), fills(d, "522", costs))
    lo = d["day"].min()
    print(f"NF47 #775: {d['coin'].nunique()} DEX-only pools with >= {MIN_BARS} bars "
          f"({d.groupby('coin')['net'].first().value_counts().to_dict()}), {lo.date()}..{d['day'].max().date()}; excluded symbols {n_excl}")
    a, b = stats(f, lo, SPLIT), stats(f, SPLIT, END + DAY)

    def fm(s):
        if not s.get("n"):
            return "no fills"
        return (f"fills {s['n']}, mean {s['m']:+.2%} (t {s['t']:.2f}, win {s['win']:.0%}), ${s['usd']:,.0f}/yr, "
                f"without best day ${s['ex1']:,.0f}/yr, top-10 fills {s['top10']:.0%} of P&L")
    print(f"   Stage 1 ({lo.date()}..2025-12-31, harsh): {fm(a)}")
    print(f"   Stage 2 (2026-01-01..{END.date()}, harsh): {fm(b)}")
    for lab, s in (("Stage 1", a), ("Stage 2", b)):
        if s.get("n"):
            by = s["g"].groupby("net")["ret"].agg(["size", "mean"])
            print(f"   {lab} by network: " + "; ".join(f"{k} n {int(v['size'])} mean {v['mean']:+.2%}" for k, v in by.iterrows()))
    if a.get("n", 0) >= 30 and a["m"] <= 0:
        v = "KILL (Stage 1)"
    else:
        ok = b.get("n", 0) >= 30 and b["m"] >= 0.003 and b["t"] >= 2 and b["usd"] >= 3000 and b["ex1"] > 0
        v = "PASS (forward log only: survivorship)" if ok else "FAIL"
    print(f"   VERDICT {v}")


if __name__ == "__main__":
    main()
