"""SAMEFIRM (docs/PREREG_SAMEFIRM_20261229.md): the other $10K programmes of the passing firms, and fees given back that were not counted.
COSTLIM=1 uv run python -u -m scripts.samefirm_20261229 check | s1 K.. | fp | s2 K | s3 K | back"""
import datetime as dt
import itertools
import multiprocessing as mp
import pickle
import sys
from dataclasses import dataclass, fields, replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.freegrow_20261229 as G
import scripts.cfdfair_20261225 as X

T, N, R, sub, DAY = G.T, G.N, G.R, G.sub, G.DAY
S_ = T.S_


@dataclass(frozen=True)
class Firm(R.Firm):
    nref: int = 1                                                           # the fee comes back with this payout
    fed: bool = False                                                       # FTMO Standard: no trade on Fed days once funded
    eod: bool = False                                                       # loss limit below the best end-of-day balance, also in the challenge
    capd: float = 0.                                                        # the bot closes a challenge trade at this profit (best-day rule)
    unit: float = 0.                                                        # smallest position step, $ a point
    off: tuple = ()                                                         # FundingPips resets: price factor by the phase that was lost, not twice in a row
    r30: int = 0                                                            # Finotive: fee back if in profit on day 30; 1 = balance above the start, 2 = profit since funding
    bonus: tuple = ()                                                       # BrightFunded: (growth needed, share of the account added after the payout)


def firm(F, **k):
    f = {x.name: getattr(F, x.name) for x in fields(F)}
    if f["up"]:
        f["up"] = (f["up"][0], firm(f["up"][1]))
    return Firm(**{**f, **k})


s = sub(G.s, 'def run_g(path, F, a, edge="66", G=None, gs=None, log=None, gw=(5, 2)):\n    rule, lk, rx, pz, rs1 = None, 0., 1., None, False',
        'def run_s(path, F, a, edge="66", G=None, gs=None, log=None, gw=(5, 2), rule=None):\n    lk, rx, pz, rs1 = 0., 1., None, False\n    g30, cum, chain, gave, isre = None, 0., 0., False, False')
s = sub(s, "npay == 1 and not F.pback", "npay == F.nref and not F.pback")
s = sub(s, "        nonlocal bal, best, days, pd, struck, npay, peak, ever, kept\n", "        nonlocal bal, best, days, pd, struck, npay, peak, ever, kept, chain, gave\n")
s = sub(s, "        bal = F.buffer * K + kept\n", """        bal = F.buffer * K + kept
        chain += x / K
        if F.bonus and not gave and chain >= F.bonus[0] - 1e-9:
            bal, gave = bal + F.bonus[1] * K, True
        if F.eod:
            peak = bal
""")
s = sub(s, "        if day < start or day < busy:\n", """        if F.r30 and ph == last and g30 is not None and day > g30:
            if (bal if F.r30 == 1 else cum) > 1e-9 and N.wd_add(day, (5, 2)[e]) * DAY + 720 < hi:
                ev.append((N.wd_add(day, (5, 2)[e]) * DAY + 720, Back(F.fee)))
                if log is not None:
                    log.append(("back", t0, g30, bal, cum))
            g30 = None
        if day < start or day < busy:
""")
s = sub(s, "        funded = ph == last\n        if funded and not F.qdays:\n", """        funded = ph == last
        if funded and F.fed and p["fedday"][i]:
            if a.ask and due is not None and t0 >= due and ready():
                pay(t0)
                done = N.wd_add(day, proc)
                start = done + 1 if proc else -1
                due = None if cyc else (done + F.every) * DAY + t0 % DAY
            continue
        if funded and not F.qdays:
""")
s = sub(s, "        cost = q * frac * PX[i]\n", "        if F.unit:\n            q = F.unit if tiny else math.floor(q / F.unit + 1e-9) * F.unit\n        cost = q * frac * PX[i]\n")
s = sub(s, "            if need > 0 and mfe >= need + cost:\n", "            if F.capd:\n                need = min(need, F.capd * K)\n            if need > 0 and mfe >= need + cost:\n")
s = sub(s, "        floor = -dd * K if not F.trail else", "        floor = peak - dd * K if F.eod else -dd * K if not F.trail else")
s = sub(s, "        if F.trail:\n            peak = max(peak, bal)\n", "        if funded:\n            cum += net\n        if F.trail or F.eod:\n            peak = max(peak, bal)\n")
s = sub(s, "                ev.append((t1, -F.fee))\n", "                isre = bool(F.off) and not isre\n                ev.append((t1, -F.fee * (F.off[ph] if isre else 1.)))\n")
s = sub(s, "                start = N.wd_add(day, n) + 1 if n else -1\n                if F.pback", """                start = N.wd_add(day, n) + 1 if n else -1
                cum, chain, gave = 0., 0., False
                g30 = (start - 1 if n else day) + 30 if F.r30 and ph == last else None
                if F.pback""")
