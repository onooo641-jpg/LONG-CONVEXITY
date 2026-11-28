"""Batch R5 #749: #636 Paradex wick bids on unseen Paradex history 2024-01..2026-02 (docs/PREREG_BATCH_R5_20261128.md).

    uv run python -m scripts.batch_r5_20261128 | tee docs/jx_runs/batch_r5_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_nf14_20261128 as B14

PUB = B14.PUB if hasattr(B14, "PUB") else None
T = lambda s: pd.Timestamp(s, tz="UTC")  # noqa: E731
LO, HI = T("2024-02-01"), T("2026-02-28")


def main():
    from scripts.batch_nf15_20261128 import PUB as P
    h = pd.read_parquet(P / "batchr5_paradex_1h.parquet")
    if h.empty:
        print("#749 not testable: Paradex served no pre-2026 hourly history")
        return
    h = h.assign(v_usd=h["v_usd"] / h["c"])  # NF23 addendum 1 unit fix
    h = h.sort_values(["coin", "t"]).assign(day=pd.to_datetime(h["t"], unit="ms", utc=True).dt.normalize())
    d = h.groupby(["coin", "day"]).agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), v_usd=("v_usd", "sum")).reset_index()
    d = d[(d["c"] > 0) & (d["l"] > 0)].sort_values(["coin", "day"]).reset_index(drop=True).assign(venue="paradex")
    print(f"Paradex daily from hourly: {d['coin'].nunique()} markets, {d['day'].min().date()}..{d['day'].max().date()}\n")
    B14.MK, B14.TK = 0.0, 0.0
    f = B14.pnl(B14.wick(d, "vol"))
    B14.MK, B14.TK = 0.0002 / 1.5, 0.0005 / 1.5
    fs = B14.pnl(B14.wick(d, "vol", 1.5))
    B14.SPLIT, B14.END = LO, HI
    s = B14.summ(f, LO, HI + pd.Timedelta(days=1))
    ss = B14.summ(fs, LO, HI + pd.Timedelta(days=1))
    print("#749 #636 rule on Paradex 2024-02..2026-02")
    print(B14.fmt("unseen window", s))
    print(f"   stress (0.02% + 0.05%) mean {ss.get('m', np.nan):+.2%}")
    g = f[(f["day"] >= LO) & (f["day"] <= HI)]
    for (y, half), x in g.groupby([g["day"].dt.year, (g["day"].dt.month > 6).astype(int)]):
        print(f"   {y}-H{half + 1}: fills {len(x)}, mean {x['ret'].mean():+.2%}")
    ok = s.get("n", 0) >= 30 and s["m"] >= 0.003 and s["t"] >= 2 and s["usd"] >= 1000 and s["ex3"] > 0 and ss.get("m", -1) > 0
    print(f"   VERDICT {'HOLDS on unseen history' if ok else 'DOES NOT HOLD'}")


if __name__ == "__main__":
    main()
