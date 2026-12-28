"""FIRSTCLEAN: clean challenge mornings until the first payout at the other $10K firms. docs/PREREG_FIRSTCLEAN_20261229.md"""
import inspect
import multiprocessing as mp
from dataclasses import replace

import numpy as np

import scripts.cfdrelay_20261226 as C

N, R = C.N, C.R
s = C.sub(inspect.getsource(R.run), "q * MAE[i], q * MFE[i]", "q * MAE[i] + cost, q * MFE[i]")      # the trade's own cost counts toward the loss limits
s = C.sub(s, 'def run(path, F, a, edge="66"):', 'def run_fc(path, F, a, edge="66", fc=False):')
s = C.sub(s, "        if not funded and a.tab:\n", "        if fc and not funded and not ever and p[\"eff\"][i] < .5:\n            continue\n        if not funded and a.tab:\n")
exec(s, R.__dict__)


def job(j):
    n, q, sd, fc = j
    F, a = V[n]
    out = []
    for p in N.paths(q, sd):
        e = R.run_fc(p, F, a, "66", fc)
        v, d = np.array([y for _, y in e[0]]), np.array([(m - e[2]) // N.DAY for m, _ in e[0]])
        z = np.flatnonzero(np.cumsum(v) < -2 * F.fee - .5)
        v, d = (v[:z[0]], d[:z[0]]) if len(z) else (v, d)
        g = np.flatnonzero(v > 0)
        out.append((*N.stats(e), len(g) > 0, d[g[0]] if len(g) else np.nan, v[d <= 365].sum()))
    return j, np.array(out, float)


if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    V = {n: x for n, x in C.arms().items() if n != C.FP}
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(n, q, sd, fc) for n in V for q in N.POOLS for sd in range(2031, 2035) for fc in (False, True)]))
    for n in V:
        bad = []
        for q in N.POOLS:
            o = [np.concatenate([r[n, q, sd, fc] for sd in range(2031, 2035)]) for fc in (False, True)]
            k = [(x[:, -3].mean(), np.nanmedian(x[:, -2]), x[:, -1].mean(), x[:, 0].mean()) for x in o]
            x, y = k
            bad += [w for w, f in (("chance", y[0] - x[0] < .05), ("day", y[1] - x[1] > 20), ("year 1", y[2] < x[2]), ("long run", y[3] < .97 * x[3])) if f]
            print(f"{n:26s} {q} two tries ${2 * V[n][0].fee:4.0f}: chance {x[0]:.1%} -> {y[0]:.1%} | day {x[1]:3.0f} -> {y[1]:3.0f} | year 1 {x[2]:6,.0f} -> {y[2]:6,.0f} | long run {x[3]:6,.0f} -> {y[3]:6,.0f} a year", flush=True)
        print(f"{n:26s} {'PASS as a choice' if not bad else 'no: ' + ', '.join(sorted(set(bad)))}", flush=True)
