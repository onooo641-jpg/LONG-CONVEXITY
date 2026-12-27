"""CFDALL10 (docs/PREREG_CFDALL10_20261227.md): COSTLIM=1 uv run python -u -m scripts.cfdall10_20261227 check | fit K.. | iid K.. | s1 K.. | s2 K ARM   (K = place in the list of accounts)
Version 1 (before correction 3) is scripts/cfdall10_v1_20261227.py."""
import inspect
import itertools
import multiprocessing as mp
import os
import pickle
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

N, R, X, sub = C.N, C.R, C.X, C.sub
DAY, H, WD = N.DAY, .002, 1.4
TG = (2, 3, 4, 5, 6, 8)
OPT = [None]                                                                # (rules, mode)
PKD = "/tmp/claude-0/s/310140017339/scratchpad/all10b_{}.pkl"
COUNT = {"Blueberry Prime 10K": ("profit", 3), "FXIFY Pay Later 200K 10K": ("profit", 7), "Audacity Ability One 10K": ("best", 18), "WSFunded Ultra 10K": ("trade", 4)}


def limits(F, a):
    """largest risk in use now: per challenge phase, funded, funded below the start"""
    base = F.risk[0] * a.er
    ch = [max(a.tab[k]) if a.tab else base * (a.ph2 if k else 1.) for k in range(len(F.evals))]
    f = F.risk[1] * a.rf
    norm = f * max(1., a.rf2 if a.rf2 != 1 else 1.)
    return ch, max(norm, norm * (a.g2[1] if a.g2 else 1.), f * a.rf0), norm


def acts(top):
    return [(0., 8)] + [(top * z, t) for z in (.25, .4, .55, .7, .85, 1.) for t in TG]


def grid(lo, top=.18):
    return np.round(np.arange(lo, top + H / 2, H), 4)


def nextc(kind, c, w):
    """the counter after a day of part w: days still needed, or the best day so far in 1% steps"""
    return max(c, w) if kind == "best" else max(c - w, 0)


def partof(kind, x, traded):
    if kind == "best":
        return np.clip(np.ceil(x / .01 - 1e-9), 0, 18).astype(int)
    return np.where(traded, 1, 0) * np.ones(np.shape(x), int) if kind == "trade" else (x >= .005).astype(int) if kind == "profit" else np.zeros(np.shape(x), int)


def table(F, a, A, lo, daily, target, lev, kind=""):
    """transition tables of one phase: [clean][action, from, to], split in profitable days and the rest, chance to fail and to pass"""
    p, K = N.load(), F.size
    T, r = p["t"]["66"], p["real"]
    d = r.day.astype(str).to_numpy()
    m = (d >= "2016-01-01") & (d < "2024-01-01")
    if F.skip:
        m &= ~p["skip"][:len(d)]
    ef = np.asarray(p["eff"])[:len(d)] >= .5
    fr, G = p["FRAC"] + (a.com + F.com) / 29919.25, grid(lo, .38 if kind == "best" else .18)
    n = len(G)
    P, fl, tp = np.zeros(({"best": 19, "": 1}.get(kind, 2), 2, len(A), n, n), np.float32), np.zeros((2, len(A), n)), np.zeros((2, len(A), n))
    for c in (0, 1):
        k = np.flatnonzero(m & (ef == bool(c)))
        Sx, PX, PT, MF, MA = (np.asarray(T[x])[k] for x in ("S", "px", "pts", "mfe", "mae"))
        for i, (rk, t) in enumerate(A):
            u = np.minimum(rk / Sx, lev / PX)
            cost = u * fr * PX
            hit = MF >= t * Sx
            x = np.where(hit, t * Sx, PT) * u - cost
            worst = np.maximum(-x, np.where(hit, 0., MA * u + cost))
            nb = G[:, None] + x[None]
            dead = (G[:, None] - worst[None] <= lo + 1e-9) | (worst[None] >= daily * (1 + (G if F.daybal else 0 * G))[:, None])
            win = np.zeros_like(dead) if target is None else ((nb >= target - 1e-9) | (G[:, None] + (np.minimum(MF, t * Sx) * u - cost)[None] >= target - 1e-9)) & ~dead
            fl[c, i], tp[c, i] = dead.mean(1), win.mean(1)
            g = np.clip((nb - lo) / H, 0, n - 1 - 1e-9)
            j = g.astype(int)
            row = np.repeat(np.arange(n), x.size) * n
            wp = partof(kind, x, rk > 0)
            for w in np.unique(wp):
                part = (wp == w)[None]
                live = (~(dead | win) & part) / x.size
                P[w, c, i] = (np.bincount(row + j.ravel(), ((1 - g + j) * live).ravel(), n * n) + np.bincount(row + j.ravel() + 1, ((g - j) * live).ravel(), n * n)).reshape(n, n)
    s = np.mean(ef[m])
    return dict(P=P, fl=fl, tp=tp, G=G, A=A, w=(1 - s, s), z=np.array([a_[0] for a_ in A]) == 0, skipday=np.mean(m) / np.mean((d >= "2016-01-01") & (d < "2024-01-01")))


