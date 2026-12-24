"""Best account size by ROI at each CFD firm (docs/PREREG_CFDBESTSIZE_20261224.md). Runs of allfirms_20261223 unchanged; only money is re-priced per size.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdbestsize_20261224"""
import multiprocessing as mp
import os
import pickle

import numpy as np

import scripts.allfirms_20261223 as A

C, G, Q, B = A.C, A.G, A.Q, A.B
YRS = (np.datetime64(C.HI) - np.datetime64(C.LO)) / np.timedelta64(1, "D") / 365.25
E = 1.1                                                        # euro to dollar, as in the published 100K prices
P = {"Finotive 1-Phase Pro 100K": {50: 514, 100: 914, 200: 1799},
     "Venus 1-Step 100K": {100: 450},
     "Finotive 1-Phase 100K": {2.5: 40, 5: 70, 10: 110, 25: 250, 50: 450, 100: 650, 200: 1160},
     "Blueberry Prime 2-Step 100K": {2.5: 37, 5: 69, 10: 112, 25: 206, 50: 406, 100: 812, 200: 1462},
     "WSFunded Ultra 100K": {2.5: 23, 5: 49, 10: 79, 25: 189, 50: 299, 100: 529},
     "FundingPips 1-Step Flex 100K": {5: 66, 10: 111, 25: 255, 50: 353, 100: 666},
     "BrightFunded Bright 100K": {5: 47 * E, 10: 87 * E, 25: 187 * E, 50: 277 * E, 100: 477 * E, 200: 947 * E},
     "FXIFY Pay Later 200K": {10: 79, 25: 184, 50: 345, 100: 569, 200: 1029},
     "Blueberry Flex 1-Step 100K": {5: 105, 10: 155, 25: 330, 50: 490, 100: 835},
     "FTMO 2-Step Swing 100K": {10: 89 * E, 25: 250 * E, 50: 345 * E, 100: 540 * E, 200: 1080 * E},
     "AIFO 2-Step 100K (waiting)": {10: 79, 25: 169, 50: 259, 100: 449, 200: 849},
     "CMC Direct 100K (waiting)": {10: 149, 25: 249, 50: 349, 100: 549},
     "Audacity Ability One 100K (waiting)": {5: 49, 10: 79, 25: 195, 50: 329, 100: 549, 200: 1049}}
MINPAY = {"WSFunded Ultra 100K": 100.}
A.first = lambda ev: [float(e[1]) for e in sorted(ev, key=lambda e: e[0])]
CACHE = "data/cache/cfdbestsize_events.pkl"


def events():
    if os.path.exists(CACHE):
        return pickle.load(open(CACHE, "rb"))
    C.setup()
    A.NZ = G["nz"]
    Q.reset_engine()
    G["pro"] = B.pro_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    A.BK = A.book()
    with mp.get_context("fork").Pool(4) as p:
        r = {j: (v, f) for j, v, f in p.imap_unordered(A.job, [(n, "24-26", x) for n in A.BK for x in (0., 1.)])}
    pickle.dump(r, open(CACHE, "wb"))
    return r


def money(n, evs, z):
    """-> profit a year, all fees a year, deepest own-money hole from day one, worst losing stretch (peak to trough: the published "own cash"), per history at size z (thousand)."""
    base = 200 if "200K" in n else 100
    u, k, o = z / base, P[n][z] / P[n][base], []
    for ev in evs:
        a = np.array(ev)
        pay = np.where(a > 0, a * u, 0.)
        small = (pay > 0) & (pay < 500) & (z != base)
        pay = np.where(pay < MINPAY.get(n, 0.), 0., pay - 15. * small)
        fee = np.where(a < 0, -a, 0.)
        ent = 5. if "FXIFY" in n else 0.                       # the $5 entry is the same at every size
        fee = np.where(fee > 0, np.where(fee <= 10, fee, ent * (fee > P[n][base] + 1) + (fee - ent * (fee > P[n][base] + 1)) * k), 0.)
        c = np.cumsum(pay - fee)
        o.append(((pay - fee).sum() / YRS, fee.sum() / YRS, max(0., -c.min()), (np.maximum.accumulate(np.maximum(c, 0.)) - c).max()))
    return np.array(o)


def main():
    r = events()
    print("account: size | price | profit/yr | all fees/yr | profit / all fees | out of pocket from day one, typical / bad (+1 point) | profit / out of pocket    (2024-26, 200 histories)")
    for n in P:
        base = 200 if "200K" in n else 100
        v, f = r[(n, "24-26", 0.)]
        v1, f1 = r[(n, "24-26", 1.)]
        print(f"{n}: published average {v[:, 0].mean():,.0f}, cash {np.median(v1[:, 1]):,.0f}; fee amounts {sorted({round(-e) for ev in f for e in ev if e < 0})}")
        t = money(n, f1, base)[:, 3]
        print(f"  check, published cash = worst losing stretch: {np.median(t):,.0f} / {np.percentile(t, 90):,.0f} against {np.median(v1[:, 1]):,.0f} / {np.percentile(v1[:, 1], 90):,.0f}")
        rows = []
        for z in P[n]:
            m, m1 = money(n, f, z), money(n, f1, z)
            net = m[:, 0].mean() * .985
            rows.append((net / m[:, 1].mean(), z, net, m[:, 1].mean(), np.median(m1[:, 2]), np.percentile(m1[:, 2], 90)))
        top = max(x[0] for x in rows)
        best = min(x[1] for x in rows if x[0] >= .99 * top)
        for q, z, net, fee, c, c9 in rows:
            print(f"  {z:5g}K | {P[n][z]:6,.0f} | {net:8,.0f} | {fee:7,.0f} | {q:6.0%} | {c:6,.0f} / {c9:6,.0f} | {net / c:6.0%}{'  <- best' if z == best else ''}{'  (published size)' if z == base else ''}")


if __name__ == "__main__":
    main()
