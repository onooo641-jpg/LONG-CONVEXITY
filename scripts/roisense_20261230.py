"""ROISENSE (docs/PREREG_ROISENSE_20261230.md): how much of plan C's return comes from the deal and how much from the trades
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.roisense_20261230"""
import multiprocessing as mp

import numpy as np

import scripts.nexttry2_20261230 as B

N, ARMS = B.N, {"66": "1 as planned (57% of the edge)", "flat": "2 clean filter adds nothing", "none": "3 no edge after costs", "rand": "4 random trades, lose their costs"}
SEEDS, RISK, LEV = range(2941, 2949), 110., 15.84


def tables():
    """versions 2 to 4: winners shrunk until the average clean-morning trade has the target, separately for both periods"""
    P = N._P
    yr, clean = np.array([d.year for d in P["real"].day]), np.array(P["eff"], float) >= .5
    base = {k: np.array(v, float) for k, v in P["t"]["66"].items()}
    R = lambda t: (t["pts"] - P["FRAC"] * t["px"]) / t["S"]
    px0, note = float(base["px"][-1]), {}
    for a in ("flat", "none", "rand"):
        t = {k: v.copy() for k, v in base.items()}
        for per in ((yr >= 2016) & (yr < 2024), yr >= 2024):
            cost = P["FRAC"] * t["px"] + t["px"] / px0                          # spread plus one point worse at today's price, both already charged
            goal = {"flat": R(base)[per].mean(), "none": 0., "rand": -(cost / t["S"])[per & clean].mean()}[a]
            for g in (clean, ~clean):
                k = per & g
                w = k & (t["pts"] > 0)
                f = (goal * k.sum() + (P["FRAC"] * t["px"] / t["S"])[k].sum() - (t["pts"] / t["S"])[k & ~w].sum()) / (t["pts"] / t["S"])[w].sum()
                f = min(f, 1.)                                              # already below the target: left as it is
                t["pts"][w] *= f
                t["mfe"][w] *= f
                note[a, int(yr[per].min()), "clean" if g is clean else "messy"] = (round(f, 2), round(float(R(t)[k].mean()), 3))
        P["t"][a], P["cut"][a] = {k: v.tolist() for k, v in t.items()}, P["cut"]["66"]
    for e in ("66",):
        for per in ((yr >= 2016) & (yr < 2024), yr >= 2024):
            note[e, int(yr[per].min()), "clean"] = (1., round(float(R(base)[per & clean].mean()), 3))
    return note


def own(p, e, lo):
    """one year on $10,000 of one's own: clean mornings, $110 a trade -> money, deepest dip"""
    t, P = N._P["t"][e], N._P
    x = [min(RISK / t["S"][i], LEV * 1e4 / t["px"][i]) * (t["pts"][i] - P["FRAC"] * t["px"][i]) for i, sh in p if P["eff"][i] >= .5 and P["ent"][i] + sh * 1440 < lo + 365 * 1440]
    c = np.r_[0., np.cumsum(x)]
    return c[-1], (np.maximum.accumulate(c) - c).max()


def job(j):
    e, q, s = j
    out = []
    for p in B.T.paths_y(q, s, 500, B.A.WEEKS):
        ev, lo = B.life(B.FP, None, p, e, False)
        out.append((*B.A.totals(ev, lo, 154.5), *own(p, e, lo)))
    return j, np.array(out, float)


if __name__ == "__main__":
    B.ready()
    print("average clean-morning trade after costs, in stops (share of the winners kept, average):", tables())
    with mp.get_context("fork").Pool(4) as pool:
        r = dict(pool.imap_unordered(job, [(e, q, s) for e in ARMS for q in N.POOLS for s in SEEDS], chunksize=1))
    for e, name in ARMS.items():
        for q in N.POOLS:
            x = np.concatenate([r[e, q, s] for s in SEEDS])
            print(f"{name:36s} {q} | plan C: first year {x[:, 0].mean():6,.0f} (typical {np.median(x[:, 0]):6,.0f}), {x[:, 0].mean() / 154:6.0%} of $154, paid within a year {np.mean(x[:, 1] < 365):5.1%}, below zero {np.mean(x[:, 0] < 0):4.0%}, "
                  f"own cash {x[:, 2].mean():3.0f} on average, {x[:, 2].max():3.0f} at most | own $10,000: {x[:, 4].mean():6,.0f} (typical {np.median(x[:, 4]):6,.0f}), below zero {np.mean(x[:, 4] < 0):4.0%}, worst year in 20 {np.percentile(x[:, 4], 5):6,.0f}, "
                  f"deepest dip typical {np.median(x[:, 5]):5,.0f}, 1 in 20 {np.percentile(x[:, 5], 95):5,.0f}")
