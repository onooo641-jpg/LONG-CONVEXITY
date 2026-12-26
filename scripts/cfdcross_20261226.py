"""CFDCROSS (docs/PREREG_CFDCROSS_20261226.md): uv run python -u -m scripts.cfdcross_20261226 check | s1 [part of 2] | s2 "main firms, comma" | b
Each account is the adopted simulator as a step-by-step account (from cfdrelay_20261226) with its own cash book; only the purse and the calendar are shared."""
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

R, N, X, DAY, FP = C.R, C.N, C.X, C.DAY, C.FP
SPARES = (FP, "AIFO 2-Step 10K")
KEEP = 4


class Book(C.World):
    """one account and its own cash book"""

    def __init__(self, top, k, path, F, a, edge):
        super().__init__(path, F, a, edge, None)
        self.top, self.k = top, k

    def failed(self, t, fee):
        self.top.failed(self.k, t, fee)


class Pair:
    def __init__(self, path, main, spare, edge):
        self.path, self.edge, self.spec, self.b, self.g, self.on, self.owed, self.bought = path, edge, (main, spare), {}, {}, {}, {}, {}
        self.n = self.idle = self.days = self.maxday = 0

    def pot(self, t):
        return sum(v for b in self.b.values() for w, v in b.ev if w <= t)

    def open(self, k, t=None):
        F, a = self.spec[k]
        b = self.b[k] = Book(self, k, self.path, F, a, self.edge)
        self.g[k] = b.mk(False)
        self.on[k] = next(self.g[k])[1]
        if t is not None:
            b.ev[0] = (t, b.ev[0][1])
        self.n += 1
        self.bought[k] = self.n

    def failed(self, k, t, fee):
        if any(x != k and x not in self.owed for x in self.b):
            self.owed[k] = fee
        else:
            self.b[k].buy(t, fee)

    def run(self):
        ent, lo, hi = N._P["ent"], *(int(np.datetime64(N._P[k], "m").astype("int64")) for k in ("LO", "HI"))
        self.open(0)
        for i, sh in self.path:
            t0 = ent[i] + sh * DAY
            if t0 < lo or t0 >= hi:
                continue
            if self.spec[1]:
                pot = self.pot(t0)
                for k in list(self.owed):
                    if len(self.owed) == len(self.b) or pot - self.owed[k] >= KEEP * self.b[k].unit:
                        fee = self.owed.pop(k)
                        self.b[k].buy(t0, fee)
                        pot -= fee
                        self.n += 1
                        self.bought[k] = self.n
                if len(self.b) == 1 and any(v > 0 and w <= t0 for w, v in self.b[0].ev):
                    F = self.spec[1][0]
                    u = F.fee if F else N.FEE2
                    if pot - u >= KEEP * u:
                        self.open(1, t0)
            go, cnt = True, 0
            for k in sorted((k for k in self.b if k not in self.owed), key=lambda k: (not self.on[k], self.bought[k])):
                self.b[k].t = t0
                did, self.on[k] = self.g[k].send((i, sh, go))
                go = go and not did
                cnt += did
            self.days += 1
            self.idle += go
            self.maxday = max(self.maxday, cnt)
        return sorted((x for b in self.b.values() for x in b.ev), key=lambda x: x[0]), sorted(x for b in self.b.values() for x in b.req), lo


def job(j):
    key, main, spare, e, q, s = j
    out = []
    for p in N.paths(q, s):
        w = Pair(p, main, spare, e)
        ev, req, lo = w.run()
        assert w.maxday <= 1
        out.append((*N.stats((ev, req, lo)), sum(v > 0 for _, v in ev) / N._P["YRS"], *(sum(v < 0 for _, v in w.b[k].ev) / N._P["YRS"] if k in w.b else 0. for k in (0, 1)), w.idle / w.days))
    return key, np.array(out)


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, jobs, chunksize=1))


show = lambda o: C.show(o) + f" | payouts/yr {o[:, 8].mean():4.1f} | accounts/yr {o[:, 9].mean():4.1f} + {o[:, 10].mean():4.1f}"

