"""NEXTBIG (docs/PREREG_NEXTBIG_20261231.md): plan C until an account fails after a payout, then a bigger account whenever the money received covers it
python3 -I scripts/nextbig_20261231.py list ; SOCKET=.. python3 -I scripts/simrun.py scripts.nextbig_20261231 check | s1 PART | s1b"""
import json
import sys

ARGS = sys.argv[1:]
LIST, PICK = "docs/jx_runs/nextbig_list_20261231.json", "/tmp/claude-0/s/310140017339/scratchpad/nextbig_{}.json"
DAY, BUDGET, CARD = 1440, 154.5, 1.025

if __name__ == "__main__" and ARGS[0] == "list":                            # accounts above $12.5K were read by scripts/size154_20261231.py's method (its a.json / l.json)
    s = "/tmp/claude-0/s/310140017339/scratchpad/size/"
    u = {}
    for d in json.load(open(s + "l.json")) + json.load(open(s + "a.json")):
        if 12500 < d["size"] <= 100000 and d["fee"] + d["act"] <= 330 and d["mx"] and min(d["mx"]) > 0 and max(d["mx"]) <= .5:
            k = json.dumps([d["size"], round(d["fee"]), round(d["act"]), d["tg"], d["day"], d["mx"], d["trail"], d["split"], d.get("fday"), d.get("fdd")])
            u.setdefault(k, dict(d, names=[]))["names"].append(f"{d['firm']} {d['plan'][-40:]}".strip())
    json.dump(list(u.values()), open(LIST, "w"), indent=0)
    n = [x for v in u.values() for x in v["names"]]
    print(len(n), "accounts,", len(u), "different rule sets,", len({x.split()[0] for x in n}), "firms")
    raise SystemExit

import multiprocessing as mp

import numpy as np

import scripts.nexttry2_20261230 as Y
import scripts.nexttry_20261230 as A

replace = Y.replace


def setup():
    global G, N, T, C, R
    Y.ready()
    G, N, T, C, R = Y.G, Y.N, Y.T, Y.C, Y.R


def lo():
    return int(np.datetime64(N._P["LO"], "m").astype("int64"))


def have(ev, t):
    return sum(v * (CARD if v < 0 else 1.) for w, v in ev if w <= t)


def ten(p, t, before, e, z, quit):
    """plan C's $10K account bought at minute t, until it fails (scripts/nexttry_20261230.plan_c with an end) -> events, (minute, True) or None"""
    b = replace(T.V[C.FP][1], er=.014, rf00=.014, cc=.5, **(N.QUICK if z else {}))
    ent, hi = N._P["ent"], int(np.datetime64(N._P["HI"], "m").astype("int64"))
    x, big = 0., np.inf
    for w, v in sorted(before, key=lambda y: y[0]):
        if w <= t:
            x += v
            big = min(big, w) if v > 0 and x >= b.n1 * N.FEE2 else big
    three = bool(b.v3) and x >= b.n3 * N.FEE2
    was = any(abs(v + N.FEE3) < 1e-6 for _, v in before) and A.paid(before)
    w = G.Leave([(i, sh) for i, sh in p if ent[i] + sh * DAY > t], None, replace(b, first3=b.er3) if three and not was else b, e, None)
    w.first, w.rule, w.ea, w.pt, w.quit = True, None, None, x, quit
    w.acc, w.bought = {0: w.mk(was)}, {0: 0}
    next(w.acc[0])
    if was:
        w.ev.append((t, -w.fee[0]))
    w.ev[0] = (t, w.ev[0][1])
    w.pt, w.big, w.chain = x + w.ev[0][1], big, not three and not was
    w.paid = t if A.paid(before) else np.inf
    w.coming = sorted((y for y in before if y[0] > t), key=lambda y: y[0])
    for i, sh in w.path:
        w.t = ent[i] + sh * DAY
        if w.gone or w.t >= hi:
            break
        w.acc[0].send((i, sh, True))
    return list(before) + w.ev, w.gone


fails = lambda t, ev, fail: fail


def big(p, t, ev, o, e, z, com=0.):
    """the candidate o = (Firm, Arm) bought at minute t, until it fails"""
    F, a = o
    ent = N._P["ent"]
    return R.run_h([(i, sh) for i, sh in p if ent[i] + sh * DAY > t], F, replace(a, com=a.com + com, end=int(z)), e, quit=fails, ev0=ev, at0=t, ever0=A.paid(ev))[:2]


def plan(p, o, start, e="66", z=False, com=0., res=0., log=None, own=True, db=np.inf, do=None, nxt=None, fee0=None):
    """start = plan C until its first failure after a payout (events, that moment); o = one candidate or several, the largest first; res = what must stay after the purchase; own = False: only money received buys accounts (amendment 3);
    db = last day of the first year for a bigger account, do = last day for own cash after a payout (amendment 5)"""
    ev, gone = list(start[0]), start[1]
    o = o if isinstance(o, list) else [o]
    nxt, fee0 = nxt or ten, fee0 or N.FEE2                                  # the next account when it is not a bigger one
    while gone:
        t = gone[0]
        x = have(ev, t)
        day = (t - lo()) / DAY
        c = next((c for c in o if x >= c[0].fee * CARD + res), None) if day <= db or day >= 365 else None
        if not c and not (own if do is None else day <= do) and x < fee0 * CARD:                            # not even the $10K account: wait for a payout on the way, else stop
            t = min((w for w, v in ev if w > t and v > 0), default=None)
            if t is None:
                break
            gone = (t, True)
            continue
        if log is not None:
            log.append((round((t - lo()) / DAY), round(x), c[0].size if c else 1e4))
        ev, gone = big(p, t, ev, c, e, z, com) if c else nxt(p, t, ev, e, z, fails)
        ev = list(ev)
    return ev


