"""CFDSTEP (docs/PREREG_CFDSTEP_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdstep_20261226 check | s1 | s2 "firm:M,..." | info """
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdorder_20261226 as O

P, R, N, X, C, FP, DAY = O.P, O.R, O.N, O.X, O.C, O.FP, O.DAY


class Step:
    """one account at a time. rungs = [$10K, ..., $100K]; after a failure the largest rung is bought whose cost leaves M x its cost, else the first"""

    def __init__(self, path, rungs, edge, M):
        self.path, self.spec, self.edge, self.M = path, rungs, edge, M
        self.b, self.g, self.debt, self.k, self.nbig, self.big_days, self.days, self.nxt = {}, {}, {}, 0, 0, 0, 0, None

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
        self.debt[k], self.when, self.nxt = fee, t, 0
        if self.M is not None:
            pot = self.pot(t)
            for x in range(1, len(self.spec)):
                cost = self.spec[x][0].fee + self.spec[x][0].act            # FXIFY: $5 now, the rest after the pass
                if pot - cost >= self.M * cost:
                    self.nxt = x

    def run(self):
        ent, lo, hi = N._P["ent"], *(int(np.datetime64(N._P[k], "m").astype("int64")) for k in ("LO", "HI"))
        self.open(0)
        for i, sh in self.path:
            t0 = ent[i] + sh * DAY
            if t0 < lo or t0 >= hi:
                continue
            self.b[self.k].t = t0
            self.days += 1
            self.big_days += self.k > 0
            self.g[self.k].send((i, sh, True))
            if self.nxt is not None:
                self.k, self.nxt = self.nxt, None
                self.nbig += self.k > 0
                if self.k not in self.b:
                    self.open(self.k, self.when)
                else:
                    self.b[self.k].buy(self.when, self.debt.pop(self.k))
        return sorted((x for b in self.b.values() for x in b.ev), key=lambda x: x[0]), sorted(x for b in self.b.values() for x in b.req), lo


E = 1.1                                                                     # euro to dollar; list prices copied from cfdbestsize_20261224.py
LIST = {"Finotive 1-Phase Pro 100K": {50: 514, 100: 914, 200: 1799},
     "Venus 1-Step 100K": {100: 450},
     "Finotive 1-Phase 100K": {2.5: 40, 5: 70, 10: 110, 25: 250, 50: 450, 100: 650, 200: 1160},
     "Blueberry Prime 2-Step 100K": {2.5: 37, 5: 69, 10: 112, 25: 206, 50: 406, 100: 812, 200: 1462},
     "WSFunded Ultra 100K": {2.5: 23, 5: 49, 10: 79, 25: 189, 50: 299, 100: 529},
     "FundingPips 1-Step Flex 100K": {5: 66, 10: 111, 25: 255, 50: 353, 100: 666},
     "BrightFunded Bright 100K": {5: 47 * E, 10: 87 * E, 25: 187 * E, 50: 277 * E, 100: 477 * E, 200: 947 * E},
     "FXIFY Pay Later 200K": {10: 79, 25: 184, 50: 345, 100: 569, 200: 1029},
     "Blueberry Flex 1-Step 100K": {5: 105, 10: 155, 25: 330, 50: 490, 100: 835},
     "FTMO 2-Step Swing 100K": {10: 89 * E, 25: 250 * E, 50: 345 * E, 100: 540 * E, 200: 1080 * E},
     "AIFO 2-Step 100K (waiting)": {10: 79, 25: 169, 50: 259, 100: 449, 200: 849},
     "CMC Direct 100K (waiting)": {10: 149, 25: 249, 50: 349, 100: 549},
     "Audacity Ability One 100K (waiting)": {5: 49, 10: 79, 25: 195, 50: 329, 100: 549, 200: 1049}}
PRICE = {k.split(" 100K")[0].split(" 200K")[0]: v for k, v in LIST.items()}
KEY = {FP: "FundingPips 1-Step Flex", "Finotive 1-Phase 10K": "Finotive 1-Phase", "Blueberry Prime 10K": "Blueberry Prime 2-Step", "Blueberry Flex 10K": "Blueberry Flex 1-Step", "WSFunded Ultra 10K": "WSFunded Ultra", "BrightFunded 10K": "BrightFunded Bright",
       "FXIFY Pay Later 200K 10K": "FXIFY Pay Later", "FTMO Swing 10K": "FTMO 2-Step Swing", "AIFO 2-Step 10K": "AIFO 2-Step", "CMC Direct 10K": "CMC Direct", "Audacity Ability One 10K": "Audacity Ability One"}


