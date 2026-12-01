"""#520 durability by year (docs/PREREG_529_EXECUTOR_20261201.md v3c): bid at the #522 level, exit the same day's close,
harsh fills, $15K pot; bad year = n >= 20 and mean < -1%.

    uv run python -m scripts.durability_520_20261201 | tee docs/jx_runs/durability_520_20261201.txt
"""
import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK


def fills520(cd, costs, through=0.02, cmult=3.0):
    mk, tk = costs
    out = []
    for coin, g in cd.groupby("coin"):
        g = g.sort_values("day").reset_index(drop=True)
        if len(g) < 32:
            continue
        prev = g["c"].shift()
        x = (4 * g["c"].pct_change().rolling(30).std().shift()).clip(0.05, 0.30)
        lvl = prev * (1 - x)
        ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & x.notna() & prev.notna()
        hit = ok & (g["l"] <= lvl * (1 - through))
        for i in np.flatnonzero(hit.to_numpy()):
            r = g.iloc[i]
            px = min(float(lvl.iloc[i]), float(r["o"]))
            if px > 0:
                out.append({"coin": coin, "day": r["day"], "ret": float(r["c"]) / px - 1 - cmult * (mk + tk),
                            "size": min(WK.CAP_FILL, WK.VOL_SHARE * float(r["usdvol"]))})
    return pd.DataFrame(out)


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    hl = WK.load_hl("uncharted_385_candles", "coin")
    for name, d, costs, lo, hi in (("Hyperliquid", hl, R9.HL_COST, R9.LO, R9.HI),
                                   ("Binance USD-M", bn, D1.BN, pd.Timestamp("2020-01-01", tz="UTC"), R9.HI)):
        f = fills520(d, costs)
        f = D1.pot(f[(f["day"] >= lo) & (f["day"] <= hi)].copy())
        g = f.groupby(f["day"].dt.year).agg(mean=("ret", "mean"), n=("ret", "size"), usd=("pnl", "sum"))
        bad = [int(y) for y, r in g.iterrows() if r["n"] >= 20 and r["mean"] < -0.01]
        print(f"{name} #520: " + ", ".join(f"{y} {r['mean']:+.2%} ({int(r['n'])}, ${r['usd']:,.0f})" for y, r in g.iterrows()))
        print(f"   bad years {bad or 'none'} -> {'NOT DURABLE' if bad else 'durable on this path'}")


if __name__ == "__main__":
    main()
