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
import scripts.cfdall10_20261227 as Z

DAY, YEAR, WK = N.DAY, 261, 1.4                                             # working days in 365 days; calendar days per working day
S_ = os.environ.get("TT_DIR", "/tmp/claude-0/s/310140017339/scratchpad")
TOP = {"FundingPips 10K": (.0165, .0165), "Finotive 1-Phase 10K": (.024, .0165), "Blueberry Flex 10K": (.0075, .0075), "FXIFY Pay Later 200K 10K": (.015, .005)}
FPF = R.Firm(fee=77., evals=((.12, .02, .12, 0, 0),), daily=.02, dd=.12, split=.8, risk=(.01, .01), lev=(15.8, 15.84), every=14, size=1e4, wait=(4, 2), pwait=(1, 0), proc=(3, 1), arrive=(5, 2), news="2", minpay=.01, daybal=True)
FPA = R.Arm(er=1.4, rf=1.4, cf=.5, pause=.03, ask=True, st=1, nwait=True, m=.01, tab=((.014,) * 4 + (0.,) * 4,))

# the simulator of the other firms: trade cost inside the limits, a Blueberry account lost before the first payout is bought new (its $224 reset is over the budget),
# and `W.rule(...)` may set the risk until the first payout ever
s = sub(inspect.getsource(R.run), "q * MAE[i], q * MFE[i]", "q * MAE[i] + cost, q * MFE[i]")
s = sub(s, 'def run(path, F, a, edge="66"):', 'def run_t(path, F, a, edge="66", rule=None, lk=0., rx=1.):')
s = sub(s, "        tiny = funded and not F.qdays and tiny\n", "        if lk and funded and not ever and not F.qdays and t0 >= due and ready():      # part D: ask before trading\n            pay(t0)\n            done = N.wd_add(day, proc)\n            start = done + 1 if proc else -1\n            due = None if cyc else (done + F.every) * DAY + t0 % DAY\n            continue\n        tiny = funded and not F.qdays and tiny\n")
s = sub(s, "        q = min(rk * K / S[i], (a.lv", "        if funded and not ever and not tiny:\n            rk *= rx\n        q = min(rk * K / S[i], (a.lv")
s = sub(s, "        if funded and i in nw and net > 0:\n", "        net0 = net\n        if funded and i in nw and net > 0:\n")
s = sub(s, "        if not funded:\n            tg, daily, dd, md, mpd", "        if lk and funded and not ever and lk * K > bal - F.buffer * K:\n            net = N.lock(p, i, edge, q, lk * K + F.buffer * K - bal, cost, net, net0 <= 0, mfe)\n        if not funded:\n            tg, daily, dd, md, mpd")
s = sub(s, "        if funded and bal - F.buffer * K - kept >= (a.g2[2] if ahead else a.pause) * K and not ready():", "        if funded and bal - F.buffer * K - kept >= (a.g2[2] if ahead else min(a.pause, lk - .002) if lk and not ever else a.pause) * K and not ready():")
s = sub(s, "(funded or str(ph + 1) in a.rs", "(funded and ever or str(ph + 1) in a.rs")
s = sub(s, "        if funded and (a.cf and p[\"eff\"][i] < a.cf or", "        ork = rule(ph, bal / K, p[\"eff\"][i] >= .5, ev) if rule and not ever else None\n        if ork is not None and funded:\n            tiny0 = tiny\n        if funded and (not ork if ork is not None else a.cf and p[\"eff\"][i] < a.cf or")
s = sub(s, "        if not funded and a.tab:\n", "        if ork is not None:\n            rk = ork\n            if not rk and not tiny:\n                continue\n        elif not funded and a.tab:\n")
exec(s, R.__dict__)


def accounts():
    """name -> (firm for the calculation, settings, budget)"""
    v = {C.FP: (FPF, FPA)}
    v.update({n: x for n, x in C.arms().items() if n != C.FP})
    return {n: (F, a, 2 * (F.fee + F.act) + .5) for n, (F, a) in v.items()}