PZ0 = s[s.index("        if funded and bal - F.buffer * K - kept >="):s.index("        if lk and funded and not ever and not F.qdays and t0 >= due and ready():")]
PZ1 = """        if funded and bal - F.buffer * K - kept >= (a.g2[2] if ahead else a.pause) * K:
            if not F.qdays and t0 >= due and ready():                       # the bot waits; the payout is asked for on its day, no trade
                pay(t0)
                done = N.wd_add(day, proc)
                start = done + 1 if proc else -1
                due = None if cyc else (done + F.every) * DAY + t0 % DAY
            continue
"""
s = sub(s, PZ0, "        if not eap:\n" + "".join("    " + x + "\n" for x in PZ0.splitlines()) + "        el" + PZ1.lstrip())
s = sub(s, "rule=None):\n", "rule=None, eap=True, later=None, lv0=()):\n")
s = sub(s, "(a.lv or F.lev)[funded] * K / PX[i])", "(lv0 if lv0 and not ever else a.lv or F.lev)[funded] * K / PX[i])")
s = sub(s, "                isre = bool(F.off) and not isre\n", """                if later is not None and ever and F is not later:             # the next account is another programme of the firm
                    F = later
                    last, cyc, risk = len(F.evals), F.cyc if a.cyc < 0 else a.cyc > 0, (F.risk[0] * a.er, F.risk[1] * a.rf, F.risk[1] * a.rf0 * a.rf)
                    wait, pwait, proc, arrive = ((v[e] if k in on else 0) for k, v in (("wait", F.wait), ("wait", F.pwait), ("proc", F.proc), ("arrive", F.arrive)))
                    first, daybal = F.every if F.first < 0 else F.first, F.daybal and "daybal" in on
                    frac = p["FRAC"] + (a.com + F.com) / 29919.25
                isre = bool(F.off) and not isre
""")
exec(s, R.__dict__)

RISK = {"Finotive": .0165, "Blueberry": .0125}
RES = (.88, .90, .93)
OLD_PAUSE, NOW = {}, {}                                                                    # present accounts
CAND = {}                                                                   # name -> (present account, firm, size limits to try)


