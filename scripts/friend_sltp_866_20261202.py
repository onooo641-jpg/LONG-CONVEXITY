"""#866 stop/target variants of the friend's ltf_sweep, judged on prop results (docs/PREREG_866_FRIEND_SLTP_PROP_20261202.md).

    uv run python -m scripts.friend_sltp_866_20261202 | tee docs/jx_runs/friend_sltp_866_20261202.txt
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


def main():
    bars = D.load("1m")
    print("#866 friend's ltf_sweep, target_r x stop_buffer, NQ, $1,300 risk, one account; $/yr SEARCH / VALIDATE / HOLDOUT\n")
    res = {}
    grid = [(tr, 1.0) for tr in (1.0, 3, 4, 5, 7, 9)] if "--wide" in sys.argv else \
        [(tr, sb) for tr in (0.75, 1.0, 1.25, 1.5, 2.0) for sb in (0.5, 1.0, 2.0)]
    for tr, sb in grid:
        if True:
            cfg = dc.replace(LTFSweepConfig(), target_r=tr, stop_buffer_points=sb)
            t = M._filled(simulate(generate_orders(bars, cfg), bars, BacktestConfig(risk_per_trade_usd=900)))
            t = scaled(t.sort_values("exit_ts").reset_index(drop=True), 1300 / 900)
            res[(tr, sb)] = evaluate(t)
            ev = res[(tr, sb)]
            tag = " (original)" if (tr, sb) == (1.0, 1.0) else ""
            print(f"  {tr:>4}R buffer {sb:>3}{tag:<11} n={len(t):>5} | " + " | ".join(
                f"{f} " + " / ".join(f"${ev[f][w]:>7,.0f}" for w in WINS) for f in FIRMS), flush=True)
    base = res[(1.0, 1.0)]
    pick = max(res, key=lambda k: sum(res[k][f]["VALIDATE"] for f in FIRMS))
    adopt = pick != (1.0, 1.0) and all(res[pick][f]["HOLDOUT"] >= 1.15 * base[f]["HOLDOUT"]
                                       and res[pick][f]["SEARCH"] >= base[f]["SEARCH"] for f in FIRMS)
    print(f"\nVERDICT #866: VALIDATE pick {pick[0]}R / buffer {pick[1]} -> {'ADOPT (test passed; live switch is Jx' + chr(39) + 's call)' if adopt else 'keep the original 1R / 1.0'}")


if __name__ == "__main__":
    main()