def shape(F, name):
    """calendar of the funded account in working days"""
    wd = lambda x: int(round(x * 5 / 7))
    kind, need = COUNT.get(name, ("", 0))
    left0, left1 = wd(F.every if F.first < 0 else F.first), wd(F.every)
    if F.qdays:
        left0 = left1 = 0
    return left0, left1, kind, need


def solve(name, F, a, phi):
    ch, top, norm = limits(F, a)
    lev = a.lv or F.lev
    L0, L1, kind, need = shape(F, name)
    ev = [table(F, a, acts(r), -dd, dl, t + .0005, lev[0], "profit" if pd else "") for r, (t, dl, dd, _, pd) in zip(ch, F.evals)]
    fu = table(F, a, acts(top), -F.dd, F.daily, None, lev[1], kind)
    lock = table(F, a, acts(top), 0., F.daily, None, lev[1], kind) if F.trail else None   # FXIFY after a payout: the floor is the start, the account restarts at its buffer
    Lm, two = max(L0, L1), bool(F.refund or F.reset or F.trail)
    K, step = F.size, WD / fu["skipday"]
    least = max(a.m, F.minpay, F.thr if F.qdays else 0.)
    tb, nv, c0, nc = [fu, lock or fu], 2 if two else 1, 0 if kind == "best" else need, need + 1
    f0 = np.array([-F.fee * phi, 0.])                                       # a new challenge: dollars, days
    Vf = [np.zeros((Lm + 1, len(tb[v]["G"]), nc, 2)) for v in range(nv)]    # the last axis: dollars, days
    Vc = [np.zeros((len(e["G"]), f[4] + 1, 2)) for e, f in zip(ev, F.evals)]
    Pf = [np.zeros((Lm + 1, nc, 2, len(tb[v]["G"])), np.int16) for v in range(nv)]
    Pc = [None] * len(ev)
    ma = [np.where((np.array([x[0] for x in t_["A"]])[:, None] > norm * 1.0001) & (t_["G"][None] < -1e-9), -1e9, 0.) for t_ in tb]
    at = lambda V, G, b: np.array([np.interp(b, G, V[:, k]) for k in (0, 1)])
    rho, old = 1., None

    def best(t_, V, kd, fail, ok=None, mask=0.):
        """V = next day's values (balance, counter, 2); returns today's and the choices (counter, clean, balance)"""
        n, na, m = len(t_["G"]), len(t_["A"]), V.shape[1]
        U = V.reshape(n, -1).astype(np.float32)
        pr = [(p_.reshape(-1, n) @ U).reshape(2, na, n, m, 2) for p_ in t_["P"]]
        val, ks = np.empty_like(V), np.empty((m, 2, n), int)
        for c in range(m):
            q = sum(x[:, :, :, nextc(kd, c, w)] for w, x in enumerate(pr)) + t_["fl"][..., None] * fail
            if ok is not None:
                q = q + t_["tp"][..., None] * (ok + np.array([0., max(c - 1, 0) * WD / .4]))    # days still needed after the target: about 40% of days count
            s = q[..., 0] - rho * q[..., 1] + mask
            k = s.argmax(1)
            g = np.take_along_axis(q, k[:, None, :, None], 1)[:, 0]
            val[:, c], ks[c] = t_["w"][0] * g[0] + t_["w"][1] * g[1] + np.array([0., step]), k
        return val, ks

    for it in range(400):
        for v in range(nv):
            t_, G = tb[v], tb[v]["G"]
            fail = f0 if not (F.reset and v == 0) else np.array([-F.reset * phi, F.wait[0] * WD]) + at(Vf[1][L0][:, c0], tb[1]["G"], 0.)
            x = G - F.buffer
            nxt = 1 if two and not F.reset else v
            back = at(Vf[nxt][L1][:, c0], tb[nxt]["G"], F.buffer)
            got = (np.where(x >= F.hi[0], F.hi[1], F.split) if F.hi else F.split) * x * K
            got = got - np.where(got < 500, 15., 0.)
            pay = np.stack([got + (F.fee if F.refund and v == 0 else 0.) + back[0], np.full(len(G), F.proc[0] * WD) + back[1]], 1)
            for L in range(Lm + 1):
                val, k = best(t_, Vf[v][max(L - 1, 0)], kind, fail, None, ma[v])
                if L == 0:
                    for c in range(nc):
                        can = (x >= least + 1e-9) & ((c * .01 <= F.cons * G + 1e-9) if kind == "best" else c == 0)
                        val[can, c] = pay[can]
                Vf[v][L], Pf[v][L] = val, k
        for ph in range(len(ev) - 1, -1, -1):
            nx = at(Vf[0][L0][:, c0], tb[0]["G"], 0.) + np.array([-F.act * phi, F.wait[0] * WD]) if ph == len(ev) - 1 else at(Vc[ph + 1][:, -1], ev[ph + 1]["G"], 0.) + np.array([0., F.pwait[0] * WD])
            for _ in range(3):
                Vc[ph], Pc[ph] = best(ev[ph], Vc[ph], "profit", f0, nx)
        s0 = at(Vc[0][:, -1], ev[0]["G"], 0.)
        new = s0[0] / max(s0[1], 1.)                                        # the loop ends with the next fee, so it is in s0 already
        if it > 25 and abs(new - rho) < 2e-4 * max(1., abs(rho)) and old is not None and abs(s0[1] - old) < 1e-3 * s0[1]:
            rho = new
            break
        rho, old = (new if it > 8 else rho), s0[1]
    return dict(rho=rho, it=it, ch=[(e["G"][0], e["A"], q, t[0] + .0005) for e, q, t in zip(ev, Pc, F.evals)], fu=[(t_["G"][0], t_["A"], q) for t_, q in zip(tb, Pf)], L=(L0, L1), kind=kind, need=need, two=two, phi=phi)


