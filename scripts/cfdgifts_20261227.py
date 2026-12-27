"""CFDGIFTS (docs/PREREG_CFDGIFTS_20261227.md): COSTLIM=1 uv run python -u -m scripts.cfdgifts_20261227 s1 | s1b | s2 [price] | gift | zero"""
import itertools
import multiprocessing as mp
import pickle
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdstep_20261226 as T

C, R, N, FP, DAY = T.C, T.R, T.N, T.FP, T.DAY
CACHE, CAP = "/tmp/claude-0/s/310140017339/scratchpad/gifts.pkl", 160.
INF = R.Firm(78., ((.06, .01, .03, 0, 0),), .01, .03, .80, (.01, .01), (20., 20.), 1, size=25e3, qdays=1, thr=.01, wait=(4, 2), proc=(3, 1), arrive=(5, 2), news="5", minpay=.01, daybal=True)
ORDERS = {"IF": (1,), "IIF": (1, 1), "IIIF": (1, 1, 1), "FIF": (0, 1)}


class Order(T.Step):
    def __init__(self, path, rungs, edge, seq):
        super().__init__(path, rungs, edge, None)
        self.seq, self.n = seq, 1

    def failed(self, k, t, fee):
        self.debt[k], self.when = fee, t
        self.nxt = self.seq[self.n] if self.n < len(self.seq) else 0
        self.n += 1

    def run(self):
        start, op = self.seq[0] if self.seq else 0, self.open
        if start:                                                            # the first purchase is the LABS account
            self.k = start
            self.open = lambda k, t=None: op(start if t is None else k, t)
        return super().run()


def arm(x):
    return R.Arm(er=x[0] * 100, rf=x[1] * 100, m=x[2], cf=x[3], nwait=True)


GRID = list(itertools.product((.004, .005, .006, .007, .008), (.004, .005, .006, .007, .008), (.01, .02, .03), (0., .5)))
GRID = [GRID[i] for i in np.random.default_rng(1).choice(len(GRID), 60, replace=False)]


def row(ev, lo, gift=False):
    x, d = np.array([v for _, v in ev]), np.array([(m - lo) // DAY for m, _ in ev])
    if gift:
        x[0] = -60.06
        w = np.flatnonzero(x > 0)
        if len(w) and (x[:w[0]] < 0).sum() == 1:
            y = x[w[0]] + (15. if x[w[0]] < 485 else 0.)                     # before the transfer cost
            x[w[0]] = y * 9 / 8 - (15. if y * 9 / 8 < 500 else 0.)
    stop = np.flatnonzero(np.cumsum(x) < -CAP)
    x, d = (x[:stop[0]], d[:stop[0]]) if len(stop) else (x, d)
    w = np.flatnonzero(x > 0)
    c = np.cumsum(x)
    return len(w) > 0, d[w[0]] if len(w) else np.nan, x[w[0]] if len(w) else np.nan, x[d <= 365].sum(), max(0., -c.min()), x.sum() / N._P["YRS"]


def job(j):
    key, seq, x, price, z, e, q, s = j
    f = lambda v: (v[0], C.ends(*v, z))
    rungs = [f(V[FP]), f((replace(INF, fee=price), arm(x)))] if x else [f(V[FP])]
    out = []
    for p in N.paths(q, s):
        ev, _, lo = Order(p, rungs, e, seq).run()
        out.append(row(ev, lo, seq == "G"))
    return key, np.array(out, float)


def many(J):
    J = [(k, () if seq == "G" else seq, *r) for k, seq, *r in J] if all(j[1] != "G" for j in J) else J
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=1))


show = lambda o: f"payout {o[:, 0].mean():5.1%} | day {np.nanmedian(o[:, 1]):3.0f}, ${np.nanmedian(o[:, 2]):4.0f}, by day 30 {np.mean(o[:, 1] <= 30):4.0%}, 60 {np.mean(o[:, 1] <= 60):4.0%} | year 1 average ${o[:, 3].mean():6,.0f}, typical ${np.median(o[:, 3]):6,.0f} | below zero {np.mean(o[:, 3] < 0):4.0%} | a year ${o[:, 5].mean():6,.0f}"


