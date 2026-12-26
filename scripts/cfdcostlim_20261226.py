"""CFDHIDDEN part D: the trade's own cost counts toward the loss limits. uv run python -u -m scripts.cfdcostlim_20261226 [table]
`table` prints the corrected rows in the format scripts/jx_table_20261225.py reads."""
import inspect
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

R, N = C.R, C.N
s = inspect.getsource(R.run)
exec(C.sub(C.sub(s, "def run(", "def run_c("), "net, mae, mfe = q * PTS[i] - cost, q * MAE[i], q * MFE[i]", "net, mae, mfe = q * PTS[i] - cost, q * MAE[i] + cost, q * MFE[i]"), R.__dict__)
s = inspect.getsource(N.run)
exec(C.sub(C.sub(s, "def run(", "def run_c("), "net, mae, mfe = u * PTS[i] - cost, u * MAE[i], u * MFE[i]", "net, mae, mfe = u * PTS[i] - cost, u * MAE[i] + cost, u * MFE[i]"), N.__dict__)


def job(j):
    n, q, s, new = j
    F, a = V[n]
    f = (lambda p: (R.run_c if new else R.run)(p, F, a)) if F else (lambda p: (N.run_c if new else N.run)(p, a))
    return j, np.array([N.stats(f(p)) for p in N.paths(q, s)])


if __name__ == "__main__":
    R.load()
    V = C.arms()
    seeds = lambda n: range(871, 877) if n == C.FP else range(311, 315)
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(n, q, s, k) for n in V for q in N.POOLS for s in seeds(n) for k in (0, 1)]))
    for n in V:
        for q in N.POOLS:
            if ARGS == ["table"]:
                x = np.concatenate([r[(n, q, s, 1)] for s in seeds(n)])
                d = [N.med(x[:, 2], v) for v in (.1, .25, .75, .9)]
                print(f"{'FundingPips Flex 10K' if n == C.FP else n} | {q} | slow | now | {x[:, 0].mean():,.0f}/yr | first money day {N.med(x[:, 2]):.0f} (10/25/75/90%: {'/'.join(f'{v:.0f}' for v in d)}) | first payout {np.nanmedian(x[:, 6]):.0f} | own cash {N.med(x[:, 3]):.0f} / {N.med(x[:, 3], .95):.0f} | year 1 {np.median(x[:, 4]):,.0f} / - | red {100 * np.mean(x[:, 4] < 0):.1f}% | fees/yr {x[:, 5].mean():,.0f}")
                continue
            o, w = (np.concatenate([r[(n, q, s, k)] for s in seeds(n)]) for k in (0, 1))
            f = lambda x: f"{x[:, 0].mean():6,.0f}/yr day {N.med(x[:, 2]):3.0f} cash {N.med(x[:, 3]):4.0f} / {N.med(x[:, 3], .95):5.0f} year 1 {np.median(x[:, 4]):6,.0f} red {np.mean(x[:, 4] < 0):5.1%}"
            print(f"{n:24s} {q} before {f(o)} | cost in the limits {f(w)} | {w[:, 0].mean() / o[:, 0].mean() - 1:+.1%}", flush=True)
