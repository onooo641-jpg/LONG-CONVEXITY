"""CFDHIDDEN addendum 3. uv run python -u -m scripts.cfdlimits_20261226 audit | table "range(311, 315)" | one (the two 1% limits at $10K, before and after) | ftmo41 "range(311, 315)" (29 Dec: FTMO $100K with its real opening time) | nopause "range(311, 315)" (29 Dec: WSFunded $100K without the +5% pause its files no longer have)"""
import inspect
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

R, N = C.R, C.N
LOG = R.LOG = N.LOG = []
s = C.sub(C.sub(inspect.getsource(R.run), "def run(", "def run_l("), "q * MAE[i], q * MFE[i]", "q * MAE[i] + cost, q * MFE[i]\n        LOG.append((funded, q * S[i] / K, mae / K, q * PX[i] / K, net / K))")
exec(s, R.__dict__)
s = C.sub(C.sub(inspect.getsource(N.run), "def run(", "def run_l("), "u * MAE[i], u * MFE[i]", "u * MAE[i] + cost, u * MFE[i]\n        LOG.append((funded, u * S[i] / K, mae / K, u * PX[i] / K, net / K))")
exec(s, N.__dict__)


def audit(n):
    F, a = V[n]
    LOG.clear()
    for q in N.POOLS:
        for p in N.paths(q, 331, 60):
            R.run_l(p, F, a) if F else N.run_l(p, a)
    x = np.array(LOG, float)
    return n, [(len(y), *(float(f(y[:, k])) for k in (1, 2, 3) for f in (np.median, lambda v: np.quantile(v, .99), np.max)), float(np.mean(y[:, 2] > .01)), float(np.mean(y[:, 2] > .02)), float(np.mean(y[:, 2] > .025))) for y in (x[x[:, 0] == 0], x[x[:, 0] == 1])]


def big(j):
    n, q, s = j
    return j, np.array([N.stats(R.run_l(p, *V[n])) for p in N.paths(q, s)])


if __name__ == "__main__":
    R.load()
    now = R.setup()
    V = C.arms()
    V.update({n: (R.FIRMS[n], now[n]) for n in now if not n.endswith("10K")})
    if ARGS[0] in ("table", "one"):                                         # F3: the 1% limits as an immediate loss of the account
        for n, (F, a) in list(V.items()):
            if "FXIFY" in n:
                V[n] = (replace(F, daily=.01), a)
            if "Blueberry Flex" in n:
                V[n] = (replace(F, daily=.01, evals=tuple((e[0], .01, *e[2:]) for e in F.evals)), a)
    if ARGS[0] == "ftmo41":                                                 # 29 Dec: FTMO opens an account within "1-4 business days", so 4 in the slow case instead of 2
        V = {"FTMO Swing": (replace(V["FTMO Swing"][0], wait=(4, 1)), V["FTMO Swing"][1])}
    if ARGS[0] == "nopause":
        V = {"WSFunded Ultra": (V["WSFunded Ultra"][0], replace(V["WSFunded Ultra"][1], pause=9.))}
    with mp.get_context("fork").Pool(4) as p:
        if ARGS[0] == "audit":
            for n, r in p.imap(audit, V):
                for lab, x in zip(("challenge", "funded"), r):
                    print(f"{n:26s} {lab:9s} planned loss {x[1]:.2%} / 99% {x[2]:.2%} / max {x[3]:.2%} | worst open loss 99% {x[5]:.2%} / max {x[6]:.2%} | position x account {x[7]:.1f} / max {x[9]:.1f} | open loss over 1% {x[10]:.0%}, 2% {x[11]:.1%}, 2.5% {x[12]:.1%}", flush=True)
        else:
            names = [n for n in V if not n.endswith("10K") or "FXIFY" in n or "Blueberry Flex" in n]
            SS = eval(ARGS[1])
            r = dict(p.imap_unordered(big, [(n, q, s) for n in names for q in N.POOLS for s in SS]))
            for n in names:
                for q in N.POOLS:
                    x = np.concatenate([r[(n, q, s)] for s in SS])
                    d = [N.med(x[:, 2], v) for v in (.1, .25, .75, .9)]
                    print(f"{n} | {q} | slow | now | {x[:, 0].mean():,.0f}/yr | first money day {N.med(x[:, 2]):.0f} (10/25/75/90%: {'/'.join(f'{v:.0f}' for v in d)}) | first payout {np.nanmedian(x[:, 6]):.0f} | own cash {N.med(x[:, 3]):.0f} / {N.med(x[:, 3], .95):.0f} | year 1 {np.median(x[:, 4]):,.0f} / - | red {100 * np.mean(x[:, 4] < 0):.1f}% | fees/yr {x[:, 5].mean():,.0f}", flush=True)
