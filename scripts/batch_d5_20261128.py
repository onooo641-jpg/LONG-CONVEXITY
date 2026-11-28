"""Batch D5 #703: #529 on Malaysian SC-registered spot exchanges (docs/PREREG_BATCH_D5_20261128.md).

    uv run python -m scripts.batch_d5_20261128 | tee docs/jx_runs/batch_d5_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_wk_20261128 as WK

FX, COST, THIN = 4.4, (0.005, 0.005), 5_000.0


def main():
    for ex in ("luno", "hata", "tokenize", "mxglobal", "sinegy"):
        p = WK.PUB / f"batchd5_{ex}_1d.parquet"
        d = pd.read_parquet(p) if p.exists() else pd.DataFrame()
        print(f"#703 {ex}")
        if d.empty:
            print("   not testable (no public daily history)\n")
            continue
        d["day"] = pd.to_datetime(d["t"], unit="ms", utc=True).dt.normalize()
        d["usdvol"] = d["v_quote"] / FX
        tf = WK.PUB / f"batchd5_{ex}_tickers.json"
        proxy = False
        if (d["usdvol"] <= 0).all() and tf.exists():  # addendum 2: candles carry no volume; current 24h volume as a capacity proxy
            import json
            tk = json.loads(tf.read_text()).get("tickers") or []
            cur = {x["pair"]: float(x.get("rolling_24_hour_volume") or 0) * float(x.get("last_trade") or 0) / FX for x in tk if x.get("pair")}
            d["usdvol"] = d["coin"].map(cur).fillna(0.0)
            proxy = True
            print(f"   volume: candles have none; using CURRENT 24h volume per pair as a size proxy (median ${d.drop_duplicates('coin')['usdvol'].median():,.0f}/day)")
        d = d[(d["c"] > 0) & (d["l"] > 0)].drop_duplicates(["coin", "day"]).sort_values(["coin", "day"]).reset_index(drop=True)
        print(f"   pairs {d['coin'].nunique()}, {d['day'].min().date()}..{d['day'].max().date()}")
        f = D1.pot(D1.combined(D1.fills389(d, COST), D1.fills_k(d, 4, COST, 1)))
        fs = D1.combined(D1.fills389(d, COST, 1.5), D1.fills_k(d, 4, COST, 1, 1.5))
        if f.empty:
            print("   no fills\n")
            continue
        win = (d["day"].min(), d["day"].max())
        s = WK.summ(f, win)
        print(WK.fmt("pooled", s))
        print(f"   costs x1.5 mean {fs['ret'].mean():+.2%}")
        dv = d.set_index(["coin", "day"])["usdvol"]
        f["vol"] = [float(dv.get((c, dy), np.nan)) for c, dy in zip(f["coin"], f["day"])]
        thick = f[f["vol"] >= THIN]
        st = WK.summ(thick, win) if len(thick) else dict(n=0)
        print(WK.fmt(f"fills on days with >= ${THIN:,.0f} volume", st) if st["n"] else "   no fills on days with >= $5,000 volume")
        yrs_ok = True
        for y, g in f.groupby(f["day"].dt.year):
            if len(g) >= 20:
                yrs_ok &= g["ret"].mean() > 0
            print(f"   {y}: fills {len(g)}, mean {g['ret'].mean():+.2%}")
        ok = (st.get("n", 0) >= 30 and st["m"] >= 0.003 and st["t"] >= 2 and st["usd"] >= 1000 and yrs_ok and s["m"] > 0)
        if proxy:
            print(f"   capacity estimate with current volumes: ${s['usd']:,.0f}/yr (descriptive; historical volume unknown)")
            print("   VERDICT not measurable as registered (no historical volume for the stale-print check)\n")
        else:
            print(f"   VERDICT {'PASS' if ok else 'FAIL'}\n")


if __name__ == "__main__":
    main()
