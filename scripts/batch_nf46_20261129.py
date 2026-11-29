"""Batch NF46 #764-#766: realised airdrop yield of points / pre-deposit campaigns (docs/PREREG_BATCH_NF46_20261129.md).

    uv run python -m scripts.batch_nf46_20261129 | tee docs/jx_runs/batch_nf46_20261129.txt

Campaign parameters below come from public announcements (third-party unless the source says official); sources are listed in the
PREREG result section. 'approx' marks windows whose start date is inferred from the protocol's launch/points start.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from scripts.batch_nf15_20261128 import PUB

# ticker, group, TVL slugs, window start, window end (snapshot), depositor tokens, note
CAMPAIGNS = [
    ("ENA", "#764 stablecoin", ["ethena-usde"], "2024-02-19", "2024-04-01", 750e6, "750M ENA (5%), shards S1"),
    ("USUAL", "#764 stablecoin", ["usual-usd0"], "2024-07-10", "2024-11-25", 340e6, "340M (8.5%) Pills; window start approx (mainnet)"),
    ("RESOLV", "#764 stablecoin", ["resolv-usr"], "2024-09-15", "2025-06-01", 100e6, "10% S1 (6% unlocked at TGE); start approx"),
    ("SPK", "#764 stablecoin", ["sparklend"], "2023-08-20", "2024-05-20", 130.43e6, "S1 pre-farm 130.4M (FAQ says 60M; lower bound shown too)"),
    ("HUMA", "#764 stablecoin", ["huma"], "2025-03-01", "2025-05-20", 500e6, "5% initial airdrop; window approx"),
    ("EIGEN", "#765 ETH", ["eigenlayer"], "2023-06-14", "2024-03-15", 113e6, "S1 113M (6.75%); tradable 2024-10-01"),
    ("ETHFI", "#765 ETH", ["ether.fi-stake"], "2023-11-15", "2024-03-15", 60e6, "60M (6%; gitbook says 7.5%); start approx"),
    ("REZ", "#765 ETH", ["renzo"], "2023-12-20", "2024-04-26", 700e6, "7% of 10B after the increase; start approx"),
    ("PUFFER", "#765 ETH", ["puffer-stake"], "2024-01-30", "2024-10-01", 75e6, "S1 75M (7.5%); end approx"),
    ("SWELL", "#765 ETH", ["swell-liquid-staking", "swell-liquid-restaking"], "2023-06-01", "2024-07-01", 850e6,
     "Voyage 850M (8.5% incl. loyalty); window approx"),
    ("SOLV", "#766 BTC", ["solvbtc", "solvbtc-lsts"], "2024-06-01", "2024-12-31", 700e6, "S1 ~7.25% of ~9.66B; window approx"),
    ("BARD", "#766 BTC", ["lombard-lbtc"], "2024-08-01", "2025-08-31", 40e6, "4% first airdrop (30M to Lux holders); window approx"),
    ("BABY", "#766 BTC", ["babylon-protocol"], "2024-08-22", "2025-03-31", 600e6, "6% to early supporters incl. phase-1 stakers; end approx"),
]
DROPPED = {"FF": "depositor share not separable from the 8.3% airdrop + sale + Kaito bucket", "STABLE": "10% bucket also covers "
           "exchange/liquidity uses; depositor share not published", "KERNEL": "S1 share not found", "BR": "share not found",
           "ELX": "TGE/window not pinned down; protocol TVL far below $500M"}


def main():
    tvl = pd.concat([pd.read_parquet(PUB / "batchnf46_tvl.parquet"), pd.read_parquet(PUB / "batchnf46b_tvl.parquet")], ignore_index=True)
    tvl["day"] = pd.to_datetime(tvl["t"], unit="s").dt.normalize()
    px = pd.read_parquet(PUB / "batchnf46c_px.parquet")
    rows = []
    for tk, grp, slugs, a, b, toks, note in CAMPAIGNS:
        t = tvl[tvl["slug"].isin(slugs)].groupby("day")["tvl"].sum().sort_index()
        win = t[(t.index >= pd.Timestamp(a)) & (t.index <= pd.Timestamp(b))]
        p = px[(px["ticker"] == tk) & (px["offset_d"] <= 7)].sort_values("offset_d")["price"].dropna()
        price = float(p.iloc[0]) if len(p) else np.nan  # TGE-day price, else the first available within 7 days
        near = t.iloc[(abs(t.index - pd.Timestamp(b))).argsort()[:1]] if len(t) else t
        tge_tvl = float(near.iloc[0]) if len(near) else np.nan
        cover = len(win) / max((pd.Timestamp(b) - pd.Timestamp(a)).days, 1)
        yrs = (pd.Timestamp(b) - pd.Timestamp(a)).days / 365.25
        cap_time = float(win.mean()) * yrs if len(win) else np.nan
        val = toks * price
        rows.append(dict(ticker=tk, group=grp, window=f"{a}..{b}", years=round(yrs, 2), mean_tvl=float(win.mean()) if len(win) else np.nan,
                         tvl_at_end=tge_tvl, tvl_coverage=cover, tvl_first=str(t.index.min().date()) if len(t) else "", price_tge=price, airdrop_usd=val, yield_ann=val / cap_time if cap_time else np.nan,
                         tge_year=int(px.loc[px["ticker"] == tk, "tge"].iloc[0][:4]) if (px["ticker"] == tk).any() else None, note=note))
    r = pd.DataFrame(rows)
    keep = r["tvl_at_end"] >= 500e6
    print("Per campaign (airdrop value at the TGE-day price / (mean TVL over the window x window years)):\n")
    for _, x in r.iterrows():
        flag = "" if x["tvl_at_end"] >= 500e6 else "  [DROPPED: TVL < $500M]"
        print(f"   {x['ticker']:<6} {x['group']:<16} {x['window']}  mean TVL ${x['mean_tvl'] / 1e6:>8,.0f}M  price ${x['price_tge']:.4f}  "
              f"airdrop ${x['airdrop_usd'] / 1e6:>7,.1f}M  -> {x['yield_ann']:>7.1%}/yr{flag}   (TVL days covered {x['tvl_coverage']:.0%}, "
              f"TVL series from {x['tvl_first']}; {x['note']})")
    print(f"\n   dropped before measurement: {DROPPED}")
    s = r[keep]
    print()
    for grp, g in s.groupby("group"):
        recent = g[g["tge_year"] >= 2025]
        med, medr = g["yield_ann"].median(), recent["yield_ann"].median() if len(recent) else np.nan
        ok = med >= 0.20 and (medr >= 0.10 if len(recent) else False)
        print(f"{grp}: n {len(g)}, median {med:.1%}/yr, mean {g['yield_ann'].mean():.1%}/yr; TGE 2025-26: n {len(recent)}, median {medr:.1%}/yr "
              f"-> {'WORTH PURSUING (forward log of live campaigns)' if ok else 'FAIL'}")
    spk = r[r["ticker"] == "SPK"]
    if len(spk):
        print(f"\n   SPK with the FAQ's 60M instead of 130.4M: {spk['yield_ann'].iloc[0] * 60 / 130.43:.2%}/yr")


if __name__ == "__main__":
    main()
