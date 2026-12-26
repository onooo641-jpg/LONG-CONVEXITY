"""CFDHIDDEN addendum 4: COSTLIM=1 uv run python -u -m scripts.cfdhidden100_20261226"""
import multiprocessing as mp
import re
from dataclasses import replace
from pathlib import Path

import numpy as np

import scripts.cfdhidden_20261226 as H

R, N, C = H.R, H.N, H.C
READY = ("Finotive 1-Phase", "Finotive 1-Phase Pro", "Venus 1-Step", "Blueberry Prime", "Blueberry Flex", "WSFunded Ultra", "BrightFunded", "FXIFY Pay Later 200K", "FTMO Swing", "FundingPips Flex")

if __name__ == "__main__":
    assert C.COSTLIM
    R.load()
    now = R.setup()
    V = {n: (R.FIRMS[n], a) for n, a in now.items() if not n.endswith("10K")}
    for n in ("FXIFY Pay Later 200K", "Blueberry Flex"):
        F, a = V[n]
        V[n] = (replace(F, daily=.01, evals=tuple((e[0], .01, *e[2:]) for e in F.evals) if "Flex" in n else F.evals), a)
    H.V, H.BASE = V, N._P["FRAC"]
    T = {}
    for l in Path("docs/jx_runs/firms_limits_20261226.txt").read_text().splitlines():
        x = [y.strip() for y in l.split("|")]
        T[x[0], x[1]] = float(x[4].split("/")[0].replace(",", ""))
    K = ("A today", "B realistic")
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(H.cost, [(n, V[n], q, s, H.SC[k]) for n in V for q in N.POOLS for s in range(311, 315) for k in K]))
    tot = {}
    for n in V:
        for q in N.POOLS:
            a, b = (np.concatenate([r[n, q, s, H.SC[k]] for s in range(311, 315)]) for k in K)
            x, y = a[:, 0].mean(), b[:, 0].mean()
            print(f"{n:24s} {q} table {T[n, q]:7,.0f} | A {x:7,.0f} | B {y:7,.0f} ({y / x - 1:+.1%}) | own cash {N.med(a[:, 3]):5.0f} -> {N.med(b[:, 3]):5.0f}{'  MISMATCH' if abs(x / T[n, q] - 1) > .03 else ''}", flush=True)
            for g in ("ready" if n in READY else "waiting",):
                tot.setdefault((g, q), []).append((T[n, q], x, y, N.med(b[:, 3])))
    for g, v in tot.items():
        print("TOTAL", *g, len(v), "accounts: table / A / B / own cash", *(f"{z:,.0f}" for z in np.sum(v, 0)), flush=True)
