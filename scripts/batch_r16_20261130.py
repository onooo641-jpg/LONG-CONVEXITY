"""Batch R16 #783: minute-level reality of NF50's WOO X and Bitfinex #529 fills (docs/PREREG_BATCH_R16_20261130.md).

    uv run python -m scripts.batch_r16_20261130 --sample
    uv run python -m scripts.batch_r16_20261130 | tee docs/jx_runs/batch_r16_20261130.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_nf14_20261128 as B14
import scripts.batch_nf50_20261130 as N
import scripts.batch_wk_20261128 as WK

VENUES = ("woo", "bitfinex")
THR, CM = 0.02, 3.0
SAMPLE = WK.PUB / "batchr16_sample.csv"
MIN = WK.PUB / "batchr16_minutes.parquet"


def fills_px(cd, kind):
    """R1._fills logic (harsh) with the fill price kept."""
    mk, tk = N.COSTS
    out = []
    for coin, g in cd.groupby("coin"):
        g = g.sort_values("day").reset_index(drop=True)
        if len(g) < 32:
            continue
        prev = g["c"].shift()
        if kind == "389":
            lvl, hold = prev * 0.85, 0
            ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & prev.notna()
        else:
            x = (4 * g["c"].pct_change().rolling(30).std().shift()).clip(0.05, 0.30)
            lvl, hold = prev * (1 - x), 1
            ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & x.notna() & prev.notna()
        hit = ok & (g["l"] <= lvl * (1 - THR))
        for i in np.flatnonzero(hit.to_numpy()):
            j = i + hold
            if j >= len(g):
                continue
            r = g.iloc[i]
            px = min(float(lvl.iloc[i]), float(r["o"]))
            if px > 0:
                out.append({"coin": coin, "day": r["day"], "px": px, "vlow": float(r["l"]),
                            "ret": float(g["c"].iloc[j]) / px - 1 - CM * (mk + tk), "size": min(WK.CAP_FILL, WK.VOL_SHARE * float(r["usdvol"]))})
    return pd.DataFrame(out)


def stage2(v, d, hlow):
    lo = d["day"].min()
    mid = lo + (N.HI - lo) / 2
    f = D1.combined(fills_px(d, "389"), fills_px(d, "522"))
    f = D1.pot(f[(f["day"] >= mid) & (f["day"] <= N.HI)].copy())
    hk = [float(hlow.get((N.vnorm(v, c), dy), np.nan)) for c, dy in zip(f["coin"], f["day"])]
    f["grp"] = np.where(np.isnan(hk), "not on HL", np.where(np.array(hk) <= f["vlow"] * 1.05, "HL-confirmed", "venue-only"))
    return f.assign(venue=v), mid


def main():
    hl = WK.load_hl("uncharted_385_candles", "coin")
    hlow = hl.assign(k=hl["coin"].map(B14.norm)).drop_duplicates(["k", "day"]).set_index(["k", "day"])["l"]
    fr = N.frames()
    if "--sample" in sys.argv:
        out = []
        for v in VENUES:
            f, _ = stage2(v, fr[v], hlow)
            for _, g in f.groupby("grp"):
                out.append(g.sample(n=min(150, len(g)), random_state=1))
        s = pd.concat(out, ignore_index=True)
        s["day"] = s["day"].dt.strftime("%Y-%m-%d")
        s = s.rename(columns={"vlow": "vlow_day"})
        s[["venue", "coin", "day", "px", "vlow_day", "size", "grp", "ret", "pnl"]].to_csv(SAMPLE, index=False)
        print(f"wrote {SAMPLE.name}: {len(s)} fills; {s.groupby(['venue', 'grp']).size().to_dict()}")
        return
    m = pd.read_parquet(MIN)
    w = WK.PUB / "batchr16_minutes_woo.parquet"
    if w.exists():  # addendum 1: WOO X re-fetched with backward paging replaces the capped first fetch
        m = pd.concat([m[m["venue"] != "woo"], pd.read_parquet(w)], ignore_index=True)
    s = pd.read_csv(SAMPLE).merge(m, on=["venue", "coin", "day"], how="left")
    yrs = {}
    for v in VENUES:
        f, mid = stage2(v, fr[v], hlow)
        yrs[v] = ((N.HI - mid).days + 1) / 365.25
        full = f
        x = s[s["venue"] == v]
        # addendum 1: WOO X needs >= 1300 minutes; Bitfinex candles exist only for minutes with trades, so a day is complete
        # when the response was not truncated (< 1440 rows) and not empty
        need = (x["minutes"].fillna(0) >= 1300) if v == "woo" else x["minutes"].fillna(0).between(1, 1439)
        ok = x[need].copy()
        ok["real"] = ok["vol_below_usd"] >= 10 * ok["size"]
        print(f"{v}: sample {len(x)}; complete minute data {len(ok)}; partial/missing {len(x) - len(ok)}")
        if ok.empty:
            print("   VERDICT NOT TESTABLE (no minute data)\n")
            continue
        print(f"   minute low vs daily low: median gap {np.nanmedian(ok['min_low'] / ok['vlow_day'] - 1):+.2%}; "
              f"real {ok['real'].mean():.0%}; median USD at/below fill ${ok['vol_below_usd'].median():,.0f}; median minutes through {ok['minutes_through'].median():.0f}")
        share_num = share_den = 0.0
        for grp, g in ok.groupby("grp"):
            w = (full["grp"] == grp).sum() / max(len(g), 1)  # weight each sampled fill by its group's count in the full set
            share_num += w * g.loc[g["real"], "pnl"].sum()
            share_den += w * g["pnl"].sum()
            r, nr = g[g["real"]], g[~g["real"]]
            print(f"   {grp}: n {len(g)}, real {g['real'].mean():.0%}; real mean {r['ret'].mean():+.2%} (n {len(r)}); not-real mean "
                  f"{nr['ret'].mean() if len(nr) else float('nan'):+.2%} (n {len(nr)})")
        share = share_num / share_den if share_den else float("nan")
        usd = full["pnl"].sum() / yrs[v]
        scaled = usd * share
        hc = ok[(ok["grp"] == "HL-confirmed") & ok["real"]]
        good = ok["real"].mean() >= 0.75 and scaled >= 3000 and len(hc) and hc["ret"].mean() > 0
        print(f"   scaled: Stage 2 harsh ${usd:,.0f}/yr x real-fill P&L share {share:.0%} = ${scaled:,.0f}/yr")
        print(f"   VERDICT {'FILLS ARE REAL' if good else 'NOT CONFIRMED'}\n")


if __name__ == "__main__":
    main()
