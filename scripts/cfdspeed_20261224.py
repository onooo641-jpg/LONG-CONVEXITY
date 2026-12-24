"""CFDSPEED (docs/PREREG_CFDSPEED_20261224.md): request the payout on any day after day 14, small minimum by crypto/card.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv LEAN_SEED=1 SPEED_POOL=16-23 uv run python -u -m scripts.cfdspeed_20261224   (SPEED=choose; SPEED=plan; SPEED=report)
"""
import datetime as dt
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdmore_20261224 as M

T, S, K, PR, E, W, C, G, A = M.T, M.S, M.K, M.PR, M.E, M.W, M.C, M.G, M.A
PLAN = ("T3", 2000., (2e4, True))
MS = (.01, .02, .03, .05)
VAR = [None] + [(a, b) for a in MS for b in MS]                       # (m1, m2)
SIZES = (10, 25, 50, 100)
STARTS = (350., 500., 1000., 1500., 3000., 5000.)
GROUPS = {"10K first ($350, 500)": (0, 1), "50K first ($1,000-3,000)": (2, 3, 4), "100K first ($5,000)": (5,)}
MEXP = '(fu["m1"] if fu.get("m1") is not None and st["npay"] == 0 else fu.get("min_pay", 0.0))'
FILE = "data/cache/cfdspeed_{}_{}_{}.npy"


BANK = """        if funded and fu.get("bank1") and st["npay"] == 0:
            _l, _close = fu["bank1"]
            if st["bal"] >= _l * size - 1e-6 and st["days"] >= fu.get("min_days", 0):      # a paused day is not a trading day
                continue
            if _close and st["bal"] < _l * size - 1e-6 and mfe[i] >= _l * size - st["bal"] + cost[i]:
                net = net.copy()
                net[i] = _l * size - st["bal"]
        if funded and fu.get("day1") is not None and st["npay"] == 0 and st["qd"] < fu["mode"][1] and st["bal"] >= fu["day1"] * size:
            if mfe[i] >= .0055 * size + cost[i]:
                net = net.copy()
                net[i] = .0055 * size
"""


def engine():
    b0 = C.L.build_sim

    def bs(s=None):
        if s is not None:
            # the profitable-day count of a cycle must survive the daily checks of an open request
            old = "            if fu.get('min_pd'):\n                st['fpd'] = 0\n"
            assert s.count(old) <= 1
            s = s.replace(old, "            if fu.get('min_pd') and (ok or not fu.get('sticky')):\n                st['fpd'] = 0\n")
            # CFDBANK1: rules that hold only until the first payout of a funded account (opt-in)
            z = "        lost = st[\"bal\"] - mae[i] <= f or mae[i] >= P[\"daily\"] * size\n"
            assert s.count(z) == 1
            s = s.replace(z, BANK + z)
            for a, b in (('max(fu.get("min_pay", 0.0) * size, 1e-9)', f"max({MEXP} * size, 1e-9)"),
                         ('                pay(st["rev"])\n', '                pay(now if fu.get("sticky") else st["rev"])\n'),
                         ('            st["rev"] = st["rev"] + np.timedelta64(int(fu["mode"][1]), "D")\n',
                          '            if fu.get("sticky"):\n                if not ok:\n                    break\n                st["rev"] = now + np.timedelta64(int(fu["mode"][1]) + 3, "D")\n'
                          '                continue\n            st["rev"] = st["rev"] + np.timedelta64(int(fu["mode"][1]), "D")\n')):
                assert s.count(a) == 1, (s.count(a), a)
                s = s.replace(a, b)
        return b0(s)
    C.L.build_sim = bs
    K.COAST = K.COAST.replace('fu.get("min_pay", 0.0)', MEXP)
    K.engine()
    C.L.build_sim = b0


def setrule(R, k, z, v):
    if k == "fpips" and z < 100:
        R["funded"]["coast"] = .05 if z == 10 else .03
    if v is not None:
        R["funded"].update(sticky=True, m1=v[0], min_pay=v[1])
    return R


def net(a, u):
    """$ received on a payout or paid as a fee; small payouts cost $15"""
    return a * u - (15. if 0 < a * u < 500 else 0.)


