"""#522 regime vs structural decay (Part A) and #800 bear filter (Part B): docs/PREREG_522_REGIME_20261201.md.

    uv run python -m scripts.regime_522_20261201 | tee docs/jx_runs/regime_522_20261201.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_d4_20261128 as D4
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK
import scripts.start_risk_529_20261129 as SR

THR, CM = 0.02, 3.0
T = lambda s: pd.Timestamp(s, tz="UTC")  # noqa: E731


def regime(btc: pd.Series) -> pd.Series:
    """BTC 90-day return as of the PREVIOUS close: bull > +20%, bear < -20%, else flat (D1's definition, shifted a day)."""
    b = btc.sort_index()
    r = (b / b.shift(90) - 1).shift(1)
    return r.apply(lambda x: "n/a" if pd.isna(x) else ("bull" if x > 0.2 else ("bear" if x < -0.2 else "flat")))


def fills522(cd, costs, reg):
    """#522 fills (harsh), with depth and regime; plus eligible coin-days per day and regime (for the fill rate)."""
    mk, tk = costs
    out, elig = [], []
    for coin, g in cd.groupby("coin"):
        g = g.sort_values("day").reset_index(drop=True)
        if len(g) < 32:
            continue
        prev = g["c"].shift()
        x = (4 * g["c"].pct_change().rolling(30).std().shift()).clip(0.05, 0.30)
        lvl = prev * (1 - x)
        ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & x.notna() & prev.notna()
        elig.append(g.loc[ok, ["day"]])
        hit = ok & (g["l"] <= lvl * (1 - THR))
        for i in np.flatnonzero(hit.to_numpy()):
            if i + 1 >= len(g):
                continue
            r = g.iloc[i]
            px = min(float(lvl.iloc[i]), float(r["o"]))
            if px <= 0:
                continue
            out.append({"coin": coin, "day": r["day"], "ret": float(g["c"].iloc[i + 1]) / px - 1 - CM * (mk + tk),
                        "size": min(WK.CAP_FILL, WK.VOL_SHARE * float(r["usdvol"])),
                        "depth": 1 - float(r["l"]) / float(lvl.iloc[i])})
    f = pd.DataFrame(out)
    e = pd.concat(elig, ignore_index=True)
    f["reg"] = f["day"].map(reg).fillna("n/a")
    e["reg"] = e["day"].map(reg).fillna("n/a")
    return f, e


def tstat(r):
    return r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan


def bad_years(f):
    g = f.groupby(f["day"].dt.year)["ret"].agg(["mean", "size"])
    return [int(y) for y, r in g.iterrows() if r["size"] >= 20 and r["mean"] < -0.01], g


def yrs(lo, hi):
    return ((hi - lo).days + 1) / 365.25


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    hl = WK.load_hl("uncharted_385_candles", "coin")
    sp, spot_btc = D4.load()
    perp_btc = bn[bn["coin"] == "BTCUSDT"].set_index("day")["c"]
    paths = {
        "Binance perps": (bn, D1.BN, regime(perp_btc), T("2020-01-01"), R9.HI),
        "Binance spot (held out)": (sp, D4.SPOT, regime(spot_btc), T("2018-01-01"), T("2019-12-31")),
        "Hyperliquid": (hl, R9.HL_COST, regime(perp_btc), R9.LO, R9.HI),
    }
    books = {}
    print("PART A1: #522 (harsh) by regime of the previous close (BTC 90-day: bull > +20%, bear < -20%)")
    worst_is_bear = 0
    a1 = {}
    for name, (d, costs, reg, lo, hi) in paths.items():
        f, e = fills522(d, costs, reg)
        f = f[(f["day"] >= lo) & (f["day"] <= hi)].copy()
        e = e[(e["day"] >= lo) & (e["day"] <= hi)]
        f = D1.pot(f)
        books[name] = (f, e, lo, hi)
        days = e.drop_duplicates("day").groupby("reg").size()
        print(f"\n{name} {lo.date()}..{hi.date()}: fills {len(f)}")
        means = {}
        for rg in ("bull", "flat", "bear", "n/a"):
            x = f[f["reg"] == rg]
            if x.empty:
                continue
            means[rg] = x["ret"].mean()
            nd = int(days.get(rg, 0))
            print(f"   {rg:4s}: fills {len(x):5d}, mean {x['ret'].mean():+.2%} (t {tstat(x['ret']):.2f}), "
                  f"P&L ${x['pnl'].sum():,.0f} over {nd} days (${x['pnl'].sum() / max(nd, 1) * 365.25:,.0f} per regime-year)")
        core = {k: v for k, v in means.items() if k != "n/a"}
        if core and min(core, key=core.get) == "bear":
            worst_is_bear += 1
        a1[name] = means
    pm = a1["Binance perps"]
    regime_explains = (pm.get("bear", 1) < 0 and pm.get("bull", -1) > 0 and pm.get("flat", -1) > 0 and worst_is_bear >= 2)
    print(f"\nA1 reading: bear is the worst regime on {worst_is_bear} of 3 paths; Binance perps bear {pm.get('bear', np.nan):+.2%}, "
          f"bull {pm.get('bull', np.nan):+.2%}, flat {pm.get('flat', np.nan):+.2%} -> REGIME EXPLAINS IT: {'YES' if regime_explains else 'NO'}")

    print("\nPART A2: non-bear days only, by half-year (structural decay?)")
    decay = None
    for name in ("Binance perps", "Hyperliquid"):
        f, e, lo, hi = books[name]
        fn, en = f[f["reg"] != "bear"].copy(), e[e["reg"] != "bear"].copy()
        hy = lambda s: s.dt.year.astype(str) + np.where(s.dt.month <= 6, "H1", "H2")  # noqa: E731
        fn["hy"], en["hy"] = hy(fn["day"]), hy(en["day"])
        rows = []
        for h, x in fn.groupby("hy"):
            ne = int((en["hy"] == h).sum())
            rows.append({"half": h, "fills": len(x), "rate": 1000 * len(x) / max(ne, 1), "mean": x["ret"].mean(),
                         "depth": x["depth"].median(), "pnl": x["pnl"].sum()})
        t = pd.DataFrame(rows)
        print(f"\n{name}:")
        for r in t.itertuples():
            print(f"   {r.half}: fills {r.fills:4d}, per 1,000 eligible coin-days {r.rate:5.1f}, mean {r.mean:+.2%}, "
                  f"median depth {r.depth:.1%}, P&L ${r.pnl:,.0f}")
        slope = np.polyfit(np.arange(len(t)), t["mean"].to_numpy(), 1)[0] if len(t) > 2 else np.nan
        print(f"   slope of the half-year mean: {slope:+.3%} per half-year")
        if name == "Binance perps":
            early, late = fn[fn["day"] < T("2025-01-01")], fn[fn["day"] >= T("2025-01-01")]
            ee, el = en[en["day"] < T("2025-01-01")], en[en["day"] >= T("2025-01-01")]
            r_e, r_l = 1000 * len(early) / len(ee), 1000 * len(late) / len(el)
            decay = slope < 0 and late["ret"].mean() < 0.5 * early["ret"].mean() and r_l < r_e
            print(f"   2020-24 non-bear: mean {early['ret'].mean():+.2%}, rate {r_e:.1f}; 2025-26: mean {late['ret'].mean():+.2%}, "
                  f"rate {r_l:.1f} -> STRUCTURAL DECAY: {'YES' if decay else 'NO'}")

    print("\nPART B: #800 = #522 with no bids while the regime is bear")
    sp_f = books["Binance spot (held out)"][0]
    filt = sp_f[sp_f["reg"] != "bear"]
    bad_s, g = bad_years(filt)
    print(f"Stage 1 (spot 2018-19, unseen): unfiltered mean {sp_f['ret'].mean():+.2%} (n {len(sp_f)}); filtered mean "
          f"{filt['ret'].mean():+.2%} (n {len(filt)}); by year " + ", ".join(f"{y} {r['mean']:+.2%} ({int(r['size'])})" for y, r in g.iterrows()))
    if filt["ret"].mean() <= 0 or bad_s:
        print(f"VERDICT #800 KILL at Stage 1 (mean <= 0 or bad years {bad_s})")
        return
    ok, notes = True, []
    for name, (f, e, lo, hi) in books.items():
        x = D1.pot(f[f["reg"] != "bear"].drop(columns=["pnl"]).copy())
        b, gy = bad_years(x)
        usd = x["pnl"].sum() / yrs(lo, hi)
        unf = f["pnl"].sum() / yrs(lo, hi)
        print(f"   {name}: filtered ${usd:,.0f}/yr (unfiltered ${unf:,.0f}/yr), fills {len(x)}, mean {x['ret'].mean():+.2%}; by year "
              + ", ".join(f"{y} {r['mean']:+.2%} ({int(r['size'])})" for y, r in gy.iterrows()) + f"; bad years {b or 'none'}")
        if b:
            ok = False
            notes.append(f"bad years on {name} {b}")
        if name == "Hyperliquid" and usd < 5000:
            ok = False
            notes.append(f"HL ${usd:,.0f}/yr < $5,000")
        if name == "Binance perps":
            daily = x.groupby("day")["pnl"].sum()
            daily.index = pd.DatetimeIndex(daily.index)
            full = daily.reindex(pd.date_range(lo, hi, freq="D", tz="UTC"), fill_value=0.0)
            s = SR.starts(full, lo, hi)
            p10, worst = s["deepest"].quantile(0.10), s["deepest"].min()
            late = x[x["day"] >= T("2025-01-01")]["pnl"].sum()
            print(f"      start risk: 1-in-10 deepest ${p10:,.0f}, worst ${worst:,.0f}, 12-month losing {(s['y1'] < 0).mean():.0%}; "
                  f"2025-26 together ${late:,.0f}")
            if p10 < -7500 or worst < -15000:
                ok = False
                notes.append(f"start risk 1-in-10 ${p10:,.0f} / worst ${worst:,.0f}")
            if late <= 0:
                ok = False
                notes.append(f"Binance 2025-26 ${late:,.0f}")
    print(f"VERDICT #800 {'PASS (forward test only: in-sample design)' if ok else 'FAIL: ' + '; '.join(notes)}")


if __name__ == "__main__":
    main()