def look(lo, A, k, b):
    return A[k[int(np.clip(np.floor((b - lo) / H + 1e-6), 1, len(k) - 1))]]


def rule(F, funded, ph, bal, clean, due, t0, npay, used, days, pd, best=0.):
    """(risk, target) for today, or None = today's plan decides"""
    o = OPT[0][0].get(F.fee)
    if o is None:
        return None
    b = bal / F.size
    if not funded:
        lo, A, k, tg = o["ch"][ph]
        return None if b >= tg - 1e-9 else look(lo, A, k[max(0, F.evals[ph][4] - pd), clean], b)
    v = 0 if not o["two"] else int(used) if F.reset else int(npay > 0)
    lo, A, q = o["fu"][v]
    left = 0 if F.qdays else o["L"][npay > 0] if due is None else max(0, int(np.ceil((due - t0) / DAY * 5 / 7)))
    c = max(0, o["need"] - (days if o["kind"] == "trade" else pd)) if o["need"] else 0
    if F.cons:                                                              # the best day of the cycle, 1% steps rounded up
        c = int(partof("best", np.float64(best / F.size), True))
        if left == 0 and best > F.cons * bal and c * .01 <= F.cons * b:
            c = min(c + 1, 18)
    return look(lo, A, q[min(left, q.shape[0] - 1), c, clean], b)


