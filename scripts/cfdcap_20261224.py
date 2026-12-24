"""CFDSWAP Part 2 (docs/PREREG_CFDSWAP_20261224.md): position cap 0.6 / 0.8 x index leverage instead of 0.4.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdcap_20261224
"""
import copy
import multiprocessing as mp

import numpy as np

import scripts.allfirms_20261223 as A
import scripts.cfdswap_20261224 as S

C, G, B, Q = A.C, A.G, A.B, A.Q
U, V = (.01, .015, .02), (.005, .0075, .01, .0125)
SET = {  # name: plan in use, caps, challenge risks, funded risks
    "WSFunded Ultra 100K": ("WSFunded Ultra 100K", (12, 16), U, V), "WSFunded Stellar": ("WSFunded Ultra 100K", (6, 8), U, V),
    "WSFunded Rapid": ("WSFunded Ultra 100K", (6, 8), U, V), "BrightFunded Bright 100K": ("BrightFunded Bright 100K", (12, 16), U[:2], V),
    "FXIFY Pay Later 200K": ("FXIFY Pay Later 200K", (6, 8), U[:2], V[:2]), "FTMO 2-Step Swing 100K": ("FTMO 2-Step Swing 100K", (9, 12), (.0075, .01), (.0075, .01))}


def job(j):
    n, q, lev, er, rf, x, nh = j
    if lev is None:
        return j, A.job((n, q, x))[1][:nh]
    R = copy.deepcopy((A.BK | S.CD)[n][0])
    R["tlock"] = True
    if "Swing" in n:
        G["nz"] = np.zeros(len(G["real"]), bool)
    te, tf = C.frame(R, lev, er, x), C.frame(R, lev, rf, x)
    G["nz"] = A.NZ
    return j, np.array([G["sim"](C.lay(tf, p), R, C.LO, C.HI, te=C.lay(te, p))[:2] for p in G["paths"][q][:nh]])


def main():
    C.setup()
    A.NZ = G["nz"]
    Q.reset_engine()
    G["pro"] = B.pro_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    A.BK, S.CD = A.book(8), S.cands()
    with mp.get_context("fork").Pool(4) as p:
        g = dict(p.imap_unordered(job, [(n, "16-23", v, e, f, 1., 60) for n, c in SET.items() for v in c[1] for e in c[2] for f in c[3]]))
        use = {(n, v): max(((e, f) for e in c[2] for f in c[3]), key=lambda k: g[(n, "16-23", v, *k, 1., 60)][:, 0].mean()) for n, c in SET.items() for v in c[1]}
        use |= {(c[0], None): (None, None) for c in SET.values()}
        r = dict(p.imap_unordered(job, [(n, q, v, *k, x, 200) for (n, v), k in use.items() for q in ("16-23", "24-26") for x in (0., 1., 2., 3.)]))
    s = lambda k, q, x: C.stat(r[(k[0], q, k[1], *use[k], x, 200)])
    print("account, cap | risk challenge/funded | 2024-26 +0 / +1 / +2 / +3 | losing (+1) | cash typical/bad (+1) | 2016-23 +0 / +1 / +2 / +3 | against the setting in use (+1 new, +2 new, +1 old, +3 new; cash)")
    for k in sorted(use, key=str):
        a, b = [s(k, "24-26", x) for x in (0., 1., 2., 3.)], [s(k, "16-23", x) for x in (0., 1., 2., 3.)]
        t = f"  {k[0]:26s} {'in use' if k[1] is None else f'{k[1]}x':6s} | " + ("       -     " if k[1] is None else f"{use[k][0]:.2%}/{use[k][1]:.2%}") + " | " + " / ".join(f"{v[0]:,.0f}" for v in a) + f" | {a[1][2]:.1%} | {a[1][3]:,.0f}/{a[1][4]:,.0f} | " + " / ".join(f"{v[0]:,.0f}" for v in b)
        if k[1] is not None:
            o = (SET[k[0]][0], None)
            z = [a[1][0] / s(o, "24-26", 1.)[0], a[2][0] / s(o, "24-26", 2.)[0], b[1][0] / s(o, "16-23", 1.)[0], a[3][0] / s(o, "24-26", 3.)[0], a[1][3] / s(o, "24-26", 1.)[3]]
            ok = a[1][0] >= 1e4 and a[1][0] >= 2 * a[1][3] and a[1][2] <= .10 and b[1][0] >= 0 and min(z[:3]) >= 1.1 and z[3] >= 1 and z[4] <= 1.5
            t += " | " + " ".join(f"{v:.2f}x" for v in z[:4]) + f" cash {z[4]:.2f}x: {'BETTER' if ok else 'no'}"
        print(t)


if __name__ == "__main__":
    main()
