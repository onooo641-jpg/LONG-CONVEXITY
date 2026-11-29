"""NF41 addendum 2: Akash revenue per active GPU-day by quarter (docs/PREREG_BATCH_NF41_20261128.md).

    uv run python -m scripts.batch_nf41h_20261129 | tee docs/jx_runs/batch_nf41h_20261129.txt
"""
from __future__ import annotations

import json

import pandas as pd

from scripts.batch_nf15_20261128 import PUB


def series(d, name, scale=1.0):
    s = pd.Series({pd.Timestamp(x["date"]).tz_localize(None).normalize(): float(x["value"]) * scale for x in d[name]["snapshots"]})
    return s.sort_index()


def main():
    d = json.loads((PUB / "batchnf41h.json").read_text())
    usd = series(d, "dailyUUsdSpent", 1e-6)
    gpu = series(d, "activeGPU")
    util = series(d, "gpuUtilization")
    df = pd.concat({"usd_day": usd, "active_gpu": gpu, "gpu_util_pct": util}, axis=1).dropna(subset=["usd_day"])
    df = df[df.index >= "2024-01-01"]
    df["usd_per_gpu_day"] = df["usd_day"] / df["active_gpu"].where(df["active_gpu"] > 0)
    q = df.groupby(df.index.to_period("Q")).mean(numeric_only=True)
    print("Akash network by quarter (daily means): total USD spent per day, active GPUs, GPU utilisation, USD per active GPU-day (upper bound)\n")
    for p, r in q.iterrows():
        print(f"   {p}: spend ${r['usd_day']:>8,.0f}/day | active GPUs {r['active_gpu']:>6,.0f} | util {r['gpu_util_pct']:>5.1f}% | ${r['usd_per_gpu_day']:>6,.1f}/GPU-day")
    last = df[df.index >= df.index.max() - pd.Timedelta(days=90)]["usd_per_gpu_day"].mean()
    prev = df[(df.index >= df.index.max() - pd.Timedelta(days=455)) & (df.index < df.index.max() - pd.Timedelta(days=365))]["usd_per_gpu_day"].mean()
    ch = last / prev - 1
    print(f"\nlast 90 days ${last:,.1f}/GPU-day vs the same 90 days a year earlier ${prev:,.1f} -> {ch:+.0%}")
    print(f"READING {'DECAYING (> 30% fall)' if ch < -0.30 else 'STABLE (fall <= 30%)'} — information only; NF41 verdict stays the 8-week forward rule")


if __name__ == "__main__":
    main()
