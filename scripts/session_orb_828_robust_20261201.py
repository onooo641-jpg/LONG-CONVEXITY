"""#828 robustness (reported; the registered verdict stands). Executable book: the same orders re-simulated, same accounts.

R1 entries 1 and 3 minutes late       R2 commission x2
R3 by calendar year 2016-2026 (2016-20 in-sample for the choice of L)
R4 start-month risk (118 monthly starts, fresh accounts)
R5 coin-flip portfolio (each account random-signed, 200 runs, seed 1), 2021-26
R6 Lucid 50% add-on instead of the 40% rule (same configurations)

    uv run python -m scripts.session_orb_828_robust_20261201 | tee docs/jx_runs/session_orb_828_robust_20261201.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.radar_price import flip  # noqa: E402
from strategies.session_orb import SessionORBConfig, generate_orders  # noqa: E402

CHOSEN = [("ASIA", 30), ("LONDON", 30), ("NY", 15)]
K = 1.25
RULES, DLL = M.PRODUCTS["Lucid"]


def book(df1m, delay=0, comm_mult=1.0):
    out = {}
    for s, L in CHOSEN:
        o = generate_orders(df1m, SessionORBConfig(session=s, range_minutes=L, target_r=K))
        if delay:
            o = o.assign(valid_from=o["valid_from"] + pd.Timedelta(minutes=delay))
            o = o[o["valid_from"] < o["expires_at"]]
        t = M._filled(simulate(o, df1m, BacktestConfig(risk_per_trade_usd=900)))
        if comm_mult != 1.0:
            c = t["gross_pnl"] - t["net_pnl"]
            t = t.assign(net_pnl=t["gross_pnl"] - comm_mult * c)
        out[s] = t
    return out


def port(b, w, rules=RULES):
    return sum(M.series(t, rules, DLL, w) for t in b.values())


def line(lab, s, w):
    net, py, cash = M.pstats(s, w)
    print(f"  {lab:<40} ${py:>7,.0f}/yr | cash on hand ${cash:>7,.0f}")


def main() -> int:
    df1m = D.load("1m")
    base = book(df1m)
    print("#828 robustness: 3 Lucid accounts (ASIA 30m, LONDON 30m, NY 15m; 1.25R; 40% rule), 2021-01..2026-10 unless stated\n")
    line("registered", port(base, "JUDGED"), "JUDGED")
    print("\nR1 late entries")
    for d in (1, 3):
        line(f"entries {d} min late", port(book(df1m, delay=d), "JUDGED"), "JUDGED")
    print("\nR2 costs")
    line("commission x2", port(book(df1m, comm_mult=2.0), "JUDGED"), "JUDGED")
    print("\nR3 by calendar year (2016-20 in-sample for the choice of L)")
    M.WIN["FULL"] = ("2016-01-01", M.HI)
    s = port(base, "FULL")
    y = s.groupby(s.index.year).last().diff()
    y.iloc[0] = s.groupby(s.index.year).last().iloc[0]
    print("  " + ", ".join(f"{a} ${v:,.0f}" for a, v in y.items()))
    line("full 2016-26", s, "FULL")
    print("\nR4 start-month risk (fresh accounts each month, 2016-01..2025-10)")
    dips, n12 = [], []
    for st in pd.date_range("2016-01-01", "2025-10-01", freq="MS"):
        key = f"S{st:%Y%m}"
        M.WIN[key] = (f"{st:%Y-%m-%d}", M.HI)
        x = port(base, key)
        peak = x.cummax().clip(lower=0)
        dips.append(min(float((x - peak).min()), float(min(0.0, x.min()))))
        one = x[x.index < pd.Timestamp(st, tz="UTC") + pd.DateOffset(months=12)]
        n12.append(float(one.iloc[-1]) if len(one) else 0.0)
    d, n = np.array(dips), np.array(n12)
    print(f"  deepest dip median ${np.median(d):,.0f}, 1 in 10 ${np.percentile(d, 10):,.0f}, worst ${d.min():,.0f}; "
          f"12-month net median ${np.median(n):,.0f}, share losing {np.mean(n < 0):.0%}")
    print("\nR5 coin-flip portfolio (200 runs, seed 1)")
    rng = np.random.default_rng(1)
    nets = []
    for _ in range(200):
        tot = 0.0
        for t in base.values():
            w = M.window(t, "JUDGED")
            g, c = w["gross_pnl"].to_numpy(), (w["gross_pnl"] - w["net_pnl"]).to_numpy()
            tot += float(M.series(flip(w, g, c, rng.choice([-1, 1], len(w))), RULES, DLL, "JUDGED").iloc[-1])
        nets.append(tot)
    nets = np.array(nets)
    print(f"  median ${np.median(nets) / 5.83:,.0f}/yr, 10th pct ${np.percentile(nets, 10) / 5.83:,.0f}/yr, share positive {np.mean(nets > 0):.0%}")
    print("\nR6 Lucid 50% add-on (same configurations)")
    line("50% add-on", port(base, "JUDGED", M.R(RULES, combine_consistency=0.50)), "JUDGED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
