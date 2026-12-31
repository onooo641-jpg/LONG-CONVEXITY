"""PAYLATER (docs/PREREG_PAYLATER_20261231.md): FXIFY's $5 challenge passed on the side, the funded account bought only when plan C's account fails
SOCKET=.. python3 -I scripts/simrun.py scripts.paylater_20261231 check | s1 | b1 | s2 | judge NAME"""
import multiprocessing as mp
import sys

import numpy as np

import scripts.nextbig_20261231 as B

ARGS = sys.argv[1:]
A, Y, replace = B.A, B.Y, B.replace
DAY, CARD = 1440, 1.025
FX = "FXIFY Pay Later 200K 10K"
ACT = {1e4: 79., 25e3: 184., 5e4: 345., 1e5: 569.}                              # the firm's own list after the pass
FIRST = 60.06                                                                   # part B: first try with a code
CUT = 1.


def setup():
    global G, N, T, C, R
    B.setup()
    G, N, T, C, R = B.G, B.N, B.T, B.C, B.R


def firm(K):
    F, a = G.W[FX][:2]
    return G.X.firm(F, wk=0, brk=False, lo=.002, lk=0., size=K, act=ACT[K], minpay=50. / K, split=F.split * CUT), a


def after(p, s):
    ent = N._P["ent"]
    return [(i, sh) for i, sh in p if ent[i] + sh * DAY > s]


def chain(p, s, e, z, com, ever=True):
    """$5 challenges from minute s on, each failed one followed by the next -> [(minute, -5)], minute of the pass or None"""
    F, a = firm(25e3)
    q = after(p, s)
    for n in (60, len(q)):                                                      # the pass depends only on the trades before it: a short stretch first
        ev = R.run_h(q[:n], F, replace(a, com=a.com + com, end=int(z)), e, quit=A.never, at0=s, ever0=ever)[0]
        k = next((i for i, (_, v) in enumerate(ev) if v == -F.act), None)
        if k is not None:
            return ev[:k], ev[k][0]
    return ev, None


