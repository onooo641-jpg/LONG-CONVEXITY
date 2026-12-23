"""CFDBIG Part 0 (docs/PREREG_CFDBIG_20261223.md): ceiling of state-dependent sizing, i.i.d. trades, average reward per year.

uv run python -u -m scripts.cfdbig0_20261223
"""
import multiprocessing as mp
import pickle

import numpy as np

D = pickle.load(open("data/cache/cfdboot_prep.pkl", "rb"))["real"]
Y = D.day.astype(str).str[:4].astype(int).to_numpy()
POOL = {"16-23": (Y >= 2016) & (Y <= 2023), "24-26": Y >= 2024}
A = np.array([.0025, .00375, .005, .0075, .01, .0125, .015, .02, .025, .03])
H = .001                                                       # balance grid step
CYC = {14: 10, 7: 5}
# target(s), eval daily, dd, funded daily, cycle days, split, fee, lev eval, lev funded, funded risk cap
F = {"fpips": ([.12], .03, .12, .03, 14, .80, 666, 20, 5, .01), "venus": ([.08], .06, .15, .06, 14, .95, 450, 20, 20, .03),
     "fin1": ([.10], .04, .075, .04, 7, .80, 650, 10, 10, .015), "finpro": ([.10], .04, .075, .04, 7, 1.0, 914, 10, 10, .015),
     "blue": ([.10], .04, .06, .04, 14, .80, 605, 8, 8, .0125)}


def trans(pool, dd, daily, lev, top, extra=1.0):
    d = D[POOL[pool]]
    cost = .000075 * d.px.to_numpy() + extra
    r, m = (d.pts.to_numpy() - cost) / d.S.to_numpy(), (d.mae.to_numpy() + cost) / d.S.to_numpy()
    cap = lev * d.S.to_numpy() / d.px.to_numpy()
    g = np.arange(round(-dd / H) + 1, round(top / H) + 1) * H
    n, P, L = len(g), np.zeros((len(A), len(g), len(g))), np.zeros((len(A), len(g)))
    for a, x in enumerate(A):
        q = np.minimum(x, cap)
        for i, b in enumerate(g):
            lost = (b - q * m <= -dd + 1e-12) | (q * m >= daily)
            nb = np.clip((b + q * r - g[0]) / H, 0, n - 1 - 1e-9)[~lost]
            k = nb.astype(int)
            P[a, i] = (np.bincount(k, 1 - (nb - k), n) + np.bincount(np.minimum(k + 1, n - 1), nb - k, n)) / len(d)
            L[a, i] = lost.mean()
    return g, P, L


def solve(P, L, mask, g0, term, thr=None, days=None, pay=None):
    """value of one phase at per-day cost g0. Challenge: thr = target index, term = value on passing. Funded: days/pay."""
    n = P.shape[1]
    big = np.where(mask, 0.0, -1e12)
    if thr is not None:
        V = np.zeros(n)
        for _ in range(1500):
            W = V.copy()
            W[thr:] = term
            N = (P @ W - g0 + big).max(0)
            if np.abs(N - V).max() < .5:
                break
            V = N
        return N
    V = np.zeros(n)
    for _ in range(400):
        W = pay(V)
        for _ in range(days):
            W = (P @ W - g0 + big).max(0)
        if np.abs(W - V).max() < .5:
            break
        V = W
    return W


def rate(f, pool, mode):
    tg, ed, dd, fd, cyc, sp, fee, le, lf, rcap = F[f]
    ge, Pe, Le = trans(pool, dd, ed, le, .16)
    gf, Pf, Lf = trans(pool, dd, fd, lf, .30)
    z, thr = np.argmin(abs(gf)), int(np.ceil((tg[0] - ge[0]) / H - 1e-9))
    pos = np.maximum(gf, 0) * 1e5 * sp
    ok = A <= rcap + 1e-9

    def pay(V):
        full = np.where(gf > 1e-9, pos + V[z], V)
        return np.maximum(full, V) if mode.endswith("+leave") else full

    def val(me, mf, g0):
        vf = solve(Pf, Lf, mf, g0, None, days=CYC[cyc], pay=pay)[z]
        return solve(Pe, Le, me, g0, vf, thr=thr)[np.argmin(abs(ge))] - fee

    def root(me, mf):
        lo, hi = -100.0, 1500.0
        for _ in range(13):
            md = (lo + hi) / 2
            lo, hi = (md, hi) if val(me, mf, md) > 0 else (lo, md)
        return lo * 252

    flat = lambda n, a: np.arange(len(A))[:, None].repeat(n, 1) == a
    if mode == "flat":
        return max((root(flat(len(ge), e), flat(len(gf), r)), A[e], A[r]) for e in range(3, 8) for r in range(1, 9) if ok[r])
    b = rate_flat[(f, pool)]
    e0, r0 = np.argmin(abs(A - b[1])), np.argmin(abs(A - b[2]))
    me, mf = np.ones((len(A), len(ge)), bool), np.repeat(ok[:, None], len(gf), 1)
    if mode.startswith("allowed"):
        me &= (np.arange(len(A))[:, None] <= e0) | (ge > -1e-9)[None]
        mf &= (np.arange(len(A))[:, None] <= r0) | (gf > -1e-9)[None]
    return (root(me, mf), 0, 0)


rate_flat = {}


def job(j):
    return j, rate(*j)


if __name__ == "__main__":
    ks = [(f, p) for f in F for p in POOL]
    with mp.get_context("fork").Pool(4) as p:
        for (f, q, _), v in p.imap_unordered(job, [(*k, "flat") for k in ks]):
            rate_flat[(f, q)] = v
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(*k, m) for k in ks for m in ("free", "allowed", "allowed+leave")]))
    print("i.i.d. trades, +1 point, $/yr on 100K before FX: best flat (challenge/funded risk) | any size anywhere | never larger below the start | + may leave profit in")
    for f, q in ks:
        b = rate_flat[(f, q)]
        print(f"  {f:7s} {q}  flat {b[0]:>8,.0f} ({b[1]:.2%}/{b[2]:.3%}) | " + " | ".join(f"{r[(f, q, m)][0]:>8,.0f} ({r[(f, q, m)][0] / b[0]:.2f}x)" for m in ("free", "allowed", "allowed+leave")))