def setup():
    G.setup()
    p = N._P
    fed = {d for d in N._fomc()}
    fed |= {d + dt.timedelta(21) for d in fed if d.year < 2021}             # before 2021 the list has decisions only: minutes three weeks later
    p["fedday"] = np.array([d in fed for d in p["real"].day])
    NOW.update({n: (firm(F), a) for n, (F, a, _) in T.ACC.items() if n != T.C.FP})
    for n in ("Finotive 1-Phase 10K", "WSFunded Ultra 10K", "Audacity Ability One 10K"):         # amendment 1: no pause, see the pre-registration
        F, b = NOW[n]
        OLD_PAUSE[n] = NOW[n]
        NOW[n] = F, replace(b, pause=9., g2=(*b.g2[:2], 9.) if b.g2 else ())
    for n in ("AIFO 2-Step 10K", "BrightFunded 10K", "Audacity Ability One 10K"):               # amendment 2: a later account starts with the after-first-payout file, as the pages say
        F, b = NOW[n]
        OLD_PAUSE.setdefault(n, NOW[n])
        NOW[n] = F, replace(b, cf2=.5)
    F, b = NOW["Audacity Ability One 10K"]
    NOW["Audacity Ability One 10K"] = replace(F, com=1. * 29919.25 / 27800), b   # $10 a lot at contract size 10 = 1 point at today's index, as in the tables (CFDSPECS)
    E1, now = R.E1, {n: F for n, (F, _) in NOW.items()}
    two = lambda t1, t2, d, m, days=0, pd=0: (E1(t1, d, m, days, pd), E1(t2, d, m, days, pd))
    ft, cm, au, ai, ws, fi, bb, fx = (now[k + " 10K"] for k in ("FTMO Swing", "CMC Direct", "Audacity Ability One", "AIFO 2-Step", "WSFunded Ultra", "Finotive 1-Phase", "Blueberry Prime", "FXIFY Pay Later 200K"))
    fxd = dict(act=0., trail=False, qdays=0, buffer=0., thr=0., split=.8, refund=True, news="", daily=.03, dd=.06)
    CAND.update({
        "FTMO Standard": ("FTMO Swing 10K", replace(ft, fed=True), (10., 20.)),
        "FTMO 1-Step": ("FTMO Swing 10K", replace(ft, fee=87., evals=(E1(.10, .03, .10),), daily=.03, split=.9, refund=False, eod=True, capd=.05, cons=.5, fed=True), (10., 20.)),
        "CMC Classic": ("CMC Direct 10K", replace(cm, fee=99., evals=two(.08, .05, .05, .10, 3), daily=.05, dd=.10, pwait=(2, 1)), (13.3, 20.)),
        "Audacity 2-Step": ("Audacity Ability One 10K", replace(au, evals=(E1(.10, .075, .15, 4), E1(.05, .05, .10, 4)), daily=.05, dd=.10, cons=0., refund=True, minpay=.011, pwait=(2, 1)), (13.3, 20.)),
        "AIFO 1-Step": ("AIFO 2-Step 10K", replace(ai, fee=89., evals=(E1(.10, .03, .06, 2),), daily=.03, dd=.06, up=()), (6.7,)),
        "WSFunded 8+5": ("WSFunded Ultra 10K", replace(ws, fee=87., evals=two(.08, .05, .05, .08, 4), dd=.08), (8., 13.3)),
        "WSFunded 1-Step": ("WSFunded Ultra 10K", replace(ws, fee=95., evals=(E1(.10, .04, .06, 4),), daily=.04, dd=.06, first=30), (6.7,)),
        "WSFunded 6+6": ("WSFunded Ultra 10K", replace(ws, fee=109., evals=two(.06, .06, 1., .06, 4), daily=1., dd=.06), (8., 13.3)),
        "Finotive 2-Step": ("Finotive 1-Phase 10K", replace(fi, fee=100., evals=two(.075, .05, .045, .09, 0, 2), daily=.045, dd=.09), (12., 20.)),
        "Blueberry 1-Step": ("Blueberry Prime 10K", replace(bb, fee=75., evals=(E1(.10, .04, .06),), daily=.04, dd=.06, reset=150., skip=True), (8.,)),
        "FXIFY 1-Phase Static": ("FXIFY Pay Later 200K 10K", replace(fx, fee=109., evals=(E1(.10, .03, .06, 5),), every=10, first=10, pdays=3, **fxd), (6.7,)),
        "FXIFY 1-Phase": ("FXIFY Pay Later 200K 10K", replace(fx, fee=89., evals=(E1(.10, .03, .06, 5),), every=30, first=0, **{**fxd, "trail": True}), (6.7,)),
        "FXIFY 2-Step Trailing": ("FXIFY Pay Later 200K 10K", replace(fx, fee=89., evals=two(.10, .05, .04, .10, 5), every=30, first=0, **{**fxd, "trail": True, "daily": .04, "dd": .10}), (6.7,)),
    })


FPB = dict(size=1e4, wait=(4, 2), pwait=(2, 1), proc=(3, 1), arrive=(5, 2), news="5", minpay=.01, daybal=True, unit=N.UNIT)
FPL = (15.8, 15.0)
FPP = {
    "1-Step Flex": Firm(77., (R.E1(.12, .02, .12),), .02, .12, .8, (.01, .01), FPL, 14, off=(.88, .93), **FPB),
    "Standard 3%": Firm(59., (R.E1(.08, .03, .10), R.E1(.05, .03, .10)), .03, .10, .8, (.01, .01), FPL, 14, refund=True, nref=4, off=RES, **FPB),
    "Standard 5%": Firm(72., (R.E1(.08, .05, .10, 3), R.E1(.05, .05, .10, 3)), .05, .10, .8, (.01, .01), FPL, 14, refund=True, nref=4, off=RES, **FPB),
}
DIM = dict(c=(.010, .014, .018, .024), m=(0., .5, 1.), p2=(.7, 1.), f0=(.007, .010, .014, .018), f1=(.010, .014, .018, .024), cl=(0, 1, 2), z=(.03, .05, 9.), rq=(0., .02))


def arm(F, x, top=1.):
    """settings -> Arm; cl: clean mornings when funded: 0 never, 1 after the first payout, 2 always"""
    k = len(F.evals)
    tab = tuple((x["c"] * (x["p2"] if j else 1.),) * 4 + (x["c"] * (x["p2"] if j else 1.) * x["m"],) * 4 for j in range(k))
    f0, f1 = min(x["f0"], top), min(x["f1"], top)
    return R.Arm(tab=tab, rf=f1 / F.risk[1], rf0=f0 / f1, cf=.5 if x["cl"] == 2 else 0., cf2=.5 if x["cl"] else 0., pause=x["z"], m=x["rq"], ask=True, st=1, nwait=F.news in ("5", "2"), lv=(x["lv"], x["lv"]) if "lv" in x else (), g2=x.get("g2", ()))


def dims(F, lv):
    return {**DIM, "lv": lv, **(dict(z=(9.,)) if F.days or F.pdays or F.cons or F.qdays else {})}


