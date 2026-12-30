"""CFDADAPT stage 1 and 2 (docs/PREREG_CFDADAPT_20261230.md). uv run python -W ignore scripts/cfdadapt_20261230.py check | stage1 | stage2 <version> <version>"""
import glob
import sys

import numpy as np
import pandas as pd

MIN = (573, 575, 576, 580, 585, 590, 600, 630)


def days(first="2009-10-01"):
    b = pd.concat([pd.read_parquet(f)[["ts", "open", "high", "low", "close"]] for f in sorted(glob.glob("data/raw/NQ_v_0_1m_*.parquet"))]).drop_duplicates("ts").sort_values("ts")
    b = b[b.ts >= first]
    t = b.ts.dt.tz_convert("America/New_York")
    b["m"], b["day"] = t.dt.hour * 60 + t.dt.minute, t.dt.date
    b = b[(b.m >= 570) & (b.m < 955)]
    g = b.groupby("day").agg(h=("high", "max"), l=("low", "min"), n=("m", "size"))
    g = g[g.n >= 200]
    med = (g.h - g.l).rolling(20).median().shift(1)
    out = []
    for d, z in b.groupby("day"):
        M, m = med.get(d, np.nan), z.m.to_numpy()
        if M == M and m[0] == 570 and len(m) >= 70:
            out.append((d, .125 * M, m, *(z[c].to_numpy(float) for c in ("open", "high", "low", "close"))))
    return out


class Day:
    def __init__(s, x):
        s.d, s.S, s.m, s.O, s.H, s.L, s.C = x
        s.hi, s.lo = np.maximum.accumulate(s.H), np.minimum.accumulate(s.L)

    def at(s, E):
        """bar whose open is the entry, and the move and cleanness known from the bars before it"""
        j = int(np.searchsorted(s.m, E))
        if j >= len(s.m) or s.m[j] > E + 3:
            return None
        mv = s.C[j - 1] - s.O[0]
        return j, mv, abs(mv) / max(s.hi[j - 1] - s.lo[j - 1], .01)

    def run(s, j, d, e=None):
        """stops after costs; e = a limit fill inside bar j (then its target does not count in that bar)"""
        lim, e = e is not None, s.O[j] if e is None else e
        up, dn = (s.H[j:] - e, e - s.L[j:]) if d > 0 else (e - s.L[j:], s.H[j:] - e)
        a, q = dn >= s.S, up >= 8 * s.S
        if lim:
            q[0] = False
        a, q = (int(np.argmax(v)) if v.any() else 10**6 for v in (a, q))
        r = -1. if a <= q and a < 10**6 else 8. if q < 10**6 else d * (s.C[-1] - e) / s.S
        return r - (1 + 7.5e-5 * e) / s.S

    def fixed(s, E, clean, side=None):
        k = s.at(E)
        if k is None or not k[1] or clean and k[2] < .5:
            return 0., 0
        d = int(np.sign(k[1]))
        return (0., 0) if side is not None and d != side else (s.run(k[0], d), d)


def book(D, name, clean, off=0):
    """result per day in stops after costs"""
    v, p = name[0], name[1:]
    if v == "B":
        return np.array([x.fixed(576 + off, clean)[0] for x in D])
    if v == "A":
        n, T = int(p), np.array([[x.fixed(E + off, clean)[0] for E in MIN] for x in D])
        mon, out, pick = [str(x.d)[:7] for x in D], np.zeros(len(D)), MIN.index(576)
        c = np.vstack([np.zeros(len(MIN)), T.cumsum(0)])
        for i in range(len(D)):
            if i and mon[i] != mon[i - 1] and i >= n:
                pick = int(np.argmax(c[i] - c[i - n]))
            out[i] = T[i, pick]
        return out
    out = np.zeros(len(D))
    for i, x in enumerate(D):
        M = 8 * x.S
        if v in "EDL":
            q = float(p)
            times = range(572, 577) if v == "E" else range(572, 631) if v == "D" else (576, 580, 585, 590, 600, 630)
            for E in times:
                k = x.at(E + off)
                if k and k[1] and (abs(k[1]) >= q * M and (v != "E" or k[2] >= .5) or v == "E" and E == 576):
                    if not clean or k[2] >= .5:
                        out[i] = x.run(k[0], int(np.sign(k[1])))
                    break
        elif v == "S":
            side = None
            parts = {"1": (576, 590), "2": (575, 576, 577), "3": (576, 580, 585, 590)}[p]
            for E in parts:
                r, d = x.fixed(E + off, clean, side)
                out[i] += r / len(parts)
                side = side if side is not None else d or None
        elif v == "P":
            k = x.at(576 + off)
            if k and k[1] and (not clean or k[2] >= .5):
                d, z = int(np.sign(k[1])), .25 if p in "13" else .5
                j, e = k[0], x.O[k[0]] - np.sign(k[1]) * z * x.S
                f = next((n for n in range(j, len(x.m)) if x.m[n] < 590 + off and (x.L[n] <= e - 1 if d > 0 else x.H[n] >= e + 1)), None)
                if f is not None:
                    out[i] = x.run(f, d, e)
                elif p in "12":
                    n = x.at(590 + off)
                    out[i] = x.run(n[0], d) if n else 0.
    return out