def isnew(funded, ever):
    """mode a: after the first payout; b: also every challenge; c: everywhere"""
    return OPT[0] is not None and (ever or OPT[0][1] == "c" or OPT[0][1] == "b" and not funded)


s = sub(inspect.getsource(R.run), 'def run(path, F, a, edge="66"):', 'def run_z(path, F, a, edge="66"):')
if C.COSTLIM:
    s = sub(s, "q * MAE[i], q * MFE[i]", "q * MAE[i] + cost, q * MFE[i]")
s = sub(s, "        if funded and bal - F.buffer * K - kept >= (a.g2[2]", "        ork = rule(F, funded, ph, bal, int(p[\"eff\"][i] >= .5), due, t0, npay, used, days, pd, best) if isnew(funded, ever) else None\n        if ork is None and funded and bal - F.buffer * K - kept >= (a.g2[2]")
s = sub(s, "        if funded and (a.cf and p[\"eff\"][i] < a.cf or ever and a.cf2 and p[\"eff\"][i] < a.cf2):\n", "        if funded and (not ork[0] if ork else a.cf and p[\"eff\"][i] < a.cf or ever and a.cf2 and p[\"eff\"][i] < a.cf2):\n")
s = sub(s, "            if a.ask and opn and not F.qdays", "            if (a.ask or ork) and opn and not F.qdays")
s = sub(s, "        if not funded and a.tab:\n", "        if ork:\n            rk = ork[0]\n            if not rk and not tiny:\n                continue\n        elif not funded and a.tab:\n")
s = sub(s, "            net = q * PTS[i] * (1 + nw[i]) - cost", "            net = (net + cost) * (1 + nw[i]) - cost")
s = sub(s, "        if funded and i in nw and net > 0:\n", "        if ork and ork[0] and not tiny and MFE[i] >= ork[1] * S[i]:\n            net, mfe, mae = ork[1] * S[i] * q - cost, ork[1] * S[i] * q, min(mae, S[i] * q + cost)\n        if funded and i in nw and net > 0:\n")
R.__dict__.update(rule=rule, isnew=isnew)
exec(s, R.__dict__)