def draws(n, F, lv):
    g, d = np.random.default_rng(1), dims(F, lv)
    return [{k: v[g.integers(len(v))] for k, v in d.items()} for _ in range(n)]


def near(x, F, lv):
    d = dims(F, lv)
    return [{**x, k: v} for k in d for v in d[k] if v != x[k]]


key = lambda x: tuple(sorted(x.items()))


def job(j):
    """one setting on one set of histories: own statistics as in the tables"""
    k, F, a, e, q, sd, z, h = j
    out = [N.stats(R.run_s(p, F, replace(a, end=1) if z else a, e)) for p in N.paths(q, sd, h)]
    return k, np.array(out)


def many(J, f=job):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(f, J, chunksize=1))


show = lambda o: (f"{o[:, 0].mean():6,.0f} a year | first year {o[:, 4].mean():6,.0f} | first money day {N.med(o[:, 2]):3.0f} | own cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):5.0f} | first payout {np.nanmedian(o[:, 6]):4.0f} | "
                  f"fees {o[:, 5].mean():5,.0f}")
txt = lambda x: " ".join(f"{k}={v:g}" if not isinstance(v, tuple) else f"{k}={v}" for k, v in x.items())


def fpjob(j):
    """FundingPips with the $154 limit: (paid, first money day, first-365-day money, first payout, long-run statistics without the limit)"""
    k, n, x, q, sd, z, h = j
    out = []
    for p in N.paths(q, sd, h):
        if n is None:
            e = T.one(T.C.FP, None, None, 0, p, "66", z)
        else:
            F = FPP[n]
            a = arm(F, {**x, "m": 1.})
            clean = {i: [r if j < 4 else 0. for j, r in enumerate(t)] for i, t in enumerate(a.tab)}
            f0, L = min(x["f0"], .0165), len(F.evals)
            rule = (lambda ph, b, cl, ev: clean[ph][0 if cl else 4] if ph < L else (f0 if cl else 0.)) if x["m"] == 0 else None
            e = R.run_s(p, F, replace(a, end=1) if z else a, "66", rule=rule)
        v, d, g = T.money(e, 154.5)
        out.append((len(g) > 0, d[g[0]] if len(g) else np.nan, v[d <= 365].sum(), v[g[0]] if len(g) else np.nan, -min(0., np.cumsum(v)[:g[0] + 1].min()) if len(g) else -np.cumsum(v).min(), *N.stats(e)[:6]))
    return k, np.array(out, float)


fps = lambda o: (f"payout {o[:, 0].mean():5.1%} | day {np.nanmedian(o[:, 1]):3.0f} | first year {o[:, 2].mean():6,.0f} | first payout {np.nanmedian(o[:, 3]):4.0f} | own cash average {o[:, 4].mean():4.0f} | "
                 f"no limit: {o[:, 5].mean():6,.0f} a year, own cash {N.med(o[:, 8]):4.0f} / {N.med(o[:, 8], .95):4.0f}")

PRE = dict(c0=(.010, .014, .018, .024), m0=(0., .5, 1.), q0=(.7, 1.), f0=(.007, .010, .014, .018), k0=(0, 1))
AFT = dict(c1=(.014, .018, .024), m1=(.5, 1.), f1=(.010, .014, .018, .024), g=((), (4, 1.25), (4, 1.5), (8, 1.5)))
grid = lambda d: [x for v in itertools.product(*d.values()) for x in [dict(zip(d, v))] if x.get("f1", 0.) * (x["g"][1] if x.get("g") else 1.) <= .0241]      # amendment 4: no trade above 2.4%


def two_part(F, x, lv, top=1.):
    """(Arm, rule until the first payout ever): c0 m0 q0 = challenge risk, share on messy mornings, share in phase 2; f0 = funded risk, k0 = 1: clean mornings only; then c1 m1 f1 g"""
    k, r1 = len(F.evals), lambda v: min(v, top)
    tab = ((x["c1"],) * 4 + (x["c1"] * x["m1"],) * 4,) * k
    a = R.Arm(tab=tab, rf=r1(x["f1"]) / F.risk[1], rf0=1., cf=0., cf2=.5, pause=9., m=0., ask=True, st=1, nwait=F.news in ("5", "2"), lv=(lv, lv), g2=(*x["g"], 9.) if x["g"] else ())
    ch = [x["c0"] * (x["q0"] if j else 1.) for j in range(k)]
    return a, (lambda ph, b, clean, ev: r1(x["f0"]) * (clean or not x["k0"]) if ph == k else ch[ph] * (1. if clean else x["m0"]))


