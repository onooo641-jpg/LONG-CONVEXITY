"""Batch NF56 #796-#797: selling a 7-day ATM straddle after liquidation cascades (DVOL spike + crash) vs unconditional
(docs/PREREG_BATCH_NF56_20261130.md).

    uv run python -m scripts.batch_nf56_20261130 | tee docs/jx_runs/batch_nf56_20261130.txt
"""
from __future__ import annotations

import json
import math

import numpy as np
import pandas as pd

import scripts.batch_wk_20261128 as WK

H = 7
SPLIT = pd.Timestamp("2025-01-01", tz="UTC")


def straddle_pnl(s0, s7, sigma, cost_mult=1.0):
    """P&L per $1 notional of a short 7-day ATM straddle priced at sigma (annualised), costs as registered."""
    rt = math.sqrt(H / 365)
    prem = 0.798 * sigma * rt * s0
    fee = 2 * 0.0003 * s0
    spread = 0.4 * 0.01 * rt * s0
    return (prem - abs(s7 - s0) - cost_mult * (fee + spread)) / s0


def data():
    dv = pd.read_parquet(WK.PUB / "batchnf55_dvol.parquet")
    dv["day"] = pd.to_datetime(dv["t"], unit="ms", utc=True).dt.normalize()
    bn = pd.read_parquet(WK.PUB / "uncharted_389_binance_ohlc.parquet", columns=["sym", "t", "c"])
    bn = bn[bn["sym"].isin(["BTCUSDT", "ETHUSDT"])]
    bn["day"] = pd.to_datetime(bn["t"], unit="s", utc=True).dt.normalize()
    hl = WK.load_hl("uncharted_385_candles", "coin")
    out = {}
    for c in ("BTC", "ETH"):
        a = bn[bn["sym"] == f"{c}USDT"].drop_duplicates("day").set_index("day")["c"]
        b = hl[hl["coin"] == c].drop_duplicates("day").set_index("day")["c"]
        px = pd.concat([a, b[b.index > a.index.max()]]).sort_index()
        v = dv[dv["cur"] == c].drop_duplicates("day").set_index("day")["c"].sort_index()
        out[c] = pd.concat([px.rename("s"), v.rename("dvol")], axis=1).dropna()
    return out


def trades(df, signal, cost_mult):
    rows, busy = [], None
    idx = df.index
    for i in range(1, len(df) - H):
        d = idx[i]
        if busy is not None and d <= busy or not signal(df, i):
            continue
        j = idx.searchsorted(d + pd.Timedelta(days=H))
        if j >= len(df) or idx[j] != d + pd.Timedelta(days=H):
            continue
        rows.append({"day": d, "ret": straddle_pnl(df["s"].iloc[i], df["s"].iloc[j], df["dvol"].iloc[i] / 100, cost_mult)})
        busy = idx[j]
    return pd.DataFrame(rows, columns=["day", "ret"])


def cascade(df, i):
    return df["s"].iloc[i] / df["s"].iloc[i - 1] - 1 <= -0.05 and df["dvol"].iloc[i] / df["dvol"].iloc[i - 1] - 1 >= 0.15


def monday(df, i):
    return df.index[i].dayofweek == 0


def tstat(r):
    return r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan


def main():
    p = WK.PUB / "nf56_deribit_terms.json"
    if p.exists():
        t = json.loads(p.read_text())
        print(f"Stage 0 Deribit terms: HTTP {t.get('status')}, text {t.get('len')}, Malaysia mentions {len(t.get('malaysia') or [])}, "
              f"restricted-list passages {len(t.get('restricted') or [])}")
        for x in (t.get("restricted") or [])[:2]:
            print("   ", x[:500])
    d = data()
    allc, allb = [], []
    for c, df in d.items():
        h = trades(df, cascade, 2.0)
        b = trades(df, monday, 2.0)
        print(f"{c}: {df.index.min().date()}..{df.index.max().date()}; cascade events {len(h)}, mean {h['ret'].mean():+.2%} "
              f"(worst {h['ret'].min():+.2%}); Monday baseline n {len(b)}, mean {b['ret'].mean():+.2%}")
        allc.append(h.assign(coin=c))
        allb.append(b.assign(coin=c))
    h, b = pd.concat(allc, ignore_index=True), pd.concat(allb, ignore_index=True)
    s1, s2 = h[h["day"] < SPLIT], h[h["day"] >= SPLIT]
    print(f"#796 pooled (harsh): n {len(h)}, mean {h['ret'].mean():+.2%} (t {tstat(h['ret']):.2f}), worst {h['ret'].min():+.2%}; "
          f"Stage 1 n {len(s1)} mean {s1['ret'].mean():+.2%}; Stage 2 n {len(s2)} mean {s2['ret'].mean() if len(s2) else float('nan'):+.2%}")
    print(f"#797 baseline (harsh, every Monday): n {len(b)}, mean {b['ret'].mean():+.2%} (t {tstat(b['ret']):.2f})")
    bad = []
    for y, g in h.groupby(h["day"].dt.year):
        print(f"   {y}: events {len(g)}, mean {g['ret'].mean():+.2%}")
        if len(g) >= 4 and g["ret"].mean() < 0:
            bad.append(int(y))
    if len(s1) >= 10 and s1["ret"].mean() <= 0:
        v = "KILL (Stage 1)"
    else:
        ok = (len(h) >= 20 and h["ret"].mean() >= 0.005 and tstat(h["ret"]) >= 2.5 and len(s2) and s2["ret"].mean() > 0
              and h["ret"].mean() > b["ret"].mean() and h["ret"].min() >= -0.08 and not bad)
        v = "PASS" if ok else "FAIL" + (f" (bad years {bad})" if bad else "")
    print(f"VERDICT {v}")


if __name__ == "__main__":
    main()