def ajob(j):
    k, z, v, q = j
    R, lev, risk, skip = W.rules(k, z)
    setrule(R, k, z, v)
    if v is not None and k == "ftmo":
        R["funded"].update(m1=None, min_pay=W.rules(k, z)[0]["funded"]["min_pay"])
    tf, te = W.frames(k, R, lev, risk, 1.)
    sk, u, o = G["skip"] if skip else None, z / W.FULL[k], []
    yrs = (np.datetime64(C.HI) - np.datetime64(C.LO)) / np.timedelta64(1, "D") / 365.25
    for p in G["paths"][q]:
        ev = sorted(G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk), events=True)[4], key=lambda e: e[0])
        i = next((i for i, e in enumerate(ev) if e[1] > 0), None)
        d = np.inf if i is None else (ev[i][0] - ev[0][0]) / np.timedelta64(1, "D") if not isinstance(ev[i][0] - ev[0][0], dt.timedelta) else (ev[i][0] - ev[0][0]).days
        o.append((d, np.inf if i is None else -sum(e[1] for e in ev[:i]) * u, 0. if i is None else net(ev[i][1], u), sum(net(e[1], u) for e in ev) / yrs))
    return j, np.array(o, float)


AJ = [("fpips", z, v) for z in SIZES for v in VAR] + [("ftmo", 100, None), ("ftmo", 100, (0, 0))]


class Lives(S.Lives):
    """FundingPips lives under the rule v[size]; None = present"""

    def __init__(self, q, h, x, pick):
        super().__init__(q, h, x)
        self.pick = pick

    def get(self, k, z, d, rk=None):
        v = self.pick.get(z) if k == "fpips" else None
        if v is None:
            return super().get(k, z, d, rk)
        m = (k, z, "speed")
        if m not in self.f:
            R, lev, risk, _ = W.rules(k, z)
            setrule(R, k, z, v)
            tf, te = W.frames(k, R, lev, risk, self.x)
            self.f[m] = R, C.lay(tf, self.p, None), C.lay(te, self.p, None)
        if (m, d) not in self.c:
            R, tf, te = self.f[m]
            u, ev = z / W.FULL[k], G["life"](tf, R, d.isoformat(), C.HI, te=te)
            ev, lost = ev
            day = lambda t: np.datetime64(t, "D").astype(object)
            self.c[(m, d)] = [(day(t), net(a, u) / u) for t, a in ev[1:]], None if lost is None else day(lost)
        return self.c[(m, d)]


def picks():
    """SPEED_PICK='10:.01:.03,25:...' ; SPEED_BANK the same with the bank minimum"""
    f = lambda e: {int(a): (float(b), float(c)) for a, b, c in (x.split(":") for x in os.environ[e].split(","))}
    return [{}, f("SPEED_PICK"), f("SPEED_BANK")]


def pjob(j):
    q, h = j
    lu = PR.Lucid(G["paths"][q][h])
    return j, [run(q, h, p, lu) for p in picks()]


def run(q, h, p, lu):
    lv = Lives(q, h, 1., p)
    return [M.grow(lv, lu, c, PLAN)[:2] for c in STARTS]


def aload(q, seeds):
    return np.concatenate([np.load(FILE.format("a", q, s)) for s in seeds], 1)


def row(a):
    s = lambda v, x: np.sort(v)[int(np.ceil(x * len(v))) - 1]
    return s(a[:, 0], .5), s(a[:, 0], .8), s(a[:, 1], .5), s(a[:, 1], .8), np.median(a[:, 2]), a[:, 3].mean(), (a[:, 3] < 0).mean() * 100


def show(r):
    return "days {:4.0f} / {:4.0f} | paid in {:5,.0f} / {:5,.0f} | first payout {:5,.0f} | {:7,.0f}/yr | losing {:4.1f}%".format(*r)


