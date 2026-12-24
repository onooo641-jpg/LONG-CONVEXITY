"""CFDSALE (docs/PREREG_CFDSALE_20261224.md): first account at sale prices (SALE=A) and second account at the first pass (SALE=B).

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv SALE=A uv run python -u -m scripts.cfdsale_20261224
"""
import copy
import datetime as dt
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdlean_20261224 as E

W, C, G, A = E.W, E.C, E.G, E.A
PART = os.environ.get("SALE", "A")
STARTS = (300., 500., 750., 1000., 1500., 2000., 3000., 5000.) if PART == "A" else E.STARTS
OPT = [None] + [("fpips", z) for z in (10, 25, 50, 100)] + [("wsf", z) for z in (25, 50, 100)]
VAR = [(o, c, 0) for c in ("one", "all") for o in OPT] if PART == "A" else [(None, "list", u) for u in (0, 1, 2)]


def price(k, z, case, nth):
    """Fee of a purchase before the first payout; nth = how many of this firm were bought before."""
    fee = W.F[k][1][z][0]
    if k == "wsf":
        return fee * .5 if not nth else fee
    return fee * .78 if case == "all" or case == "one" and not nth else fee


def passed(lv, k, z, d):
    """Day the account bought on d becomes funded (None if never): the same life with a marker fee at the pass."""
    m = (k, z if W.F[k][2] / (z * 1000.) > .01 else W.FULL[k], None)
    if ("pass", m, d) not in lv.c:
        R, tf, te = lv.f[m]
        R = copy.deepcopy(R)
        R["activation"] = 1e-3
        ev = [t for t, a in G["life"](tf, R, d.isoformat(), C.HI, te=te)[0][1:] if -.01 < a < 0]
        lv.c[("pass", m, d)] = np.datetime64(ev[0], "D").astype(object) if ev else None
    return lv.c[("pass", m, d)]


def grow(lv, cash0, first, case, early):
    z0 = first[1] if first and first[0] == "fpips" else E.first_size(cash0)
    t0 = dt.date.fromisoformat(C.LO)
    cash, op, due, npay, y1, n, on1 = cash0, [], [], 0, None, {"fpips": 0, "wsf": 0}, None

    def buy(k, z, d, fee):
        nonlocal cash
        act = W.F[k][1][z][1]
        ev, lost = lv.get(k, z, d)
        cash -= fee
        u, on = z / W.FULL[k], dt.date(2100, 1, 1)
        for t, a in ev:
            if a < 0:
                on = t
                due.append((t, -act))
            else:
                due.append((t + dt.timedelta(5), a * u * (1 - E.FM.FX)))
        op.append([k, z, lost, on if act else dt.date(2000, 1, 1), W.F[k][1][z][0], act])

    for d in lv.days:
        if (d - t0).days >= 730:
            break
        for e in [e for e in due if e[0] <= d]:
            cash += e[1]
            npay += e[1] > 0
            due.remove(e)
        op = [a for a in op if a[2] is None or a[2] >= d]
        if not npay:
            if first and first[0] == "wsf" and not n["wsf"]:
                f = price("wsf", first[1], case, 0)
                if f <= cash:
                    n["wsf"] = 1
                    buy("wsf", first[1], d, f)
            elif not any(a[0] in n for a in op):
                z = [z for z in W.F["fpips"][1] if z <= z0 and price("fpips", z, case, n["fpips"]) <= cash]
                if z:
                    f = price("fpips", max(z), case, n["fpips"])
                    n["fpips"] += 1
                    buy("fpips", max(z), d, f)
                    on1 = passed(lv, "fpips", max(z), d) if early else None
            if early and len(op) == 1 and op[0][0] == "fpips" and on1 and on1 < d:
                for k in E.ORD["a"][1:]:
                    z = W.FULL[k] if k in ("fin1", "flex") else 50
                    fee, act = W.F[k][1][z]
                    if cash - fee - act >= early * op[0][4]:
                        buy(k, z, d, fee)
                        break
        else:
            for k in E.ORD["a"]:
                if any(a[0] == k for a in op):
                    continue
                if len(op) >= 1 + npay:
                    break
                z = (z0 if k == "fpips" else W.FULL[k] if k in ("fin1", "flex") else 50) if cash < 1e4 else W.FULL[k]
                fee, act = W.F[k][1][z]
                if cash - fee - act - sum(a[5] for a in op if a[3] > d) >= 2 * sum(a[4] for a in op):
                    buy(k, z, d, fee)
        if y1 is None and (d - t0).days >= 365:
            y1 = cash - cash0
    return y1, cash - cash0


def gjob(j):
    q, h = j
    lv = E.Lives(q, h, 1.)
    if h < 3:
        for c in E.STARTS:
            assert np.allclose(grow(lv, c, None, "list", 0), E.grow(lv, c, E.NOW[:4] + (True,))[:2]), (q, h, c)
    return j, [[grow(lv, c, o, case, u) for c in STARTS] for o, case, u in VAR]


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    A.Q.reset_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    print("WSFunded rules: refund after payout", W.BK[W.F["wsf"][0]][0].get("refund_after"))
    if os.environ.get("LEAN_SEED"):
        old = np.random.default_rng
        np.random.default_rng = lambda s=None: old(int(os.environ["LEAN_SEED"]))
        C.lay_paths()
        np.random.default_rng = old
    with mp.get_context("fork").Pool(4) as p:
        for q in os.environ.get("SALE_POOL", "16-23,24-26").split(","):
            a = np.array([v for _, v in sorted(p.imap_unordered(gjob, [(q, h) for h in range(200)], chunksize=2), key=lambda t: t[0][1])], float)
            b, y, z = np.mean(a[:, :, :, 1] < -.5 * np.array(STARTS), axis=0), np.median(a[:, :, :, 0], axis=0), np.median(a[:, :, :, 1], axis=0)
            np.save(f"{os.environ['SALE_TMP']}/sale_{PART}_{q}_{os.environ.get('LEAN_SEED', '1')}.npy", np.array([b, y, z]))
            print(f"\n{q}, +1, seed {os.environ.get('LEAN_SEED', '1')}: big loss at ${'/'.join(f'{c:,.0f}' for c in STARTS)} | median year 1 | median 2 years")
            for i, v in enumerate(VAR):
                print(f"  {str(v):28s} " + "/".join(f"{x:.0%}" for x in b[i]) + " | " + " / ".join(f"{x:,.0f}" for x in y[i]) + " | " + " / ".join(f"{x:,.0f}" for x in z[i]))


if __name__ == "__main__":
    main()
