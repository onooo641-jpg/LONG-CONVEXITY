"""Batch NF50 #782: #529 on Kraken Futures, Bitfinex and WOO X perps (docs/PREREG_BATCH_NF50_20261130.md).

    uv run python -m scripts.batch_nf50_20261130 | tee docs/jx_runs/batch_nf50_20261130.txt
"""
from __future__ import annotations

import json
import re

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_nf14_20261128 as B14
import scripts.batch_r1_20261128 as R1
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK

HI = WK.T("2026-10-31")
COSTS = R9.VENUE_COST


def vnorm(venue, s):
    s = str(s).upper()
    if venue == "kraken":
        s = re.sub(r"^PF_", "", s).replace("XBT", "BTC")
    elif venue == "bitfinex":
        s = s.split("F0:")[0]
    elif venue == "woo":
        s = re.sub(r"^PERP_|_USDT$", "", s)
    return B14.norm(s)


def frames():
    d = pd.read_parquet(WK.PUB / "batchnf50_1d.parquet")
    d["day"] = pd.to_datetime(d["t"], unit="s", utc=True).dt.normalize()
    if "v_usd" not in d:
        d["v_usd"] = np.nan
    d["usdvol"] = np.where(d["venue"].eq("woo") & d["v_usd"].gt(0), d["v_usd"], d["v_base"] * d["c"])
    out = {}
    for v, g in d.groupby("venue"):
        g = g[(g["c"] > 0) & (g["l"] > 0) & (g["day"] <= HI)].drop_duplicates(["coin", "day"]).sort_values(["coin", "day"])
        out[v] = g.reset_index(drop=True)
    return out


def book(d, thr, cm):
    return D1.combined(R1._fills(d, "389", COSTS, thr, cm), R1._fills(d, "522", COSTS, thr, cm))


def stats(f, lo, hi):
    g = f[(f["day"] >= lo) & (f["day"] < hi)]
    if g.empty:
        return {"n": 0}
    g = D1.pot(g.copy())
    r, yrs = g["ret"], max((hi - lo).days, 1) / 365.25
    daily = g.groupby("day")["pnl"].sum().sort_values()
    return {"n": len(g), "m": r.mean(), "t": r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan,
            "usd": g["pnl"].sum() / yrs, "ex1": daily.iloc[:-1].sum() / yrs, "g": g}


def main():
    s0 = json.loads((WK.PUB / "batchnf50_stage0b.json").read_text())
    print("Stage 0b:", json.dumps({k: v for k, v in s0.items() if k in ("sc_exact", "counts")}))
    for k in ("bitfinex_terms", "bitfinex_terms2", "woo_terms2", "woo_terms3"):
        v = s0.get(k, {})
        print(f"   {k}: HTTP {v.get('status')}, text {v.get('len')}, Malaysia mentions {len(v.get('malaysia') or [])}, "
              f"restricted-list passages {len(v.get('restricted') or [])}")
    hl = WK.load_hl("uncharted_385_candles", "coin")
    hlow = hl.assign(k=hl["coin"].map(B14.norm)).drop_duplicates(["k", "day"]).set_index(["k", "day"])["l"]
    for v, d in frames().items():
        lo = d["day"].min()
        mid = lo + (HI - lo) / 2
        b, s = book(d, 0.005, 1.0), book(d, 0.02, 3.0)
        a1, a2, b2 = stats(s, lo, mid), stats(s, mid, HI + pd.Timedelta(days=1)), stats(b, mid, HI + pd.Timedelta(days=1))
        print(f"\n{v}: {d['coin'].nunique()} perps, {lo.date()}..{d['day'].max().date()}; Stage 2 from {mid.date()}")
        fm = lambda x: (f"fills {x['n']}, mean {x['m']:+.2%} (t {x['t']:.2f}), ${x['usd']:,.0f}/yr, without best day ${x['ex1']:,.0f}/yr"  # noqa: E731
                        if x.get("n") else "no fills")
        print(f"   Stage 1 harsh: {fm(a1)}\n   Stage 2 harsh: {fm(a2)}\n   Stage 2 base:  {fm(b2)}")
        conf_ok, bad = False, []
        if a2.get("n"):
            g = a2["g"].copy()
            dv = d.set_index(["coin", "day"])["l"]
            g["vlow"] = [float(dv.get((c, dy), np.nan)) for c, dy in zip(g["coin"], g["day"])]
            g["hl_low"] = [float(hlow.get((vnorm(v, c), dy), np.nan)) for c, dy in zip(g["coin"], g["day"])]
            g["grp"] = np.where(g["hl_low"].isna(), "not on HL", np.where(g["hl_low"] <= g["vlow"] * 1.05, "HL-confirmed", "venue-only"))
            for k, x in g.groupby("grp"):
                print(f"   Stage 2 harsh {k}: n {len(x)}, mean {x['ret'].mean():+.2%}, P&L ${x['pnl'].sum():,.0f}")
            c = g[g["grp"] == "HL-confirmed"]
            conf_ok = len(c) >= 30 and c["ret"].mean() > 0
        allh = D1.pot(s[(s["day"] >= lo) & (s["day"] <= HI)].copy())
        for y, x in allh.groupby(pd.to_datetime(allh["day"]).dt.year):
            if len(x) >= 20 and x["ret"].mean() < -0.01:
                bad.append(int(y))
        if a1.get("n", 0) >= 30 and a1["m"] <= 0:
            verdict = "KILL (Stage 1)"
        else:
            ok = (a2.get("n", 0) >= 30 and a2["m"] >= 0.003 and a2["t"] >= 2 and a2["usd"] >= 3000 and a2["ex1"] > 0
                  and b2.get("usd", 0) > 0 and a2["usd"] >= 0.5 * b2["usd"] and conf_ok and not bad)
            verdict = "PASS (forward log + minute check next)" if ok else (f"FAIL (bad years {bad})" if bad else "FAIL")
        print(f"   VERDICT {verdict} (terms/eligibility per Stage 0)")


if __name__ == "__main__":
    main()
