"""CFDSTEP3 (docs/PREREG_CFDSTEP3_20261227.md): COSTLIM=1 uv run python -u -m scripts.cfdstep3_20261227 check | s1 A|B|C | s2 "firm:arm" | stress "firm:arm" """
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdstep_20261226 as T

C, R, N, X, FP, DAY = T.C, T.R, T.N, T.X, T.FP, T.DAY
ARMS = {"M16": (16, 0), "M32": (32, 0), "Y8": (8, 365), "Y16": (16, 365)}


class Late(T.Step):
    after = 0

    def failed(self, k, t, fee):
        lo = int(np.datetime64(N._P["LO"], "m").astype("int64"))
        m, self.M = self.M, self.M if (t - lo) // DAY >= self.after else None
        super().failed(k, t, fee)
        self.M = m


def job(j):
    key, n, arm, z, e, q, s, stress = j
    f = lambda x: (x[0], C.ends(*x, z))
    up = [f(x) for x in T.B[n]]
    if stress == "cut":
        up = [(replace(F, split=F.split * .7, hi=(F.hi[0], F.hi[1] * .7) if F.hi else ()), a) for F, a in up]
    if stress == "days":
        up = [(replace(F, pdays=4), a) for F, a in up]
    out = []
    for p in N.paths(q, s):
        w = Late(p, [f(T.V[n]), *up], e, ARMS[arm][0] if arm else None)
        w.after = ARMS[arm][1] if arm else 0
        ev, req, lo = w.run()
        c = np.cumsum([v for _, v in ev])
        out.append((*N.stats((ev, req, lo)), w.nbig / N._P["YRS"], w.big_days / w.days, (np.maximum.accumulate(c) - c).max(), sum(v for t, v in ev if 365 < (t - lo) // DAY <= 730)))
    return key, np.array(out)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=1))


show = lambda o: (f"{o[:, 0].mean():6,.0f} median {np.median(o[:, 0]):6,.0f} | day {N.med(o[:, 2]):3.0f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):4.0f} | year 1 {np.median(o[:, 4]):6,.0f}, year 2 {np.median(o[:, 11]):6,.0f} | "
                  f"red {np.mean(o[:, 4] < 0):4.1%} | bigger {o[:, 9].mean():3.0%} of days | worst fall {np.median(o[:, 10]):5,.0f}")


def judge(o, w):
    return X.worse(o, w) + (["gain"] if w[:, 0].mean() < 1.1 * o[:, 0].mean() else []) + (["median"] if np.median(w[:, 0]) < np.median(o[:, 0]) else []) + (["year 2"] if np.median(w[:, 11]) < np.median(o[:, 11]) else [])


tail = lambda o, w: f"{w[:, 0].mean() / o[:, 0].mean() - 1:+.0%}, below the $10K plan {np.mean(w[:, 0] < o[:, 0]):.0%}"

if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    T.V = C.arms()
    T.B = T.big()
    names = list(T.V)
    if ARGS[0] == "check":
        for n in names:
            bad = sum(not np.allclose(N.stats(Late(p, [T.V[n], *T.B[n]], "66", None).run()), N.stats(C.World(p, *T.V[n], "66", None).run()), equal_nan=True) for p in N.paths("16-23", 7, 25))
            print(n, "different", bad, "of 25")
    if ARGS[0] == "s1":
        SS = (1801, 1802)
        pick = [n for i, n in enumerate(names) if "ABC"[i % 3] == ARGS[1]]
        r = many([((n, a, s), n, a, 0, "66", "16-23", s, "") for n in pick for a in (None, *ARMS) for s in SS])
        for n in pick:
            al = lambda a: np.concatenate([r[n, a, s] for s in SS])
            o, ok = al(None), {}
            print(f"{n}\n  $10K plan {show(o)}")
            for a in ARMS:
                w = al(a)
                bad = judge(o, w)
                print(f"  {a:9s} {show(w)} | {tail(o, w)} {bad or 'not worse'}")
                if not bad:
                    ok[a] = w[:, 0].mean()
            print("  PICK", f"{n}:{max(ok, key=ok.get)}" if ok else "none", flush=True)
    if ARGS[0] == "s2":
        SS = range(1811, 1817)
        n, a = ARGS[1].split(":")
        r = many([((v, z, e, q, s), n, v, z, e, q, s, "") for v in (None, a) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
        fail = []
        for z, t in enumerate(("slow", "quick")):
            for q in N.POOLS:
                al = lambda v, e="66": np.concatenate([r[v, z, e, q, s] for s in SS])
                o, w = al(None), al(a)
                bad = judge(o, w)
                ex = {e: (al(None, e)[:, 0].mean(), al(a, e)[:, 0].mean()) for e in ("full", "bad")}
                bad += [e for e, (x, y) in ex.items() if y < x]
                fail += bad
                print(f"{t:5s} {q} now {show(o)}\n{t:5s} {q} new {show(w)} | {tail(o, w)} | full {ex['full'][0]:,.0f} -> {ex['full'][1]:,.0f}, bad {ex['bad'][0]:,.0f} -> {ex['bad'][1]:,.0f} {bad or 'ok'}")
        print("RESULT", n, a, "FAIL " + ", ".join(sorted(set(fail))) if fail else "PASS", flush=True)
    if ARGS[0] == "stress":
        SS = range(1811, 1814)
        for x in ARGS[1].split(","):
            n, a = x.split(":")
            K = ["", "cut", *(["days"] if n == FP else [])]
            r = many([((None, "", q, s), n, None, 0, "66", q, s, "") for q in N.POOLS for s in SS] + [((a, k, q, s), n, a, 0, "66", q, s, k) for k in K for q in N.POOLS for s in SS])
            for q in N.POOLS:
                al = lambda v, k: np.concatenate([r[v, k, q, s] for s in SS])
                o = al(None, "")
                print(f"{n} {q} $10K plan {o[:, 0].mean():,.0f} | " + " | ".join(f"{k or 'as tested'} {al(a, k)[:, 0].mean():,.0f} ({al(a, k)[:, 0].mean() / o[:, 0].mean() - 1:+.0%})" for k in K), flush=True)
