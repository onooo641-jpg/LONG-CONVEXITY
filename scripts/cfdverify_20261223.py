"""CFDVERIFY (docs/PREREG_CFDVERIFY_20261223.md): WSFunded on official costs, Blueberry Flex 1-Step.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdverify_20261223
"""
import copy
import multiprocessing as mp

import numpy as np

import scripts.cfdfour_20261223 as X

L, C, G = X.L, X.L.C, X.L.G
WR, FR = [(e, f) for e in (.01, .015, .02) for f in (.01, .0125)], [(e, f) for e in (.005, .00625, .0075) for f in (.005, .00625, .0075)]


def wsf(fee, tg, d, m, first):
    e = [X.ev(t, d, m, min_days=4) for t in tg]
    return dict(size=1e5, fee=fee, evals=e, funded=X.fu(d, m, ("every", 10), split=.8, first=first, min_days=4)), 8


def flex(fee, lev):
    return dict(size=1e5, fee=fee, evals=[X.ev(.12, .03, .12)], funded=X.fu(.03, .12, ("every", 14), split=.85)), lev


W = {"WSFunded Ultra 100K": wsf(529., (.10, .05), .05, .10, 15), "WSFunded Classic 100K": wsf(563., (.08, .05), .05, .08, 15),
     "WSFunded Elite 100K": wsf(563., (.06, .06), .06, .06, 30)}
B = {f"Blueberry Flex 100K ${f} sizing {v}": flex(float(f), v) for v in (4, 8) for f in (500, 700, 900)}


def job(j):
    n, q, er, rf, x, nh = j
    R, lev = copy.deepcopy(L.P[n][0]), L.P[n][1]
    R["tlock"] = True
    te, tf, sk = C.frame(R, lev, er, x), C.frame(R, lev, rf, x), G["skip"] if n in B else None
    return j, np.array([G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk))[:2] for p in G["paths"][q][:nh]])


def tries(j):
    """Information only: challenges bought and days until the first payout, 2024-26 days, +1 point, chosen risks."""
    n, er, rf = j
    R, lev = copy.deepcopy(L.P[n][0]), L.P[n][1]
    R["tlock"] = True
    te, tf, sk = C.frame(R, lev, er, 1.), C.frame(R, lev, rf, 1.), G["skip"] if n in B else None
    t, d, a = [], [], []
    for p in G["paths"]["24-26"]:
        ev = sorted(G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk), events=True)[4], key=lambda e: e[0])
        k = next((i for i, e in enumerate(ev) if e[1] > 0), None)
        t.append(99 if k is None else sum(e[1] < 0 for e in ev[:k]))
        d.append(np.nan if k is None else (ev[k][0] - ev[0][0]) / np.timedelta64(1, "D"))
        a.append(np.nan if k is None else ev[k][1])
    t = np.array(t)
    return (f"  {n:38s} first payout: median {np.nanmedian(d):.0f} days (slow 1 in 10: {np.nanpercentile(d, 90):.0f}), ${np.nanmedian(a):,.0f}, {np.median(t):.0f} challenges; "
            f"within 1/2/3/5: {np.mean(t <= 1):.0%}/{np.mean(t <= 2):.0%}/{np.mean(t <= 3):.0%}/{np.mean(t <= 5):.0%}; never {np.mean(t == 99):.0%}")


def main():
    L.P.clear()
    L.P.update({**W, **B})
    C.setup()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    L.B.engine()
    d = G["real"]
    for v in (4, 8):
        for r in (.00625, .0075):
            q = np.minimum(r * 1e5 / d.S, v * 1e5 / d.px)
            print(f"Flex sizing {v}, risk {r:.3%}: live loss >= 1% on {np.mean(q * d.mae.abs() >= 1000):.2%} of {len(d)} trades; news days skipped {np.mean(G['skip']):.0%}")
    with mp.get_context("fork").Pool(4) as p:
        g = dict(p.imap_unordered(job, [(n, "16-23", *c, 1., 60) for n in L.P for c in (FR if n in B else WR)], chunksize=2))
        ch = {n: max(FR if n in B else WR, key=lambda c: g[(n, "16-23", *c, 1., 60)][:, 0].mean()) for n in L.P}
        r = dict(p.imap_unordered(job, [(n, q, *ch[n], x, 200) for n in L.P for q in ("16-23", "24-26") for x in (0., 1., 2.)]))
    print("program | risk | 24-26 +0/+1/+2 | lose (+1) | cash 50%/90% | 16-23 +0/+1/+2 | verdict")
    for n in L.P:
        s = lambda q, x: C.stat(r[(n, q, *ch[n], x, 200)])
        a, b = [s("24-26", x) for x in (0., 1., 2.)], [s("16-23", x) for x in (0., 1., 2.)]
        ok = a[1][0] >= 1e4 and a[1][0] >= 2 * a[1][3] and a[1][2] <= .10 and b[1][0] >= 0 and a[2][0] > 0
        print(f"  {n:38s} {ch[n][0]:.3%}/{ch[n][1]:.3%} | " + " / ".join(f"{v[0]:,.0f}" for v in a) + f" | {a[1][2]:.0%} | {a[1][3]:,.0f}/{a[1][4]:,.0f} | "
              + " / ".join(f"{v[0]:,.0f}" for v in b) + f" | {'PASS' if ok else 'fail'}")
    with mp.get_context("fork").Pool(4) as p:
        for x in p.imap(tries, [(n, *ch[n]) for n in L.P if "$500" not in n and "sizing 4" not in n]):
            print(x)


if __name__ == "__main__":
    main()
