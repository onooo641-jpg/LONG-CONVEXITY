"""Batch R1 #713: #529 under harsher fill/cost assumptions in three eras (docs/PREREG_BATCH_R1_20261128.md).

    uv run python -m scripts.batch_r1_20261128 | tee docs/jx_runs/batch_r1_20261128.txt

Fill engines are D1's (fills389 / fills_k with k=4, hold 1) copied here only to also record how far the low traded through the bid
("depth"), which S3 needs. Rules are unchanged.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_d4_20261128 as D4
import scripts.batch_wk_20261128 as WK

T = WK.T
HL_COST = (0.00015, 0.00045)


def _fills(cd, kind, costs, through, cmult):
    mk, tk = costs
    out = []
    for coin, g in cd.groupby("coin"):
        g = g.sort_values("day").reset_index(drop=True)
        if len(g) < 32:
            continue
        prev = g["c"].shift()
        if kind == "389":
            lvl, hold = prev * 0.85, 0
            ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & prev.notna()
        else:
            sig = g["c"].pct_change().rolling(30).std().shift()
            x = (4 * sig).clip(0.05, 0.30)
            lvl, hold = prev * (1 - x), 1
            ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & x.notna() & prev.notna()
        hit = ok & (g["l"] <= lvl * (1 - through))
        for i in np.flatnonzero(hit.to_numpy()):
            j = i + hold
            if j >= len(g):
                continue
            r = g.iloc[i]
            px = min(float(lvl.iloc[i]), float(r["o"]))
            if px > 0:
                out.append({"coin": coin, "day": r["day"], "ret": float(g["c"].iloc[j]) / px - 1 - cmult * (mk + tk),
                            "size": min(WK.CAP_FILL, WK.VOL_SHARE * float(r["usdvol"])),
                            "depth": 1 - float(r["l"]) / float(lvl.iloc[i])})
    return pd.DataFrame(out)


def run(d, costs, through, half, cmult, win):
    f = D1.combined(_fills(d, "389", costs, through, cmult), _fills(d, "522", costs, through, cmult))
    f = f[(f["day"] >= win[0]) & (f["day"] <= win[1])].copy()
    if f.empty:
        return dict(n=0, m=np.nan, usd=0.0)
    if half:
        f["size"] = np.where(f["depth"] >= 0.01, f["size"], 0.5 * f["size"])
    f = D1.pot(f)
    yrs = ((win[1] - win[0]).days + 1) / 365.25
    return dict(n=len(f), m=f["ret"].mean(), usd=f["pnl"].sum() / yrs)


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    bn = bn[bn["day"] <= D1.WIN[1] + pd.Timedelta(days=2)]
    sd, _ = D4.load()
    hl = WK.load_hl("uncharted_385_candles", "coin")
    eras = [("Binance spot 2018-19", sd, D4.SPOT, D4.WIN), ("Binance perps 2020-01..2023-05", bn, D1.BN, D1.WIN),
            ("HL 2023-06..2026-10", hl, HL_COST, (T("2023-06-01"), T("2026-10-31")))]
    scen = [("base", 0.005, False, 1.0), ("S1 1% through", 0.01, False, 1.0), ("S2 2% through", 0.02, False, 1.0),
            ("S3 half size unless >=1% through", 0.005, True, 1.0), ("S4 costs x3", 0.005, False, 3.0),
            ("S5 = S2+S3+S4", 0.02, True, 3.0)]
    robust = True
    for name, d, costs, win in eras:
        print(f"{name} ({d['coin'].nunique()} markets, data {d['day'].min().date()}..{d['day'].max().date()})")
        base = None
        for lab, thr, half, cm in scen:
            r = run(d, costs, thr, half, cm, win)
            base = r["usd"] if lab == "base" else base
            print(f"   {lab:<34} fills {r['n']:>5} | mean {r['m']:+.2%} | ${r['usd']:>9,.0f}/yr")
            if lab.startswith("S5"):
                ok = bool(r["m"] > 0 and r["usd"] >= 0.5 * base)
                robust &= ok
                print(f"   -> S5 {'keeps' if ok else 'does NOT keep'} >= 50% of base ${base:,.0f}/yr with a positive mean\n")
    print(f"VERDICT {'ROBUST' if robust else 'NOT ROBUST'} (S5 positive and >= 50% of base in every era)")


if __name__ == "__main__":
    main()
