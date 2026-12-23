"""CFDBIG2 Addendum C (docs/PREREG_CFDBIG2_20261223.md): FTMO, BrightFunded, CTI, The5ers on confirmed rules, 1% risk, close at the target.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdfour_20261223
"""
import copy
import multiprocessing as mp

import numpy as np

import scripts.cfdlockscan_20261223 as L
import scripts.cfdfirms4_20261221 as F4

ev, fu = F4.ev, F4.fu


def prog(size, fee, tg, d, m, lev, every=14, refund=0, days=0, pd=0, fdays=0, cap=None):
    e = [{**ev(t, d, m, min_days=days), **({"min_pd": pd, "pd_pct": .005} if pd else {})} for t in tg]
    f = fu(d, m, ("every", every), split=.8, **({"min_days": fdays} if fdays else {}), **({"caps": [cap] * 600} if cap else {}))
    return dict(size=size, fee=fee, evals=e, funded=f, **({"refund_after": refund} if refund else {})), lev


def table(cap=None):
    return {
        "FTMO 2-Step 100K": prog(1e5, 594.0, (.10, .05), .05, .10, 20, refund=1, days=4, cap=cap),
        "FTMO 2-Step 200K": prog(2e5, 1188.0, (.10, .05), .05, .10, 20, refund=1, days=4, cap=cap),
        "FTMO 2-Step 100K low leverage": prog(1e5, 594.0, (.10, .05), .05, .10, 6, refund=1, days=4, cap=cap),
        "BrightFunded 2-Step Bright 100K": prog(1e5, 524.7, (.08, .05), .04, .08, 8, pd=3, cap=cap),
        "CTI 2-Step 100K": prog(1e5, 549.0, (.10, .05), .05, .10, 4, every=30, pd=3, fdays=10, cap=cap),
        "The5ers High Stakes 100K": prog(1e5, 545.0, (.10, .05), .05, .10, 8, pd=3, cap=cap),
        "The5ers High Stakes 100K low leverage": prog(1e5, 545.0, (.10, .05), .05, .10, 4, pd=3, cap=cap),
    }


def main():
    C = L.C
    L.P.clear()
    L.P.update(table())
    names = list(L.P)
    L.P.update({n + " [cap]": v for n, v in table(1e4).items()})
    C.setup()
    g = L.G
    g["real"] = g["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, g["real"].pts))
    L.B.engine()
    jobs = [(n, q, .01, .01, x, 200, True) for n in names for q in ("16-23", "24-26") for x in (0.0, 1.0, 2.0, 3.0)]
    jobs += [(n + " [cap]", "24-26", .01, .01, 1.0, 200, True) for n in names] + [(n, "24-26", .01, .01, 1.0, 200, False) for n in names]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(L.job, jobs))
    bad = [(j, v) for j, v in r.items() if isinstance(v, str)]
    print(bad[:3] if bad else "all simulated; mean $/yr over 200 histories, 1% risk")
    s = lambda n, q, x, k=True: C.stat(r[(n, q, .01, .01, x, 200, k)])
    print("program | 24-26 +0 / +1 / +2 / +3 pt | lose (+1) | cash 50%/90% | 16-23 +0 / +1 / +2 / +3 | payouts capped $10K (+1) | no lock (+1) | verdict")
    for n in names:
        a, b = [s(n, "24-26", x) for x in (0., 1., 2., 3.)], [s(n, "16-23", x) for x in (0., 1., 2., 3.)]
        ok = a[1][0] >= 1e4 and a[1][0] >= 2 * a[1][3] and a[1][2] <= .10 and b[1][0] >= 0 and a[2][0] > 0
        print(f"  {n:38s} " + " / ".join(f"{v[0]:,.0f}" for v in a) + f" | {a[1][2]:.0%} | {a[1][3]:,.0f}/{a[1][4]:,.0f} | " + " / ".join(f"{v[0]:,.0f}" for v in b)
              + f" | {s(n + ' [cap]', '24-26', 1.)[0]:,.0f} | {s(n, '24-26', 1., False)[0]:,.0f} | {'PASS' if ok else 'fail'}")


if __name__ == "__main__":
    main()