def money(e, budget):
    """events -> dollars and days up to the point where the budget is gone"""
    v, d = np.array([y for _, y in e[0]]), np.array([(m - e[2]) // DAY for m, _ in e[0]])
    z = np.flatnonzero(np.cumsum(v) < -budget)
    return (v[:z[0]], d[:z[0]]) if len(z) else (v, d)


def one(n, F, a, budget, p, edge="66", quick=False, rule=None, after=None, lk=0., rx=1., rq=False):
    if n == C.FP:
        b = replace(V[C.FP][1], er=after or .014, rf00=.014 * rx, cc=.5)
        if lk or rq:
            b = replace(b, L1=lk, rq=True, pause=min(.03, lk - .002) if lk else .03, p2=.03)
        if quick:
            b = replace(b, **N.QUICK)
        w = C.World(p, None, b, edge, None)
        w.first, w.rule = True, rule
        return w.run()
    return R.run_t(p, F, replace(a, end=1) if quick else a, edge, rule, lk, rx)


def contjob(j):
    n, sd = j
    F, a, b = ACC[n]
    out = []
    for p in N.paths("16-23", sd):
        v, d = money(one(n, F, a, b, p), b)
        k = np.flatnonzero(v > 0)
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


def search(A_, g, two=False, fund=False, free=False, seeds=3):
    """best table by coordinate steps from several starts: highest year-1 money, not slower and not less often paid than now (free = without that condition)"""
    now = g()
    ref, ch0, f0 = paidby(now), (now[1] <= 365).mean(), np.median(now[2][now[1] <= 365])
    top, step = A_.top[0], .001 if A_.top[0] < .02 else .002
    lv = np.array([0.] + [x for x in np.round(np.arange(.004, top + 1e-9, step), 4)] + ([top] if abs((top - .004) / step - round((top - .004) / step)) > 1e-6 else []))
    lf = np.array([x for x in np.round(np.arange(.004, A_.top[1] + 1e-9, .002), 4)] + [A_.r1])
    ng = A_.nr if two else 1
    base = (A_.r1, A_.r1, A_.a.pause, -2e-4, 0.)

    def full(tab):
        return tab if two else np.repeat(tab, A_.nr, 0)

    def score(tab, fu):
        o = g(full(tab), fu)
        if free:
            return o[0].mean()
        ok = o[1] <= 365
        f1 = np.median(o[2][ok]) if ok.any() else 0.
        return o[0].mean() - 2e4 * np.maximum(ref - .003 - paidby(o), 0).sum() - (20 * max(0., .95 * f0 - f1) if fund else 0.)

    mono = lambda tab: (np.diff(tab.reshape(-1, 4), axis=1) >= -1e-9).all()
    best = None
    rng = np.random.default_rng(1)
    for sd in range(seeds):
        T0 = np.repeat(np.sort(A_.tab.reshape(-1, 4), 1).reshape(1, A_.last, 8), ng, 0) if sd == 0 else np.sort(rng.choice(lv, (ng, A_.last, 2, 4)), -1).reshape(ng, A_.last, 8)
        fu, v = base, score(T0, base)
        for _ in range(6):
            v0 = v
            cells = [(a, b, c) for a in range(ng) for b in range(A_.last) for c in range(8)]
            for k in rng.permutation(len(cells)):
                a, b, c = cells[k]
                for x in lv:
                    for w in (1, 2, 4):                                     # one band, or this band and the next ones together
                        T = T0.copy()
                        e = min(c % 4 + w, 4) + c // 4 * 4
                        T[a, b, c:e] = x
                        if (T == T0).all() or not mono(T):
                            continue
                        y = score(T, fu)
                        if y > v + 1e-9:
                            T0, v = T, y
            if fund:
                for lo in lf:
                    for hi in lf[lf >= lo - 1e-9]:
                        for pz in (.01, .02, .03, .05, 9.):
                            y = score(T0, (lo, hi, pz, -2e-4, 0.))
                            if y > v + 1e-9:
                                fu, v = (float(lo), float(hi), pz, -2e-4, 0.), y
            if v < v0 + 1:
                break
        if best is None or v > best[0]:
            best = (v, T0, fu)
    return full(best[1]), best[2]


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
    g = Fast(A_, draws(A_.F, 20000, YEAR + 1), CONT[n])
    tab, fu = search(A_, g, two="2" in kind, fund="f" in kind, free="x" in kind)
    h = Fast(A_, draws(A_.F, 40000, YEAR + 1, 21), CONT[n])                  # judged on other draws
    return j, tab, fu, h(tab, fu)


def line(n, t, o, w):
    return f"   {t:30s} {txt(o)} | {o[0].mean() / w[0].mean() - 1:+6.1%} | paid by " + " ".join(f"{d}:{100 * v:.0f}" for d, v in zip(DD, paidby(o))) + f" | lowest difference {100 * (paidby(o) - paidby(w)).min():+.1f}"


DT = (60, 90, 120, 180, 270, 365)


def lockjob(j):
    n, arm, q, sd, e, z = j
    F, a, b = ACC[n]
    out = []
    for p in N.paths(q, sd):
        ev = one(n, F, a, b, p, e, z, None, arm[2] if len(arm) > 2 else None, *arm[:2], rq=arm == (0., 1., None, 1)) if len(arm) != 4 else one(n, F, a, b, p, e, z, None, None, 0., 1., True)
        v, d = money(ev, b)
        g = np.flatnonzero(v > 0)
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
