"""ROLLSTART2026: Lucid W vs Z, one account, starts 2026-01..2026-07 (docs/PREREG_ROLLSTART2026_20261210.md).

    uv run python -m scripts.rollstart2026_20261210
"""
from __future__ import annotations

import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

sys.argv = [sys.argv[0], "ff"]
import scripts.rollstart2_20261209 as R2  # noqa: E402

R2.CELLS = {k: v for k, v in R2.CELLS.items() if k in ("Lucid W $1,300", "Lucid Z $1,300")}
R2.STARTS = pd.date_range("2026-01-01", "2026-07-01", freq="MS")
FF = R2.FF


def main() -> int:
    specs = [("friend", s, (1300, lt)) for s in ("W", "Z") for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (_, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    jobs = [(n, s, lt) for n in R2.CELLS for s in R2.STARTS for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(R2.one, jobs, chunksize=1))
    print("ROLLSTART2026: Lucid, 1 account, start on the 1st of each month 2026-01..2026-07, run to 2026-10-29;")
    print("fees/resets + CrossTrade $49/mo; worse of on-time and 1 min late per start\n")
    print(f"  {'start':<9}" + "".join(f"{n + ': hole / 1st pay (mo) / net':>44}" for n in R2.CELLS))
    tot = {n: [] for n in R2.CELLS}
    for s in R2.STARTS:
        line = f"  {s:%Y-%m}  "
        for n in R2.CELLS:
            a, b = R[(n, s, False)], R[(n, s, True)]
            hole, net = np.nanmax([a[0], b[0]]), np.nanmin([a[4], b[4]])
            first = np.nan if np.isnan(a[1]) or np.isnan(b[1]) else max(a[1], b[1])
            tot[n].append(net)
            fp = f"{first:.1f}" if not np.isnan(first) else "none yet"
            line += f"{hole:>20,.0f}{fp:>12}{net:>12,.0f}"
        print(line)
    print("\n  mean net to 2026-10-29: " + ", ".join(f"{n} ${np.mean(v):,.0f}" for n, v in tot.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