def big(sizes=(25, 50, 100)):
    now, out = R.setup(), {}
    for n in V:
        m = "FundingPips Flex" if n == FP else n[:-4]
        F = R.FIRMS[m]
        if n.startswith("FXIFY") or "Flex" in n and n != FP:
            F = replace(F, daily=.01, evals=tuple((e[0], .01, *e[2:]) for e in F.evals) if "Flex" in n else F.evals)
        out[n] = []
        for z in sizes:
            p, k = PRICE[KEY[n]][z], F.size / (z * 1000)
            out[n].append((replace(F, size=z * 1000., fee=F.fee if F.act else p, act=p if F.act else 0., reset=2. * p if F.reset else 0., minpay=F.minpay if F.minpay >= .01 else min(.01, F.minpay * k)), now[m]))
    return out


def job(j):
    key, n, M, z, e, q, s = j
    f = lambda x: (x[0], C.ends(*x, z))
    out = []
    for p in N.paths(q, s):
        w = Step(p, [f(V[n]), *map(f, B[n])], e, M)
        ev, req, lo = w.run()
        c = np.cumsum([v for _, v in ev])
        out.append((*N.stats((ev, req, lo)), w.nbig / N._P["YRS"], w.big_days / w.days, (np.maximum.accumulate(c) - c).max(), sum(v for t, v in ev if 365 < (t - lo) // DAY <= 730)))
    return key, np.array(out)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=1))


show = lambda o: f"{o[:, 0].mean():6,.0f} median {np.median(o[:, 0]):6,.0f} | day {N.med(o[:, 2]):3.0f} slow {N.med(o[:, 2], .9):3.0f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):5.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%} | bigger ones bought/yr {o[:, 8].mean():.1f}, {o[:, 9].mean():.0%} of days | worst fall bad case {N.med(o[:, 10], .95):6,.0f}"

if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    V = C.arms()
    B = big()
    if ARGS[0] == "check":
        for n, (F, a) in V.items():
            bad = 0
            for p in N.paths("16-23", 7, 60):
                x, y = Step(p, [(F, a), *B[n]], "66", None).run(), C.World(p, F, a, "66", None).run()
                bad += not np.allclose(N.stats(x), N.stats(y), equal_nan=True)
            print(n, "different", bad, "of 60 | $100K:", [(x.size, x.fee, x.act, x.reset, x.minpay, x.daily) for x, _ in B[n]], flush=True)
    if ARGS[0] == "s1":
        SS = (421, 422)
        r = many([((n, M, s), n, M, 0, "66", "16-23", s) for n in V for M in (None, 2, 4, 8) for s in SS])
        for n in V:
            al = lambda M: np.concatenate([r[n, M, s] for s in SS])
            o, best = al(None), None
            print(f"{n:24s} now  {show(o)}")
            for M in (2, 4, 8):
                w = al(M)
                g, bad = X.gain(o, w)[0], X.worse(o, w)
                print(f"{n:24s} M={M}  {show(w)} | {g:+.0%} {bad or 'not worse'} | below the $10K result {np.mean(w[:, 0] < o[:, 0]):.0%}")
                if not bad and g >= .1 and (best is None or g > best[0]):
                    best = (g, M)
            print(f"PICK {n}:{best[1] if best else 'none'}", flush=True)
    if ARGS[0] == "s2":
        SS = range(423, 427)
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
    if ARGS[0] == "info":
        SS = range(423, 427)
        r = many([((n, M, e, q, s), n, M, 0, e, q, s) for n in V for M in (None, 8) for e in ("66", "bad") for q in N.POOLS for s in SS])
        for n in V:
            for q in N.POOLS:
                al = lambda M, e="66": np.concatenate([r[n, M, e, q, s] for s in SS])
                o, w = al(None), al(8)
                for t, x, b in (("now", o, al(None, "bad")), ("climb", w, al(8, "bad"))):
                    print(f"{n:24s} {q} {t:5s} {show(x)} | year 2 {np.median(x[:, 11]):6,.0f} | bad edge {b[:, 0].mean():6,.0f}" + (f" | {X.worse(o, w) or 'not worse'} | below the $10K result {np.mean(w[:, 0] < o[:, 0]):.0%}" if t == "climb" else ""), flush=True)
