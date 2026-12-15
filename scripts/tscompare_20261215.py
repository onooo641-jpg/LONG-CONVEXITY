# ruff: noqa: I001  (zideas imports P879 first: it sets the #877/AUDITW model flags)
"""TSSTATS addendum B: his strategy (Z) vs Jx's (W) at Topstep 50K, $900 and $1,300, one account, 1 min late
(docs/PREREG_TSSTATS_20261215.md).

    uv run python -m scripts.tscompare_20261215 | tee docs/jx_runs/tscompare_20261215.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.zideas_20261215 as ZI
import scripts.tsstats_20261215 as TS
import scripts.tssurvive_20261215 as SV

CELLS = {"Z $900 (his)": ({}, 900.0), "Z $1,300": ({}, 1300.0), "W $900": (ZI.W_KW, 900.0), "W $1,300": (ZI.W_KW, 1300.0)}
_B: dict = {}


def build(c):
    kw, risk = CELLS[c]
    return c, ZI.C875._book(ZI.C875._bars(), kw, risk, True)


def stat(args):
    c, w = args
    TS._B[True] = _B[c]
    return args, TS.run((True, w))[1]


def surv(args):
    c, s0 = args
    SV._T["t"] = _B[c]
    return args, SV.one(s0)[1]


def main() -> int:
    with mp.get_context("fork").Pool(4) as pool:
        _B.update(pool.map(build, list(CELLS)))
    with mp.get_context("fork").Pool(4) as pool:
        S = dict(pool.map(stat, [(c, w) for c in CELLS for w in TS.WINS]))
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz="UTC"))
    with mp.get_context("fork").Pool(4) as pool:
        V = dict(pool.map(surv, [(c, s) for c in CELLS for s in starts], chunksize=8))
    print("TSCOMPARE: Topstep 50K Consistency, ONE account, 1 min late; his strategy (Z) vs Jx's (W); W chosen on 2016-23\n")
    for w in TS.WINS:
        print(f"--- {w} ---")
        print(f"{'cell':<14}{'trades/yr':>10}{'win':>7}{'avg win':>9}{'avg loss':>9}{'per trade':>10}{'own $/yr':>10}"
              f"{'pass':>6}{'payouts':>9}{'net $/yr':>10}{'flips>=':>8}  edge")
        for c in CELLS:
            s = S[(c, w)]
            print(f"{c:<14}{s['n'] / s['yrs']:>10.0f}{s['wr']:>7.1%}{s['aw']:>9,.0f}{-s['al']:>9,.0f}{s['exp']:>+10,.1f}"
                  f"{s['own'] / s['yrs']:>+10,.0f}{s['pr']:>6.0%}{s['paid']:>9,.0f}{s['net'] / s['yrs']:>+10,.0f}"
                  f"{s['net_p']:>8.0%}  {'EDGE' if s['net_p'] < 0.05 else 'no (50/50)'}")
        print()
    print("Cash to survive (deepest hole incl. API $14.50/mo), one account started each month; median net $/yr to Oct 2026")
    print(f"{'cell':<14}{'starts':>16}{'50%':>8}{'75%':>8}{'90%':>8}{'100%':>8}{'net $/yr':>10}{'positive':>10}")
    for c in CELLS:
        for lab, ss in (("2016-2025", starts), ("2024-25", [s for s in starts if s.year >= 2024])):
            h = -np.array([V[(c, s)]["hole"] for s in ss])
            y = np.array([V[(c, s)]["yr"] for s in ss])
            print(f"{c:<14}{lab:>16}" + "".join(f"{np.quantile(h, q):>8,.0f}" for q in (0.5, 0.75, 0.9, 1.0))
                  + f"{np.median(y):>+10,.0f}{np.mean(y > 0):>10.0%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
