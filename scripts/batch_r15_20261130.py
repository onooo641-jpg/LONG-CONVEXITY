"""Batch R15 #781: harsh-fill robustness of #529 on Extended, Backpack and Pacifica (docs/PREREG_BATCH_R15_20261130.md).

    uv run python -m scripts.batch_r15_20261130 | tee docs/jx_runs/batch_r15_20261130.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_nf14_20261128 as B14
import scripts.batch_nf35_20261128 as N35
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK

VENUES = ["extended", "backpack", "pacifica"]


def tag(f, d, hlow):
    dv = d.set_index(["coin", "day"])["l"]
    f = f.copy()
    f["vlow"] = [float(dv.get((c, dy), np.nan)) for c, dy in zip(f["coin"], f["day"])]
    f["hl_low"] = [float(hlow.get((B14.norm(c), dy), np.nan)) for c, dy in zip(f["coin"], f["day"])]
    f["grp"] = np.where(f["hl_low"].isna(), "not on HL", np.where(f["hl_low"] <= f["vlow"] * 1.05, "HL-confirmed", "venue-only"))
    return f


def monthly(f):
    return f.groupby(pd.to_datetime(f["day"]).dt.tz_localize(None).dt.to_period("M"))["pnl"].sum()


def main():
    hl = WK.load_hl("uncharted_385_candles", "coin")
    hlow = hl.assign(k=hl["coin"].map(B14.norm)).drop_duplicates(["k", "day"]).set_index(["k", "day"])["l"]
    hl_m = monthly(R9.f529(hl, R9.HL_COST, 0.02, 3.0))
    v = N35.venues()
    for name in VENUES:
        d = v[name]
        lo = max(R9.LO, d["day"].min())
        yrs = ((R9.HI - lo).days + 1) / 365.25
        b, s = R9.f529(d, R9.VENUE_COST, 0.005, 1.0), R9.f529(d, R9.VENUE_COST, 0.02, 3.0)
        s = tag(s, d, hlow)
        ub, us = b["pnl"].sum() / yrs, s["pnl"].sum() / yrs
        print(f"{name}: {d['coin'].nunique()} markets, {lo.date()}..{R9.HI.date()}")
        print(f"   base: fills {len(b)}, mean {b['ret'].mean():+.2%}, ${ub:,.0f}/yr | harsh: fills {len(s)}, mean {s['ret'].mean():+.2%}, "
              f"${us:,.0f}/yr ({us / ub:.0%} of base)" if ub else "   no base P&L")
        g = s.groupby("grp").agg(n=("ret", "size"), mean=("ret", "mean"), pnl=("pnl", "sum"))
        for k, r in g.iterrows():
            print(f"   harsh {k}: n {int(r['n'])}, mean {r['mean']:+.2%}, ${r['pnl'] / yrs:,.0f}/yr")
        c = g.loc["HL-confirmed"] if "HL-confirmed" in g.index else None
        x = pd.concat([hl_m, monthly(s)], axis=1, sort=True).fillna(0.0)
        print(f"   monthly correlation with HL #529 harsh: {x.corr().iloc[0, 1]:.2f}; HL-confirmed share of harsh P&L "
              f"{(c['pnl'] / s['pnl'].sum()) if c is not None and s['pnl'].sum() else float('nan'):.0%}")
        ok = (len(s) and s["ret"].mean() > 0 and ub > 0 and us >= 0.5 * ub and c is not None and c["n"] >= 30 and c["mean"] > 0
              and us >= 1000)
        print(f"   VERDICT {'ROBUST' if ok else 'NOT ROBUST'}\n")


if __name__ == "__main__":
    main()