if __name__ == "__main__":
    R.load()
    V, mode = C.arms(), ARGS[0]
    if mode == "check":
        for n, (F, a) in V.items():
            bad = 0
            for q in N.POOLS:
                for p in N.paths(q, 1001, 30):
                    bad += not np.allclose(N.stats(Pair(p, (F, a), None, "66").run()), N.stats(R.run(p, F, a) if F else N.run(p, a)), equal_nan=True)
            print(f"{n:26s} different histories without a spare: {bad} of 60", flush=True)
    if mode in ("s1", "s2"):
        cells = lambda n, y, zz, ee, SS: [((n, y, z, e, q, s), (V[n][0], C.ends(*V[n], z)), (V[y][0], C.ends(*V[y], z)) if y else None, e, q, s) for z in zz for e in ee for q in N.POOLS for s in SS]
    if mode == "s1":
        SS, names = range(1001, 1004), list(V)[int(ARGS[1])::2] if len(ARGS) > 1 else list(V)
        r = many([c for n in names for y in (None, *(y for y in SPARES if y != n)) for c in cells(n, y, (0,), ("66",), SS)])
        al = lambda n, y, q: np.concatenate([r[(n, y, 0, "66", q, s)] for s in SS])
        for n in names:
            ok = {}
            for q in N.POOLS:
                print(f"{n:24s} {q} alone       {show(al(n, None, q))}")
            for y in (y for y in SPARES if y != n):
                g = {q: X.gain(al(n, None, q), al(n, y, q))[0] for q in N.POOLS}
                w = {q: X.worse(al(n, None, q), al(n, y, q)) for q in N.POOLS}
                for q in N.POOLS:
                    print(f"{n:24s} {q} + {y[:9]} {show(al(n, y, q))} | {g[q]:+.1%} {w[q] or 'not worse'}")
                if not any(w.values()) and min(g.values()) >= .03:
                    ok[y] = min(g.values())
            print(f"PICK|{n}|{max(ok, key=ok.get) if ok else 'none'}", flush=True)
    if mode == "s2":
        pk = {x.split("|")[1]: x.strip().split("|")[2] for x in open("docs/jx_runs/cfdcross_s1_20261226.txt") if x.startswith("PICK|") and "none" not in x}
        SS = range(1011, 1023)
        for n in (n for n in pk if any(n.startswith(x) for x in ARGS[1].split(","))):
            y, fail = pk[n], []
            r = many([c for v in (None, y) for c in cells(n, v, (0, 1), ("66", "full", "bad"), SS)])
            al = lambda v, z, e, q: np.concatenate([r[(n, v, z, e, q, s)] for s in SS])
            for z, t in enumerate(("slow", "quick")):
                for q in N.POOLS:
                    for e in ("66", "full", "bad"):
                        o, w = al(None, z, e, q), al(y, z, e, q)
                        g, bad = X.gain(o, w)[0], X.worse(o, w)
                        if e == "66":
                            print(f"{n:22s} {t:5s} {q} alone  {show(o)}\n{n:22s} {t:5s} {q} spare  {show(w)} | {g:+.1%} {bad or 'not worse'}")
                            fail += [f"{t} {q} {b}" for b in bad] + ([f"{t} {q} gain"] if g < .03 else [])
                        else:
                            print(f"{n:22s} {t:5s} {q} edge {e:4s} {o[:, 0].mean():6,.0f} -> {w[:, 0].mean():6,.0f}")
                            fail += [f"{t} {q} {e} profit"] if w[:, 0].mean() < o[:, 0].mean() else []
            print(f"RESULT {n} + {y}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)
    if mode == "b":
        n = "AIFO 2-Step 10K"
        F, a = V[n]
        c = lambda G: replace(G, arrive=(4, 2), up=(G.up[0], replace(G.up[1], arrive=(4, 2))) if G.up else ())
        r = many([((lab, q, s), (f, a), None, "66", q, s) for lab, f in (("bank", F), ("crypto", c(F))) for q in N.POOLS for s in range(1031, 1037)])
        for q in N.POOLS:
            for lab in ("bank", "crypto"):
                print(f"AIFO paid by {lab:6s} {q} {show(np.concatenate([r[(lab, q, s)] for s in range(1031, 1037)]))}")