def money(ev):
    return A.totals(sorted(ev, key=lambda y: y[0]), lo(), BUDGET)


def begin(p, e, z):
    ev, gone, _ = G.first(G.FP, p, e, z, lambda t, ev, fail: fail and A.paid(ev))
    return ev, gone


def other(n, p, e, z, x, plain=False):
    """today's plan at firm n (first account there, FundingPips' $10K after a failure before any payout), with the step x after a payout; x None = no step"""
    ev, gone = Y.begin(n, p, e, z, fails, plain=plain)
    own = True
    while gone and not A.paid(ev):
        ev, gone = ten(p, gone[0], ev, e, z, fails)
        own = False
    if not gone:
        return ev
    x = x or dict(o=[])
    k = dict(nxt=lambda p, t, ev, e, z, q: own_next(n, p, t, ev, e, z, plain), fee0=G.W[n][0].fee) if own else {}
    return plan(p, x["o"], (ev, gone), e, z, 0., x.get("res", 0.), own=x.get("own", True), db=x.get("db", np.inf), do=x.get("do"), **k)


def own_next(n, p, t, ev, e, z, plain):
    """the next account at firm n itself after a payout: today's stronger or other version if the money ahead covers it (rule of scripts/nextfirm_20261229.py), else the first version"""
    l, c = G.E.PASS.get(n, (None, 0.))
    x = sum(v for w, v in ev if w <= t)
    home = G.W[n]
    F, a, g = (G.L[n][l] if l and x >= (1 + c) * G.L[n][l][0].fee else home[4] or (home[0], home[1], home[3]))[:3]
    if F.up and x >= F.up[0] * F.fee:                                       # the dearer version of the same account
        F = F.up[1]
    if (F, a) != home[:2]:                                                  # (AIFO's single free retry is granted again to each account here: 12 and 11 of 100 histories differ in the check)
        k = dict(size=12770., lk=.03) if n == G.FT else {}
        F = G.X.firm(F, wk=0, brk=False, lo=.002, **{"size": F.size, "lk": 0., **k, **(dict(reset=0.) if plain else {})})
        ent = N._P["ent"]
        return R.run_h([(i, sh) for i, sh in p if ent[i] + sh * DAY > t], F, replace(a, end=1) if z else a, e, G=g, quit=fails, ev0=ev, at0=t, ever0=True, **home[2])[:2]
    return Y.begin(n, p, e, z, fails, ev, t, plain)


def ojob(j):
    n, q, z, sd, m, mode = j
    lim = 1.025 * ((84. if "FXIFY" in n else G.W[n][0].fee) + N.FEE2) + 10.5
    f = lambda ev: A.totals(sorted(ev, key=lambda y: y[0]), lo(), lim)
    k = lambda v: sorted((t, round(float(x), 6)) for t, x in v)
    out = []
    for p in T.paths_y(q, sd, m, A.WEEKS):
        now = Y.life(n, G.FP, p, "66", z, plain=True)[0] if mode == "check" else A.life(n, "B", p, "66", z)[0]
        if mode == "check":
            out.append([k(now) != k(other(n, p, "66", z, None, plain=True)), k(now) != k(other(n, p, "66", z, OPT[0], plain=True))])
        else:
            out.append([f(now)] + [f(other(n, p, "66", z, o)) for o in OPT])
    return j, np.array(out, float)


def option(d, c, f, w=.03):
    k = len(d["tg"])
    F = G.X.Firm(float(d["fee"]), tuple(R.E1(d["tg"][i], d["day"][i], d["mx"][i], 0, 0) for i in range(k)), d.get("fday", d["day"][-1]), d.get("fdd", d["mx"][-1]), d["split"], (.01, .01), (15., 15.), size=float(d["size"]), trail=bool(d["trail"]),
                 act=float(d["act"]), refund=True, wait=(2, 1), pwait=(1, 0), proc=(1, 0), arrive=(5, 2), news="", minpay=.01, lo=.002, every=14, first=-1, days=0)
    return F, R.Arm(tab=((c,) * 4 + (0.,) * 4,) * max(k, 1), rf=f / .01, rf0=1., cf=.5, cf2=.5, pause=w, ask=True, st=1, lv=(15., 15.))


def cells(d):
    L, D, fL, fD = min(d["mx"]), min(d["day"]), d.get("fdd", d["mx"][-1]), d.get("fday", d["day"][-1])
    c = sorted({round(min(k * L, .024, D / 1.2), 5) for k in (.12, .20)}) if d["tg"] else [.01]
    f = sorted({round(min(k * fL, .014, fD / 1.2), 5) for k in (.10, .14)})
    return [(x, y) for x in c for y in f]


def job(j):
    """one block of histories: rows plan C + every option"""
    q, z, sd, n, e, com = j
    out = []
    for p in T.paths_y(q, sd, n, A.WEEKS)[PART[0]::PART[1]]:
        s = begin(p, e, z)
        b = money(G.first(G.FP, p, e, z, A.never)[0])
        out.append([b] + [money(plan(p, o["o"], s, e, z, com, o.get("res", 0.), own=o.get("own", True), db=o.get("db", np.inf), do=o.get("do")) if isinstance(o, dict) else plan(p, o, s, e, z, com)) if s[1] else b for o in OPT])
    return np.array(out, float)


def part(g):
    """a quarter of the 100 histories of stage 1"""
    global PART
    PART = (g, 4)
    return job(("16-23", False, 3005, 100, "66", 0.))


def again(g):
    """a quarter of the 200 histories of the second reading"""
    global PART
    PART = (g, 4)
    return job(("16-23", False, 3006, 200, "66", 0.))


def weak():
    """winners 10% smaller"""
    a = N._P["t"]["66"]
    pts = [v * .9 if v > 0 else v for v in a["pts"]]
    N._P["t"]["weak"] = {**a, "pts": pts}


