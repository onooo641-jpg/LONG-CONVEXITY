"""#829 robustness for the 5-account Lucid portfolio (NQ ASIA 30m, NQ LONDON 30m, NQ NY 15m, ES NY 15m, ES LONDON 30m;
1.25R; 40% rule; anti-hedge across all). Reported; the registered verdict stands. Executable book throughout.

R1 entries 1 / 3 minutes late (orders re-simulated)   R2 by calendar year 2016-26   R3 start-month risk
R4 coin-flip portfolio (200 runs, seed 1)             R5 plus 1 Topstep account on the friend's strategy (information)

    uv run python -m scripts.p5_robust_829_20261201 | tee docs/jx_runs/p5_robust_829_20261201.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for, config_for  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402
from scripts.radar_price import flip  # noqa: E402
from strategies.session_orb import SessionORBConfig, generate_orders  # noqa: E402

ACCTS = [("NQ", "ASIA", 30), ("NQ", "LONDON", 30), ("NQ", "NY", 15), ("ES", "NY", 15), ("ES", "LONDON", 30)]
RULES, DLL = M.PRODUCTS["Lucid"]


def book(bars, delay=0):
    out = {}
    for mk, s, L in ACCTS:
        kw = {"min_range": 8.0, "max_range": 60.0} if mk == "ES" else {}
        o = generate_orders(bars[mk], SessionORBConfig(session=s, range_minutes=L, target_r=1.25, **kw))
        if delay:
            o = o.assign(valid_from=o["valid_from"] + pd.Timedelta(minutes=delay))
            o = o[o["valid_from"] < o["expires_at"]]
        cfg = config_for("ES") if mk == "ES" else BacktestConfig(risk_per_trade_usd=900)
        out[f"{mk}:{s}"] = M._filled(simulate(o, bars[mk], cfg))
    f, _ = no_cross_hedge(out)
    return f


def port(b, w):
    return sum(M.series(t, RULES, DLL, w) for t in b.values())


def line(lab, s, w):
    net, py, cash = M.pstats(s, w)
    print(f"  {lab:<44} ${py:>7,.0f}/yr | cash on hand ${cash:>7,.0f}")


def main() -> int:
    bars = {"NQ": D.load("1m"), "ES": bars_for("ES")}
    base = book(bars)
    print("#829 robustness, 5 Lucid accounts, 2021-01..2026-10 unless stated\n")
    line("registered P5", port(base, "JUDGED"), "JUDGED")
    line("registered P5, HOLDOUT", port(base, "HOLDOUT"), "HOLDOUT")
    print("\nR1 late entries")
    for d in (1, 3):
        line(f"entries {d} min late", port(book(bars, d), "JUDGED"), "JUDGED")
    print("\nR2 by calendar year (2016-20 in-sample for the choice of L)")
    M.WIN["FULL"] = ("2016-01-01", M.HI)
    s = port(base, "FULL")
    y = s.groupby(s.index.year).last().diff()
    y.iloc[0] = s.groupby(s.index.year).last().iloc[0]
    print("  " + ", ".join(f"{a} ${v:,.0f}" for a, v in y.items()))
    line("full 2016-26", s, "FULL")
    print("\nR3 start-month risk (fresh accounts each month, 2016-01..2025-10)")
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
    print("\nR4 coin-flip portfolio (200 runs, seed 1)")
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
    print(f"  median ${np.median(nets) / 5.83:,.0f}/yr, 10th pct ${np.percentile(nets, 10) / 5.83:,.0f}/yr, positive {np.mean(nets > 0):.0%}")
    print("\nR5 information: P5 + 1 Topstep account on the friend's strategy (anti-hedge across all 6)")
    six = {**{k: v for k, v in base.items()}, "friend": M.all_trades()[M.FRIEND]}
    f6, sk = no_cross_hedge(six)
    for w in ("JUDGED", "HOLDOUT"):
        s6 = sum(M.series(f6[a], RULES, DLL, w) for a in base) + M.series(f6["friend"], *M.PRODUCTS["Topstep"], w)
        line(f"P5 + Topstep friend, {w}", s6, w)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
