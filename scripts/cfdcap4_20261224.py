"""WSFunded Ultra if its "4 profitable days" is read the strict way (docs/PREREG_CFDSWAP_20261224.md, last check).

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdcap4_20261224
"""
import copy
import multiprocessing as mp

import numpy as np

import scripts.allfirms_20261223 as A
import scripts.cfdcap3_20261224 as H

C, G = A.C, A.G


def main():
    C.setup()
    G["real"], G["nz"], _ = H.held(G["real"], np.load("data/cache/cfdbig_mfe.npy"))
    A.NZ = G["nz"]
    A.Q.reset_engine()
    bk, A.BK = A.book(), {}
    for v in (8, 12, 16):
        R0, _, r, sk = bk["WSFunded Ultra 100K"]
        for m in "0ab":
            R = copy.deepcopy(R0)
            if m != "0":
                for e in R["evals"]:
                    e.update(min_pd=4, pd_pct=.005)
            if m == "b":
                R["funded"].update(min_pd=4, pd_pct=.005)
            A.BK[(v, m)] = (R, (v, v), r, sk)
    js = [(k, q, x) for k in A.BK for q in ("24-26", "16-23") for x in (0., 1.)]
    with mp.get_context("fork").Pool(4) as p:
        e = {j[:3]: C.stat(v) for j, v, _ in p.imap_unordered(A.job, js)}
    for m, t in (("0", "4 trading days (as modelled)"), ("a", "4 profitable days per phase"), ("b", "4 profitable days per phase and per payout")):
        print(t)
        for v in (8, 12, 16):
            s = [e[((v, m), q, x)] for q, x in (("24-26", 0.), ("24-26", 1.), ("16-23", 0.), ("16-23", 1.))]
            b = [e[((8, m), q, 1.)][0] for q in ("24-26", "16-23")]
            print(f"  {v:>2}x | 2024-26 {s[0][0]:,.0f} / {s[1][0]:,.0f} | losing {s[1][2]:.1%} | cash {s[1][3]:,.0f}/{s[1][4]:,.0f} | 2016-23 {s[2][0]:,.0f} / {s[3][0]:,.0f} | against 8x {s[1][0] / b[0]:.2f}x {s[3][0] / b[1]:.2f}x")


if __name__ == "__main__":
    main()
