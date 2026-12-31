"""TWOTRIES (docs/PREREG_TWOTRIES_20261229.md): COSTLIM=1 uv run python -u -m scripts.twotries_20261229 cont | limit K.. | fit K.. | s1 | s2 | after"""
import inspect
import multiprocessing as mp
import os
import pickle
import sys
from dataclasses import replace

ARGS = sys.argv[1:]
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np

import scripts.fpchance_year_20261228 as Y                                  # plan C in the FundingPips simulator (adds World.cc / World.first)

C = Y.C
N, R, sub = C.N, C.R, C.sub
# FundingPips: `W.ea` = challenge risk of accounts bought after the first payout; `W.rule(try, funded, balance, clean)` = risk until the first payout ever (None = plan)
x = sub(Y.x, "            er = a.er3 if three else a.er\n", "            er = a.er3 if three else W.ea if W.ea and W.paid < np.inf else a.er\n")
x = sub(x, "        if (a.cf if funded else W.cc(a, t0)) and p[", "        ork = W.rule(sum(v < 0 for _, v in W.ev) - 1, funded, bal / K, p[\"eff\"][i] >= .5) if W.rule and W.paid == np.inf else None\n        if (not ork if ork is not None else (a.cf if funded else W.cc(a, t0)) and p[")
x = sub(x, "(a.cf if funded else W.cc(a, t0)):\n", "(a.cf if funded else W.cc(a, t0))):\n")
x = sub(x, "        u = math.floor(min(rk * K", "        if ork:\n            rk = ork\n        u = math.floor(min(rk * K")
exec(x, N.__dict__)
C.World.ea = C.World.rule = None
import scripts.cfdall10_20261227 as Z

DAY, YEAR, WK = N.DAY, 261, 1.4                                             # working days in 365 days; calendar days per working day
S_ = os.environ.get("TT_DIR", "/tmp/claude-0/s/310140017339/scratchpad")
TOP = {"FundingPips 10K": (.0165, .0165), "Finotive 1-Phase 10K": (.024, .0165), "Blueberry Flex 10K": (.0075, .0075), "FXIFY Pay Later 200K 10K": (.015, .005)}
FPF = R.Firm(fee=77., evals=((.12, .02, .12, 0, 0),), daily=.02, dd=.12, split=.8, risk=(.01, .01), lev=(15.8, 15.84), every=14, size=1e4, wait=(4, 2), pwait=(1, 0), proc=(3, 1), arrive=(5, 2), news="2", minpay=.01, daybal=True)
FPA = R.Arm(er=1.4, rf=1.4, cf=.5, pause=.03, ask=True, st=1, nwait=True, m=.01, tab=((.014,) * 4 + (0.,) * 4,))

# the simulator of the other firms: trade cost inside the limits, a Blueberry account lost before the first payout is bought new (its $224 reset is over the budget),
# and `W.rule(...)` may set the risk until the first payout ever
s = sub(inspect.getsource(R.run), "q * MAE[i], q * MFE[i]", "q * MAE[i] + cost, q * MFE[i]")
s = sub(s, 'def run(path, F, a, edge="66"):', 'def run_t(path, F, a, edge="66", rule=None, lk=0., rx=1., pz=None, rs1=False):')
s = sub(s, "        tiny = funded and not F.qdays and tiny\n", "        if lk and funded and not ever and not F.qdays and t0 >= due and ready():      # part D: ask before trading\n            pay(t0)\n            done = N.wd_add(day, proc)\n            start = done + 1 if proc else -1\n            due = None if cyc else (done + F.every) * DAY + t0 % DAY\n            continue\n        tiny = funded and not F.qdays and tiny\n")
s = sub(s, "        q = min(rk * K / S[i], (a.lv", "        if funded and not ever and not tiny:\n            rk *= rx\n        q = min(rk * K / S[i], (a.lv")
s = sub(s, "        if funded and i in nw and net > 0:\n", "        net0 = net\n        if funded and i in nw and net > 0:\n")
s = sub(s, "        if not funded:\n            tg, daily, dd, md, mpd", "        if lk and funded and not ever and lk * K > bal - F.buffer * K:\n            net = N.lock(p, i, edge, q, lk * K + F.buffer * K - bal, cost, net, net0 <= 0, mfe)\n        if not funded:\n            tg, daily, dd, md, mpd")
s = sub(s, "        if funded and bal - F.buffer * K - kept >= (a.g2[2] if ahead else a.pause) * K and not ready():", "        if funded and bal - F.buffer * K - kept >= (a.g2[2] if ahead else min(a.pause, lk - .002) if lk and not ever else pz if pz is not None and not ever else a.pause) * K and not ready():")
s = sub(s, "(funded or str(ph + 1) in a.rs", "(funded and ever or rs1 and ph == 0 and not ever or str(ph + 1) in a.rs")
s = sub(s, "        if funded and (a.cf and p[\"eff\"][i] < a.cf or", "        ork = rule(ph, bal / K, p[\"eff\"][i] >= .5, ev) if rule and not ever else None\n        if ork is not None and funded:\n            tiny0 = tiny\n        if funded and (not ork if ork is not None else a.cf and p[\"eff\"][i] < a.cf or")
s = sub(s, "        if not funded and a.tab:\n", "        if ork is not None:\n            rk = ork\n            if not rk and not tiny:\n                continue\n        elif not funded and a.tab:\n")
exec(s, R.__dict__)


def accounts():
    """name -> (firm for the calculation, settings, budget)"""
    v = {C.FP: (FPF, FPA)}
    v.update({n: x for n, x in C.arms().items() if n != C.FP})
    return {n: (F, a, 2 * (F.fee + F.act) + .5) for n, (F, a) in v.items()}


