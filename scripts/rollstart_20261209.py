"""ROLLSTART: Lucid W $1,300, one account, fresh start each month 2021-01..2025-10 (docs/PREREG_ROLLSTART_20261209.md).

    uv run python -m scripts.rollstart_20261209
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.firmfit_20261208 as FF

M, L, C850 = FF.M, FF.L, FF.C850
CT_MONTH = 49.0
STARTS = pd.date_range("2021-01-01", "2025-10-01", freq="MS")


def one(args):
    start, late = args
    key = f"R{start:%Y%m}"
    M.WIN[key] = (f"{start:%Y-%m-%d}", M.HI)
    t = FF._B[("W", 1300, late)]
    st = [x for x in [M.capped(M.window(C850.recost(t, "A"), key), 1200)] if len(x)]
    rows, _, _ = L.plan(st, False, True, True)
    s = L.series(rows, key)
    days = np.asarray((s.index - s.index[0]).days, dtype=float)
    s = s - CT_MONTH * 12 / 365.25 * days
    hole = -min(0.0, float(s.min()))
    bottom = s.idxmin()
    pay = rows.loc[rows["event"] == "payout", "ts"]
    first = (pd.Timestamp(pay.min()) - s.index[0]).days / 30.44 if len(pay) else np.nan
    neg = s[s < 0]
    back = (neg.index[-1] - s.index[0]).days / 30.44 if len(neg) else 0.0
    if len(neg) and neg.index[-1] == s.index[-1]:
        back = np.nan                       # still below zero at the end of data
    m_bottom = max((bottom - s.index[0]).days / 30.44, 1.0)
    return args, (hole, first, back, hole / m_bottom, float(s.iloc[-1]))


def main() -> int:
    specs = [("friend", "W", (1300, lt)) for lt in (False, True)]
    with mp.get_context("fork").Pool(2) as pool:
        for (_, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(one, [(s, lt) for s in STARTS for lt in (False, True)], chunksize=1))
    print("ROLLSTART: Lucid W $1,300, 1 account, fresh start on the 1st of each month, run to 2026-10;")
    print("Lucid fees/resets + CrossTrade $49/mo; worse of on-time and 1 min late per start\n")
    print(f"  {'start':<9}{'hole':>8}{'1st payout (mo)':>17}{'back >=0 (mo)':>15}{'$/mo to bottom':>16}{'net to 2026-10':>16}")
    H, F, B, P = [], [], [], []
    for s in STARTS:
        a, b = R[(s, False)], R[(s, True)]
        hole, pm = max(a[0], b[0]), max(a[3], b[3])
        first = np.nanmax([a[1], b[1]]) if not (np.isnan(a[1]) and np.isnan(b[1])) else np.nan
        back = np.nan if (np.isnan(a[2]) or np.isnan(b[2])) else max(a[2], b[2])
        net = min(a[4], b[4])
        H.append(hole); F.append(first); B.append(back); P.append(pm)
        print(f"  {s:%Y-%m}  {hole:>8,.0f}{first:>17.1f}{back:>15.1f}{pm:>16,.0f}{net:>16,.0f}")
    H, F, B, P = map(np.array, (H, F, B, P))
    print("\n  across 58 starts      median      75%      90%    worst")
    for name, x in (("hole $", H), ("1st payout (mo)", F), ("back >= 0 (mo)", B), ("$/mo to bottom", P)):
        x = x[~np.isnan(x)]
        print(f"  {name:<18}" + "".join(f"{np.percentile(x, q):>9,.1f}" for q in (50, 75, 90, 100)))
    print(f"  starts still below zero at 2026-10: {int(np.isnan(B).sum())}; never paid: {int(np.isnan(F).sum())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
