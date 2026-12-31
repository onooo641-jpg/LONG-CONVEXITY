"""SIZE154 stage 2 (docs/PREREG_SIZE154_20261231.md): WSFunded PRIME with its official rules, as first account, as one of two tries, or as the next account
SOCKET=.. python3 -I scripts/simrun.py scripts.size154p_20261231 check | fit | ..."""
import multiprocessing as mp
import sys
from collections import namedtuple

import numpy as np

import scripts.nexttry2_20261230 as Y
import scripts.nexttry_20261230 as A

ARGS = sys.argv[1:]
DAY, BUDGET = 1440, float(ARGS[1]) if len(ARGS) > 1 else 154.5                  # fitB 156.5: PRIME $50K as second try costs $155.80 with the first one, card costs included
# c, f = risk of a challenge / funded trade (share of the account); mc, mf = the same on messy mornings (0 = no trade); top = close the funded trade when the balance reaches it (9 = the usual target)
# keep = room to the loss limit that must be left after a withdrawal; lock = the trailing limit stops at the start (not the firm's wording)
Pol = namedtuple("Pol", "K fee c f mc mf top keep lock", defaults=(0., 0., 9., .005, False))


def prime(p, at, x, ev0=(), e="66", z=False, quit=None, com=0., log=None):
    """PRIME bought at minute `at`, again after every failure until quit(t, events) -> events, minute at which it was left or None"""
    P = N._P
    T, ent, ex, eff = P["t"][e], P["ent"], P["ex"], P["eff"]
    S, PX, PTS, MAE, MFE = (T[c] for c in ("S", "px", "pts", "mae", "mfe"))
    K, frac, hi = x.K, P["FRAC"] + com / 29919.25, int(np.datetime64(P["HI"], "m").astype("int64"))
    wait, proc, arrive = ((2, 1, 1) if z else (5, 2, 2))                    # working days: activation (Wednesday / Sunday after the ID check), payout in work, transfer
    news, nw = P["NEW"]["5"], P["nw"]
    ev, bal, peak, funded, start = [*ev0, (at, -x.fee)], 0., 0., False, -1
    for i, sh in p:
        t0, t1 = ent[i] + sh * DAY, ex[i] + sh * DAY
        if t0 <= at:
            continue
        if t0 >= hi:
            break
        day = t0 // DAY
        if day < start:
            continue
        low = peak - .03 * K
        low = min(low, 0.) if x.lock else low
        if funded and bal >= .04 * K - 1e-6 and bal - .01 * K - low >= x.keep * K - 1e-6:       # a payout is asked for before the evening's trade; no trade while it is in work
            v = .9 * .01 * K
            w = N.wd_add(day, arrive) * DAY + 720
            if w < hi:
                ev.append((w, v - 10. - .02 * v))
            if log is not None:
                log.append(("pay", t0, bal / K))
            bal -= .01 * K
            start = N.wd_add(day, proc) + 1
            continue
        clean = eff[i] >= .5
        rk = (x.f if clean else x.mf) if funded else (x.c if clean else x.mc)
        if not rk:
            continue
        q = min(rk * K / S[i], 40 / 3 * K / PX[i])
        cost = q * frac * PX[i]
        net, mae, mfe = q * PTS[i] - cost, q * MAE[i] + cost, q * MFE[i]
        if funded and net > 0 and i in nw:
            net = q * PTS[i] * (1 + nw[i]) - cost
        elif funded and net > 0 and news[i]:
            net = 0.
        need = (x.top if funded else .0505) * K - bal
        if 0 < need and mfe >= need + cost:
            net = need
        if bal - mae <= low or mae >= .01 * (K + bal):
            if log is not None:
                log.append(("lost" if funded else "failed", t1))
            if quit and quit(t1, ev):
                return ev, t1
            ev.append((t1, -x.fee))
            bal, peak, funded, start = 0., 0., False, -1
            continue
        bal += net
        peak = max(peak, bal)
        if not funded and bal >= .05 * K:
            bal, peak, funded, start = 0., 0., True, N.wd_add(day, wait) + 1
            if log is not None:
                log.append(("passed", t1))
    return ev, None


