"""STAGGERZ: start Z with 1-2 LucidFlex 50K, add the rest at the first payout (docs/PREREG_STAGGERZ_20261208.md).

    uv run python -m scripts.stagger_z_20261208 | tee docs/jx_runs/stagger_z_20261208.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.budget_z_20261208 as BZ  # sets the #877 model flags first (via #879)

C850, C875, M = BZ.C850, BZ.C875, BZ.M
PLANS = {"A: 5 at once": 5, "B: 1, then +4 at first payout": 1, "C: 2, then +3 at first payout": 2}
BUDGETS = (1000, 1500, 2000, 3000, 5000)
END = pd.Timestamp("2026-10-29", tz="UTC")
_T: list = []


def ct_rows(start, k):
    ms = pd.date_range(start, END, freq="MS")
    ms = ms if len(ms) and ms[0] == start else ms.insert(0, start)
    return pd.DataFrame({"ts": ms, "delta": -BZ.CROSSTRADE_MO * k})


def one(args):
    name, s0 = args
    k0 = PLANS[name]
    r0 = BZ.plan_from([_T[0]], s0)
    parts = [r0.assign(delta=r0["delta"] * k0)[["ts", "delta"]]]
    groups = [(s0, k0)]
    pay = r0[r0["event"] == "payout"]
    if k0 < 5 and len(pay):
        s1 = (pd.Timestamp(pay["ts"].iloc[0]) + pd.offsets.MonthBegin(1)).normalize()
        if s1 < END:
            r1 = BZ.plan_from([_T[0]], s1)
            parts.append(r1.assign(delta=r1["delta"] * (5 - k0))[["ts", "delta"]])
            groups.append((s1, 5 - k0))
    out = {}
    for lab, extra in (("no", []), ("ct", [ct_rows(s0, 1)])):   # addendum A: per user, not per account
        r = pd.concat(parts + extra, ignore_index=True)
        r["ts"] = pd.DatetimeIndex(r["ts"]).tz_convert("UTC")
        r = r.sort_values("ts", kind="mergesort")
        ts = pd.DatetimeIndex(r["ts"])
        net = np.concatenate([[0.0], r["delta"].cumsum().to_numpy()])
        out[lab] = {"worst": net.min(),
                    "n12": r[ts < s0 + pd.DateOffset(months=12)]["delta"].sum(),
                    "n24": r[ts < s0 + pd.DateOffset(months=24)]["delta"].sum()}
    out["acc12"] = sum(k for s, k in groups if s <= s0 + pd.DateOffset(months=12))
    return args, out


def main() -> int:
    t = C875._book(C875._bars(), {}, 1300, True)
    _T.append(M.capped(C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True))
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz="UTC"))
    with mp.get_context("fork").Pool(3) as pool:
        R = dict(pool.map(one, [(p, s) for p in PLANS for s in starts], chunksize=4))
    print("STAGGERZ: Z on LucidFlex 50K at $1,300, certain-only, 1 min late; 118 monthly starts 2016-01..2025-10")
    print("deepest cumulative cash from each start; CrossTrade = $49 per month per user (all accounts together)\n")
    for lab, ct in (("no", "no CrossTrade"), ("ct", "with CrossTrade")):
        print(f"{ct}: share of starts covered (all | 2024-25 starts), cash for 50% / 75%, median net after 12 / 24 months")
        print(f"{'plan':<32}" + "".join(f"{'$' + format(b, ','):>14}" for b in BUDGETS)
              + f"{'50%':>8}{'75%':>8}{'12 mo':>9}{'24 mo':>9}")
        for p in PLANS:
            d = pd.DataFrame([R[(p, s)][lab] for s in starts])
            d24 = pd.DataFrame([R[(p, s)][lab] for s in starts if s.year >= 2024])
            cells = "".join(f"{(-d.worst <= b).mean():>7.0%} | {(-d24.worst <= b).mean():>4.0%}" for b in BUDGETS)
            print(f"{p:<32}{cells}{-d.worst.quantile(0.5):>8,.0f}{-d.worst.quantile(0.25):>8,.0f}"
                  f"{d.n12.median():>9,.0f}{d.n24.median():>9,.0f}")
        print()
    for p in PLANS:
        print(f"{p:<32} accounts running at month 12: median {np.median([R[(p, s)]['acc12'] for s in starts]):.0f}")
    print("\n'Better start' rule: 75% cash need (with CrossTrade) <= half of A's and 24-month median net >= 70% of A's")
    a = pd.DataFrame([R[("A: 5 at once", s)]["ct"] for s in starts])
    for p in list(PLANS)[1:]:
        d = pd.DataFrame([R[(p, s)]["ct"] for s in starts])
        ok = -d.worst.quantile(0.25) <= 0.5 * -a.worst.quantile(0.25) and d.n24.median() >= 0.7 * a.n24.median()
        print(f"  {p}: {'BETTER START' if ok else 'no'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
