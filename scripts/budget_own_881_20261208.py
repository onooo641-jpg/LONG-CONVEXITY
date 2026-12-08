"""#881 start-up cash for the own streams on LucidFlex 50K (docs/PREREG_881_BUDGET_OWN_LUCID_20261208.md).
Same method as BUDGETW (scripts/budget_w_20261207.py) on the #879 S50 book: one start per month 2016-01..2025-10,
deepest cumulative cash from that start, for one account (each stream alone) and the full 5-account plan.

    uv run python -m scripts.budget_own_881_20261208 | tee docs/jx_runs/budget_own_881_20261208.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.lucid_levers_879_20261208 as P879  # noqa: I001  (sets the #877 model flags first)
import scripts.lucid_live_843_20261201 as L
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import scaled

P877, C850, C875, M, SP, T = P879.P877, P879.C850, P879.C875, P879.M, P879.SP, P879.T
L.live_phase = P879._orig_live
CROSSTRADE_MO = 49.0
_ST = None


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
    st = _ST if key == "plan" else [_ST[key]]
    r = plan_from(st, s0).sort_values("ts", kind="mergesort")
    ts = pd.DatetimeIndex(r["ts"])
    net = np.concatenate([[0.0], r["delta"].cumsum().to_numpy()])
    i = int(net.argmin())
    months = 0.0 if i == 0 else max((ts[i - 1] - s0).days / 30.44, 0.0)
    pay = r[r["event"] == "payout"]
    n12 = r[ts < s0 + pd.DateOffset(months=12)]["delta"].sum()
    return args, dict(worst=net.min(), worst_ct=net.min() - CROSSTRADE_MO * len(st) * (months + 1),
                      days=(pd.Timestamp(pay["ts"].iloc[0]) - s0).days if len(pay) else np.nan,
                      net12=n12 - 12 * CROSSTRADE_MO * len(st))


def main() -> int:
    global _ST
    P877._BARS = C875._bars()
    own = T.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}, "through")
    friend = C875._book(P877._BARS, P877.STRATS["W"], 1300, False)
    filt, skipped = no_cross_hedge({**own, "friend": friend})
    _ST = [M.capped(C850.recost(scaled(t, 1300 / 900), "A"), 1200) for k, t in filt.items() if k != "friend"]
    tz = _ST[0]["entry_ts"].dt.tz
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz=tz))
    jobs = [(k, s) for k in ["plan", *range(len(_ST))] for s in starts]
    with mp.get_context("fork").Pool(3) as pool:
        R = dict(pool.map(one, jobs, chunksize=4))
    print(f"#881 start-up cash, own #829 streams on LucidFlex 50K at $1,300 (#879 S50 book; anti-hedge skipped {skipped})")
    print(f"{len(starts)} monthly starts 2016-01..2025-10; deepest cumulative cash from each start (fees, resets, commission);"
          " 'with CrossTrade' adds $49/mo per account up to that point\n")
    for label, keys in (("ONE account (each stream alone, pooled)", list(range(len(_ST)))), ("FULL PLAN (5 accounts)", ["plan"])):
        for col, name in (("worst", "fees only"), ("worst_ct", "with CrossTrade")):
            d = pd.DataFrame([R[(k, s)] for k in keys for s in starts])
            r24 = pd.DataFrame([R[(k, s)] for k in keys for s in starts if s.year >= 2024])
            q = ", ".join(f"{c}% ${-d[col].quantile(1 - c / 100):,.0f}" for c in (50, 55, 75, 90))
            q24 = ", ".join(f"{c}% ${-r24[col].quantile(1 - c / 100):,.0f}" for c in (50, 55, 90))
            print(f"{label:<40} {name:<16} covers {q}, worst ${-d[col].min():,.0f} | 2024-25 starts: {q24}, worst ${-r24[col].min():,.0f}")
        d = pd.DataFrame([R[(k, s)] for k in keys for s in starts])
        print(f"{'':<40} first payout: median {d.days.median():.0f} days | net after 12 months (after CrossTrade): median "
              f"${d.net12.median():,.0f}, below $0 in {(d.net12 < 0).mean():.0%}\n")
    print("Per stream (one account, fees only): " + " | ".join(
        f"s{k} 55% ${-pd.Series([R[(k, s)]['worst'] for s in starts]).quantile(0.45):,.0f} worst "
        f"${-min(R[(k, s)]['worst'] for s in starts):,.0f}" for k in range(len(_ST))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
