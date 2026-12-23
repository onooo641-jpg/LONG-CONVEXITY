"""CFDBIG3 Addendum A: My Flash Funding 2-Step 100K (6% + 6%, 4% daily, 8% static, 14-day payouts, 80%), price first, rules after.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdflash_20261223
"""
import multiprocessing as mp

import numpy as np

import scripts.cfdfour_20261223 as X

L, C = X.L, X.L.C


def main():
    L.P.clear()
    L.P.update({f"My Flash 2-Step 100K, sizing {v}x": X.prog(1e5, 463.9, (.06, .06), .04, .08, v) for v in (4, 8, 20)})
    C.setup()
    g = L.G
    g["real"] = g["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, g["real"].pts))
    L.B.engine()
    J = [(n, q, .01, .01, x, 200, True) for n in L.P for q in ("16-23", "24-26") for x in (0., 1., 2.)]
    with mp.get_context("fork").Pool(2) as p:
        r = dict(p.imap_unordered(L.job, J))
    for n in L.P:
        print(n, " | ".join(q + " " + " / ".join(f"{C.stat(r[(n, q, .01, .01, x, 200, True)])[0]:,.0f}" for x in (0., 1., 2.)) + " lose {2:.0%} cash {3:,.0f}/{4:,.0f}".format(*C.stat(r[(n, q, .01, .01, 1., 200, True)])) for q in ("16-23", "24-26")))


if __name__ == "__main__":
    main()
