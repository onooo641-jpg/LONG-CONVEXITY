"""Batch NF43 #750-#752: public token sales hedged on Hyperliquid hyperps (docs/PREREG_BATCH_NF43_20261128.md).

    uv run python -m scripts.batch_nf43_20261128 | tee docs/jx_runs/batch_nf43_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from scripts.batch_nf15_20261128 import PUB

# coin, sale price (non-US), hedge date, launch date, unlocked share at launch, source note
EVENTS = [
    ("PUMP", 0.004, "2025-07-12", "2025-07-14", 1.0, "pump.fun ICO; US/UK excluded"),
    ("XPL", 0.05, "2025-08-22", "2025-09-25", 1.0, "Plasma/Sonar; non-US fully unlocked at launch"),
    ("WLFI", 0.015, "2025-08-23", "2025-09-01", 0.2, "WLFI sale tranche 1; 20% unlock"),
    ("WLFI", 0.05, "2025-08-23", "2025-09-01", 0.2, "WLFI sale tranche 2; 20% unlock"),
    ("MON", 0.025, "2025-11-22", "2025-11-24", 1.0, "Coinbase sale (Malaysia likely ineligible)"),
    ("MEGA", 0.0999, "2025-11-03", "2026-04-30", 1.0, "MegaETH/Sonar; 27.8x oversubscribed"),
]
TAKER, ALLOC = 0.00045, 1000.0


def main():
    d = pd.read_parquet(PUB / "uncharted_385_candles.parquet")
    d["day"] = pd.to_datetime(d["t"], unit="ms").dt.normalize()
    f = pd.read_parquet(PUB / "hl_funding.parquet")
    f["day"] = pd.to_datetime(f["time"], unit="ms").dt.normalize()
    rows = []
    for coin, sp, hd, ld, unl, note in EVENTS:
        g = d[d["coin"] == coin].set_index("day").sort_index()
        hd, ld = pd.Timestamp(hd), pd.Timestamp(ld)
        ph = float(g.loc[g.index >= hd, "c"].iloc[0])
        pl = float(g.loc[g.index <= ld, "c"].iloc[-1])
        mx = float(g.loc[hd:ld, "h"].max())
        fund = float(f[(f["coin"] == coin) & (f["day"] >= hd) & (f["day"] < ld)]["rate"].sum()) if coin in set(f["coin"]) else 0.0
        tokens = ALLOC / sp
        tu = tokens * unl
        # 750 full hedge on unlocked tokens; locked tokens valued at launch close
        hedge_px = ph * (1 - TAKER)
        g750 = tu * hedge_px * (1 + fund) + (tokens - tu) * pl - ALLOC
        coll750 = tu * ph * (mx / ph)  # collateral to survive the max run-up (no leverage credit)
        # 751 no hedge, sell unlocked at launch close (taker), locked valued at launch
        g751 = tu * pl * (1 - TAKER) + (tokens - tu) * pl - ALLOC
        # 752 cost-lock: short h tokens so that h * ph = 1.5 * ALLOC (capped at unlocked tokens)
        h = min(tu, 1.5 * ALLOC / ph)
        g752 = h * hedge_px * (1 + fund) + (tu - h) * pl * (1 - TAKER) + (tokens - tu) * pl - ALLOC
        coll752 = h * mx
        locked = (tokens - tu) * pl  # locked tokens marked at launch close (not sellable or hedgeable then)
        rows.append(dict(locked=locked, coin=coin, sale=sp, hedge_day=hd.date(), hedge_px=ph, launch=ld.date(), launch_px=pl, unlocked=unl,
                         max_runup=mx / ph - 1, funding=fund, g750=g750, coll750=coll750, g751=g751, g752=g752, coll752=coll752, note=note))
    r = pd.DataFrame(rows)
    pd.set_option("display.width", 250)
    print("Per $1,000 of sale allocation (USD gain; collateral = USD needed to hold the short through the worst run-up before launch)\n")
    for _, x in r.iterrows():
        print(f"{x['coin']:<5} sale ${x['sale']:<7} hedge {x['hedge_day']} @ {x['hedge_px']:.5g} (x{x['hedge_px'] / x['sale']:.2f}) | launch {x['launch']} "
              f"@ {x['launch_px']:.5g} (x{x['launch_px'] / x['sale']:.2f}) | unlocked {x['unlocked']:.0%} | run-up after hedge {x['max_runup']:+.0%} | funding {x['funding']:+.2%}")
        print(f"      #750 full hedge ${x['g750']:+,.0f} (collateral ${x['coll750']:,.0f}) | #751 sell at launch ${x['g751']:+,.0f} | "
              f"#752 cost-lock ${x['g752']:+,.0f} (collateral ${x['coll752']:,.0f})  [{x['note']}]")
        if x["locked"] > 0:
            print(f"      of which locked tokens marked at launch: ${x['locked']:,.0f} (not sellable at launch)")
    print()
    for k in ("g750", "g751", "g752"):
        r[k + "c"] = r[k] - r["locked"]  # conservative: locked tokens valued at zero
    for k, lab in (("g750", "#750 full hedge"), ("g751", "#751 sell at launch"), ("g752", "#752 cost-lock hedge")):
        print(f"{lab}: events {len(r)}, all positive {bool((r[k] > 0).all())}, median ${r[k].median():+,.0f}, mean ${r[k].mean():+,.0f}, "
              f"worst ${r[k].min():+,.0f} per $1,000 | locked tokens at zero: median ${r[k + 'c'].median():+,.0f}, worst ${r[k + 'c'].min():+,.0f}")
    print(f"collateral median: #750 ${r['coll750'].median():,.0f}, #752 ${r['coll752'].median():,.0f} per $1,000 allocation")
    ok = any(bool((r[k + "c"] > 0).all()) and r[k + "c"].median() >= 500 for k in ("g750", "g752")) and r["coll752"].median() <= 2 * ALLOC
    print("(Stage 1 bar judged on the conservative figures: locked tokens valued at zero)")
    print(f"\nStage 1 (historical economics): {'WORTH PURSUING -> Stage 2 forward paper on the next 3 qualifying sales' if ok else 'NOT WORTH PURSUING'}")
    ex = r[r["coin"] != "MON"].drop_duplicates("coin", keep="last")
    print("\nIllustration only (not a forecast): if a Malaysian buyer got $X per sale in the 4 non-Coinbase sales of 2025 (WLFI at $0.05):")
    for alloc in (1000, 2500, 5000):
        print(f"   ${alloc:,} per sale: #752 ${ex['g752c'].sum() * alloc / ALLOC:,.0f} for 2025; #751 ${ex['g751c'].sum() * alloc / ALLOC:,.0f} (locked tokens at zero)")


if __name__ == "__main__":
    main()
