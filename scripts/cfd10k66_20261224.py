"""CFD10K66 (docs/PREREG_CFD10K66_20261224.md): the $10K table at 66% of the edge.
(env as cfdlast) uv run python -u -m scripts.cfd10k66_20261224"""
import copy
import multiprocessing as mp

import numpy as np

import scripts.cfd10k_20261224 as O
import scripts.cfdlast_20261224 as T                                       # also makes A.job keep the dates

S, A, C, G, Q = O.S, O.A, O.C, O.G, O.Q
FP = T.N
F2 = FP + " (2% limit)"
AR = [(24, 0.), (24, 1.), (16, 1.), (16, 0.)]


def job(j):
    e, n, y, x = j
    G["real"] = TR[e]
    A.BK = copy.deepcopy(BK)
    if n == F2:
        T.limit(A.BK[FP][0], .02)
    _, _, ev = A.job((FP if n == F2 else n, {24: "24-26", 16: "16-23"}[y], x))
    am = [np.array([a for _, a in v]) for v in ev]
    days = []
    for v in ev:
        d = next((w for w, a in v if a > 0), None)
        d = None if d is None else d - v[0][0]
        days.append(np.inf if d is None else d.days if hasattr(d, "days") else d / np.timedelta64(1, "D"))
    return j, (am, np.array(days, float))


def main():
    global TR, BK
    C.setup()
    A.NZ = G["nz"]
    Q.reset_engine()
    t = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    yr = np.array([str(d)[:4] for d in t.day])
    TR = {"full": t, "66": T.shrink(T.slip(t, yr), yr, T.SHARE), "half": T.shrink(T.slip(t, yr), yr, .5)}
    BK = {n: v for n, v in A.book().items() if n in O.N}
    S.P[F2] = {10: 77., 100: 666.}                                    # the events carry the $666 fee; money() scales it to $77
    k = lambda a, x: np.sort(a)[int(np.ceil(x * len(a))) - 1]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(e, n, *a) for e in TR for n in [*O.N, F2] for a in AR]))
    print("account | price | profit/yr | weaker market 2016-23 (+1) | bad luck 5% | losing | fees/yr | profit / fees | out of pocket typical / bad | first payout | fees before it, worse market 50 / 80 / 95% | days typical / slow (90%)")
    for e in TR:
        print(e)
        for n in [*O.N, F2]:
            (a0, _), (a1, d1), (a2, _) = (r[(e, n, *a)] for a in AR[:3])
            m0, m1, m2 = (S.money(n, a, 10) for a in (a0, a1, a2))
            b1, b2 = O.before(n, a1), O.before(n, a2)
            net = m0[:, 0].mean() * .985
            print(f"  {n:38s} | {S.P[n][10]:,.0f} | {net:,.0f} | {m2[:, 0].mean() * .985:,.0f} | {np.percentile(m0[:, 0], 5):,.0f} | {np.mean(m0[:, 0] < 0):.1%} | {m0[:, 1].mean():,.0f} | {net / m0[:, 1].mean():.0%}"
                  f" | {np.median(m1[:, 2]):,.0f} / {np.percentile(m1[:, 2], 90):,.0f} | {np.nanmedian(b1[:, 1]):,.0f} | " + " / ".join(f"{max(k(b1[:, 0], x), k(b2[:, 0], x)):,.0f}" for x in (.5, .8, .95)) + f" | {np.median(d1):.0f} / {k(d1, .9):.0f}")
    ok = [n for n in O.N if "waiting" not in n and "Finotive" not in n and "WSFunded" not in n]
    print("published sizes, average $/yr after FX, normal fills: 2016-23 | 2024-26")
    for e in TR:
        x = {n: [S.money(n, r[(e, n, y, 0.)][0], 200 if "200K" in n else 100)[:, 0].mean() * .985 for y in (16, 24)] for n in ok}
        print(f"  {e}: six accounts {sum(v[0] for v in x.values()):,.0f} | {sum(v[1] for v in x.values()):,.0f}   " + "; ".join(f"{n[:16]} {v[0]:,.0f} / {v[1]:,.0f}" for n, v in x.items()))


if __name__ == "__main__":
    main()
