"""NF35 diagnostics (stale/thin-print check before accepting the passes; NF14 lesson).

    uv run python -m scripts.batch_nf35_diag_20261128 | tee docs/jx_runs/batch_nf35_diag_20261128.txt

For Stage 2 fills of each passing venue: (1) whether HL's same coin, same day, traded down to the venue's fill price (if not, the fill
is a venue-only wick); (2) fills on days with venue USD volume < $50K; (3) top-coin share of P&L; (4) overlap: same coin and day filled
on several venues.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_nf14_20261128 as B14
import scripts.batch_nf35_20261128 as N

PASSING = ["aster", "dydx", "extended", "pacifica", "grvt", "backpack", "paradex"]


def main():
    hl = pd.read_parquet(N.PUB / "uncharted_385_candles.parquet")
    hl["day"] = pd.to_datetime(hl["t"], unit="ms", utc=True).dt.normalize()
    hl["k"] = hl["coin"].map(B14.norm)
    hlow = hl.drop_duplicates(["k", "day"]).set_index(["k", "day"])["l"]
    allf = []
    for name, d in N.venues().items():
        if name not in PASSING:
            continue
        costs = (0.0, 0.0) if name == "paradex" else (0.0002, 0.0005)
        a389, a522 = D1.fills389(d, costs), D1.fills_k(d, 4, costs, 1)
        f = D1.pot(D1.combined(a389, a522))
        f = f[f["day"] >= N.SPLIT].copy()
        dv = d.set_index(["coin", "day"])
        f["vol"] = [float(dv["usdvol"].get((c, dy), np.nan)) for c, dy in zip(f["coin"], f["day"])]
        lowv = [float(dv["l"].get((c, dy), np.nan)) for c, dy in zip(f["coin"], f["day"])]
        f["vlow"] = lowv
        f["k"] = f["coin"].map(B14.norm)
        f["hl_low"] = [float(hlow.get((k, dy), np.nan)) for k, dy in zip(f["k"], f["day"])]
        m = f.dropna(subset=["hl_low"])
        venue_only = m[m["hl_low"] > m["vlow"] * 1.05]  # HL's low stayed > 5% above the venue's low
        both = m[m["hl_low"] <= m["vlow"] * 1.05]
        thin = f[f["vol"] < 50_000]
        tot = f["pnl"].sum()
        top = f.groupby("coin")["pnl"].sum().sort_values(ascending=False)
        print(f"{name}: Stage 2 fills {len(f)}, P&L ${tot:,.0f} ({tot / ((N.END - N.SPLIT).days / 365.25):,.0f}/yr)")
        print(f"   matched to HL {len(m)}: HL also traded within 5% of the venue low: n {len(both)}, mean {both['ret'].mean():+.2%}, "
              f"P&L ${both['pnl'].sum():,.0f}; venue-only wick: n {len(venue_only)}, mean {venue_only['ret'].mean():+.2%}, P&L ${venue_only['pnl'].sum():,.0f}")
        print(f"   not on HL: n {len(f) - len(m)}, P&L ${f.loc[~f.index.isin(m.index), 'pnl'].sum():,.0f}")
        print(f"   day volume < $50K: n {len(thin)}, mean {thin['ret'].mean():+.2%}, P&L ${thin['pnl'].sum():,.0f}")
        print(f"   top coin {top.index[0]} {top.iloc[0] / tot:.0%} of P&L; top 3 {top.iloc[:3].sum() / tot:.0%}\n")
        allf.append(f.assign(venue=name))
    a = pd.concat(allf, ignore_index=True)
    ov = a.groupby(["k", "day"])["venue"].nunique()
    print(f"overlap: coin-days filled on >= 2 venues {int((ov >= 2).sum())} of {len(ov)}; "
          f"P&L on such coin-days ${a[a.set_index(['k', 'day']).index.isin(ov[ov >= 2].index)]['pnl'].sum():,.0f} of ${a['pnl'].sum():,.0f}")


if __name__ == "__main__":
    main()
