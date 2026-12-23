"""PERPBOOK engine check: Velotrade on ETH alone against the separate 5-minute replay (docs/jx_runs/velotrade_eth_20261223.txt).

    uv run --with numba python -u -m scripts.perpbook_check_20261223
"""
import numpy as np

import scripts.perpbook_20261223 as B

z = B._D["ETH"] = B.coin("ETH")
i = np.flatnonzero(z["um"] == 55)
i = i[(i >= 11)]
i = i[(z["um"][i - 11] == 0) & (z["d"][i - 11] == z["d"][i])]
s = -np.sign(z["c"][i] - z["o"][i - 11])
sig = {"ETH": (i[s != 0], s[s != 0].astype(np.int8))}
for n, k, r, ref in (("Velotrade 2-Step 100K", 8., (.02, .015), "46,802 / 47,497 / 10,270 on 9,997, 31 bought, 9 payouts"),
                     ("Velotrade 1-Step 100K", 5., (.015, .015), "50,811 / 53,754 / 13,400 on 13,975, 28 bought, 12 payouts")):
    A = B.build((("CHECK", "ETH"), .35, k, 1440), sig)
    B.score(n, A, 0, 100, .001, 9., .04)
    o = []
    for a, b in ((2018, 2021), (2021, 2024), (2024, 2027)):
        st = B.fresh(n)
        B.go(n, st, A, B.HOF[a], B.HOF[b], r, 9., .04)
        y = st[0] / ((B.HOF[b] - B.HOF[a]) / 8766)
        o.append(f"{y * (.98 if y > 0 else 1):,.0f}")
    print(f"{n}: book engine {' / '.join(o)} on {st[2]:,.0f}, {st[3]:.0f} bought, {st[4]:.0f} payouts | separate replay {ref}")