def funded(p, t, ev, K, e, z, com, ever=True):
    """the passed account bought at minute t, until it fails -> all events, (minute, True) or None"""
    F, a = firm(K)
    F = replace(F, evals=(), fee=F.act, act=0.)
    day, ent = N.wd_add(t // DAY, F.wait[int(z)]) + 1, N._P["ent"]
    q = [(i, sh) for i, sh in p if (ent[i] + sh * DAY) // DAY >= day]
    return R.run_h(q, F, replace(a, com=a.com + com, end=int(z)), e, quit=B.fails, ev0=ev, at0=t, ever0=ever)[:2]


def plan(p, o, start, e="66", z=False, com=0., mem=None):
    """part A: start = plan C until its first failure after a payout; o = dict(sizes, side, res, db)"""
    mem = {} if mem is None else mem

    def ch(s):
        return mem.setdefault(("c", s), None) or mem.__setitem__(("c", s), chain(p, s, e, z, com)) or mem["c", s]

    def fu(K, t):
        if ("f", K, t) not in mem:
            mem["f", K, t] = funded(p, t, [], K, e, z, com)
        return mem["f", K, t]

    ev, gone = list(start[0]), start[1]
    S, ready = sorted(o["sizes"], reverse=True), {}
    if o["side"] and any(v > 0 for _, v in ev):
        t0 = min(w for w, v in ev if v > 0)
        for K in S:
            f, ready[K] = ch(t0)
            ev += f
    while gone:
        t = gone[0]
        x, day = B.have(ev, t), (t - B.lo()) / DAY
        c = None
        if day <= o["db"]:
            c = next((K for K in S if ready.get(K) is not None and ready[K] <= t and x >= ACT[K] * CARD + o["res"]), None)
            if c is None and o["side"]:
                c = next((K for K in S if ready.get(K) is not None and x >= ACT[K] * CARD + o["res"]), None)
            if c is None and not o["side"]:
                c = next((K for K in S if K not in ready and x >= (ACT[K] + 15) * CARD + o["res"]), None)
                if c is not None:
                    f, ready[c] = ch(t)
                    ev += f
                    if ready[c] is None:
                        break                                                   # not passed before the end of the data
            if c is not None and ready[c] > t:
                t = ready[c]
                if B.have(ev, t) < ACT[c] * CARD:
                    c = None                                                    # too many $5 tries: keep the pass, plan C goes on
        if c is not None:
            w, gone = fu(c, t)
            ev = ev + w
            del ready[c]
            if o["side"] and gone:
                f, ready[c] = ch(gone[0])
                ev += f
        else:
            w, gone = B.ten(p, t, ev, e, z, B.fails)
            ev = list(w)
    return ev


def second(p, e, z, com=0., most=2):
    """part B -> events of plan C at the real first price, events with a passed $10K account instead of the second try, what happened"""
    now = sorted(G.first(G.FP, p, e, z, A.never)[0], key=lambda y: y[0])
    now[0] = (now[0][0], -FIRST)
    ev, gone, _ = G.first(G.FP, p, e, z, lambda t, ev, fail: fail and not A.paid(ev))
    ev = sorted(ev, key=lambda y: y[0])
    ev[0] = (ev[0][0], -FIRST)
    f, tp = chain(p, B.lo(), e, z, com, ever=False)
    if len(f) > most:
        f, tp = f[:most], None
    if not gone or tp is None or tp > gone[0]:
        end = gone[0] if gone else np.inf
        return now, now + [y for y in f if y[0] <= end], 0
    t, ev = gone[0], ev + f
    w, gone = funded(p, t, [], 1e4, e, z, com, ever=False)
    ev = ev + w
    if gone:
        ev = list(B.ten(p, gone[0], ev, e, z, A.never)[0])
    return now, ev, 1


def options():
    o = {}
    for nm, s in (("$25K", (25e3,)), ("$50K", (5e4,)), ("$100K", (1e5,)), ("$50K or $25K", (5e4, 25e3)), ("$100K, $50K or $25K", (1e5, 5e4, 25e3))):
        for side in (True, False):
            for res in (0, 77, 154):
                for db in (270, np.inf):
                    o[f"{nm}, {'passed on the side' if side else 'started after the failure'}, ${res} stays{', until day 270' if db < 999 else ''}"] = dict(sizes=s, side=side, res=res, db=db)
    return o


def job(j):
    q, z, sd, n, e, com, mode = j
    global CUT
    out = []
    for p in T.paths_y(q, sd, n, A.WEEKS):
        if mode == "b":
            now, new, used = second(p, e, z, com)
            out.append([B.money(now), B.money(new), (used, 0, 0, 0)])
            continue
        s = B.begin(p, e, z)
        row = [B.money(G.first(G.FP, p, e, z, A.never)[0])]
        mem = {}
        row += [B.money(plan(p, o, s, e, z, com, mem)) for o in OPT]
        if mode == "judge":
            CUT = .7
            row += [B.money(plan(p, o, s, e, z, com)) for o in OPT]
            CUT = 1.
            row.append(B.money(B.plan(p, STEP["o"], s, e, z, com, STEP["res"], db=STEP["db"], do=STEP["do"])))
        out.append(row)
    return np.array(out, float)


def run(cells, sd, n, mode="a"):
    J = [(q, z, s, n, e, com, mode) for q, z, e, com in cells for s in sd]
    with mp.get_context("fork").Pool(4) as w:
        r = dict(zip(J, w.map(job, J, chunksize=1)))
    return {(q, z, e, com): np.concatenate([r[q, z, s, n, e, com, mode] for s in sd]) for q, z, e, com in cells}


def cmpr(y, b):
    return (y[:, 0].mean() / b[:, 0].mean() - 1, np.median(y[:, 0]) / np.median(b[:, 0]) - 1, 100 * (np.mean(y[:, 0] < 0) - np.mean(b[:, 0] < 0)), 100 * (np.mean(y[:, 0] >= 500) - np.mean(b[:, 0] >= 500)),
            y[:, 3].mean() / b[:, 3].mean() - 1)


def checkjob(j):
    q, sd, n = j
    k = lambda v: sorted((t, round(float(x), 6)) for t, x in v)
    bad = [0, 0, 0, 0]
    for p in T.paths_y(q, sd, n, A.WEEKS):
        s = B.begin(p, "66", False)
        now = G.first(G.FP, p, "66", False, A.never)[0]
        bad[0] += k(plan(p, dict(sizes=(), side=False, res=0, db=0), s)) != k(now)
        one = R.run_h(p, *firm(1e4), "66", quit=B.fails, at0=B.lo(), ever0=False)[:2]                  # the plan of the $5 account in one run, until the first failure (challenge or funded)
        f, tp = chain(p, B.lo(), "66", False, 0., ever=False)
        two = (f, None) if tp is None else funded(p, tp, list(f), 1e4, "66", False, 0., ever=False)
        if len(f) == 1:                                                         # passed at the first try: both runs end at the same failure
            bad[1] += k(one[0]) != k(two[0]) or (one[1] or (0,))[0] != (two[1] or (0,))[0]
            bad[2] += 1
        else:                                                                   # failed at least once: the first failure must be the second fee
            bad[1] += len(f) > 1 and one[1][0] != f[1][0]
            bad[2] += 1
        late = funded(p, (tp or B.lo()) + 1440, list(f), 1e4, "66", False, 0., ever=False)
        bad[3] += len(f) == 1 and tp is not None and k(late[0]) != k(two[0])
    return j, bad


if __name__ == "__main__":
    setup()
    B.weak()
    O = options()
    if ARGS[0] == "check":                                                      # reset discounts off, as in scripts/nextbig_20261231.py: its hand-over buys at the full price
        T.V[C.FP] = (T.V[C.FP][0], replace(T.V[C.FP][1], rs=0))
        with mp.get_context("fork").Pool(4) as w:
            for (q, sd, n), b in w.imap(checkjob, [(q, sd, 100) for q in N.POOLS for sd in (3035, 3036)], chunksize=1):
                print(f"{q} seed {sd}: no bigger account = plan C: {b[0]} of {n} differ | challenge and funded part apart = one run: {b[1]} of {b[2]} differ | bought a day later: {b[3]} differ (must not be 0)")
    if ARGS[0] in ("s1", "b1"):
        OPT = list(O.values())
        n = int(ARGS[1]) if len(ARGS) > 1 else 100
        r = run([(q, False, "66", 0.) for q in N.POOLS], range(3035, 3039) if n < 400 else (3035, 3036), n, "b" if ARGS[0] == "b1" else "a")
        for (q, *_), v in r.items():
            print(q, "plan C", B.line(v[:, 0]))
        if ARGS[0] == "b1":
            for (q, *_), v in r.items():
                b, y, u = v[:, 0], v[:, 1], v[:, 2, 0]
                print(f"{q} passed $10K account instead of the second try {B.line(y)} | used in {u.mean():.1%} | share paid within a year {100 * (np.mean(y[:, 1] < 365) - np.mean(b[:, 1] < 365)):+.1f} points, average {y[:, 0].mean() / b[:, 0].mean() - 1:+.1%}"
                      f" | where it was used: paid {np.mean(b[u > 0, 1] < 365):.0%} -> {np.mean(y[u > 0, 1] < 365):.0%}, average {b[u > 0, 0].mean():,.0f} -> {y[u > 0, 0].mean():,.0f}")
            raise SystemExit
        t = {nm: [cmpr(v[:, 1 + i], v[:, 0]) for v in r.values()] for i, nm in enumerate(O)}
        ok = [nm for nm, x in t.items() if all(c[0] >= .10 and c[1] >= 0 and c[2] <= 2 for c in x)]
        print(f"{len(ok)} of {len(O)} go on\naverage / typical / points below zero / points of years with at least $500 / two years, 2016-23 | 2024-26")
        for nm in sorted(O, key=lambda k: (k not in ok, -t[k][0][0])):
            print(f"{'OK ' if nm in ok else '   '}{nm:74s}" + " | ".join(f"{c[0]:+5.0%} {c[1]:+5.0%} {c[2]:+5.1f} {c[3]:+5.1f} {c[4]:+5.0%}" for c in t[nm]))
