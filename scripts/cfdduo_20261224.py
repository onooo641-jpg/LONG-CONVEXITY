"""CFDDUO (docs/PREREG_CFDDUO_20261224.md): one Lucid Flex 50K with Z next to the small-start CFD plan (DUO=check | B), and two new CFD firms priced (DUO=A).

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv DUO=B uv run python -u -m scripts.cfdduo_20261224
"""
import datetime as dt
import multiprocessing as mp
import os
import pickle

import numpy as np
import pandas as pd

import scripts.budget_z_20261208 as Z
import scripts.firmfit_20261208 as FF
import scripts.cfdlean_20261224 as E

W, C, G, A = E.W, E.C, E.G, E.A
CROSS = 49.0
ZB = {}


def zbook():
    """Z at $1,300 as Lucid sees it, grouped by calendar week."""
    t = pickle.load(open("data/cache/futlock_books.pkl", "rb"))["Z"].drop_duplicates("trading_date")
    t = FF.M.capped(FF.C850.recost(t, "A") if hasattr(FF, "C850") else Z.C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True)
    ZB["t"] = t
    wk = np.array([C.FP.week(d) for d in t.trading_date])
    ZB["ix"] = {w: np.where(wk == w)[0] for w in set(wk)}


def zlay(path):
    """Z's trades of the same source weeks as the CFD history, moved by the same number of days."""
    i, sh = path
    day = G["real"].day.to_numpy()
    seen = dict.fromkeys((C.FP.week(day[a]), int(s)) for a, s in zip(i, sh))
    ix = [(k, s) for w, s in seen for k in ZB["ix"].get(w, ())]
    x = ZB["t"].iloc[[k for k, _ in ix]].reset_index(drop=True)
    s = pd.to_timedelta([s for _, s in ix], unit="D")
    x = x.assign(entry_ts=x.entry_ts + s, exit_ts=x.exit_ts + s, trading_date=[a + dt.timedelta(b) for a, (_, b) in zip(x.trading_date, ix)])
    return x.sort_values("exit_ts").reset_index(drop=True)


class Lucid:
    """One account slot from a given day: dated cash flows (fees, resets, payouts, live phase), re-bought after a loss."""

    def __init__(self, path):
        self.t, self.c = zlay(path), {}

    def flows(self, d):
        if d not in self.c:
            s0 = pd.Timestamp(d, tz=self.t.entry_ts.dt.tz) - pd.Timedelta(hours=8)
            try:
                r = Z.plan_from([self.t[self.t.entry_ts > s0].reset_index(drop=True)], s0)
                r = r[r.delta != 0].sort_values("ts", kind="mergesort")
                self.c[d] = [(a.date(), float(v)) for a, v in zip(r.ts, r.delta)]
            except ValueError:
                self.c[d] = []
        return self.c[d]


def cjob(j):
    q, h = j
    d0 = dt.date.fromisoformat(C.LO)
    f = Lucid(G["paths"][q][h]).flows(d0)
    net = np.concatenate([[0.], np.cumsum([v for _, v in f])])
    y = (dt.date.fromisoformat(C.HI) - d0).days / 365.25
    pay = [k for k, (_, v) in enumerate(f) if v > 0]
    return q, net[-1] / y, (np.maximum.accumulate(np.maximum(net, 0)) - net).max(), (f[pay[0]][0] - d0).days if pay else np.nan, f[:6] if h == 0 else None


def check(p):
    import time
    t0 = time.time()
    r = p.map(cjob, [(q, h) for q in ("16-23", "24-26") for h in range(60)])
    for q in ("16-23", "24-26"):
        a = np.array([v[1:4] for v in r if v[0] == q], float)
        print(f"Lucid Flex 50K with Z, {q}, 60 histories: ${a[:, 0].mean():,.0f}/yr before CrossTrade and currency cost, losing {np.mean(a[:, 0] < 0):.0%}, cash {np.median(a[:, 1]):,.0f}, first payout {np.nanmedian(a[:, 2]):.0f} days", next(v[4] for v in r if v[0] == q and v[4]))
    print("seconds", round(time.time() - t0, 1))


