"""Batch R9 #767-#770: harsh-fill robustness of the #529 add-ons and the combined book (docs/PREREG_BATCH_R9_20261129.md).

    uv run python -m scripts.batch_r9_20261129 | tee docs/jx_runs/batch_r9_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_nf14_20261128 as B14
import scripts.batch_nf15_20261128 as B15
import scripts.batch_nf35_20261128 as N35
import scripts.batch_r1_20261128 as R1
import scripts.batch_wk_20261128 as WK

T = WK.T
LO, HI = T("2024-02-01"), T("2026-10-31")
VENUE_COST = (0.0002, 0.0005)
HL_COST = (0.00015, 0.00045)


def yrs(lo, hi):
    return ((hi - lo).days + 1) / 365.25


def paradex_daily():
    a = pd.read_parquet(B15.PUB / "batchr5_paradex_1h.parquet")
    b = pd.read_parquet(B15.PUB / "batchnf23_paradex_1h.parquet")
    h = pd.concat([a, b], ignore_index=True).drop_duplicates(["coin", "t"])
    h = h.assign(v_usd=h["v_usd"] / h["c"]).sort_values(["coin", "t"])
    h["day"] = pd.to_datetime(h["t"], unit="ms", utc=True).dt.normalize()
    d = h.groupby(["coin", "day"]).agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), v_usd=("v_usd", "sum")).reset_index()
    return d[(d["c"] > 0) & (d["l"] > 0)].sort_values(["coin", "day"]).reset_index(drop=True).assign(venue="paradex")


def r767():
    d = paradex_daily()
    out = {}
    for lab, thr, cm in (("base", 0.005, 0.0), ("S5", 0.02, 3.0)):
        B14.THROUGH = thr
        B14.MK, B14.TK = (0.0, 0.0) if cm == 0 else (0.0002, 0.0005)
        f = B14.pnl(B14.wick(d, "vol", cm if cm else 1.0))
        f = f[(f["day"] >= LO) & (f["day"] <= HI)]
        out[lab] = f
        print(f"   {lab}: fills {len(f)}, mean {f['ret'].mean():+.2%}, ${f['pnl'].sum() / yrs(LO, HI):,.0f}/yr")
    B14.THROUGH, B14.MK, B14.TK = 0.005, 0.0002, 0.0005
    return out


def fills683(g, thr, cost):
    out = []
    for coin, s in g.groupby("coin"):
        s = s.sort_values("ts").reset_index(drop=True)
        if s["ts"].iloc[0] < T("2023-06-01"):
            continue
        end = s["ts"].iloc[0] + pd.Timedelta(hours=72)
        prevc = s["c"].ffill().shift()
        for i in range(1, len(s)):
            if s["ts"].iloc[i] >= end:
                break
            if not (s["h"].iloc[i] > s["l"].iloc[i] and s["v_usd"].iloc[i] >= B15.MINVOL):
                continue
            bid = prevc.iloc[i] * 0.92
            if not (pd.notna(bid) and s["l"].iloc[i] <= bid * (1 - thr)):
                continue
            px = min(bid, s["o"].iloc[i]) if pd.notna(s["o"].iloc[i]) else bid
            xc = s["c"].iloc[i]
            if px > 0 and xc > 0:
                out.append({"day": s["ts"].iloc[i].normalize(), "coin": coin, "ret": xc / px - 1 - cost,
                            "size": min(B15.CAP, B15.SHARE * s["v_usd"].iloc[i])})
    f = pd.DataFrame(out)
    if len(f):
        f["pnl"] = f["size"] * f["ret"]
    return f


def r768():
    bn = pd.read_parquet(B15.PUB / "batchr3_binance_new_1h.parquet")
    g = B15.prep(bn.assign(t=bn["t"].astype("int64")))
    out = {}
    for lab, thr, cost in (("base", 0.002, 0.0007), ("harsh", 0.01, 0.0021)):
        f = fills683(g, thr, cost)
        out[lab] = f
        lo, hi = T("2023-06-01"), T("2026-10-31")
        print(f"   {lab}: fills {len(f)}, mean {f['ret'].mean():+.2%}, ${f['pnl'].sum() / yrs(lo, hi):,.0f}/yr")
    return out


def f529(d, costs, thr, cm):
    f = D1.combined(R1._fills(d, "389", costs, thr, cm), R1._fills(d, "522", costs, thr, cm))
    return D1.pot(f[(f["day"] >= LO) & (f["day"] <= HI)].copy())


def verdict(base, s5):
    ub, us = base["pnl"].sum(), s5["pnl"].sum()
    ok = bool(len(s5) and s5["ret"].mean() > 0 and us >= 0.5 * ub)
    return f"{'ROBUST' if ok else 'NOT ROBUST'} (S5 ${us / yrs(LO, HI):,.0f}/yr = {us / ub:.0%} of base)" if ub > 0 else "base <= 0"


def monthly(f):
    if f is None or not len(f):
        return pd.Series(dtype=float)
    return f.groupby(pd.to_datetime(f["day"]).dt.tz_localize(None).dt.to_period("M"))["pnl"].sum()


def main():
    print("#767 #636 Paradex wick bids (2024-02..2026-10)")
    p = r767()
    print(f"   VERDICT {verdict(p['base'], p['S5'])}\n")
    print("#768 #683 Binance new-listing first-72h hourly bids (listings 2023-06..2026-10)")
    n = r768()
    nb, nh = n["base"], n["harsh"]
    ok = bool(len(nh) and nh["ret"].mean() > 0 and nh["pnl"].sum() >= 0.5 * nb["pnl"].sum())
    print(f"   VERDICT {'ROBUST' if ok else 'NOT ROBUST'} (harsh = {nh['pnl'].sum() / nb['pnl'].sum():.0%} of base)\n")
    hl = WK.load_hl("uncharted_385_candles", "coin")
    v = N35.venues()
    books = {"HL #529": (f529(hl, HL_COST, 0.005, 1.0), f529(hl, HL_COST, 0.02, 3.0))}
    print("#769 #529 rule on dYdX and Aster vs HL #529 (2024-02..2026-10)")
    for name in ("dydx", "aster"):
        b, s = f529(v[name], VENUE_COST, 0.005, 1.0), f529(v[name], VENUE_COST, 0.02, 3.0)
        books[f"{name} #529"] = (b, s)
        print(f"   {name}: base fills {len(b)}, mean {b['ret'].mean():+.2%}, ${b['pnl'].sum() / yrs(LO, HI):,.0f}/yr | "
              f"S5 fills {len(s)}, mean {s['ret'].mean():+.2%} -> {verdict(b, s)}")
    hb = books["HL #529"][0]
    dl = lambda f: f.groupby(pd.to_datetime(f["day"]).dt.tz_localize(None))["pnl"].sum()  # noqa: E731
    for name in ("dydx", "aster"):
        x = pd.concat([dl(hb), dl(books[f"{name} #529"][0])], axis=1, sort=True).fillna(0.0)
        x = x[x.sum(axis=1) != 0]
        print(f"   daily P&L correlation HL vs {name}: {x.corr().iloc[0, 1]:.2f} over {len(x)} active days")
    print()
    books["#636 Paradex"] = (p["base"], p["S5"])
    books["#683 new listings"] = (nb, nh)
    print("#770 combined book (monthly P&L)")
    for k, idx in (("base", 0), ("S5", 1)):
        m = pd.concat({name: monthly(bs[idx]) for name, bs in books.items()}, axis=1).fillna(0.0)
        m = m[(m.index >= LO.tz_localize(None).to_period("M")) & (m.index <= HI.tz_localize(None).to_period("M"))]
        tot = m.sum(axis=1)
        cum = tot.cumsum()
        print(f"   {k}: months {len(tot)}, mean ${tot.mean():,.0f}/month (${tot.mean() * 12:,.0f}/yr), worst month ${tot.min():,.0f} ({tot.idxmin()}), "
              f"losing months {(tot < 0).mean():.0%}, max drawdown ${float((cum - cum.cummax()).min()):,.0f}")
        print("      by book $/yr: " + ", ".join(f"{c} ${m[c].mean() * 12:,.0f}" for c in m.columns))
        if k == "S5":
            print("      monthly correlation matrix (S5):")
            print("      " + m.corr().round(2).to_string().replace("\n", "\n      "))
    print("\n   pots: HL $15K + dYdX $15K + Aster $15K (#529 pots); #636 and #683 use per-fill caps ($1,500) without a pot")


if __name__ == "__main__":
    main()
