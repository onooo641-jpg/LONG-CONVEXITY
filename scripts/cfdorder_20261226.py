"""CFDORDER (docs/PREREG_CFDORDER_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdorder_20261226 a | b1 | b2 "main:arm,..." | c | d | e "main:arm,..." """
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdalive_20261226 as L

P, R, N, X, C, FP, DAY = L.P, L.R, L.N, L.X, L.C, L.FP, L.DAY
BEST = {FP: (FP, FP, "both"), "Finotive 1-Phase 10K": ("Finotive 1-Phase 10K", FP, "both"), "FXIFY Pay Later 200K 10K": ("FXIFY Pay Later 200K 10K", FP, "free"), "CMC Direct 10K": ("CMC Direct 10K", FP, "now"),
        **{n: (FP, n, "both") for n in ("Blueberry Prime 10K", "WSFunded Ultra 10K", "FTMO Swing 10K")}, **{n: (FP, n, "now") for n in ("AIFO 2-Step 10K", "Audacity Ability One 10K", "BrightFunded 10K", "Blueberry Flex 10K")}}
ARMS = ("both", "free", "chal", "high", "low", "due")


class Order(L.Alive):
    def __init__(self, *a, arm="now"):
        super().__init__(*a)
        self.arm = arm

    def key(self, k, t0):
        q = t0 - self.last[k] >= 14 * DAY
        loc = self.g[k].gi_frame.f_locals
        ch = not self.on[k]
        x = 0
        if self.arm == "chal":
            ch = not ch
        elif self.on[k] and self.arm in ("high", "low"):
            size = self.b[k].size
            x = (loc["bal"] / size) * (-1 if self.arm == "high" else 1)
        elif self.on[k] and self.arm == "due":
            x = loc["due"] if loc["due"] is not None else 1e18
        return (not q, self.last[k] if q else 0, ch, x, self.bought[k])

    def run(self):
        ent, lo, hi = N._P["ent"], *(int(np.datetime64(N._P[k], "m").astype("int64")) for k in ("LO", "HI"))
        self.open(0)
        self.last[0] = lo
        self.two = 0
        for i, sh in self.path:
            t0 = ent[i] + sh * DAY
            if t0 < lo or t0 >= hi:
                continue
            for k in [k for k in self.b if k not in self.owed and t0 - self.last[k] > self.limit[k] * DAY]:
                b = self.b[k]
                b.t = t0
                self.g[k] = b.mk(True)
                self.on[k] = next(self.g[k])[1]
                self.lost += 1
                self.last[k] = t0
                self.failed(k, t0, b.fee[b.me])
            pot = self.pot(t0)
            for k in list(self.owed):
                if len(self.owed) == len(self.b) or pot - self.owed[k] >= P.KEEP * self.b[k].unit:
                    fee = self.owed.pop(k)
                    self.b[k].buy(t0, fee)
                    pot -= fee
                    self.n += 1
                    self.bought[k] = self.n
                    self.last[k] = t0
            if self.spec[1] and len(self.b) == 1 and any(v > 0 and w <= t0 for w, v in self.b[0].ev):
                F = self.spec[1][0]
                u = F.fee if F else N.FEE2
                if pot - u >= P.KEEP * u:
                    self.open(1, t0)
                    self.last[1] = t0
            go, cnt = True, 0
            ks = sorted((k for k in self.b if k not in self.owed), key=lambda k: self.key(k, t0))
            allf = len(ks) == 2 and all(self.on[k] for k in ks)
            for k in ks:
                self.b[k].t = t0
                did, self.on[k] = self.g[k].send((i, sh, go or self.arm == "free" or self.arm == "both" and allf))
                if did and k not in self.owed:
                    self.last[k] = t0
                go = go and not did
                cnt += did
            self.days += 1
            self.idle += go
            self.two += cnt == 2
        return sorted((x for b in self.b.values() for x in b.ev), key=lambda x: x[0]), sorted(x for b in self.b.values() for x in b.req), lo


def job(j):
    key, first, second, z, e, q, s, arm = j
    lim = lambda n: 21 if n.startswith("AIFO") else 30
    F = lambda n: (V[n][0], C.ends(*V[n], z)) if n else None
    out = []
    for p in N.paths(q, s):
        w = Order(p, F(first), F(second), e, True, {0: lim(first), 1: lim(second or FP)}, arm=arm)
        ev, req, lo = w.run()
        c = np.cumsum([v for _, v in ev])
        out.append((*N.stats((ev, req, lo)), sum(v < 0 for _, v in ev) / N._P["YRS"], w.idle / w.days, w.two / w.days, (np.maximum.accumulate(c) - c).max()))
    return key, np.array(out)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=1))


show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} slow {N.med(o[:, 2], .9):3.0f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):5.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%} | bought/yr {o[:, 8].mean():4.1f} | no trade {o[:, 9].mean():.0%}, two trades {o[:, 10].mean():.0%} | worst fall bad case {N.med(o[:, 11], .95):5,.0f}"


