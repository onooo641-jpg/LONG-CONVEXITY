"""CFDLAST, description only: FundingPips Flex 2% against 3% at every size (same histories; one point worse fills, 66% and full edge).
(env as cfdlast) uv run python -u -m scripts.cfdlastsizes_20261224"""
import copy
import multiprocessing as mp

import numpy as np

import scripts.cfdlast_20261224 as T

K, A, C, G, Q, F, N = T.K, T.A, T.C, T.G, T.Q, T.F, T.N
PRICE = {5: (52, 66), 10: (77, 111), 25: (192, 255), 50: (269, 353), 100: (529, 666)}


def job(j):
    e, day, q = j
    G["real"], G["nz"] = T.TR[e], T.NEWS
    A.NZ, A.BK = G["nz"], copy.deepcopy(T.BK)
    T.limit(A.BK[N][0], day)
    ev = A.job((N, q, 0.))[2]
    return j, [np.array([a for _, a in x]) for x in ev]


def main():
    t = K.trades()[0]
    yr = np.array([str(d)[:4] for d in t.day])
    px0 = float(t.px.iloc[-1])
    C.setup()
    Q.reset_engine()
    T.BK = A.book()
    T.NEWS = T.news(t)
    G["skip"], G["real"] = np.zeros(len(t), bool), t
    C.lay_paths()
    s = T.slip(t, yr)
    T.TR = {"full": F.worse(s, 1, px0), "66": F.worse(T.shrink(s, yr, T.SHARE), 1, px0)}
    b, so = T.TR["66"].copy(), np.flatnonzero(s.pts <= -.98 * s.S)              # the 1% stress of cfdlast
    i = b.index[np.random.default_rng(7).choice(so, int(len(so) / 100), replace=False)]
    b.loc[i, "pts"] = -2.5 * b.S[i]
    b["mae"] = np.maximum(b.mae, -b.pts)
    T.TR["66, 1% bad stops"] = b
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(e, d, q) for e in T.TR for d in (.02, .03) for q in K.POOL]))
    print("size | edge | market | 2%: profit, fees | 3%: profit, fees | profit gain")
    for z, pr in PRICE.items():
        for e in T.TR:
            for q in K.POOL:
                o = []
                for d, fee in zip((.02, .03), pr):
                    x = [(np.where(a < 0, -fee, a * z / 100 - np.where(a * z / 100 < 500, 15, 0)).sum() / T.YRS, fee * (a < 0).sum() / T.YRS) for a in r[(e, d, q)]]
                    o.append(np.mean(x, 0))
                print(f"${z}K | {e} | {q} | {o[0][0]:,.0f}, {o[0][1]:,.0f} | {o[1][0]:,.0f}, {o[1][1]:,.0f} | {o[0][0] - o[1][0]:+,.0f}")


if __name__ == "__main__":
    main()
