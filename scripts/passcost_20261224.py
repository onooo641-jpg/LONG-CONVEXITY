"""Fees paid until the first payout at every passing CFD account: 50 / 80 / 95 / 99% of simulated histories (runs of allfirms_20261223, +1 point; nothing is chosen).
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.passcost_20261224"""
import multiprocessing as mp

import numpy as np

import scripts.allfirms_20261223 as A

C, G, Q, B = A.C, A.G, A.Q, A.B


def main():
    C.setup()
    A.NZ = G["nz"]
    Q.reset_engine()
    G["pro"] = B.pro_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    A.BK = A.book()
    with mp.get_context("fork").Pool(4) as p:
        r = {j[:2]: np.array(f, float) for j, v, f in p.imap_unordered(A.job, [(n, q, 1.) for n in A.BK for q in ("24-26", "16-23")])}
    print("account | fees until the first payout in 50 / 80 / 95 / 99% of 200 histories, 2024-26 || 2016-23 | paid with the first fee only, 2024-26 / 2016-23 | never paid")
    for n in A.BK:
        o, w, z = [], [], []
        for q in ("24-26", "16-23"):
            f = np.sort(np.where(np.isnan(r[(n, q)][:, 0]), np.inf, r[(n, q)][:, 2]))
            o.append(" / ".join(f"{f[int(np.ceil(x * len(f))) - 1]:,.0f}" for x in (.5, .8, .95, .99)))
            w.append(f"{np.mean(f <= f[0] + 1):.0%} (${f[0]:,.0f})")
            z.append(f"{np.mean(np.isinf(f)):.0%}")
        print(f"  {n:36s} | {o[0]} || {o[1]} | {' / '.join(w)} | {' / '.join(z)}")


if __name__ == "__main__":
    main()