def full(tag, n, new, old, SS, bar, step=0):
    """new, old = (first, second, arm); all four cells and the three edges"""
    ee = ("66", "full", "bad")
    r = many([((v, z, e, q, s), a, b, z, e, q, s, m) for v, (a, b, m) in (("o", old), ("w", new)) for z in (0, 1) for e in ee for q in N.POOLS for s in SS])
    al = lambda v, z, e, q: np.concatenate([r[v, z, e, q, s] for s in SS])
    fail = []
    for z, t in enumerate(("slow", "quick")):
        for q in N.POOLS:
            o, w = al("o", z, "66", q), al("w", z, "66", q)
            g, bad = X.gain(o, w)[0], X.worse(o, w)
            print(f"{n:24s} {t:5s} {q} now {show(o)}\n{n:24s} {t:5s} {q} new {show(w)} | {g:+.1%} {bad or 'not worse'}")
            fail += [f"{t} {q} {b}" for b in bad] + ([f"{t} {q} gain"] if g < bar else [])
            if step and N.med(o[:, 2]) - N.med(w[:, 2]) < 3 and N.med(w[:, 3]) > .95 * N.med(o[:, 3]):
                fail.append(f"{t} {q} neither sooner nor cheaper")
            for e in ("full", "bad"):
                a, b = al("o", z, e, q)[:, 0].mean(), al("w", z, e, q)[:, 0].mean()
                fail += [f"{t} {q} {e} profit"] if b < a - .01 * abs(a) else []
    print(f"RESULT {tag} {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)


if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    V = C.arms()
    pick = lambda t: [n for n in V if any(n.startswith(x) for x in t.split(","))]
    if ARGS[0] == "check":                                                  # arm "now" must be CFDALIVE's own result
        for n in V:
            z = lambda m: (V[m][0], C.ends(*V[m], 0))
            lim = {0: 21 if n.startswith("AIFO") else 30, 1: 30}
            bad = 0
            for p in N.paths("16-23", 5, 40):
                a, b = L.Alive(p, z(n), z(FP), "66", True, lim).run(), Order(p, z(n), z(FP), "66", True, lim).run()
                bad += not np.allclose(N.stats(a), N.stats(b), equal_nan=True)
            print(n, "different", bad, "of 40", flush=True)
    if ARGS[0] == "a":
        for n in (pick(ARGS[1]) if len(ARGS) > 1 else V):
            if n != FP:
                full("A", n, (FP, n, "now"), (n, FP, "now"), range(351, 355), 0., 1)
    if ARGS[0] == "b1":
        SS = (361, 362)
        r = many([((n, m, s), n, FP, 0, "66", "16-23", s, m) for n in V for m in ("now", *ARMS) for s in SS])
        for n in V:
            al = lambda m: np.concatenate([r[n, m, s] for s in SS])
            o, best = al("now"), None
            print(f"{n:24s} now   {show(o)}")
            for m in ARMS:
                w = al(m)
                g, bad = X.gain(o, w)[0], X.worse(o, w)
                print(f"{n:24s} {m:5s} {show(w)} | {g:+.1%} {bad or 'not worse'}")
                if not bad and g >= .03 and (best is None or g > best[0]):
                    best = (g, m)
            print(f"PICK {n}:{best[1] if best else 'none'}", flush=True)
    if ARGS[0] == "table":                                                  # the adopted order per account next to the account alone and the old advice, one set of histories
        SS = range(401, 407)
        r = many([((n, v, q, s), a, b, 0, "66", q, s, m) for n in V for v, a, b, m in (("alone", n, None, "now"), ("spare", n, FP, "now"), ("new", *BEST[n])) for q in N.POOLS for s in SS])
        for n in sorted(V, key=lambda n: -np.concatenate([r[n, "new", "24-26", s] for s in SS])[:, 0].mean()):
            for v in ("alone", "spare", "new"):
                for q in N.POOLS:
                    o = np.concatenate([r[n, v, q, s] for s in SS])
                    print(f"{n:24s} {v:5s} {q} {show(o)} | first payout {np.nanmedian(o[:, 6]):.0f}" + (f" | {BEST[n]}" if v == "new" else ""), flush=True)
    if ARGS[0] in ("b2", "c", "d", "e"):
        for x in ARGS[1].split(","):
            n, m = pick(x.split(":")[0])[0], x.split(":")[1]
            if ARGS[0] == "b2":
                full(f"B {m}", n, (n, FP, m), (n, FP, "now"), range(363, 367), .03)
            elif ARGS[0] == "d":
                full(f"D {m}", n, (FP, n, m), (FP, n, "now"), range(381, 385), .03)
            elif ARGS[0] == "e":
                full(f"E {m}", n, (n, FP, m), (n, FP, "now"), range(391, 395), .03)
            else:
                full(f"C {m}", n, (FP, n, m), (n, FP, "now"), range(371, 375), .03, 1)