def judge(o, w, up=.05):
    return [n for n, b in {"payout chance": w[:, 0].mean() < o[:, 0].mean(), "day": np.nanmedian(w[:, 1]) > np.nanmedian(o[:, 1]) + 1, "year 1": w[:, 3].mean() < (1 + up) * o[:, 3].mean()}.items() if b]


if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    V = C.arms()
    V[FP] = (None, replace(V[FP][1], er=.014, rf00=.014))
    if ARGS[0] == "s1":
        r = many([("o", (), None, 0, 0, "66", "16-23", 1801)] + [(x, (1, 1), x, 78., 0, "66", "16-23", 1801) for x in GRID])
        o = r.pop("o")
        print("plan", show(o))
        top = sorted(r, key=lambda x: -r[x][:, 3].mean())
        for x in top[:12]:
            print(f"  {x} {show(r[x])} | {judge(o, r[x], 0) or 'as good'}")
        pickle.dump(top[:6], open(CACHE, "wb"))
        print("GOES ON" if any(not judge(o, r[x], 0)[:1] or r[x][:, 3].mean() >= o[:, 3].mean() for x in top) else "KILLED")
    if ARGS[0] == "s1b":
        SS, top = range(1802, 1805), pickle.load(open(CACHE, "rb"))
        r = many([(("o", s), (), None, 0, 0, "66", "16-23", s) for s in SS] + [((n, x, s), ORDERS[n], x, 78., 0, "66", "16-23", s) for n in ORDERS for x in top for s in SS])
        o, ok = np.concatenate([r["o", s] for s in SS]), []
        print("plan", show(o))
        for n in ORDERS:
            for x in top:
                w = np.concatenate([r[n, x, s] for s in SS])
                b = judge(o, w)
                print(f"  {n:4s} {x} {show(w)} | {b or 'ok'}")
                ok += [] if b else [(w[:, 3].mean(), n, x)]
        print("PICK", max(ok) if ok else "none")
        if ok:
            pickle.dump(max(ok), open(CACHE + ".pick", "wb"))
    if ARGS[0] == "s2":
        _, n, x = pickle.load(open(CACHE + ".pick", "rb"))
        price, SS, bad = float(ARGS[1]) if len(ARGS) > 1 else 78., range(1811, 1817), []
        r = many([((k, z, e, q, s), ORDERS[n] if k else (), x if k else None, price, z, e, q, s) for k in (0, 1) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
        print(n, x, price)
        for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full", "bad")):
            o, w = (np.concatenate([r[k, z, e, q, s] for s in SS]) for k in (0, 1))
            b = judge(o, w) if e == "66" else ["year 1"] if w[:, 3].mean() < o[:, 3].mean() else []
            bad += b
            print(f"{q} {('slow', 'quick')[z]:5s} {e:4s} plan {show(o)}\n{'':17s} new  {show(w)} | {b or 'ok'}")
        print("RESULT", "FAIL " + ", ".join(sorted(set(bad))) if bad else "PASS")
    if ARGS[0] == "gift":
        for q in N.POOLS:
            a, b = [], []
            for s in range(1811, 1815):
                for p in N.paths(q, s):
                    ev, _, lo = Order(p, [(V[FP][0], C.ends(*V[FP], 0))], "66", ()).run()
                    a.append(row(ev, lo))
                    b.append(row(ev, lo, True))
            print(f"{q} plan           {show(np.array(a, float))}\n{q} with the gifts {show(np.array(b, float))}")
    if ARGS[0] == "zero":
        p = N._P
        t, r = p["t"]["66"], p["real"]
        net = np.array(t["pts"]) / np.array(t["S"]) - .06
        d = np.array(r.day.tolist(), "datetime64[D]").astype(int)
        for risk in (.007, .009):
            ok = tot = 0
            for i in range(len(d)):
                w = net[(d >= d[i]) & (d < d[i] + 30)] * risk
                if d[-1] - d[i] < 30:
                    break
                tot += 1
                ok += (w >= .0025).sum() >= 7 and w.sum() > 0 and w.max() <= .15 * w.sum()
            print(f"Zero, risk {risk:.1%}: 30 days with 7 good days and the best day at most 15% of the profit: {ok} of {tot}; days of +0.25%: {np.mean(net * risk >= .0025):.0%}")
