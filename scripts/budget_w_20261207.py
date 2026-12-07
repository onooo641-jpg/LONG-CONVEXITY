"""How much cash to prepare for one account running W ($1,300, corrected AUDITW model C1-C5, strict fills)?
Same method as B850 (scripts/budget850_20261129.py): one start on the 1st of each month 2016-01..2025-10 (118 starts);
for each, the deepest cumulative cash position (fees, resets, platform fee) before it recovers. Also his original at
$900 on the same corrected model, so the old $850 figure can be read against it.

    uv run python -m scripts.budget_w_20261207 | tee docs/jx_runs/budget_w_20261207.txt
"""
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.audit_w_20261207 as A
from backtest.recycle import Policy, recycle
from scripts.marketmix_corrected_20261126 import capped

BUDGETS = (850, 1300, 2000, 3000, 4000, 5000)


def trades(name):
    import dataclasses as dc
    from backtest.engine import BacktestConfig, simulate
    from strategies.ltf_sweep import LTFSweepConfig, generate_orders
    kw, risk = A.CONFIGS[name]
    o = A.snap_orders(generate_orders(A._BARS, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True)))
    st = A.FILLS["strict"][0]
    t = A.M._filled(simulate(o, A._BARS, BacktestConfig(risk_per_trade_usd=risk, **st)))
    return t.sort_values("exit_ts").reset_index(drop=True)


def starts(t, rules):
    pol = Policy.IMMEDIATE if rules.mll_locks_at is None else Policy.LOCK_FIRST
    entry = pd.DatetimeIndex(t["entry_ts"])
    rows, s0 = [], pd.Timestamp("2016-01-01", tz=entry.tz)
    while s0 <= pd.Timestamp("2025-10-01", tz=entry.tz):
        ch = t[entry >= s0].reset_index(drop=True)
        tl = pd.DataFrame(recycle(ch, rules, policy=pol)["timeline"])
        net = np.concatenate([[0.0], tl["net"].to_numpy()])
        pay = tl[tl.event == "payout"]
        t0 = ch["entry_ts"].iloc[0]
        pos = tl[tl["net"] > 0]
        rows.append(dict(start=s0, worst=net.min(), days=(pd.to_datetime(pay["ts"].iloc[0]) - t0).days if len(pay) else np.nan,
                         first=float(pay["cash"].iloc[0]) if len(pay) else np.nan,
                         even=(pd.to_datetime(pos["ts"].iloc[0]) - t0).days if len(pos) else np.nan,
                         net12=float(tl[pd.to_datetime(tl.ts) < t0 + pd.DateOffset(months=12)]["net"].iloc[-1])))
        s0 += pd.DateOffset(months=1)
    return pd.DataFrame(rows)


def job(args):
    name, firm = args
    rules, dll = A.FIRMS_COST[firm]
    t = trades(name)
    return args, starts(capped(t, dll) if dll else t, rules)


def main():
    from ict import data as D
    A._BARS = D.load("1m")
    jobs = [(n, f) for n in ("W", "His original ($900)") for f in A.FIRMS_COST]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("Start-up cash for ONE account: deepest cumulative cash position per monthly start, 118 starts 2016-01..2025-10")
    print("(corrected model C1-C5: closed-bar stop, tick rounding, direct sizing, platform fee; strict fills)\n")
    for (name, firm), d in R.items():
        rec = d[d.start >= pd.Timestamp("2023-01-01", tz=d.start.dt.tz)]
        cover = ", ".join(f"${b:,} {(d.worst >= -b).mean():.0%}" for b in BUDGETS)
        print(f"{name:<20} {firm:<8} enough for: {cover}")
        print(f"{'':<29} deepest: median ${d.worst.median():,.0f}, 90th pct ${d.worst.quantile(0.10):,.0f}, worst ${d.worst.min():,.0f}"
              f" | 2023-25 starts ({len(rec)}): median ${rec.worst.median():,.0f}, worst ${rec.worst.min():,.0f}"
              f" | days to first payout: median {d.days.median():.0f}")
        q = {c: -d.worst.quantile(1 - c / 100) for c in (50, 55, 60, 75, 90, 95)}
        print(f"{'':<29} cash needed to cover: " + ", ".join(f"{c}% ${v:,.0f}" for c, v in q.items()))
        print(f"{'':<29} first payout: median ${d['first'].median():,.0f} after {d.days.median():.0f} days | back above $0 "
              f"(cash in > cash out): median {d.even.median():.0f} days, 1 in 4 later than {d.even.quantile(0.75):.0f} | "
              f"net after 12 months: median ${d.net12.median():,.0f}, below $0 in {(d.net12 < 0).mean():.0%} of starts")
        r24 = d[d.start >= pd.Timestamp("2024-01-01", tz=d.start.dt.tz)]
        q24 = {c: -r24.worst.quantile(1 - c / 100) for c in (50, 55, 75, 90)}
        print(f"{'':<29} 2024-25 starts only ({len(r24)}): " + ", ".join(f"{c}% ${v:,.0f}" for c, v in q24.items())
              + f", worst ${-r24.worst.min():,.0f}")


if __name__ == "__main__":
    main()
