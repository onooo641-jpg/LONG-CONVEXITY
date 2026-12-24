"""CFDCOAST (docs/PREREG_CFDCOAST_20261224.md): COAST=A1 every cycle per account, A2 first payout of a small start, B Lucid at the first pass, J both together.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv COAST=A1 uv run python -u -m scripts.cfdcoast_20261224
"""
import copy
import datetime as dt
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdpair_20261224 as PR
import scripts.cfdsale_20261224 as SA

E, W, C, G, A = PR.E, PR.W, PR.C, PR.G, PR.A
PART = os.environ.get("COAST", "A1")
YS = (None, .01, .02, .03, .05)
CTRL = 99.                                                                # control: same split life, never coasts
VAR = {"A2": [None] + [("K", y) for y in YS[1:] + (CTRL,)], "B": [None, ("N", 1), ("B", .5), ("B", 1.), ("B", 2.)], "J": [None, ("K", .03), ("N", 1), ("NK", .03)]}.get(PART, [])
ANCHOR = '        if P.get("basis", "equity") == "equity":\n'
COAST = """        if (funded and fu.get("coast") is not None and fu["mode"][0] == "every" and st["bal"] >= max(fu["coast"], fu.get("min_pay", 0.0)) * size
                and st.get("fpd", 0) >= fu.get("min_pd", 0) and (fu.get("cons") is None or st["best"] <= fu["cons"] * st["bal"])):
            st["days"] += 1
            continue
"""


def engine():
    """The usual engine with the coasting rule (no effect unless funded['coast'] is set)."""
    b0 = C.L.build_sim

    def bs(s=None):
        if s is not None:
            assert s.count(ANCHOR) == 1
            s = s.replace(ANCHOR, COAST + ANCHOR)
        return b0(s)
    C.L.build_sim = bs
    A.Q.reset_engine()
    C.L.build_sim = b0


def ajob(j):
    n, y, q = j
    R, lev, risk, skip = copy.deepcopy(W.BK[n])
    R["tlock"] = True
    if y is not None:
        R["funded"]["coast"] = y
    if "Swing" in n:
        G["nz"] = np.zeros(len(G["real"]), bool)
    te, tf, sk = C.frame(R, lev[0], risk[0], 1.), C.frame(R, lev[1], risk[1], 1.), G["skip"] if skip else None
    o = np.array([G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk))[:2] for p in G["paths"][q]])
    G["nz"] = A.NZ
    return j, C.stat(o)


def a1(p):
    names = [n for n, v in W.BK.items() if v and "waiting" not in n and v[0]["funded"]["mode"][0] == "every"]
    r = dict(p.imap_unordered(ajob, [(n, y, q) for n in names for y in YS for q in ("16-23", "24-26")]))
    print("account | 2016-23 $/yr (losing) at no coast / 1% / 2% / 3% / 5% | 2024-26 the same | chosen on 2016-23")
    for n in names:
        a, b = [r[(n, y, "16-23")] for y in YS], [r[(n, y, "24-26")] for y in YS]
        k = max(range(5), key=lambda i: a[i][0])
        ok = k and b[k][0] >= 1.03 * b[0][0] and b[k][2] <= b[0][2]
        f = lambda v: " / ".join(f"{x[0]:,.0f} ({x[2]:.1%})" for x in v)
        print(f"  {n:30s} | {f(a)} | {f(b)} | {YS[k]}", "ADOPT" if ok else "keep")


class Lives(E.Lives):
    """FundingPips lives with coasting: y given through the risk slot of the identity."""

    def coast(self, k, z, d, y):
        m = (k, z if W.F[k][2] / (z * 1000.) > .01 else W.FULL[k], None)
        self.get(k, z, d)
        if (m, y) not in self.f:
            R, tf, te = self.f[m]
            R = copy.deepcopy(R)
            R["funded"]["coast"] = y
            self.f[(m, y)] = R, tf, te
        if (m, y, d) not in self.c:
            R, tf, te = self.f[(m, y)]
            ev, lost = G["life"](tf, R, d.isoformat(), C.HI, te=te)
            day = lambda t: np.datetime64(t, "D").astype(object)
            ev = [(day(t), a) for t, a in ev[1:]]
            if ev:                                                        # coast only until the first payout: afterwards the account trades normally
                R0, tf, te = self.f[m]
                R0 = copy.deepcopy(R0)
                R0["evals"] = []
                nx = next((x for x in self.days if x > ev[0][0]), None)
                if nx is not None:
                    e2, lost = G["life"](tf, R0, nx.isoformat(), C.HI, te=te)
                    ev = ev[:1] + [(day(t), a) for t, a in e2[1:]]
            self.c[(m, y, d)] = ev, None if lost is None else day(lost)
        return self.c[(m, y, d)]


