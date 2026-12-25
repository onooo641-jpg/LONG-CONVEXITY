"""CFDLAST T4 (docs/PREREG_CFDLAST_20261224.md): the whole plan from $750 with 66% of the CFD edge, FundingPips with the 3% or the 2% limit.
(env as cfdlast) LAST_ARM=3|2|small|full LAST_POOL=16-23 LAST_SEED=21 uv run python -u -m scripts.cfdlastplan_20261224   (then LAST_ARM=report)"""
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdfive_20261224 as V
import scripts.cfdlast_20261224 as T

X, M, W, C, G, A, PR = V.X, V.M, V.W, V.C, V.G, V.A, V.PR
START = (500., 750., 1000.)
FILE = "data/cache/cfdlastplan" + ("" if T.SHARE == .66 else f"{T.SHARE:g}") + "_{}_{}_{}.npy"
P2 = {5: 52., 10: 77., 25: 192., 50: 269., 100: 529.}


def job(h):
    q = os.environ["LAST_POOL"]
    V.book(True)
    lv, lu = X.Lives(q, h, 1., {5: (.01, .03), 10: (.01, .03)}), PR.Lucid(G["paths"][q][h])
    lv.get("fpips", 5, lv.days[0])
    d = lv.f[("fpips", 5, "speed")][0]
    d = tuple(x["daily"] for x in (*d["evals"], d["funded"]))
    V.book(False)
    return h, d, [M.grow(lv, lu, c, V.PLAN, None, None, True, RE, ("add",))[:2] for c in START]


def run():
    global RE
    arm, q, seed = os.environ["LAST_ARM"], os.environ["LAST_POOL"], int(os.environ["LAST_SEED"])
    RE = V.RE
    if arm in ("2", "small"):
        small = arm == "small"
        for b in (V.S10, V.S5):
            b.update({z: (P2[z], v[1]) for z, v in b.items() if z <= 10 or not small})
        RE, r0 = ("fp", {10: P2[10], 5: P2[5]}), W.rules

        def rules(k, z):
            o = r0(k, z)
            if k == "fpips" and (z <= 10 or not small):
                T.limit(o[0], .02)
            return o
        W.rules = rules
    C.setup()
    W.NZ = A.NZ = G["nz"]
    X.engine()
    t = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    yr = np.array([str(d)[:4] for d in t.day])
    if arm != "full":
        t = T.shrink(T.slip(t, yr), yr, T.SHARE)
    G["real"] = t
    W.BK = A.book()
    PR.zbook()
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(seed)
    C.lay_paths()
    np.random.default_rng = old
    with mp.get_context("fork").Pool(1 if os.environ.get("LAST_N") else 2) as p:
        r = sorted(p.imap_unordered(job, range(int(os.environ.get("LAST_N", "200"))), chunksize=2), key=lambda x: x[0])
    print("daily limit", {x[1] for x in r})
    np.save(FILE.format(arm, q, seed), np.array([x[2] for x in r], float))


def report():
    print("start | edge, limit | market | year 1 typical | two years typical | two years unlucky (1 in 5) | $10K+ after two years | lost more than half the start")
    for i, c in enumerate(START):
        for arm, n in (("full", "full, 3%"), ("3", f"{T.LAB}, 3%"), ("2", f"{T.LAB}, 2%"), ("small", f"{T.LAB}, 2% to $10K, then 3%")):
            for q in ("16-23", "24-26"):
                a = np.concatenate([np.load(FILE.format(arm, q, s)) for s in (21, 22)])[:, i]
                print(f"${c:,.0f} | {n} | {q} | {np.median(a[:, 0]):,.0f} | {np.median(a[:, 1]):,.0f} | {np.percentile(a[:, 1], 20):,.0f} | {(a[:, 1] >= 1e4).mean():.0%} | {(a[:, 1] < -.5 * c).mean():.1%}")


if __name__ == "__main__":
    report() if os.environ["LAST_ARM"] == "report" else run()
