"""Batch D11 #746-#748: alt weekend drift, volume-collapse short, breadth thrust (docs/PREREG_BATCH_D11_20261128.md).

    uv run python -m scripts.batch_d11_20261128 | tee docs/jx_runs/batch_d11_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d9_20261128 as D9

N = pd.Timestamp
S2 = (N("2022-01-01"), N("2026-10-31"))


def stats(e, extra=0.0):
    r = e["ret"] - extra * e["cost"]
    return len(r), (r.mean() if len(r) else np.nan), (r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan)


def judge(num, label, e, s1_lo, nmin, bar, drop, size, kill_override=None):
    print(f"{num} {label}")
    if e.empty:
        print("   no trades\n")
        return
    a = e[(e["day"] >= s1_lo) & (e["day"] < S2[0])]
    b = e[(e["day"] >= S2[0]) & (e["day"] <= S2[1])]
    na, ma, ta = stats(a)
    nb, mb, tb = stats(b)
    _, m15, _ = stats(b, 0.5)
    exd = (b["ret"] * b["size"]).sort_values().iloc[:-drop].sum() if nb > drop else np.nan
    yrs = ((S2[1] - S2[0]).days + 1) / 365.25
    usd = float((b["ret"] * b["size"]).sum()) / yrs
    print(f"   Stage 1 {s1_lo.date()}..2021-12: trades {na}, mean {ma:+.2%} (t {ta:.2f})")
    print(f"   Stage 2 2022-01..2026-10: trades {nb}, mean {mb:+.2%} (t {tb:.2f}); costs x1.5 {m15:+.2%}; without best {drop} ${exd:,.0f}; ${usd:,.0f}/yr")
    yok = True
    for y in range(2022, 2027):
        g = b[b["day"].dt.year == y]
        if len(g):
            print(f"   {y}: trades {len(g)}, mean {g['ret'].mean():+.2%}")
        if len(g) >= 3 and not g["ret"].mean() > 0:
            yok = False
    killed = kill_override if kill_override is not None else (na >= 8 and not ma > 0)
    if killed:
        v = "KILL (Stage 1)"
    else:
        ok = nb >= nmin and mb >= bar and tb >= 2 and yok and m15 > 0 and exd > 0 and usd >= 1000
        v = ("DURABLE PASS" + (" (forward log)" if tb >= 2.5 else " (t < 2.5)")) if ok else "FAIL"
    print(f"   VERDICT {v}\n")


def main():
    C, V, venue = D9.prices()
    C = C[C.index <= N("2026-11-25")]
    V, venue = V.reindex(C.index), venue.reindex(C.index)
    alts = [c for c in C.columns if c not in ("BTC", "ETH") and c not in D9.STABLE]
    idx = C.index
    medv = V.rolling(30, min_periods=10).median()
    btc = C["BTC"]
    cost_of = lambda i: 0.002 if venue.iat[i] == "spot" else (0.001 if venue.iat[i] == "bn" else 0.0009)  # noqa: E731

    def top(i, n):
        x = medv.iloc[i][alts].dropna()
        x = x[C.iloc[i][x.index] > 0]
        return list(x.sort_values(ascending=False).index[:n])

    # #746 weekend
    rows = []
    for i in range(len(idx) - 2):
        d = idx[i]
        # daily candles are labelled by open time: Friday's close = Saturday 00:00 UTC, Sunday's close = Monday 00:00 UTC
        if d.dayofweek != 4 or d < N("2020-01-01") or d > S2[1]:
            continue
        k = i + 2
        if idx[k] != d + pd.Timedelta(days=2):
            continue
        cols = top(i, 50)
        a, b2 = C.iloc[i][cols], C.iloc[k][cols]
        ok = (a > 0) & (b2 > 0)
        if ok.sum() < 20:
            continue
        raw = float((b2[ok] / a[ok] - 1).mean()) - (btc.iat[k] / btc.iat[i] - 1)
        rows.append({"day": d, "raw": raw, "cost": 2 * cost_of(i), "size": 15000.0})
    w = pd.DataFrame(rows)
    s1m = w.loc[w["day"] < S2[0], "raw"].mean()
    sgn = 1 if s1m > 0 else -1
    w["ret"] = sgn * w["raw"] - w["cost"]
    print(f"#746 weekend: Stage 1 mean basket-minus-BTC {s1m:+.3%} -> direction {'long' if sgn > 0 else 'short'} alts")
    judge("#746", "alt weekend drift (top-50 basket minus BTC, Sat->Mon)", w, N("2020-01-01"), 30, 0.003, 3, 15000,
          kill_override=bool(abs(s1m) <= w["cost"].mean()))

    # #747 volume collapse short
    m30 = V.rolling(30, min_periods=25).mean()
    age = C.notna().cumsum()
    rows, last = [], {}
    for i in range(len(idx) - 15):
        d = idx[i]
        if d < N("2020-01-01") or d > S2[1]:
            continue
        for c in top(i, 100):
            if age[c].iat[i] < 180 or i < 90 or not (m30[c].iat[i] < 0.2 * m30[c].iat[i - 90]):
                continue
            if c in last and (d - last[c]).days < 60:
                continue
            k = i + 14
            if not (C[c].iat[k] > 0):
                seg = C[c].iloc[i:k + 1].dropna()
                xk = seg.iat[-1]
            else:
                xk = C[c].iat[k]
            last[c] = d
            r = -((xk / C[c].iat[i] - 1) - (btc.iat[k] / btc.iat[i] - 1)) - 2 * cost_of(i)
            rows.append({"day": d, "ret": r, "cost": 2 * cost_of(i), "size": min(1500.0, 0.01 * float(medv[c].iat[i]))})
    judge("#747", "volume-collapse short (30d volume < 20% of 90 days earlier, vs BTC, 14 days)", pd.DataFrame(rows), N("2020-01-01"),
          30, 0.01, 3, 1500)

    # #748 breadth thrust
    ma20 = C.rolling(20, min_periods=15).mean()
    breadth = pd.Series(np.nan, index=idx)
    for i in range(len(idx)):
        cols = top(i, 50)
        if len(cols) >= 20:
            breadth.iat[i] = float((C.iloc[i][cols] > ma20.iloc[i][cols]).mean())
    rows, busy = [], -1
    for i in range(10, len(idx) - 30):
        d = idx[i]
        if d < N("2018-02-01") or d > S2[1] or i <= busy:
            continue
        if breadth.iat[i] > 0.8 and breadth.iloc[i - 10:i].min() < 0.2:
            cols = top(i, 50)
            k = i + 30
            a, b2 = C.iloc[i][cols], C.iloc[k][cols]
            ok = (a > 0) & (b2 > 0)
            r = float((b2[ok] / a[ok] - 1).mean()) - cost_of(i)
            rows.append({"day": d, "ret": r, "cost": cost_of(i), "size": 15000.0, "breadth": breadth.iat[i]})
            busy = k
    e = pd.DataFrame(rows)
    for _, r in e.iterrows():
        print(f"     breadth thrust {r['day'].date()}: 30-day basket {r['ret']:+.1%}")
    judge("#748", "breadth thrust (<20% -> >80% above 20d MA within 10 days), basket long 30 days", e, N("2018-02-01"), 5, 0.03, 1, 15000)


if __name__ == "__main__":
    main()