def choose():
    bank = {10: .05, 25: .02, 50: .01, 100: .01}
    a = {q: aload(q, (1, 2)) for q in ("16-23", "24-26")}
    for z in SIZES:
        ix = [i for i, j in enumerate(AJ) if j[:2] == ("fpips", z)]
        base = row(a["16-23"][ix[0]])
        good = lambda i: (lambda r: r[5] >= base[5] and r[6] <= base[6] + 1e-9 and r[2] <= base[2] + 1e-9 and r[3] <= base[3] + 1e-9)(row(a["16-23"][i]))
        key = lambda i: (row(a["16-23"][i])[0], -row(a["16-23"][i])[5])
        ok = [i for i in ix[1:] if good(i)]
        okb = [i for i in ok if min(AJ[i][2]) >= bank[z]]
        print(f"\n{z}K  chosen {AJ[min(ok, key=key)][2] if ok else None}, with the bank minimum {AJ[min(okb, key=key)][2] if okb else None}")
        for i in ix:
            print(f"  {str(AJ[i][2]):14s} 2016-23 {show(row(a['16-23'][i]))} {'*' if i in ok else ' '} || 2024-26 {show(row(a['24-26'][i]))}")
    for i, j in enumerate(AJ):
        if j[0] == "ftmo":
            print("FTMO 100K", "any day after 14" if j[2] else "present", "| 2016-23", show(row(a["16-23"][i])), "|| 2024-26", show(row(a["24-26"][i])))


def report():
    def fig(q, ss):
        o = []
        for s in ss:
            a = np.load(FILE.format("p", q, s))
            o.append([np.median(a[..., 0], 0), np.median(a[..., 1], 0), np.percentile(a[..., 1], 20, axis=0), (a[..., 1] < -.5 * np.array(STARTS)).mean(0) * 100])
        return np.mean(o, 0)
    for v, name in ((1, "chosen"), (2, "with the bank minimum")):
        for g, ix in GROUPS.items():
            print(f"\n{name}, {g}: year 1 / two years / unlucky / big loss %, present -> new")
            good = True
            for q, ss in (("16-23", (1, 2)), ("16-23", (3, 4)), ("24-26", (1, 2)), ("24-26", (3, 4))):
                f = fig(q, ss)[:, :, list(ix)].mean(2)
                b, n = f[:, 0], f[:, v]
                ok = (n[:3] >= b[:3]).all() and n[3] <= b[3] + 1e-9
                good &= ok
                print(f"  {q} seeds {ss}: {b[0]:,.0f} / {b[1]:,.0f} / {b[2]:,.0f} / {b[3]:.1f} -> {n[0]:,.0f} / {n[1]:,.0f} / {n[2]:,.0f} / {n[3]:.1f} {'ok' if ok else 'LOWER somewhere'}")
            print("  ->", "ADOPT" if good else "FAIL")


def amend():
    """Amendment 1: fresh shuffles 5-7, mean of the three; 1 = A, 2 = B"""
    for v, name in ((1, "A"), (2, "B")):
        for g, ix in GROUPS.items():
            good, out = True, []
            for q in ("16-23", "24-26"):
                f = np.mean([[np.median(a[..., 0], 0), np.median(a[..., 1], 0), np.percentile(a[..., 1], 20, axis=0), a[..., 1].mean(0), (a[..., 1] < -.5 * np.array(STARTS)).mean(0) * 100]
                             for a in (np.load(FILE.format("p", q, s)) for s in (5, 6, 7))], 0)[:, :, list(ix)].mean(2)
                b, n = f[:, 0], f[:, v]
                ok = (n[:4] >= b[:4]).all() and n[4] <= b[4] + 1e-9
                good &= ok
                t = lambda x: "{:,.0f} / {:,.0f} / {:,.0f} / {:,.0f} / {:.1f}%".format(*x)
                out.append(f"  {q}: {t(b)} -> {t(n)} {'ok' if ok else 'LOWER somewhere'}")
            print(f"\n{name}, {g}: typical year 1 / two years / unlucky / average two years / big loss: {'ADOPT' if good else 'FAIL'}", *out, sep="\n")


T5 = {"fxify": [(None, None, .015, None), (None, None, .01, None)],                       # cushion
      "fpips": [(a, b, None, .05) for a in (.01, .02, .03) for b in (.01, .03, .05)],     # (m1, m2, extra, pause); extra = cushion / challenge risk / size cap
      "ftmo": [(a, b, r, c) for a in (.01, .02, .03) for b in (.01, .03) for r in (.0075, .01) for c in (None, .03)],
      "flex": [(a, b, None, c) for a in (.01, .02, .03) for b in (.01, .03) for c in (None, .03)],
      "wsf": [(a, b, x, None) for x in (8, 12) for a in (.01, .02, .03) for b in (.01, .03)] + [("base", None, 12, None)]}
