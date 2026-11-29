"""Batch R7 #759: #529 capacity curve on Hyperliquid 2023-26 (docs/PREREG_BATCH_R7_20261129.md).

    uv run python -m scripts.batch_r7_20261129 | tee docs/jx_runs/batch_r7_20261129.txt
"""
from __future__ import annotations

import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_r1_20261128 as R1
import scripts.batch_wk_20261128 as WK

T = WK.T
WIN = (T("2023-06-01"), T("2026-10-31"))
HL_COST = (0.00015, 0.00045)


def cell(hl, pot, cap, share, through, cmult):
    WK.POT, WK.CAP_FILL, WK.VOL_SHARE = pot, cap, share
    f = D1.combined(R1._fills(hl, "389", HL_COST, through, cmult), R1._fills(hl, "522", HL_COST, through, cmult))
    f = f[(f["day"] >= WIN[0]) & (f["day"] <= WIN[1])].copy()
    daysum = f.groupby("day")["size"].transform("sum")
    binds = float((f.groupby("day")["size"].sum() > pot).mean())
    f = D1.pot(f)
    yrs = ((WIN[1] - WIN[0]).days + 1) / 365.25
    m = f.groupby(f["day"].dt.tz_localize(None).dt.to_period("M"))["pnl"].sum()
    cum = m.cumsum()
    return dict(usd=f["pnl"].sum() / yrs, worst=m.min(), dd=float((cum - cum.cummax()).min()), binds=binds, n=len(f), _=daysum)


def main():
    hl = WK.load_hl("uncharted_385_candles", "coin")
    print(f"HL daily: {hl['coin'].nunique()} perps; window {WIN[0].date()}..{WIN[1].date()}\n")
    res = {}
    for label, thr, cm in (("base (0.5% through, costs x1)", 0.005, 1.0), ("S5 harsh (2% through, costs x3)", 0.02, 3.0)):
        print(label)
        print(f"   {'pot':>7} {'cap':>6} {'share':>6} | {'$/yr':>9} {'on pot':>7} | {'worst mo':>9} {'max DD':>9} | pot binds")
        for share in (0.01, 0.005):
            for pot, cap in ((15000, 1500), (30000, 3000), (60000, 6000), (30000, 1500), (60000, 1500)):
                r = cell(hl, pot, cap, share, thr, cm)
                res[(label, pot, cap, share)] = r
                print(f"   ${pot:>6,} ${cap:>5,} {share:>6.1%} | ${r['usd']:>8,.0f} {r['usd'] / pot:>6.0%} | ${r['worst']:>8,.0f} ${r['dd']:>8,.0f} | {r['binds']:.0%} of fill-days")
        print()
    WK.POT, WK.CAP_FILL, WK.VOL_SHARE = 15000, 1500, 0.01
    s = "S5 harsh (2% through, costs x3)"
    a, b = res[(s, 15000, 1500, 0.01)]["usd"], res[(s, 30000, 3000, 0.01)]["usd"]
    g = b / a - 1
    print(f"Reading rule (S5, 1% share): $15K/$1.5K -> $30K/$3K changes $/yr by {g:+.0%} -> "
          f"{'SCALES' if g >= 0.5 else ('CAPPED' if g < 0.2 else 'PARTLY SCALES')}")


if __name__ == "__main__":
    main()