def judge(names, O, sd, n, title="", strict=False):
    """stage 2 for the options in O (the last one of each pair is the same option with the payouts of the bigger accounts x 0.7)"""
    global OPT
    weak()
    cut = lambda o: dict(o, o=[(G.X.firm(F, split=F.split * .7), a) for F, a in o["o"]])
    OPT = [x for o in O for x in (o, cut(o))]
    C4 = [(q, z, e, com) for q in N.POOLS for z, e, com in ((False, "66", 0.), (True, "66", 0.), (False, "weak", 0.), (False, "66", 1.))]
    J = [(q, z, s, n, e, com) for q, z, e, com in C4 for s in sd]
    with mp.get_context("fork").Pool(4) as w:
        r = dict(zip(J, w.map(job, J, chunksize=1)))
    ok = [[] for _ in O]
    for q, z, e, com in C4:
        v = np.concatenate([r[q, z, s, n, e, com] for s in sd])
        b = v[:, 0]
        nm = "winners 10% smaller" if e == "weak" else "1 point worse" if com else "quick" if z else "slow"
        print(f"\n## {q} {nm} ({len(b)} histories)\n   {'plan C':44s} {line(b)}")
        main = e == "66" and not com
        for k, name in enumerate(names):
            y, c = v[:, 1 + 2 * k], v[:, 2 + 2 * k]
            d = y[:, 0] - b[:, 0]
            g, m = y[:, 0].mean() / b[:, 0].mean() - 1, np.median(y[:, 0]) / np.median(b[:, 0]) - 1
            low = 100 * (np.mean(y[:, 0] < 0) - np.mean(b[:, 0] < 0))
            same = abs(y[:, 1].mean() - b[:, 1].mean()) <= 1 and y[:, 2].mean() <= b[:, 2].mean() + 1 and np.quantile(y[:, 2], .9) <= np.quantile(b[:, 2], .9) + 1
            t2 = y[:, 3].mean() / b[:, 3].mean() - 1
            gc = c[:, 0].mean() / b[:, 0].mean() - 1
            good = (g >= .05 and m >= 0 and same and low <= .5 and t2 >= 0 and gc >= 0) if main else g >= 0
            p5 = 100 * (np.mean(y[:, 0] >= 500) - np.mean(b[:, 0] >= 500))
            if strict:                                                     # amendment 4
                good = good and m >= 0 and p5 >= -2
            ok[k].append(good)
            print(f"   {name:44s} {line(y)}\n   {'':44s} average {g:+.0%}, typical {m:+.0%}, below zero {low:+.1f} points, at least $500 {p5:+.1f} points, two years {t2:+.0%}; bigger accounts' payouts x 0.7: {gc:+.0%} | {'ok' if good else 'NOT OK'}")
            if main and not z:
                Q = lambda x: " / ".join(f"{np.quantile(x, w):,.0f}" for w in (.1, .25, .5, .75, .9))
                print(f"   {'':44s} 10 / 25 / 50 / 75 / 90% of the years: plan C {Q(b[:, 0])} | new {Q(y[:, 0])}\n   {'':44s} better in {np.mean(d > 1):.0%}, the same in {np.mean(abs(d) <= 1):.0%}, worse in {np.mean(d < -1):.0%} of the years; when worse, by {-np.median(d[d < -1]) if (d < -1).any() else 0:,.0f} typically")
    print()
    for name, k in zip(names, ok):
        print(f"{title}{name}: {'PASS' if all(k) else 'FAIL'}")
    return r


def g5(n, O, show=None, sd=range(3007, 3011)):
    """amendments 4 and 5: the choice"""
    global OPT
    OPT, names = list(O.values()), list(O)
    C4 = [(q, e) for q in N.POOLS for e in ("66", "weak")]
    weak()
    J = [(q, False, s, n, e, 0.) for q, e in C4 for s in sd]
    with mp.get_context("fork").Pool(4) as w:
        r = dict(zip(J, w.map(job, J, chunksize=1)))
    T_ = {}
    for c in C4:
        v = np.concatenate([r[c[0], False, s, n, c[1], 0.] for s in sd])
        b = v[:, 0]
        f = lambda y: (y[:, 0].mean(), np.median(y[:, 0]), 100 * np.mean(y[:, 0] < 0), 100 * np.mean(y[:, 0] >= 500), y[:, 3].mean())
        T_[c] = [f(b)] + [f(v[:, 1 + m]) for m in range(len(names))]
        print(c[0], "winners 10% smaller" if c[1] == "weak" else "normal", "plan C", line(b), f"| at least $500: {np.mean(b[:, 0] >= 500):.1%}")
    ok = []
    for m in range(len(names)):
        good = all(y[0] >= x[0] and y[1] >= x[1] and y[2] <= x[2] + .5 and y[3] >= x[3] - 2 and y[4] >= x[4] for x, y in ((T_[c][0], T_[c][1 + m]) for c in C4))
        ok.append(good and T_[C4[0]][1 + m][0] >= 1.05 * T_[C4[0]][0][0])
    print(sum(ok), "of", len(names), "meet every bar in all four cases\naverage / typical / points below zero / points of years with at least $500, for", ", ".join(f"{q} {'weak' if e == 'weak' else 'normal'}" for q, e in C4))
    miss = lambda m: sum(max(0., 100 * (1 - y[1] / x[1])) + 5 * max(0., y[2] - x[2] - .5) + 5 * max(0., x[3] - 2 - y[3]) for x, y in ((T_[c][0], T_[c][1 + m]) for c in C4))
    for m in sorted(range(len(names)), key=lambda m: (not ok[m], -T_[C4[0]][1 + m][0]) if not show else (not ok[m], miss(m)))[:show]:
        print(f"{'OK ' if ok[m] else '   '}{names[m]:82s}" + " | ".join(f"{y[0] / x[0] - 1:+4.0%} {y[1] / x[1] - 1:+5.0%} {y[2] - x[2]:+4.1f} {y[3] - x[3]:+5.1f}" for x, y in ((T_[c][0], T_[c][1 + m]) for c in C4)))