J5 = [(k, v) for k in T5 for v in [None, *T5[k]]]


def fjob(j):
    """CFDSPEED5: one $10K account under a request rule"""
    (k, v), q = j
    R, lev, risk, skip = W.rules(k, 10)
    fu = R["funded"]
    if k == "fpips":
        fu["coast"] = .05
    if v:
        a, b, x, c = v
        if k == "fxify":
            fu.update(buffer=x, mode=(*fu["mode"][:3], x + .005))
        elif a != "base":
            fu.update(sticky=True, m1=a, min_pay=b)
        if c is not None:
            fu["coast"] = c
        if k == "ftmo":
            risk = (x, risk[1])
        if k == "wsf":
            lev = (x, x)
    tf, te = W.frames(k, R, lev, risk, float(os.environ.get("SPEED_X", "1")))
    sk, u, o = G["skip"] if skip else None, 10 / W.FULL[k], []
    yrs = (np.datetime64(C.HI) - np.datetime64(C.LO)) / np.timedelta64(1, "D") / 365.25
    for p in G["paths"][q]:
        ev = sorted(G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk), events=True)[4], key=lambda e: e[0])
        i = next((i for i, e in enumerate(ev) if e[1] > 0), None)
        d = np.inf if i is None else (np.datetime64(ev[i][0]) - np.datetime64(ev[0][0])) / np.timedelta64(1, "D")
        o.append((d, np.inf if i is None else -sum(e[1] for e in ev[:i]) * u, 0. if i is None else net(ev[i][1], u), sum(net(e[1], u) for e in ev) / yrs))
    return j, np.array(o, float)


def five():
    TX = "t" + os.environ.get("SPEED_X", "")
    ld = lambda q, ss: np.concatenate([np.load(FILE.format(TX, q, s)) for s in ss], 1)
    a, conf = ld("16-23", (1, 2)), None
    if os.path.exists(FILE.format(TX, "24-26", 6)):
        conf = [("2024-26 seeds 1-2", ld("24-26", (1, 2))), ("2016-23 fresh", ld("16-23", (5, 6))), ("2024-26 fresh", ld("24-26", (5, 6)))]
    for k in T5:
        ix = [i for i, j in enumerate(J5) if j[0] == k]
        b, ok = row(a[ix[0]]), []
        print(f"\n{k}  present      2016-23 {show(b)}")
        for i in ix[1:]:
            r, v = row(a[i]), J5[i][1]
            good = r[5] >= b[5] and r[6] <= b[6] + 1e-9 and r[2] <= b[2] + 1e-9 and r[3] <= b[3] + 1e-9
            info = k == "wsf" and v[2] == 12
            print(f"  {str(v):28s} {show(r)} {'*' if good else ''}{' (information)' if info else ''}")
            if good and not info:
                ok.append((r[0], -r[5], i))
        if not ok:
            print("  nothing qualifies")
            continue
        i, res = min(ok)[2], True
        print("  CHOSEN", J5[i][1])
        for name, c in conf or []:
            p, n = row(c[ix[0]]), row(c[i])
            good = n[0] <= .9 * p[0] and n[1] <= p[1] and n[2] <= p[2] + 1e-9 and n[3] <= p[3] + 1e-9 and n[5] >= p[5] and n[6] <= p[6] + 1.
            res &= good
            print(f"    {name:18s} {show(p)}\n{'':>20s}-> {show(n)} {'ok' if good else 'NOT ok'}")
            if k == "wsf":
                for t in (("base", None, 12, None), (*J5[i][1][:2], 12, None)):
                    print(f"{'':>20s}12x {t[0]}: {show(row(c[J5.index((k, t))]))}")
        if conf:
            print("  ->", "PASS" if res else "FAIL")


EU = 1.1
FEES = {"fp1": {10: 111, 5: 66}, "fp2pro": {10: 64, 5: 35}, "fp2flex": {10: 64, 5: 35}, "daily": {10: 97 * EU, 5: 49 * EU}, "bright2": {5: 47 * EU},
        "fin1": {10: 110, 5: 70, 2.5: 40}, "fin2": {10: 100, 5: 55, 2.5: 30}, "wsf": {5: 49, 2.5: 23}, "flex": {5: 105}}
