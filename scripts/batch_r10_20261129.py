"""Batch R10 #771: minute-level reality of #529 fills on dYdX (docs/PREREG_BATCH_R10_20261129.md).

    uv run python -m scripts.batch_r10_20261129 | tee docs/jx_runs/batch_r10_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from scripts.batch_nf15_20261128 import PUB

S5_DYDX = 27_698.0


def main():
    s = pd.read_csv(PUB / "batchr10_sample.csv")
    m = pd.read_parquet(PUB / "batchr10_minutes.parquet")
    d = s.merge(m, on=["coin", "day"], how="left")
    ok = d["status"] == "ok"
    print(f"sample {len(s)}; minute data for {int(ok.sum())}; missing {int((~ok).sum())} ({d.loc[~ok, 'status'].value_counts(dropna=False).to_dict()})")
    d = d[ok].copy()
    d["confirmed"] = d["min_low"] <= d["lvl"] * (1 - 0.005)
    d["real"] = d["confirmed"] & (d["vol_below_usd"] >= 10 * d["size"])
    gap = (d["min_low"] / d["low"] - 1).abs()
    print(f"   minute low vs daily low: median gap {gap.median():.3%}; minute data does NOT confirm the daily low on {(~d['confirmed']).mean():.0%}")
    print(f"   confirmed with volume at/below bid >= 10x size: {d['real'].mean():.0%} (bar 75%); median volume at/below bid "
          f"${d['vol_below_usd'].median():,.0f}; median minutes through {d['minutes_through'].median():.0f}; one-minute wicks "
          f"{(d.loc[d['confirmed'], 'minutes_through'] == 1).mean():.0%}")
    for lab, g in (("real", d[d["real"]]), ("not real", d[~d["real"]])):
        r = g["ret"]
        t = r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan
        print(f"   {lab:<9}: n {len(g)}, mean {r.mean():+.2%} (t {t:.2f}), share of sample P&L {(g['ret'] * g['size']).sum() / (d['ret'] * d['size']).sum():.0%}")
    r = d.loc[d["real"], "ret"]
    t = r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan
    share = (d.loc[d["real"], "ret"] * d.loc[d["real"], "size"]).sum() / (d["ret"] * d["size"]).sum()
    est = S5_DYDX * share
    print(f"   scaled: dYdX S5 ${S5_DYDX:,.0f}/yr x real-fill P&L share {share:.0%} = ${est:,.0f}/yr (bar $10,000)")
    passed = d["real"].mean() >= 0.75 and r.mean() > 0 and t >= 2 and est >= 10_000
    print(f"VERDICT {'FILLS ARE REAL' if passed else 'FILL REALISM NOT SHOWN'}")


if __name__ == "__main__":
    main()
