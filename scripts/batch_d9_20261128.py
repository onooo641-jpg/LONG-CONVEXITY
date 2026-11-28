"""Batch D9 #728-#731: Fear & Greed contrarian timing, 2018-2026 (docs/PREREG_BATCH_D9_20261128.md).

    uv run python -m scripts.batch_d9_20261128 | tee docs/jx_runs/batch_d9_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d4_20261128 as D4
import scripts.batch_d8_20261128 as D8
import scripts.batch_wk_20261128 as WK

N = pd.Timestamp
S1, S2 = (N("2018-02-01"), N("2021-12-31")), (N("2022-01-01"), N("2026-10-31"))
PERIODS = [("2022", N("2022-01-01"), N("2022-12-31")), ("2023-24", N("2023-01-01"), N("2024-12-31")),
           ("2025-26", N("2025-01-01"), N("2026-10-31"))]
STABLE = {"USDC", "BUSD", "TUSD", "PAX", "USDP", "DAI", "FDUSD", "USDE", "USDS", "EUR", "GBP", "AUD", "UST", "USTC"}
SIZE = 15_000.0


def prices():
    sd, _ = D4.load()
    sd = sd[sd["coin"].str.endswith("USDT") & (sd["day"] < N("2020-01-01", tz="UTC"))].assign(venue="spot")
    sd["tk"] = sd["coin"].map(D8.base)
    sd["day"] = sd["day"].dt.tz_localize(None)
    C8, V8, VEN8 = D8.prices()
    Cs = sd.pivot_table(index="day", columns="tk", values="c")
    Vs = sd.pivot_table(index="day", columns="tk", values="usdvol")
    C = pd.concat([Cs, C8[C8.index >= N("2020-01-01")]]).sort_index()
    V = pd.concat([Vs, V8[V8.index >= N("2020-01-01")]]).sort_index()
    venue = pd.Series(np.where(C.index < N("2020-01-01"), "spot", np.where(C.index < N("2023-06-01"), "bn", "hl")), index=C.index)
    return C, V, venue


def main():
    f = pd.read_parquet(WK.PUB / "batchd9_fng.parquet")
    fng = f.set_index(pd.to_datetime(f["day"]).dt.tz_localize(None))["value"].sort_index()
    C, V, venue = prices()
    fng = fng.reindex(C.index)
    print(f"Fear & Greed: {f['day'].min()}..{f['day'].max()} ({len(f)} days); prices {C.index.min().date()}..{C.index.max().date()}, "
          f"{C.shape[1]} tickers\n")
    medv = V.rolling(30, min_periods=10).median()
    alts = [c for c in C.columns if c not in ("BTC", "ETH") and c not in STABLE]
    idx = C.index

    def basket(i):
        x = medv.iloc[i][alts].dropna()
        x = x[C.iloc[i][x.index] > 0]
        return list(x.sort_values(ascending=False).index[:20])

    def ret(cols, i, k):
        a, b = C.iloc[i][cols], C.iloc[k][cols]
        ok = (a > 0) & (b > 0)
        return float((b[ok] / a[ok] - 1).mean()) if ok.any() else np.nan

    def run(trigger, hold, kind, start):
        out, busy = [], -1
        for i in range(len(idx)):
            if idx[i] < start or idx[i] > S2[1] or i <= busy or not trigger(i):
                continue
            k = i + hold
            if k >= len(idx):
                break
            cost = 0.002 if venue.iat[i] == "spot" else 0.001
            rb = C["BTC"].iat[k] / C["BTC"].iat[i] - 1
            if kind == "btc":
                r = rb - cost
            else:
                cols = basket(i)
                if len(cols) < 10:
                    continue
                r = ret(cols, i, k)
                r = (r - cost) if kind == "long" else (-(r) + rb - 2 * cost)
                cost = cost if kind == "long" else 2 * cost
            out.append({"day": idx[i], "ret": r, "cost": cost, "fng": fng.iat[i]})
            busy = k
        return pd.DataFrame(out)

    def judge(num, label, e):
        print(f"{num} {label}")
        if e.empty:
            print("   no trades\n")
            return
        for _, r in e.iterrows():
            print(f"     {r['day'].date()} index {r['fng']:.0f}: {r['ret']:+.1%}")
        a = e[(e["day"] >= S1[0]) & (e["day"] <= S1[1])]
        b = e[(e["day"] >= S2[0]) & (e["day"] <= S2[1])]

        def st(g, extra=0.0):
            r = g["ret"] - extra * g["cost"]
            return len(r), r.mean() if len(r) else np.nan, (r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan)
        na, ma, ta = st(a)
        nb, mb, tb = st(b)
        _, mb15, _ = st(b, 0.5)
        exb = b["ret"].sort_values().iloc[:-1].sum() if nb > 1 else np.nan
        yrs = ((S2[1] - S2[0]).days + 1) / 365.25
        usd = SIZE * b["ret"].sum() / yrs if nb else 0.0
        print(f"   Stage 1: trades {na}, mean {ma:+.2%} (t {ta:.2f})")
        print(f"   Stage 2: trades {nb}, mean {mb:+.2%} (t {tb:.2f}); without best trade sum {exb:+.1%}; costs x1.5 mean {mb15:+.2%}; ${usd:,.0f}/yr")
        pok = True
        for lab, lo, hi in PERIODS:
            g = b[(b["day"] >= lo) & (b["day"] <= hi)]
            if len(g):
                print(f"   {lab}: trades {len(g)}, mean {g['ret'].mean():+.2%}")
            if len(g) >= 2 and not g["ret"].mean() > 0:
                pok = False
        if na >= 5 and not ma > 0:
            v = "KILL (Stage 1)"
        else:
            ok = nb >= 8 and mb >= 0.02 and tb >= 2 and exb > 0 and mb15 > 0 and pok and usd >= 1000
            v = ("DURABLE PASS" + (" (forward log)" if tb >= 2.5 else " (t < 2.5)")) if ok else "FAIL"
        print(f"   VERDICT {v}\n")

    fv = fng.to_numpy()
    judge("#728", "extreme fear (<= 15): alt basket long 30 days", run(lambda i: fv[i] <= 15, 30, "long", S1[0]))
    judge("#729", "extreme greed (>= 85): alt basket short vs BTC 30 days", run(lambda i: fv[i] >= 85, 30, "short", N("2020-01-01")))
    judge("#730", "fear shock (-30 points in 7 days): alt basket long 14 days",
          run(lambda i: i >= 7 and fv[i] == fv[i] and fv[i - 7] == fv[i - 7] and fv[i] - fv[i - 7] <= -30, 14, "long", S1[0]))
    judge("#731", "extreme fear (<= 15): BTC long 30 days", run(lambda i: fv[i] <= 15, 30, "btc", S1[0]))


if __name__ == "__main__":
    main()
