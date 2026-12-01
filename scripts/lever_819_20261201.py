"""#819 #522 with a BTC beta hedge on the overnight hold (docs/PREREG_819_522_HEDGE_20261201.md).

    uv run python -m scripts.lever_819_20261201 | tee docs/jx_runs/lever_819_20261201.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_r1_20261128 as R1
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK
import scripts.start_risk_529_20261129 as SR

HEDGE_SIDE = 0.0005
HS = (0.0, 0.5, 1.0)
T = lambda s: pd.Timestamp(s, tz="UTC")  # noqa: E731


def btc_next_ret(d, sym):
    b = d[d["coin"] == sym].set_index("day")["c"].sort_index()
    return (b.shift(-1) / b - 1).rename("btc_next")


def book(d, costs, btc_sym, h):
    f = R1._fills(d, "522", costs, 0.02, 3.0)
    f = D1.pot(f.copy())                                  # pro-rata $15K pot by fill day (engine book)
    f["notional"] = f["pnl"] / f["ret"].where(f["ret"] != 0, np.nan)
    f["notional"] = f["notional"].fillna(f["size"])
    br = btc_next_ret(d, btc_sym)
    f["btc_next"] = f["day"].map(br)
    f = f[f["btc_next"].notna()].copy()
    f["hedge"] = -h * f["notional"] * f["btc_next"] - (2 * HEDGE_SIDE * h * f["notional"])
    f["pnl_h"] = f["pnl"] + f["hedge"]
    f["ret_h"] = f["pnl_h"] / f["notional"]
    return f


def bad_years(f):
    g = f.groupby(f["day"].dt.year)["ret_h"].agg(["mean", "size"])
    return [int(y) for y, r in g.iterrows() if r["size"] >= 20 and r["mean"] < -0.01], g


def start_risk(f, lo, hi):
    daily = f.groupby("day")["pnl_h"].sum()
    daily.index = pd.DatetimeIndex(daily.index)
    full = daily.reindex(pd.date_range(lo, hi, freq="D", tz="UTC"), fill_value=0.0)
    s = SR.starts(full, lo, hi)
    return s["deepest"].quantile(0.10), s["deepest"].min()


def show(lab, f, lo, hi):
    g = f[(f["day"] >= lo) & (f["day"] <= hi)]
    yrs = ((hi - lo).days + 1) / 365.25
    bad, by = bad_years(g)
    print(f"   {lab}: fills {len(g)}, mean {g['ret_h'].mean():+.2%}, ${g['pnl_h'].sum() / yrs:,.0f}/yr; bad years {bad or 'none'}; by year "
          + ", ".join(f"{y} {r['mean']:+.2%}" for y, r in by.iterrows()))
    return g, bad, yrs


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    hl = WK.load_hl("uncharted_385_candles", "coin")
    S, V, H = (T("2020-01-01"), T("2023-12-31")), (T("2024-01-01"), R9.HI), (R9.LO, R9.HI)
    books = {h: (book(bn, D1.BN, "BTCUSDT", h), book(hl, R9.HL_COST, "BTC", h)) for h in HS}
    print("#819 #522 + BTC beta hedge on the overnight hold")
    print("\nSEARCH Binance 2020-2023:")
    cand = {}
    for h in HS:
        g, bad, _ = show(f"h {h}", books[h][0], *S)
        if h > 0 and not bad:
            cand[h] = g["ret_h"].mean()
    if not cand:
        print("VERDICT #819 FAIL at search (no hedged setting free of bad years)")
        return
    hb = max(cand, key=cand.get)
    print(f"Chosen h = {hb}")
    print("\nVALIDATE Binance 2024-01..2026-10:")
    for h in (0.0, hb):
        show(f"h {h}{' (control)' if h == 0 else ''}", books[h][0], *V)
    g, bad, _ = show(f"h {hb} [judged]", books[hb][0], *V)
    p10, worst = start_risk(books[hb][0][(books[hb][0]["day"] >= V[0]) & (books[hb][0]["day"] <= V[1])], *V)
    p10_0, worst_0 = start_risk(books[0.0][0][(books[0.0][0]["day"] >= V[0]) & (books[0.0][0]["day"] <= V[1])], *V)
    print(f"   start risk 1-in-10 / worst: hedged ${p10:,.0f} / ${worst:,.0f}; control ${p10_0:,.0f} / ${worst_0:,.0f} (bar >= -$7,500)")
    if bad or p10 < -7500 or g["ret_h"].mean() <= 0:
        print("VERDICT #819 FAIL at validation")
        return
    print("\nHOLDOUT Hyperliquid 2024-02..2026-10 (one look):")
    show("h 0 (control)", books[0.0][1], *H)
    g, bad, yrs = show(f"h {hb} [judged]", books[hb][1], *H)
    usd = g["pnl_h"].sum() / yrs
    ok = not bad and usd >= 7500 and g["ret_h"].mean() > 0
    print(f"VERDICT #819 {'PASS (forward test next)' if ok else 'FAIL at holdout'}: HL ${usd:,.0f}/yr (bar $7,500)")


if __name__ == "__main__":
    main()
