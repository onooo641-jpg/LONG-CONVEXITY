"""#869 the friend's strategy and the #863/#866 changes on 2010-06..2015-12, never used before (docs/PREREG_869_EARLY_YEARS_20261203.md).

    uv run python -m scripts.early_869_20261203 | tee docs/jx_runs/early_869_20261203.txt
"""
import dataclasses as dc
import sys

sys.argv += ["--lucid-cons", "0.40", "--mae-dll"]
import pandas as pd  # noqa: E402

import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.better_865_20261202 import FIRMS  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402
from strategies.ltf_sweep import LTFSweepConfig, generate_orders  # noqa: E402

LO, HI = "2010-06-07", "2016-01-01"
M.WIN["EARLY"] = (LO, HI)
import scripts.portfolio_20261120 as PF  # noqa: E402
PF.DAYS = pd.date_range(LO, HI, freq="D", tz="UTC")   # the daily calendar is 2016-2026 by default (mechanical fix)


def early_trades(bars, tr, risk):
    t = simulate(generate_orders(bars, dc.replace(LTFSweepConfig(), target_r=tr)), bars, BacktestConfig(risk_per_trade_usd=900))
    t = t[t["filled"]]
    t = t[(t.entry_ts >= pd.Timestamp(LO, tz="UTC")) & (t.entry_ts < pd.Timestamp(HI, tz="UTC"))]
    return scaled(t.sort_values("exit_ts").reset_index(drop=True), risk / 900)


def main():
    bars = D.load("1m")
    print("#869 friend's strategy on 2010-06..2015-12 (never used for any choice), one account\n")
    res = {}
    for name, tr, risk in (("A original $900 1R", 1.0, 900), ("B $1,300 1R", 1.0, 1300), ("C $1,300 0.75R", 0.75, 1300)):
        t = early_trades(bars, tr, risk)
        own = t["net_pnl"].sum() / ((pd.Timestamp(HI) - pd.Timestamp(LO)).days / 365.25)
        print(f"  {name:<20} trades {len(t):>4}, win rate {(t['net_pnl'] > 0).mean():.1%}, own-money ${own:>8,.0f}/yr", flush=True)
        res[name] = {}
        for f, (rules, dll) in FIRMS.items():
            yr = M.pstats(M.series(t, rules, dll, "EARLY"), "EARLY")[1]
            real, dip, fmed, fpos = M.single(t, rules, dll)
            res[name][f] = (yr, real, fmed)
            print(f"     {f:<8} ${yr:>8,.0f}/yr | real ${real:>9,.0f} vs coin flip ${fmed:>9,.0f} ({fpos:.0%}) | dip ${dip:>7,.0f}", flush=True)
    A, B, C = (res[k] for k in res)
    hold = all(C[f][0] >= B[f][0] >= A[f][0] and C[f][0] > 0 for f in FIRMS)
    edge = all(C[f][1] > C[f][2] for f in FIRMS)
    print(f"\nVERDICT #869: changes hold on 2010-15: {'YES' if hold else 'NO'}; C beats its coin flip at both firms: {'YES' if edge else 'NO'}")


if __name__ == "__main__":
    main()