NAMES = ["A250", "A500", "A1000", "E.10", "E.15", "E.20", "D.15", "D.25", "D.35", "L.10", "L.15", "L.20", "S1", "S2", "S3", "P1", "P2", "P3", "P4"]


def t(x):
    return x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if x.std() else 0.


if __name__ == "__main__":
    D = [Day(x) for x in days()]
    y = np.array([x.d.year for x in D])
    per = {"16-23": (y >= 2016) & (y <= 2023), "16-19": (y >= 2016) & (y <= 2019), "20-23": (y >= 2020) & (y <= 2023), "10-15": y <= 2015, "24-26": y >= 2024}
    if sys.argv[1] == "check":
        b = book(D, "B", False)
        print("base, every morning 2016-23 / 2024-26:", round(b[per["16-23"]].sum(), 1), round(b[per["24-26"]].sum(), 1), "(entrytimes: +111.4 / +148.8)")
        # nothing may change when the future is cut off: later bars than the decision do not alter side or minute
        r = np.random.default_rng(1)
        x = D[3000]
        for E in (572, 576, 590):
            j = x.at(E)[0]
            y2 = Day((x.d, x.S, x.m, *(np.concatenate([a[:j], a[j:] + r.normal(0, 50)]) for a in (x.O, x.H, x.L, x.C))))
            print(E, "decision unchanged with another future:", x.at(E)[1:] == y2.at(E)[1:])
        c = [Day((z.d, z.S, z.m, *(q * 1. for q in (z.O, z.H, z.L, z.C)))) for z in D[2000:2300]]
        print("E with an impossible distance = base:", np.array_equal(book(c, "E9", False), book(c, "B", False)), "| L with no distance = base:", np.array_equal(book(c, "L0", False), book(c, "B", False)))
    for clean in (False, True):
        if sys.argv[1] == "stage1":
            b = book(D, "B", clean)
            print("\nCLEAN ONLY" if clean else "EVERY MORNING", "| 09:36 as now:", ", ".join(f"{k} {b[per[k]].sum():+.1f}" for k in list(per)[:4]))
            for n in NAMES:
                x = book(D, n, clean)
                g = {k: x[per[k]].sum() - b[per[k]].sum() for k in list(per)[:4]}
                q = t((x - b)[per["16-23"]])
                ok = x[per["16-23"]].sum() >= 1.1 * b[per["16-23"]].sum() and q >= 2 and min(g["16-19"], g["20-23"], g["10-15"]) > 0
                print(f"{n:6s} 2016-23 {x[per['16-23']].sum():+7.1f} | more than now {g['16-23']:+7.1f} (t {q:+.1f}) | 2016-19 {g['16-19']:+6.1f} | 2020-23 {g['20-23']:+6.1f} | 2010-15 {g['10-15']:+6.1f} | {'GOES ON' if ok else '-'}")
        if sys.argv[1] == "stage2":
            for n in sys.argv[2:]:
                for off in (0, 1):
                    x, b = book(D, n, clean, off), book(D, "B", clean, off)
                    print("clean" if clean else "every", n, "one minute later" if off else "", {k: (round(x[v].sum(), 1), round(b[v].sum(), 1)) for k, v in per.items()})