STEPS = {"small step": '3% a day, $25K only, $231 stays, bigger until day 300, own cash until day 270', "big step": '3% a day, $50K or $25K, 2.40% wait, $0 stays'}


def others(mode, m):
    """description: the two steps at the ten other $10K accounts"""
    global OPT
    O = {**grid3(), **grid7()}
    OPT = [O[v] for v in STEPS.values()]
    names = [n for n in G.W if n != G.FP]
    if mode == "check":                                                     # no step = today's plan, reset discounts off; the second number shows that the check can fail
        old = T.V[C.FP]
        T.V[C.FP] = (old[0], replace(old[1], rs=0))
    J = [(n, q, False, s, m, mode) for n in names for q in N.POOLS for s in (range(3023, 3027) if mode != "check" else (3027,))]
    with mp.get_context("fork").Pool(4) as w:
        r = dict(w.imap_unordered(ojob, J, chunksize=1))
    for n in names:
        for q in N.POOLS:
            v = np.concatenate([x for j, x in r.items() if j[:2] == (n, q)])
            if mode == "check":
                print(f"{n:26s} {q}: no step {int(v[:, 0].sum())}, small step {int(v[:, 1].sum())} of {len(v)} differ from today's plan")
                continue
            b = v[:, 0]
            txt = [f"{k}: {y[:, 0].mean():6,.0f} ({y[:, 0].mean() / b[:, 0].mean() - 1:+.0%}), typical {np.median(y[:, 0]):6,.0f} ({np.median(y[:, 0]) - np.median(b[:, 0]):+6,.0f}), below zero {100 * (np.mean(y[:, 0] < 0) - np.mean(b[:, 0] < 0)):+.1f}, day {y[:, 1].mean() - b[:, 1].mean():+.0f}, own cash {y[:, 2].mean() - b[:, 2].mean():+.0f}" for k, y in zip(STEPS, (v[:, 1], v[:, 2]))]
            print(f"{n:26s} {q} today {b[:, 0].mean():6,.0f} typical {np.median(b[:, 0]):6,.0f} below zero {np.mean(b[:, 0] < 0):4.0%} | " + " | ".join(txt))


def audacity(p, t, ev, e, z):
    """the agreed growth from day 365 on: from here Audacity's 2-Step for good (loop of scripts/grownext_20261230.py plan()); None = the payouts don't allow it yet"""
    S, ent, ev = G.SPEC["Audacity 2-Step"], N._P["ent"], list(ev)
    best = lambda x: max((k for k in (1, 2, 3) if x >= 9 * S[k][0].fee), default=None)
    if best(have(ev, t)) is None:
        return None
    while True:
        x = have(ev, t)
        k = best(x)
        if k is None:
            if x < S[0][0].fee * CARD:
                return ev
            k = 0
        F, a = S[k]
        w, gone, _ = R.run_q([(i, sh) for i, sh in p if ent[i] + sh * DAY > t], F, replace(a, end=1) if z else a, e, ever0=True, quit=lambda t2, v, fail: fail)
        j = next(j for j, y in enumerate(w) if y[0] == lo() and y[1] == -F.fee)
        w[j] = (t, -F.fee)
        ev = sorted(ev + w, key=lambda y: y[0])
        if not gone:
            return ev
        t = gone[0]


def year1(p, x, start, e="66", z=False):
    """the step x until day 300 (None = plan C's $10K), after that the agreed plan with its growth at Audacity"""
    ev, gone = list(start[0]), start[1]
    x = x or dict(o=[])
    while gone:
        t, m = gone[0], have(ev, gone[0])
        day = (t - lo()) / DAY
        if day >= 365:
            v = audacity(p, t, ev, e, z)
            if v is not None:
                return v
        c = next((c for c in x["o"] if m >= c[0].fee * CARD + x.get("res", 0.)), None) if day <= x.get("db", np.inf) and day < 365 else None
        own = day >= 365 or x.get("own", True) if x.get("do") is None else day <= x["do"] or day >= 365
        if not c and not own and m < N.FEE2 * CARD:
            t = min((w for w, v in ev if w > t and v > 0), default=None)
            if t is None:
                break
            gone = (t, True)
            continue
        ev, gone = big(p, t, ev, c, e, z) if c else ten(p, t, ev, e, z, fails)
        ev = list(ev)
    return ev


def gjob(j):
    q, sd, n, mode = j
    k = lambda v: sorted((t, round(float(x), 6)) for t, x in v)
    out = []
    for p in T.paths_y(q, sd, n, 158):
        s = begin(p, "66", False)
        now = G.plan(G.FP, p, m="Audacity 2-Step")[0]
        if mode == "check":
            out.append([k(now) != k(year1(p, None, s)), k(now) != k(year1(p, OPT[0], s))])
        else:
            out.append([G.totals((v, [], lo()), 154.5) for v in (now, *(year1(p, o, s) for o in OPT))])
    return j, np.array(out, float)


