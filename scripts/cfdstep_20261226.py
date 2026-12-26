"""CFDSTEP (docs/PREREG_CFDSTEP_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdstep_20261226 check | s1 | s2 "firm:M,..." """
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdorder_20261226 as O

P, R, N, X, C, FP, DAY = O.P, O.R, O.N, O.X, O.C, O.FP, O.DAY


class Step:
    """one account at a time: size 0 = $10K, size 1 = $100K, bought instead when M of its fees stay after paying it"""

    def __init__(self, path, small, big, edge, M):
        self.path, self.spec, self.edge, self.M = path, (small, big), edge, M
        self.b, self.g, self.debt, self.k, self.nbig, self.big_days, self.days = {}, {}, {}, 0, 0, 0, 0

    def pot(self, t):
        return sum(v for b in self.b.values() for w, v in b.ev if w <= t)

    def open(self, k, t=None):
        F, a = self.spec[k]
        b = self.b[k] = P.Book(self, k, self.path, F, a, self.edge)
        self.g[k] = b.mk(False)
        next(self.g[k])
        if t is not None:
            b.ev[0] = (t, b.ev[0][1])

    def failed(self, k, t, fee):
        self.debt[k] = fee
        cost = self.spec[1][0].fee + self.spec[1][0].act                    # FXIFY: $5 now, $1,029 after the pass
        big = self.M is not None and self.pot(t) - cost >= self.M * cost
        self.next = 1 if big else 0
        self.when = t

    def run(self):
        ent, lo, hi = N._P["ent"], *(int(np.datetime64(N._P[k], "m").astype("int64")) for k in ("LO", "HI"))
        self.open(0)
        self.next = None
        for i, sh in self.path:
            t0 = ent[i] + sh * DAY
            if t0 < lo or t0 >= hi:
                continue
            self.b[self.k].t = t0
            self.days += 1
            self.big_days += self.k
            self.g[self.k].send((i, sh, True))
            if self.next is not None:
                self.k, self.next = self.next, None
                self.nbig += self.k
                if self.k not in self.b:
                    self.open(self.k, self.when)
                else:
                    self.b[self.k].buy(self.when, self.debt.pop(self.k))
        return sorted((x for b in self.b.values() for x in b.ev), key=lambda x: x[0]), sorted(x for b in self.b.values() for x in b.req), lo


def big():
    now, out = R.setup(), {}
    for n in V:
        m = "FundingPips Flex" if n == FP else n[:-4]
        F = R.FIRMS[m]
        if n.startswith("FXIFY") or "Flex" in n and n != FP:
            F = replace(F, daily=.01, evals=tuple((e[0], .01, *e[2:]) for e in F.evals) if "Flex" in n else F.evals)
        out[n] = (F, now[m])
    return out


def job(j):
    key, n, M, z, e, q, s = j
    f = lambda x: (x[0], C.ends(*x, z))
    out = []
    for p in N.paths(q, s):
        w = Step(p, f(V[n]), f(B[n]), e, M)
        ev, req, lo = w.run()
        c = np.cumsum([v for _, v in ev])
        out.append((*N.stats((ev, req, lo)), w.nbig / N._P["YRS"], w.big_days / w.days, (np.maximum.accumulate(c) - c).max()))
    return key, np.array(out)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=1))


show = lambda o: f"{o[:, 0].mean():6,.0f} median {np.median(o[:, 0]):6,.0f} | day {N.med(o[:, 2]):3.0f} slow {N.med(o[:, 2], .9):3.0f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):5.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%} | $100K bought/yr {o[:, 8].mean():.1f}, {o[:, 9].mean():.0%} of days | worst fall bad case {N.med(o[:, 10], .95):6,.0f}"

if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    V = C.arms()
    B = big()
    if ARGS[0] == "check":
        for n, (F, a) in V.items():
            bad = 0
            for p in N.paths("16-23", 7, 60):
                x, y = Step(p, (F, a), B[n], "66", None).run(), C.World(p, F, a, "66", None).run()
                bad += not np.allclose(N.stats(x), N.stats(y), equal_nan=True)
            print(n, "different", bad, "of 60 | $100K:", B[n][0].fee, B[n][0].size, B[n][0].daily, flush=True)
    if ARGS[0] == "s1":
        SS = (411, 412)
        r = many([((n, M, s), n, M, 0, "66", "16-23", s) for n in V for M in (None, 0, 1, 2) for s in SS])
        for n in V:
            al = lambda M: np.concatenate([r[n, M, s] for s in SS])
            o, best = al(None), None
            print(f"{n:24s} now  {show(o)}")
            for M in (0, 1, 2):
                w = al(M)
                g, bad = X.gain(o, w)[0], X.worse(o, w)
                print(f"{n:24s} M={M}  {show(w)} | {g:+.0%} {bad or 'not worse'} | below the $10K result {np.mean(w[:, 0] < o[:, 0]):.0%}")
                if not bad and g >= .1 and (best is None or g > best[0]):
                    best = (g, M)
            print(f"PICK {n}:{best[1] if best else 'none'}", flush=True)
    if ARGS[0] == "s2":
        SS = range(413, 417)
        for x in ARGS[1].split(","):
            n, M = next(v for v in V if v.startswith(x.split(":")[0])), int(x.split(":")[1])
            r = many([((v, z, e, q, s), n, m, z, e, q, s) for v, m in (("o", None), ("w", M)) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
            al = lambda v, z, e, q: np.concatenate([r[v, z, e, q, s] for s in SS])
            fail = []
            for z, t in enumerate(("slow", "quick")):
                for q in N.POOLS:
                    o, w = al("o", z, "66", q), al("w", z, "66", q)
                    g, bad = X.gain(o, w)[0], X.worse(o, w)
                    print(f"{n:24s} {t:5s} {q} now {show(o)}\n{n:24s} {t:5s} {q} new {show(w)} | {g:+.0%} {bad or 'not worse'} | below the $10K result {np.mean(w[:, 0] < o[:, 0]):.0%}")
                    fail += [f"{t} {q} {b}" for b in bad] + ([f"{t} {q} gain"] if g < .1 else [])
                    fail += [f"{t} {q} {e} profit" for e in ("full", "bad") if al("w", z, e, q)[:, 0].mean() < al("o", z, e, q)[:, 0].mean()]
            print(f"RESULT {n} M={M}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)
