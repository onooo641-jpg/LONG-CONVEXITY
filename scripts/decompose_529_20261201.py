"""#529 decomposed into its executable parts, per year, harsh fills, $15K pot (docs/PREREG_529_EXECUTOR_20261201.md v3b):
#522 fills; #389-only fills (coin-days where #522 did not fill: executable); #389 deep-day fills (dropped by the engine merge).

    uv run python -m scripts.decompose_529_20261201 | tee docs/jx_runs/decompose_529_20261201.txt
"""
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_r1_20261128 as R1
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK


def parts(d, costs):
    a, b = R1._fills(d, "389", costs, 0.02, 3.0), R1._fills(d, "522", costs, 0.02, 3.0)
    k = set(zip(b["coin"], b["day"]))
    deep = pd.Series([(c, x) in k for c, x in zip(a["coin"], a["day"])], index=a.index, dtype=bool)
    return {"#522": b, "#389-only": a[~deep], "#389 deep-day": a[deep], "merged (engine)": D1.combined(a, b),
            "both, every lot (live v2)": pd.concat([a, b], ignore_index=True)}


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    hl = WK.load_hl("uncharted_385_candles", "coin")
    for name, d, costs, lo, hi in (("Hyperliquid", hl, R9.HL_COST, R9.LO, R9.HI),
                                   ("Binance USD-M", bn, D1.BN, pd.Timestamp("2020-01-01", tz="UTC"), R9.HI)):
        print(f"\n{name} {lo.date()}..{hi.date()}: $ per calendar year (each book pot-scaled on its own; mean net per fill)")
        rows = []
        for lab, f in parts(d, costs).items():
            f = f[(f["day"] >= lo) & (f["day"] <= hi)]
            g = D1.pot(f.copy())
            y = g.groupby(g["day"].dt.year)["pnl"].sum()
            rows.append(pd.Series({**{str(k): v for k, v in y.items()}, "fills": len(g), "mean": g["ret"].mean()}, name=lab))
        t = pd.DataFrame(rows)
        yrs = [c for c in t.columns if c.isdigit()]
        print(t[yrs].map(lambda v: f"${v:,.0f}").to_string())
        print(t[["fills", "mean"]].assign(mean=lambda x: x["mean"].map(lambda v: f"{v:+.2%}"),
                                          fills=lambda x: x["fills"].astype(int)).to_string())



def bad_years():
    """The batches' durability rule: a year with >= 20 fills and mean net < -1% is a bad year."""
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    hl = WK.load_hl("uncharted_385_candles", "coin")
    print("\nExecutable books, mean net per fill by year (n); bad year = n >= 20 and mean < -1%")
    for name, d, costs, lo, hi in (("Hyperliquid", hl, R9.HL_COST, R9.LO, R9.HI),
                                   ("Binance USD-M", bn, D1.BN, pd.Timestamp("2020-01-01", tz="UTC"), R9.HI)):
        p = parts(d, costs)
        p["#389 alone"] = pd.concat([p["#389-only"], p["#389 deep-day"]], ignore_index=True)
        for lab in ("#522", "#389 alone", "both, every lot (live v2)"):
            f = p[lab]
            f = f[(f["day"] >= lo) & (f["day"] <= hi)]
            g = f.groupby(f["day"].dt.year)["ret"].agg(["mean", "size"])
            bad = [int(y) for y, r in g.iterrows() if r["size"] >= 20 and r["mean"] < -0.01]
            print(f"   {name} {lab}: " + ", ".join(f"{y} {r['mean']:+.2%} ({int(r['size'])})" for y, r in g.iterrows())
                  + f"  -> bad years {bad or 'none'}")


if __name__ == "__main__":
    main()
    bad_years()
