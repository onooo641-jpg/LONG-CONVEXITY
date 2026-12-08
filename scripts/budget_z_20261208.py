"""BUDGETZ: start-up cash for Z (the friend's strategy) on LucidFlex 50K (docs/PREREG_BUDGETZ_20261208.md).
Same method as #881 / BUDGETW: one start per month 2016-01..2025-10, deepest cumulative cash from that start.

    uv run python -m scripts.budget_z_20261208 | tee docs/jx_runs/budget_z_20261208.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.lucid_levers_879_20261208 as P879  # sets the #877 model flags first
import scripts.lucid_live_843_20261201 as L

P877, C850, C875, M, SP, T = P879.P877, P879.C850, P879.C875, P879.M, P879.SP, P879.T
L.live_phase = P879._orig_live
CROSSTRADE_MO = 49.0
_ST = None
_BOOKS: dict = {}


def plan_from(streams, s0):
    """L.plan with the first start at s0 instead of the beginning of history (code otherwise identical)."""
    out, S = [], s0
    while True:
        ch = [L.chain(t, S, False) for t in streams]
        Ts = [s[1] for _, segs in ch for s in segs if s[2] == "xfa_complete"]
        if not Ts:
            out += [r for r, _ in ch]
            break
        Tt = min(Ts)
        out += [r[r["ts"] <= Tt] for r, _ in ch]
        ends = []
        for t, (_, segs) in zip(streams, ch):
            if any(s[0] <= Tt and (s[1] is None or s[1] >= Tt) and any(x <= Tt for x in s[3]) for s in segs):
                e, d = L.live_phase(t, Tt)
                out.append(d)
                ends.append(e)
        if any(e is None for e in ends):
            break
        S = max(ends) + L.COOLDOWN
    return pd.concat([x for x in out if len(x)], ignore_index=True)


def one(args):
    key, s0 = args
    t = _BOOKS[key[0]]
    st = [t] * 5 if key[1] == "plan" else [t]
    r = plan_from(st, s0).sort_values("ts", kind="mergesort")
    ts = pd.DatetimeIndex(r["ts"])
    net = np.concatenate([[0.0], r["delta"].cumsum().to_numpy()])
    i = int(net.argmin())
    months = 0.0 if i == 0 else max((ts[i - 1] - s0).days / 30.44, 0.0)
    pay = r[r["event"] == "payout"]
    n12 = r[ts < s0 + pd.DateOffset(months=12)]["delta"].sum()
    return args, {"worst": net.min(), "worst_ct": net.min() - CROSSTRADE_MO * (months + 1),
                  "days": (pd.Timestamp(pay["ts"].iloc[0]) - s0).days if len(pay) else np.nan,
                  "net12": n12 - 12 * CROSSTRADE_MO}


def main() -> int:
    bars = C875._bars()
    for lab, late in (("on time", False), ("1 min late", True)):
        t = C875._book(bars, {}, 1300, late)
        _BOOKS[lab] = M.capped(C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True)
    tz = _BOOKS["on time"]["entry_ts"].dt.tz
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz=tz))
    keys = [(lab, n) for lab in _BOOKS for n in ("one", "plan")]
    with mp.get_context("fork").Pool(3) as pool:
        R = dict(pool.map(one, [(k, s) for k in keys for s in starts], chunksize=4))
    print("BUDGETZ start-up cash, Z (friend's strategy) on LucidFlex 50K at $1,300, certain-only fill bar")
    print(f"{len(starts)} monthly starts 2016-01..2025-10; deepest cumulative cash from each start (fees, resets, commission);"
          " 'with CrossTrade' adds $49/mo per user (all accounts together) up to that point\n")
    for k in keys:
        label = f"Z {k[0]}, {'1 account' if k[1] == 'one' else '5 accounts'}"
        for col, name in (("worst", "no CrossTrade"), ("worst_ct", "with CrossTrade")):
            d = pd.DataFrame([R[(k, s)] for s in starts])
            r24 = pd.DataFrame([R[(k, s)] for s in starts if s.year >= 2024])
            q = ", ".join(f"{c}% ${-d[col].quantile(1 - c / 100):,.0f}" for c in (50, 55, 75, 90))
            q24 = ", ".join(f"{c}% ${-r24[col].quantile(1 - c / 100):,.0f}" for c in (50, 55, 90))
            print(f"{label:<28} {name:<16} covers {q}, worst ${-d[col].min():,.0f} | 2024-25 starts: {q24}, "
                  f"worst ${-r24[col].min():,.0f}")
        d = pd.DataFrame([R[(k, s)] for s in starts])
        d24 = pd.DataFrame([R[(k, s)] for s in starts if s.year >= 2024])
        print(f"{'':<28} first payout: median {d.days.median():.0f} days (2024-25 starts {d24.days.median():.0f}) | net "
              f"after 12 months (with CrossTrade): median ${d.net12.median():,.0f}, below $0 in {(d.net12 < 0).mean():.0%}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
