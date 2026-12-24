"""CFDPWP (docs/PREREG_CFDPWP_20261224.md): PipFarm Pay with Profits and Goat Pay Later.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdpwp_20261224
"""
import copy
import datetime as dt
import multiprocessing as mp

import numpy as np

import scripts.allfirms_20261223 as A
import scripts.cfddeep_firm_20261217 as FM

C, G, X = A.C, A.G, A.X
SIZE, FRAC = 1e5, C.FP.FRAC
TIERS = [(.02, .01, .90, .005), (.04, .02, .80, .010), (.06, .03, .70, .015), (.08, .04, .60, .020), (.10, .05, .50, .025)]   # funded max loss, daily, split, fee
USE = [(.02, .01, .01), (.04, .015, .02), (.06, .02, .03), (.08, .025, .04), (9., 9., 9.)]                                    # challenge use: max loss, risk, daily
PLANS = {"Classic 1-stage": ((.12,), 4, 0, 199., 259.), "Classic 2-stage": ((.09, .06), 3, 0, 149., 189.),
         "Endurance 1-stage": ((.12,), 3, 3, 149., 199.), "Endurance 2-stage": ((.08, .05), 3, 3, 99., 149.)}                 # targets, days, profitable days per payout, admission


def trades(path, risk, lev, extra):
    d, (i, sh) = G["real"], path
    q = np.minimum(risk * SIZE / d.S, lev * SIZE / d.px).to_numpy()
    cost = q * (FRAC * d.px.to_numpy() + extra)
    day = [a + dt.timedelta(int(s)) for a, s in zip(d.day.to_numpy()[i], sh)]
    return day, (q * d.pts.to_numpy() - cost)[i], (q * d.mae.to_numpy() + cost)[i], (q * d.mfe.to_numpy() - cost)[i], G["nz"][i]


def life(T, plan, start, floor_tier, rf, er):
    """One account bought before trade number `start`. T = challenge trades, funded trades at 1% risk. -> [(day, cash)], index of the losing trade or None."""
    tg, days, pdays, _, _ = PLANS[plan]
    day, net, mae, mfe, nz = T[0]
    st, bal, n, use_dd, use_day, i = 0, 0., 0, 0., 0., start
    while True:                                                           # challenge
        if i >= len(day):
            return [], None
        t = tg[st] * SIZE
        if bal >= t:                                                      # past the target, days missing: tiny trade
            n += 1
        else:
            if mae[i] >= .05 * SIZE or bal - mae[i] <= -.10 * SIZE:
                return [], i
            use_day, use_dd = max(use_day, mae[i] / SIZE), max(use_dd, (mae[i] - bal) / SIZE)
            need = t + .0005 * SIZE - bal
            bal += need if mfe[i] >= need else 0. if nz[i] and net[i] > 0 else net[i]
            use_day, use_dd = max(use_day, -net[i] / SIZE), max(use_dd, -bal / SIZE)
            n += 1
        i += 1
        if bal >= t and n >= days:
            st, bal, n = st + 1, 0., 0
            if st == len(tg):
                break
    k = next(j for j, u in enumerate(USE) if use_dd <= u[0] and er <= u[1] and use_day <= u[2])
    dd, dl, split, fee = TIERS[max(k, floor_tier)]
    s = min(rf, .8 * dl) / .01
    day, net, mae, mfe, nz = T[1]
    out, bal, n, pd, best, npay, cap, last = [], 0., 0, 0, 0., 0, .03, None
    while i < len(day):
        if n >= days and pd >= pdays and best <= .5 * bal and bal >= (max(fee, .01) + .01 if not npay else .01) * SIZE and (last is None or (day[i] - last).days >= 30):
            a = min(bal, cap * SIZE)
            out.append((day[i], split * (a - (0. if npay else fee * SIZE))))
            bal, n, pd, best, npay, cap, last = bal - a, 0, 0, 0., npay + 1, cap + .01, day[i]
        if s * mae[i] >= dl * SIZE or bal - s * mae[i] <= -dd * SIZE:
            return out, i
        v = 0. if nz[i] and net[i] > 0 else s * net[i]
        bal += v
        best, n, pd = max(best, v), n + 1, pd + (v >= .005 * SIZE)
        i += 1
    return out, None


