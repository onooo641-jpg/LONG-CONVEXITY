"""#871 regime switch-off for the friend's strategy (docs/PREREG_871_REGIME_SWITCH_20261203.md).

    uv run python -m scripts.regime_871_20261203 | tee docs/jx_runs/regime_871_20261203.txt
"""
import dataclasses as dc
import sys

sys.argv += ["--lucid-cons", "0.40", "--mae-dll"]
import pandas as pd  # noqa: E402

import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.portfolio_20261120 as PF  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.better_865_20261202 import FIRMS  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402
from strategies.ltf_sweep import LTFSweepConfig, generate_orders  # noqa: E402

TR = 0.75
BE = 1 / (1 + TR)
WINS = {"EARLY": ("2010-06-07", "2016-01-01"), "SEARCH": ("2016-01-01", "2021-01-01"),
        "VALIDATE": ("2021-01-01", "2024-01-01"), "HOLDOUT": ("2024-01-01", "2026-10-29")}


def switched(t, n):
    """Keep a trade only while the switch is on; the switch looks at the previous n paper trades closed before entry."""
    keep, on = [], True
    exits, wins = t["exit_ts"].to_numpy(), (t["net_pnl"] > 0).to_numpy()
    for i, row in enumerate(t.itertuples()):
        past = [w for e, w in zip(exits[:i], wins[:i]) if e < row.entry_ts][-n:]
        if len(past) == n:
            wr = sum(past) / n
            if on and wr < BE:
                on = False
            elif not on and wr >= BE + 0.03:
                on = True
        keep.append(on)
    return t[keep].reset_index(drop=True)


def yr(t, w):
    lo, hi = WINS[w]
    M.WIN[w] = (lo, hi)
    saved = PF.DAYS
    if w == "EARLY":
        PF.DAYS = pd.date_range(lo, hi, freq="D", tz="UTC")
    try:
        sub = t[(t.entry_ts >= pd.Timestamp(lo, tz="UTC")) & (t.entry_ts < pd.Timestamp(hi, tz="UTC"))]
        if len(sub) < 5:
            return {f: 0.0 for f in FIRMS}
        return {f: M.pstats(M.series(sub, r, d, w), w)[1] for f, (r, d) in FIRMS.items()}
    finally:
        PF.DAYS = saved


def main():
    bars = D.load("1m")
    t = simulate(generate_orders(bars, dc.replace(LTFSweepConfig(), target_r=TR)), bars, BacktestConfig(risk_per_trade_usd=900))
    t = t[t["filled"]].sort_values("entry_ts").reset_index(drop=True)
    t = scaled(t, 1300 / 900)
    print("#871 regime switch-off, friend's strategy $1,300 0.75R, one account; $/yr EARLY / SEARCH / VALIDATE / HOLDOUT\n")
    base = {w: yr(t, w) for w in WINS}
    print("  no switch      " + " | ".join(f"{f} " + " / ".join(f"${base[w][f]:>7,.0f}" for w in WINS) for f in FIRMS), flush=True)
    verdict = None
    for n in (40, 20, 60):
        s = switched(t, n)
        res = {w: yr(s, w) for w in WINS}
        kept = {w: len(s[(s.entry_ts >= pd.Timestamp(WINS[w][0], tz="UTC")) & (s.entry_ts < pd.Timestamp(WINS[w][1], tz="UTC"))])
                / max(1, len(t[(t.entry_ts >= pd.Timestamp(WINS[w][0], tz="UTC")) & (t.entry_ts < pd.Timestamp(WINS[w][1], tz="UTC"))]))
                for w in WINS}
        tag = "" if n == 40 else " [info]"
        print(f"  switch N={n:<3}{tag:<7}" + " | ".join(f"{f} " + " / ".join(f"${res[w][f]:>7,.0f}" for w in WINS) for f in FIRMS)
              + "   trades kept " + " / ".join(f"{kept[w]:.0%}" for w in WINS), flush=True)
        if n == 40:
            verdict = all(res["EARLY"][f] >= base["EARLY"][f] and res["SEARCH"][f] >= base["SEARCH"][f]
                          and res["VALIDATE"][f] + res["HOLDOUT"][f] >= 0.9 * (base["VALIDATE"][f] + base["HOLDOUT"][f])
                          for f in FIRMS)
    print(f"\nVERDICT #871 (N=40): {'PASS: the switch protects the dead periods and costs <= 10% in 2021-26' if verdict else 'fail'}")


if __name__ == "__main__":
    main()
