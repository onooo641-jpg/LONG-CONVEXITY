"""More profit from less capital (docs/PREREG_CFDLEAN_20261224.md). LEAN=A BrightFunded add-ons; B first-account risk; C buying order.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv LEAN=A uv run python -u -m scripts.cfdlean_20261224
"""
import copy
import datetime as dt
import itertools
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdlowcash_20261223 as W

A, C, G, FM = W.A, W.C, W.G, W.FM
STARTS = (500., 1000., 1500., 3000., 5000.)
FEE = 477 * 1.10
ADD = {"split90": .20, "weekly": .25, "nomin": .20, "refund": .15}


# ------------------------------------------------------------------ Part A
def ajob(j):
    combo, q, x = j
    R, lev, risk, _ = copy.deepcopy(W.BK["BrightFunded Bright 100K"])
    R.update(tlock=True, fee=FEE * (1 + sum(ADD[c] for c in combo)))
    if "split90" in combo:
        R["funded"]["split"] = .9
    if "weekly" in combo:
        R["funded"].update(mode=("every", 7), first=14)
    if "nomin" in combo:
        for e in R["evals"]:
            e.pop("min_pd", None)
    if "refund" in combo:
        R["refund_after"] = 1
    sp, tf, te, o, rw = R["funded"]["split"], C.frame(R, lev[1], risk[1], x), C.frame(R, lev[0], risk[0], x), [], 0
    for p in G["paths"][q]:
        ev = sorted(G["sim"](C.lay(tf, p), R, C.LO, C.HI, te=C.lay(te, p), events=True)[4], key=lambda e: e[0])
        cash, grown, done = [], 0., False
        for _, a in ev:
            if a < 0:
                grown, done = 0., False
            elif "refund" in combo and a != R["fee"] or "refund" not in combo:
                if not done and grown >= 1e4 - 1e-6:                      # the 10% was reached and paid out before this payout
                    a, done, rw = a + 1950 * sp, True, rw + 1
                grown += a / sp
            cash.append(a)
        s = np.concatenate([[0.], np.cumsum(cash)])
        y = s[-1] / ((np.datetime64(C.HI) - np.datetime64(C.LO)).astype(int) / 365.25)
        o.append((y * (1 - FM.FX) if y > 0 else y, max(0., (np.maximum.accumulate(np.maximum(s, 0)) - s).max())))
    return j, C.stat(np.array(o)), rw / len(o)


def part_a(p):
    cs = [c for n in range(5) for c in itertools.combinations(ADD, n)]
    r = {j: (s, w) for j, s, w in p.imap_unordered(ajob, [(c, q, x) for c in cs for q in ("16-23", "24-26") for x in (0., 1.)])}
    g = lambda c, q, x: r[(c, q, x)][0]
    print("add-ons (price) | 2016-23 +0 / +1, cash | 2024-26 +0 / +1, cash typical/bad, losing | rewards collected per history")
    for c in cs:
        a0, a1, b0, b1 = g(c, "16-23", 0.), g(c, "16-23", 1.), g(c, "24-26", 0.), g(c, "24-26", 1.)
        print(f"  {'+'.join(c) or 'plain':32s} +{sum(ADD[k] for k in c):.0%} | {a0[0]:,.0f} / {a1[0]:,.0f}, {a1[3]:,.0f} | {b0[0]:,.0f} / {b1[0]:,.0f}, {b1[3]:,.0f}/{b1[4]:,.0f}, {b1[2]:.1%} | {r[(c, '24-26', 1.)][1]:.2f}")
    ok = [c for c in cs if g(c, "16-23", 1.)[3] <= 1.1 * g((), "16-23", 1.)[3]]
    c = max(ok, key=lambda c: g(c, "16-23", 1.)[0])
    z = [g(c, "24-26", x)[0] / g((), "24-26", x)[0] for x in (0., 1.)] + [g(c, "24-26", x)[3] / g((), "24-26", x)[3] for x in (0., 1.)]
    print(f"chosen on 2016-23: {'+'.join(c) or 'plain'}; 2024-26 against plain: +0 {z[0]:.2f}x, +1 {z[1]:.2f}x, cash {z[2]:.2f}x / {z[3]:.2f}x ->", "ADOPT" if min(z[:2]) >= 1.05 and max(z[2:]) <= 1.1 else "keep plain")


