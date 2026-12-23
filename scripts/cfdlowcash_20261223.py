"""CFDLOWCASH (docs/PREREG_CFDLOWCASH_20261223.md): ready CFD accounts at small sizes (LC=sizes) and small-start buying plans (LC=pick | confirm).

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv LC=sizes uv run python -u -m scripts.cfdlowcash_20261223
"""
import copy
import datetime as dt
import multiprocessing as mp
import os

import numpy as np

import scripts.allfirms_20261223 as A
import scripts.cfddeep_firm_20261217 as FM

C, G = A.C, A.G
E = 1.10
# key: account in allfirms.book(), {size: (fee, activation)}, minimum payout in $
F = {"fpips": ("FundingPips 1-Step Flex 100K", {10: (111, 0), 25: (255, 0), 50: (353, 0), 100: (666, 0)}, 500),
     "flex": ("Blueberry Flex 1-Step 100K", {10: (155, 0), 25: (330, 0), 50: (490, 0), 100: (835, 0)}, 100),
     "prime": ("Blueberry Prime 2-Step 100K", {10: (112, 0), 25: (206, 0), 50: (434, 0), 100: (893, 0)}, 100),
     "wsf": ("WSFunded Ultra 100K", {10: (79, 0), 25: (193, 0), 50: (299, 0), 100: (529, 0)}, 100),
     "bright": ("BrightFunded Bright 100K", {10: (87 * E, 0), 25: (187 * E, 0), 50: (277 * E, 0), 100: (477 * E, 0)}, 100),
     "ftmo": ("FTMO 2-Step Swing 100K", {10: (89 * E, 0), 25: (250 * E, 0), 50: (345 * E, 0), 100: (540 * E, 0)}, 100),
     "fxify": ("FXIFY Pay Later 200K", {50: (5, 345), 200: (5, 1029)}, 100),
     "fin1": ("Finotive 1-Phase 100K", {10: (110, 0), 25: (250, 0), 50: (450, 0), 100: (650, 0)}, 100)}
FULL = {k: max(v[1]) for k, v in F.items()}
CHEAP = ["fpips", "flex", "ftmo", "fxify", "wsf", "bright", "prime", "fin1"]
FAST = ["fpips", "fin1", "wsf", "prime", "flex", "bright", "ftmo", "fxify"]
OLD = ["fpips", "fxify", "fin1", "flex"]
SMALL = {"fpips": 50, "fxify": 50}
PLANS = {"P0 adopted": None, "P0x eight firms": None}
PLANS.update({f"B {n} {f:.0%} {'top-up' if t else 'one each'}": (o, f, t) for n, o in (("cheap", CHEAP), ("fast", FAST)) for f in (.15, .25, .40) for t in (0, 1)})
FIRST = [("fpips", 10), ("fpips", 25), ("fpips", 100), ("flex", 25), ("flex", 50), ("prime", 25), ("prime", 50), ("wsf", 25), ("wsf", 50), ("ftmo", 25), ("ftmo", 50),
         ("fxify", 50), ("fin1", 25), ("fin1", 50), ("bright", 50)]
PLANS.update({f"S {k} {z}K": (k, z) for k, z in FIRST})
STARTS = (500., 1000., 1500., 3000., 5000.)


def rules(k, z):
    """Rules at size z (thousands), expressed on the priced size: fee and minimum payout in shares of the account."""
    n, sizes, mn = F[k]
    R, lev, risk, skip = copy.deepcopy(BK[n])
    u = FULL[k] / z
    fee, act = sizes[z]
    R.update(fee=fee * u, tlock=True)
    R.pop("reset", None)
    if "activation" in R:
        R["activation"] = act * u
    R["funded"]["min_pay"] = max(R["funded"].get("min_pay", 0.), .01 if k == "fpips" else 0., mn / (z * 1000.))
    return R, lev, risk, skip


def frames(k, R, lev, risk, x):
    if k == "ftmo":
        G["nz"] = np.zeros(len(G["real"]), bool)
    o = C.frame(R, lev[1], risk[1], x), C.frame(R, lev[0], risk[0], x)
    G["nz"] = NZ
    return o


def sjob(j):
    k, z, q, x = j
    R, lev, risk, skip = rules(k, z)
    tf, te = frames(k, R, lev, risk, x)
    sk = G["skip"] if skip else None
    v = np.array([G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk))[:2] for p in G["paths"][q]])
    return j, C.stat(v * [z / FULL[k]] * 1)


