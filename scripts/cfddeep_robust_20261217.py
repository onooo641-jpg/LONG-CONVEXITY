"""CFDDEEP robustness on the executable book (context, not a gate): the chosen TFW/OFP cells by calendar year, at lower
risk, with extra slippage on stop exits (gap through the stop; raises MAE too, so TFW's 1% floating rule can bind),
and accounts bought / payouts per year.

    uv run python -m scripts.cfddeep_robust_20261217 | tee docs/jx_runs/cfddeep_robust_20261217.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

import scripts.cfddeep_20261217 as X

C, T, G = X.C, X.T, X.G
CHOSEN = {"TFW Rapid PRO 100K": ("OD0945", 30, 3, 955, .009), "TFW Rapid PRO 50K": ("OD0945", 30, 3, 955, .009),
          "OFP Classic 100K": ("OD0945", 20, 6, 955, .02), "OFP Plus 100K": ("OD1000", 20, 6, 955, .02)}
YEARS = [(f"{y}", f"{y}-01-01", f"{y + 1}-01-01") for y in range(2016, 2026)] + [("2026*", "2026-01-01", "2026-10-29")]


def slip(t, b, pts, S):
    """Extra `pts` adverse slippage on trades that exit at the stop (pts < 0 with exit at stop price)."""
    if pts == 0:
        return t
    t = t.copy()
    units = t.contracts.to_numpy()
    st = np.isclose(b.sort_values("exit_ts", kind="stable").reset_index(drop=True).pts.to_numpy(), -S)
    extra = np.where(st, units * 2.0 * pts, 0.0)
    t["net_pnl"] = t.net_pnl - extra
    t["gross_pnl"] = t.gross_pnl - extra
    t["mae_usd"] = t.mae_usd + extra
    return t


def tfw_counts(t, size, fee, lo, hi):
    y, dip, buys, pays = T.sim(t, size, fee, lo, hi, "lock", "pessimistic", 1.0)
    return y, dip, buys, pays


def main() -> int:
    C.init()
    print("CFDDEEP robustness (context): chosen cells from docs/jx_runs/cfddeep_20261217.txt. $/yr per account, judged fee.\n")
    for p, (rule, S, k, flat, rk) in CHOSEN.items():
        size, lev, risks, runs = X.PROGS[p]
        run = next(iter(runs.values()))
        b = C.base(X.rows(rule, S, k, flat))
        print(f"== {p}: {rule} S={S} k={k} flat {flat // 60}:{flat % 60:02d}, fee {next(iter(runs))}")
        print(f"  {'variant':<26}" + "".join(f"{w:>9}" for w in X.WIN) + f"{'cash':>8}")
        for r2 in sorted({rk, .0075, .005} if rk < .01 else {rk, .015, .01}, reverse=True):
            for sp in (0, 2, 5):
                t = slip(X.trades(b, size, lev, r2, S), b, sp, S)
                r = {w: run(t, lo, hi) for w, (lo, hi) in X.WIN.items()}
                print(f"  risk {r2:.2%} stop slip +{sp} pts".ljust(28) + "".join(f"{r[w][0]:>9,.0f}" for w in X.WIN)
                      + f"{r['24-26'][1]:>8,.0f}")
        t = X.trades(b, size, lev, rk, S)
        print("  by calendar year ($ that year, chosen risk, no extra slip): " + ", ".join(
            f"{lab} {run(t, lo, hi)[0] * ((pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25):,.0f}" for lab, lo, hi in YEARS))
        if p.startswith("TFW"):
            fee = float(next(iter(runs)).split("$")[1].replace(",", ""))
            for w, (lo, hi) in X.WIN.items():
                y, dip, bu, pa = tfw_counts(t, size, fee, lo, hi)
                print(f"  {w}: accounts bought {bu / X.YRS[w]:.1f}/yr, rewards {pa / X.YRS[w]:.1f}/yr")
        else:
            nm = "Classic $335" if "Classic" in p else "Plus $670"
            fee, floor, daily, cons, mindays, minw, *_ = G.CASES[nm]
            for w, (lo, hi) in X.WIN.items():
                y, dip, bu, pa = G.indep(t, fee, floor, daily, cons, mindays, minw, lo, hi)
                print(f"  {w}: accounts bought {bu / X.YRS[w]:.1f}/yr, payouts {pa / X.YRS[w]:.1f}/yr")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
