"""FINESTOP (docs/PREREG_FINESTOP_20261231.md)
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.finestop_20261231 check | s1 ACCOUNT|ACCOUNT.. | s2 "ACCOUNT:arm:where|.." """
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.split_20261230 as Q
from scripts.simready import init

F = (.09, .10, .11, .14, .15, .16)
SIZE = {"B1": (.8, 1.14), "B2": (.6, 1.14), "Bx": (1.14, .8)}
ARMS = [*F, *SIZE, "V"]


def stop(f):
    """today's trade with a stop of f x M and today's target price"""
    out = np.zeros((len(Q.IX), 7))
    for n, (i, M) in enumerate(zip(Q.IX, Q.RNG)):
        o, h, l, c = Q.BARS[:, i]
        S, px = f * M, o[6]
        d, k = Q.signal(o, h, l, c, 6)
        if not np.isfinite(d * px) or not d or not np.isfinite(o[5] + o[7]):
            v = max(Q.REAL[n, 2], -S)
            out[n] = S, Q.REAL[n, 1], v, max(-v, 0.), max(v, 0.), 1., Q.EFF[n] >= .5
        else:
            out[n] = S, px, *Q.join([(1., Q.leg(o, h, l, c, 6, d, S, M, Q.SLIP[n]))]), 1., k >= .5
    return out


def factors(a):
    """risk of the day times this, known at the entry"""
    if a == "V":
        w = Q.RNG / Q.REAL[:, 1]
        return np.array([1. if n < 250 else .8 if w[n] < np.median(w[n - 250:n]) else 1.14 for n in range(len(w))])
    lo, hi = SIZE[a]
    return np.where(Q.EFF < .5, 1., np.where(Q.EFF < .7, lo, hi))


def setup():
    global G, N, TAB
    G = Q.G = Q.A.G = init()
    N = Q.N = Q.A.N = G.N
    Q.A.T, Q.A.C = G.T, G.C
    Q.OWN_T, own = N._P["t"], N._P["eff"]
    base = Q.prepare()
    Q.EXTRA = list(own)[len(base):]
    Q.BUDGET = {n: 154.5 if n == G.FP else 1.025 * ((84. if "FXIFY" in n else G.W[n][0].fee) + N.FEE2) + 10.5 for n in (G.FP, *G.W)}
    raw = {"now": base, **{f: stop(f) for f in F}}
    TAB = {}
    for e, w in (("66", Q.W), ("full", [1., 1.]), ("weak", [.9 * x for x in Q.W])):
        TAB |= {(a, e): (Q.table(x, w), x[:, 6]) for a, x in raw.items()}
        t, f = TAB["now", e]
        for a in (*SIZE, "V"):                                              # the simulators use S only for the size: risk / S
            TAB[a, e] = ({**t, "S": (np.array(t["S"]) / factors(a)).tolist()}, f)
    Q.TAB = TAB
    return base


def job(j):
    n, a, where, q, z, e, s, k = j
    ch, fu = (a if where in ("all", "ch") else "now", a if where in ("all", "rest") else "now")
    Q.use(*TAB[fu, e])
    Q.hook()
    N.ER = None
    N._P["fu"], N._P["ch"] = Q.six((fu, e)), Q.six((ch, e))
    f = (lambda p: G.first(n, p, "66", z, Q.A.never)[::2]) if n == G.FP else (lambda p: Q.A.life(n, "B", p, "66", z))
    return j, np.array([Q.A.totals(*f(p), Q.BUDGET[n]) for p in G.T.paths_y(q, s, k, Q.A.WEEKS)], float)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


