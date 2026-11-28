"""Batch NF35 #688-#698: #529 (#389 + #522 on one pot) on every other usable venue with daily data (docs/PREREG_BATCH_NF35_20261128.md).

    uv run python -m scripts.batch_nf35_20261128 | tee docs/jx_runs/batch_nf35_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_nf23_20261128 as N23
import scripts.batch_wk_20261128 as WK

PUB = WK.PUB
T = WK.T
SPLIT, END = T("2025-07-01"), T("2026-11-25")


def frame(d, day, usdvol, scale=1.0):
    out = pd.DataFrame({"coin": d["coin"].astype(str), "day": day, "o": d["o"] / scale, "h": d["h"] / scale, "l": d["l"] / scale,
                        "c": d["c"] / scale, "usdvol": usdvol})
    out = out[(out["c"] > 0) & (out["l"] > 0) & (out["day"] <= END)]
    return out.drop_duplicates(["coin", "day"]).sort_values(["coin", "day"]).reset_index(drop=True)


def ms_day(t):
    t = pd.to_numeric(t)
    return pd.to_datetime(t, unit="ms" if t.max() > 1e11 else "s", utc=True).dt.normalize()


def venues():
    v = {}
    a = pd.read_parquet(PUB / "wickscale_aster_1d.parquet")
    v["aster"] = frame(a, ms_day(a["t"]), a["qvol"])
    d = pd.read_parquet(PUB / "wickscale_dydx_1d.parquet")
    v["dydx"] = frame(d, pd.to_datetime(d["start"], utc=True).dt.normalize(), d["usdvol"])
    o = pd.read_parquet(PUB / "batchb_orderly_1d.parquet")
    v["orderly"] = frame(o, ms_day(o["t"]), o["v"] * o["c"] if o["v"].median() < 1e12 else o["v"])
    for name in ("apex", "backpack", "bluefin", "extended", "pacifica"):
        x = pd.read_parquet(PUB / f"batchnf14_{name}_1d.parquet")
        sc = 1e9 if name == "bluefin" else 1.0
        v[name] = frame(x, ms_day(x["t"]), x["v_usd"] / sc, sc)
    for name in ("grvt", "hibachi"):
        x = pd.read_parquet(PUB / f"batchnf16_{name}_1d.parquet")
        v[name] = frame(x, ms_day(x["t"]), x["v_usd"])
    p = N23.daily("paradex")
    v["paradex"] = frame(p, p["day"], p["v_usd"])
    return v


def stats(f, lo, hi):
    g = f[(f["day"] >= lo) & (f["day"] < hi)] if len(f) else f
    if g.empty:
        return dict(n=0)
    r = g["ret"]
    yrs = max((hi - lo).days, 1) / 365.25
    daily = g.groupby("day")["pnl"].sum().sort_values()
    return dict(n=len(g), m=r.mean(), t=r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan,
                win=(r > 0).mean(), usd=g["pnl"].sum() / yrs, ex1=daily.iloc[:-1].sum() / yrs)


def main():
    nums = dict(zip(["aster", "dydx", "orderly", "apex", "backpack", "bluefin", "extended", "pacifica", "grvt", "hibachi", "paradex"],
                    range(688, 699)))
    total = 0.0
    for name, d in venues().items():
        costs = (0.0, 0.0) if name == "paradex" else (0.0002, 0.0005)
        f = D1.pot(D1.combined(D1.fills389(d, costs), D1.fills_k(d, 4, costs, 1)))
        if name == "paradex":
            fs = D1.combined(D1.fills389(d, (0.0002, 0.0005)), D1.fills_k(d, 4, (0.0002, 0.0005), 1))
        else:
            fs = D1.combined(D1.fills389(d, costs, 1.5), D1.fills_k(d, 4, costs, 1, 1.5))
        lo = d["day"].min()
        a, b = stats(f, lo, SPLIT), stats(f, max(lo, SPLIT), END + pd.Timedelta(days=1))
        bs = fs[(fs["day"] >= SPLIT)]["ret"].mean() if len(fs) else np.nan
        print(f"#{nums[name]} {name}: {d['coin'].nunique()} markets, {lo.date()}..{d['day'].max().date()}")
        fm = lambda s: (f"fills {s['n']}, mean {s['m']:+.2%} (t {s['t']:.2f}, win {s['win']:.0%}), ${s['usd']:,.0f}/yr, without best day ${s['ex1']:,.0f}/yr"  # noqa: E731
                        if s.get("n") else "no fills")
        print(f"   Stage 1: {fm(a)}")
        print(f"   Stage 2: {fm(b)}")
        print(f"   stress Stage 2 mean {bs:+.2%}")
        if a.get("n", 0) >= 30 and not (a["m"] > 0.003):
            v = "KILL (Stage 1)"
        else:
            ok = (b.get("n", 0) >= 30 and b["m"] >= 0.003 and b["t"] >= 2 and b["usd"] >= 1000 and b["ex1"] > 0 and bs > 0)
            v = "PASS" if ok else "FAIL"
            if ok:
                total += b["usd"]
        if v == "PASS":
            v += " (forward log)" if b["t"] >= 2.5 else " (t < 2.5: not forward-logged)"
        print(f"   VERDICT {v}\n")
    print(f"Sum of Stage 2 $/yr over passing venues: ${total:,.0f}")


if __name__ == "__main__":
    main()
