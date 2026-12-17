"""CFDWF (docs/PREREG_CFDWF_20261217.md): walk-forward selection haircut for the CFD steady book."""
from __future__ import annotations

import multiprocessing as mp
import os

import numpy as np

import scripts.cfdbest_20261217 as B
import scripts.cfdverify_replay_20261217 as R
import scripts.hedge2_20261217 as H

ALLY = list(range(2016, 2027))
YW = {str(y): (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else "2026-10-29") for y in ALLY}
_G = {}


def _cell(args):
    fam, f, k = args
    _, res = B.book(B.size(B.walk(_G["st"].get(fam, []), _G["arrs"], _G["M"], f, k)), YW)
    return (fam, f, k), {n: {int(y): res[n][y][0] for y in YW} for n in R.PROGRAMS}


def main():
    B.setup_rules()
    if os.environ.get("RULES") == "confirmed":
        p = R.PROGRAMS["FundingPips 1-Step Flex"]
        R.PROGRAMS["FundingPips 1-Step Flex"] = (p[0], 5, p[2], p[3])
        R.BOOKS["$15K book"].pop("TFW Rapid PRO")
        print("RULES=confirmed: FundingPips leverage 5, TFW out")
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    _G.update(st=c["st"], arrs=c["arrs"], M=c["M"])
    jobs = [(fam, f, k) for fam in B.FAMS for f in B.FS for k in B.KS]
    with mp.get_context("fork").Pool(int(os.environ.get("NPROC", os.cpu_count() or 4))) as p:
        rows = dict(p.map(_cell, jobs, chunksize=4))
    w = R.BOOKS["$15K book"]
    fixed = {n: v for n, v in H.steady_choice().items() if n in w}
    print(f"CFDWF: {len(rows)} cells, $15K book {w}\n")
    print(f"{'year':>6} {'WF':>10} {'FIXED':>10} {'NO SKILL':>10}   WF picks")
    out = {}
    for Y in range(2019, 2027):
        train = [y for y in ALLY if y < Y]
        wf = fx = ns = 0.0
        picks = []
        for n, m in w.items():
            sc = {cell: (np.mean(sorted(v[n][y] for y in train)[:3]), np.mean([v[n][y] for y in train])) for cell, v in rows.items()}
            best = max(sc, key=lambda x: sc[x])
            wf += m * rows[best][n][Y]
            fx += m * rows[fixed[n]][n][Y]
            ns += m * float(np.median([v[n][Y] for v in rows.values()]))
            picks.append(f"{n.split()[0]}:{best[0][0]}{best[0][1]} f{best[1]} k{best[2]}")
        out[Y] = (wf, fx, ns)
        print(f"{Y:>6} {wf:>10,.0f} {fx:>10,.0f} {ns:>10,.0f}   " + "  ".join(picks))
    for lab, ys in (("2019-23", range(2019, 2024)), ("2024-26", range(2024, 2027)), ("2019-26", range(2019, 2027))):
        a = np.array([out[y] for y in ys]).mean(0)
        print(f"\naverage {lab}: WF {a[0]:,.0f}  FIXED {a[1]:,.0f}  NO SKILL {a[2]:,.0f}  haircut 1-WF/FIXED {1 - a[0] / a[1]:.0%}")
    a = np.array([out[y] for y in range(2024, 2027)]).mean(0)
    print("\nPlanning figure (prereg): WF 2024-26 = " + f"{a[0]:,.0f}" + (
        "  -> selection optimism LARGE (WF < 50% of FIXED)" if a[0] < .5 * a[1] else "  (WF >= 50% of FIXED)"))


if __name__ == "__main__":
    main()
