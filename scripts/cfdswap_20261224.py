"""CFDSWAP (docs/PREREG_CFDSWAP_20261224.md): other plans at cleared CFD firms against the plan in use.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdswap_20261224
"""
import copy
import datetime as dt
import multiprocessing as mp

import numpy as np

import scripts.allfirms_20261223 as A

C, G, X, B, Q = A.C, A.G, A.X, A.B, A.Q
ER, RF = (.01, .015, .02), (.005, .0075, .01, .0125)


def cands():
    """name: rules, (challenge, funded) sizing, skip news days, challenge risks, funded risks, plan it would replace."""
    two = lambda a, b, d, m, **k: [{**X.ev(t, d, m, **{q: v for q, v in k.items() if q != "min_pd"}), **({"min_pd": k["min_pd"], "pd_pct": .005} if "min_pd" in k else {})} for t in (a, b)]
    p = lambda fee, e, f, **k: dict(size=1e5, fee=fee, evals=e, funded=f, **k)
    ult, flex, fin, fx, bb = "WSFunded Ultra 100K", "FundingPips 1-Step Flex 100K", "Finotive 1-Phase 100K", "FXIFY Pay Later 200K", "Blueberry Flex 1-Step 100K"
    fp = (.005, .0075, .009)
    elite = p(2800., [], {**X.fu(1.0, .10, ("every", 14), split=.8, trail=True, lock=0.0, buffer=.05), "min_pd": 5})
    return {
        "WSFunded Stellar": (p(659., two(.08, .05, .04, .12, min_days=4), X.fu(.04, .12, ("every", 15), split=.8, first=30)), (4, 4), False, ER, RF, ult),
        "WSFunded Rapid": (p(529., [X.ev(.10, .04, .06, min_days=4)], X.fu(.04, .06, ("every", 10), split=.8, first=30)), (4, 4), False, ER, RF, ult),
        "WSFunded Power": (p(9.99, [X.ev(.06, .03, .06, min_days=4)], {**X.fu(.03, .06, ("every", 14), split=.8, trail=True, lock=9.0, basis="balance", cons=.20, buffer=.03), "min_pd": 3}, activation=540.),
                           (4, 4), False, (.01,), (.005, .0075, .01), ult),
        "FundingPips 2-Step Standard": (p(652., two(.08, .05, .05, .10, min_days=3), X.fu(.05, .10, ("every", 14), split=.8)), (20, 5), False, ER, fp, flex),
        "FundingPips 2-Step Flex": (p(555., two(.10, .08, .04, .12, min_days=1), X.fu(.04, .12, ("every", 14), split=.8)), (20, 5), False, ER, fp, flex),
        "Finotive 2-Step": (p(595., two(.075, .05, .045, .09, min_pd=2), {**X.fu(.045, .09, ("every", 7), split=.8, strike=(.02, 5, .1)), "min_pd": 2}), (10, 10), False, ER, RF, fin),
        "Finotive 2-Step Pro": (None, (10, 10), False, ER, RF, "Finotive 1-Phase Pro 100K"),
        "FXIFY Two Phase Classic": (p(549., two(.05, .10, .04, .10, min_days=4, basis="balance"), X.fu(.04, .10, ("every", 14), split=.8, basis="balance", cons=.25)), (4, 4), False, ER, RF, fx),
        "Blueberry Instant Elite (sizing 4)": (elite, (4, 4), True, (.01,), RF, bb),
        "Blueberry Instant Elite (sizing 8)": (elite, (8, 8), True, (.01,), RF, bb),
    }


def job(j):
    n, q, er, rf, x, nh = j
    if er is None:                                             # the plan in use, adopted settings
        k, v, _ = A.job((n, q, x))
        return j, v[:nh]
    R, lev, skip = CD[n][:3]
    if R is None:
        d, ns = G["real"], G["pro"]
        ns["LEV"] = 10
        a, o = {**B.FP.arr(d), "mfe": d.mfe.to_numpy()}, []
        for i, sh in G["paths"][q][:nh]:
            p = {k: a[k][i] for k in ("S", "px", "pts", "mae", "nz", "mfe")}
            p["day"] = np.array([y + dt.timedelta(int(s)) for y, s in zip(a["day"][i], sh)], dtype=object)
            o.append(ns["replay"](p, "2-Step Pro", C.LO, C.HI, ("risk", er, rf), extra=x, tlock=True)[:2])
        return j, np.array(o)
    R = copy.deepcopy(R)
    R["tlock"] = True
    te, tf, sk = C.frame(R, lev[0], er, x), C.frame(R, lev[1], rf, x), G["skip"] if skip else None
    return j, np.array([G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk))[:2] for p in G["paths"][q][:nh]])


def main():
    global CD
    C.setup()
    A.NZ = G["nz"]
    Q.reset_engine()
    G["pro"] = B.pro_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    A.BK, CD = A.book(8), cands()
    with mp.get_context("fork").Pool(4) as p:
        g = dict(p.imap_unordered(job, [(n, "16-23", e, f, 1., 60) for n, c in CD.items() for e in c[3] for f in c[4]]))
        pick = {n: max(((e, f) for e in c[3] for f in c[4]), key=lambda k: g[(n, "16-23", *k, 1., 60)][:, 0].mean()) for n, c in CD.items()}
        use = {n: pick[n] for n in CD} | {c[5]: (None, None) for c in CD.values()}
        r = dict(p.imap_unordered(job, [(n, q, *k, x, 200) for n, k in use.items() for q in ("16-23", "24-26") for x in (0., 1., 2.)]))
    s = lambda n, q, x: C.stat(r[(n, q, *use[n], x, 200)])
    print("plan | risk challenge/funded | 2024-26 +0 / +1 / +2 | losing (+1) | cash typical/bad (+1) | 2016-23 +0 / +1 / +2 | account verdict | against the plan in use (+1 new era, +2, +1 old era; cash)")
    for n, k in use.items():
        a, b = [s(n, "24-26", x) for x in (0., 1., 2.)], [s(n, "16-23", x) for x in (0., 1., 2.)]
        ok = a[1][0] >= 1e4 and a[1][0] >= 2 * a[1][3] and a[1][2] <= .10 and b[1][0] >= 0 and a[2][0] > 0
        t = f"  {n:36s} | " + ("in use" if k[0] is None else f"{k[0]:.2%}/{k[1]:.2%}") + " | " + " / ".join(f"{v[0]:,.0f}" for v in a) + f" | {a[1][2]:.1%} | {a[1][3]:,.0f}/{a[1][4]:,.0f} | " + " / ".join(f"{v[0]:,.0f}" for v in b)
        if k[0] is not None:
            o = CD[n][5]
            z = [a[1][0] / s(o, "24-26", 1.)[0], a[2][0] / s(o, "24-26", 2.)[0], b[1][0] / s(o, "16-23", 1.)[0], a[1][3] / s(o, "24-26", 1.)[3]]
            t += f" | {'PASS' if ok else 'fail'} | {z[0]:.2f}x {z[1]:.2f}x {z[2]:.2f}x cash {z[3]:.2f}x: {'SWAP' if ok and min(z[:3]) >= 1.1 and z[3] <= 1.5 else 'no swap'}"
        print(t)


if __name__ == "__main__":
    main()
