"""Batch D1 #670-#673: wick-family durability on Binance 2020-01..2023-05 (docs/PREREG_BATCH_D1_20261128.md).

    uv run python -m scripts.batch_d1_20261128 | tee docs/jx_runs/batch_d1_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_wk_20261128 as WK

T = WK.T
WIN = (T("2020-01-01"), T("2023-05-31"))
YEARS = [("2020", T("2020-01-01"), T("2020-12-31")), ("2021", T("2021-01-01"), T("2021-12-31")),
         ("2022", T("2022-01-01"), T("2022-12-31")), ("2023-H1", T("2023-01-01"), T("2023-05-31"))]
BN = (0.0002, 0.0005)


def fills389(cd, costs, cost_mult=1.0):
    """#389: fixed 15% bid, exit at the close (same engine as WK.fills but fixed distance)."""
    mk, tk = costs
    out = []
    for coin, g in cd.groupby("coin"):
        g = g.sort_values("day").reset_index(drop=True)
        if len(g) < 32:
            continue
        prev = g["c"].shift()
        lvl = prev * 0.85
        ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & prev.notna()
        hit = ok & (g["l"] <= lvl * (1 - WK.THROUGH))
        for i in np.flatnonzero(hit.to_numpy()):
            r = g.iloc[i]
            px = min(float(lvl.iloc[i]), float(r["o"]))
            if px > 0:
                out.append({"coin": coin, "day": r["day"], "ret": float(r["c"]) / px - 1 - cost_mult * (mk + tk),
                            "size": min(WK.CAP_FILL, WK.VOL_SHARE * float(r["usdvol"]))})
    return pd.DataFrame(out)


def fills_k(cd, k, costs, hold, cost_mult=1.0):
    mk, tk = costs
    out = []
    for coin, g in cd.groupby("coin"):
        g = g.sort_values("day").reset_index(drop=True)
        if len(g) < 32:
            continue
        sig = g["c"].pct_change().rolling(30).std().shift()
        x = (k * sig).clip(0.05, 0.30)
        prev = g["c"].shift()
        lvl = prev * (1 - x)
        ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & x.notna() & prev.notna()
        hit = ok & (g["l"] <= lvl * (1 - WK.THROUGH))
        for i in np.flatnonzero(hit.to_numpy()):
            j = i + hold
            if j >= len(g):
                continue
            r = g.iloc[i]
            px = min(float(lvl.iloc[i]), float(r["o"]))
            if px > 0:
                out.append({"coin": coin, "day": r["day"], "ret": float(g["c"].iloc[j]) / px - 1 - cost_mult * (mk + tk),
                            "size": min(WK.CAP_FILL, WK.VOL_SHARE * float(r["usdvol"]))})
    return pd.DataFrame(out)


def pot(f):
    if f.empty:
        return f
    f = f.copy()
    f["pnl"] = f["size"] * np.minimum(1.0, WK.POT / f.groupby("day")["size"].transform("sum")) * f["ret"]
    return f


def combined(a389, a522):
    if a389.empty:
        return a522
    key = a522[["coin", "day"]].astype(str).agg("|".join, axis=1)
    keep = ~a389[["coin", "day"]].astype(str).agg("|".join, axis=1).isin(set(key))
    return pd.concat([a522, a389[keep]], ignore_index=True)


def btc_regime(bn):
    b = bn[bn["coin"] == "BTCUSDT"].set_index("day")["c"].sort_index()
    r90 = b / b.shift(90) - 1
    return r90.apply(lambda x: "bull" if x > 0.2 else ("bear" if x < -0.2 else "flat") if pd.notna(x) else "n/a")


def stats(g):
    r = g["ret"]
    return dict(n=len(g), m=r.mean() if len(r) else np.nan,
                t=r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan)


def judge(num, label, f, f15, reg):
    f = pot(f[(f["day"] >= WIN[0]) & (f["day"] <= WIN[1])]) if len(f) else f
    f15 = f15[(f15["day"] >= WIN[0]) & (f15["day"] <= WIN[1])] if len(f15) else f15
    print(f"{num} {label}")
    if f.empty:
        print("   no fills\n")
        return
    s = WK.summ(f, WIN)
    print(WK.fmt("pooled 2020-01..2023-05", s))
    print(f"   costs x1.5 mean {f15['ret'].mean():+.2%}")
    yrs_ok = True
    for lab, a, b in YEARS:
        y = stats(f[(f["day"] >= a) & (f["day"] <= b)])
        yrs_ok &= bool(y["n"] and y["m"] > 0)
        print(f"   {lab}: fills {y['n']}, mean {y['m']:+.2%} (t {y['t']:.2f})")
    rmap = pd.Series(reg.to_numpy(), index=pd.DatetimeIndex(reg.index).tz_localize(None) if getattr(reg.index, "tz", None) else pd.DatetimeIndex(reg.index))
    rg = f.assign(reg=f["day"].dt.tz_localize(None).map(rmap).fillna("n/a"))
    flag = []
    for k, g in rg.groupby("reg"):
        st = stats(g)
        flag += [k] if st["m"] <= 0 else []
        print(f"   regime {k}: fills {st['n']}, mean {st['m']:+.2%} (t {st['t']:.2f})")
    ok = s["m"] >= 0.003 and s["t"] >= 2 and s["ex"] > 0 and yrs_ok and not [x for x in flag if x != "n/a"]
    print(f"   VERDICT {'DURABLE' if ok else 'NOT DURABLE'}" + (f" (regimes <= 0: {flag})" if flag else "") + "\n")


def main():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    bn = bn[bn["day"] <= WIN[1] + pd.Timedelta(days=2)]
    print(f"Binance USD-M daily: {bn['coin'].nunique()} symbols, {bn['day'].min().date()}..{bn['day'].max().date()} "
          f"(window {WIN[0].date()}..{WIN[1].date()}; symbols with data in window {bn[bn['day'] <= WIN[1]]['coin'].nunique()})\n")
    reg = btc_regime(bn)
    a389, a389s = fills389(bn, BN), fills389(bn, BN, 1.5)
    a520, a520s = fills_k(bn, 4, BN, 0), fills_k(bn, 4, BN, 0, 1.5)
    a522, a522s = fills_k(bn, 4, BN, 1), fills_k(bn, 4, BN, 1, 1.5)
    judge("#670", "#389 fixed 15% wick bids", a389, a389s, reg)
    judge("#671", "#520 vol-scaled wick bids", a520, a520s, reg)
    judge("#672", "#522 vol-scaled, hold to next close", a522, a522s, reg)
    judge("#673", "#529 = #389 + #522 on one pot", combined(a389, a522), combined(a389s, a522s), reg)


if __name__ == "__main__":
    main()
