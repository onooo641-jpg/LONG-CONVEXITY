"""CFDMORE (docs/PREREG_CFDMORE_20261224.md): more firms once there is cash; size step and Lucid timing for starts of $500 to $5,000.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv LEAN_SEED=1 uv run python -u -m scripts.cfdmore_20261224   (MORE_POOL=16-23 or 24-26; then MORE=report)
"""
import datetime as dt
import itertools
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdtiny_20261224 as T

S, K, PR, E, W, C, G, A = T.S, T.K, T.PR, T.E, T.W, T.C, T.G, T.A
STARTS = (500., 1000., 1500., 3000., 5000.)
EXTRA = ("prime", "wsf", "bright", "ftmo")
PL = list(itertools.product(("T0", "T3"), (0., 2000.), (None, (1e4, True), (2e4, True), (4e4, True), (1e4, False), (2e4, False), (4e4, False))))
CAPS = (None, 25000.)
if os.environ.get("MORE_FRESH"):                                          # addendum M
    PL = [("T0", 0., None), ("T3", 2000., None), ("T3", 2000., (1e4, True)), ("T3", 2000., (2e4, True)), ("T0", 0., (2e4, True))]


def grow(lv, lu, cash0, plan, cap=None, first=None, pocket=False, retry=None, ups=()):
    """first = CFDLESS rule for the purchases before the first payout: (n, 100K whenever it fits, FXIFY ticket)."""
    s2, gate, more = plan
    by = first if callable(first) else None                                # CFDFIVE: cash -> first size
    first = None if by else first
    free, low = first is not None and first[1], cash0
    z0, t0 = E.first_size(cash0), dt.date.fromisoformat(C.LO)
    cash, op, due, npay, y1, slots, bill, got = cash0, [], [], 0, None, [], None, {}

    def owed():
        return sum(a[5] for a in op)

    def retire(k, d):
        """CFDGROW: stop trading firm k's accounts; payouts already requested still arrive."""
        for a in [a for a in op if a[0] == k]:
            op.remove(a)
            due[:] = [e for e in due if len(e) < 4 or e[3] is not a[6] or e[0] <= d + dt.timedelta(5)]

    def buy(k, z, d):
        nonlocal cash
        fee, act = W.F[k][1].get(z) or (retry[1][z], 0)
        ev, lost = lv.get(k, z, d)
        cash -= fee
        paid = dt.date(2000, 1, 1)
        if act:
            paid = ev[0][0] if ev and ev[0][1] < 0 else None
            ev = ev[1:] if paid else []
        op.append([k, z, lost, paid, fee, act, ev])
        if not act:
            due.extend((t + dt.timedelta(5), a * z / W.FULL[k] * (1 - E.FM.FX), k, ev) for t, a in ev)

    def want(k, d, limit):
        """Buys k if the plan allows it; False = stop looking today."""
        if k in got and cap is not None and got[k] >= cap:
            return True
        own = [a[1] for a in op if a[0] == k]
        z = (z0 if k == "fpips" else W.FULL[k] if k in ("fin1", "flex", *EXTRA) else 50) if cash < 1e4 else W.FULL[k]
        if s2 in T.STEP and cash < 1e4:
            if k == "fpips":
                z = T.size(k, cash / T.STEP[s2], 100 if cash >= 5000 or free else 50)
                if z is None and retry and not (op if retry[0] == "none" else own):      # CFDRETRY: never sit on cash with nothing open
                    z = next((y for y, c in retry[1].items() if c <= cash - owed()), None)     # {size: price}, dearest first
                    if z:
                        buy(k, z, d)
                        return True
            elif k == "fxify":
                z = max([y for y, c in T.ACT.items() if c <= (cash - 5) / 3], default=None)
            elif "size" in ups and k in ("fin1", "flex", "wsf"):
                z = T.size(k, cash / T.STEP[s2], 100 if cash >= 5000 else 50)
        swap = "swap" in ups and k in ("fxify", "fin1", "flex", "wsf") and own and z is not None and z >= 2 * max(own)
        add = "add" in ups and k == "fpips" and own and z is not None and z > max(own) and sum(own) + z <= 400
        if z is None or own and not swap and not add and not (s2 in T.STEP and k == "fpips" and len(own) == 1 and z > own[0]):
            return True
        if limit and len(op) - (len(own) if swap else 0) >= 1 + npay:
            return False
        fee, act = W.F[k][1][z]
        if cash - fee - act - sum(a[5] for a in op if not (swap and a[0] == k)) >= 2 * sum(a[4] for a in op if not (swap and a[0] == k)):
            if swap:
                retire(k, d)
            buy(k, z, d)
        return True

    for d in lv.days:
        if (d - t0).days >= 730:
            break
        for e in sorted([e for e in due if e[0] <= d], key=lambda e: e[0]):
            due.remove(e)
            a = e[1]
            if cap is not None:
                a = min(a, max(cap - got.get(e[2], 0.), 0.))
            got[e[2]] = got.get(e[2], 0.) + a
            cash += a
            npay += a > 0
        for g in slots[:]:
            while g and g[0][0] <= d:
                t, a = g.pop(0)
                if a > 0:
                    due.append((t + dt.timedelta(5), a * (1 - E.FM.FX), "lucid"))
                elif cash + a < 0:
                    slots.remove(g)
                    break
                else:
                    cash += a
        if cap is not None and got.get("lucid", 0.) >= cap:
            slots = []
        if slots and d >= bill:
            bill += dt.timedelta(30)
            if cash >= PR.CROSS:
                cash -= PR.CROSS
            else:
                slots = []
        op = [a for a in op if (a[2] is None or a[2] >= d) and (cap is None or got.get(a[0], 0.) < cap)]
        for a in op[:]:
            if a[5] and a[3] is not None and a[3] <= d:
                if cash >= a[5]:
                    cash -= a[5]
                    due += [(t + dt.timedelta(5), v * a[1] / W.FULL[a[0]] * (1 - E.FM.FX), a[0], a[6]) for t, v in a[6]]
                    a[3], a[5] = dt.date(2000, 1, 1), 0
                else:
                    op.remove(a)
        if not npay:
            if not any(a[0] == "fpips" for a in op):
                z = T.size("fpips", cash - owed(), z0)
                if by:
                    z = by(cash - owed())
                if first and z:
                    z = T.size("fpips", (cash - owed()) / first[0], 100 if cash >= 5000 or free else 50) or 10
                if z:
                    buy("fpips", z, d)
            if first and first[2] and not any(a[0] == "fxify" for a in op):
                z = max([y for y, c in T.ACT.items() if c <= (cash - 5) / 3], default=None)
                if z:
                    buy("fxify", z, d)
        else:
            if bill is None and cash >= gate and cash - PR.FIRST - PR.CROSS - owed() >= 2 * sum(a[4] for a in op):
                f = list(lu.flows(d, 1))
                cash -= PR.FIRST + PR.CROSS
                bill = d + dt.timedelta(30)
                if f:
                    f[0] = (f[0][0], f[0][1] + PR.FIRST)
                slots.append(f)
            for k in (*E.ORD["a"][:2], "wsf", *E.ORD["a"][2:]) if "wsf" in ups else E.ORD["a"]:
                if not want(k, d, True):
                    break
            if more:
                for k in EXTRA:
                    if cash < more[0] or not want(k, d, more[1]):
                        break
        low = min(low, cash)
        if y1 is None and (d - t0).days >= 365:
            y1 = cash - cash0
    return (y1, cash - cash0, cash0 - low) if pocket else (y1, cash - cash0, len(op))


