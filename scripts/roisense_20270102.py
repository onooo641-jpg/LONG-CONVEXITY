"""ROISENSE (a description, nothing is tested or changed): how much of plan C's first-year money hangs on the edge of the trade?
uv run python -W ignore scripts/roisense_20270102.py FILE 0|1     (FILE from handcheck_20270102 dump; 0 = 2016-23, 1 = 2024-26)
A share of the winning trades, drawn anew for every 100 histories, is turned into ordinary stopped losses until the average clean trade has 100, 75, 50, 25 or 0% of its edge after costs."""
import sys

import numpy as np

from handcheck_20270102 import year

T = dict(np.load(sys.argv[1]))
T["cost"] = float(T["cost"])
name, a, b = (("2016-23", "2016-01-01", "2024-01-01"), ("2024-26", "2024-01-01", "2027-01-01"))[int(sys.argv[2])]
a, b = (int(np.datetime64(s).astype("datetime64[D]").astype(int)) for s in (a, b))
wk = (T["day"] + 3) // 7
W = [w for w in np.unique(wk) if a <= w * 7 - 3 < b]
rows = {w: np.flatnonzero(wk == w) for w in W}
per = np.isin(wk, W)
c, r = per & T["clean"], T["pts"] / T["S"] - T["cost"] * T["px"] / T["S"]
win, lose = T["pts"] > 0, per & (T["pts"] < 0)
hit, mae = np.mean((T["pts"] / T["S"])[lose]), np.mean((T["mae"] / T["S"])[lose])       # an ordinary loss, in stops
lost = hit - T["cost"] * T["px"] / T["S"]
print(f"{name}: clean trades {c.sum()}, average {r[c].mean():+.3f} stops after costs, {win[c].mean():.1%} end above zero")
for keep in (1., .75, .5, .25, 0.):
    p = (1 - keep) * r[c].mean() / np.mean(np.where(win, r - lost, 0.)[c])                # share of winners turned into losses
    g, out = np.random.default_rng(3337), []
    for batch in range(40):
        x = win & (g.random(len(win)) < p)
        Z = dict(T, pts=np.where(x, hit * T["S"], T["pts"]), mae=np.where(x, mae * T["S"], T["mae"]), mfe=np.where(x, 0., T["mfe"]))
        for _ in range(100):
            q = [W[(j + k) % len(W)] for j in g.integers(0, len(W), 14) for k in range(4)][:53]
            out.append(year([(n * 7 + int(T["day"][i] + 3) % 7, i) for n, w in enumerate(q) for i in rows[w]], Z, 2))
    m, f = np.array([v[0] for v in out]), np.array([v[1] is not None for v in out])
    print(f"  {keep:4.0%} of the edge ({keep * r[c].mean():+.3f}, {win[c].mean() * (1 - p):.1%} winners): first year average {m.mean():,.0f}, typical {np.median(m):,.0f} | paid {f.mean():.1%} | below zero {(m < 0).mean():.1%} | on $154 {m.mean() / 154:.0%}, on $10,000 {m.mean() / 10000:.0%}")