def today(n):
    """today's account as the first part: (rule until the first payout ever, size limits)"""
    F, b = NOW[n]
    last, r0 = len(F.evals), F.risk[1] * b.rf0 * b.rf
    er = [F.risk[0] * b.er * (b.ph2 if j else 1.) for j in range(last)]

    def rule(ph, bal, clean, ev):
        if ph == last:
            return r0 if clean or not b.cf else 0.
        return b.tab[ph][N.band(bal, F.evals[ph][0], F.evals[ph][2]) + (0 if clean else 4)] if b.tab else er[ph]
    return rule, b.lv or F.lev


HYB = {"H1 FTMO": ("FTMO Swing 10K", "FTMO Standard"), "H2 CMC": ("CMC Direct 10K", "CMC Classic"), "H3 WSFunded": ("WSFunded Ultra 10K", "WSFunded 8+5"), "H4 FXIFY": ("FXIFY Pay Later 200K 10K", "FXIFY 1-Phase Static"),
       "H5 Finotive": ("Finotive 1-Phase 10K", None)}


def hybrid(h, x):
    """(firm bought first, Arm after the first payout, keywords for run_s); x = "same": the second part is today's too (the check)"""
    old, new = HYB[h]
    P, b = NOW[old]
    rule, lv0 = today(old)
    F = P if new is None else CAND[new][1]
    if x == "same":
        return P, replace(b, ask=True), dict(rule=rule, lv0=lv0)
    lv, top = 20. if new is None else max(CAND[new][2]), next((v for k, v in RISK.items() if old.startswith(k)), 1.)
    one = replace(two_part(F, {**x, "c0": 0., "m0": 0., "q0": 1., "f0": 0., "k0": 1}, lv, top)[0], m=b.m)
    return (F if h == "H1 FTMO" else P), one, dict(rule=rule, lv0=lv0, later=None if h in ("H1 FTMO", "H5 Finotive") else F)


def job3(j):
    k, h, x, e, q, sd, z, n = j
    P, a = NOW[HYB[h][0]]
    P, a, kw = (P, a, {}) if x is None else (P, replace(a, ask=True), {}) if x == "ref" else hybrid(h, x)
    return k, np.array([N.stats(R.run_s(p, P, replace(a, end=1) if z else a, e, **kw)) for p in N.paths(q, sd, n)])


def job2(j):
    k, F, x, lv, top, e, q, sd, z, h = j
    if x is None:                                                           # today's account
        P, a, rule = *NOW[F], None
    else:
        P, (a, rule) = F, two_part(F, x, lv, top)
    return k, np.array([N.stats(R.run_s(p, P, replace(a, end=1) if z else a, e, rule=rule)) for p in N.paths(q, sd, h)])


