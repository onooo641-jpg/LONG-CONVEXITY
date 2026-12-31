"""LATEJOIN (docs/PREREG_LATEJOIN_20261231.md): join the day's trade late when the PC was late.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.latejoin_20261231 [early]   (early = 1 to 3 minutes, a description for trades placed by hand)"""
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.split_20261230 as Q
from scripts.simready import init

DS = (1, 2, 3) if "early" in ARGS else (4, 5, 10, 15, 20, 30, 45, 60, 90, 120, 180)


def main():
    G = Q.G = Q.A.G = init()
    Q.N = Q.A.N = G.N
    Q.A.T, Q.A.C = G.T, G.C
    base = Q.prepare()
    n, frac = len(Q.IX), Q.N._P["FRAC"]
    r0, clean, bad = np.zeros(n), base[:, 6] > 0, np.zeros(n, bool)
    R = {(a, D): np.zeros(n) for a in ("J1", "J2", "J3") for D in DS}
    J = {(a, D): np.zeros(n, bool) for a in ("J1", "J2", "J3") for D in DS}
    for k, (i, M) in enumerate(zip(Q.IX, Q.RNG)):
        o, h, l, c = Q.BARS[:, i]
        S, px, slip = .125 * M, o[6], Q.SLIP[k]
        d, _ = Q.signal(o, h, l, c, 6)
        if not np.isfinite(d * px) or not d or not np.isfinite(o[5] + o[7]):
            bad[k] = True
            continue
        r0[k] = (Q.leg(o, h, l, c, 6, d, S, 8 * S, slip)[0] - frac * px) / S
        adv = np.nan_to_num((px - l) if d > 0 else (h - px), nan=0.)
        fav = np.nan_to_num((h - px) if d > 0 else (px - l), nan=0.)
        for D in DS:
            j = 6 + D
            if not np.isfinite(o[j]):
                continue
            R["J3", D][k] = (Q.leg(o, h, l, c, j, d, S, 8 * S, slip)[0] - frac * o[j]) / S
            J["J3", D][k] = True
            if adv[6:j].max() >= S or fav[6:j].max() >= 8 * S:
                continue
            R["J1", D][k], J["J1", D][k] = R["J3", D][k], True
            s2, t2 = S + d * (o[j] - px), 8 * S - d * (o[j] - px)
            if s2 >= .5 * S and t2 > 0:
                R["J2", D][k] = (Q.leg(o, h, l, c, j, d, s2, t2, slip)[0] - frac * o[j]) / s2
                J["J2", D][k] = True
    yr = np.array([int(str(x)[:4]) for x in Q.N._P["real"].day])
    per = {"2010-15": yr < 2016, "2016-23": (yr >= 2016) & (yr < 2024), "2024-26": yr >= 2024}
    print(f"{n} evenings, {bad.sum()} without a usable open left out; on-time rows equal to the simulators' own: {np.abs(r0 - (base[:, 2] - frac * base[:, 1]) / base[:, 0])[~bad].max():.6f} largest difference")
    keep = {}
    for g, mg in (("clean mornings", clean), ("all mornings", np.ones(n, bool))):
        m = {p: mg & w & ~bad for p, w in per.items()}
        print(f"\n{g}: on time, stops per evening:", " | ".join(f"{p} {r0[x].mean():+.3f} (n {x.sum()})" for p, x in m.items()))
        for a in ("J1", "J2", "J3"):
            for D in DS:
                x = R[a, D]
                keep[g, a, D] = {p: x[y].mean() / r0[y].mean() for p, y in m.items()}
                t = {p: x[y].mean() / x[y].std() * y.sum() ** .5 for p, y in m.items()}
                print(f"  {a} {D:3d} min late: joined {J[a, D][m['2016-23']].mean():4.0%} / {J[a, D][m['2024-26']].mean():4.0%}",
                      " | ".join(f"{p} {x[y].mean():+.3f} = {keep[g, a, D][p]:4.0%} t {t[p]:+.1f}" for p, y in m.items()))
    ok = lambda a, D: all(keep[g, a, D][p] >= .4 for g in ("clean mornings", "all mornings") for p in ("2016-23", "2024-26"))
    for a in ("J1", "J2"):
        w = [D for i, D in enumerate(DS) if all(ok(a, x) for x in DS[:i + 1])]
        pos = all(R[a, D][(clean if g else np.ones(n, bool)) & per["2010-15"] & ~bad].mean() >= 0 for D in w for g in (0, 1))
        print(f"\n{a}: window {max(w) if w else 0} minutes, 2010-15 not negative inside it: {pos} ->", "PASS" if w and max(w) >= 10 and pos else "FAIL")


if __name__ == "__main__":
    main()
