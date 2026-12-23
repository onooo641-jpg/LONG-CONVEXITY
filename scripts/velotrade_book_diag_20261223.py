"""Diagnostics of the Velotrade ten-coin book (cannot create a pass): start dates, years, unseen November 2026, single coins.

    uv run --with numba python -u -m scripts.velotrade_book_diag_20261223
"""
import numpy as np
import pandas as pd

import scripts.velotrade_book_20261223 as V

ix = V.IX
res = []
for d in pd.date_range("2024-01-01", "2025-06-01", freq="MS", tz="UTC"):
    V.START = int(ix.get_loc(d))
    a, b = V.go(), V.go(615.0)
    res.append((a[0], a[0] / a[1], a[1], b[0] / b[1]))
r = np.array(res)
print(f"18 start months: $/yr median {np.median(r[:, 0]):,.0f} (min {r[:, 0].min():,.0f}, max {r[:, 0].max():,.0f}); cash median {np.median(r[:, 2]):,.0f}; ratio median {np.median(r[:, 1]):.1f}, >= 2 in {np.sum(r[:, 1] >= 2)}; "
      f"with the 20% code ratio median {np.median(r[:, 3]):.1f}, >= 2 in {np.sum(r[:, 3] >= 2)}")
rows = []
for m, s in enumerate(V.COINS):
    b = pd.read_parquet(f"data/cache/{s}USDT_5m.parquet")
    b = b[b.ts >= pd.Timestamp("2023-10-01", tz="UTC")].reset_index(drop=True)
    D = b.set_index("ts").resample("D").agg({"high": "max", "low": "min"})
    R = ((D.high - D.low) / D.low).rolling(20).median().shift(1)
    t = b.ts
    e = np.flatnonzero((t.dt.hour == 0) & (t.dt.minute == 55))
    o, h, l, c = (b[x].to_numpy() for x in ("open", "high", "low", "close"))
    for i in e:
        if i < 11 or i + 288 >= len(b) or t[i - 11].minute != 0 or c[i] == o[i - 11] or t[i].year < 2024:
            continue
        d = -np.sign(c[i] - o[i - 11])
        st = .7 * R[t[i].normalize()]
        k = 20. if t[i].year == 2026 else 2.
        sl, tp = c[i] * (1 - d * st), c[i] * (1 + d * k * st)
        x = None
        for j in range(i + 1, i + 289):
            ad, fv = (l[j], h[j]) if d > 0 else (h[j], l[j])
            if d * (o[j] - sl) <= 0:
                x = o[j]
            elif d * (ad - sl) <= 0:
                x = sl
            elif d * (fv - tp) >= 0:
                x = tp
            if x is not None:
                break
        x = x if x is not None else c[i + 288]
        cost = (8e-4 if m < 2 else 1e-3) + 3e-4
        rows.append((t[i], s, d * (x / c[i] - 1) - cost, (d * (x / c[i] - 1) - cost) / st))
q = pd.DataFrame(rows, columns=["ts", "coin", "ret", "R"])
q["per"] = np.where(q.ts >= pd.Timestamp("2026-10-28", tz="UTC"), "unseen Nov 2026", q.ts.dt.year.astype(str))
day = q.groupby(["per", q.ts.dt.floor("D")]).R.sum()
for p, g in day.groupby(level=0):
    print(f"{p:16s} days {len(g):4d}  book R per day {g.mean():+.3f}  t {g.mean() / g.std() * len(g) ** .5:+.2f}  winning days {np.mean(g > 0):.0%}  account % per month at 0.4% risk {g.mean() * .4 * 30.4:+.1f}")
print("R per trade by coin 2024-26: " + ", ".join(f"{a} {v:+.3f}" for a, v in q[q.per != "unseen Nov 2026"].groupby("coin").R.mean().items()))