JE = ([("fp1", (e, .009, .01, .03, .05)) for e in (.015, .02, .025)]                      # (challenge risk, funded risk, m1, m2, pause)
      + [("fp2pro", (e, f, m, .03, c)) for e in (.005, .0075, .01) for f in (.005, .0075) for m in (.01, .02) for c in (None, .03)]
      + [("fp2flex", (e, .009, .01, .03, c)) for e in (.0075, .01, .015) for c in (None, .03)]
      + [("daily", (e, f, m, m, None)) for e in (.005, .0075, .01) for f in (.005, .0075) for m in (.01, .02, .03)]
      + [("bright2", (.015, .0125, .01, .03, None))]
      + [("fin1", (e, .01, a, b, None)) for e in (.015, .02) for a in (.01, .02) for b in (.01, .03)]
      + [("fin2", (e, .01, a, .03, None)) for e in (.01, .015, .02) for a in (.01, .02)]
      + [("wsf", (.02, .0125, m, max(m, .03), None)) for m in (.02, .04)] + [("flex", (.0075, .0075, .01, .03, None))])


def erules(k):
    import scripts.cfddeep_firms_20261217 as X
    if k in ("fp1", "bright2", "fin1", "wsf", "flex"):
        return W.rules({"fp1": "fpips", "bright2": "bright"}.get(k, k), 10)
    p = lambda e, f: dict(size=1e5, fee=1000., evals=e, funded=f, tlock=True)
    if k == "fp2pro":
        return p([X.ev(.06, .03, .06)] * 2, X.fu(.03, .06, ("every", 7))), (20, 5), None, False
    if k == "fp2flex":
        return p([X.ev(.10, .04, .12, min_days=1), X.ev(.08, .04, .12, min_days=1)], X.fu(.04, .12, ("every", 14))), (20, 5), None, False
    if k == "daily":
        return p([X.ev(.10, .03, .06, trail=True)], X.fu(.03, .06, ("ondemand", 0, 0., .02), trail=True, buffer=.01, after="reset")), (8, 8), None, False
    q = {"min_pd": 2, "pd_pct": .005}
    return p([{**X.ev(.075, .045, .09), **q}, {**X.ev(.05, .045, .09), **q}], {**X.fu(.045, .09, ("every", 7), strike=(.02, 5, .1)), "min_pd": 2}), (10, 10), None, False


def ejob(j):
    (k, (er, rf, m1, m2, co)), q = j
    R, lev, _, skip = erules(k)
    R = {**R, "fee": 1000.}
    fu = R["funded"] = dict(R["funded"])
    if k == "daily":
        fu["mode"] = ("ondemand", 0, 0., .01 + m1)
    else:
        fu.update(sticky=True, m1=m1, min_pay=m2)
        if k in ("fin1", "fin2"):
            fu["first"] = 1
    if co is not None:
        fu["coast"] = co
    tf, te = C.frame(R, lev[1], rf, 1.), C.frame(R, lev[0], er, 1.)
    sk, o = G["skip"] if skip else None, []
    yrs = (np.datetime64(C.HI) - np.datetime64(C.LO)) / np.timedelta64(1, "D") / 365.25
    for p in G["paths"][q]:
        ev = sorted(G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk), events=True)[4], key=lambda e: e[0])
        i = next((i for i, e in enumerate(ev) if e[1] > 0), None)
        d = np.inf if i is None else (np.datetime64(ev[i][0]) - np.datetime64(ev[0][0])) / np.timedelta64(1, "D")
        r = []
        for z in (10, 5, 2.5):
            f = FEES[k].get(z)
            if f is None:
                r.append((np.nan,) * 4)
                continue
            a = [-f if e[1] < 0 else net(e[1], z / 100) for e in ev]
            r.append((d, np.inf if i is None else i * f, 0. if i is None else a[i], sum(a) / yrs))
        o.append(r)
    return j, np.array(o, float)


