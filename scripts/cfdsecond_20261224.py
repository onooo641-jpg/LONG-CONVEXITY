"""CFDSECOND (docs/PREREG_CFDSECOND_20261224.md): which account to buy second in a small start, and Venus with its break-even chance of paying.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdsecond_20261224
"""
import datetime as dt
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdcoast_20261224 as K

PR, E, W, C, G, A = K.PR, K.E, K.W, K.C, K.G, K.A
W.F["venus"] = ("Venus 1-Step 100K", {100: (450., 0)}, 100)
W.FULL["venus"] = 100
B = ("fpips", "fxify", "fin1", "flex")
VAR = {"base": (B, None, True), "F2": (("fpips", *B), None, True), "F3": (("fpips", "fpips", *B), None, True),
       "F2late": (("fpips", "fxify", "fpips", "fin1", "flex"), None, True), "F2only": (("fpips", "fpips", "fin1", "flex"), None, True),
       "Venus pays": (("fpips", "venus", *B[1:]), None, True), "Venus refuses": (("fpips", "venus", *B[1:]), None, False)}
VAR |= {n + " cap25": (VAR[n][0], 25000., True) for n in ("base", "F2", "F3", "F2late", "F2only")}
if os.environ.get("SECOND") == "CAPS":                                    # addendum F2
    VAR = {n + (f" cap{c}" if c else ""): (VAR[n][0], c * 1000. if c else None, True) for c in (0, 10, 25, 50, 100) for n in ("base", "F2")}


class Lives(E.Lives):
    """FundingPips accounts up to 50K pause at 3% (10K: 5%) in every cycle, as in the bot's settings files."""

    def get(self, k, z, d, rk=None):
        if k != "fpips" or z >= 100:
            return super().get(k, z, d, rk)
        m = (k, z, "pause")
        if m not in self.f:
            R, lev, risk, _ = W.rules(k, z)
            R["funded"]["coast"] = .05 if z == 10 else .03
            tf, te = W.frames(k, R, lev, risk, self.x)
            self.f[m] = R, C.lay(tf, self.p, None), C.lay(te, self.p, None)
        if (m, d) not in self.c:
            R, tf, te = self.f[m]
            ev, lost = G["life"](tf, R, d.isoformat(), C.HI, te=te)
            day = lambda t: np.datetime64(t, "D").astype(object)
            self.c[(m, d)] = [(day(t), a) for t, a in ev[1:]], None if lost is None else day(lost)
        return self.c[(m, d)]


def grow(lv, lu, cash0, v):
    order, cap, venus = VAR[v]
    z0, t0 = E.first_size(cash0), dt.date.fromisoformat(C.LO)
    cash, op, due, npay, y1, slots, bill, got, dead = cash0, [], [], 0, None, [], None, 0., False

    def buy(k, z, d):
        nonlocal cash
        fee, act = W.F[k][1][z]
        ev, lost = lv.get(k, z, d)
        cash -= fee
        on = dt.date(2100, 1, 1)
        for t, a in ev:
            if a < 0:
                on = t
                due.append((t, -act, k))
            else:
                due.append((t + dt.timedelta(5), a * z / W.FULL[k] * (1 - E.FM.FX), k))
        op.append([k, z, lost, on if act else dt.date(2000, 1, 1), fee, act])

    for d in lv.days:
        if (d - t0).days >= 730:
            break
        for e in sorted([e for e in due if e[0] <= d], key=lambda e: e[0]):
            due.remove(e)
            _, a, k = e
            if k == "venus" and a > 0 and not venus:                      # refused: the account is given up for good
                if not dead:
                    dead = True
                    op = [x for x in op if x[0] != "venus"]
                    due[:] = [x for x in due if x[2] != "venus"]
                continue
            if k == "fpips" and a > 0 and cap is not None:
                a = min(a, max(cap - got, 0.))
                got += a
            cash += a
            npay += a > 0 and k != "z"
        for g in slots[:]:
            while g[1] and g[1][0][0] <= d:
                t, a = g[1].pop(0)
                if a > 0:
                    due.append((t + dt.timedelta(5), a * (1 - E.FM.FX), "lucid"))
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
        if not npay:
            if not any(a[0] == "fpips" for a in op):
                z = [z for z, c in W.F["fpips"][1].items() if z <= z0 and sum(c) <= cash]
                if z:
                    buy("fpips", max(z), d)
        else:
            if bill is None and cash - PR.FIRST - PR.CROSS >= 2 * sum(a[4] for a in op):
                f = list(lu.flows(d, 1))
                cash -= PR.FIRST + PR.CROSS
                bill = d + dt.timedelta(30)
                if f:
                    f[0] = (f[0][0], f[0][1] + PR.FIRST)
                slots.append([1, f])
            for i, k in enumerate(order):
                if sum(a[0] == k for a in op) >= order[:i + 1].count(k) or k == "venus" and dead or cap is not None and k == "fpips" and got >= cap:
                    continue
                if len(op) >= 1 + npay:
                    break
                z = 100 if k == "venus" else (z0 if k == "fpips" else W.FULL[k] if k in ("fin1", "flex") else 50) if cash < 1e4 else W.FULL[k]
                fee, act = W.F[k][1][z]
                if cash - fee - act - sum(a[5] for a in op if a[3] > d) >= 2 * sum(a[4] for a in op):
                    buy(k, z, d)
        if y1 is None and (d - t0).days >= 365:
            y1 = cash - cash0
    return y1, cash - cash0


def gjob(j):
    q, h = j
    lv, lu = Lives(q, h, 1.), PR.Lucid(G["paths"][q][h])
    if h < 3:                                                             # without the pause the base plan must be CFDCOAST's N = 1
        raw = K.Lives(q, h, 1.)
        for c in E.STARTS:
            assert np.allclose(grow(raw, lu, c, "base"), K.grow(raw, lu, c, ("N", 1))), (q, h, c)
    return j, [[grow(lv, lu, c, v) for c in E.STARTS] for v in VAR]


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    K.engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    PR.zbook()
    seed = os.environ.get("LEAN_SEED")
    if seed:
        old = np.random.default_rng
        np.random.default_rng = lambda s=None: old(int(seed))
        C.lay_paths()
        np.random.default_rng = old
    with mp.get_context("fork").Pool(4) as p:
        for q in os.environ.get("SECOND_POOL", "16-23,24-26").split(","):
            a = np.array([v for _, v in sorted(p.imap_unordered(gjob, [(q, h) for h in range(200)], chunksize=2), key=lambda t: t[0][1])], float)
            np.save(f"data/cache/cfdsecond{os.environ.get('SECOND', '')}_{q}_{seed or 1}.npy", a)
            b, y, z = np.mean(a[:, :, :, 1] < -.5 * np.array(E.STARTS), axis=0), np.median(a[:, :, :, 0], axis=0), np.median(a[:, :, :, 1], axis=0)
            E.show(f"{q}, +1, seed {seed or 1}", list(VAR), (b, y, z))


if __name__ == "__main__":
    main()