def money(e, budget):
    """events -> dollars, days and the payouts' places (a fee given back is no payout) up to the point where the budget is gone"""
    v, d = np.array([float(y) for _, y in e[0]]), np.array([(m - e[2]) // DAY for m, _ in e[0]])
    z = np.flatnonzero(np.cumsum(v) < -budget)
    n = z[0] if len(z) else len(v)
    return v[:n], d[:n], np.array([i for i in range(n) if v[i] > 0 and not isinstance(e[0][i][1], N.Back)], int)


def one(n, F, a, budget, p, edge="66", quick=False, rule=None, after=None, lk=0., rx=1., rq=False, pz=None, rs1=False):
    if n == C.FP:
        b = replace(V[C.FP][1], er=.014, rf00=.014 * rx, cc=.5)
        if lk or rq:
            b = replace(b, L1=lk, rq=True, pause=min(.03, lk - .002) if lk else .03, p2=.03)
        if pz is not None:
            b = replace(b, pause=pz, p2=.03)
        if quick:
            b = replace(b, **N.QUICK)
        w = C.World(p, None, b, edge, None)
        w.first, w.rule, w.ea = True, rule, after
        return w.run()
    return R.run_t(p, F, replace(a, end=1) if quick else a, edge, rule, lk, rx, pz, rs1)


def contjob(j):
    n, sd = j
    F, a, b = ACC[n]
    out = []
    for p in N.paths("16-23", sd):
        v, d, k = money(one(n, F, a, b, p), b)
        if len(k) and d[k[0]] <= 600:
            m = np.arange(len(v)) > k[0]
            out.append(np.bincount(np.minimum(d[m] - d[k[0]], 400), v[m], 401).cumsum()[:366])
    return n, np.array(out, float).reshape(-1, 366)


# ---------------------------------------------------------------- random years, many at once
def draws(F, H, T, seed=11, q="16-23"):
    """[history, working day] -> trade row; -1 = no trade that day (skipped news days)"""
    d = N._P["real"].day.astype(str).to_numpy()
    a, b = N.POOLS[q]
    k = np.flatnonzero((d >= a) & (d < (b or "9999")))
    x = k[np.random.default_rng(seed).integers(0, len(k), (H, T))]
    return np.where(N._P["skip"][x], -1, x) if F.skip else x


class Acc:
    """one account in plain numbers, the same for the calculation and the random years"""

    def __init__(self, name):
        F, a, _ = ACC[name]
        self.name, self.F, self.a, self.fp, self.K, self.last = name, F, a, name == C.FP, F.size, len(F.evals)
        self.kind, self.need = Z.COUNT.get(name, ("", 0))
        self.L0 = 10 if self.fp else 1 if F.qdays or F.first == 0 else int(round((F.every if F.first < 0 else F.first) * 5 / 7)) + 1
        self.least, self.lev = max(a.m, F.minpay, F.thr if F.qdays else 0.), a.lv or F.lev
        self.wait, self.pwait, self.arrive = F.wait[0], F.pwait[0], F.arrive[0]
        # money states: fees out of pocket; CMC gives the fee back at the pass, so a pass is one state better
        self.nr, self.r0 = (3, 1) if F.pback else (2, 0)
        self.top = TOP.get(name, (.024, .024))
        p = N._P
        n = len(p["t"]["66"]["S"])
        self.S, self.PX, self.PT, self.MA, self.MF = (np.asarray(p["t"]["66"][c], float) for c in ("S", "px", "pts", "mae", "mfe"))
        self.ef, self.fr = np.asarray(p["eff"], float)[:n], p["FRAC"] + (a.com + F.com) / 29919.25
        old = np.asarray(p["NEWS"] if self.fp else p["NEW"][F.news], bool)[:n]
        self.void = (old if self.fp else np.zeros(n, bool), old | np.asarray(p["cal"], bool)[:n] if self.fp else old)      # winners not paid: challenge, funded
        self.nw = np.zeros(n)
        if a.nwait and F.news in ("5", "2"):
            for k, v in p["nw"].items():
                self.nw[k] = v
        r0, r1 = F.risk[0] * a.er, F.risk[1] * a.rf * a.rf0
        self.tab = np.array(a.tab if a.tab else [[r0 * (a.ph2 if k else 1.)] * 8 for k in range(self.last)])
        self.r1 = r1

    def after(self, r, ph):
        """a lost account: (money state, phase) of the next one"""
        if self.F.act and ph < self.last:
            return r, 0                                                     # FXIFY: a failed challenge costs $5, not a try
        return r + 1, 1 if ph == 1 < self.last and self.F.reset and "2" in self.a.rs else 0

    def trade(self, i, rk, tg, funded, need):
        """result, worst open loss and whether it was closed at `need` (0 = no such level); all as shares of the account"""
        lev = np.where(funded, self.lev[1], self.lev[0])
        u = np.minimum(rk * self.K / self.S[i], lev * self.K / self.PX[i])
        if self.fp:
            u = np.floor(u / N.UNIT + 1e-9) * N.UNIT
        u = u / self.K
        cost = u * self.fr * self.PX[i]
        hit = (self.MF[i] >= tg * self.S[i]) & (tg < 8)
        g, mae = np.where(hit, tg * self.S[i], self.PT[i]), np.where(hit, np.minimum(self.MA[i], self.S[i]), self.MA[i]) * u + cost
        mfe, net = np.where(hit, tg * self.S[i], self.MF[i]) * u, u * g - cost
        w = funded & (self.nw[i] != 0) & (net > 0)
        net = np.where(w, u * g * (1 + self.nw[i]) - cost, np.where((net > 0) & np.where(funded, self.void[1][i], self.void[0][i]), 0., net))
        shut = ~funded & (need > 0) & (mfe >= need + cost) & (u > 0)
        return np.where(shut, need, net), mae, shut, u > 0


def sim(A_, policy, X, cont):
    """-> dollars in year 1, day of the first money (nan = none), dollars of it"""
    F, last, H, K = A_.F, A_.last, len(X), A_.K
    tr, ph, start, left, pd, days = np.full(H, A_.r0), *(np.zeros(H, int) for _ in range(5))
    bal, peak, best = np.zeros(H), np.zeros(H), np.zeros(H)
    cash, day, first, live = np.full(H, -F.fee), np.full(H, np.nan), np.full(H, np.nan), np.ones(H, bool)
    E = np.array([x[:5] for x in F.evals] + [(9., F.daily, F.dd, 0, 0)], float)
    for t in range(X.shape[1]):
        k = np.flatnonzero(live & (t >= start) & (X[:, t] >= 0))
        if not len(k):
            continue
        i, f, b = X[k, t], ph[k] == last, bal[k]
        cl, mp_, md = A_.ef[i] >= .5, E[ph[k], 4], E[ph[k], 3]
        cnt = np.where(f, np.maximum(A_.need - (days[k] if A_.kind == "trade" else pd[k]), 0) if A_.kind in ("trade", "profit") else 0, np.where(mp_ > 0, np.maximum(mp_ - pd[k], 0), np.maximum(md - days[k], 0))).astype(int)
        rk, tg = policy(t, tr[k], ph[k], b, cl, left[k], cnt, best[k])
        nd = E[ph[k], 0] + .0005 - b
        over = ~f & (nd <= 0)
        nd = np.where(over, np.where(pd[k] < mp_, .0055, 0.), np.where(pd[k] < mp_, np.maximum(nd, .0055), nd))
        net, mae, _, did = A_.trade(i, rk, tg, f, nd)
        stay = over & (nd == 0)                                             # target reached, days still missing: a trade closed at once
        net, mae, did = np.where(stay, 0., net), np.where(stay, 0., mae), did | stay
        floor = np.where(f & F.trail, np.minimum(0., np.maximum(-F.dd, peak[k] - F.dd)), -E[ph[k], 2])
        lost = did & ((b - mae <= floor + 1e-12) | (mae >= E[ph[k], 1] * (1 + (b if F.daybal else 0.)))) & ~stay
        h0, t_0 = ph[k].copy(), tr[k].copy()
        for h in range(last + 1):
            for r in range(A_.nr):
                z = k[lost & (h0 == h) & (t_0 == r)]
                if len(z):
                    r2, h2 = A_.after(r, h)
                    live[z] = r2 < A_.nr
                    cash[z] -= F.fee * (r2 < A_.nr)
                    tr[z], ph[z], bal[z], pd[z], days[z], best[z], peak[z], start[z] = r2, h2, 0., 0, 0, 0., 0., t + 1
        z, x = k[~lost], ~lost
        g = np.where(did, net, 0.)[x]
        bal[z] += g
        peak[z] = np.maximum(peak[z], bal[z])
        days[z] += did[x]
        best[z] = np.maximum(best[z], g)
        pd[z] += did[x] & (g >= .005)
        q = z[~f[x]]
        q = q[(bal[q] >= E[ph[q], 0]) & (pd[q] >= E[ph[q], 4]) & (days[q] >= E[ph[q], 3])]
        if len(q):
            ph[q] += 1
            g_ = ph[q] == last
            start[q] = t + 1 + np.where(g_, A_.wait, A_.pwait)
            left[q] = A_.L0
            cash[q] += np.where(g_, (F.fee if F.pback else 0.) - F.act, 0.)
            tr[q] -= g_ * bool(F.pback)
            bal[q], pd[q], days[q], best[q], peak[q] = -.0001 * A_.fp * g_, 0, 0, 0., 0.
        q = z[f[x]]
        left[q] = np.maximum(left[q] - 1, 0)
        y = bal[q] - F.buffer
        ok = (left[q] == 0) & (y >= A_.least - 1e-9) & (days[q] >= F.days) & (pd[q] >= max(F.pdays, F.qdays)) & ((best[q] <= F.cons * bal[q] + 1e-9) if F.cons else True)
        if hasattr(policy, "pay"):
            ok &= policy.pay(t, tr[q], bal[q])
        q, y = q[ok], y[ok]
        if len(q):
            v = np.where(y >= F.hi[0] - 1e-9, F.hi[1], F.split) * y * K if F.hi else F.split * y * K
            v = v - np.where(v < 500, 15., 0.)
            d = (t + A_.arrive) * WK
            live[q], day[q], first[q] = False, d, v
            if d <= 365:
                cash[q] += v + (F.fee if F.refund and not F.pback else 0.) + cont[int(365 - d)]
    return np.array([cash, day, first])


def bandof(b, target, loss):
    return np.where(b <= -loss / 3 + 1e-12, 0, np.where(b < -1e-9, 1, np.where(b < target / 2 - 1e-9, 2, 3)))


def plan(A_, tab=None, r1=None, low=None):
    """the bot's own kind of rule: a table (per money state if it has three axes) for the challenge, one funded risk (`low` = below the start)"""
    F, a, last = A_.F, A_.a, A_.last
    T = np.asarray(A_.tab if tab is None else tab)
    T = T if T.ndim == 3 else np.repeat(T[None], A_.nr, 0)
    r1 = A_.r1 if r1 is None else r1
    low = r1 if low is None else low
    E = np.array([e[:3] for e in F.evals])

    def f(t, tr, ph, b, cl, left, cnt, best):
        q = np.minimum(ph, last - 1)
        rk = T[tr, q, bandof(b, E[q, 0], E[q, 2]) + np.where(cl, 0, 4)]
        fu = np.where((a.cf > 0) & ~cl | (b - F.buffer >= a.pause) & (left > 1), 0., np.where(b < -2e-4, low, r1))
        return np.where(ph == last, fu, rk), np.full(len(b), 8.)
    return f


# ---------------------------------------------------------------- the best possible rule, exact
def tables(A_, ph, A):
    """day tables of one phase (ph = last: funded): P[class][part][clean, action, from, to], lost, closed at the target. class 1 = profitable days still missing"""
    F, funded = A_.F, ph == A_.last
    dd, target = (F.dd, None) if funded else (F.evals[ph][2], F.evals[ph][0])
    mp_, md = (0, 0) if funded else (F.evals[ph][4], F.evals[ph][3])
    kind = A_.kind if funded else "profit" if mp_ else "trade" if md else ""
    G = Z.grid(-dd, .2 if kind == "best" else .18 if funded else target + .02)
    n, d = len(G), N._P["real"].day.astype(str).to_numpy()
    m = np.flatnonzero((d >= "2016-01-01") & (d < "2024-01-01") & (~N._P["skip"][:len(d)] if F.skip else True))
    cl = A_.ef[m] >= .5
    ncl, nw_ = 2 if mp_ else 1, {"best": 19, "": 1}.get(kind, 2)
    P, fl, tp = np.zeros((ncl, nw_, 2, len(A), n, n), np.float32), np.zeros((ncl, 2, len(A), n)), np.zeros((ncl, 2, len(A), n))
    daily = F.daily if funded else F.evals[ph][1]
    for z in range(ncl):
        nd = np.zeros(n) if funded else np.where(target + .0005 - G > 0, np.maximum(target + .0005 - G, .0055) if z else target + .0005 - G, .0055)
        lv, at_ = np.unique(np.round(nd, 6), return_inverse=True)
        for c in (0, 1):
            i = m[cl == bool(c)]
            for j, (rk, tg) in enumerate(A):
                if not rk:
                    P[z, 0, c, j] = np.eye(n)
                    continue
                r = [A_.trade(i, rk, tg, np.bool_(funded), v) for v in lv]
                x, mae, shut = np.stack([r[k][0] for k in at_]), r[0][1][None], np.stack([r[k][2] for k in at_])
                nb = G[:, None] + x
                dead = (G[:, None] - mae <= -dd + 1e-9) | (mae >= daily * (1 + (G if F.daybal else 0 * G))[:, None])
                win = np.zeros_like(dead) if funded else (nb >= target - 1e-9) & ~dead
                fl[z, c, j], tp[z, c, j] = dead.mean(1), win.mean(1)
                g = np.clip((nb + dd) / Z.H, 0, n - 1 - 1e-9)
                h = g.astype(int)
                row = (np.arange(n)[:, None] * n + h).ravel()
                part = Z.partof(kind, x, True)
                for w in np.unique(part):
                    live = (~(dead | win) & (part == w)) / x.shape[1]
                    P[z, w, c, j] = (np.bincount(row, ((1 - g + h) * live).ravel(), n * n) + np.bincount(row + 1, ((g - h) * live).ravel(), n * n)).reshape(n, n)
    return dict(P=P, fl=fl, tp=tp, G=G, A=A, w=(1 - cl.mean(), cl.mean()), kind=kind, m=mp_ or md)


def solve(A_, cont, mode="free", lv=(.25, .4, .55, .7, .85, 1.), tgs=(2, 3, 4, 5, 6, 8)):
    """mode free = any rule; challenge = funded account as now; plan = everything as now (a check of the calculation)"""
    F, a, last, K, L0, nr = A_.F, A_.a, A_.last, A_.K, A_.L0, A_.nr
    acts = lambda r: [(0., 8.)] + [(r * z, float(g)) for z in lv for g in tgs]
    ca = [acts(A_.top[0]) if mode != "plan" else [(0., 8.)] + [(r, 8.) for r in sorted(set(A_.tab[h]) - {0.})] for h in range(last)]
    fa = acts(A_.top[1]) if mode == "free" else [(0., 8.), (A_.r1, 8.)]
    D = [tables(A_, h, ca[h]) for h in range(last)] + [tables(A_, last, fa)]
    fu, G = D[-1], D[-1]["G"]
    nc = 19 if A_.kind == "best" else A_.need + 1
    d = N._P["real"].day.astype(str).to_numpy()
    y = (d >= "2016-01-01") & (d < "2024-01-01")
    share = 1 - N._P["skip"][:len(d)][y].mean() if F.skip else 1.
    x = G - F.buffer
    got = (np.where(x >= F.hi[0] - 1e-9, F.hi[1], F.split) if F.hi else F.split) * x * K
    got = got - np.where(got < 500, 15., 0.) + (F.fee if F.refund and not F.pback else 0.)
    # what the plan would do, as masks over the actions
    mc = [None] * last
    if mode == "plan":
        for h in range(last):
            b = bandof(D[h]["G"], F.evals[h][0], F.evals[h][2])
            mc[h] = np.array([[[abs(q[0] - A_.tab[h][b[k] + (0 if c else 4)]) < 1e-12 for k in range(len(b))] for q in ca[h]] for c in (0, 1)])
    mf = None
    if mode != "free":
        on = np.ones((2, len(G), L0 + 1), bool)
        if a.cf:
            on[0] = False
        for L in range(2, L0 + 1):
            on[:, x >= a.pause - 1e-9, L] = False
        mf = np.stack([~on, on], 1)                                         # clean, action, balance, L

    def step(q_, U, fail, ok, mask):
        """U[balance, money state, L, count]: value at the end of the day -> value and choice at its start; fail[money], ok[money, count]"""
        n, na, (r_, L, m) = len(q_["G"]), len(q_["A"]), U.shape[1:]
        V_ = U.reshape(n, -1).astype(np.float32)
        val, ks = np.empty_like(U), np.empty((r_, L, m, 2, n), np.int8)
        pr = [[(q_["P"][z, w].reshape(-1, n) @ V_).reshape(2, na, n, r_, L, m) for w in range(q_["P"].shape[1])] for z in range(q_["P"].shape[0])]
        for c in range(m):
            z = 1 if c and len(pr) > 1 else 0
            q = sum(e[..., Z.nextc(q_["kind"], c, w)] for w, e in enumerate(pr[z])) + (q_["fl"][z][..., None] * fail)[..., None]
            if ok is not None:
                q = q + (q_["tp"][z][..., None] * ok[:, c])[..., None]
            if mask is not None:
                q = np.where(mask[:, :, :, None] if mask.ndim == 4 else mask[..., None, None], q, -1e12)
            k = q.argmax(1)
            g = np.take_along_axis(q, k[:, None], 1)[:, 0]
            val[..., c] = q_["w"][0] * g[0] + q_["w"][1] * g[1]
            ks[:, :, c] = k.transpose(2, 3, 0, 1)
        return val, ks

    far = YEAR + 400
    starts, fopen = np.zeros((far, last, nr)), np.zeros((far, nr))          # value of a new account of phase h; of a new funded account
    Fv = np.zeros((len(G), nr, L0 + 1, nc))
    Cv = [np.zeros((len(D[h]["G"]), nr, 1, D[h]["m"] + 1)) for h in range(last)]
    PC, PF, PAY = [np.zeros((YEAR, nr, D[h]["m"] + 1, 2, len(D[h]["G"])), np.int8) for h in range(last)], np.zeros((YEAR, nr, L0 + 1, nc, 2, len(G)), np.int8), np.zeros((YEAR, nr, len(G)), bool)
    can, c0 = x >= A_.least - 1e-9, 0 if A_.kind == "best" else A_.need
    nxt = lambda t, r, h: starts[t + 1, A_.after(r, h)[1], A_.after(r, h)[0]] - F.fee if A_.after(r, h)[0] < nr else 0.
    for t in range(YEAR - 1, -1, -1):
        End = Fv[:, :, np.maximum(np.arange(L0 + 1) - 1, 0)].copy()
        dy = (t + A_.arrive) * WK
        pv = got + cont[int(365 - dy)] if dy <= 365 else np.full(len(G), -1.)
        for c in range(nc):
            okc = can & ((c * .01 <= F.cons * G + 1e-9) if A_.kind == "best" else c == 0)
            for L in (0, 1):
                End[okc, :, L, c] = np.maximum(End[okc, :, L, c], pv[okc, None]) if mode == "free" else pv[okc, None]
        PAY[t] = (can[:, None] & (pv[:, None] >= Fv[:, :, 0, 0] - 1e-9)).T if mode == "free" else can
        new, PF[t] = step(fu, End, np.array([nxt(t, r, last) for r in range(nr)]), None, mf)
        Fv = share * new + (1 - share) * End
        fopen[t] = [np.interp(-.0001 * A_.fp, G, Fv[:, r, L0, c0]) - F.act for r in range(nr)]
        for h in range(last - 1, -1, -1):
            q_, m = D[h], D[h]["m"]
            ok = np.zeros((nr, m + 1))
            for r in range(nr):
                for c in range(m + 1):
                    c2 = max(c - 1, 0)
                    if c2 and q_["kind"] == "profit":                       # target reached, profitable days missing: stays at the target
                        ok[r, c] = np.interp(F.evals[h][0], q_["G"], Cv[h][:, r, 0, c2])
                    elif h == last - 1:
                        r2 = r - 1 if F.pback else r
                        ok[r, c] = fopen[t + 1 + A_.wait + c2, r2] + (F.fee if F.pback else 0.) if r2 >= 0 else 0.
                    else:
                        ok[r, c] = starts[t + 1 + A_.pwait + c2, h + 1, r]
            new, k = step(q_, Cv[h], np.array([nxt(t, r, h) for r in range(nr)]), ok, mc[h])
            Cv[h], PC[h][t] = share * new + (1 - share) * Cv[h], k[:, 0]
            starts[t, h] = [np.interp(0., q_["G"], Cv[h][:, r, 0, m]) for r in range(nr)]
    lo, arr = [q_["G"][0] for q_ in D], [np.array(q_["A"]) for q_ in D]

    def f(t, tr, ph, b, cl, left, cnt, best):
        rk, tg, t = np.zeros(len(b)), np.full(len(b), 8.), min(t, YEAR - 1)
        for h in range(last + 1):
            m = ph == h
            if m.any():
                j = np.clip(np.floor((b[m] - lo[h]) / Z.H + 1e-6).astype(int), 1, len(D[h]["G"]) - 1)
                if h < last:
                    k = PC[h][t][tr[m], np.minimum(cnt[m], D[h]["m"]), cl[m].astype(int), j]
                else:
                    c = np.clip(np.ceil(best[m] / .01 - 1e-9), 0, 18).astype(int) if A_.kind == "best" else cnt[m]
                    k = PF[t][tr[m], np.minimum(left[m], L0), c, cl[m].astype(int), j]
                rk[m], tg[m] = arr[h][k, 0], arr[h][k, 1]
        return rk, tg

    f.pay = lambda t, tr, b: PAY[min(t, YEAR - 1)][tr, np.clip(np.floor((b - lo[-1]) / Z.H + 1e-6).astype(int), 0, len(G) - 1)] | (mode != "free")
    f.arrays = dict(PC=PC, PF=PF, acts=arr, lo=lo)
    return f, starts[0, 0, A_.r0] - F.fee


# ---------------------------------------------------------------- the same random years, compiled (scripts/twotries_sim.c), for the bot's own kind of rule
class Fast:
    """callable: (table, funded = low risk, risk, pause, balance from which `risk` counts, smallest first request) -> dollars in year 1, day, first payout"""
    LIB = None

    def __init__(self, A_, X, cont):
        import ctypes as ct
        import subprocess
        so = f"{S_}/twotries_sim.so"
        if Fast.LIB is None:
            if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime("scripts/twotries_sim.c"):
                subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", "-shared", "-fPIC", "scripts/twotries_sim.c", "-o", so, "-lm"], check=True)
            Fast.LIB = ct.CDLL(so)
        F, a = A_.F, A_.a
        ints = [A_.fp, A_.last, A_.nr, A_.r0, A_.L0, 0, A_.need, A_.wait, A_.pwait, A_.arrive, F.trail, F.daybal, F.days, F.pdays, F.qdays, bool(F.pback), F.refund and not F.pback, bool(F.reset and "2" in a.rs), a.cf > 0, bool(F.hi)]
        hi = F.hi or (9., 0.)
        ev = [list(e[:5]) for e in F.evals] + [[0.] * 5] * (2 - A_.last)
        fl = [A_.K, A_.least, *A_.lev, A_.fr, F.fee, F.act, F.split, *hi, F.cons, F.buffer, F.daily, F.dd, *ev[0], *ev[1], N.UNIT]
        self.par = np.array([int(x) for x in ints], np.int64).tobytes() + np.array(fl, float).tobytes()
        self.d = [np.ascontiguousarray(x, y) for x, y in ((X, np.int32), (A_.S, float), (A_.PX, float), (A_.PT, float), (A_.MA, float), (A_.MF, float), (A_.ef >= .5, np.uint8), (A_.void[0], np.uint8), (A_.void[1], np.uint8), (A_.nw, float))]
        self.cont, self.A_, self.ct = np.ascontiguousarray(cont, float), A_, ct

    def __call__(self, tab=None, fu=None):
        ct, A_ = self.ct, self.A_
        T = np.asarray(A_.tab if tab is None else tab, float)
        T = T if T.ndim == 3 else np.repeat(T[None], A_.nr, 0)
        t = np.zeros((3, 2, 8))
        t[:A_.nr, :A_.last] = T
        f = np.array(fu if fu is not None else (A_.r1, A_.r1, A_.a.pause, -2e-4, 0.), float)
        X = self.d[0]
        o = np.empty((len(X), 3))
        v = lambda x: x.ctypes.data_as(ct.c_void_p)
        Fast.LIB.simc(self.par, ct.c_int64(X.shape[0]), ct.c_int64(X.shape[1]), *(v(x) for x in self.d), v(t), v(f), v(self.cont), v(o))
        return o.T


DD = (30, 45, 60, 90, 120, 180, 365)
paidby = lambda o: np.array([(o[1] <= d).mean() for d in DD])


def txt(o):
    ok = o[1] <= 365
    return f"year 1 {o[0].mean():6,.0f} | paid within a year {ok.mean():5.1%} typical day {np.median(o[1][ok]):3.0f} first ${np.median(o[2][ok]):4.0f}"


def limjob(j):
    n, mode = j
    A_ = Acc(n)
    X = draws(A_.F, 20000, YEAR + 1)
    if mode == "now":
        return j, np.nan, sim(A_, plan(A_), X, CONT[n])
    f, value = solve(A_, CONT[n], mode, *(((.3, .6, 1.), (3, 5, 8)) if A_.kind == "best" and mode == "free" else ()))
    return j, value, sim(A_, f, X, CONT[n])


def allcheck():
    """the compiled simulator against the Python one: every history the same"""
    import time
    for n in NM:
        A_, X = Acc(n), draws(ACC[n][0], 20000, YEAR + 1)
        t = time.time()
        g = Fast(A_, X, CONT[n])
        o = g()
        t1 = time.time() - t
        rng, bad = np.random.default_rng(5), int((~np.isclose(o, sim(A_, plan(A_), X, CONT[n]), equal_nan=True).all(0)).sum())
        for _ in range(2):                                                  # random tables and funded sizes
            tab = rng.choice([0., .005, .01, .014, .02], (A_.nr, A_.last, 8))
            lo, hi = np.sort(rng.choice([.004, .006, .01, .014], 2))
            bad += int((~np.isclose(g(tab, (lo, hi, .03, -2e-4, 0.)), sim(A_, plan(replace_pause(A_), tab, hi, lo), X, CONT[n]), equal_nan=True).all(0)).sum())
        print(f"{n:26s} different histories: {bad} of 60,000 | {t1:.2f} s for 20,000 years | {txt(o)} | paid by day " + ", ".join(f"{d}: {v:.0%}" for d, v in zip(DD, paidby(o))), flush=True)


def search(A_, gs, two=False, fund=False, free=False):
    """best table by coordinate steps: few histories and coarse sizes from three starts, then all histories and fine sizes from the best two.
    Highest year-1 money, nobody paid later than now (free = without that condition). gs = simulators with few and many histories"""
    top, step = A_.top[0], .001 if A_.top[0] < .02 else .002
    fine = np.unique(np.round(np.r_[0., np.arange(.004, top + 1e-9, step), top], 4))
    coarse = np.unique(np.round(np.r_[0., np.linspace(.006, top, 5)], 4))
    r0, base = A_.r1, (A_.r1, A_.r1, A_.a.pause)
    ng = A_.nr if two else 1
    now = [g() for g in gs]
    refs, f0 = [paidby(o) for o in now], np.median(now[1][2][now[1][1] <= 365])
    full = lambda tab: tab if two else np.repeat(tab, A_.nr, 0)

    def score(k, tab, fu):
        o = gs[k](full(tab), (*fu, -2e-4, 0.))
        if free:
            return o[0].mean()
        ok = o[1] <= 365
        return o[0].mean() - 2e4 * np.maximum(refs[k] - .003 - paidby(o), 0).sum() - (20 * max(0., .95 * f0 - (np.median(o[2][ok]) if ok.any() else 0.)) if fund else 0.)

    mono = lambda tab: (np.diff(tab.reshape(-1, 4), axis=1) >= -1e-9).all()
    cells = [(a, b, c) for a in range(ng) for b in range(A_.last) for c in range(8)]
    rng = np.random.default_rng(1)

    def climb(k, T0, fu, levels, rounds, tol):
        v = score(k, T0, fu)
        for _ in range(rounds):
            v0 = v
            for m in rng.permutation(len(cells)):
                a, b, c = cells[m]
                for x in levels(T0[a, b, c]):
                    for w in (1, 2, 4):                                     # one band, or this band and the next ones together
                        T = T0.copy()
                        T[a, b, c:min(c % 4 + w, 4) + c // 4 * 4] = x
                        if (T == T0).all() or not mono(T):
                            continue
                        y = score(k, T, fu)
                        if y > v + 1e-9:
                            T0, v = T, y
            if fund:
                for f in [(l * r0, h * r0, z) for l in (.4, .6, .8, 1., 1.2) for h in (.6, .8, 1., 1.2, 1.4) if l <= h and h * r0 <= A_.top[1] + 1e-9 for z in ((.01, .02, .03, .05, 9.) if k == 0 else {fu[2]})]:
                    y = score(k, T0, f)
                    if y > v + 1e-9:
                        fu, v = f, y
            if v < v0 + tol:
                break
        return v, T0, fu

    near = lambda x: fine[[i for i in range(len(fine)) if 0 < abs(i - int(np.argmin(abs(fine - x)))) <= 2]]
    st = [np.repeat(np.sort(A_.tab.reshape(-1, 4), 1).reshape(1, A_.last, 8), ng, 0)] + [np.sort(rng.choice(coarse, (ng, A_.last, 2, 4)), -1).reshape(ng, A_.last, 8) for _ in range(2)]
    c1 = sorted((climb(0, T, base, lambda x: coarse, 4, 2.) for T in st), key=lambda z: -z[0])[:2]
    best = max((climb(1, T, fu, near, 4, 1.) for _, T, fu in c1), key=lambda z: z[0])
    return full(best[1]), (*best[2], -2e-4, 0.)


def tabtxt(A_, tab):
    r = lambda x: "/".join(f"{100 * v:.3g}" for v in x)
    out = []
    for k in range(A_.nr):
        if k and np.allclose(tab[k], tab[0]):
            continue
        out.append(("" if np.allclose(tab, tab[:1]) else f"try {k + 1 - A_.r0}: ") + "; ".join(f"{'phase ' + str(h + 1) + ' ' if A_.last > 1 else ''}clean {r(tab[k, h, :4])} messy {r(tab[k, h, 4:])}" for h in range(A_.last)))
    return " | ".join(out)


def fitjob(j):
    n, kind = j
    A_ = Acc(n)
    os.environ["OMP_NUM_THREADS"] = "1"
    X = draws(A_.F, 20000, YEAR + 1)
    tab, fu = search(A_, (Fast(A_, X[:6000], CONT[n]), Fast(A_, X, CONT[n])), two="2" in kind, fund="f" in kind, free="x" in kind)
    h = Fast(A_, draws(A_.F, 40000, YEAR + 1, 21), CONT[n])                  # judged on other draws
    return j, tab, fu, h(tab, fu)


def line(n, t, o, w):
    return f"   {t:30s} {txt(o)} | {o[0].mean() / w[0].mean() - 1:+6.1%} | paid by " + " ".join(f"{d}:{100 * v:.0f}" for d, v in zip(DD, paidby(o))) + f" | lowest difference {100 * (paidby(o) - paidby(w)).min():+.1f}"


def follow(n, tab, fu):
    """a fitted table as the rule of the real simulators; the money state is the number of fees out of pocket"""
    F, a, _ = ACC[n]
    r0, nr, cf = (1, 3, a.cf) if F.pback else (0, 2, a.cf)
    E = [e[:3] for e in F.evals]

    def risk(r, ph, funded, b, clean):
        if funded:
            return None if fu is None else 0. if cf and not clean else fu[0] if b < -2e-4 else fu[1]
        e = E[ph]
        return tab[min(max(r, 0), nr - 1)][ph][N.band(b, e[0], e[2]) + (0 if clean else 4)]
    if n == C.FP:
        return lambda k, funded, b, clean: risk(k, 0, funded, b, clean)
    return lambda ph, b, clean, ev: risk(int(round(-sum(v for _, v in ev if v < 0 or isinstance(v, N.Back)) / F.fee)) - 1 + r0, ph, ph == len(F.evals), b, clean)


def paths_y(q, seed, n=1000, weeks=53):
    """N.paths, but one year only: blocks of four consecutive weeks drawn with replacement"""
    import datetime as dt
    p = N.load()
    lo = dt.date.fromisoformat(p["LO"])
    if (weeks - 1) * 7 > (dt.date.fromisoformat(str(p["HI"])[:10]) - lo).days:
        raise ValueError(f"{weeks} weeks run past the end date {p['HI']}: set HI later first, otherwise the last months are cut off without a word")
    w0 = lo - dt.timedelta(lo.weekday())
    slot = [w0 + dt.timedelta(7 * k) for k in range(weeks)]
    a, b = N.POOLS[q]
    w = [x for x in sorted(p["ix"]) if x >= dt.date.fromisoformat(a) and (b is None or x < dt.date.fromisoformat(b))]
    rng, out = np.random.default_rng(seed), []
    for _ in range(n):
        g = [w[(j + c) % len(w)] for j in rng.integers(0, len(w), weeks // 4 + 1) for c in range(4)][:weeks]
        out.append([(i, (t - v).days) for t, v in zip(slot, g) for i in p["ix"][v]])
    return out


def yearjob(j):
    """one-year histories in the real simulator -> year-1 money, day of the first money, first payout"""
    n, k, q, sd, e, z = j
    F, a, b = ACC[n]
    rule, fu, rs1, k = None, None, k.endswith("r"), k.rstrip("r")
    if k != "now":
        tab, fu = FIT[n, k]
        fu = fu if "f" in k else None
        rule = follow(n, np.asarray(tab), fu)
    out = []
    for p in paths_y(q, sd, 1000 if sd < 2070 else 700):                     # stage 1: 4 seeds, stage 2: 6 seeds, over 4,000 histories a cell
        v, d, g = money(one(n, F, a, b, p, e, z, rule, None, *((0., 1., False, fu[2]) if fu else ()), **({"rs1": True} if rs1 else {})), b)
        out.append((v[d <= 365].sum(), d[g[0]] if len(g) else np.nan, v[g[0]] if len(g) else np.nan, -v[:g[0] if len(g) else None].sum()))
    return j, np.array(out, float)


def worse_y(w, o):
    """limits of amendment 3 for one cell (rows = histories)"""
    bad = [f"paid by {d}" for d, x, y in zip(DD, paidby(w.T), paidby(o.T)) if y < x - .01]
    f = lambda x: np.median(x[x[:, 1] <= 365, 2])
    return bad + (["first payout"] if f(o) < .95 * f(w) else []) + (["year 1"] if o[:, 0].mean() < w[:, 0].mean() else [])


def tabjob(j):
    n, k, q, sd, e, z = j
    F, a, b = ACC[n]
    rule, fu, rs1, k = None, None, k.endswith("r"), k.rstrip("r")
    if k != "now":
        tab, fu = FIT[n, k]
        fu = fu if "f" in k else None
        rule = follow(n, np.asarray(tab), fu)
    out = []
    for p in N.paths(q, sd):
        ev = one(n, F, a, b, p, e, z, rule, None, *((0., 1., False, fu[2]) if fu else ()), **({"rs1": True} if rs1 else {}))
        v, d, g = money(ev, b)
        x = N.stats(ev)
        out.append((x[0], x[3], d[g[0]] if len(g) else np.nan, v[g[0]] if len(g) else np.nan, *(v[d <= t].sum() for t in DT)))
    return j, np.array(out, float)


DT = (60, 90, 120, 180, 270, 365)


def lockjob(j):
    n, arm, q, sd, e, z = j
    F, a, b = ACC[n]
    out = []
    for p in N.paths(q, sd):
        ev = one(n, F, a, b, p, e, z, None, arm[2] if len(arm) > 2 else None, *arm[:2], rq=arm == (0., 1., None, 1)) if len(arm) != 4 else one(n, F, a, b, p, e, z, None, None, 0., 1., True)
        v, d, g = money(ev, b)
        x = N.stats(ev)
        out.append((x[0], x[3], d[g[0]] if len(g) else np.nan, v[g[0]] if len(g) else np.nan, *(v[d <= t].sum() for t in DT)))
    return j, np.array(out, float)


def many(f, J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(f, J, chunksize=1))


def row(o):
    d = o[:, 2]
    return (f"paid {np.mean(d < 9e9):5.1%} typical day {np.nanmedian(d):3.0f} first ${np.nanmedian(o[:, 3]):4.0f} | year 1 {o[:, 9].mean():6,.0f} | long run {o[:, 0].mean():6,.0f} | money by "
            + " ".join(f"{t}:{o[:, 4 + k].mean():,.0f}" for k, t in enumerate(DT)) + " | paid by " + " ".join(f"{t}:{100 * np.mean(d <= t):.0f}" for t in DT))


def worse(w, o, tol=10.):
    """what is worse in o than in w"""
    bad = [f"money day {t}" for k, t in enumerate(DT) if o[:, 4 + k].mean() < w[:, 4 + k].mean() - tol]
    bad += [f"paid by {t}" for t in DT if np.mean(o[:, 2] <= t) < np.mean(w[:, 2] <= t) - .01]
    return bad + (["long run"] if o[:, 0].mean() < .995 * w[:, 0].mean() else [])


def replace_pause(A_):
    import copy
    B = copy.copy(A_)
    B.a = replace(A_.a, pause=.03)
    return B


if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    V = C.arms()
    ACC = accounts()
    NM = list(ACC)
    if ARGS[0] == "cont":
        with mp.get_context("fork").Pool(4) as p:
            r = p.map(contjob, [(n, sd) for n in NM for sd in (2055, 2056, 2057)], chunksize=1)
        out = {}
        for n in NM:
            o = np.concatenate([x for k, x in r if k == n])
            m = o.mean(0)
            out[n] = np.convolve(np.pad(m, 10, "edge"), np.ones(21) / 21, "valid")        # smoothed over three weeks
            print(f"{n:26s} money in the days after the first payout ({len(o)} histories): " + ", ".join(f"{k}: ${m[k]:,.0f}" for k in (30, 60, 120, 180, 240, 300, 365)), flush=True)
        pickle.dump(out, open(f"{S_}/tt_cont.pkl", "wb"))
    if ARGS[0] == "limit":
        CONT = pickle.load(open(f"{S_}/tt_cont.pkl", "rb"))
        pick = [NM[int(k)] for k in ARGS[1:]] or [n for n in NM if "Audacity" not in n]
        with mp.get_context("fork").Pool(4) as p:
            r = {j: (v, o) for j, v, o in p.imap(limjob, [(n, m) for n in pick for m in ("now", "plan", "challenge", "free")], chunksize=1)}
        for n in pick:
            b = r[n, "now"][1][0].mean()
            print(f"{n}\n   now (random years)              {txt(r[n, 'now'][1])}\n   now, calculated {r[n, 'plan'][0]:6,.0f}          {txt(r[n, 'plan'][1])}", flush=True)
            for m, t in (("challenge", "best challenge rule"), ("free", "best rule anywhere ")):
                v, o = r[n, m]
                print(f"   {t} {v:6,.0f}      {txt(o)} | {o[0].mean() / b - 1:+.1%}", flush=True)
    if ARGS[0] == "check":
        CONT = pickle.load(open(f"{S_}/tt_cont.pkl", "rb"))
        allcheck()
    if ARGS[0] == "fit":
        CONT = pickle.load(open(f"{S_}/tt_cont.pkl", "rb"))
        pick = [NM[int(k)] for k in ARGS[2:]] or [n for n in NM if "FXIFY" not in n]
        kinds = ARGS[1].split(",")
        with mp.get_context("fork").Pool(4) as p:
            r = {j: x for j, *x in p.imap_unordered(fitjob, [(n, k) for n in pick for k in kinds], chunksize=1)}
        names = {"1": "one table", "2": "a table for each try", "1f": "one table + funded sizes", "2f": "each try + funded sizes", "1x": "(no speed condition) one table", "1fx": "(no conditions) + funded"}
        for n in pick:
            A_ = Acc(n)
            h = Fast(A_, draws(A_.F, 40000, YEAR + 1, 21), CONT[n])
            w = h()
            cl = A_.tab.copy()
            cl[:, 4:] = 0
            print(f"{n}\n{line(n, 'now', w, w)}\n{line(n, 'clean only until first payout', h(cl), w)}", flush=True)
            for k in kinds:
                tab, fu, o = r[n, k]
                print(f"{line(n, names[k], o, w)}\n      {tabtxt(A_, tab)}" + (f" | funded {100 * fu[0]:.2g}% below the start, {100 * fu[1]:.2g}% above, pause {fu[2]:.0%}" if "f" in k else ""), flush=True)
        f = f"{S_}/tt_fit.pkl"
        old = pickle.load(open(f, "rb")) if os.path.exists(f) else {}
        pickle.dump({**old, **{k: v[:2] for k, v in r.items()}}, open(f, "wb"))
    if ARGS[0] == "lock1":
        pick = [NM[int(k)] for k in ARGS[1:]]
        SS, G = range(2061, 2065), {}
        for n in pick:
            least = (.01 if n == C.FP else max(ACC[n][1].m, ACC[n][0].minpay, ACC[n][0].thr)) + .002
            G[n] = [(0., 1.)] + ([(0., 1., None, 1)] if n == C.FP else []) + [(max(x, least), r) for x in sorted({max(y, least) for y in (.012, .02, .03, .04)}) for r in (.6, .8, 1.)]
        r = many(lockjob, [(n, a, "16-23", sd, "66", False) for n in pick for a in G[n] for sd in SS])
        for n in pick:
            al = lambda a: np.concatenate([r[n, a, "16-23", sd, "66", False] for sd in SS])
            w, ok = al(G[n][0]), {}
            print(f"{n}\n   now                  {row(w)}", flush=True)
            for a in G[n][1:]:
                o = al(a)
                bad = worse(w, o)
                g, dd = o[:, 9].mean() / w[:, 9].mean() - 1, np.nanmedian(o[:, 2]) - np.nanmedian(w[:, 2])
                if not bad and (g >= .03 or dd <= -5) and len(a) == 2:
                    ok[a] = o[:, 9].mean()
                print(f"   {'ask before trading  ' if len(a) > 2 else f'lock {a[0]:.1%} risk x{a[1]:.1f}  '} {row(o)} | {g:+.1%} {dd:+.0f} days {bad or 'ok'}", flush=True)
            print(f"PICK|{n}|{max(ok, key=ok.get) if ok else 'none'}", flush=True)
    if ARGS[0] in ("after1", "after2"):
        n, one_ = C.FP, ARGS[0] == "after1"
        G = [(0., 1., x) for x in ((.014, .0155, .017, .018) if one_ else (.014, float(ARGS[1])))]
        SS, cells = (range(2061, 2065), [("16-23", False)]) if one_ else (range(2071, 2077), [(q, z) for z in (False, True) for q in N.POOLS])
        r, gains, bad = many(lockjob, [(n, a, q, sd, "66", z) for a in G for q, z in cells for sd in SS]), [], []
        for q, z in cells:
            al = lambda a: np.concatenate([r[n, a, q, sd, "66", z] for sd in SS])
            w = al(G[0])
            for a in G:
                o = al(a)
                y, l = (o[:, k].mean() / w[:, k].mean() - 1 for k in (9, 0))
                print(f"{q} {'quick' if z else 'slow '} after the first payout {a[2]:.2%}: {row(o)} | own cash {N.med(o[:, 1]):.0f} / {N.med(o[:, 1], .95):.0f} | year 1 {y:+.1%} long run {l:+.1%}", flush=True)
                if a != G[0]:
                    gains.append(l)
                    bad += [f"{q} {'quick' if z else 'slow'}"] if min(y, l) < 0 else []
        if not one_:
            print("RESULT", "PASS" if not bad and np.mean(gains) >= .02 else f"FAIL {bad} average long run {np.mean(gains):+.1%}")
    if ARGS[0] == "tab1":                                                   # stage 1 in the real simulators
        FIT = pickle.load(open(f"{S_}/tt_fit.pkl", "rb"))
        pick, SS = [NM[int(k)] for k in ARGS[1:]], range(2061, 2065)
        G = {n: ["now"] + [k for m, k in FIT if m == n and "x" not in k] for n in pick}
        r = many(yearjob, [(n, k, "16-23", sd, "66", False) for n in pick for k in G[n] for sd in SS])
        for n in pick:
            al = lambda k: np.concatenate([r[n, k, "16-23", sd, "66", False] for sd in SS])
            w, ok = al("now"), {}
            print(f"{n}\n{line(n, 'now', w.T, w.T)}", flush=True)
            for k in G[n][1:]:
                o, fu = al(k), FIT[n, k][1]
                bad = worse_y(w, o)
                g, dd, ch = o[:, 0].mean() / w[:, 0].mean() - 1, np.nanmedian(o[:, 1]) - np.nanmedian(w[:, 1]), np.mean(o[:, 1] <= 365) - np.mean(w[:, 1] <= 365)
                if not bad and (g >= .03 or dd <= -5 or ch >= .03):
                    ok[k] = o[:, 0].mean()
                se = (o[:, 0] - w[:, 0]).std() / len(o) ** .5 / w[:, 0].mean()
                print(f"{line(n, k, o.T, w.T)} | error {se:.1%} | {bad or 'ok'}\n      {tabtxt(Acc(n), np.asarray(FIT[n, k][0]))}" + (f" | funded {100 * fu[0]:.2g}% below the start, {100 * fu[1]:.2g}% above, pause {fu[2]:.0%}" if "f" in k else ""), flush=True)
            print(f"PICK|{n}|{max(ok, key=ok.get) if ok else 'none'}", flush=True)
    if ARGS[0] == "tab2":                                                   # stage 2: tab2 <account number> <table>
        FIT = pickle.load(open(f"{S_}/tt_fit.pkl", "rb"))
        n, k = NM[int(ARGS[1])], ARGS[2]
        SS, bad, D = range(2071, 2077), [], []
        r = many(yearjob, [(n, x, q, sd, "66", z) for x in ("now", k) for q in N.POOLS for z in (False, True) for sd in SS] + [(n, x, q, sd, e, False) for x in ("now", k) for q in N.POOLS for e in ("full", "bad") for sd in SS])
        l = many(tabjob, [(n, x, q, sd, "66", z) for x in ("now", k) for q in N.POOLS for z in (False, True) for sd in SS])
        al = lambda *c: np.concatenate([(r if c[0] == "y" else l)[n, c[1], c[2], sd, c[3], c[4]] for sd in SS])
        pickle.dump((r, l), open(f"{S_}/tt_tab2_{ARGS[1]}.pkl", "wb"))
        print(f"{n}: table {k}\\n   {tabtxt(Acc(n), np.asarray(FIT[n, k][0]))}" + (f" | funded {FIT[n, k][1][:3]}" if "f" in k else ""))
        for q in N.POOLS:
            for z in (False, True):
                w, o = al("y", "now", q, "66", z), al("y", k, q, "66", z)
                L, M = (al("l", x, q, "66", z)[:, 0].mean() for x in ("now", k))
                b = worse_y(w, o) + (["long run"] if M < .995 * L else [])
                c = f"{q} {'quick' if z else 'slow'}"
                bad += [f"{c}: {', '.join(b)}"] if b else []
                D.append((o[:, 0].mean() / w[:, 0].mean() - 1, np.nanmedian(o[:, 1]) - np.nanmedian(w[:, 1]), 100 * (np.mean(o[:, 1] <= 365) - np.mean(w[:, 1] <= 365)), M / L - 1))
                print(f" {c}\\n{line(n, 'now', w.T, w.T)} | long run {L:,.0f}\\n{line(n, 'new', o.T, w.T)} | long run {M:,.0f} | {b or 'ok'}", flush=True)
            for e in ("full", "bad"):
                w, o = al("y", "now", q, e, False), al("y", k, q, e, False)
                g = o[:, 0].mean() / w[:, 0].mean() - 1
                bad += [f"{q} {e} edge: year 1 {g:+.1%}"] if g < -.01 else []
                print(f" {q} {e} edge: year 1 {w[:, 0].mean():,.0f} -> {o[:, 0].mean():,.0f} ({g:+.1%}), paid {np.mean(w[:, 1] <= 365):.1%} -> {np.mean(o[:, 1] <= 365):.1%}", flush=True)
        g = np.mean(D, 0)
        print(f"RESULT|{n}|{k}|{'PASS' if not bad and (g[0] >= .04 or g[1] <= -5 or g[2] >= 4) else 'FAIL'}|average year 1 {g[0]:+.1%}, typical day {g[1]:+.1f}, paid within a year {g[2]:+.1f} points, long run {g[3]:+.1%}|{'; '.join(bad)}", flush=True)
    if ARGS[0] in ("reset1", "reset2"):                                     # part E: Blueberry's 30% cheaper reset of a failed phase 1, until the first payout
        SS, cells = (range(2061, 2065), [("16-23", False)]) if ARGS[0] == "reset1" else (range(2071, 2077), [(q, z) for q in N.POOLS for z in (False, True)])
        pick = [NM[int(k)] for k in ARGS[1:]] or [n for n in NM if "Blueberry" in n]
        J = [(n, k, q, sd, "66", z) for n in pick for k in ("now", "nowr") for q, z in cells for sd in SS]
        r, l = many(yearjob, J), many(tabjob, J)
        for n in pick:
            bad = []
            for q, z in cells:
                (w, o), (L, M) = ([np.concatenate([x[n, k, q, sd, "66", z] for sd in SS]) for k in ("now", "nowr")] for x in (r, l))
                b = worse_y(w, o) + (["long run"] if M[:, 0].mean() < .995 * L[:, 0].mean() else []) + (["money in"] if o[:, 3].mean() >= w[:, 3].mean() else [])
                bad += b
                f = lambda x: f"paid in before the first payout: average ${x[:, 3].mean():.0f}, middle ${np.median(x[:, 3]):.0f}, 9 in 10 at most ${np.quantile(x[:, 3], .9):.0f}"
                print(f"{n} {q} {'quick' if z else 'slow'}\n{line(n, 'now', w.T, w.T)} | long run {L[:, 0].mean():,.0f} | {f(w)}\n{line(n, 'failed phase 1 reset', o.T, w.T)} | long run {M[:, 0].mean():,.0f} | {f(o)} | {b or 'ok'}", flush=True)
            print(f"RESULT|{n}|{'PASS' if not bad else 'FAIL'}|{'; '.join(bad)}", flush=True)
    if ARGS[0] == "base":                                                   # all accounts with money for exactly two tries, settings in use (or the adopted table: base 0=2 ...)
        FIT = pickle.load(open(f"{S_}/tt_fit.pkl", "rb"))
        use = dict(x.split("=") for x in ARGS[1:])
        K = {n: use.get(str(i), "now") for i, n in enumerate(NM)}
        r = many(yearjob, [(n, K[n], q, sd, "66", False) for n in NM for q in N.POOLS for sd in range(2071, 2077)])
        for n in NM:
            o = [np.concatenate([r[n, K[n], q, sd, "66", False] for sd in range(2071, 2077)]) for q in N.POOLS]
            f = lambda g: " / ".join(g(x) for x in o)
            t = lambda x: x[x[:, 1] <= 365]
            print(f"| {n} | {K[n]} | ${ACC[n][2] - .5:,.0f} | {f(lambda x: f'{100 * len(t(x)) / len(x):.0f}%')} | {f(lambda x: f'{100 * np.mean(x[:, 1] <= 60):.0f}%')} | {f(lambda x: f'{100 * np.mean(x[:, 1] <= 90):.0f}%')} | {f(lambda x: f'{np.median(t(x)[:, 1]):.0f}')} | {f(lambda x: f'${np.median(t(x)[:, 2]):,.0f}')} | {f(lambda x: f'${x[:, 0].mean():,.0f}')} |", flush=True)
