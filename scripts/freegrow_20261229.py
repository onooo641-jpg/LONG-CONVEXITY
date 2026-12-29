"""FREEGROW (docs/PREREG_FREEGROW_20261229.md): the firms' own free account growth at the $10K accounts.
COSTLIM=1 uv run python -u -m scripts.freegrow_20261229 check | part1 [K..] | grid K | part2 K"""
import multiprocessing as mp
import os
import pickle
import sys
from dataclasses import dataclass, replace

ARGS = sys.argv[1:]
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np

import scripts.twotries_20261229 as T

N, R, sub, DAY = T.N, T.R, T.sub, T.DAY
S_ = T.S_


@dataclass(frozen=True)
class Plan:
    """one firm's growth plan"""
    days: int                                                               # length of the period
    pays: tuple                                                             # payouts needed in it, per level
    gain: float = 0.                                                        # profit needed in it, share of the account
    kind: str = "rolling"                                                   # rolling: at a payout, last `days` days; fixed: BrightFunded's periods; review: Audacity's 90 days
    step: float = .25                                                       # added per increase, share of the first size (double = the size doubles)
    double: bool = False
    top: int = 40                                                           # most increases
    split: tuple = ()                                                       # share after increase 1, 2, 3 .. (last one stays)
    dd: float = 0.                                                          # added to both loss limits per increase
    every: tuple = ()                                                       # payout rhythm after increase 1, 2, 3
    retry: int = 99                                                         # from this level on a lost account gets one free retry

    def firm(self, F, l):
        """the account after `l` increases"""
        if not l:
            return F
        size = F.size * (2 ** l if self.double else 1 + self.step * l)
        at = lambda v, d: v[min(l, len(v)) - 1] if v else d
        sp = at(self.split, F.split)
        return replace(F, size=size, split=sp, hi=F.hi, daily=F.daily + self.dd * l, dd=F.dd + self.dd * l, every=at(self.every, F.every))

    def met(self, l, g0, t, tr, pt, K):
        """rolling plans, at a payout requested at t"""
        a = t - self.days * DAY
        return l < self.top and t - g0 >= self.days * DAY and sum(x > a for x in pt) >= self.pays[min(l, len(self.pays) - 1)] and sum(v for x, v in tr if x > a) >= self.gain - 1e-9

    def period(self, g0, tr, pt):
        """fixed periods, looked at once the period from g0 is over"""
        b = g0 + self.days * DAY
        n = 4 if self.kind == "fixed" else 3
        m = [0.] * n
        for x, v in tr:
            if g0 <= x < b:
                m[min(n - 1, int((x - g0) * n // (self.days * DAY)))] += v
        if self.kind == "fixed":
            return sum(m) >= self.gain - 1e-9 and sum(v > 0 for v in m) >= 2 and sum(g0 <= x < b for x in pt) >= self.pays[0]
        return min(m) >= self.gain - 1e-9 and sum(g0 <= x < b for x in pt) >= self.pays[0]


PLAN = {
    "AIFO 2-Step 10K": Plan(122, (4, 6, 10), double=True, top=3, split=(.9, .9, .95), dd=.01, every=(14, 7, 1), retry=3),
    "Audacity Ability One 10K": Plan(90, (1,), .025, "review", double=True, top=int(os.environ.get("AUDTOP", "3"))),
    "Blueberry Prime 10K": Plan(91, (4,), .10),
    "Blueberry Flex 10K": Plan(91, (4,), .10),
    "FTMO Swing 10K": Plan(122, (2,), .10, split=(.9,)),
    "BrightFunded 10K": Plan(122, (2,), .10, "fixed", step=.30, split=(.8, .8, 1.)),
    "WSFunded Ultra 10K": Plan(91, (3,), .15),
}
NM = list(PLAN)


@dataclass(frozen=True)
class Set:
    """settings after the first payout ever (part 2); r0 / r1 = risk at the first size / once grown: a share of the account, or x today's risk if rel"""
    r0: float
    r1: float
    rel: bool = False
    req: float = 0.
    pause: float = 0.
    month: float = 0.                                                       # Audacity: no more trades this 30-day month once it has this much


s = sub(T.s, 'def run_t(path, F, a, edge="66", rule=None, lk=0., rx=1., pz=None, rs1=False):',
        'def run_g(path, F, a, edge="66", G=None, gs=None, log=None, gw=(5, 2)):\n    rule, lk, rx, pz, rs1 = None, 0., 1., None, False')
s = sub(s, "    plain = F\n", """    plain = F
    lvl, g0, busy, grown, okay, retry, tr, pt = 0, None, -1, False, False, True, [], []

    def level(t, l):
        nonlocal F, K, lvl, g0, busy, grown, okay
        F, lvl = G.firm(plain, l), l
        K, g0, okay = F.size, None, False
        tr.clear(), pt.clear()
        if l:
            busy, grown = N.wd_add(N.wd_add(t // DAY, proc), gw[e]) + 1, True
            if log is not None:
                log.append(("grow", t, l))

    def paid(t):
        pt.append(t)
        if log is not None:
            log.append(("pay", t, now_t))
        if G is None or g0 is None:
            return
        if G.kind == "rolling" and G.met(lvl, g0, t, tr, pt, K) or G.kind == "review" and okay and lvl < G.top:
            level(t, lvl + 1)

""")
s = sub(s, "    least = max(a.m, F.minpay if \"minpay\" in on else 0.) * K\n", "")
s = sub(s, "        b, m = bal - F.buffer * K, max(least, F.thr", "        least = max(gs.req if gs and gs.req and ever else a.m, F.minpay if \"minpay\" in on else 0.) * K\n        b, m = bal - F.buffer * K, max(least, F.thr")
s = sub(s, "15. if K < 5e4 and", "15. if plain.size < 5e4 and")
s = sub(s, "        best, days, pd, struck = 0., 0, 0, False\n", "        best, days, pd, struck = 0., 0, 0, False\n        paid(t)\n")
s = sub(s, "        if day < start:\n            continue\n", """        if day < start or day < busy:
            continue
        if grown:
            due, grown = None, False
        if log is not None and ph == last:
            log.append(("look", t0, bal))
        if G is not None and ph == last and g0 is not None and G.kind != "rolling":
            while t0 >= g0 + G.days * DAY:
                okay = G.period(g0, tr, pt) or okay
                g0 += G.days * DAY
            if okay and G.kind == "fixed" and bal >= -1e-9:
                level(t0, lvl + 1)
                continue
""")
s = sub(s, "min(a.pause, lk - .002) if lk and not ever else pz if pz is not None and not ever else a.pause) * K and not ready():",
        "a.pause) * K and not ready() and not (gs and ever) or gs and ever and gs.pause and funded and bal - F.buffer * K >= gs.pause * K and not ready():")
s = sub(s, "        if funded and (not ork if ork is not None else a.cf and", """        stop = False
        if gs and gs.month and ever and funded and g0 is not None:
            n = int((t0 - g0) // (30 * DAY))
            m = [sum(v for x, v in tr if g0 + 30 * k * DAY <= x < g0 + 30 * (k + 1) * DAY) for k in range(n + 1)]
            stop = m[-1] >= gs.month and all(v >= .025 for v in m[:-1])
        if funded and (stop or not ork if ork is not None else stop or a.cf and""")
s = sub(s, "        if tiny:\n            rk = .001\n", "        if gs and funded and ever:\n            r = gs.r1 if lvl else gs.r0\n            rk = rk * r if gs.rel else r\n        if tiny:\n            rk = .001\n")
s = sub(s, "(funded and ever or rs1 and ph == 0 and not ever or str(ph + 1) in a.rs", "(funded or str(ph + 1) in a.rs")      # the resets as in today's plan
s = sub(s, "        if lost:\n", """        if lost and log is not None:
            log.append(("lost" if funded else "failed", t1))
        if lost and funded and G is not None:
            if lvl >= G.retry and retry:                                    # AIFO level 3: one free retry at the same size
                retry = False
                fresh()
                g0, okay = None, False
                tr.clear(), pt.clear()
                start = N.wd_add(day, wait) + 1 if wait else -1
                continue
            was = lvl
            level(t1, 0)
        else:
            was = 0
        if lost:
""")
s = sub(s, "            if F.reset and not used and", "            if F.reset and not used and not was and")
s = sub(s, "        bal += net\n", """        bal += net
        if funded:
            if g0 is None:
                g0 = t0
            tr.append((t1, net / K))
            if log is not None:
                log.append(("trade", t0, t1, net / K))
""")
exec(s, R.__dict__)


def setup():
    assert T.C.COSTLIM
    R.load()
    T.V = T.C.arms()
    T.ACC = T.accounts()
    global ACC
    ACC = {n: T.ACC[n] for n in NM}


def run(n, p, edge="66", quick=False, G=None, gs=None, log=None):
    F, a, _ = ACC[n]
    return R.run_g(p, F, replace(a, end=1) if quick else a, edge, G, gs, log)


def dates(log, G):
    """check 2: the increases again, from the raw log only (trades, payouts, losses, balance each morning): [(time, level)]"""
    out, lives = [], [[]]
    for x in log:                                                           # one list per account
        if x[0] == "lost":
            lives.append([])
        elif x[0] in ("trade", "pay", "look"):
            lives[-1].append(x)
    spare, l0 = True, 0
    for k, life in enumerate(lives):
        l, a = l0, 0
        while a < len(life):                                                # one size after the other
            part = life[a:]
            tr = np.array([(x[1], x[2], x[3]) for x in part if x[0] == "trade"], float).reshape(-1, 3)
            up = None
            if len(tr) and l < G.top:
                s0 = tr[0, 0]
                pays = np.array([x[1] for x in part if x[0] == "pay"], float)
                for j, x in enumerate(part):
                    if G.kind == "rolling" and x[0] == "pay" and x[1] >= s0:
                        since = x[1] - 1440 * G.days
                        done = tr[(tr[:, 1] <= x[1]) & (tr[:, 1] > since)]
                        n = np.count_nonzero((pays <= x[1]) & (pays > since))
                        if s0 <= since and n >= G.pays[min(l, len(G.pays) - 1)] and done[:, 2].sum() >= G.gain - 1e-9:
                            up = j
                    elif G.kind != "rolling" and x[0] == ("pay" if G.kind == "review" else "look"):
                        now, ok = (x[2] if x[0] == "pay" else x[1]), False
                        for c in range(int(max(now - s0, 0) // (1440 * G.days))):
                            lo, hi = s0 + c * 1440 * G.days, s0 + (c + 1) * 1440 * G.days
                            cut = np.linspace(lo, hi, (3 if G.kind == "review" else 4) + 1)
                            m = np.histogram(tr[tr[:, 1] < hi, 1], cut, weights=tr[tr[:, 1] < hi, 2])[0]
                            n = np.count_nonzero((pays >= lo) & (pays < hi))
                            ok |= n >= G.pays[0] and (m.min() >= G.gain - 1e-9 if G.kind == "review" else m.sum() >= G.gain - 1e-9 and np.count_nonzero(m > 0) >= 2)
                        if ok and (G.kind == "review" or x[2] >= -1e-9):
                            up = j
                    if up is not None:
                        break
            if up is None:
                break
            l += 1
            out.append((part[up][1], l))
            a += up + 1
        l0 = 0
        if l >= G.retry and spare and k + 1 < len(lives):
            spare, l0 = False, l
    return out


def same(x, y):
    x, y = ((sorted(v[0], key=lambda e: (e[0], float(e[1]))), sorted(v[1])) for v in (x, y))
    return len(x[0]) == len(y[0]) and all(abs(a[0] - b[0]) < 1e-9 and abs(float(a[1]) - float(b[1])) < 1e-6 for a, b in zip(x[0], y[0])) and x[1] == y[1]


def checkjob(j):
    n, q, sd, quick = j
    F, a, _ = ACC[n]
    out = [0] * 7                                                           # histories, off differs, dates differ, before the first payout differs, increases, broken rule noticed, histories with an increase
    G = PLAN[n]
    for p in N.paths(q, sd, 50):
        b = replace(a, end=1) if quick else a
        x, y, log = T.C.World(p, F, b, "66", None).run(), run(n, p, "66", quick), []        # x = today's simulator, as used for the tables
        z = run(n, p, "66", quick, G, None, log)
        g = [(t, l) for w, t, l in (v for v in log if v[0] == "grow")]
        d = dates([v for v in log if v[0] != "grow"], G)
        bad = dates([v for v in log if v[0] != "grow"], replace(G, days=G.days - 3))
        k = next((i for i, (_, v) in enumerate(y[0]) if v > 0 and not isinstance(v, N.Back)), len(y[0]))
        out[0] += 1
        out[1] += not same(x, y)
        out[2] += g != d
        out[3] += not all(abs(a[0] - b[0]) < 1e-9 and abs(float(a[1]) - float(b[1])) < 1e-6 for a, b in zip(y[0][:k + 1], z[0][:k + 1]))
        out[4] += len(g)
        out[5] += g != bad
        out[6] += len(g) > 0
    return n, out


def p1job(j):
    n, g, q, sd, z, edge, gs = j
    out = []
    for p in N.paths(q, sd):
        log = []
        e = run(n, p, edge, z, PLAN[n] if g else None, gs, log)
        x = N.stats(e)
        got = [i for i, v in enumerate(log) if v[0] == "grow"]
        lives = sum(v[0] == "lost" for v in log) + bool([v for v in log if v[0] == "trade"] and log[-1][0] != "lost")
        first = sum(log[i][2] == 1 for i in got)
        out.append((x[0], x[4], x[3], x[2], x[6] if x[6] == x[6] else 0., lives, first, max([log[i][2] for i in got], default=0), x[5]))
    return j, np.array(out, float)                                          # profit a year, first 365 days, own cash, first money day, first payout, funded accounts, those that grew, highest level, fees a year


def grid(n):
    if n.startswith("AIFO"):
        return [Set(a / 100, b / 100, pause=z, req=.01) for a in (.6, .8, 1., 1.25, 1.5, 2.25) for b in (.8, 1., 1.25, 1.5, 2.25) for z in (.01, .02, .04, 9.)]
    if n.startswith("Audacity"):
        return [Set(a / 100, b / 100, req=.02, pause=9., month=m) for a in (.6, .8, 1., 1.25, 1.5) for b in (.6, .8, 1., 1.25, 1.5) for m in (0., .026)]
    F, a, _ = ACC[n]
    now = max(a.m, F.minpay)
    return [Set(x, y, True, r) for x in (.6, .8, 1., 1.25) for y in (.6, .8, 1., 1.25) for r in (now, now + .01)]


def row(w, o):
    return o[:, 0].mean() / w[:, 0].mean() - 1, o[:, 1].mean() / w[:, 1].mean() - 1


def text(w, o):
    a, b = row(w, o)
    d = o[:, 0] - w[:, 0]
    return (f"profit a year {w[:, 0].mean():6,.0f} -> {o[:, 0].mean():6,.0f} ({a:+.1%} ±{d.std() / len(d) ** .5 / w[:, 0].mean():.1%}) | first year {w[:, 1].mean():6,.0f} -> {o[:, 1].mean():6,.0f} ({b:+.1%}) | "
            f"funded accounts that grow {o[:, 6].sum() / max(o[:, 5].sum(), 1):.1%}, histories with one {np.mean(o[:, 6] > 0):.0%}, highest level {o[:, 7].max():.0f} | own cash {N.med(w[:, 2]):.0f} / {N.med(w[:, 2], .95):.0f} -> "
            f"{N.med(o[:, 2]):.0f} / {N.med(o[:, 2], .95):.0f} | first money day {N.med(w[:, 3]):.0f} -> {N.med(o[:, 3]):.0f}")


if __name__ == "__main__":
    setup()
    if ARGS[0] == "check":
        with mp.get_context("fork").Pool(4) as p:
            r = p.map(checkjob, [(n, q, sd, z) for n in NM for q in N.POOLS for sd, z in ((2061, False), (2062, True))], chunksize=1)
        for n in NM:
            o = np.sum([x for k, x in r if k == n], 0)
            print(f"{n:26s} {o[0]} histories | growth off differs from today: {o[1]} | dates of increase differ: {o[2]} (increases: {o[4]} in {o[6]} histories; noticed when the period is 3 days shorter: {o[5]}) | differs up to the first payout: {o[3]}", flush=True)
    if ARGS[0] == "part1":
        pick = [NM[int(k)] for k in ARGS[1:]] or NM
        r = T.many(p1job, [(n, g, q, sd, z, "66", None) for n in pick for g in (0, 1) for q in N.POOLS for sd in range(2081, 2087) for z in (False, True)])
        for n in pick:
            tot = []
            print(n, flush=True)
            for q in N.POOLS:
                for z in (False, True):
                    w, o = (np.concatenate([r[n, g, q, sd, z, "66", None] for sd in range(2081, 2087)]) for g in (0, 1))
                    tot.append(row(w, o))
                    print(f"   {q} {'quick' if z else 'slow ':5s} {text(w, o)}", flush=True)
            m = np.mean(tot, 0)
            print(f"RESULT|{n}|profit a year {m[0]:+.1%}, first year {m[1]:+.1%}|lowest cell {min(x[0] for x in tot):+.1%} / {min(x[1] for x in tot):+.1%}", flush=True)
    if ARGS[0] == "grid":
        n, SS = NM[int(ARGS[1])], range(2091, 2095)
        g = grid(n)
        r = T.many(p1job, [(n, 1, "16-23", sd, False, "66", x) for x in [None] + g for sd in SS])
        w = np.concatenate([r[n, 1, "16-23", sd, False, "66", None] for sd in SS])
        o = {x: np.concatenate([r[n, 1, "16-23", sd, False, "66", x] for sd in SS]) for x in g}
        print(f"{n}: now {w[:, 0].mean():,.0f} a year, first year {w[:, 1].mean():,.0f}")
        best = sorted(g, key=lambda x: -o[x][:, 0].mean())
        ok = [x for x in best if o[x][:, 1].mean() >= w[:, 1].mean()]
        for x in best[:8]:
            print("  ", x, text(w, o[x]), "| first year not lower" if x in ok else "| first year lower")
        print("   allowed, best first:")
        for x in ok[:5]:
            print("  ", x, text(w, o[x]))
        pickle.dump(ok[0] if ok else None, open(f"{S_}/fg_pick_{ARGS[1]}.pkl", "wb"))
        print(f"PICK|{n}|{ok[0] if ok else None}", flush=True)
    if ARGS[0] == "part2":
        n, SS = NM[int(ARGS[1])], range(2101, 2107)
        gs = pickle.load(open(f"{S_}/fg_pick_{ARGS[1]}.pkl", "rb"))
        cells = [(q, z, "66") for q in N.POOLS for z in (False, True)] + [(q, False, e) for q in N.POOLS for e in ("full", "bad")]
        r = T.many(p1job, [(n, g, q, sd, z, e, x) for g in (0, 1) for q, z, e in cells for sd in SS for x in (None, gs)])
        get = lambda g, c, x: np.concatenate([r[n, g, c[0], sd, c[1], c[2], x] for sd in SS])
        print(f"{n}: {gs}", flush=True)
        a, b, cash, side = [], [], [], []
        for c in cells:
            w, o = get(1, c, None), get(1, c, gs)
            x, y = row(w, o)
            print(f"   {c[0]} {'quick' if c[1] else 'slow ':5s} {c[2]:4s} {text(w, o)}", flush=True)
            if c[2] == "66":
                a.append(x), b.append(y)
                cash.append(N.med(o[:, 2]) <= N.med(w[:, 2]) + .5 and N.med(o[:, 2], .95) <= N.med(w[:, 2], .95) + .5)
            else:
                side.append(x)
            w, o = get(0, c, None), get(0, c, gs)
            x, y = row(w, o)
            print(f"      if the firm refuses every increase: profit a year {w[:, 0].mean():,.0f} -> {o[:, 0].mean():,.0f} ({x:+.1%}), first year {w[:, 1].mean():,.0f} -> {o[:, 1].mean():,.0f} ({y:+.1%})", flush=True)
        ok = [("profit +5% on average", np.mean(a) >= .05), ("profit not lower in any cell", min(a) >= 0), ("first year", min(b) >= -.01 and np.mean(b) >= 0), ("own cash", all(cash)), ("full and bad edge", min(side) >= 0)]
        print(f"RESULT|{n}|{'PASS' if all(v for _, v in ok) else 'FAIL: ' + ', '.join(k for k, v in ok if not v)}|profit a year {np.mean(a):+.1%} (lowest {min(a):+.1%}), first year {np.mean(b):+.1%} (lowest {min(b):+.1%}), other edges lowest {min(side):+.1%}", flush=True)
