"""All fees paid per year at every passing CFD account (same runs as scripts/allfirms_20261223.py; nothing is chosen).
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.allfees_20261224"""
import multiprocessing as mp

import numpy as np

import scripts.allfirms_20261223 as A

C, G, Q, B = A.C, A.G, A.Q, A.B
YRS = (np.datetime64(C.HI) - np.datetime64(C.LO)) / np.timedelta64(1, "D") / 365.25
A.first = lambda ev: (-sum(e[1] for e in ev if e[1] < 0) / YRS, sum(e[1] for e in ev if e[1] > 0) / YRS, sum(e[1] < 0 for e in ev) / YRS)


def main():
    C.setup()
    A.NZ = G["nz"]
    Q.reset_engine()
    G["pro"] = B.pro_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    A.BK = A.book()
    with mp.get_context("fork").Pool(4) as p:
        r = {j[0]: (C.stat(v), np.array(f, float).mean(0)) for j, v, f in p.imap_unordered(A.job, [(n, "24-26", 0.) for n in A.BK])}
    print("account, 2024-26, +0 points | average $/yr | all fees a year | fee events a year | payouts a year | profit / fees")
    for n in A.BK:
        s, (fee, pay, k) = r[n]
        print(f"  {n:36s} | {s[0]:,.0f} | {fee:,.0f} | {k:.1f} | {pay:,.0f} | {s[0] / fee:.0%}")


if __name__ == "__main__":
    main()
