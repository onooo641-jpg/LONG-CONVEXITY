"""CFDHIDDEN addendum 2: lot rounding, bad stop fills, missed evenings. uv run python -u -m scripts.cfdhidden2_20261226"""
import inspect
import multiprocessing as mp

import numpy as np

import scripts.cfdrelay_20261226 as C

R, N = C.R, C.N
STEP, SLIP, MISS = 0., 0., 0.
s = C.sub(C.sub(inspect.getsource(R.run), "def run(", "def run_e("), "        cost = q * frac * PX[i]\n        net, mae, mfe = q * PTS[i] - cost, q * MAE[i], q * MFE[i]\n",
          "        if STEP and not tiny:\n            q = math.floor(q / STEP + 1e-9) * STEP\n        cost = q * frac * PX[i]\n        net, mae, mfe = q * PTS[i] - cost, q * MAE[i] + cost, q * MFE[i]\n"
          "        if SLIP and net < 0 and p['slip'][i] < SLIP:\n            net -= .2 * q * S[i]\n            mae += .2 * q * S[i]\n")
R.math = __import__("math")
exec(s, R.__dict__)
s = C.sub(C.sub(inspect.getsource(N.run), "def run(", "def run_e("), "u * MAE[i], u * MFE[i]", "u * MAE[i] + cost, u * MFE[i]")
exec(C.sub(s, "a.slip", "SLIP", 2), N.__dict__)
CASES = {"now": (0, 0, 0, 0), "contract 1": (.01, 0, 0, 0), "contract 10": (.1, 0, 0, 0), "contract 20": (.2, 0, 0, 0), "bad stops": (0, .2, 0, 0), "missed 10%": (0, 0, .1, 0), "all + real costs": (.2, .2, .1, 1)}


def job(j):
    n, q, s, k = j
    F, a = V[n]
    R.STEP, sl, miss, real = CASES[k]
    R.SLIP = N.SLIP = sl
    R.XFER = N.XFER = (10., .02) if real else ()
    rng, out = np.random.default_rng(s + 7), []
    for p in N.paths(q, s):
        if miss:
            p = [x for x, u in zip(p, rng.random(len(p))) if u >= miss]
        ev, rq, lo = R.run_e(p, F, a) if F else N.run_e(p, a)
        out.append(N.stats(([(t, v * 1.025 if v < 0 and real else v) for t, v in ev], rq, lo)))
    return j, np.array(out)


if __name__ == "__main__":
    R.load()
    V = C.arms()
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(n, q, s, k) for n in V for q in N.POOLS for s in (321, 322) for k in CASES]))
    for n in V:
        for q in N.POOLS:
            al = lambda k: np.concatenate([r[(n, q, s, k)] for s in (321, 322)])
            b = al("now")[:, 0].mean()
            print(f"{n:24s} {q} " + " | ".join(f"{k}: {al(k)[:, 0].mean():6,.0f} ({al(k)[:, 0].mean() / b - 1:+.0%}) day {N.med(al(k)[:, 2]):.0f} cash {N.med(al(k)[:, 3]):.0f}" for k in CASES), flush=True)
