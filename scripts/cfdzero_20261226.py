"""CFDZERO (docs/PREREG_CFDZERO_20261226.md): COSTLIM=1 uv run python -m scripts.cfdzero_20261226"""
import multiprocessing as mp

import numpy as np

import scripts.cfdrelay_20261226 as C

R, N = C.R, C.N
p = R.load()
V = C.arms()
F, a = V[C.FP]
S, PX, yr, eff = np.array(p["t"]["66"]["S"]), np.array(p["t"]["66"]["px"]), np.array([int(str(d)[:4]) for d in p["real"].day]), np.array(p["eff"])
NOTE = {}
for m in (0., -.05, -.10):
    t = {k: np.array(v, float) for k, v in p["t"]["66"].items()}
    for per in (yr < 2024, yr >= 2024):
        for cl in (eff >= .5, eff < .5):
            k = per & cl & (yr >= 2016)
            w = k & (t["pts"] > 0)
            cost = p["FRAC"] * PX
            f = ((m + cost / S)[k].sum() - (t["pts"] / S)[k & ~w].sum()) / (t["pts"] / S)[w].sum()
            f = min(f, 1.)                                                  # a group already below the target is left as it is
            t["pts"][w] *= f
            t["mfe"][w] *= f
            NOTE[m, per[-1], bool(cl[np.flatnonzero(k)[0]])] = (f, ((t["pts"] - cost) / S)[k].mean())
    p["t"][f"z{m}"] = {k: v.tolist() for k, v in t.items()}
    p["cut"][f"z{m}"] = p["cut"]["66"]


def job(j):
    e, q, s = j
    out = []
    for path in N.paths(q, s):
        ev, req, lo = C.World(path, F, a, e, None).run()
        x = np.array([v for _, v in ev])
        k = np.flatnonzero(x > 0)
        out.append((*N.stats((ev, req, lo)), -x[:k[0]][x[:k[0]] < 0].sum() if len(k) else -x.sum()))
    return j, np.array(out)


if __name__ == "__main__":
    print("winners kept, average after costs in stops:", {k: (round(v[0], 3), round(v[1], 3)) for k, v in NOTE.items()})
    E = ["full", "66", "z0.0", "z-0.05", "z-0.1"]
    with mp.get_context("fork").Pool(4) as pool:
        r = dict(pool.map(job, [(e, q, s) for e in E for q in N.POOLS for s in range(451, 455)], chunksize=1))
    for q in N.POOLS:
        for e in E:
            o = np.concatenate([r[e, q, s] for s in range(451, 455)])
            print(f"{q} {e:7s} profit/yr {o[:, 0].mean():6,.0f} median {np.median(o[:, 0]):6,.0f}, below 0 {np.mean(o[:, 0] < 0):5.1%} | first payout day {N.med(o[:, 2]):4.0f} | own cash {N.med(o[:, 3]):5.0f} / {N.med(o[:, 3], .95):5.0f} | year 1 {np.median(o[:, 4]):6,.0f}, below 0 {np.mean(o[:, 4] < 0):5.1%} | "
                  + "no payout before fees of " + ", ".join(f"${c}: {np.mean(o[:, -1] >= c - 1):.1%}" for c in (385, 539, 693)), flush=True)