# ------------------------------------------------------------------ Parts B and C
class Lives(W.Lives):
    """Adds the risk pair to the account's identity (None = present risk)."""

    def get(self, k, z, d, rk=None):
        m = (k, z if W.F[k][2] / (z * 1000.) > .01 else W.FULL[k], rk)
        if m not in self.f:
            R, lev, risk, skip = W.rules(*m[:2])
            tf, te = W.frames(k, R, lev, rk or risk, self.x)
            sk = G["skip"] if skip else None
            self.f[m] = R, C.lay(tf, self.p, sk), C.lay(te, self.p, sk)
        if (m, d) not in self.c:
            R, tf, te = self.f[m]
            ev, lost = G["life"](tf, R, d.isoformat(), C.HI, te=te)
            day = lambda t: np.datetime64(t, "D").astype(object)
            self.c[(m, d)] = [(day(t), a) for t, a in ev[1:]], None if lost is None else day(lost)
        return self.c[(m, d)]


ORD = {"a": ["fpips", "fxify", "fin1", "flex"], "b": ["fpips", "flex", "ftmo", "fin1", "wsf", "fxify", "prime", "bright"],
       "c": ["fpips", "fin1", "prime", "wsf", "flex", "bright", "fxify", "ftmo"], "d": ["fpips", "wsf", "flex", "fin1", "prime", "ftmo", "bright", "fxify"],
       "e": ["fpips", "fin1", "flex", "wsf", "prime", "ftmo", "bright", "fxify"]}
for _k in "bcde":
    ORD[_k + "-"] = [f for f in ORD[_k] if f != "wsf"]


def first_size(c0):
    return 10 if c0 < 1000 else 100 if c0 >= 5000 else 50


def grow(lv, cash0, plan):
    """plan = (order, reserve, cash for full sizes, risk before the first payout or None, spend leftovers on a smaller first account)."""
    o, res, sw, rk, left, *fx = plan
    fx = fx[0] if fx else None                                            # Part E variant
    z0 = first_size(cash0)
    small = {k: (W.FULL[k] if o == "a" and k in ("fin1", "flex") else 50) for k in ORD[o]}
    small["fpips"] = z0
    t0 = dt.date.fromisoformat(C.LO)
    cash = low = cash0
    op, due, npay, y1, wait = [], [], 0, None, []

    def early(d):
        """FXIFY's $5 challenge before the first payout: the largest size whose activation the cash covers."""
        nonlocal cash
        room = (cash - 5) / (3. if fx == "E1s" else 1.)
        z = [z for z, c in FX.items() if c <= room]
        if z:
            z = max(z)
            ev, lost = lv.get("fxify", z, d)
            cash -= 5
            wait.append([z, lost, ev[0][0] if ev and ev[0][1] < 0 else None, ev[1:]])

    def buy(k, z, d, r=None):
        nonlocal cash
        fee, act = W.F[k][1][z]
        ev, lost = lv.get(k, z, d, r)
        cash -= fee
        u, on = z / W.FULL[k], dt.date(2100, 1, 1)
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
        op = [a for a in op if a[2] is None or a[2] >= d]
        for w in wait[:]:                                                 # [size, lost on, passed on, payouts]
            if w[2] is not None and w[2] <= d:                            # passed: pay today or lose the pass
                wait.remove(w)
                if cash >= FX[w[0]]:
                    cash -= FX[w[0]]
                    due += [(t + dt.timedelta(5), a * w[0] / 200 * (1 - FM.FX)) for t, a in w[3]]
                    op.append(["fxify", w[0], w[1], dt.date(2000, 1, 1), 5, FX[w[0]]])
            elif w[1] is not None and w[1] < d:
                wait.remove(w)
        owed = lambda: sum(a[5] for a in op if a[3] > d)
        if not npay:
            if fx != "E3" and not any(a[0] == "fpips" for a in op):
                keep = FX[wait[0][0]] if fx == "E2" and wait else 0
                z = [z for z, c in W.F["fpips"][1].items() if (z == z0 or z < z0 and (left or z0 != 50)) and sum(c) + keep <= cash]
                if z:
                    buy("fpips", max(z), d, rk)
            if fx and not wait and not any(a[0] == "fxify" for a in op):
                early(d)
        else:
            for k in ORD[o]:
                if any(a[0] == k for a in op) or k == "fxify" and wait:
                    continue
                if len(op) >= 1 + npay:
                    break
                z = small[k] if cash < sw else W.FULL[k]
                fee, act = W.F[k][1][z]
                if cash - fee - act - owed() >= res * sum(a[4] for a in op):
                    buy(k, z, d)
        low = min(low, cash)
        if y1 is None and (d - t0).days >= 365:
            y1 = cash - cash0
    return y1, cash - cash0, low