def grow(lv, lu, cash0, v):
    z0, t0 = E.first_size(cash0), dt.date.fromisoformat(C.LO)
    cash, op, due, npay, y1, slots, bill, on1 = cash0, [], [], 0, None, [], None, None
    y = v[1] if v and v[0] in ("K", "NK") else None
    luc = bool(v) and v[0] in ("N", "B", "NK")
    kb = v[1] if v and v[0] == "B" else None

    def buy(k, z, d):
        nonlocal cash, on1
        fee, act = W.F[k][1][z]
        ev, lost = lv.coast(k, z, d, y) if y and k == "fpips" and not npay else lv.get(k, z, d)
        cash -= fee
        u, on = z / W.FULL[k], dt.date(2100, 1, 1)
        for t, a in ev:
            if a < 0:
                on = t
                due.append((t, -act))
            else:
                due.append((t + dt.timedelta(5), a * u * (1 - E.FM.FX)))
        op.append([k, z, lost, on if act else dt.date(2000, 1, 1), fee, act])
        if kb and k == "fpips" and not npay:
            on1 = SA.passed(lv, k, z, d)

    def lucid(d):
        nonlocal cash, bill
        f = list(lu.flows(d, 1))
        cash -= PR.FIRST + PR.CROSS
        bill = d + dt.timedelta(30)
        if f:
            f[0] = (f[0][0], f[0][1] + PR.FIRST)
        slots.append([1, f])

    for d in lv.days:
        if (d - t0).days >= 730:
            break
        for e in [e for e in due if e[0] <= d]:
            cash += e[1]
            if e[1] > 0 and len(e) == 2:
                npay += 1
            due.remove(e)
        for g in slots[:]:
            while g[1] and g[1][0][0] <= d:
                t, a = g[1].pop(0)
                if a > 0:
                    due.append((t + dt.timedelta(5), a * (1 - E.FM.FX)) if npay else (t + dt.timedelta(5), a * (1 - E.FM.FX), "z"))
                elif cash + a < 0:
                    slots.remove(g)
                    break
                else:
                    cash += a
        if slots and d >= bill:
            bill += dt.timedelta(30)
            if cash >= PR.CROSS:
                cash -= PR.CROSS
            else:
                slots = []
        op = [a for a in op if a[2] is None or a[2] >= d]
        fees = 2 * sum(a[4] for a in op)
        if not npay:
            if not any(a[0] == "fpips" for a in op):
                z = [z for z, c in W.F["fpips"][1].items() if z <= z0 and sum(c) <= cash]
                if z:
                    buy("fpips", max(z), d)
            elif kb and bill is None and on1 and on1 < d and cash - PR.FIRST - PR.CROSS >= kb * op[0][4]:
                lucid(d)
        else:
            if luc and bill is None and cash - PR.FIRST - PR.CROSS >= fees:
                lucid(d)
            for k in E.ORD["a"]:
                if any(a[0] == k for a in op):
                    continue
                if len(op) >= 1 + npay:
                    break
                z = (z0 if k == "fpips" else W.FULL[k] if k in ("fin1", "flex") else 50) if cash < 1e4 else W.FULL[k]
                fee, act = W.F[k][1][z]
                if cash - fee - act - sum(a[5] for a in op if a[3] > d) >= 2 * sum(a[4] for a in op):
                    buy(k, z, d)
        if y1 is None and (d - t0).days >= 365:
            y1 = cash - cash0
    return y1, cash - cash0


def gjob(j):
    q, h = j
    lv, lu = Lives(q, h, 1.), PR.Lucid(G["paths"][q][h]) if PART in "BJ" else None
    if h < 3:
        for c in E.STARTS:
            assert np.allclose(grow(lv, lu, c, None), E.grow(lv, c, E.NOW[:4] + (True,))[:2]), (q, h, c)
            if PART in "BJ":
                assert np.allclose(grow(lv, lu, c, ("N", 1)), PR.grow(lv, lu, c, ("N", 1, 0))[:2]), (q, h, c)
    return j, [[grow(lv, lu, c, v) for c in E.STARTS] for v in VAR]


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    if PART in "BJ":
        PR.zbook()
    if os.environ.get("LEAN_SEED"):
        old = np.random.default_rng
        np.random.default_rng = lambda s=None: old(int(os.environ["LEAN_SEED"]))
        C.lay_paths()
        np.random.default_rng = old
    with mp.get_context("fork").Pool(4) as p:
        if PART == "A1":
            return a1(p)
        for q in os.environ.get("COAST_POOL", "16-23,24-26").split(","):
            a = np.array([v for _, v in sorted(p.imap_unordered(gjob, [(q, h) for h in range(200)], chunksize=2), key=lambda t: t[0][1])], float)
            b, y, z = np.mean(a[:, :, :, 1] < -.5 * np.array(E.STARTS), axis=0), np.median(a[:, :, :, 0], axis=0), np.median(a[:, :, :, 1], axis=0)
            E.show(f"{q}, +1, seed {os.environ.get('LEAN_SEED', '1')}", [v or "present" for v in VAR], (b, y, z))
            for t, i in (("first year", 0), ("two years", 1)):
                print(f"  average {t}, difference to the present plan (error margin)")
                for k in range(1, len(VAR)):
                    d = a[:, k, :, i] - a[:, 0, :, i]
                    print(f"    {str(VAR[k]):16s} " + " / ".join(f"{m:+,.0f} ({e:,.0f})" for m, e in zip(d.mean(0), d.std(0) / len(d) ** .5)))
    return None


if __name__ == "__main__":
    main()