def iid(j):
    """the calculation's own loop on random draws"""
    name, phi = j
    F, a = ARM[name]
    o = POL[(name, phi, F.fee)]
    p, K = N.load(), F.size
    T = p["t"]["66"]
    d = p["real"].day.astype(str).to_numpy()
    m = (d >= "2016-01-01") & (d < "2024-01-01")
    share = m.sum()
    if F.skip:
        m &= ~p["skip"][:len(d)]
    step = WD * share / m.sum()
    m = np.flatnonzero(m)
    ef, fr, lev = np.asarray(p["eff"])[:len(d)] >= .5, p["FRAC"] + (a.com + F.com) / 29919.25, a.lv or F.lev
    least = max(a.m, F.minpay, F.thr if F.qdays else 0.)
    OPT[0] = ({F.fee: o}, "c")
    rng = np.random.default_rng(7)
    c0 = 0 if o["kind"] == "best" else o["need"]
    cn = F.evals[0][4]
    ph, last, bal, left, need, npay, used, cash, t, paid = 0, len(F.evals), 0., 0, 0, 0, False, -F.fee * phi, 0., 0
    for i in m[rng.integers(0, len(m), 150000)]:
        t += step
        fund = ph == last
        q = None
        if fund:
            v = 0 if not o["two"] else int(used) if F.reset else int(npay > 0)
            lo, A, tb = o["fu"][v]
            rk, tg = look(lo, A, tb[left, need, int(ef[i])], bal)
        else:
            lo, A, tb, goal = o["ch"][ph]
            rk, tg = look(lo, A, tb[cn, int(ef[i])], bal)
        x = 0.
        if rk:
            u = min(rk / T["S"][i], lev[fund] / T["px"][i])
            cost = u * fr * T["px"][i]
            hit = T["mfe"][i] >= tg * T["S"][i]
            x = (tg * T["S"][i] if hit else T["pts"][i]) * u - cost
            won = not fund and bal + min(T["mfe"][i], tg * T["S"][i]) * u - cost >= goal - 1e-9
            mae = max(-x, 0. if hit or won else T["mae"][i] * u + cost)
            daily = F.daily if fund else F.evals[ph][1]
            if bal - mae <= lo or mae >= daily * (1 + (bal if F.daybal else 0)):
                if fund and F.reset and not used:
                    used, bal, left, need, npay = True, 0., o["L"][0], c0, 0
                    cash -= F.reset * phi
                    t += F.wait[0] * WD
                else:
                    cash -= F.fee * phi
                    ph, bal, npay, used, cn = 0, 0., 0, False, F.evals[0][4]
                continue
            bal = goal if won else bal + x
        if not fund:
            cn = max(0, cn - int(x >= .005 or bool(rk) and won))
            if bal >= goal - 1e-9:
                ph, bal = ph + 1, 0.
                t += (F.wait if ph == last else F.pwait)[0] * WD + cn * WD / .4
                cn = F.evals[ph][4] if ph < last else 0
                if ph == last:
                    left, need, npay = o["L"][0], c0, 0
                    cash -= F.act * phi
            continue
        left = max(0, left - 1)
        need = nextc(o["kind"], need, int(partof(o["kind"], np.float64(x), rk > 0)))
        if left == 0 and (need * .01 <= F.cons * bal + 1e-9 if o["kind"] == "best" else need == 0) and bal - F.buffer >= least:
            y = bal - F.buffer
            got = (F.hi[1] if F.hi and y >= F.hi[0] else F.split) * y * K
            cash += got - 15. * (got < 500) + (F.fee if F.refund and not npay else 0.)
            npay, paid, bal, left, need = npay + 1, paid + 1, F.buffer, o["L"][1], c0
            t += F.proc[0] * WD
    return j, cash / t, o["rho"], paid


def job(j):
    g, name, z, e, q, sd = j
    F, a = ARM[name]
    OPT[0] = None if g is None else ({f.fee: POL[(name, g[0], f.fee)] for f in (F, *F.up[1:])}, g[1])
    a = C.ends(F, a, z)
    return j, np.array([N.stats(R.run_z(p, F, a, e)) for p in N.paths(q, sd)])


def pool(f, jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(f, jobs, chunksize=1))


def fit1(j):
    name, phi, fee = j
    F, a = ARM[name]
    G = {f.fee: f for f in (F, *F.up[1:])}[fee]
    return j, solve(name, G, a, phi)


day = lambda x: np.minimum(x[:, 2], 365).mean()
show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} mean {day(o):5.1f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):4.0f} mean {o[:, 3].mean():4.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%}"
ARMS = [(phi, m) for phi in (1, 2) for m in "abc"]


def gains(o, w):
    return w[:, 0].mean() / o[:, 0].mean() - 1, day(w) - day(o), w[:, 3].mean() / o[:, 3].mean() - 1


