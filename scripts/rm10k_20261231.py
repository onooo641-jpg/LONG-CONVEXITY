"""Calculation (no rule chosen): plan C with growth after one year; how long until it brings RM10,000 a month?
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.rm10k_20261231 [ringgit per dollar]"""
import sys
RATE = float(sys.argv[1]) if len(sys.argv) > 1 else 4.
sys.argv = ["x"]
import datetime as dt
from dataclasses import replace

import numpy as np

import scripts.grownext_20261230 as S

ARMS, SEEDS, HALF = ("own", "Audacity 2-Step F", "Audacity half size F"), range(2951, 2955), 182


def setup():
    W, L = S.E.setup()
    S.E.W, S.E.L, S.X.W, S.X.L, S.W, S.L = W, L, W, L, W, L
    S.G3.T.V = S.G3.C.arms()
    S.G3.T.B = S.G3.T.big()
    S.SPEC = S.specs()
    S.BIG0 = S.G3.T.V[S.C.FP]
    S.C.World.first = True
    p0 = S.N.load()
    p0["HI"] = (dt.date.fromisoformat(str(p0["LO"])[:10]) + dt.timedelta(1100)).isoformat()
    S.R.XFER = S.N.XFER = (10., .02)
    S.SPEC["Audacity half size"] = [(F, replace(a, tab=((.012,) * 8,) * 2, rf=1.2)) for F, a in S.SPEC["Audacity 2-Step"]]


def days(j):
    """each history -> net money (payouts minus fees) received on each day"""
    arm, q, sd = j
    out = np.zeros((250, 1096))
    for i, p in enumerate(S.paths(q, sd, 250)):
        e = S.grow(p) if arm == "own" else S.plan(S.FP, p, "66", False, arm[:-2], False)
        v, d, _ = S.T.money(([(t, x * (1.025 if x < 0 else 1.)) for t, x in e[0]], *e[1:]), 154.5)
        k = d < 1096
        np.add.at(out[i], d[k].astype(int), v[k])
    return j, out


if __name__ == "__main__":
    setup()
    r = S.pool(days, [(a, q, y) for a in ARMS for q in S.N.POOLS for y in SEEDS])
    need = 10_000 / RATE
    print(f"RM10,000 a month at RM{RATE} = ${need:,.0f} a month; 1,000 histories a line; two tries with own money")
    for a in ARMS:
        for q in S.N.POOLS:
            x = np.concatenate([r[a, q, y] for y in SEEDS])
            m = np.stack([x[:, h * HALF:(h + 1) * HALF].sum(1) / 6 for h in range(6)], 1)
            c = np.cumsum(x, 1)
            w = np.where(np.arange(1096) >= HALF, c - np.concatenate([np.zeros((len(x), HALF)), c[:, :-HALF]], 1), -1e9) / 6      # average month over the last half year
            hit = w >= need
            day = np.where(hit.any(1), hit.argmax(1), 10 ** 6)
            med = lambda v: "not within 3 years" if np.median(v) > 1096 else f"{np.median(v) / 30.4:.0f} months"
            print(f"{q} {'FundingPips growth' if a == 'own' else a:22s} totals {x[:, :365].sum(1).mean():,.0f} / {x[:, :731].sum(1).mean():,.0f} / {x.sum(1).mean():,.0f}"
                  f" | a month, by half year: average {' '.join(f'{v:,.0f}' for v in m.mean(0))}; middle {' '.join(f'{v:,.0f}' for v in np.median(m, 0))}"
                  f" | half years at the goal {' '.join(f'{v:.0%}' for v in (m >= need).mean(0))}"
                  f" | first half year at the goal ends: middle {med(day)}, reached by 1.5 / 2 / 2.5 / 3 years {' '.join(f'{np.mean(day <= y):.0%}' for y in (548, 731, 913, 1095))}")