def lo():
    return int(np.datetime64(N._P["LO"], "m").astype("int64"))


def alone(p, x, e="66", z=False, com=0.):
    return prime(p, lo(), x, (), e, z, None, com)[0]


def setup():
    global G, N, T, C
    Y.ready()
    G, N, T, C = Y.G, Y.N, Y.T, Y.C


def job(j):
    k, x, q, z, sd, n, e, com = j
    out = []
    for p in T.paths_y(q, sd, n, A.WEEKS):
        ev = G.first(G.FP, p, e, z, A.never)[0] if x is None else alone(p, x, e, z, com)
        out.append(A.totals(sorted(ev, key=lambda v: v[0]), lo(), BUDGET))
    return j, np.array(out, float)


def pool(J):
    with mp.get_context("fork").Pool(4) as w:
        return dict(w.imap_unordered(job, J, chunksize=2))


S5, S10 = Pol(5e4, 75., 0., 0.), Pol(1e5, 110., 0., 0.)
line = lambda v: f"{v[:, 0].mean():6,.0f} (typical {np.median(v[:, 0]):6,.0f}) | paid {np.mean(v[:, 1] < 365):5.1%} | day {np.median(np.where(v[:, 1] < 365, v[:, 1], 730)):3.0f} | own cash {v[:, 2].mean():4.0f} | below zero {np.mean(v[:, 0] < 0):4.0%} | two years {v[:, 3].mean():6,.0f}"


def gen(size, fee, c, f, z, evals, daily, dd, split=.8, **k):
    """an account for the general simulator: rules + settings (c challenge, f funded, z wait at)"""
    F = G.X.Firm(float(fee), tuple(R.E1(*v) for v in evals), daily, dd, split, (.01, .01), (15., 15.), size=float(size), lo=.002, **k)
    return F, R.Arm(tab=((c,) * 4 + (0.,) * 4,) * len(F.evals), rf=f / .01, rf0=1., cf=.5, cf2=.5, pause=z, ask=True, st=1, lv=(15., 15.))


def after(p, t, ev, o, e, z, com=0.):
    """the next account from minute t on, bought with what the events so far have paid"""
    if isinstance(o, Pol):
        return prime(p, t, o, ev, e, z, None, com)[0]
    F, a = o
    ent = N._P["ent"]
    return R.run_h([(i, sh) for i, sh in p if ent[i] + sh * DAY > t], F, Y.replace(a, com=com, end=int(z)), e, quit=A.never, ev0=ev, at0=t, ever0=A.paid(ev))[0]


def uses(p, O, use, e="66", z=False, com=0.):
    """use C: plan C until the first failure after a payout; use B: plan C until its first failure without one; then every option in O -> money rows (first row = plan C)"""
    base = G.first(G.FP, p, e, z, A.never)[0]
    ev, gone, _ = G.first(G.FP, p, e, z, (lambda t, ev, fail: fail and A.paid(ev)) if use == "C" else lambda t, ev, fail: fail and not A.paid(ev))
    s = lambda v: A.totals(sorted(v, key=lambda y: y[0]), lo(), BUDGET)
    b = s(base)
    return [b] + [s(after(p, gone[0], list(ev), o, e, z, com)) if gone else b for o in O]


def job2(j):
    use, q, z, sd, n, e, com = j
    return j, np.array([uses(p, OPT, use, e, z, com) for p in T.paths_y(q, sd, n, A.WEEKS)], float)


def pool2(J):
    with mp.get_context("fork").Pool(4) as w:
        r = dict(w.imap_unordered(job2, J, chunksize=1))
    return np.concatenate([r[j] for j in J])