def growing(mode, n):
    """description: the two steps in the first year together with the agreed growth at Audacity after it, three years"""
    global OPT
    O = {**grid3(), **grid7()}
    OPT = [O[v] for v in STEPS.values()]
    if mode == "check":
        T.V[C.FP] = (T.V[C.FP][0], replace(T.V[C.FP][1], rs=0))
    N._P["HI"] = str(np.datetime64(str(N._P["LO"])[:10]) + 1100)              # the prepared process ends the histories before the third year is over
    J = [(q, s, n, mode) for q in N.POOLS for s in (range(3028, 3032) if mode != "check" else range(3032, 3034))]
    with mp.get_context("fork").Pool(4) as w:
        r = dict(w.imap_unordered(gjob, J, chunksize=1))
    for q in N.POOLS:
        v = np.concatenate([x for j, x in r.items() if j[0] == q])
        if mode == "check":
            print(f"{q}: no step {int(v[:, 0].sum())}, small step {int(v[:, 1].sum())} of {len(v)} differ from the agreed plan with its growth (reset discounts off)")
            continue
        for i, nm in enumerate(("agreed plan", *STEPS)):
            print(f"{q} {nm:12s} ({len(v)} histories) {G.show(v[:, i])}")


def pool(J):
    with mp.get_context("fork").Pool(4) as w:
        return np.concatenate(w.map(job, J, chunksize=1))


def flex(size, fee, daily, c, f, wait=.03):
    """FundingPips' 1-Step Flex at another size: official rules of scripts/grownext_20261230.specs(), official lot tiers, clean mornings only"""
    F, _ = G.SPEC["FundingPips"][{1e4: 0, 25e3: 1, 5e4: 2, 1e5: 3}[size]]
    F = G.X.firm(F, fee=float(fee), daily=daily, evals=((.12, daily, .12, 0, 0),), risk=(.01, .01))
    return F, R.Arm(tab=((c,) * 4 + (0.,) * 4,), rf=f / .01, rf0=1., cf=.5, cf2=.5, pause=wait, ask=True, st=1)


def fpopts():
    """amendment 1, part 1: name -> option"""
    o = {"own $10K in this simulator 1.40% 1.10%": dict(o=flex(1e4, 77, .02, .014, .011)), "own $10K in this simulator 1.40% 1.40%": dict(o=flex(1e4, 77, .02, .014, .014))}
    for v, price in ((.02, (192, 269)), (.03, (255, 353))):
        for c in (.010, .014, .0167) + ((.020,) if v == .03 else ()):
            for f in (.011, .014):
                k25, k50 = (flex(z, q, v, c, f) for z, q in zip((25e3, 5e4), price))
                for n, w in (("$25K", [k25]), ("$50K or $25K", [k50, k25])):
                    for r in (0, 77, 154, 308):
                        o[f"{v:.0%} a day, {n}, {c:.2%} {f:.2%}, ${r} stays"] = dict(o=w, res=r)
    return o


PRICE = {.02: {25e3: 192, 5e4: 269, 1e5: 529}, .03: {25e3: 255, 5e4: 353, 1e5: 666}}
STAY = (154, 308, 462, 616)


def grid1():
    """amendment 2, FundingPips"""
    o = {}
    for v, C1, F1 in ((.02, (.014, .0167), (.014, .0167)), (.03, (.020, .024), (.014, .020, .024))):
        for c in C1:
            for f in F1:
                for w in (.03, .06, 9.):
                    k = {z: flex(z, q, v, c, f, w) for z, q in PRICE[v].items()}
                    for top in (5e4, 1e5):
                        for r in STAY:
                            o[f"{v:.0%} a day, to ${top / 1000:.0f}K, {c:.2%} {f:.2%} {f'wait {w:.0%}' if w < 1 else 'no wait'}, ${r} stays"] = dict(o=[k[z] for z in (1e5, 5e4, 25e3) if z <= top], res=r)
    return o


def grid2():
    """amendment 2, the other firms with their adopted settings"""
    o = {}
    for m, s in G.SPEC.items():
        if m != "FundingPips":
            for top in (2, 3):
                for r in STAY:
                    o[f"{m}, to ${(0, 25, 50, 100)[top]}K, ${r} stays"] = dict(o=[s[k] for k in range(top, 0, -1)], res=r)
    return o


SIZES = {"$50K or $25K": (5e4, 25e3), "$50K only": (5e4,), "$100K, $50K or $25K": (1e5, 5e4, 25e3), "$100K or $50K": (1e5, 5e4)}


def grid3():
    """amendment 3: FundingPips"""
    o = {"plan C with the new rule only": dict(o=[], own=False)}
    for v, c, F1 in ((.02, .0167, (.014, .0167)), (.03, .024, (.014, .024))):
        for f in F1:
            for w in (.03, 9.):
                k = {z: flex(z, q, v, c, f, w) for z, q in PRICE[v].items()}
                for n, s in SIZES.items():
                    for r in (0, 77, 154, 231, 308):
                        o[f"{v:.0%} a day, {n}, {f:.2%} {'wait' if w < 1 else 'no wait'}, ${r} stays"] = dict(o=[k[z] for z in s], res=r, own=False)
    return o


def grid4():
    """amendment 3: the other firms with their adopted settings"""
    return {f"{m}, {n}, ${r} stays": dict(o=[s[k] for k in i], res=r, own=False) for m, s in G.SPEC.items() if m != "FundingPips" for n, i in (("$50K or $25K", (2, 1)), ("$50K only", (2,))) for r in (0, 77, 154, 308)}


def grid5():
    """amendment 4: FundingPips, three versions, own cash allowed or not"""
    o = {}
    for v, c, f in ((.02, .0167, .014), (.03, .024, .014), (.03, .024, .024)):
        k = {z: flex(z, q, v, c, f, .03) for z, q in PRICE[v].items()}
        for n, s in (("$50K or $25K", (5e4, 25e3)), ("$25K only", (25e3,)), ("$50K only", (5e4,))):
            for r in (0, 77, 154, 308, 616):
                for own in (False, True):
                    o[f"{v:.0%} a day, {n}, {c:.2%} {f:.2%}, ${r} stays, {'own cash allowed' if own else 'payout money only'}"] = dict(o=[k[z] for z in s], res=r, own=own)
    return o