def less():
    ld = lambda q, ss: np.concatenate([np.load(FILE.format("e", q, s)) for s in ss], 1)
    a = ld("16-23", (1, 2))
    conf = [("2024-26 seeds 1-2", ld("24-26", (1, 2))), ("2016-23 fresh", ld("16-23", (5, 6))), ("2024-26 fresh", ld("24-26", (5, 6)))]
    print("reference: FundingPips 1-Step Flex 10K, new request rule")
    for n, c in [("2016-23 seeds 1-2", a), *conf]:
        print(f"  {n:18s} {show(row(c[0][:, 0]))}")
    for k in FEES:
        ix = [i for i, j in enumerate(JE) if j[0] == k]
        for zi, z in enumerate((10, 5, 2.5)):
            if z not in FEES[k]:
                continue
            r = {i: row(a[i][:, zi]) for i in ix}
            top = max(v[5] for v in r.values())
            i = min((i for i in ix if r[i][5] >= top - .1 * abs(top)), key=lambda i: (r[i][0], r[i][3]))
            if (k, z) == ("fp1", 10) and i == 0:
                continue
            print(f"\n{k} {z}K, chosen {JE[i][1]}\n  2016-23 seeds 1-2  {show(r[i])}")
            res = True
            for n, c in conf:
                v, b = row(c[i][:, zi]), row(c[0][:, 0])
                ok = v[2] < b[2] and v[3] < b[3] and v[0] <= 1.1 * b[0] and v[5] > 0 and v[6] <= 10.
                res &= ok
                print(f"  {n:18s} {show(v)} {'ok' if ok else 'no'}")
            print("  ->", "PASS" if res else "FAIL")


JB = [(k, v) for k in ("fpips", "ftmo", "flex", "wsf") for v in [None] + [(L, c) for c in (True, False) for L in (.0105, .02, .03, .05)]]
JB += [("fxify", v) for v in (None, -1., 0., .01, .02)]


def bjob(j):
    (k, v), q = j
    R, lev, risk, skip = W.rules(k, 10)
    fu = R["funded"]
    if k == "fxify":
        if v is not None:
            fu["day1"] = v
    else:
        fu.update(sticky=True, m1=.01, min_pay=.03)
        if k in ("fpips", "ftmo"):
            fu["coast"] = {"fpips": .05, "ftmo": .03}[k]
        if k == "ftmo":
            risk = (.01, risk[1])
        if v:
            fu["bank1"] = v
    tf, te = W.frames(k, R, lev, risk, float(os.environ.get("SPEED_X", "1")))
    sk, u, o = G["skip"] if skip else None, 10 / W.FULL[k], []
    yrs = (np.datetime64(C.HI) - np.datetime64(C.LO)) / np.timedelta64(1, "D") / 365.25
    for p in G["paths"][q]:
        ev = sorted(G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk), events=True)[4], key=lambda e: e[0])
        i = next((i for i, e in enumerate(ev) if e[1] > 0), None)
        d = np.inf if i is None else (np.datetime64(ev[i][0]) - np.datetime64(ev[0][0])) / np.timedelta64(1, "D")
        last = np.nan if i is None else (np.datetime64(ev[i][0]) - np.datetime64(ev[i - 1][0])) / np.timedelta64(1, "D")
        o.append((d, np.inf if i is None else -sum(e[1] for e in ev[:i]) * u, 0. if i is None else net(ev[i][1], u), sum(net(e[1], u) for e in ev) / yrs, last))
    return j, np.array(o, float)


def bank():
    TX = "b" + os.environ.get("SPEED_X", "")
    ld = lambda q, ss: np.concatenate([np.load(FILE.format(TX, q, s)) for s in ss], 1)
    a = ld("16-23", (1, 2))
    conf = [("2024-26 seeds 1-2", ld("24-26", (1, 2))), ("2016-23 fresh", ld("16-23", (7, 8))), ("2024-26 fresh", ld("24-26", (7, 8)))]
    for k in ("fxify", "fpips", "ftmo", "flex", "wsf"):
        ix = [i for i, j in enumerate(JB) if j[0] == k]
        b, ok = row(a[ix[0]]), []
        print(f"\n{k}  base   2016-23 {show(b)} | last account alone {np.nanmedian(a[ix[0]][:, 4]):.0f} days")
        for i in ix[1:]:
            r = row(a[i])
            good = r[5] >= b[5] and r[6] <= b[6] + 1e-9 and r[2] <= b[2] + 1e-9 and r[3] <= b[3] + 1e-9
            print(f"  {str(JB[i][1]):16s} {show(r)} {'*' if good else ''}")
            if good:
                ok.append((r[0], -r[5], i))
        if not ok:
            print("  nothing qualifies -> FAIL")
            continue
        i, res = min(ok)[2], True
        print("  CHOSEN", JB[i][1])
        for name, c in conf:
            p, n = row(c[ix[0]]), row(c[i])
            good = n[0] <= .9 * p[0] and n[1] <= p[1] and n[2] <= p[2] + 1e-9 and n[3] <= p[3] + 1e-9 and n[5] >= p[5] and n[6] <= p[6] + 1.
            res &= good
            print(f"    {name:18s} {show(p)}\n{'':>20s}-> {show(n)} {'ok' if good else 'NOT ok'}")
        print("  ->", "PASS" if res else "FAIL")