def options():
    """name -> option"""
    o, G1 = {}, (.003, .004, .005, .0065, .008, .0095)
    for x in (S5, S10):
        for c in G1:
            for f in G1:
                for top in (9., .05, .07):
                    for m in (False, True):
                        o[f"PRIME ${x.K / 1000:.0f}K {c:.2%} {f:.2%}{f' close at +{top:.0%}' if top < 9 else ''}{' every morning' if m else ''}"] = x._replace(c=c, f=f, top=top, mc=c * m, mf=f * m)
    k = dict(first=14, every=14, refund=False, wait=(2, 1), arrive=(5, 2), minpay=.004)
    for size, fee in ((25e3, 66.66), (5e4, 127.)):
        for c in (.008, .010, .012, .014, .0175, .02):
            for f in (.006, .008, .010, .012, .014):
                for w in (.03, 9.):
                    o[f"Nano 2-step ${size / 1000:.0f}K {c:.2%} {f:.2%}{' wait' if w < 1 else ''}"] = gen(size, fee, c, f, w, ((.08, .03, .10), (.05, .03, .10)), .03, .10, .97, **k)
    for c in (.006, .008, .010, .012, .014):
        for f in (.004, .006, .008, .010):
            for w in (.03, 9.):
                o[f"Nano 1-step $25K {c:.2%} {f:.2%}{' wait' if w < 1 else ''}"] = gen(25e3, 78.66, c, f, w, ((.10, .04, .06),), .04, .06, .97, trail=True, **{**k, "first": 7, "every": 7})
    return o


if __name__ == "__main__":
    setup()
    R = Y.R
    if ARGS[0] == "check":                                                  # one history in words, and that harder rules give worse results
        p = T.paths_y("16-23", 2993, 6, A.WEEKS)
        x = S5._replace(c=.0065, f=.0065)
        for k in range(3):
            L = []
            ev = prime(p[k], lo(), x, log=L)[0]
            print("history", k, [((t - lo()) // DAY, round(v)) for t, v in ev[:14]], "\n   ", [(a, (t - lo()) // DAY, *(f"{b:.2%}" for b in c)) for a, t, *c in L[:16]])
        V = {"base": (x, 0.), "fee $150": (x._replace(fee=150.), 0.), "+3 points a trade": (x, 3.), "locks at the start": (x._replace(lock=True), 0.), "messy mornings too": (x._replace(mc=.0065, mf=.0065), 0.)}
        r = pool([(k, x, "16-23", False, 2993, 400, "66", c) for k, (x, c) in V.items()] + [("plan C", None, "16-23", False, 2993, 400, "66", 0.)])
        for j, v in r.items():
            print(f"{j[0]:20s}", line(v))
    if ARGS[0] == "first":                                                  # use A: PRIME as first account and both tries
        O = {k: v for k, v in options().items() if isinstance(v, Pol)}
        r = pool([(k, x, "16-23", False, 2993, 250, "66", 0.) for k, x in O.items()] + [("plan C", None, "16-23", False, 2993, 250, "66", 0.)])
        r = {j[0]: v for j, v in r.items()}
        print("plan C:", line(r["plan C"]))
        for K in ("$50K", "$100K"):
            for what, key in (("best average", lambda k: r[k][:, 0].mean()), ("most often paid", lambda k: np.mean(r[k][:, 1] < 365))):
                for k in sorted((k for k in O if K in k), key=key, reverse=True)[:3]:
                    print(f"{what:16s} {k:44s}", line(r[k]))
    if ARGS[0] in ("fitC", "fitB"):                                         # uses C and B: the choice on 2016-23
        use = ARGS[0][-1]
        O = options()
        OPT = list(O.values())
        r = pool2([(use, "16-23", False, s, 90, "66", 0.) for s in range(2993, 2997)])
        print(f"use {use}, {len(r)} histories, {len(OPT)} options\nplan C:", line(r[:, 0]))
        names = list(O)
        for g in ("PRIME $50K", "PRIME $100K", "Nano 2-step $25K", "Nano 2-step $50K", "Nano 1-step $25K"):
            I = [i for i, k in enumerate(names) if k.startswith(g)]
            for i in sorted(I, key=lambda i: r[:, 1 + i, 0].mean(), reverse=True)[:3]:
                d = r[:, 1 + i, 0] - r[:, 0, 0]
                print(f"{names[i]:44s} {r[:, 1 + i, 0].mean() / r[:, 0, 0].mean() - 1:+5.0%} (error {d.std() / len(d) ** .5 / r[:, 0, 0].mean():.0%}) typical {np.median(r[:, 1 + i, 0]) / np.median(r[:, 0, 0]) - 1:+5.0%} |", line(r[:, 1 + i]))
