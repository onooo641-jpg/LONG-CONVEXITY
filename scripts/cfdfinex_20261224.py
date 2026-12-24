"""Finotive 1-Phase: worked example of one account's cash by month (settings as CFDEVENLESS, +1 point). Nothing is chosen.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -m scripts.cfdfinex_20261224"""
import numpy as np
import scripts.cfdspeed_20261224 as X
C, W, G, A = X.C, X.W, X.G, X.A
C.setup(); W.NZ = A.NZ = G["nz"]; X.engine()
G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts)); W.BK = A.book()
R, lev, _, _ = X.erules("fin1")
R = {**R, "fee": 1000.}
R["funded"] = {**R["funded"], "sticky": True, "m1": .01, "min_pay": .01, "first": 1}
print("rules", R, lev)
tf, te = C.frame(R, lev[1], .01, 1.), C.frame(R, lev[0], .02, 1.)
D = lambda t: np.datetime64(t, "D")
for q, name in (("16-23", "2016-23"), ("24-26", "2024-26")):
    H = [[(int((D(t) - D(C.LO)) / np.timedelta64(1, "D")), a / 1e5) for t, a in sorted(G["sim"](C.lay(tf, p), R, C.LO, C.HI, te=C.lay(te, p), events=True)[4], key=lambda e: e[0])] for p in G["paths"][q]]
    for z, fee in ((2.5, 40), (10, 110)):
        cash = lambda a: -fee if a < 0 else X.net(a * 1e5, z / 100)
        M = np.zeros((len(H), 12)); fees = np.zeros((len(H), 12)); n = np.zeros((len(H), 12))
        for h, ev in enumerate(H):
            t0 = ev[0][0]
            for d, a in ev:
                m = int((d - t0) // 30.44)
                if 0 <= m < 12:
                    M[h, m] += cash(a); fees[h, m] += fee * (a < 0); n[h, m] += a > 0
        y = M.sum(1)
        pay = np.array([cash(a) for ev in H for d, a in ev if a > 0 and d - ev[0][0] < 365])
        print(f"\n{name} ${z}K: first year net median {np.median(y):,.0f}, 20% {np.percentile(y, 20):,.0f}, 80% {np.percentile(y, 80):,.0f}, losing {np.mean(y < 0):.0%}; fees median {np.median(fees.sum(1)):,.0f}; payouts median {np.median(n.sum(1)):.0f}; one payout median {np.median(pay):,.0f}")
        print("  month: average net   ", " ".join(f"{v:6,.0f}" for v in M.mean(0)))
        print("  share with a payout  ", " ".join(f"{v:6.0%}" for v in (n > 0).mean(0)))
        h = int(np.argsort(y)[len(y) // 2])
        print(f"  typical history (median year, #{h}):", "; ".join(f"day {d - H[h][0][0]}: {cash(a):+,.0f}" for d, a in H[h] if d - H[h][0][0] < 365))