def sizes(p):
    jobs = [(k, z, q, x) for k in F for z in F[k][1] for q, x in (("24-26", 0.), ("24-26", 1.), ("16-23", 1.))]
    r = dict(p.imap_unordered(sjob, jobs))
    print("account, size | fee (+ at pass) | 2024-26 $/yr +0 / +1 | losing +1 | cash typical / bad | $/yr / cash (+1) | share of full-size ratio | 2016-23 +1")
    for k in F:
        rt = lambda z: r[(k, z, "24-26", 1.)][0] / r[(k, z, "24-26", 1.)][3]
        for z, (fee, act) in F[k][1].items():
            a, b, c = r[(k, z, "24-26", 0.)], r[(k, z, "24-26", 1.)], r[(k, z, "16-23", 1.)]
            s = rt(z) / rt(FULL[k])
            print(f"  {F[k][0].rsplit(' ', 1)[0]:28s} {z:>3}K | {fee:,.0f}{f' + {act:,.0f}' if act else ''} | {a[0]:,.0f} / {b[0]:,.0f} | {b[2]:.0%} | {b[3]:,.0f} / {b[4]:,.0f} | {rt(z):.1f}x | {s:.0%}{' GOOD' if s >= .8 else ''} | {c[0]:,.0f}")


class Lives:
    """One history: what an account bought on a given day does, computed on demand (share of the priced size)."""

    def __init__(self, q, h, x):
        self.p, self.x, self.f, self.c = G["paths"][q][h], x, {}, {}
        i, sh = self.p
        self.days = sorted({a + dt.timedelta(int(s)) for a, s in zip(G["real"].day.to_numpy()[i], sh)})

    def get(self, k, z, d):
        m = (k, z if F[k][2] / (z * 1000.) > .01 else FULL[k])           # same outcome whenever the dollar minimum does not bind
        if m not in self.f:
            R, lev, risk, skip = rules(*m)
            tf, te = frames(k, R, lev, risk, self.x)
            sk = G["skip"] if skip else None
            self.f[m] = R, C.lay(tf, self.p, sk), C.lay(te, self.p, sk)
        if (m, d) not in self.c:
            R, tf, te = self.f[m]
            ev, lost = G["life"](tf, R, d.isoformat(), C.HI, te=te)
            day = lambda t: np.datetime64(t, "D").astype(object)
            self.c[(m, d)] = [(day(t), a) for t, a in ev[1:]], None if lost is None else day(lost)
        return self.c[(m, d)]


def grow(lv, cash0, plan):
    """Day by day -> own profit after 1 and 2 years, lowest cash."""
    t0 = dt.date.fromisoformat(C.LO)
    cash = low = cash0
    op, due, npay, y1 = [], [], 0, None                                   # open accounts: [firm, size, lost, activation day, fee, activation]

    def buy(k, z, d):
        nonlocal cash
        fee, act = F[k][1][z]
        ev, lost = lv.get(k, z, d)
        cash -= fee
        u, on = z / FULL[k], dt.date(2100, 1, 1)
        for t, a in ev:
            if a < 0:
                on = t
                due.append((t, -act))
            else:
                due.append((t + dt.timedelta(5), a * u * (1 - FM.FX)))
        op.append([k, z, lost, on if act else dt.date(2000, 1, 1), fee, act])

    for d in lv.days:
        if (d - t0).days >= 730:
            break
        for e in [e for e in due if e[0] <= d]:
            cash += e[1]
            npay += e[1] > 0
            due.remove(e)
        op = [o for o in op if o[2] is None or o[2] >= d]
        owed = lambda: sum(o[5] for o in op if o[3] > d)
        first = PLANS[plan] if plan[0] == "S" else None
        if first and not npay:
            if not op:
                z = [z for z, c in F[first[0]][1].items() if z <= first[1] and sum(c) <= cash]
                if z:
                    buy(first[0], max(z), d)
        elif PLANS[plan] is None or first:
            sm = {**SMALL, **({first[0]: first[1]} if first else {})}
            for k in ([first[0]] + [k for k in OLD if k != first[0]] if first else OLD) + (["prime", "wsf", "ftmo", "bright"] if "x" in plan.split()[0] else []):
                if any(o[0] == k for o in op):
                    continue
                if len(op) >= 1 + npay:
                    break
                z = sm.get(k, FULL[k]) if cash < 1e4 else FULL[k]
                fee, act = F[k][1][z]
                if cash - fee - act - owed() >= 2. * sum(o[4] for o in op):
                    buy(k, z, d)
        else:
            order, f, top = PLANS[plan]
            for k in order:
                have = sum(o[1] for o in op if o[0] == k)
                if have and not top:
                    continue
                free = cash - owed()
                z = [z for z, c in F[k][1].items() if z <= FULL[k] - have and sum(c) <= f * free]
                if z:
                    buy(k, max(z), d)
            if not op and not any(e[1] > 0 for e in due):
                c = [(sum(c), k, z) for k in order for z, c in F[k][1].items() if sum(c) <= cash]
                if c:
                    buy(*min(c)[1:], d)
        low = min(low, cash)
        if y1 is None and (d - t0).days >= 365:
            y1 = cash - cash0
    return y1, cash - cash0, low


