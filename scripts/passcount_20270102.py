"""PASSCOUNT (a count, nothing is tested): how often plan C passes the challenge, first try and within $154, from the separate program of HANDCHECK
uv run python -W ignore scripts/passcount_20270102.py FILE"""
import sys
import numpy as np
T = dict(np.load(sys.argv[1])); cost = float(T["cost"]); K = 10_000.
wk = (T["day"] + 3) // 7
D = lambda s: int(np.datetime64(s).astype("datetime64[D]").astype(int))
def attempt(path, j):
    bal, n = 0., 0
    while j < len(path):
        day, i = path[j]; j += 1
        if not T["clean"][i]: continue
        n += 1
        u = np.floor(min(140 / T["S"][i], 15.8 * K / T["px"][i]) / .2 + 1e-9) * .2
        c = u * cost * T["px"][i]; net, worst, best = u * T["pts"][i] - c, u * T["mae"][i] + c, u * T["mfe"][i] - c
        if best >= 1205 - bal: net = 1205 - bal
        if bal - worst <= -1200 or worst >= .02 * (K + bal): return "fail", j, day, n
        bal += net
        if bal >= 1200: return "pass", j, day, n
    return "open", j, 0, n
for name, a, b in (("2016-23", "2016-01-01", "2024-01-01"), ("2024-26", "2024-01-01", "2027-01-01")):
    W = [w for w in np.unique(wk) if D(a) <= w * 7 - 3 < D(b)]; rows = {w: np.flatnonzero(wk == w) for w in W}
    rng, r1, r2, days = np.random.default_rng(3323), [], [], []
    for _ in range(8000):
        g = [W[(j + c) % len(W)] for j in rng.integers(0, len(W), 27) for c in range(4)][:104]
        p = [(n * 7 + int(T["day"][i] + 3) % 7, i) for n, w in enumerate(g) for i in rows[w]]
        x = attempt(p, 0); r1.append(x[0])
        y = attempt(p, x[1]) if x[0] == "fail" else x
        r2.append(y[0]); days += [x[2]] if x[0] == "pass" else []
    f = lambda r, s: np.mean([v == s for v in r])
    print(f"{name}: first try passes {f(r1, 'pass'):.1%} (fails {f(r1, 'fail'):.1%}, still open after two years {f(r1, 'open'):.1%}), typical pass on day {np.median(days):.0f}; first or second try passes {f(r2, 'pass'):.1%}")