def grow(lv, lu, cash0, v):
    """E.grow with the adopted plan (order a, reserve 2, full sizes from $10K, leftover rule) plus one Lucid slot."""
    z0 = E.first_size(cash0)
    t0 = dt.date.fromisoformat(C.LO)
    cash = low = cash0
    op, due, npay, y1 = [], [], 0, None
    slot, tried, bill = None, False, None                                 # Lucid: remaining cash flows

    def buy(k, z, d):
        nonlocal cash
        fee, act = W.F[k][1][z]
        ev, lost = lv.get(k, z, d)
        cash -= fee
        u, on = z / W.FULL[k], dt.date(2100, 1, 1)
        for t, a in ev:
            if a < 0:
                on = t
                due.append((t, -act))
            else:
                due.append((t + dt.timedelta(5), a * u * (1 - E.FM.FX)))
        op.append([k, z, lost, on if act else dt.date(2000, 1, 1), fee, act])

    def lucid(d):
        nonlocal cash, slot, tried, bill
        slot, tried, bill = list(lu.flows(d)), True, d + dt.timedelta(30)
        cash -= FIRST + CROSS
        if slot:                                                          # the engine books the first fee at the first event: give it back there
            slot[0] = (slot[0][0], slot[0][1] + FIRST)

    for d in lv.days:
        if (d - t0).days >= 730:
            break
        for e in [e for e in due if e[0] <= d]:
            cash += e[1]
            npay += e[1] > 0 and len(e) == 2
            due.remove(e)
        while slot and slot[0][0] <= d:
            t, a = slot.pop(0)
            if a > 0:
                due.append((t + dt.timedelta(5), a * (1 - E.FM.FX)) + (("lucid",) if v == "L3n" else ()))
            elif cash + a < 0:
                slot = None
            else:
                cash += a
        if slot is not None and bill and d >= bill:
            bill += dt.timedelta(30)
            if cash >= CROSS:
                cash -= CROSS
            else:
                slot = None
        op = [a for a in op if a[2] is None or a[2] >= d]
        owed = lambda: sum(a[5] for a in op if a[3] > d)
        if not npay:
            only = v == "L2" and (not tried or slot is not None or any(e[1] > 0 for e in due))
            if v == "L2" and not tried:
                lucid(d)
            if not only and not any(a[0] == "fpips" for a in op):
                z = [z for z, c in W.F["fpips"][1].items() if z <= z0 and sum(c) <= cash]
                if z:
                    buy("fpips", max(z), d)
            if not tried and (v == "L1" and cash >= 160 or v == "L1r" and cash >= 160 + W.F["fpips"][1][z0][0]):
                lucid(d)
        else:
            if not tried and v in ("L1", "L1r", "L3", "L3n") and cash - FIRST - CROSS >= 2 * sum(a[4] for a in op):
                lucid(d)
            for k in E.ORD["a"]:
                if any(a[0] == k for a in op):
                    continue
                if len(op) >= 1 + npay * {"U2": 2, "U9": 9}.get(v, 1):
                    break
                z = (z0 if k == "fpips" else W.FULL[k] if k in ("fin1", "flex") else 50) if cash < 1e4 else W.FULL[k]
                fee, act = W.F[k][1][z]
                if cash - fee - act - owed() >= 2 * sum(a[4] for a in op):
                    buy(k, z, d)
            if not tried and v == "L4" and len(op) == 4:
                lucid(d)
        low = min(low, cash)
        if y1 is None and (d - t0).days >= 365:
            y1 = cash - cash0
    return y1, cash - cash0, low


FIRST, VAR = 80., (None, "L1", "L1r", "L2", "L3", "L4") if os.environ.get("DUO") != "C" else (None, "U2", "U9", "L3n")


def gjob(j):
    q, h = j
    lv, lu = E.Lives(q, h, 1.), Lucid(G["paths"][q][h])
    if h < 3:
        for c in E.STARTS:
            assert np.allclose(grow(lv, lu, c, None)[:2], E.grow(lv, c, E.NOW[:4] + (True,))[:2]), (q, h, c)
    return j, [[grow(lv, lu, c, v) for c in E.STARTS] for v in VAR]