def grid6():
    """amendment 5: last day for a bigger account, last day for own cash"""
    o = {}
    for v, c, f in ((.02, .0167, .014), (.03, .024, .024)):
        k = {z: flex(z, q, v, c, f, .03) for z, q in PRICE[v].items()}
        for n, s in (("$50K or $25K", (5e4, 25e3)), ("$50K only", (5e4,))):
            for r in (0, 77):
                for db in (180, 240, 300, 9999):
                    for do in (0, 120, 180, 240, 9999):
                        o[f"{v:.0%} a day, {n}, ${r} stays, bigger until day {db if db < 999 else 'any'}, own cash until day {do if do < 999 else 'any'}"] = dict(o=[k[z] for z in s], res=r, db=db, do=do)
    return o


def grid7():
    """amendment 6"""
    o = {}
    for v, c, f in ((.02, .0167, .014), (.03, .024, .024)):
        k = {z: flex(z, q, v, c, f, .03) for z, q in PRICE[v].items()}
        for n, s in (("$50K or $25K", (5e4, 25e3)), ("$50K only", (5e4,)), ("$25K only", (25e3,))):
            for r in (77, 154, 231, 308):
                for db in (240, 300):
                    for do in (210, 240, 270):
                        o[f"{v:.0%} a day, {n}, ${r} stays, bigger until day {db}, own cash until day {do}"] = dict(o=[k[z] for z in s], res=r, db=db, do=do)
    return o


def nano(size, fee, c, f, wait=.03, **k):
    """Blue Guardian 2 Step Nano as listed; k = an unread rule in its bad version"""
    e = k.pop("evals", ((.08, .03, .10, 0, 0), (.05, .03, .10, 0, 0)))
    b = dict(first=14, every=14, refund=False, wait=(4, 2), pwait=(1, 0), proc=(2, 1), arrive=(5, 2), news="5", minpay=.004)
    F = G.X.Firm(float(fee), e, .03, .10, k.pop("split", .97), (.01, .01), (15., 15.), size=float(size), lo=.002, **{**b, **k})
    return F, R.Arm(tab=((c,) * 4 + (0.,) * 4,) * 2, rf=f / .01, rf0=1., cf=.5, cf2=.5, pause=wait, ask=True, st=1, lv=(15., 15.), nwait=True)


def nanoopts():
    """amendment 1, part 2: the choice, rules as listed"""
    o = {}
    for c in (.012, .014, .0175, .020, .024):
        for f in (.010, .012, .014):
            for w in (.03, 9.):
                k25, k50 = nano(25e3, 66.66, c, f, w), nano(5e4, 127., c, f, w)
                n = f"{c:.2%} {f:.2%} {'wait' if w < 1 else 'no wait'}"
                o[f"$25K, {n}, $0 stays"] = dict(o=[k25], res=0)
                for r in (77, 154, 308):
                    o[f"$50K or $25K, {n}, ${r} stays"] = dict(o=[k50, k25], res=r)
    return o


BAD = {"as listed": {}, "fee back at the first payout": dict(refund=True), "loss limit follows the balance, stops at the start": dict(trail=True), "best day at most 25% of a payout": dict(cons=.25), "best day at most 40%": dict(cons=.40),
       "5 trading days a phase and a payout": dict(evals=((.08, .03, .10, 5, 0), (.05, .03, .10, 5, 0)), days=5), "3 days of 0.5% a phase and a payout": dict(evals=((.08, .03, .10, 0, 3), (.05, .03, .10, 0, 3)), pdays=3),
       "1% stays in the account": dict(buffer=.01), "share 85%, 3% fee": dict(split=.8245), "index leverage 1:20": dict(), "price $80 / $152": dict(), "loss limit 8%": dict(evals=((.08, .03, .08, 0, 0), (.05, .03, .08, 0, 0)), dd=.08)}


def badopts(c, f, w, r):
    """the chosen version with each unread rule in its bad version"""
    o = {}
    for n, k in BAD.items():
        x = []
        for size, fee in ((5e4, 127.), (25e3, 66.66)):
            F, a = nano(size, fee * (1.2 if n.startswith("price") else 1.), c, f, w, **k) if n != "loss limit 8%" else nano8(size, fee, c, f, w)
            x.append((F, replace(a, lv=(40 / 3, 40 / 3)) if "leverage" in n else a))
        o[f"$25K, {n}"] = dict(o=x[1:], res=0)
        o[f"$50K or $25K, {n}"] = dict(o=x, res=r)
    return o


def nano8(size, fee, c, f, w):
    F, a = nano(size, fee, c, f, w, evals=((.08, .03, .08, 0, 0), (.05, .03, .08, 0, 0)))
    return G.X.firm(F, dd=.08), a


line = lambda v: f"{v[:, 0].mean():6,.0f} (typical {np.median(v[:, 0]):6,.0f}) | paid {np.mean(v[:, 1] < 365):5.1%} | average day {v[:, 1].mean():3.0f} | own cash {v[:, 2].mean():4.0f} | below zero {np.mean(v[:, 0] < 0):5.1%} | two years {v[:, 3].mean():6,.0f}"
PART = (0, 1)

