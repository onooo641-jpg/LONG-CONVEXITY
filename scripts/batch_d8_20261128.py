"""Batch D8 #718-#721: Wikipedia attention and alt reversals, 2020-2026 (docs/PREREG_BATCH_D8_20261128.md).

    uv run python -m scripts.batch_d8_20261128 | tee docs/jx_runs/batch_d8_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_wk_20261128 as WK

T = WK.T
S1, S2 = (T("2020-01-01"), T("2021-12-31")), (T("2022-01-01"), T("2026-10-31"))
SWITCH = T("2023-06-01")
COST = {"bn": 0.0010, "hl": 0.0009}
CAP, SHARE, POT, HOLD = 1500.0, 0.01, 15000.0, 14


def base(sym):
    s = str(sym).upper()
    s = s[:-4] if s.endswith("USDT") else s
    for p in ("1000000", "1000", "K"):
        if s.startswith(p) and len(s) > len(p) + 1 and (p != "K" or s[1:] in ("PEPE", "SHIB", "BONK", "FLOKI", "LUNC", "DOGS", "NEIRO")):
            s = s[len(p):]
            break
    return {"RENDER": "RNDR", "POL": "MATIC"}.get(s, s)


def prices():
    bn = WK.load_hl("uncharted_389_binance_ohlc", "sym", ms=False)
    bn = bn[bn["day"] < SWITCH].assign(venue="bn")
    hl = WK.load_hl("uncharted_385_candles", "coin")
    hl = hl[(hl["day"] >= SWITCH) & (hl["day"] <= S2[1] + pd.Timedelta(days=40))].assign(venue="hl")
    d = pd.concat([bn, hl], ignore_index=True)
    d["tk"] = d["coin"].map(base)
    d = d.sort_values(["tk", "venue", "day"]).drop_duplicates(["tk", "day"], keep="last")
    d["day"] = d["day"].dt.tz_localize(None)
    C = d.pivot(index="day", columns="tk", values="c").sort_index()
    V = d.pivot(index="day", columns="tk", values="usdvol").reindex(C.index)
    VEN = d.pivot(index="day", columns="tk", values="venue").reindex(C.index)
    return C, V, VEN


def stats(e, lo, hi, extra=0.0):
    g = e[(e["day"] >= lo.tz_localize(None)) & (e["day"] <= hi.tz_localize(None))]
    if g.empty:
        return dict(n=0)
    r = g["ret"] - extra * g["cost"]
    yrs = ((hi - lo).days + 1) / 365.25
    pnl = (g["size"] * r).sort_values()
    return dict(n=len(g), m=r.mean(), t=r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan,
                win=(r > 0).mean(), usd=pnl.sum() / yrs, ex3=pnl.iloc[:-3].sum() if len(pnl) > 3 else np.nan)


def fmt(lab, s):
    if not s.get("n"):
        return f"   {lab}: no trades"
    return (f"   {lab}: trades {s['n']} | mean net {s['m']:+.2%} (t {s['t']:.2f}, win {s['win']:.0%}) | ${s['usd']:,.0f}/yr | "
            f"sum without 3 best ${s['ex3']:,.0f}")


def judge(num, label, e):
    print(f"{num} {label}")
    if e.empty:
        print("   no trades\n")
        return
    e = e.copy()
    e["size"] = e["size"] * np.minimum(1.0, POT / e.groupby("day")["size"].transform("sum"))
    a, b, b15 = stats(e, *S1), stats(e, *S2), stats(e, *S2, extra=0.5)
    print(fmt("Stage 1 2020-01..2021-12", a))
    print(fmt("Stage 2 2022-01..2026-10", b))
    print(f"   costs x1.5 Stage 2 mean {b15.get('m', np.nan):+.2%}")
    yok = True
    for y in range(2022, 2027):
        g = e[e["day"].dt.year == y]
        if len(g):
            print(f"   {y}: trades {len(g)}, mean {g['ret'].mean():+.2%}")
        if len(g) >= 5 and not g["ret"].mean() > 0:
            yok = False
    if a.get("n", 0) >= 20 and not a["m"] > 0:
        v = "KILL (Stage 1)"
    else:
        ok = (b.get("n", 0) >= 30 and b["m"] >= 0.005 and b["t"] >= 2 and yok and b["ex3"] > 0 and b15["m"] > 0 and b["usd"] >= 1000)
        v = ("DURABLE PASS" + (" (forward log)" if b["t"] >= 2.5 else " (t < 2.5: no forward log)")) if ok else "FAIL"
    print(f"   VERDICT {v}\n")


def main():
    import sys
    pv = pd.read_parquet(WK.PUB / ("batchd8w_pageviews.parquet" if "--wikidata" in sys.argv else "batchd8_pageviews.parquet"))
    P = pv.pivot_table(index="day", columns="ticker", values="views", aggfunc="sum").sort_index()
    P = P.reindex(pd.date_range(P.index.min(), P.index.max(), freq="D"))
    C, V, VEN = prices()
    P = P.reindex(C.index.union(P.index)).loc[:, [c for c in P.columns if c in C.columns]]
    print(f"pageviews: {pv['ticker'].nunique()} tickers, {pv['day'].min().date()}..{pv['day'].max().date()}; "
          f"tickers with perp prices {P.shape[1] - (1 if 'BTC' in P.columns else 0)}\n")
    P = P.reindex(C.index)
    s7 = P.rolling(7, min_periods=7).sum()
    base90 = P.shift(7).rolling(90, min_periods=60).mean() * 7
    spike = (s7 >= 3 * base90) & (s7 / 7 >= 2000)
    medv = V.rolling(30, min_periods=10).median()
    btc = C["BTC"]
    idx = C.index

    def trade(tk, i, sgn, hold, hedge=True):
        j = i + 1  # enter at close of t+1
        k = j + hold
        if k >= len(idx) or not (C[tk].iat[j] > 0 and C[tk].iat[k] > 0):
            return None
        r = C[tk].iat[k] / C[tk].iat[j] - 1
        if hedge:
            if not (btc.iat[j] > 0 and btc.iat[k] > 0):
                return None
            r -= btc.iat[k] / btc.iat[j] - 1
        cost = COST.get(VEN[tk].iat[j], 0.001) * (2 if hedge else 1)
        return {"day": idx[j], "tk": tk, "ret": sgn * r - cost, "cost": cost,
                "size": min(CAP, SHARE * float(medv[tk].iat[i])) if medv[tk].iat[i] == medv[tk].iat[i] else 0.0}

    alts = [c for c in P.columns if c != "BTC"]
    e718, e719, e721 = [], [], []
    last = {}
    for i in range(len(idx) - 1):
        if idx[i] < S1[0].tz_localize(None) - pd.Timedelta(days=1) or idx[i] > S2[1].tz_localize(None):
            continue
        elig = [c for c in alts if spike[c].iat[i] and C[c].iat[i] > 0 and medv[c].iat[i] > 0]
        um = medv.iloc[i][[c for c in alts if C[c].iat[i] > 0 and P[c].iloc[max(0, i - 90):i + 1].notna().any()]].median()
        for c in elig:
            if c in last and (idx[i] - last[c]).days < 30:
                continue
            last[c] = idx[i]
            t = trade(c, i, -1, HOLD)
            if t:
                e718.append(t)
                if medv[c].iat[i] < um:
                    e721.append(t)
            r7 = C[c].iat[i] / C[c].iat[i - 7] - 1 if i >= 7 and C[c].iat[i - 7] > 0 else np.nan
            if r7 <= -0.25:
                t2 = trade(c, i, +1, HOLD)
                if t2:
                    e719.append(t2)
    # #720 neglect long/short monthly
    e720 = []
    r30 = P.rolling(30, min_periods=25).mean() / P.shift(30).rolling(90, min_periods=60).mean()
    months = pd.Series(idx).groupby(pd.Series(idx).dt.to_period("M")).min().tolist()
    for d in months:
        i = idx.get_loc(d)
        if not (S1[0].tz_localize(None) <= d <= S2[1].tz_localize(None)) or i < 1:
            continue
        x = r30.iloc[i - 1][[c for c in alts if C[c].iat[i] > 0 and medv[c].iat[i - 1] >= 1e6]].dropna().sort_values()
        if len(x) < 10:
            continue
        nxt = idx[idx >= d + pd.offsets.MonthBegin(1)]
        if not len(nxt):
            continue
        hold = idx.get_loc(nxt[0]) - i
        for sgn, grp in ((1, x.index[:5]), (-1, x.index[-5:])):
            for c in grp:
                t = trade(c, i - 1, sgn, hold, hedge=False)
                if t:
                    e720.append(t)
    judge("#718", "attention-spike short (BTC-hedged, 14 days)", pd.DataFrame(e718))
    judge("#719", "crash-attention rebound long (spike + 7-day return <= -25%, BTC-hedged, 14 days)", pd.DataFrame(e719))
    judge("#720", "neglect long 5 / attention short 5, monthly", pd.DataFrame(e720))
    judge("#721", "small-cap attention-spike short (BTC-hedged, 14 days)", pd.DataFrame(e721))


if __name__ == "__main__":
    main()