if __name__ == "__main__":
    R.load()
    ARM = {k: v for k, v in C.arms().items() if k != C.FP}
    NM, POL = list(ARM), {}
    pick = [NM[int(k)] for k in ARGS[1:] if k.isdigit() and int(k) < 10] or [x for x in NM if x != "Blueberry Flex 10K"]
    if ARGS[0] == "check":
        for n in NM:
            F, a = ARM[n]
            for q in N.POOLS:
                for p in N.paths(q, 1, 25):
                    w = C.World(p, F, a, "66", None)
                    assert np.allclose(N.stats(w.run()), N.stats(R.run_z(p, F, a, "66")), equal_nan=True), n
        print("rule off equals the plan on 50 histories at each of the ten accounts")
    if ARGS[0] == "fit":
        for (n, phi, fee), o in pool(fit1, [(n, phi, f.fee) for n in pick for phi in (1, 2) for f in (ARM[n][0], *ARM[n][0].up[1:])]).items():
            pickle.dump(o, open(PKD.format(f"{NM.index(n)}_{phi}_{fee:g}"), "wb"))
            print(f"{n:28s} fee x{phi} (${fee:g}) {o['rho']:6.2f} dollars a day, rounds {o['it']}")
    if ARGS[0] in ("iid", "s1", "s2"):
        if ARGS[0] == "s2":
            pick = [NM[int(ARGS[1])]]
        for n in pick:
            for phi in (1, 2):
                for f in (ARM[n][0], *ARM[n][0].up[1:]):
                    POL[(n, phi, f.fee)] = pickle.load(open(PKD.format(f"{NM.index(n)}_{phi}_{f.fee:g}"), "rb"))
    if ARGS[0] == "iid":
        with mp.get_context("fork").Pool(4) as p:
            for (n, phi), r, c, k in p.imap(iid, [(n, phi) for n in pick for phi in (1, 2)]):
                print(f"{n:28s} fee x{phi}: random draws {r:6.2f}, calculated {c:6.2f}, payouts {k} {'ok' if .85 * c <= r <= 1.25 * c else 'NO VERDICT'}")
    if ARGS[0] == "s1":
        r = pool(job, [(g, n, 0, "66", "16-23", x) for n in pick for g in [None, *ARMS] for x in (1603, 1604)])
        for n in pick:
            al = lambda g: np.concatenate([r[(g, n, 0, "66", "16-23", x)] for x in (1603, 1604)])
            o, ok = al(None), []
            print(f"\n{n}\n  plan     ", show(o))
            for g in ARMS:
                w = al(g)
                pr, dd, ca = gains(o, w)
                bad = X.worse(o, w) + (["profit"] if pr < 0 else []) + ([] if pr >= .05 or dd <= -3 or ca <= -.05 else ["no gain"])
                print(f"  x{g[0]} {g[1]}     ", show(w), f"| {pr:+.1%} {dd:+.1f} days cash {ca:+.1%}", bad or "ok")
                ok += [] if bad else [(pr, g)]
            print("  PICK", f"{max(ok)[1][0]}{max(ok)[1][1]}" if ok else "none", flush=True)
    if ARGS[0] == "s2":
        n, g, SS, fail, tot = pick[0], (int(ARGS[2][0]), ARGS[2][1]), range(1615, 1619), [], []
        r = pool(job, [(k, n, z, e, q, x) for k in (None, g) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for x in SS])
        for z, q, e in itertools.product((0, 1), N.POOLS, ("66", "full", "bad")):
            o, w = (np.concatenate([r[(k, n, z, e, q, x)] for x in SS]) for k in (None, g))
            pr, dd, ca = gains(o, w)
            bad = X.worse(o, w) + (["profit"] if pr < 0 else []) if e == "66" else ["profit"] if pr < -.01 else []
            fail += bad
            tot += [(pr, dd, ca)] if e == "66" else []
            print(q, ("slow", "quick")[z], e.ljust(4), "now", show(o), "\n".ljust(17), "new", show(w), f"| {pr:+.1%} {dd:+.1f} days cash {ca:+.1%}", bad or "ok")
        pr, dd, ca = np.mean(tot, 0)
        fail += [] if pr >= .03 or dd <= -2 or ca <= -.03 else ["no gain"]
        print(n, g, f"average {pr:+.1%} {dd:+.1f} days cash {ca:+.1%}", "FAIL " + ", ".join(sorted(set(fail))) if fail else "PASS")
