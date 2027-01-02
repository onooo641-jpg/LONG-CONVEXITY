"""OVERLAP (docs/PREREG_OVERLAP_20270102.md): the second try starts while the first one is still running.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.overlap_20270102 check | s1"""
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.finestop_20261231 as F

Q = F.Q
DAY = 1440


def patch(x):
    """the account tells the world its closed balance (challenge only)"""
    E = Q.G.E
    return E.sub(x, "        i, sh, go = yield did, funded\n", "        getattr(W, 'at', {})[W.me] = None if funded else bal / K\n        i, sh, go = yield did, funded\n")


def world(p, x, n, b, e="66"):
    """plan C; a second account from own money at closed balance <= -x or after n days; x = n = None: never"""
    C, N = Q.G.C, Q.N

    class W2(C.World):
        def failed(self, t, fee):
            other = [k for k in self.acc if k != self.me and k not in self.out]
            if other:                                                       # not replaced while the other one is alive
                self.out.add(self.me)
            elif self.two and self.paid == np.inf:                          # both own tries are used
                self.ev.append((t, -1e6))
            else:
                self.buy(t, fee)

        def run(self):
            ent, lo, hi = N._P["ent"], *(int(np.datetime64(N._P[k], "m").astype("int64")) for k in ("LO", "HI"))
            self.at, self.out, self.two = {}, set(), False
            self.first, self.rule, self.ea = True, None, None
            self.acc = {0: self.mk(False)}
            next(self.acc[0])
            fails = lambda: sum(v < 0 for _, v in self.ev)
            for i, sh in self.path:
                t0 = ent[i] + sh * DAY
                if t0 < lo or t0 >= hi:
                    continue
                self.t = t0
                a = self.at.get(0)
                if not self.two and self.paid == np.inf and a is not None and fails() == 1 and (x is not None and a <= -x + 1e-9 or n is not None and t0 - lo >= n * DAY):
                    self.me, self.two = 1, True
                    self.ev.append((t0, -N.FEE2))
                    self.pt -= N.FEE2
                    self.acc[1] = self.mk(True)
                    next(self.acc[1])
                for k in [k for k in self.acc if k not in self.out]:
                    self.me = k
                    self.acc[k].send((i, sh, True))
            self.ev.sort(key=lambda y: y[0])
            return self.ev, self.req, lo
    return W2(p, None, b, e, None).run()


def totals(ev, lo, budget=158.5):
    """as Q.A.totals: the history ends where own money would pass the budget (two full fees with the card cost are $157.85)"""
    return Q.A.totals(ev, lo, budget)


def job(j):
    arm, q, z, s, k = j
    Q.use(*F.TAB["now", "66"])
    G, N, T = Q.G, Q.N, Q.G.T
    from dataclasses import replace
    exec(patch(Q.A.T.x), N.__dict__)
    b = replace(T.V[G.C.FP][1], er=.014, rf00=.014, cc=.5, **(N.QUICK if z else {}))
    out = []
    for p in T.paths_y(q, s, k, Q.A.WEEKS):
        if arm == "plan":
            ev, _, lo = G.first(G.FP, p, "66", z, Q.A.never)
        elif arm in ("never", "plan0"):
            F0, a0 = T.V[G.C.FP]
            T.V[G.C.FP] = (F0, replace(a0, rs=0))
            if arm == "plan0":
                ev, _, lo = G.first(G.FP, p, "66", z, Q.A.never)
            else:
                ev, _, lo = world(p, None, None, replace(b, rs=0))
            T.V[G.C.FP] = (F0, a0)
        else:
            ev, _, lo = world(p, *((arm[1], None) if arm[0] == "x" else (None, arm[1])), b)
        out.append(totals(ev, lo, 154.5 if arm == "plan" else 158.5))
    return j, np.array(out, float)


def many(J):
    with mp.get_context("fork").Pool(4) as P:
        return dict(P.imap_unordered(job, J, chunksize=1))


def line(y):
    d = np.minimum(y[:, 1], 730)
    return (f"first year {y[:, 0].mean():5,.0f} (typical {np.median(y[:, 0]):5,.0f}) | paid {np.mean(y[:, 1] < 366):.1%} | day: average of the paid {d[d < 366].mean():5.1f}, typical of the paid {np.median(d[d < 366]):3.0f}, "
            f"middle of all {np.median(d):3.0f} | own cash average {y[:, 2].mean():5.1f}, most {y[:, 2].max():5.1f} | below zero {np.mean(y[:, 0] < 0):.1%} | two years {y[:, 3].mean():6,.0f}")


if __name__ == "__main__":
    F.setup()
    if ARGS[0] == "check":
        r = many([(a, q, z, 3195, 60) for a in ("never", "plan0", ("x", .06)) for q in Q.N.POOLS for z in (False, True)])
        for q in Q.N.POOLS:
            for z in (False, True):
                o = r["plan0", q, z, 3195, 60]
                print(q, "quick" if z else "slow", "histories of 60 that differ: never early = plan C without the discount", int((abs(r["never", q, z, 3195, 60] - o) > 1e-6).any(1).sum()), "| early at -6% (must differ)", int((abs(r[("x", .06), q, z, 3195, 60] - o) > 1e-6).any(1).sum()))
    if ARGS[0] == "s1":
        A = ["plan", *(("x", x) for x in (.03, .045, .06, .08, .10)), *(("n", n) for n in (15, 30, 45))]
        sd, k = range(3195, 3199), int(ARGS[1]) if len(ARGS) > 1 else 500
        r = many([(a, "16-23", False, s, k) for a in A for s in sd])
        y = {a: np.concatenate([r[a, "16-23", False, s, k] for s in sd]) for a in A}
        o = y["plan"]
        av = lambda v: v[v[:, 1] < 366, 1].mean()
        for a in A:
            v = y[a]
            ok = np.mean(v[:, 1] < 366) >= np.mean(o[:, 1] < 366) - .005 and v[:, 0].mean() >= o[:, 0].mean() and av(v) <= av(o) - 3
            print(f"{'today' if a == 'plan' else f'at -{a[1]:.1%}' if a[0] == 'x' else f'after {a[1]} days':14s} {line(v)}" + ("" if a == "plan" else "  GOES ON" if ok else "  stop"))