def gjob(j):
    q, x, h, plans = j
    lv = Lives(q, h, x)
    return j, [[grow(lv, c, p) for c in STARTS] for p in plans]


def run(p, q, x, plans, n=200):
    r = [v for _, v in sorted(p.imap_unordered(gjob, [(q, x, h, plans) for h in range(n)], chunksize=2), key=lambda t: t[0][2])]
    a = np.array(r, float)
    return np.mean(a[:, :, :, 1] < -.5 * np.array(STARTS), axis=0), np.median(a[:, :, :, 0], axis=0), np.median(a[:, :, :, 1], axis=0)


def show(t, plans, r):
    print(f"\n{t}: big loss at $500/1,000/1,500/3,000/5,000 | median year 1 | median 2 years")
    for i, pl in enumerate(plans):
        print(f"  {str(pl):34s} " + "/".join(f"{v:.0%}" for v in r[0][i]) + " | " + " / ".join(f"{v:,.0f}" for v in r[1][i]) + " | " + " / ".join(f"{v:,.0f}" for v in r[2][i]))


UP = float(os.environ.get("LEAN_ACT", 1))
FX = {10: 79 * UP, 25: 184 * UP, 50: 345 * UP, 100: 569 * UP, 200: 1029 * UP}
W.F["fxify"] = (W.F["fxify"][0], {z: (5, c / UP if z in (50, 200) else c) for z, c in FX.items()}, W.F["fxify"][2])
NOW = ("a", 2., 1e4, None, False)


def check():
    """The new replay must equal CFDLOWCASH's own plan (start sizes 10K / 50K / 100K)."""
    old, new = W.Lives("24-26", 3, 1.), Lives("24-26", 3, 1.)
    for c in STARTS:
        a, b = W.grow(old, c, {10: "S fpips 10K", 50: "P0 adopted", 100: "S fpips 100K"}[first_size(c)]), grow(new, c, NOW)
        print(f"  check ${c:,.0f}: old {a[0]:,.0f} / {a[1]:,.0f}, new {b[0]:,.0f} / {b[1]:,.0f}", "same" if np.allclose(a[:2], b[:2]) else "DIFFERENT")


def part_b(p):
    pl = [NOW] + [("a", 2., 1e4, (e, f), False) for e in (.01, .0125, .015, .02) for f in (.005, .007, .009) if (e, f) != (.015, .009)]
    a = run(p, "16-23", 1., pl)
    show("2016-23, +1", pl, a)
    ok = [i for i in range(len(pl)) if a[1][i, 1:].mean() >= a[1][0, 1:].mean()]
    i = min(ok, key=lambda i: (a[0][i].mean(), -a[1][i, 1:].mean()))
    print("chosen:", pl[i])
    if i:
        b = run(p, "24-26", 1., [pl[0], pl[i]])
        show("2024-26, +1", [pl[0], pl[i]], b)
        dl, yr = b[0][1].mean() - b[0][0].mean(), b[1][1, 1:].mean() / b[1][0, 1:].mean()
        print(f"big loss {dl:+.1%}, first year {yr:.2f}x ->", "ADOPT" if (dl <= -.03 and yr >= 1) or (yr >= 1.1 and dl <= 0) else "keep present")


