"""CFDSURVIVE (docs/PREREG_CFDSURVIVE_20261224.md): how much of the present setting's edge survives, then the accounts at that share.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdsurvive_20261224"""
import itertools
import multiprocessing as mp

import numpy as np

import scripts.cfdluck_20261224 as K
import scripts.cfdproof_20261224 as P

A, C, G, Q, FP = K.A, K.C, K.G, K.Q, K.FP
GRID, BOT = P.GRID, P.BOT


def job(j):
    n, q = j
    return j, A.job((n, q, 0.))[1][:, 0]


def halves(S, S2, N, nb, own, nei):
    """Over every split into equal halves: (picking, other) sums for settings like ours, and the slopes."""
    Y = len(S)
    pi, ot, sl, cnt = [], [], [], []
    for h in itertools.combinations(range(Y), Y // 2):
        a = np.zeros(Y, bool)
        a[list(h)] = True
        n = N[a].sum(0)
        m = S[a].sum(0) / n
        t = m / (S2[a].sum(0) / n - m ** 2) ** .5 * n ** .5
        o = S[~a].sum(0) / N[~a].sum(0)
        k = (np.argsort(np.argsort(-t)) < own) & (np.argsort(np.argsort(-(nb @ t))) < nei)
        pi.append(m[k].sum()); ot.append(o[k].sum()); cnt.append(k.sum())
        c = m - m.mean()
        sl.append((c @ o) / (c @ c))
    return sum(ot) / sum(pi), sum(pi) / sum(cnt), sum(ot) / sum(cnt), np.mean(sl), np.mean(cnt)


def two(S, N, b):
    m = S.sum(0) / N.sum(0)
    s14 = 2 * b / (1 + b)
    mid = m.mean()
    true = mid + s14 * (m[BOT] - mid)
    return true / m[BOT], mid, s14, true, m[BOT]


def main():
    P.NQ = P.L.tables("NQ")
    with mp.get_context("fork").Pool(4) as p:
        R = p.map(P.cell, GRID, chunksize=6)
    S, S2, N = (np.zeros((14, len(GRID))) for _ in range(3))
    for j, (d, r) in enumerate(R):
        k = (d >= np.datetime64("2013-01-01")) & (d < np.datetime64("2026-10-29"))
        y, x = d[k].astype("datetime64[Y]").astype(int) + 1970 - 2013, r[k]
        S[:, j], S2[:, j], N[:, j] = (np.bincount(y, w, 14) for w in (x, x * x, np.ones(len(x))))
    ax = [sorted({g[i] for g in GRID}) for i in range(3)]
    pos = np.array([[ax[i].index(g[i]) for i in range(3)] for g in GRID])
    nb = (np.abs(pos[:, None] - pos[None]).max(2) <= 1).astype(float)
    nb /= nb.sum(1, keepdims=True)
    s1, a, o, b, c = halves(S, S2, N, nb, 7, 4)
    print(f"Method 1, settings like ours: picking half {a:+.3f}, other half {o:+.3f}, {c:.1f} settings a split -> {s1:.0%} survives")
    s2, mid, s14, true, own = two(S, N, b)
    lo = []
    for y in range(14):                                        # leave one year out: 13 years, halves of 6 and 7
        k = np.arange(14) != y
        lo.append(two(S[k], N[k], halves(S[k], S2[k], N[k], nb, 7, 4)[3])[0])
    print(f"Method 2, regression: middle {mid:+.3f}, slope on 7 years {b:.2f}, on 14 years {s14:.2f}; ours {own:+.3f} -> true {true:+.3f} = {s2:.0%} survives; leaving out one year {min(lo):.0%} to {max(lo):.0%}")
    d, r = R[BOT]
    f = lambda x, y: r[(d >= np.datetime64(x)) & (d < np.datetime64(y))]
    u, v = f("2010-01-01", "2016-01-01"), f("2016-01-01", "2024-01-01")
    g = np.random.default_rng(1)
    w = lambda z: np.array([np.concatenate([z[i:i + 20] for i in g.integers(0, len(z) - 20, len(z) // 20)]).mean() for _ in range(5000)])
    q = np.percentile(w(u) / w(v).clip(.02), (5, 95))
    print(f"Context: chosen on 2016-23 {v.mean():+.3f}, on 2010-15 {u.mean():+.3f} = {u.mean() / v.mean():.0%} (range {q[0]:.0%} to {q[1]:.0%})")
    head = min(s1, s2)
    print(f"Headline (the lower): {head:.0%}")

    t = K.trades()[0]
    yr = np.array([str(x)[:4] for x in t.day])
    C.setup()
    Q.reset_engine()
    A.BK = A.book()
    sk = dict(zip(G["real"].day, G["skip"]))
    G["skip"], h = np.array([sk.get(x, False) for x in t.day]), t.copy()
    for lo_, hi in K.POOL.values():
        m = (yr >= lo_) & (yr < hi)
        z, c, D = h.pts[m].to_numpy(), FP.FRAC * h.px[m].to_numpy(), h.S[m].to_numpy()
        k = z > 0
        x = (K.rr(t)[m].sum() * head + (c / D).sum() - (z[~k] / D[~k]).sum()) / (z[k] / D[k]).sum()
        h.loc[m, "pts"], h.loc[m, "mfe"] = np.where(k, z * x, z), np.where(k, np.maximum(h.mfe[m] * x, z * x), h.mfe[m])
    G["real"], G["nz"] = h, np.zeros(len(h), bool)
    A.NZ = G["nz"]
    C.lay_paths()
    with mp.get_context("fork").Pool(4) as p:
        v = dict(p.imap_unordered(job, [(n, q) for n in K.ACC for q in K.POOL]))
    print("Accounts at that share, average $/yr (losing histories)")
    for q in K.POOL:
        print(f"  {q}: total {sum(v[(n, q)].mean() for n in K.ACC):,.0f} | " + " | ".join(f"{n.split(' 1')[0].split(' 2')[0]} {v[(n, q)].mean():,.0f} ({np.mean(v[(n, q)] < 0):.0%})" for n in K.ACC))


if __name__ == "__main__":
    main()
