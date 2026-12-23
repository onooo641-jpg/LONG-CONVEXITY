"""CFDBIG independent check: a plain challenge simulator written from scratch (no shared engine), real trades in real order.
A challenge starts on every trading day; how many pass, how many days it takes, fees per pass, with and without closing at the target.

uv run python -u -m scripts.cfdbig_check_20261223
"""
import pickle

import numpy as np

p = pickle.load(open("data/cache/cfdboot_prep.pkl", "rb"))
d = p["real"]
S, px, pts, mae = (d[c].to_numpy() for c in ("S", "px", "pts", "mae"))
mfe = np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, pts)
yr = d.day.astype(str).str[:4].astype(int).to_numpy()
news = p["nz"]
# target, daily, max loss, trailing?, profitable days needed, lever, old risk, new risk, fee, skip news days
F = {"FundingPips 100K": (.12, .03, .12, 0, 0, 20, .015, .015, 666, 0), "FXIFY 200K": (.05, .04, .08, 1, 0, 15, .0075, .015, 5, 0),
     "Finotive 1-Phase / Pro": (.10, .04, .075, 0, 3, 10, .01, .02, 650, 0), "Finotive Pro (2% both)": (.10, .04, .075, 0, 3, 10, .02, .02, 914, 0),
     "Venus 100K": (.08, .06, .15, 0, 0, 20, .01, .01, 450, 0), "Blueberry 100K": (.10, .04, .06, 0, 3, 8, .0075, .0075, 605, 1)}


def one(i0, f, risk, lock, extra=1.0):
    tg, daily, dd, trail, npd, lev = f[:6]
    bal, peak, good = 0.0, 0.0, 0
    for i in range(i0, len(S)):
        if f[9] and p["skip"][i]:
            continue
        q = min(risk / S[i], lev / px[i])                       # units per $1 of account
        cost = q * (.000075 * px[i] + extra)
        gain = q * pts[i] - cost
        if news[i] and gain > 0:
            gain = 0.0
        if lock:
            want = tg + .0005 - bal
            if good + 1 < npd or want <= 0:
                want = max(want, .0055)
            if q * mfe[i] - cost >= want:
                gain = want
        floor = min(peak - dd, 0.0) if trail else -dd
        if q * mae[i] + cost >= daily or bal - q * mae[i] - cost <= floor:
            return 0, i - i0 + 1
        bal += gain
        peak = max(peak, bal)
        good += gain >= .005
        if bal >= tg - 1e-12 and good >= npd:
            return 1, i - i0 + 1
    return None


for lo, hi in ((2016, 2023), (2024, 2026)):
    print(f"\n{lo}-{hi}, a challenge started on every trading day, +1 point: pass rate | average trading days per try | fees per pass")
    for n, f in F.items():
        out = []
        for risk, lock in ((f[6], 0), (f[6], 1), (f[7], 1)):
            r = [x for x in (one(i, f, risk, lock) for i in np.flatnonzero((yr >= lo) & (yr <= hi))) if x]
            ps, dy = np.mean([x[0] for x in r]), np.mean([x[1] for x in r])
            out.append(f"{risk:.2%}{' lock' if lock else '     '} {ps:>4.0%} {dy:>4.0f}d {dy / ps:>4.0f} days/pass ${f[8] / ps:>5,.0f}")
        print(f"  {n:24s} " + "  |  ".join(out))
