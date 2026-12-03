"""#870 lesson-built variants (docs/PREREG_870_LESSON_BUILT_VARIANTS_20261203.md).

    uv run python -m scripts.lesson_870_20261203 | tee docs/jx_runs/lesson_870_20261203.txt
"""
import dataclasses as dc
import sys

sys.argv += ["--lucid-cons", "0.40", "--mae-dll"]
import pandas as pd  # noqa: E402

import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.better_865_20261202 import FIRMS, WINS, evaluate  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402
from strategies.ltf_sweep import LTFSweepConfig, generate_orders  # noqa: E402
from strategies.session_orb import SessionORBConfig, generate_orders as orb_orders  # noqa: E402


def sim(bars, orders):
    return M._filled(simulate(orders, bars, BacktestConfig(risk_per_trade_usd=900)))


def line(ev):
    return " | ".join(f"{f} " + " / ".join(f"${ev[f][w]:>7,.0f}" for w in WINS) for f in FIRMS)


def main():
    bars = D.load("1m")
    k = 1300 / 900
    friend = sim(bars, generate_orders(bars, dc.replace(LTFSweepConfig(), target_r=0.75)))
    orb = sim(bars, orb_orders(bars, SessionORBConfig(session="NY", range_minutes=15, target_r=1.25)))
    bench = evaluate(scaled(friend, k))
    print("#870 lesson-built variants, $1,300 risk, one account; $/yr SEARCH / VALIDATE / HOLDOUT\n")
    print(f"  benchmark (friend 0.75R)       n={len(friend):>5} | {line(bench)}", flush=True)

    # A: first fill of the day wins
    both = pd.concat([friend.assign(src="friend"), orb.assign(src="orb")])
    both["day"] = both["entry_ts"].dt.tz_convert("America/New_York").dt.date
    a = both.sort_values("entry_ts").groupby("day", as_index=False).head(1).sort_values("exit_ts").reset_index(drop=True)
    eva = evaluate(scaled(a.drop(columns=["src", "day"]), k))
    share = (a["src"] == "orb").mean()
    print(f"  A friend + ORB NY, first fill  n={len(a):>5} | {line(eva)}   (ORB share {share:.0%})", flush=True)
    passA = all(eva[f]["HOLDOUT"] >= 1.10 * bench[f]["HOLDOUT"] and eva[f]["SEARCH"] >= bench[f]["SEARCH"]
                and eva[f]["VALIDATE"] >= bench[f]["VALIDATE"] for f in FIRMS)

    # B: London session sweep, separate stream
    lon_cfg = dc.replace(LTFSweepConfig(), target_r=0.75, session_start=180, session_end=420, entry_deadline=450,
                         exit_minute=565, min_session_bars=0)
    lon = sim(bars, generate_orders(bars, lon_cfg))
    evb = evaluate(scaled(lon, k))
    print(f"  B London sweep (03:00-07:00)   n={len(lon):>5} | {line(evb)}", flush=True)
    passB = all(all(evb[f][w] > 0 for w in WINS) and evb[f]["HOLDOUT"] >= 3000 for f in FIRMS)
    print(f"\nVERDICT #870: A {'PASS (beats the benchmark)' if passA else 'fail'}; B {'PASS (usable extra stream)' if passB else 'fail'}")


if __name__ == "__main__":
    main()
