"""AUDITLUCK (answers to the outside audit of 2 Jan 2027, nothing is tuned): random sides 10,000 times, the years 2010-15, and how the account does with longer stretches of real history in one piece
uv run python -W ignore scripts/auditluck_20270102.py sides | regimes FILE"""
import sys
import numpy as np

if sys.argv[1] == "sides":
    import pandas as pd
    src = open("scripts/rawaudit_20270102.py").read()
    exec(src[:src.index("z = dict(np.load")].replace('"2015-01-01"', '"2010-06-07"'))
    D = lambda s: int(np.datetime64(s).astype("datetime64[D]").astype(int))
    cost, g = 7.5e-5 * x[:, 6] / x[:, 5], np.random.default_rng(3333)
    for n, a, b in (("2010-15", "2010-06-07", "2016-01-01"), ("2016-23", "2016-01-01", "2024-01-01"), ("2024-26", "2024-01-01", "2027-01-01")):
        k = (x[:, 0] >= D(a)) & (x[:, 0] < D(b)) & (x[:, 1] > 0)
        s, o = x[k, 2] - cost[k], x[k, 3] - cost[k]
        r = np.array([np.where(g.random(k.sum()) < .5, s, o).mean() for _ in range(10000)])
        print(f"{n}: {k.sum()} clean trades, bot {s.mean():+.3f} stops; random sides 10,000 times: average {r.mean():+.3f}, best {r.max():+.3f}, as good as the bot {np.mean(r >= s.mean()):.2%}")
else:
    src = open("scripts/handcheck_20270102.py").read()
    exec(src[:src.index('if __name__ == "__main__":')])
    T = dict(np.load(sys.argv[2])); T["cost"] = float(T["cost"])
    wk = (T["day"] + 3) // 7
    d = lambda s: int(np.datetime64(s).astype("datetime64[D]").astype(int))
    def say(name, out):
        m, p = np.array([v[0] for v in out]), np.array([v[1] is not None for v in out])
        print(f"{name}: first year average {m.mean():,.0f}, typical {np.median(m):,.0f} | paid {p.mean():.1%} | below zero {(m < 0).mean():.1%}")
    for name, a, b in (("2016-23", "2016-01-01", "2024-01-01"), ("2024-26", "2024-01-01", "2027-01-01")):
        W = [w for w in np.unique(wk) if d(a) <= w * 7 - 3 < d(b)]; rows = {w: np.flatnonzero(wk == w) for w in W}
        play = lambda g: year([(n * 7 + int(T["day"][i] + 3) % 7, i) for n, w in enumerate(g) for i in rows[w]], T, 2)
        for L in (4, 13, 26):
            g = np.random.default_rng(3334)
            say(f"{name}, pieces of {L} weeks", [play([W[(j + c) % len(W)] for j in g.integers(0, len(W), 53 // L + 1) for c in range(L)][:53]) for _ in range(5000)])
        say(f"{name}, real history in one piece, every possible starting week ({len(W) - 52})", [play(W[i:i + 53]) for i in range(len(W) - 52)])