if __name__ == "__main__":
    setup()
    U = json.load(open(LIST))
    if ARGS[0] == "check":                                                  # plan C handed over to its own $10K account at every failure = plan C without the reset discounts
        old = T.V[C.FP]
        T.V[C.FP] = old if ARGS[1:] == ["reset"] else (old[0], replace(old[1], rs=0))    # "reset": discounts left on, shows that the check can fail
        bad = n = 0
        for q in N.POOLS:
            for p in T.paths_y(q, 3004, 150, A.WEEKS):
                ev, gone = begin(p, "66", False)
                ev = list(ev)
                while gone:
                    ev, gone = ten(p, gone[0], ev, "66", False, fails)
                k = lambda v: sorted((t, round(float(x), 6)) for t, x in v)
                n += 1
                bad += k(ev) != k(G.first(G.FP, p, "66", False, A.never)[0])
        T.V[C.FP] = old
        print("handed over to its own $10K account at every failure:", bad, "of", n, "histories differ")
    if ARGS[0] == "s1":                                                     # part i of k: a share of the rule sets, all on the same histories
        i, k = map(int, ARGS[1:3])
        I = [j for j in range(len(U)) if j % k == i]
        K = [(j, x) for j in I for x in cells(U[j])]
        OPT = [option(U[j], *x) for j, x in K]
        with mp.get_context("fork").Pool(4) as w:
            r = np.concatenate(w.map(part, range(4), chunksize=1))
        b = r[:, 0]
        best = {}
        for m, (j, x) in enumerate(K):
            a = r[:, 1 + m, 0].mean()
            if j not in best or a > best[j][0]:
                best[j] = (a, x, np.median(r[:, 1 + m, 0]), np.mean(r[:, 1 + m, 0] < 0))
        json.dump(dict(base=[b[:, 0].mean(), np.median(b[:, 0]), np.mean(b[:, 0] < 0)], best={str(j): [v[0], list(v[1]), v[2], v[3]] for j, v in best.items()}), open(PICK.format(i), "w"))
        print("part", i, "of", k, ":", len(I), "rule sets,", len(K), "options; plan C", line(b))
    if ARGS[0] == "s1b":                                                    # the best cell of each rule set that got through, read again on seed 3006
        go = []
        for i in range(4):
            d = json.load(open(PICK.format(i)))
            b = d["base"]
            go += [(v[0] / b[0], int(j), tuple(v[1])) for j, v in d["best"].items() if v[0] >= 1.10 * b[0] and v[2] >= b[1] and v[3] <= b[2] + .02]
        go.sort(reverse=True)
        n = len({j for i in range(4) for j in json.load(open(PICK.format(i)))["best"]})
        print(n, "rule sets read,", len(go), "get through the first reading")
        OPT = [option(U[j], *x) for _, j, x in go]
        with mp.get_context("fork").Pool(4) as w:
            r = np.concatenate(w.map(again, range(4), chunksize=1))
        b = r[:, 0]
        print("plan C", line(b))
        pc = lambda v: "/".join(f"{100 * x:.3g}" for x in v)
        out = []
        for m, (_, j, x) in enumerate(go):
            y, d = r[:, 1 + m], U[j]
            ok = y[:, 0].mean() >= 1.10 * b[:, 0].mean() and np.median(y[:, 0]) >= np.median(b[:, 0]) and np.mean(y[:, 0] < 0) <= np.mean(b[:, 0] < 0) + .02
            out.append((ok, y[:, 0].mean() / b[:, 0].mean() - 1, np.median(y[:, 0]) / np.median(b[:, 0]) - 1, np.mean(y[:, 0] < 0), d, x))
        out.sort(key=lambda v: (not v[0], -v[1]))
        print(sum(v[0] for v in out), "get through both, at", len({n.split()[0] for v in out if v[0] for n in v[4]["names"]}), "firms")
        for ok, a, m, z, d, x in out:
            print(f"{("GOES ON" if ok else "closed"):7s} {a:+5.0%} typical {m:+5.0%} below zero {z:4.0%} | ${d['size'] / 1000:.0f}K ${d['fee']:.0f}{f' + {d['act']:.0f}' if d['act'] else ''} T {pc(d['tg']) or 'none'} D {pc(d['day'])} L {pc(d['mx'])}{' trail' if d['trail'] else ''} | {x[0]:.2%} {x[1]:.2%} | {' = '.join(d['names'])[:170]}")
    if ARGS[0] in ("nano", "bad"):
        O = nanoopts() if ARGS[0] == "nano" else badopts(*map(float, ARGS[2:6]))
        OPT, names = list(O.values()), list(O)
        r = pool([("16-23", False, s, int(ARGS[1]), "66", 0.) for s in range(2993, 2997)])
        b = r[:, 0]
        a = lambda m: r[:, 1 + m, 0].mean() / b[:, 0].mean() - 1
        ty = lambda m: np.median(r[:, 1 + m, 0]) / np.median(b[:, 0]) - 1
        z = lambda m: 100 * (np.mean(r[:, 1 + m, 0] < 0) - np.mean(b[:, 0] < 0))
        print(len(b), "histories,", len(OPT), "options\n   plan C", line(b))
        I = range(len(names)) if ARGS[0] == "bad" else [m for g in ("$25K", "$50K") for x in (0, 77, 154, 308) for m in sorted((m for m, k in enumerate(names) if k.startswith(g) and k.endswith(f" ${x} stays")), key=a, reverse=True)[:3]]
        for m in I:
            print(f"   {names[m]:66s} {a(m):+5.0%} typical {ty(m):+5.0%} below zero {z(m):+4.1f} points, own cash {r[:, 1 + m, 2].mean() - b[:, 2].mean():+5.1f}, two years {r[:, 1 + m, 3].mean() / b[:, 3].mean() - 1:+5.0%}")
    if ARGS[0] in ("fp",):                                           # the choice on 2016-23, slow, seeds 2993-2996
        O = fpopts() if ARGS[0] == "fp" else nanoopts()
        OPT, names = list(O.values()), list(O)
        r = pool([("16-23", False, s, int(ARGS[1]), "66", 0.) for s in range(2993, 2997)])
        b = r[:, 0]
        print(len(b), "histories,", len(OPT), "options\n   plan C", line(b))
        show = lambda m: f"{names[m]:46s} {r[:, 1 + m, 0].mean() / b[:, 0].mean() - 1:+5.0%} typical {np.median(r[:, 1 + m, 0]) / np.median(b[:, 0]) - 1:+5.0%} below zero {100 * (np.mean(r[:, 1 + m, 0] < 0) - np.mean(b[:, 0] < 0)):+4.1f} points, own cash {r[:, 1 + m, 2].mean() - b[:, 2].mean():+5.1f}, two years {r[:, 1 + m, 3].mean() / b[:, 3].mean() - 1:+5.0%}"
        for m in range(2 if ARGS[0] == "fp" else 0):
            print("  ", show(m))
        if ARGS[0] == "fp":
            for w in ("2% a day, $25K", "2% a day, $50K", "3% a day, $25K", "3% a day, $50K"):
                for x in (0, 77, 154, 308):
                    I = [m for m, k in enumerate(names) if k.startswith(w) and k.endswith(f" ${x} stays")]
                    print("  ", show(max(I, key=lambda m: r[:, 1 + m, 0].mean())))
        else:
            for m in range(len(names)):
                print("  ", show(m))
    if ARGS[0] in ("g1", "g2"):
        O = grid1() if ARGS[0] == "g1" else grid2()
        OPT, names = list(O.values()), list(O)
        r = pool([("16-23", False, s, int(ARGS[1]), "66", 0.) for s in range(2993, 2997)])
        b = r[:, 0]
        a = lambda m: r[:, 1 + m, 0].mean() / b[:, 0].mean() - 1
        ty = lambda m: np.median(r[:, 1 + m, 0]) / np.median(b[:, 0]) - 1
        z = lambda m: 100 * (np.mean(r[:, 1 + m, 0] < 0) - np.mean(b[:, 0] < 0))
        show = lambda m: f"{names[m]:62s} {a(m):+5.0%} typical {ty(m):+5.0%} below zero {z(m):+4.1f} points, own cash {r[:, 1 + m, 2].mean() - b[:, 2].mean():+5.1f}, two years {r[:, 1 + m, 3].mean() / b[:, 3].mean() - 1:+5.0%}"
        print(len(b), "histories,", len(OPT), "options\n   plan C", line(b))
        ok = sorted((m for m in range(len(names)) if ty(m) >= .03 and z(m) <= .3), key=a, reverse=True)
        print("\nwithin the limits:", len(ok))
        for m in ok[:14]:
            print("  ", show(m))
        print("\nhighest average for each group, limits or not")
        key = (lambda k: (k[:8], k.split(", ")[1], k.split(", ")[-1])) if ARGS[0] == "g1" else (lambda k: k)
        for g in dict.fromkeys(map(key, names)):
            print("  ", show(max((m for m, k in enumerate(names) if key(k) == g), key=a)))
    if ARGS[0] in ("g3", "g4"):
        O = grid3() if ARGS[0] == "g3" else grid4()
        OPT, names = list(O.values()), list(O)
        r = pool([("16-23", False, s, int(ARGS[1]), "66", 0.) for s in range(3007, 3011)])
        b = r[:, 0]
        a = lambda m: r[:, 1 + m, 0].mean() / b[:, 0].mean() - 1
        ty = lambda m: np.median(r[:, 1 + m, 0]) / np.median(b[:, 0]) - 1
        z = lambda m: 100 * (np.mean(r[:, 1 + m, 0] < 0) - np.mean(b[:, 0] < 0))
        show = lambda m: f"{names[m]:60s} {a(m):+5.0%} typical {ty(m):+5.0%} below zero {z(m):+4.1f} points, own cash {r[:, 1 + m, 2].mean() - b[:, 2].mean():+5.1f}, two years {r[:, 1 + m, 3].mean() / b[:, 3].mean() - 1:+5.0%}"
        print(len(b), "histories,", len(OPT), "options\n   plan C", line(b))
        if ARGS[0] == "g3":
            print("  ", show(0))
        ok = sorted((m for m in range(len(names)) if ty(m) >= .05 and z(m) <= 0), key=a, reverse=True)
        print("\nwithin the limits:", len(ok))
        for m in ok[:25]:
            print("  ", show(m))
        print("\nhighest average for each group, limits or not")
        key = (lambda k: (k[:2], k.split(" a day, ")[-1].rsplit(", ", 2)[0], k.split(", ")[-1])) if ARGS[0] == "g3" else (lambda k: k.split(", ")[0])
        for g in dict.fromkeys(map(key, names)):
            print("  ", show(max((m for m, k in enumerate(names) if key(k) == g), key=a)))
    if ARGS[0] == "s2":                                                     # the judgement: fresh seeds 2997-3004, 500 histories each
        O = {**grid3(), **grid4()}
        want = ARGS[2:]
        judge(want, [O[w] for w in want], range(2997, 3005), int(ARGS[1]))
    if ARGS[0] == "g5":
        g5(int(ARGS[1]), grid5())
    if ARGS[0] == "g6":                                                     # one of the two versions: 2% or 3%
        g5(int(ARGS[1]), {k: v for k, v in grid6().items() if k.startswith(ARGS[2])}, 30)
    if ARGS[0] == "g7":
        g5(int(ARGS[1]), {k: v for k, v in grid7().items() if k.startswith(ARGS[2])}, 24, range(3019, 3023))
    if ARGS[0] == "s3":                                                     # the judgement of amendment 4: fresh seeds 3011-3018
        O = {**grid3(), **grid5(), **grid6(), **grid7()}
        judge(ARGS[2:], [O[w] for w in ARGS[2:]], range(3011, 3019), int(ARGS[1]), strict=True)
    if ARGS[0] == "others":
        others(ARGS[1], int(ARGS[2]))
    if ARGS[0] == "grow":
        growing(ARGS[1], int(ARGS[2]))
