"""Free trial: does the first winning trade come before the account reaches its loss limit or the 14 days are over? Every start day since 2016 (description only).
uv run python -W ignore -m scripts.trialwin_20261230"""
import sys

sys.argv = ["x"]
import numpy as np

import scripts.fp10k_20261225 as N

N.load()
P = N._P
day = P["real"].day.astype(str).to_numpy()
T = P["t"]["full"]                                                          # fills one point worse; the spread comes on top
S, px, pts = (np.asarray(T[c], float) for c in ("S", "px", "pts"))
START, FLOOR, RISK, LEFT = 97_128.62, 90_000., 1_400., 7          # 2 Step Standard $100K: 10% loss limit; 14 days from 27 Dec: 30, 31 Dec, 4-8 Jan
stops = (pts - P["FRAC"] * px) / S
for a, z in (("2016-01-01", "2026-12-31"), ("2016-01-01", "2023-12-31"), ("2024-01-01", "2026-12-31")):
    res = stops[(day >= a) & (day <= z)]
    win, days, end = res > 0, [], []
    for i in range(len(res) - 60):
        b = START
        for k in range(LEFT):
            b += RISK * res[i + k]
            if win[i + k] or b <= FLOOR:
                days.append(k + 1), end.append("win" if win[i + k] else "limit")
                break
        else:
            days.append(LEFT), end.append("time")
    d, e = np.array(days), np.array(end)
    print(f"{a[:4]}-{z[2:4]}: {len(res)} trades, {win.mean():.1%} win, average loss {res[~win].mean():.2f} stops | a win in the trial {np.mean(e == 'win'):.1%}, loss limit first {np.mean(e == 'limit'):.1%} (after {np.median(d[e == 'limit']):.0f} trades), time runs out first {np.mean(e == 'time'):.1%}"
          f" | first win by trade 1/2/3/4/5: " + " / ".join(f"{np.mean((e == 'win') & (d <= k)):.0%}" for k in (1, 2, 3, 4, 5)))
