"""TOKYOBAR (calculation with made-up trades, no market tested): how good must a trade at the Tokyo open be to help plan C?
The day at FundingPips starts at 21:00/22:00 UTC, so the Tokyo trade (00:05 UTC) comes before the Nasdaq trade of the same day and both share the daily loss limit.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.tokyobar_20270102 EDGES SHARES HISTORIES"""
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.finestop_20261231 as F

Q = F.Q
DAY = 1440
SEEDS = range(3165, 3173)
SAFE = 1.7                                                                 # a trade after a loss of the same day may lose 1.7 stops before it touches the daily limit; under 0.3% it is skipped


def patch(x):
    """two trades a day: the daily loss limit counts from the start of the day, the second trade gets what is left of it"""
    E = Q.G.E
    x = E.sub(x, "    did = False\n    while True:\n", "    did, dday, dpl, bal0 = False, -1, 0., 0.\n    while True:\n")
    x = E.sub(x, "        day = t0 // DAY\n", "        day = t0 // DAY\n        if day != dday:\n            dday, dpl, bal0 = day, 0., bal\n")
    x = E.sub(x, "        did = True\n        if ork:\n", "        did = True\n        if i >= M0:\n            rk *= PHI\n        rk = min(rk, ((.03 if three else .02) * (K + bal0) + dpl) / K / SAFE) if dpl < 0 else rk\n        if rk < .003:\n            did = False\n            continue\n        if ork:\n")
    x = E.sub(x, "        limit = (.03 if three else .02) * (K + bal if a.daybal else K)\n", "        limit = (.03 if three else .02) * (K + bal0) + dpl\n")
    x = E.sub(x, "        bal += net\n        if not funded:\n", "        bal += net\n        dpl += net\n        if not funded:\n")
    return E.sub(x, "            funded, bal, due, start_day, base = False, 0., None, -1, 0.\n", "            funded, bal, due, start_day, base = False, 0., None, -1, 0.\n            dday = -1\n")


def extend(e, share, seed=5):
    """trade lists twice as long: place M + i = the Tokyo trade on the day of Nasdaq trade i (made up: a clean Nasdaq trade of the same years, winners scaled to an average of e stops after costs)"""
    P, N = Q.N._P, Q.N
    t, f = F.TAB["now", "66"]
    M = len(P["ent"])
    a = {c: np.array(t[c], float) for c in t}
    k = len(a["S"])
    g, clean, old = np.random.default_rng(seed), np.asarray(f, float)[:k] > 0, Q.OLD[:k]
    on = g.random(M) < share
    j = np.zeros(M, int)
    for m in (old, ~old):
        d = np.flatnonzero(m)
        j[d] = g.choice(np.flatnonzero(m & clean), len(d))
    j[k:] = g.choice(np.flatnonzero(~old & clean), M - k)
    b = {c: a[c][j].copy() for c in a}
    fr = P["FRAC"]
    for m in (old, ~old):
        d = np.flatnonzero(np.r_[m, np.zeros(M - k, bool)] & on)          # the average of the days that are really traded
        r = lambda w: ((np.where(b["pts"][d] > 0, b["pts"][d] * w, b["pts"][d]) - fr * b["px"][d]) / b["S"][d]).mean()
        lo, hi = .2, 3.
        for _ in range(40):
            w = (lo + hi) / 2
            lo, hi = (w, hi) if r(w) < e else (lo, w)
        up = d[b["pts"][d] > 0]
        b["pts"][up] *= w
        b["mfe"][up] = np.maximum(b["mfe"][up] * w, b["pts"][up])
    full = {c: [*a[c], *np.zeros(M - k), *b[c]] for c in a}
    return full, on, M


def setup(e, share, phi, seed=5):
    global OLDP
    N, P = Q.N, Q.N._P
    OLDP = globals().get("OLDP") or dict(P)                                # every job starts from the untouched lists
    P.update(OLDP)
    Q.use(*F.TAB["now", "66"])
    exec(patch(Q.A.T.x), N.__dict__)
    full, on, M = extend(e, share, seed)
    P["t"] = {**P["t"], "66": full}
    ent = np.array(P["ent"])
    P["ent"] = [*P["ent"], *(ent // DAY * DAY + 5).tolist()]
    P["ex"] = [*P["ex"], *(ent // DAY * DAY + 300).tolist()]
    P["eff"] = [*P["eff"], *[1.] * M]
    for c in ("NEWS", "zone", "cal", "speech", "slip", "cal2", "fomc", "skip", "late", "fedday"):
        v = np.asarray(P[c])
        P[c] = np.r_[v, np.full(M, 9. if c == "slip" else 0, v.dtype if c != "slip" else float)]
    N.M0, N.PHI, N.SAFE = M, phi, SAFE
    return on, M


def job(j):
    e, share, phi, q, s, k = j
    on, M = setup(e, share, phi, s)                                        # another made-up Tokyo table for every seed
    G = Q.G
    f = lambda p: [y for i, sh in p for y in (((M + i, sh), (i, sh)) if on[i] else ((i, sh),))]
    return j, np.array([Q.A.totals(*G.first(G.FP, f(p), "66", False, Q.A.never)[::2], 154.5) for p in G.T.paths_y(q, s, k, Q.A.WEEKS)], float)


def main():
    F.setup()
    E, SH, k = [float(x) for x in ARGS[0].split(",")], [float(x) for x in ARGS[1].split(",")], int(ARGS[2])
    J = [(0., 0., 1., q, s, k) for q in Q.N.POOLS for s in SEEDS] + [(e, .5, phi, q, s, k) for e in E for phi in SH for q in Q.N.POOLS for s in SEEDS]
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(job, J, chunksize=1))
    f = lambda y: (y[:, 0].mean(), np.mean(y[:, 1] < 366), np.median(y[y[:, 1] < 366, 1]), np.median(y[:, 1]), y[:, 2].mean(), np.mean(y[:, 0] < 0))
    for e, sh, phi in [(0., 0., 1.)] + [(e, .5, phi) for e in E for phi in SH]:
        v = [f(np.concatenate([r[e, sh, phi, q, s, k] for s in SEEDS])) for q in Q.N.POOLS]
        print(f"{'today, no Tokyo trade' if not sh else f'Tokyo {e:+.2f} stops, size x{phi:g}':34s} | first year {v[0][0]:5,.0f} / {v[1][0]:5,.0f} | paid {v[0][1]:.1%} / {v[1][1]:.1%} | typical day if paid {v[0][2]:3.0f} / {v[1][2]:3.0f} | "
              f"middle of all {v[0][3]:3.0f} / {v[1][3]:3.0f} | own cash {v[0][4]:5.1f} / {v[1][4]:5.1f} | below zero {v[0][5]:.0%} / {v[1][5]:.0%}")


if __name__ == "__main__":
    main()
