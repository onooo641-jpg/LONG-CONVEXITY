"""FIRSTPAY (a count, nothing is tested): how big plan C's first payout is, from the separate program of HANDCHECK
uv run python -W ignore scripts/firstpay_20270102.py FILE"""
import sys
import numpy as np
src = open("scripts/handcheck_20270102.py").read()
src = src[:src.index('if __name__ == "__main__":')].replace("return pay - fees, first if first and first < 366 else None, fees, pay", "return coming[0][1] if coming and coming[0][0] < 366 else None")
exec(src)
T = dict(np.load(sys.argv[1])); T["cost"] = float(T["cost"])
wk = (T["day"] + 3) // 7
d = lambda s: int(np.datetime64(s).astype("datetime64[D]").astype(int))
for name, a, b in (("2016-23", "2016-01-01", "2024-01-01"), ("2024-26", "2024-01-01", "2027-01-01")):
    W = [w for w in np.unique(wk) if d(a) <= w * 7 - 3 < d(b)]; rows = {w: np.flatnonzero(wk == w) for w in W}
    rng, out = np.random.default_rng(3324), []
    for _ in range(8000):
        g = [W[(j + c) % len(W)] for j in rng.integers(0, len(W), 14) for c in range(4)][:53]
        v = year([(n * 7 + int(T["day"][i] + 3) % 7, i) for n, w in enumerate(g) for i in rows[w]], T, 2)
        if v is not None: out.append(v)
    v = np.array(out)
    print(f"{name}: first payout after the transfer, if it comes ({len(v) / 8000:.1%}): typical {np.median(v):.0f}, average {v.mean():.0f}, 1 in 10 under {np.percentile(v, 10):.0f}, 1 in 4 under {np.percentile(v, 25):.0f}, 1 in 4 over {np.percentile(v, 75):.0f}, 1 in 10 over {np.percentile(v, 90):.0f}; covers 154: {(v >= 154).mean():.1%}")
