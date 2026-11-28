"""Batch NF29 addendum 2 (#656-#659) on GeckoTerminal trades + aligned HL 1m candles (docs/PREREG_BATCH_NF29_20261128.md).

    uv run python -m scripts.batch_nf29gt_20261128 | tee docs/jx_runs/batch_nf29gt_20261128.txt
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from scripts.batch_nf29_20261128 import BUF, CAP, HAIRCUT, HL_TAKER, PUB


def main():
    pools = {p["address"].lower(): p for p in json.loads((PUB / "batchnf29_pools.json").read_text())}
    tr = pd.read_parquet(PUB / "batchnf29_gt_trades.parquet")
    hl = pd.read_parquet(PUB / "batchnf29_gt_hl_1m.parquet")
    rows = []
    for r in tr.itertuples(index=False):
        p = pools.get(r.pool)
        if p is None:
            continue
        ba = str(p.get("base_addr") or "").lower()
        if str(r.from_token).lower() == ba:
            px = float(r.price_from_usd)
        elif str(r.to_token).lower() == ba:
            px = float(r.price_to_usd)
        else:
            continue
        rows.append({"pool": r.pool, "name": p["name"], "base": p["base"], "block": int(r.block), "ts": pd.Timestamp(r.ts),
                     "px": px, "notional": float(r.vol_usd), "sender": str(r._4).lower(),
                     "fee": p.get("fee") if p.get("fee") is not None else 0.003})
    e = pd.DataFrame(rows)
    e["minute"] = pd.to_datetime(e["ts"], utc=True).dt.floor("min")
    hl = hl.assign(minute=pd.to_datetime(hl["t"], unit="ms", utc=True))
    e = e.merge(hl.rename(columns={"c": "hl"})[["base", "minute", "hl"]], on=["base", "minute"], how="left")
    print(f"trades {len(tr):,}; with base price {len(e):,}; with HL minute price {e['hl'].notna().sum():,}")
    e = e.dropna(subset=["hl", "px"]).sort_values(["pool", "block", "ts"]).reset_index(drop=True)
    e["gap"] = e["px"] / e["hl"] - 1
    e["cost"] = e["fee"] + HL_TAKER + BUF
    med = e.groupby("pool")["gap"].median()
    bad = med[med.abs() > 0.05].index
    if len(bad):
        print(f"   dropped {len(bad)} pools with median |gap| > 5% (unit or orientation mismatch)")
    e = e[~e["pool"].isin(bad)].copy()
    g = e.groupby("pool")
    e["nxt_block"], e["nxt_gap"], e["nxt_sender"] = g["block"].shift(-1), g["gap"].shift(-1), g["sender"].shift(-1)
    open_ = e["gap"].abs() > e["cost"]
    reach = open_ & (e["nxt_block"] > e["block"]) & (e["nxt_gap"].abs() > e["cost"]) & (np.sign(e["nxt_gap"]) == np.sign(e["gap"]))
    e["reach"] = reach
    e["value"] = np.where(reach, (e["gap"].abs() - e["cost"]) * np.minimum(CAP, e["notional"]) * HAIRCUT, 0.0)
    span = g["ts"].agg(lambda s: (s.max() - s.min()).total_seconds() / 86400)
    print("\nper pool: trades, span (days), median |gap|, gaps > cost, reachable, value in window -> per year")
    tot = {}
    for pool, s in e.groupby("pool"):
        d = max(span[pool], 1 / 24)
        yr = s["value"].sum() * 365 / d
        tot[pool] = yr
        print(f"   {s['name'].iloc[0]:<28} {len(s):>4} {d:5.2f} {s['gap'].abs().median():6.2%} {int((s['gap'].abs() > s['cost']).sum()):>4} "
              f"{int(s['reach'].sum()):>4} ${s['value'].sum():>7,.0f} -> ${yr:>9,.0f}/yr")
    tot = pd.Series(tot)
    base_of = e.groupby("pool")["base"].first()
    print()
    for num, label, m in (("#656", "all pools", base_of.notna()), ("#657", "WHYPE pools", base_of == "HYPE"),
                          ("#658", "non-HYPE bases", base_of != "HYPE")):
        s = e[e["pool"].isin(base_of[m].index)]
        print(f"{num} reachable value, {label}: ${tot[m].sum():,.0f}/yr (trades {len(s):,}, reachable {int(s['reach'].sum()):,}, "
              f"median reachable gap {s.loc[s['reach'], 'gap'].abs().median():.2%})")
    closers = e[open_ & e["nxt_gap"].notna() & (e["nxt_gap"].abs() <= 0.5 * e["gap"].abs())]
    top = closers["nxt_sender"].value_counts()
    share = top.head(3).sum() / top.sum() if top.sum() else np.nan
    print(f"\n#659 gap-closing trades {int(top.sum()):,} by {top.size} sender addresses; top-3 share {share:.0%}")
    v656 = tot.sum()
    kill = v656 < 3600 or (share > 0.95 and v656 < 15000)
    print(f"VERDICT {'KILL (Stage 1)' if kill else 'SURVIVES Stage 1 -> Stage 2 forward log (no pass from a pilot)'}")


if __name__ == "__main__":
    main()