def bank2():
    """CFDBANK1 Amendment 1: two settings, pooled per market"""
    TX = "b" + os.environ.get("SPEED_X", "")
    for k, v in (("ftmo", (.02, True)), ("wsf", (.02, False))):
        res = True
        for q, ss in (("2016-23", (7, 8, 9, 10)), ("2024-26", (1, 2, 7, 8, 9, 10))):
            ss = [x for x in ss if os.path.exists(FILE.format(TX, q[2:], x))]
            a = np.concatenate([np.load(FILE.format(TX, q[2:], x)) for x in ss], 1)
            b, c = a[JB.index((k, None))], a[JB.index((k, v))]
            p, n, d = row(b), row(c), c[:, 3] - b[:, 3]
            good = n[0] <= .9 * p[0] and n[1] <= p[1] and n[2] <= p[2] + 1e-9 and n[3] <= p[3] + 1e-9 and n[5] >= p[5] and n[6] <= p[6] + 1.
            res &= good
            print(f"{k} {v} {q} seeds {ss}\n     {show(p)}\n  -> {show(n)} | $/yr change {d.mean():+.0f} (se {d.std() / len(d) ** .5:.0f}) {'ok' if good else 'NOT ok'}")
        print("  ->", "PASS" if res else "FAIL")


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    PR.zbook()
    seed, q = int(os.environ["LEAN_SEED"]), os.environ["SPEED_POOL"]
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(seed)
    C.lay_paths()
    np.random.default_rng = old
    plan = os.environ.get("SPEED") == "plan"
    n = int(os.environ.get("SPEED_N", "200"))
    if n < 200:
        G["paths"][q] = G["paths"][q][:n]
    with mp.get_context("fork").Pool(4) as p:
        if plan:
            r = np.array([v for _, v in sorted(p.imap_unordered(pjob, [(q, h) for h in range(n)], chunksize=2), key=lambda t: t[0][1])], float)
        elif os.environ.get("SPEED") == "B":
            only = os.environ.get("SPEED_ONLY")
            d = dict(p.imap_unordered(bjob, [(j, q) for j in JB if only in (None, j[0])]))
            have = np.load(FILE.format("b" + os.environ.get("SPEED_X", ""), q, seed)) if only else None
            r = np.array([d[(j, q)] if (j, q) in d else have[i] for i, j in enumerate(JB)])
        elif os.environ.get("SPEED") == "E":
            only = os.environ.get("SPEED_ONLY")                       # re-run one account and splice it into the saved file
            d = dict(p.imap_unordered(ejob, [(j, q) for j in JE if only in (None, j[0])]))
            have = np.load(FILE.format("e", q, seed)) if only else None
            r = np.array([d[(j, q)] if (j, q) in d else have[i] for i, j in enumerate(JE)])
        elif os.environ.get("SPEED") == "T5":
            d = dict(p.imap_unordered(fjob, [(j, q) for j in J5]))
            r = np.array([d[(j, q)] for j in J5])
        else:
            d = dict(p.imap_unordered(ajob, [(*j, q) for j in AJ]))
            r = np.array([d[(*j, q)] for j in AJ])
    if n == 200:
        np.save(FILE.format("p" if plan else "b" + os.environ.get("SPEED_X", "") if os.environ.get("SPEED") == "B" else "e" if os.environ.get("SPEED") == "E" else "t" + os.environ.get("SPEED_X", "") if os.environ.get("SPEED") == "T5" else "a", q, seed), r)
    print("saved", r.shape)


if __name__ == "__main__":
    {"choose": choose, "report": report, "amend": amend, "five": five, "less": less, "bank": bank, "bank2": bank2}.get(os.environ.get("SPEED"), main)()
