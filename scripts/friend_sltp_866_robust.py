"""#866 addendum B robustness: grid edge (0.5R, 0.6R info), coin flip and dip at 1.0R vs 0.75R, both firms.

    uv run python -m scripts.friend_sltp_866_robust | tee docs/jx_runs/friend_sltp_866_robust_20261202.txt
"""
import dataclasses as dc
import sys

sys.argv += ["--lucid-cons", "0.40", "--mae-dll"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.better_865_20261202 import FIRMS, WINS, evaluate  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402
from strategies.ltf_sweep import LTFSweepConfig, generate_orders  # noqa: E402


def trades(bars, tr):
    cfg = dc.replace(LTFSweepConfig(), target_r=tr)
    bt = BacktestConfig(risk_per_trade_usd=900, exit_fill_mode="through" if "--through" in sys.argv else "touch")
    t = M._filled(simulate(generate_orders(bars, cfg), bars, bt))
    return scaled(t.sort_values("exit_ts").reset_index(drop=True), 1300 / 900)


def main():
    bars = D.load("1m")
    print("#866 addendum B: friend's ltf_sweep, buffer 1.0, $1,300 risk, one account\n")
    print("target fills: " + ("THROUGH (one tick beyond)" if "--through" in sys.argv else "touch") + "\n")
    for tr in ((0.75, 1.0) if "--through" in sys.argv else (0.5, 0.6, 0.75, 1.0)):
        t = trades(bars, tr)
        ev = evaluate(t)
        info = " [info]" if tr < 0.75 else ""
        print(f"  {tr:>4}R{info:<7} win rate {(t['net_pnl'] > 0).mean():.1%} | " + " | ".join(
            f"{f} " + " / ".join(f"${ev[f][w]:>7,.0f}" for w in WINS) for f in FIRMS), flush=True)
        if tr in (0.75, 1.0):
            for f, (rules, dll) in FIRMS.items():
                real, dip, fmed, fpos = M.single(t, rules, dll)
                print(f"        {f}: full 2016-26 real ${real:>9,.0f} | coin flip ${fmed:>9,.0f} ({fpos:.0%}) | dip ${dip:>7,.0f}"
                      f" | real > flip: {'yes' if real > fmed else 'NO'}", flush=True)


if __name__ == "__main__":
    main()
