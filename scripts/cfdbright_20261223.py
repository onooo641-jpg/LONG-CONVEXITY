"""CFDBIG3 Part 2a check: BrightFunded sizes on the main engine (cash, losing histories) and tries to the first payout.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdbright_20261223
"""
import multiprocessing as mp

import numpy as np

import scripts.cfdfour_tries_20261223 as T

L, C, G = T.L, T.C, T.G
N = "BrightFunded 2-Step Bright 100K"
CS = ((.01, .01), (.0125, .01), (.0125, .0125), (.015, .0125), (.015, .015), (.02, .0125))


def main():
    L.P.clear()
    L.P.update(T.X.table())
    C.setup()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    L.B.engine()
    with mp.get_context("fork").Pool(3) as p:
        r = dict(p.imap_unordered(L.job, [(N, q, *c, x, 200, True) for c in CS for q in ("16-23", "24-26") for x in (0., 1., 2.)]))
        for c in CS:
            print(c, " | ".join(q + " " + " / ".join(f"{C.stat(r[(N, q, *c, x, 200, True)])[0]:,.0f}" for x in (0., 1., 2.)) + " lose {2:.0%} cash {3:,.0f}/{4:,.0f}".format(*C.stat(r[(N, q, *c, 1., 200, True)])) for q in ("16-23", "24-26")), flush=True)
        for x in p.imap(T.job, [(N, *c) for c in ((.01, .01), (.015, .0125))]):
            print(x)


if __name__ == "__main__":
    main()