def gjob(j):
    q, h = j
    lv, lu = S.Lives(q, h, 1.), PR.Lucid(G["paths"][q][h])
    if h < 3:
        for c, p in ((500., ("T3", 2000.)), (1000., ("T0", 0.))):
            assert np.allclose(grow(lv, lu, c, (*p, None))[:2], T.grow(lv, lu, c, ("FP", *p))[:2]), (q, h, c)
    return j, [[[grow(lv, lu, c, v, cap) for c in STARTS] for cap in CAPS] for v in PL]


def report():
    s1, s2 = ((3, 4),) * 2 if os.environ.get("MORE_FRESH") else ((1, 2),) * 2
    x = {q: [np.load(f"data/cache/cfdmore_{q}_{s}.npy") for s in ss] for q, ss in (("16-23", s1), ("24-26", s2))}   # history, plan, world, start, (year 1, two years, open accounts)
    half, st = -.5 * np.array(STARTS), {}
    for q, a in x.items():
        st[q] = dict(big=np.array([(y[:, :, :, :, 1] < half).mean(0) * 100 for y in a]), med=np.array([np.median(y[:, :, :, :, 1], 0) for y in a]), y1=np.array([np.median(y[:, :, :, :, 0], 0) for y in a]),
                     low=np.array([np.percentile(y[:, :, :, :, 1], 20, axis=0) for y in a]), avg=np.array([y[:, :, :, :, 1].mean(0) for y in a]))
        print(f"\n{q}, seeds {s1}: plan | big loss % at $500/1,000/1,500/3,000/5,000 | median two years | median year 1 | unlucky (1 in 5) two years || each firm stops at $25K: big loss | median two years")
        f = lambda k, i, w: "/".join(f"{v:.1f}" if k == "big" else f"{v / 1000:.0f}" for v in st[q][k][:, i, w].mean(0))
        for i, p in enumerate(PL):
            print(f"  {p[0]} {p[1]:5.0f} {p[2]!s:17s} | {f('big', i, 0)} | {f('med', i, 0)} | {f('y1', i, 0)} | {f('low', i, 0)} || {f('big', i, 1)} | {f('med', i, 1)}")
    m = lambda q, k, w: st[q][k][:, :, w, 1:].mean((0, 2))
    if os.environ.get("MORE_FRESH"):
        i = int(os.environ.get("MORE_PLAN", "3"))
    else:
        ok = [i for i in range(len(PL)) if m("16-23", "big", 0)[i] <= m("16-23", "big", 0)[0] + .5 and m("16-23", "med", 1)[i] >= m("16-23", "med", 1)[0]]
        i = max(ok, key=lambda i: m("16-23", "med", 0)[i])
    print("\nchosen:", PL[i])
    for q in ("16-23", "24-26"):
        good = m(q, "big", 0)[i] <= m(q, "big", 0)[0] + 1e-9
        for s, y in enumerate(x[q]):
            d = (y[:, i, 0, 1:, 1] - y[:, 0, 0, 1:, 1]).mean(1)
            r, w = st[q]["med"][s, i, 0, 1:].mean() / st[q]["med"][s, 0, 0, 1:].mean(), st[q]["med"][s, i, 1, 1:].mean() / st[q]["med"][s, 0, 1, 1:].mean()
            good &= r >= 1.1 and d.mean() > 2 * d.std() / len(d) ** .5 and w >= 1
            print(f"  {q} run {s + 1}: median two years {r:.2f}x, average gain {d.mean():,.0f} ({d.std() / len(d) ** .5:,.0f}), $25K world {w:.2f}x")
        print(f"  {q}: big loss {m(q, 'big', 0)[0]:.1f} -> {m(q, 'big', 0)[i]:.1f}% ->", "PASS" if good else "FAIL")


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    K.engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    PR.zbook()
    seed = os.environ["LEAN_SEED"]
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(int(seed))
    C.lay_paths()
    np.random.default_rng = old
    n = int(os.environ.get("MORE_N", 200))
    with mp.get_context("fork").Pool(4) as p:
        for q in os.environ.get("MORE_POOL", "16-23,24-26").split(","):
            r = np.array([v for _, v in sorted(p.imap_unordered(gjob, [(q, h) for h in range(n)], chunksize=2), key=lambda t: t[0][1])], float)
            if n == 200:
                np.save(f"data/cache/cfdmore_{q}_{seed}.npy", r)


if __name__ == "__main__":
    report() if os.environ.get("MORE") == "report" else main()