if __name__ == "__main__":
    base = setup()
    if ARGS[0] == "check":
        x = stop(.125)
        print("stop 0.125 rebuilt = today's trade:", np.allclose(x, base))
        for a in ARMS:
            t, f = TAB[a, "66"]
            if a in F:
                r = Q.net(t)
                print(f"stop {a}: " + ", ".join(f"clean {r[m & (f > 0)].mean():+.3f} stops, wins {(r[m & (f > 0)] > 0).mean():.0%}; messy {r[m & (f <= 0)].mean():+.3f}" for m in Q.PER[:1]))
            else:
                g, r = factors(a), Q.net(TAB["now", "66"][0])
                m = Q.PER[0] & (f > 0)
                print(f"size {a}: clean mornings with less {np.mean(g[m] < 1):.0%}, result there {r[m & (g < 1)].mean():+.3f}, with more {r[m & (g > 1)].mean():+.3f} stops")
        J = [(G.FP, a, w, "16-23", False, "66", 2955, 40) for a, w in (("now", "all"), (.15, "ch"), (.15, "rest"), (.15, "all"))]
        r = many(J)
        Q.RAW = {"now": base}
        Q.TAB = {"now": TAB["now", "66"]}
        old = Q.job((G.FP, "plain", "16-23", False, 2955, 40))[1]
        print("today's plan through this script = the simulator, histories of 40 that differ:", int((old != r[J[0]]).any(1).sum()), "| changed by the three places:", *(int((old != r[j]).any(1).sum()) for j in J[1:]))
    if ARGS[0] == "s1":
        go = []
        for n in " ".join(ARGS[1:]).split("|"):
            n = G.FP if n == "FP" else n
            sd, k = (range(2955, 2959), 500) if n == G.FP else (range(2955, 2957), 400)
            A = [("now", "all")] + [(a, w) for a in ARMS for w in ("all", "ch", "rest")]
            r = many([(n, a, w, "16-23", False, "66", s, k) for a, w in A for s in sd])
            y = {x: np.concatenate([r[n, *x, "16-23", False, "66", s, k] for s in sd]) for x in A}
            b, ok = Q.key(y["now", "all"]), []
            print(f"\n## {n}\n{'today':11s} {Q.show(y['now', 'all'])}")
            gain = {x: Q.key(v)[0] / b[0] - 1 for x, v in y.items()}
            for a, w in A[1:]:
                v = Q.key(y[a, w])
                bad = [t for t, c in (("money", gain[a, w] < .03), ("paid", v[1] < b[1]), ("day", v[2] > b[2]), ("cash", v[3] > b[3] + 1e-9)) if c]
                if a in F:
                    i = F.index(a)
                    near = [F[j] for j in (i - 1, i + 1) if 0 <= j < len(F) and (F[j] < .125) == (a < .125)]
                    bad += ["neighbour"] if any(gain[x, w] < 0 for x in near) else []
                bad += ["control"] if a == "Bx" else []
                ok += [] if bad else [(gain[a, w], a, w)]
                print(f"{str(a):6s}{w:5s} {Q.show(y[a, w])} | {gain[a, w]:+.1%} {'GOES ON' if not bad else ', '.join(bad)}", flush=True)
            go += [f"{n}:{a}:{w}" for _, a, w in sorted(ok, key=lambda x: -x[0])[:2]]
        print("\nGO|" + "|".join(go))
    if ARGS[0] == "s2":
        for g in " ".join(ARGS[1:]).split("|"):
            n, a, w = g.split(":")
            n = G.FP if n == "FP" else n
            a = float(a) if a[0] == "0" else a
            sd = range(2961, 2969) if n == G.FP else range(2961, 2965)
            cells = [(q, z, "66") for q in N.POOLS for z in (False, True)] + [(q, False, e) for q in N.POOLS for e in ("full", "weak")]
            r = many([(n, x, v, *c, s, 500) for x, v in (("now", "all"), (a, w)) for c in cells for s in sd])
            bad, G4 = [], []
            print(f"\n## {n}: {a} {w}")
            for c in cells:
                o, v = (np.concatenate([r[n, *x, *c, s, 500] for s in sd]) for x in (("now", "all"), (a, w)))
                i, k = Q.key(o), Q.key(v)
                lab = f"{c[0]} {'quick' if c[1] else 'slow'} {c[2]}"
                if c[2] == "66":
                    G4.append(k[0] / i[0] - 1)
                    bad += [f"{lab} {t}" for t, x in (("money", k[0] < i[0]), ("paid", k[1] < i[1]), ("day", k[2] > i[2]), ("cash", k[3] > 1.01 * i[3])) if x]
                else:
                    bad += [f"{lab} money"] if k[0] < i[0] else []
                print(f"{lab:17s} today {Q.show(o)}\n{'':17s} new   {Q.show(v)} | {k[0] / i[0] - 1:+.1%}", flush=True)
            bad += ["average gain under 3%"] if np.mean(G4) < .03 else []
            print(f"RESULT|{n}|{a}|{w}|{'FAIL' if bad else 'PASS'}|{np.mean(G4):+.1%}|{'; '.join(bad)}", flush=True)