def job(j):
    plan, q, er, rf, ft, x, nh, dear = j
    fee, o = PLANS[plan][4 if dear else 3], []
    for p in G["paths"][q][:nh]:
        T = trades(p, er, 8, x), trades(p, .01, 8, x)
        cash, i, first = [], 0, None
        while i is not None and i < len(T[0][0]):
            cash.append((T[0][0][i], -fee))
            ev, lost = life(T, plan, i, ft, rf, er)
            cash += ev
            i = None if lost is None else lost + 1
        c = np.cumsum([0.] + [a for _, a in sorted(cash, key=lambda e: e[0])])
        y = c[-1] / ((np.datetime64(C.HI) - np.datetime64(C.LO)).astype(int) / 365.25)
        pay = sorted(d for d, a in cash if a > 0)
        o.append((y * (1 - FM.FX) if y > 0 else y, (np.maximum.accumulate(np.maximum(c, 0)) - c).max(), (pay[0] - T[0][0][0]).days if pay else np.nan))
    return j, np.array(o)


def gjob(j):
    q, lev, er, rf, x, nh = j
    R = dict(size=SIZE, fee=5., activation=598., evals=[X.ev(.03, 1.0, .08, trail=True, lock=0.0)], tlock=True,
             funded={**X.fu(.03, .06, ("every", 14), split=.8 * .97, trail=True, lock=0.0, cons=.30), "float_cap": .02})
    R["evals"][0].update(min_pd=1, pd_pct=.005)
    te, tf = C.frame(R, lev, er, x), C.frame(R, lev, rf, x)
    return j, np.array([G["sim"](C.lay(tf, p), copy.deepcopy(R), C.LO, C.HI, te=C.lay(te, p))[:2] for p in G["paths"][q][:nh]])


def line(n, a, b, more=""):
    ok = a[1][0] >= 1e4 and a[1][0] >= 2 * a[1][3] and a[1][2] <= .10 and b[1][0] >= 0 and a[2][0] > 0
    print(f"  {n:58s} | " + " / ".join(f"{v[0]:,.0f}" for v in a) + f" | {a[1][2]:.1%} | {a[1][3]:,.0f}/{a[1][4]:,.0f} | " + " / ".join(f"{v[0]:,.0f}" for v in b), more, "| PASS" if ok else "| fail")


def main():
    C.setup()
    A.NZ = G["nz"]
    A.Q.reset_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    E1, RF = (.01, .015, .02), (.005, .0075, .01)
    P = ("16-23", "24-26")
    with mp.get_context("fork").Pool(4) as p:
        g = dict(p.imap_unordered(job, [(n, "16-23", e, f, t, 1., 60, False) for n in PLANS for e in E1 for f in RF for t in (0, 2, 4)]))
        pick = {n: max((k for k in g if k[0] == n), key=lambda k: g[k][:, 0].mean())[2:5] for n in PLANS}
        r = dict(p.imap_unordered(job, [(n, q, *pick[n], x, 200, d) for n in PLANS for q in P for x in (0., 1., 2.) for d in (False, True)]))
        h = dict(p.imap_unordered(gjob, [("16-23", v, e, f, 1., 60) for v in (4, 8) for e in E1 for f in RF]))
        gp = {v: max((k for k in h if k[1] == v), key=lambda k: h[k][:, 0].mean())[2:4] for v in (4, 8)}
        w = dict(p.imap_unordered(gjob, [(q, v, *gp[v], x, 200) for v in (4, 8) for q in P for x in (0., 1., 2.)]))
    print("plan, risk challenge/funded, lowest tier | 2024-26 +0 / +1 / +2 | losing | cash typical/bad | 2016-23 +0 / +1 / +2 | days to first payout")
    for n in PLANS:
        for d in (False, True):
            z = {q: [r[(n, q, *pick[n], x, 200, d)] for x in (0., 1., 2.)] for q in P}
            e, f, t = pick[n]
            line(f"PipFarm {n} ${PLANS[n][4 if d else 3]:.0f}, {e:.2%}/{f:.2%}, tier {t + 1}", *[[C.stat(v[:, :2]) for v in z[q]] for q in P[::-1]], f"| {np.nanmedian(z['24-26'][1][:, 2]):.0f}")
    for v in (4, 8):
        line(f"Goat Pay Later 100K, {gp[v][0]:.2%}/{gp[v][1]:.2%}, sizing {v}", *[[C.stat(w[(q, v, *gp[v], x, 200)]) for x in (0., 1., 2.)] for q in P[::-1]])


if __name__ == "__main__":
    main()
