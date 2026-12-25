"""CFD10K66, published sizes: every CFD account at 66% of the edge (docs/PREREG_CFD10K66_20261224.md).
(env as cfdlast) uv run python -u -m scripts.cfdall66_20261224"""
import multiprocessing as mp

import numpy as np

import scripts.cfdbestsize_20261224 as S
import scripts.cfdlast_20261224 as T

A, C, G, Q = T.A, T.C, T.G, T.Q


def job(j):
    G["real"] = TR[j[0]]
    n = j[1]
    v = S.money(n, [[a for _, a in e] for e in A.job((n, j[2], 0.))[2]], 200 if "200K" in n else 100)
    v[:, 0] *= .985
    return j, (v[:, 0].mean(), np.percentile(v[:, 0], 5), np.mean(v[:, 0] < 0), v[:, 1].mean())


def main():
    global TR
    C.setup()
    A.NZ = G["nz"]
    Q.reset_engine()
    G["pro"] = S.B.pro_engine()
    t = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    yr = np.array([str(d)[:4] for d in t.day])
    TR = {"full": t, "66": T.shrink(T.slip(t, yr), yr, T.SHARE)}
    A.BK = {n: v for n, v in A.book().items() if n in S.P}
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(e, n, q) for e in TR for n in A.BK for q in ("16-23", "24-26")]))
    print(f"account | full edge 2024-26 (check) | {T.LAB}: 2024-26 | 2016-23 | bad luck 2024-26 | losing | fees a year")
    for n in A.BK:
        a, b, c = r[("full", n, "24-26")], r[("66", n, "24-26")], r[("66", n, "16-23")]
        print(f"{n} | {a[0]:,.0f} | {b[0]:,.0f} | {c[0]:,.0f} | {b[1]:,.0f} | {b[2]:.1%} | {b[3]:,.0f}")


if __name__ == "__main__":
    main()
