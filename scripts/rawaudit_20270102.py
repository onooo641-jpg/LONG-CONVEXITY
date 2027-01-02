"""RAWAUDIT (a check, nothing is tested or tuned): the bot's trades written again from raw 1-minute Nasdaq futures prices, using nothing from the repo.
Each decision uses only minutes that were finished at that moment: size of the stop = the 20 sessions before; side and clean = 09:30 to 09:35 bars; entry = 09:36 open.
uv run python -W ignore scripts/rawaudit_20270102.py TRADELIST.npz   (trade list written by scripts.handcheck_20270102 dump)"""
import sys

import numpy as np
import pandas as pd

d = pd.read_parquet("data/processed/nq_1m.parquet")
d = d[d.ts >= "2015-01-01"]
t = d.ts.dt.tz_convert("America/New_York")
m = (t.dt.hour * 60 + t.dt.minute).to_numpy()
k = (m >= 570) & (m <= 955) & (t.dt.dayofweek < 5).to_numpy()
d, m = d[k], m[k]
day = t[k].dt.tz_localize(None).to_numpy().astype("datetime64[D]").astype(int)
O, H, L, C = (d[c].to_numpy() for c in ("open", "high", "low", "close"))
cut = np.flatnonzero(np.r_[True, day[1:] != day[:-1], True])
rng, past = np.random.default_rng(3322), []
out = []
for a, b in zip(cut[:-1], cut[1:]):
    full = H[a:b].max() - L[a:b].min()
    if len(past) >= 20 and b - a > 8 and (m[a:a + 7] == np.arange(570, 577)).all():
        stop = .125 * np.median(past[-20:])
        move, span = C[a + 5] - O[a], H[a:a + 6].max() - L[a:a + 6].min()
        if move:
            def trade(side):
                e = O[a + 6]
                for i in range(a + 6, b):                                  # minute by minute, the stop first if both are touched
                    worst, best = (L[i], H[i]) if side > 0 else (H[i], L[i])
                    if side * (worst - e) <= -stop:
                        return min(-1., side * (O[i] - e) / stop) if i > a + 6 else -1.
                    if side * (best - e) >= 8 * stop:
                        return 8.
                return side * (C[b - 1] - e) / stop
            s = 1 if move > 0 else -1
            out.append((day[a], abs(move) / span >= .5, trade(s), trade(-s), trade(rng.choice((-1, 1))), stop, O[a + 6], m[b - 1]))
    past.append(full)
x = np.array(out, float)
z = dict(np.load(sys.argv[1]))
D = lambda s: int(np.datetime64(s).astype("datetime64[D]").astype(int))
ix = {int(v): i for i, v in enumerate(z["day"])}
both = [(r, ix[int(r[0])]) for r in x if int(r[0]) in ix]
new, old = np.array([r[2] for r, _ in both]), np.array([z["pts"][i] / z["S"][i] for _, i in both])
c1, c2 = np.array([r[1] for r, _ in both]) > 0, np.array([z["clean"][i] for _, i in both])
won = (new > 0) == (old > 0)
print(f"days in both lists {len(both)} (new only {len(x) - len(both)}, old only {len(z['day']) - len(both)}) | same stop size within 2% on {np.mean([abs(r[5] / z['S'][i] - 1) < .02 for r, i in both]):.1%} | same clean/messy label {np.mean(c1 == c2):.1%} | both win or both lose {won.mean():.1%}")
cost = 7.5e-5 * x[:, 6] / x[:, 5]
for n, a, b in (("2016-23", "2016-01-01", "2024-01-01"), ("2024-26", "2024-01-01", "2027-01-01")):
    k = (x[:, 0] >= D(a)) & (x[:, 0] < D(b)) & (x[:, 1] > 0)
    kk = np.array([D(a) <= v < D(b) for v in z["day"]]) & z["clean"]
    plan = (z["pts"][kk] - z["cost"] * z["px"][kk]) / z["S"][kk]
    r = x[k, 2] - cost[k]
    print(f"{n} clean mornings: new list {k.sum()} trades, wins {np.mean(x[k, 2] > 0):.1%}, average {r.mean():+.3f} stops after costs (standard error {r.std() / k.sum() ** .5:.3f}) | the plan's list {kk.sum()} trades, wins {np.mean(z['pts'][kk] > 0):.1%}, {plan.mean():+.3f} | "
          f"control, other side: {(x[k, 3] - cost[k]).mean():+.3f}, random side: {(x[k, 4] - cost[k]).mean():+.3f}")