def ratio(r, i):
    return np.mean([r[1][i, s] / r[1][0, s] for s in range(1, 5) if r[1][0, s] > 0]), np.mean([r[2][i, s] / r[2][0, s] for s in range(1, 5) if r[2][0, s] > 0])


def part_c(p):
    pl = [NOW] + [(o, r, s, None, False) for o in "abcde" for r in (2., 1.) for s in (1e4, 5e3) if (o, r, s) != ("a", 2., 1e4)]
    if os.environ.get("LEAN_PLAN"):
        o, r, s = os.environ["LEAN_PLAN"].split(",")
        pl = [NOW, (o, float(r), float(s), None, False)]
        res = [(q, run(p, q, 1., pl)) for q in ("16-23", "24-26")]
    else:
        a = run(p, "16-23", 1., pl)
        show("2016-23, +1", pl, a)
        ok = [i for i in range(len(pl)) if (a[0][i, 1:] <= a[0][0, 1:] + .02 + 1e-9).all()]
        i = max(ok, key=lambda i: sum(ratio(a, i)))
        print("allowed:", [pl[k] for k in ok], "\nchosen:", pl[i])
        pl = [pl[0], pl[i]]
        res = [("24-26", run(p, "24-26", 1., pl))] if i else []
    for q, b in res:
        show(f"{q}, +1", pl, b)
        y = ratio(b, 1)
        print(f"  year 1 {y[0]:.2f}x, two years {y[1]:.2f}x ->", "PASS" if min(y) >= 1.1 and (b[0][1, 1:] <= b[0][0, 1:] + .02 + 1e-9).all() else "no")


def part_d(p):
    pl = [NOW, NOW[:4] + (True,)]
    for q in ("16-23", "24-26"):
        r = [v for _, v in sorted(p.imap_unordered(gjob, [(q, 1., h, pl) for h in range(200)], chunksize=2), key=lambda t: t[0][2])]
        a = np.array(r, float)
        print(f"{q}, +1, seed {os.environ.get('LEAN_SEED', 1)}: present -> leftover rule")
        for i in (1, 2, 3):
            c, v, w = STARTS[i], a[:, 0, i], a[:, 1, i]
            f = lambda t: (np.mean(t[:, 1] < -.5 * c), np.median(t[:, 0]), np.median(t[:, 1]), t[t[:, 1] < 0, 1].mean(), t[:, 1].mean())
            m, n = f(v), f(w)
            print(f"  ${c:,.0f}: big loss {m[0]:.1%} -> {n[0]:.1%} | year 1 {m[1]:,.0f} -> {n[1]:,.0f} | 2 years {m[2]:,.0f} -> {n[2]:,.0f} | average loss when losing {m[3]:,.0f} -> {n[3]:,.0f} | {'ok' if n[0] <= m[0] and n[1] >= m[1] else 'worse'}")


def part_e(p):
    base = NOW[:4] + (True,)
    pl = [base] + [base + (v,) for v in ("E1", "E1s", "E2", "E3")]
    for q in ("16-23", "24-26"):
        r = run(p, q, 1., pl)
        show(f"{q}, +1, seed {os.environ.get('LEAN_SEED', 1)}, activation x{UP}", pl, r)
        if q == "16-23" and "LEAN_SEED" not in os.environ:
            for i, c in enumerate(STARTS):
                ok = [k for k in range(len(pl)) if r[1][k, i] >= r[1][0, i]]
                k = min(ok, key=lambda k: (r[0][k, i], -r[1][k, i]))
                print(f"  chosen at ${c:,.0f}: {pl[k][5] if k else 'present'}")


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    A.Q.reset_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    if os.environ.get("LEAN_SEED"):
        old = np.random.default_rng
        np.random.default_rng = lambda s=None: old(int(os.environ["LEAN_SEED"]))
        C.lay_paths()
        np.random.default_rng = old
    m = os.environ.get("LEAN", "A")
    if m != "A":
        check()
    with mp.get_context("fork").Pool(4) as p:
        {"A": part_a, "B": part_b, "C": part_c, "D": part_d, "E": part_e}[m](p)


if __name__ == "__main__":
    main()
