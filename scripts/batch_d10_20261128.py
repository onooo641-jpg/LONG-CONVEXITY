"""Batch D10 #738-#740: high-volume premium, low volatility, 52-week-high proximity in alt perps (docs/PREREG_BATCH_D10_20261128.md).

    uv run python -m scripts.batch_d10_20261128 | tee docs/jx_runs/batch_d10_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d8_20261128 as D8
from scripts.batch_d9_20261128 import STABLE

N = pd.Timestamp
S1, S2 = (N("2020-01-01"), N("2021-12-31")), (N("2022-01-01"), N("2026-10-31"))
PER, GROSS = 750.0, 15_000.0


def main():
    C, V, VEN = D8.prices()
    C = C[C.index <= N("2026-11-25")]
    V, VEN = V.reindex(C.index), VEN.reindex(C.index)
    alts = [c for c in C.columns if c not in ("BTC", "ETH") and c not in STABLE]
    C, V, VEN = C[alts], V[alts], VEN[alts]
    idx = C.index
    R = C.pct_change(fill_method=None)
    age = C.notna().cumsum()
    medv = V.rolling(30, min_periods=10).median()
    av = V.rolling(7, min_periods=5).mean() / V.shift(8).rolling(60, min_periods=40).mean()
    r7 = C / C.shift(7) - 1
    vol60 = R.rolling(60, min_periods=45).std()
    hi365 = C.shift(1).rolling(365, min_periods=300).max()
    prox = C / hi365
    print(f"alts {len(alts)}, days {idx.min().date()}..{idx.max().date()}\n")

    def universe(i, min_age):
        ok = C.iloc[i].notna() & (age.iloc[i] >= min_age) & medv.iloc[i].notna()
        cols = medv.iloc[i][ok].sort_values(ascending=False).index[:50]
        return list(cols)

    def run(dates, signal, min_age, flt=None, high_long=True):
        out = []
        for a, b in zip(dates[:-1], dates[1:]):
            i, k = idx.get_loc(a), idx.get_loc(b)
            u = universe(i, min_age)
            s = signal.iloc[i][u].dropna()
            if flt is not None:
                s = s[flt.iloc[i][s.index].abs() <= 0.10]
            if len(s) < 20:
                continue
            s = s.sort_values()
            lo, hi = list(s.index[:10]), list(s.index[-10:])
            longs, shorts = (hi, lo) if high_long else (lo, hi)
            pnl, cost_usd, n = 0.0, 0.0, 0
            for side, names in ((1, longs), (-1, shorts)):
                for c in names:
                    if not (C[c].iat[k] > 0):  # delisted before exit: last available close within the hold
                        seg = C[c].iloc[i:k + 1].dropna()
                        x = seg.iat[-1]
                    else:
                        x = C[c].iat[k]
                    size = min(PER, 0.01 * float(medv[c].iat[i]))
                    cst = 0.001 if VEN[c].iat[i] == "bn" else 0.0009
                    pnl += side * size * (x / C[c].iat[i] - 1) - size * cst
                    cost_usd += size * cst
                    n += 1
            out.append({"day": a, "ret": pnl / GROSS, "cost": cost_usd / GROSS, "usd": pnl})
        return pd.DataFrame(out)

    def judge(num, label, e, bar):
        print(f"{num} {label}")
        a = e[(e["day"] >= S1[0]) & (e["day"] <= S1[1])]
        b = e[(e["day"] >= S2[0]) & (e["day"] <= S2[1])]

        def st(g, extra=0.0):
            r = g["ret"] - extra * g["cost"]
            return len(r), r.mean(), r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan
        na, ma, ta = st(a)
        nb, mb, tb = st(b)
        _, m15, _ = st(b, 0.5)
        ex3 = b["usd"].sort_values().iloc[:-3].sum()
        yrs = ((S2[1] - S2[0]).days + 1) / 365.25
        usd = b["usd"].sum() / yrs
        print(f"   Stage 1 2020-21: periods {na}, mean net {ma:+.2%} of gross (t {ta:.2f})")
        print(f"   Stage 2 2022-26: periods {nb}, mean net {mb:+.2%} (t {tb:.2f}); costs x1.5 {m15:+.2%}; without best 3 ${ex3:,.0f}; ${usd:,.0f}/yr")
        yok = True
        for y in range(2022, 2027):
            g = b[b["day"].dt.year == y]
            print(f"   {y}: periods {len(g)}, mean {g['ret'].mean():+.2%}, ${g['usd'].sum():,.0f}")
            yok &= bool(len(g) and g["ret"].mean() > 0)
        if na >= 12 and not ma > 0:
            v = "KILL (Stage 1)"
        else:
            ok = mb >= bar and tb >= 2 and yok and m15 > 0 and ex3 > 0 and usd >= 1000
            v = ("DURABLE PASS" + (" (forward log)" if tb >= 2.5 else " (t < 2.5)")) if ok else "FAIL"
        print(f"   VERDICT {v}\n")

    mondays = [d for d in idx if d.dayofweek == 0 and S1[0] <= d <= S2[1] + pd.Timedelta(days=7)]
    months = [d for d in pd.Series(idx).groupby(pd.Series(idx).dt.to_period("M")).min() if S1[0] <= d <= S2[1] + pd.Timedelta(days=31)]
    judge("#738", "high-volume premium (abnormal 7d volume, |7d ret| <= 10%), long high / short low, weekly",
          run(mondays, av, 90, flt=r7, high_long=True), 0.0025)
    judge("#739", "low volatility (60d std), long lowest / short highest, monthly", run(months, vol60, 90, high_long=False), 0.01)
    judge("#740", "52-week-high proximity, long nearest / short farthest, monthly", run(months, prox, 365, high_long=True), 0.01)


if __name__ == "__main__":
    main()
