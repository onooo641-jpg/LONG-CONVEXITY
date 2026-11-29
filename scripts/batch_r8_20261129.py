"""Batch R8 #763: minute-level reality of #529 fills, Binance 2023-26 sample (docs/PREREG_BATCH_R8_20261129.md).

    uv run python -m scripts.batch_r8_20261129 | tee docs/jx_runs/batch_r8_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from scripts.batch_nf15_20261128 import PUB

ROBUST, N_ALL, YEARS = 29_883.0, 13_577, (pd.Timestamp("2026-10-30") - pd.Timestamp("2023-06-01")).days / 365.25


def main():
    s = pd.read_csv(PUB / "batchr8_sample.csv")
    m = pd.read_parquet(PUB / "batchr8_minutes.parquet")
    d = s.merge(m, on=["coin", "day"], how="left", suffixes=("", "_m"))
    ok = d["status"] == "ok"
    print(f"sample {len(s)}; minute files read {int(ok.sum())}; missing {int((~ok).sum())} ({d.loc[~ok, 'status'].value_counts().to_dict()})")
    d = d[ok].copy()
    d["confirmed"] = d["min_low"] <= d["lvl"] * (1 - 0.005)
    d["real"] = d["confirmed"] & (d["vol_below_usd"] >= 10 * d["size"])
    print(f"   minute-confirmed: {d['confirmed'].mean():.0%}; confirmed with volume at/below bid >= 10x size: {d['real'].mean():.0%} (bar 75%)")
    print(f"   one-minute-only wicks among confirmed: {(d.loc[d['confirmed'], 'minutes_through'] == 1).mean():.0%}; "
          f"median volume at/below bid ${d['vol_below_usd'].median():,.0f}")
    for lab, g in (("real", d[d["real"]]), ("not real", d[~d["real"]])):
        r = g["ret"]
        t = r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan
        print(f"   {lab:<9}: n {len(g)}, mean {r.mean():+.2%} (t {t:.2f}), median {r.median():+.2%}")
    r = d.loc[d["real"], "ret"]
    t = r.mean() / (r.std(ddof=1) / np.sqrt(len(r)))
    # scale: the real fills' share of the full set at R6's robust $/yr per fill (excluding > +50% rebounds, as R6's robust figure)
    real_c = d.loc[d["real"] & (d["ret"] <= 0.5)]
    all_c = d.loc[d["ret"] <= 0.5]
    est = ROBUST * (real_c["ret"].sum() / all_c["ret"].sum()) if all_c["ret"].sum() > 0 else np.nan
    print(f"   estimated robust $/yr counting only real fills: ${est:,.0f} (R6 robust ${ROBUST:,.0f}; bar 50%)")
    for y, g in d.groupby(d["day"].str[:4]):
        print(f"   {y}: n {len(g)}, real {g['real'].mean():.0%}, mean real {g.loc[g['real'], 'ret'].mean():+.2%}, not real {g.loc[~g['real'], 'ret'].mean():+.2%}")
    passed = d["real"].mean() >= 0.75 and r.mean() > 0 and t >= 2 and est >= 0.5 * ROBUST
    print(f"VERDICT {'FILLS ARE REAL' if passed else 'FILL REALISM NOT SHOWN'}")


if __name__ == "__main__":
    main()
