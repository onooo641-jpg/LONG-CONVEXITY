"""Every stat for a $10K account at each CFD firm: runs of cfdbestsize_20261224 plus 2016-23 at +1 point (nothing is chosen).
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfd10k_20261224"""
import multiprocessing as mp
import os
import pickle

import numpy as np

import scripts.cfdbestsize_20261224 as S

A, C, G, Q = S.A, S.C, S.G, S.Q
CACHE = "data/cache/cfd10k_events.pkl"
N = [n for n in S.P if 10 in S.P[n]]


def old():
    if os.path.exists(CACHE):
        return pickle.load(open(CACHE, "rb"))
    C.setup()
    A.NZ = G["nz"]
    Q.reset_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))   # as allfirms_20261223
    A.BK = {n: v for n, v in A.book().items() if n in N}
    with mp.get_context("fork").Pool(4) as p:
        r = {j: (v, f) for j, v, f in p.imap_unordered(A.job, [(n, "16-23", 1.) for n in N])}
    pickle.dump(r, open(CACHE, "wb"))
    return r


def before(n, evs):
    """Fees paid before the first payout and its size, at $10K."""
    base = 200 if "200K" in n else 100
    k, o = S.P[n][10] / S.P[n][base], []
    for ev in evs:
        i = next((i for i, a in enumerate(ev) if a >= 500), None)
        if i is None:
            o.append((np.inf, np.nan))
            continue
        fee = 0.
        for a in ev[:i]:
            if a < 0:
                b = -a
                e = 5. if "FXIFY" in n and b > S.P[n][base] + 1 else 0.
                fee += b if b <= 10 else e + (b - e) * k
        pay = ev[i] * 10 / base
        o.append((fee, pay - 15. * (pay < 500)))
    return np.array(o)


def main():
    r, w = S.events(), old()
    k = lambda a, x: np.sort(a)[int(np.ceil(x * len(a))) - 1]
    print("$10K account | price | profit/yr | +1 point | 2016-23 +1 point | bad luck (5%) | losing | fees/yr | profit / fees | out of pocket typical / bad | first payout | fees before it, worse market 50 / 80 / 95%")
    for n in N:
        e0, e1, e2 = r[(n, "24-26", 0.)][1], r[(n, "24-26", 1.)][1], w[(n, "16-23", 1.)][1]
        m0, m1, m2 = (S.money(n, e, 10) for e in (e0, e1, e2))
        net = m0[:, 0].mean() * .985
        b1, b2 = before(n, e1), before(n, e2)
        q = " / ".join(f"{max(k(b1[:, 0], x), k(b2[:, 0], x)):,.0f}" for x in (.5, .8, .95))
        chk = S.money(n, e2, 200 if "200K" in n else 100)[:, 0].mean() * .985
        print(f"  {n:36s} | {S.P[n][10]:,.0f} | {net:,.0f} | {m1[:, 0].mean() * .985:,.0f} | {m2[:, 0].mean() * .985:,.0f} | {np.percentile(m0[:, 0], 5):,.0f} | {np.mean(m0[:, 0] < 0):.1%} | {m0[:, 1].mean():,.0f} | {net / m0[:, 1].mean():.0%}"
              f" | {np.median(m1[:, 2]):,.0f} / {np.percentile(m1[:, 2], 90):,.0f} | {np.nanmedian(b1[:, 1]):,.0f} | {q}   (check: published size 2016-23 {chk:,.0f} against {w[(n, '16-23', 1.)][0][:, 0].mean():,.0f})")


if __name__ == "__main__":
    main()