def gjob(j):
    q, x, h, plans = j
    lv = Lives(q, h, x)
    return j, [[grow(lv, c, p) for c in STARTS] for p in plans]


def table(p, q, x, n, plans):
    r = [v for _, v in sorted(p.imap_unordered(gjob, [(q, x, h, plans) for h in range(n)], chunksize=2), key=lambda t: t[0][2])]
    a = np.array(r, float)                                                # history, plan, start, (y1, y2, low)
    print(f"\n{q}, +{x:.0f} point, {n} histories. Per start: big loss (down over half after 2y) | still down 1y / 2y | median profit 1y / 2y")
    for i, pl in enumerate(plans):
        print(f"  {pl}")
        for s, c in enumerate(STARTS):
            v = a[:, i, s]
            print(f"      ${c:>5,.0f}: {np.mean(v[:, 1] < -.5 * c):>4.0%} | {np.mean(v[:, 0] < 0):>4.0%} {np.mean(v[:, 1] < 0):>4.0%} | {np.median(v[:, 0]):>9,.0f} {np.median(v[:, 1]):>9,.0f}")
    big = np.mean(a[:, :, :, 1] < -.5 * np.array(STARTS), axis=0)
    k = slice(0, 4) if os.environ.get('LC') == 'first' else slice(1, 4)
    return big[:, k], np.median(a[:, :, k, 0], axis=0), np.median(a[:, :, k, 1], axis=0)


def main():
    global BK, NZ
    C.setup()
    NZ = G["nz"]
    A.Q.reset_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    BK = A.book()
    m = os.environ.get("LC", "sizes")
    if os.environ.get("LC_SEED"):                                         # Part 4: new shuffles of the same weeks
        old = np.random.default_rng
        np.random.default_rng = lambda s=None: old(int(os.environ["LC_SEED"]))
        C.lay_paths()
        np.random.default_rng = old
    if os.environ.get("LC_CODES"):                                        # information: discount codes on every purchase
        for k, q in (("fpips", .78), ("fxify", .8), ("flex", .7)):
            F[k] = (F[k][0], {z: (c[0] * (q if k != "fxify" else 1), c[1] * q) for z, c in F[k][1].items()}, F[k][2])
    with mp.get_context("fork").Pool(4) as p:
        if m == "sizes":
            return sizes(p)
        if m == "pick":
            pl = [k for k in PLANS if k[0] != "S"]
            big, y1, _ = table(p, "16-23", 1., int(os.environ.get("LC_N", 100)), pl)
            ok = [i for i in range(2, len(pl)) if (big[i] <= big[0] + 1e-9).all()]
            print("\nallowed:", [pl[i] for i in ok], "\nchosen:", pl[max(ok, key=lambda i: y1[i].mean())] if ok else "none (P0 stays)")
            return
        if m == "first":
            pl = ["P0 adopted"] + [k for k in PLANS if k[0] == "S"]
            b, y, _ = table(p, "16-23", 1., 200, pl)
            fine = lambda y, i, s: y[i, s] >= (.8 * y[0, s] if y[0, s] > 0 else y[0, s])
            pick = {}
            for s in range(4):
                ok = [i for i in range(1, len(pl)) if fine(y, i, s)]
                pick[s] = min(ok, key=lambda i: (b[i, s], -y[i, s])) if ok else 0
            b2, y2, _ = table(p, "24-26", 1., 200, pl)
            print()
            for s, i in pick.items():
                good = i and b[i, s] <= b[0, s] - .05 and b2[i, s] <= b2[0, s] and fine(y2, i, s)
                print(f"  start ${STARTS[s]:,.0f}: {pl[i]}: big loss {b[0, s]:.0%} -> {b[i, s]:.0%} (2016-23), {b2[0, s]:.0%} -> {b2[i, s]:.0%} (2024-26); 1y {y[0, s]:,.0f} -> {y[i, s]:,.0f}, {y2[0, s]:,.0f} -> {y2[i, s]:,.0f}: {'ADOPT' if good else 'keep P0'}")
            return
        pl = ["P0 adopted", os.environ["LC_PLAN"]]
        for q, x in (("24-26", 1.), ("16-23", 1.), ("24-26", 0.)):
            big, y1, y2 = table(p, q, x, 200, pl)
            if (q, x) == ("24-26", 1.):
                print("  GATE:", "ADOPT" if (big[1] <= big[0] + 1e-9).all() and (y1[1] >= 1.1 * y1[0]).all() and (y2[1] >= 1.1 * y2[0]).all() else "keep P0")


if __name__ == "__main__":
    main()