if __name__ == "__main__":
    setup()
    if ARGS[0] == "check":
        def cj(j):
            n, q, sd, z = j
            F, a = OLD_PAUSE.get(n, NOW[n])
            b, bad = replace(a, end=1) if z else a, 0
            for p in N.paths(q, sd, 25):
                bad += not G.same(T.C.World(p, T.ACC[n][0], b, "66", None).run(), R.run_s(p, F, b, eap=False))
            return j, bad
        r = many([(n, q, sd, z) for n in NOW for q in N.POOLS for sd, z in ((2231, False), (2232, True))], cj)
        for n in NOW:
            print(f"{n:26s} histories that differ from the tables' simulator: {sum(v for k, v in r.items() if k[0] == n)} of {25 * sum(k[0] == n for k in r)}")
        def fj(j):
            q, sd = j
            F, x, y = FPP["1-Step Flex"], [], []
            a = R.Arm(tab=((.017,) * 8,), rf=1.1, rf0=1., cf=.5, ask=True, st=1, nwait=True, pause=.03, m=.01)
            b = replace(T.V[T.C.FP][1], er=.017, rf00=.011, rf0=.011, rf1=.011, v3=False, now=False)
            for p in N.paths(q, sd):
                x.append(N.stats(R.run_s(p, F, a)))
                y.append(N.stats(T.C.World(p, None, b, "66", None).run()))
            return j, (np.array(x), np.array(y))
        for k, (x, y) in sorted(many([(q, sd) for q in N.POOLS for sd in (2233, 2234)], fj).items()):
            print(f"FundingPips 1-Step Flex {k[0]}: general {show(x)}\n{'':30s} own     {show(y)} | profit {x[:, 0].mean() / y[:, 0].mean() - 1:+.1%}")
    if ARGS[0] == "s1":
        for n in [list(CAND)[int(k)] for k in ARGS[1:]]:
            old, F, lv = CAND[n]
            top = next((v for k, v in RISK.items() if n.startswith(k)), 1.)
            P, pa = NOW[old]
            d = {key(x): x for x in draws(48, F, lv)}
            r = many([("now", P, pa, "66", "16-23", 2201, False, 200)] + [(k, F, arm(F, x, top), "66", "16-23", 2201, False, 200) for k, x in d.items()])
            o = r.pop("now")
            best = sorted(d, key=lambda k: -r[k][:, 0].mean())
            print(f"## {n} (now: {old})\n   now {show(o)}")
            for k in best[:3]:
                print(f"       {show(r[k])} | {r[k][:, 0].mean() / o[:, 0].mean() - 1:+.1%} | {txt(d[k])}")
            m = {key(x): x for k in best[:2] for x in [d[k]] + near(d[k], F, lv)}
            r = many([(("now", sd), P, pa, "66", "16-23", sd, False, 200) for sd in (2202, 2203)] + [((k, sd), F, arm(F, x, top), "66", "16-23", sd, False, 200) for k, x in m.items() for sd in (2202, 2203)])
            al = lambda k: np.concatenate([r[k, sd] for sd in (2202, 2203)])
            o, w = al("now"), {k: al(k) for k in m}
            best = sorted(m, key=lambda k: -w[k][:, 0].mean())
            print(f"   now {show(o)}")
            for k in best[:4]:
                print(f"       {show(w[k])} | {w[k][:, 0].mean() / o[:, 0].mean() - 1:+.1%} {X.worse(o, w[k]) or 'not worse'} | {txt(m[k])}")
            nw = [k for k in best if not X.worse(o, w[k])]
            if nw:
                k = nw[0]
                print(f"   best not worse:\n       {show(w[k])} | {w[k][:, 0].mean() / o[:, 0].mean() - 1:+.1%} | {txt(m[k])}")
            g = w[best[0]][:, 0].mean() / o[:, 0].mean() - 1
            pickle.dump([m[k] for k in best[:3]] + [m[k] for k in nw[:3]], open(f"{S_}/sf_{n.replace(' ', '_')}.pkl", "wb"))
            print(f"STAGE1|{n}|{'KILLED' if g < -.10 else 'goes on'}|{g:+.1%}", flush=True)
    if ARGS[0] == "fp":
        for n in ("Standard 3%", "Standard 5%"):
            d = {key(x): x for x in draws(48, FPP[n], (15.84,))}
            d = {k: {**x, "f0": min(x["f0"], .0165), "f1": min(x["f1"], .024)} for k, x in d.items()}
            r = many([("now", None, None, "16-23", 2201, False, 200)] + [(k, n, x, "16-23", 2201, False, 200) for k, x in d.items()], fpjob)
            print(f"## FundingPips 2 Step {n}\n   plan C {fps(r['now'])}")
            for w, f in (("most first-year money", lambda k: -r[k][:, 2].mean()), ("best chance", lambda k: -r[k][:, 0].mean()), ("most a year without the limit", lambda k: -r[k][:, 5].mean())):
                for k in sorted(d, key=f)[:2]:
                    print(f"   {w}: {fps(r[k])} | {txt(d[k])}")
            m = {key(x): x for w in (2, 0) for k in sorted(d, key=lambda k: -r[k][:, w].mean())[:1] for x in [d[k]] + near(d[k], FPP[n], (15.84,)) if x["f0"] <= .0165}
            r = many([(("now", sd), None, None, "16-23", sd, False, 200) for sd in (2202, 2203)] + [((k, sd), n, x, "16-23", sd, False, 200) for k, x in m.items() for sd in (2202, 2203)], fpjob)
            al = lambda k: np.concatenate([r[k, sd] for sd in (2202, 2203)])
            o, w = al("now"), {k: al(k) for k in m}
            print(f"   plan C {fps(o)}")
            for c, nm in ((2, "most first-year money"), (0, "best chance")):
                for k in sorted(m, key=lambda k: -w[k][:, c].mean())[:2]:
                    print(f"   {nm}: {fps(w[k])} | {txt(m[k])}")
            dead = max(x[:, 0].mean() for x in w.values()) < o[:, 0].mean() and max(x[:, 2].mean() for x in w.values()) < o[:, 2].mean()
            print(f"STAGE1|FundingPips {n}|{'KILLED' if dead else 'goes on'}", flush=True)

    if ARGS[0] == "s2":
        for n in [list(CAND)[int(k)] for k in ARGS[1:]]:
            old, F, lvs = CAND[n]
            lv, top = max(lvs), next((v for k, v in RISK.items() if n.startswith(k)), 1.)
            base = dict(c1=.024, m1=1., f1=.018, g=())
            print(f"## {n} (now: {old})", flush=True)

            def test(xs, seeds, h=200):
                r = many([(("now", sd), old, None, 0, 0, "66", "16-23", sd, False, h) for sd in seeds] + [((key(x), sd), F, x, lv, top, "66", "16-23", sd, False, h) for x in xs for sd in seeds], job2)
                al = lambda k: np.concatenate([r[k, sd] for sd in seeds])
                return al("now"), [(x, al(key(x))) for x in xs]

            def line(o, x, w):
                return f"   {show(w)} | {w[:, 0].mean() / o[:, 0].mean() - 1:+.1%} {X.worse(o, w) or 'not worse'} | {txt(x)}"

            pre = [x for x in grid(PRE) if len(F.evals) > 1 or x["q0"] == 1.]
            o, w = test([{**x, **base} for x in pre], (2211,))
            cash = lambda o, w: max(N.med(w[:, 3]) / N.med(o[:, 3]) / 1.02, N.med(w[:, 3], .95) / N.med(o[:, 3], .95) / 1.03, w[:, 3].mean() / o[:, 3].mean() / 1.01)
            days = lambda o, w: max((N.med(w[:, 2]) - 1) / N.med(o[:, 2]), N.med(w[:, 2], .9) / N.med(o[:, 2], .9) / 1.03 if np.isfinite(N.med(o[:, 2], .9)) else 0.)
            bad = lambda o, w: max(1., cash(o, w)) * max(1., days(o, w))
            w.sort(key=lambda v: (round(bad(o, v[1]), 2), -v[1][:, 4].mean()))
            print(f" now {show(o)}")
            for x, v in w[:4]:
                print(line(o, x, v))
            o, w = test([x for x, _ in w[:12]], (2212, 2213))
            w.sort(key=lambda v: (round(bad(o, v[1]), 2), -v[1][:, 4].mean()))
            print(f" until the first payout, two more seeds\n now {show(o)}")
            for x, v in w[:4]:
                print(line(o, x, v))
            front = [{k: x[k] for k in PRE} for x, _ in w[:3]]
            o, w = test([{**front[0], **y} for y in grid(AFT)], (2214,))
            w.sort(key=lambda v: (round(bad(o, v[1]), 2), -v[1][:, 0].mean()))
            aft = [{k: x[k] for k in AFT} for x, _ in sorted(w, key=lambda v: -v[1][:, 0].mean())[:3] + w[:3]]
            xs = {key({**f, **y}): {**f, **y} for f in front for y in aft}
            o, w = test(list(xs.values()), (2211, 2212, 2213, 2214))
            w.sort(key=lambda v: -v[1][:, 0].mean())
            ok = [v for v in w if not X.worse(o, v[1])]
            print(f" all together, four seeds\n now {show(o)}")
            for x, v in w[:4]:
                print(line(o, x, v))
            for x, v in ok[:3]:
                print("  not worse:" + line(o, x, v))
            pick = ok[0][0] if ok else min(w, key=lambda v: bad(o, v[1]))[0]
            pickle.dump((pick, [x for x, _ in ok[:3]], [x for x, _ in w[:4]]), open(f"{S_}/sf2_{n.replace(' ', '_')}.pkl", "wb"))
            print(f"STAGE2|{n}|{'choice' if ok else 'nothing without a disadvantage; nearest'}|{txt(pick)}", flush=True)

    if ARGS[0] == "s3":                                                     # s3 K [edges]: the choice on fresh histories
        for n in [list(CAND)[int(ARGS[1])]]:
            old, F, lvs = CAND[n]
            lv, top = max(lvs), next((v for k, v in RISK.items() if n.startswith(k)), 1.)
            pick = pickle.load(open(f"{S_}/sf2_{n.replace(' ', '_')}.pkl", "rb"))[0]
            edges = ("66",) if len(ARGS) < 3 else ("full", "bad")
            seeds = range(2221, 2227)
            J = [((w, e, q, z, sd), old if w == "now" else F, None if w == "now" else pick, lv, top, e, q, sd, z, 200) for w in ("now", "new") for e in edges for q in N.POOLS for z in (False, True) for sd in seeds]
            r = many(J, job2)
            al = lambda *k: np.concatenate([r[(*k, sd)] for sd in seeds])
            print(f"## {n} (now: {old}) | {txt(pick)}")
            G_, B_ = [], []
            for e in edges:
                for q in N.POOLS:
                    for z in (False, True):
                        o, w = al("now", e, q, z), al("new", e, q, z)
                        b = X.worse(o, w)
                        G_.append((w[:, 0].mean() / o[:, 0].mean() - 1, N.med(w[:, 3]) / N.med(o[:, 3]) - 1, N.med(o[:, 2]) - N.med(w[:, 2])))
                        B_ += b
                        c = f"{e:4s} {q} {'quick' if z else 'slow '}"
                        print(f"{c} now {show(o)}\n{c} new {show(w)} | profit {G_[-1][0]:+.1%}, own cash {G_[-1][1]:+.1%}, {G_[-1][2]:.0f} days sooner | {b or 'nothing worse'}")
            g = np.array(G_)
            if edges == ("66",):
                ok = not B_ and g[:, 0].min() >= 0 and (g[:, 0].mean() >= .05 or g[:, 1].mean() <= -.10 or g[:, 2].mean() >= 5)
                print(f"STAGE3|{n}|{'PASS' if ok else 'FAIL'}|profit {g[:, 0].mean():+.1%} (lowest {g[:, 0].min():+.1%}), own cash {g[:, 1].mean():+.1%}, {g[:, 2].mean():.0f} days sooner|worse in: {sorted(set(B_)) or 'nothing'}", flush=True)
            else:
                print(f"EDGES|{n}|{'ok' if g[:, 0].min() >= -.01 else 'NOT ok'}|lowest {g[:, 0].min():+.1%}", flush=True)

    if ARGS[0] in ("h2", "h3"):                                             # amendment 3: today's account until the first payout
        for h in [list(HYB)[int(ARGS[1])]]:
            old = HYB[h][0]
            line = lambda o, x, w: f"   {show(w)} | {w[:, 0].mean() / o[:, 0].mean() - 1:+.1%} {X.worse(o, w) or 'not worse'} | {txt(x)}"
            print(f"## {h} (now: {old}; afterwards {HYB[h][1] or 'the same at up to 20x'})", flush=True)
            if ARGS[0] == "h2":
                r = many([(w, h, w, "66", "16-23", 2210, z, 50) for w in ("ref", "same") for z in (False,)], job3)
                print(f"check: second part = today's settings: {np.sum(~np.isclose(r['ref'], r['same'], equal_nan=True).all(1))} of 50 histories differ")

                def test(xs, seeds, n=200):
                    r = many([((None, sd), h, None, "66", "16-23", sd, False, n) for sd in seeds] + [((key(x), sd), h, x, "66", "16-23", sd, False, n) for x in xs for sd in seeds], job3)
                    al = lambda k: np.concatenate([r[k, sd] for sd in seeds])
                    return al(None), [(x, al(key(x))) for x in xs]
                o, w = test(grid(AFT), (2214,))
                ok = [v for v in sorted(w, key=lambda v: -v[1][:, 0].mean()) if not X.worse(o, v[1])]
                w.sort(key=lambda v: -v[1][:, 0].mean())
                xs = {key(x): x for x, _ in (ok[:4] + w[:6])}
                o, w = test(list(xs.values())[:6], (2211, 2212, 2213, 2214))
                w.sort(key=lambda v: -v[1][:, 0].mean())
                print(f" four seeds\n now {show(o)}")
                for x, v in w:
                    print(line(o, x, v))
                ok = [v for v in w if not X.worse(o, v[1])]
                pick = (ok or w)[0][0]
                pickle.dump(pick, open(f"{S_}/sfh_{h.split()[0]}.pkl", "wb"))
                print(f"STAGE2|{h}|{'choice' if ok else 'nothing without a disadvantage; most profit'}|{txt(pick)}", flush=True)
            else:
                pick, edges, seeds = pickle.load(open(f"{S_}/sfh_{h.split()[0]}.pkl", "rb")), ("66",) if len(ARGS) < 3 else ("full", "bad"), range(2221, 2227)
                r = many([((w, e, q, z, sd), h, pick if w else None, e, q, sd, z, 200) for w in (0, 1) for e in edges for q in N.POOLS for z in (False, True) for sd in seeds], job3)
                al = lambda *k: np.concatenate([r[(*k, sd)] for sd in seeds])
                G_, B_ = [], []
                for e in edges:
                    for q in N.POOLS:
                        for z in (False, True):
                            o, w = al(0, e, q, z), al(1, e, q, z)
                            b = X.worse(o, w)
                            G_.append((w[:, 0].mean() / o[:, 0].mean() - 1, w[:, 4].mean() / o[:, 4].mean() - 1))
                            B_ += b
                            c = f"{e:4s} {q} {'quick' if z else 'slow '}"
                            print(f"{c} now {show(o)}\n{c} new {show(w)} | profit {G_[-1][0]:+.1%}, first year {G_[-1][1]:+.1%} | {b or 'nothing worse'}")
                g = np.array(G_)
                if edges == ("66",):
                    print(f"STAGE3|{h}|{'PASS' if not B_ and g[:, 0].min() >= 0 and g[:, 0].mean() >= .05 else 'FAIL'}|profit {g[:, 0].mean():+.1%} (lowest {g[:, 0].min():+.1%}), first year {g[:, 1].mean():+.1%}|worse in: {sorted(set(B_)) or 'nothing'}|{txt(pick)}", flush=True)
                else:
                    print(f"EDGES|{h}|{'ok' if g[:, 0].min() >= -.01 else 'NOT ok'}|lowest {g[:, 0].min():+.1%}", flush=True)
