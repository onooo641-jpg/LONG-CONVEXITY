"""#834: own streams outside NY + friend at Topstep vs the PL4 plans (docs/PREREG_834_PLAN_NO_NY_OWN_20261201.md).

    uv run python -m scripts.plan_834_20261201 | tee docs/jx_runs/plan_834_20261201.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402

LR, LD = M.PRODUCTS["Lucid"]
TR, TD = M.PRODUCTS["Topstep"]
NO_NY = ["NQ:ASIA", "NQ:LONDON", "ES:LONDON"]


def stats(fn):
    j, h = M.pstats(fn("JUDGED"), "JUDGED"), M.pstats(fn("HOLDOUT"), "HOLDOUT")
    dips = []
    for st in pd.date_range("2016-01-01", "2025-10-01", freq="MS"):
        key = f"S{st:%Y%m}"
        M.WIN[key] = (f"{st:%Y-%m-%d}", M.HI)
        x = fn(key)
        peak = x.cummax().clip(lower=0)
        dips.append(min(float((x - peak).min()), float(min(0.0, x.min()))))
    return j, h, float(np.min(dips))


def main() -> int:
    raw = P.book({"NQ": D.load("1m"), "ES": bars_for("ES")})
    friend = M.all_trades()[M.FRIEND]
    a5, s5 = no_cross_hedge({**raw, "friend": friend})
    a3, s3 = no_cross_hedge({**{k: raw[k] for k in NO_NY}, "friend": friend})
    print("#834 own streams outside NY + friend at Topstep, vs PL4 (anti-hedge across all)")
    print("  skipped, PL4: " + ", ".join(f"{a} {n}" for a, n in s5.items()))
    print("  skipped, no-NY: " + ", ".join(f"{a} {n}" for a, n in s3.items()) + "\n")
    for n in (1, 3, 5):
        pl4 = stats(lambda w: sum(M.series(a5[a], LR, LD, w) for a in raw) + n * M.series(a5["friend"], TR, TD, w))
        nny = stats(lambda w: sum(M.series(a3[a], LR, LD, w) for a in NO_NY) + n * M.series(a3["friend"], TR, TD, w))
        better = nny[0][1] >= pl4[0][1] and nny[1][1] >= pl4[1][1]
        for lab, r in ((f"PL4: Lucid 5 own + Topstep {n} friend", pl4), (f"no-NY: Lucid 3 own + Topstep {n} friend", nny)):
            print(f"  {lab:<40} ${r[0][1]:>7,.0f}/yr (cash ${r[0][2]:>6,.0f}) | holdout ${r[1][1]:>7,.0f}/yr | worst start dip ${r[2]:>7,.0f}")
        print(f"  n={n}: {'NO-NY IS BETTER' if better else 'PL4 stands'}\n", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
