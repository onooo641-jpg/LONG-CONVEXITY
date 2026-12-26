"""CFDALIVE (docs/PREREG_CFDALIVE_20261226.md): uv run python -u -m scripts.cfdalive_20261226 "main firms, comma"
CFDCROSS's pair of accounts plus the inactivity rule and a clock that lets a quiet account go first."""
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdcross_20261226 as P

R, N, X, C, FP, DAY = P.R, P.N, P.X, P.C, P.FP, P.DAY


class Alive(P.Pair):
    def __init__(self, path, main, spare, edge, fix, limit):
        super().__init__(path, main, spare, edge)
        self.fix, self.limit, self.last, self.lost = fix, limit, {}, 0

    def run(self):
        ent, lo, hi = N._P["ent"], *(int(np.datetime64(N._P[k], "m").astype("int64")) for k in ("LO", "HI"))
        self.open(0)
        self.last[0] = lo
        for i, sh in self.path:
            t0 = ent[i] + sh * DAY
            if t0 < lo or t0 >= hi:
                continue
            for k in [k for k in self.b if k not in self.owed and t0 - self.last[k] > self.limit[k] * DAY]:   # closed for inactivity
                b = self.b[k]
                b.t = t0
                self.g[k] = b.mk(True)
                self.on[k] = next(self.g[k])[1]
                self.lost += 1
                self.last[k] = t0
                self.failed(k, t0, b.fee[b.me])
            if self.spec[1]:
                pot = self.pot(t0)
                for k in list(self.owed):
                    if len(self.owed) == len(self.b) or pot - self.owed[k] >= P.KEEP * self.b[k].unit:
                        fee = self.owed.pop(k)
                        self.b[k].buy(t0, fee)
                        pot -= fee
                        self.n += 1
                        self.bought[k] = self.n
                        self.last[k] = t0
                if len(self.b) == 1 and any(v > 0 and w <= t0 for w, v in self.b[0].ev):
                    F = self.spec[1][0]
                    u = F.fee if F else N.FEE2
                    if pot - u >= P.KEEP * u:
                        self.open(1, t0)
                        self.last[1] = t0
            go, cnt = True, 0
            quiet = lambda k: self.fix and t0 - self.last[k] >= 14 * DAY
            for k in sorted((k for k in self.b if k not in self.owed), key=lambda k: (not quiet(k), self.last[k] if quiet(k) else 0, not self.on[k], self.bought[k])):
                self.b[k].t = t0
                did, self.on[k] = self.g[k].send((i, sh, go))
                if did and k not in self.owed:
                    self.last[k] = t0
                go = go and not did
                cnt += did
            self.days += 1
            self.idle += go
            self.maxday = max(self.maxday, cnt)
        return sorted((x for b in self.b.values() for x in b.ev), key=lambda x: x[0]), sorted(x for b in self.b.values() for x in b.req), lo


def job(j):
    key, main, spare, e, q, s, fix, lim = j
    out = []
    for p in N.paths(q, s):
        w = Alive(p, main, spare, e, fix, lim)
        ev, req, lo = w.run()
        assert w.maxday <= 1
        out.append((*N.stats((ev, req, lo)), sum(v > 0 for _, v in ev) / N._P["YRS"], *(sum(v < 0 for _, v in w.b[k].ev) / N._P["YRS"] if k in w.b else 0. for k in (0, 1)), w.lost / N._P["YRS"], w.idle / w.days))
    return key, np.array(out)


show = lambda o: P.show(o) + f" | closed for inactivity/yr {o[:, 11].mean():.2f}"

if __name__ == "__main__":
    R.load()
    V = C.arms()
    lim = lambda n: 21 if n.startswith("AIFO") else 30
    for n in (n for n in V if any(n.startswith(x) for x in ARGS[0].split(","))):
        J, SS = [], range(1051, 1057)
        for v, fix, ee in (("alone", False, ("66", "full", "bad")), ("no fix", False, ("66",)), ("fix", True, ("66", "full", "bad"))):
            J += [((v, z, e, q, s), (V[n][0], C.ends(*V[n], z)), (V[FP][0], C.ends(*V[FP], z)) if v != "alone" else None, e, q, s, fix, {0: lim(n), 1: 30}) for z in (0, 1) for e in ee for q in N.POOLS for s in SS]
        with mp.get_context("fork").Pool(4) as p:
            r = dict(p.imap_unordered(job, J, chunksize=1))
        al = lambda v, z, e, q: np.concatenate([r[(v, z, e, q, s)] for s in SS])
        fail = []
        for z, t in enumerate(("slow", "quick")):
            for q in N.POOLS:
                o = al("alone", z, "66", q)
                print(f"{n:24s} {t:5s} {q} alone   {show(o)}")
                for v in ("no fix", "fix"):
                    w = al(v, z, "66", q)
                    g, bad = X.gain(o, w)[0], X.worse(o, w)
                    print(f"{n:24s} {t:5s} {q} {v:7s} {show(w)} | {g:+.1%} {bad or 'not worse'}")
                fail += [f"{t} {q} {b}" for b in bad] + ([f"{t} {q} gain"] if g < .03 else [])
                for e in ("full", "bad"):
                    a, b = al("alone", z, e, q)[:, 0].mean(), al("fix", z, e, q)[:, 0].mean()
                    fail += [f"{t} {q} {e} profit"] if b < a else []
        print(f"RESULT {n} + FundingPips spare, 30-day rule:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)