def part_b(p):
    for q in ("16-23", "24-26"):
        r = [v for _, v in sorted(p.imap_unordered(gjob, [(q, h) for h in range(200)], chunksize=2), key=lambda t: t[0][1])]
        a = np.array(r, float)
        b, y, z = np.mean(a[:, :, :, 1] < -.5 * np.array(E.STARTS), axis=0), np.median(a[:, :, :, 0], axis=0), np.median(a[:, :, :, 1], axis=0)
        E.show(f"{q}, +1, seed {os.environ.get('LEAN_SEED', 1)}", [v or "present" for v in VAR], (b, y, z))
        for i, c in enumerate(E.STARTS):
            ok = [k for k in range(len(VAR)) if y[k, i] >= y[0, i]]
            k = min(ok, key=lambda k: (b[k, i], -y[k, i]))
            print(f"  lowest big loss at ${c:,.0f}: {VAR[k] or 'present'}")


def part_a(p):
    X = A.X
    pl = lambda fee, e, f, **k: dict(size=1e5, fee=fee, evals=e, funded=f, **k)
    ever = {**X.fu(.04, .06, ("every", 14), split=.8), "min_pay": .01}
    ever2 = {**X.fu(.04, .10, ("every", 14), split=.8), "min_pay": .01}
    top = {**X.fu(.05, .10, ("every", 7), split=.8, cons=.30), "min_pay": .02}
    cd = {}
    for lev in (4, 8):
        cd[f"Evercrest 1-Step (sizing {lev})"] = (pl(479., [X.ev(.10, .04, .06, min_days=3)], ever, refund_after=4), lev, False)
        cd[f"Evercrest 2-Step Plus (sizing {lev})"] = (pl(779., [X.ev(t, .04, .10, min_days=3) for t in (.08, .05)], ever2, refund_after=4), lev, False)
        cd[f"TopTier Pro (sizing {lev})"] = (pl(499., [X.ev(t, .05, .10, min_days=3) for t in (.10, .05)], top), lev, True)
    ER, RF = (.01, .015, .02), (.005, .0075, .01, .0125)
    global CD
    CD = cd
    with mp.get_context("fork").Pool(4) as p:
        g = dict(p.imap_unordered(ajob, [(n, "16-23", e, f, 1., 60) for n in cd for e in ER for f in RF]))
        pick = {n: max(((e, f) for e in ER for f in RF), key=lambda k: g[(n, "16-23", *k, 1., 60)][:, 0].mean()) for n in cd}
        r = dict(p.imap_unordered(ajob, [(n, q, *pick[n], x, 200) for n in cd for q in ("16-23", "24-26") for x in (0., 1., 2.)]))
    print("plan | risk | 2024-26 +0 / +1 / +2 | losing | cash typical/bad | 2016-23 +0 / +1 / +2")
    for n in cd:
        s = lambda q, x: C.stat(r[(n, q, *pick[n], x, 200)])
        a, b = [s("24-26", x) for x in (0., 1., 2.)], [s("16-23", x) for x in (0., 1., 2.)]
        ok = a[1][0] >= 1e4 and a[1][0] >= 2 * a[1][3] and a[1][2] <= .10 and b[1][0] >= 0 and a[2][0] > 0
        print(f"  {n:36s} | {pick[n][0]:.2%}/{pick[n][1]:.2%} | " + " / ".join(f"{v[0]:,.0f}" for v in a) + f" | {a[1][2]:.1%} | {a[1][3]:,.0f}/{a[1][4]:,.0f} | " + " / ".join(f"{v[0]:,.0f}" for v in b), "| PASS" if ok else "| fail")


def ajob(j):
    n, q, er, rf, x, nh = j
    R, lev, skip = CD[n]
    R = E.copy.deepcopy(R)
    R["tlock"] = True
    te, tf, sk = C.frame(R, lev, er, x), C.frame(R, lev, rf, x), G["skip"] if skip else None
    return j, np.array([G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk))[:2] for p in G["paths"][q][:nh]])


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    A.Q.reset_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    zbook()
    if os.environ.get("LEAN_SEED"):
        old = np.random.default_rng
        np.random.default_rng = lambda s=None: old(int(os.environ["LEAN_SEED"]))
        C.lay_paths()
        np.random.default_rng = old
    with mp.get_context("fork").Pool(4) as p:
        {"check": check, "A": part_a, "B": part_b, "C": part_b}[os.environ.get("DUO", "check")](p)


if __name__ == "__main__":
    main()
