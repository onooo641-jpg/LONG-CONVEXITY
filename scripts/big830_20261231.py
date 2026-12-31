"""BIG830 (docs/PREREG_BIG830_20261231.md): a trade at 8:36 New York after a big move on the 8:30 news"""
import itertools

import numpy as np
import pandas as pd

from scripts.cfdnight_20261226 import load

COST, S0, E, FLAT = 2.5e-4, 870, 876, 1315                                  # minutes after 18:00: 8:30, 8:36, 15:55
SIZES, STOPS, TARGETS, OUTS = (0, .05, .08, .12, .16, .20), (.125, .25), (8, None), (925, FLAT)


def main():
    days, (O, H, L, C) = load()
    yr = days.year.to_numpy()
    F = pd.DataFrame(C).ffill(axis=1).to_numpy()
    med = pd.Series(np.nanmax(H, 1) - np.nanmin(L, 1)).rolling(20).median().shift(1).to_numpy()
    ok = np.isfinite(O[:, S0]) & np.isfinite(O[:, E]) & np.isfinite(med)
    mv = F[:, E - 1] - O[:, S0]
    r0 = np.nanmax(np.where(np.isfinite(H[:, S0:E]), H[:, S0:E], -np.inf), 1) - np.nanmin(np.where(np.isfinite(L[:, S0:E]), L[:, S0:E], np.inf), 1)
    q, clean = np.abs(mv) / med, np.abs(mv) >= .5 * r0
    hi, lo = np.where(np.isfinite(H), H, -np.inf), np.where(np.isfinite(L), L, np.inf)
    ent, row = O[:, E], np.arange(len(yr))
    per = {"2010-19": yr <= 2019, "2020-23": (yr >= 2020) & (yr <= 2023), "2024-26": yr >= 2024, "2020-26": yr >= 2020}
    R = {}
    for w, st, tg, out in itertools.product((1, -1), STOPS, TARGETS, OUTS):
        d, S = w * np.sign(mv), st * med
        stop, goal = ent - d * S, ent + d * S * (tg or 1e9)
        up = (d > 0)[:, None]
        hs = np.where(up, lo[:, E:out] <= stop[:, None], hi[:, E:out] >= stop[:, None])
        hg = np.where(up, hi[:, E:out] >= goal[:, None], lo[:, E:out] <= goal[:, None])
        a, b = np.where(hs.any(1), hs.argmax(1), 10**6), np.where(hg.any(1), hg.argmax(1), 10**6)
        j = np.minimum(E + a, out - 1)
        op = O[row, j]
        fs = np.where(d * (op - stop) < 0, op, stop)
        px = np.where(np.isfinite(O[:, out]), O[:, out], F[:, out - 1])
        p = np.where((a <= b) & (a < 10**6), fs, np.where(b < 10**6, goal, px))       # stop and target in one minute = stop
        R[w, st, tg, out] = np.where(d != 0, (d * (p - ent) - COST * ent) / S, np.nan)

    def stat(k, m):
        w, st, tg, out, z, c = k
        v = R[w, st, tg, out][ok & m & (q >= z) & (clean | (not c))]
        v = v[np.isfinite(v)]
        return len(v), v.mean() if len(v) else np.nan, v.mean() / v.std() * len(v) ** .5 if len(v) > 2 else np.nan

    G = [(w, st, tg, out, z, c) for w, st, tg, out in R for z in SIZES for c in (False, True)]
    s1 = {k: stat(k, per["2010-19"]) for k in G}

    def near(k):
        w, st, tg, out, z, c = k
        i = SIZES.index(z)
        n = [(w, st, tg, out, SIZES[x], c) for x in (i - 1, i + 1) if 0 <= x < len(SIZES)] + [(w, .375 - st, tg, out, z, c), (w, st, None if tg else 8, out, z, c), (w, st, tg, out, z, not c)]
        return float(np.nanmedian([s1[x][2] for x in n]))

    name = lambda k: f"{'follow' if k[0] > 0 else 'fade  '} size >= {k[4]:.2f} {'clean' if k[5] else 'all  '} stop {k[1]:.3f} target {'8 stops' if k[2] else 'none   '} out {'9:25 ' if k[3] == 925 else '15:55'}"
    print(f"{ok.sum()} sessions with 8:30 bars, {len(G)} settings; mornings with a move of at least .08 of a day's range: {np.mean(q[ok] >= .08):.0%}, .12: {np.mean(q[ok] >= .12):.0%}, .20: {np.mean(q[ok] >= .2):.0%}")
    go = [k for k in G if s1[k][2] >= 3 and near(k) >= 1.5 and s1[k][0] >= 200]
    print("stage 1 (2010-19): settings with t of 3 or more:", sum(v[2] >= 3 for v in s1.values()), "| with good neighbours too:", len(go))
    for k in sorted(G, key=lambda k: -(s1[k][2] if s1[k][0] >= 200 else -9))[:8]:
        print("  ", name(k), "|", " | ".join("{}: n {} avg {:+.3f} t {:+.2f}".format(p, *stat(k, m)) for p, m in per.items()), f"| neighbours t {near(k):+.2f}")
    print("description, the bot's own shape at 8:36 (follow, clean, stop .125, 8 stops, 15:55):")
    for z in SIZES:
        k = (1, .125, 8, FLAT, z, True)
        print("  ", name(k), "|", " | ".join("{}: n {} avg {:+.3f} t {:+.2f}".format(p, *stat(k, m)) for p, m in per.items()))
    print("RESULT:", "goes to stage 2" if go else "FAIL at stage 1, closed")


if __name__ == "__main__":
    main()
