"""One table for every ready or waiting CFD account at its adopted settings (no test, no choice: restates adopted figures on one basis).

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.allfirms_20261223
200 shuffled histories; $/yr after the currency cost; cash and first payout with spreads 1 point worse.
"""
import copy
import datetime as dt
import multiprocessing as mp

import numpy as np

import scripts.cfdplus_20261223 as Q
import scripts.cfdfirms4_20261221 as F4

C, G, X, V, B = Q.C, Q.G, Q.X, Q.V, Q.L.B


def book(wsf=8):
    """name: rules, (challenge, funded) sizing, (challenge, funded) risk, skip news days. wsf = WSFunded position cap (12 only if 4 plain trading days count: CFDSWAP, 24 Dec)."""
    f, a = X.table(), Q.accounts()
    b = {n: v for d in F4.BATCH.values() for n, v in d.items()}
    prime = dict(size=1e5, fee=812., evals=[X.ev(.08, .04, .10), X.ev(.06, .04, .10)], funded={**X.fu(.04, .10, ("every", 14), split=.8), "min_pd": 3}, reset={"fund": 1624.})
    row = lambda k, er, rf: (a[k][0], a[k][1], (er, rf), a[k][4])
    o = {"Finotive 1-Phase Pro 100K": None, "Venus 1-Step 100K": row("Venus", .01, .01), "Finotive 1-Phase 100K": row("Finotive 1-Phase", .02, .01),
         "Blueberry Prime 2-Step 100K": (prime, (8, 8), (.02, .0125), False), "WSFunded Ultra 100K": (a["WSFunded Ultra"][0], (wsf, wsf), (.02, .0125), False),
         "FundingPips 1-Step Flex 100K": row("FundingPips Flex", .015, .009), "BrightFunded Bright 100K": row("BrightFunded", .015, .0125),
         "FXIFY Pay Later 200K": row("FXIFY Pay Later 200K", .015, .005),
         "Blueberry Flex 1-Step 100K": ({**a["Blueberry Flex"][0], "reset": {"fund": 1670.}}, (8, 8), (.0075, .0075), True),
         "FTMO 2-Step Swing 100K": row("FTMO Swing", .0075, .0075)}
    for n, k in (("AIFO 2-Step 100K (waiting)", "AIFO 2-Step 100K"), ("CMC Direct 100K (waiting)", "CMC Funded Direct 100K $549"), ("Audacity Ability One 100K (waiting)", "Audacity Ability One 100K official")):
        o[n] = (b[k][0], (b[k][1],) * 2, (.01, .01), False)
    return o


def job(j):
    n, q, x = j
    if n == "Finotive 1-Phase Pro 100K":
        d, ns = G["real"], G["pro"]
        ns["LEV"] = 10
        a, o = {**B.FP.arr(d), "mfe": d.mfe.to_numpy()}, []
        for i, sh in G["paths"][q]:
            p = {k: a[k][i] for k in ("S", "px", "pts", "mae", "nz", "mfe")}
            p["day"] = np.array([y + dt.timedelta(int(s)) for y, s in zip(a["day"][i], sh)], dtype=object)
            o.append(ns["replay"](p, "1-Step Pro", C.LO, C.HI, ("risk", .02, .0125), extra=x, tlock=True, events=True))
        return j, np.array([r[:2] for r in o]), [first(r[3]) for r in o]
    R, lev, risk, skip = copy.deepcopy(BK[n])
    R["tlock"] = True
    if "Swing" in n:                                           # a funded Swing account has no news rule
        G["nz"] = np.zeros(len(G["real"]), bool)
    te, tf, sk, o = C.frame(R, lev[0], risk[0], x), C.frame(R, lev[1], risk[1], x), G["skip"] if skip else None, []
    for p in G["paths"][q]:
        o.append(G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk), events=True))
    G["nz"] = NZ
    return j, np.array([r[:2] for r in o]), [first(r[4]) for r in o]


def first(ev):
    """(days to the first payout, its size, fees bought before it); nan if never paid. Under $500 (part-month salary at Finotive Pro) is not a payout."""
    ev = sorted(ev, key=lambda e: e[0])
    k = next((i for i, e in enumerate(ev) if e[1] >= 500), None)
    if k is None:
        return np.nan, np.nan, np.nan
    d = ev[k][0] - ev[0][0]
    return (d.days if isinstance(d, dt.timedelta) else d / np.timedelta64(1, "D")), ev[k][1], -sum(e[1] for e in ev[:k] if e[1] < 0)


def main():
    global BK, NZ
    C.setup()
    NZ = G["nz"]
    Q.reset_engine()
    G["pro"] = B.pro_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    BK = book()
    jobs = [(n, q, x) for n in BK for q in ("24-26", "16-23") for x in (0., 1.)]
    with mp.get_context("fork").Pool(4) as p:
        r = {j: (C.stat(v), v, np.array(f, float)) for j, v, f in p.imap_unordered(job, jobs)}
    print("account | 2024-26 average $/yr | +1 point | bad luck (5%) | losing | cash typical/bad | $/yr / cash | 2016-23 +0 / +1 | first payout days typical/unlucky, amount, fees before, never")
    T = np.zeros(4)
    for n in BK:
        s = lambda q, x: r[(n, q, x)][0]
        a, b, f = s("24-26", 0.), s("24-26", 1.), r[(n, "24-26", 1.)][2]
        print(f"  {n:36s} | {a[0]:,.0f} | {b[0]:,.0f} | {a[1]:,.0f} | {b[2]:.1%} | {b[3]:,.0f}/{b[4]:,.0f} | {a[0] / b[3]:.1f}x | {s('16-23', 0.)[0]:,.0f} / {s('16-23', 1.)[0]:,.0f} | "
              f"{np.nanmedian(f[:, 0]):.0f}/{np.nanpercentile(f[:, 0], 90):.0f}, {np.nanmedian(f[:, 1]):,.0f}, {np.nanmedian(f[:, 2]):,.0f}, {np.isnan(f[:, 0]).mean():.0%}")
        if "waiting" not in n:
            T += [a[0], b[0], s("16-23", 0.)[0], s("16-23", 1.)[0]]
    print("TOTAL of the ten ready accounts: 2024-26 +0 {:,.0f}, +1 {:,.0f}; 2016-23 +0 {:,.0f}, +1 {:,.0f}".format(*T))


if __name__ == "__main__":
    main()
