"""#822 robustness (reported, does not change the registered verdict). All checks run on the executable book: the same
orders re-simulated, the same anti-hedge filter, the same recycle accounts.

R1 entries 1 and 3 minutes late (orders re-simulated with valid_from shifted)
R2 Lucid's 5-funded-accounts-per-household cap: drop the selected strategy with the lowest SEARCH Lucid real (rule fixed here)
R3 P-own (Lucid) by calendar year, 2021-2026
R4 P-own (Lucid) over the full 2016-01..2026-10 (2016-20 is in-sample for the selection)
R5 coin-flip portfolio: every own account's trades with random signs (seed 1, 200 runs), portfolio net 2021-26

    uv run python -m scripts.own_portfolio_822_robust_20261201 | tee docs/jx_runs/own_portfolio_822_robust_20261201.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.own_portfolio_822_20261201 as M
from backtest.engine import BacktestConfig, simulate
from ict import data as D
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import flip
from strategies import registry

SEL = ["silver_bullet", "turtle_soup", "ob_retest", "breaker_retest", "ote_retracement", "sfp_reversal"]
SEARCH_REAL = {"silver_bullet": 12488, "turtle_soup": 5036, "ob_retest": 2959, "breaker_retest": 9335, "ote_retracement": 1910,
               "sfp_reversal": 3939}   # from docs/jx_runs/own_portfolio_822_20261201.txt (SEARCH, Lucid)
RULES, DLL = M.PRODUCTS["Lucid"]


def port(tr, members, w="JUDGED"):
    f, _ = no_cross_hedge({n: tr[n] for n in members})
    s = sum(M.series(f[n], RULES, DLL, w) for n in members)
    return s, M.pstats(s, w)


def line(lab, st):
    net, py, cash = st
    print(f"  {lab:<44} net ${net:>9,.0f} (${py:>7,.0f}/yr) | cash on hand ${cash:>7,.0f} | net per $ cash {net / max(cash, 1):.1f}")


def main() -> int:
    tr = M.all_trades()
    print("#822 robustness (P-own on Lucid unless stated; registered verdict unchanged)\n")
    _, base = port(tr, SEL)
    line("registered P-own, 2021-01..2026-10", base)

    print("\nR1 late entries (orders re-simulated)")
    df1m, df5m = D.load("1m"), D.load("5m")
    for delay in (1, 3):
        late = {}
        for n in SEL:
            o = registry.generate(n, df5m)
            o = o.assign(valid_from=o["valid_from"] + pd.Timedelta(minutes=delay))
            o = o[o["valid_from"] < o["expires_at"]]
            late[n] = M._filled(simulate(o, df1m, BacktestConfig(risk_per_trade_usd=900)))
        _, st = port(late, SEL)
        line(f"entries {delay} min late", st)

    print("\nR2 Lucid cap of 5 funded accounts per household")
    drop = min(SEL, key=lambda n: SEARCH_REAL[n])
    five = [n for n in SEL if n != drop]
    _, st = port(tr, five)
    line(f"5 accounts (drop {drop}, lowest SEARCH real)", st)
    _, st = port(tr, five, "HOLDOUT")
    line("   same, HOLDOUT 2024-01..2026-10", st)

    print("\nR3 by calendar year (registered P-own)")
    s, _ = port(tr, SEL)
    yearly = s.groupby(s.index.year).last().diff()
    yearly.iloc[0] = s.groupby(s.index.year).last().iloc[0]
    print("  " + ", ".join(f"{y} ${v:,.0f}" for y, v in yearly.items()))

    print("\nR4 full 2016-01..2026-10 (2016-20 in-sample for the selection)")
    M.WIN["FULL"] = ("2016-01-01", M.HI)
    _, st = port(tr, SEL, "FULL")
    line("P-own full period", st)
    s_full, _ = port(tr, SEL, "FULL")
    yearly = s_full.groupby(s_full.index.year).last().diff()
    yearly.iloc[0] = s_full.groupby(s_full.index.year).last().iloc[0]
    print("  by year: " + ", ".join(f"{y} ${v:,.0f}" for y, v in yearly.items()))

    print("\nR5 coin-flip portfolio (each own account's trades random-signed, seed 1, 200 runs, 2021-26)")
    f, _ = no_cross_hedge({n: tr[n] for n in SEL})
    rng = np.random.default_rng(1)
    nets = []
    for _ in range(200):
        tot = 0.0
        for n in SEL:
            t = M.window(f[n], "JUDGED")
            g, comm = t["gross_pnl"].to_numpy(), (t["gross_pnl"] - t["net_pnl"]).to_numpy()
            tt = flip(t, g, comm, rng.choice([-1, 1], len(t)))
            tot += float(M.series(tt, RULES, DLL, "JUDGED").iloc[-1])
        nets.append(tot)
    nets = np.array(nets)
    print(f"  portfolio net: median ${np.median(nets):,.0f} (${np.median(nets) / 5.83:,.0f}/yr), 10th pct ${np.percentile(nets, 10):,.0f}, "
          f"share positive {(nets > 0).mean():.0%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
