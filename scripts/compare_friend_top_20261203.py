"""Descriptive table (no pass/fail): the friend's original settings vs the configs that survived #868/#872/#873.

Same machinery as the searches (better_865.evaluate: Lucid ladder + DLL on open loss + 40% consistency; Topstep 50K
Consistency), one account. Three fill models: touch (the repo's default), strict (one tick through), strict + entry
1 minute late. $/yr per account; 2016-26 is the time-weighted mean of SEARCH (5 y), VALIDATE (3 y), HOLDOUT (2.83 y).

    uv run python -m scripts.compare_friend_top_20261203 | tee docs/jx_runs/compare_friend_top_20261203.txt
"""
import dataclasses as dc
import sys

sys.argv += ["--lucid-cons", "0.40", "--mae-dll"]
import pandas as pd  # noqa: E402

import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from bridge.signals import FRIEND_VARIANTS  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.better_865_20261202 import FIRMS, evaluate  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402
from strategies.ltf_sweep import LTFSweepConfig, generate_orders  # noqa: E402

CONFIGS = {   # name -> (settings, risk $)
    "His original (1:1 target, $900)": ({}, 900),
    "His original at $1,300": ({}, 1300),
    "His at 0.75R, $1,300 (#866)": ({"target_r": 0.75}, 1300),
    "W (#868 pass)": (FRIEND_VARIANTS["ltf_sweep#868W"], 1300),
    "#868a (runner-up)": (FRIEND_VARIANTS["ltf_sweep#868a"], 1300),
    "#868c (runner-up)": (FRIEND_VARIANTS["ltf_sweep#868c"], 1300),
    "#872i (info, forward log)": (FRIEND_VARIANTS["ltf_sweep#872i"], 1300),
}
FILLS = {"touch": ({}, 0), "strict": ({"entry_fill_mode": "through", "exit_fill_mode": "through"}, 0),
         "strict+1min late": ({"entry_fill_mode": "through", "exit_fill_mode": "through"}, 1)}
YEARS = {"SEARCH": 5.0, "VALIDATE": 3.0, "HOLDOUT": 2026.83 - 2024.0}
_BARS = None


def _job(a):
    name, fill = a
    kw, risk = CONFIGS[name]
    st, late = FILLS[fill]
    o = generate_orders(_BARS, dc.replace(LTFSweepConfig(), **kw))
    if late and len(o):
        o = o.copy()
        o["valid_from"] = o["valid_from"] + pd.Timedelta(minutes=late)
    t = M._filled(simulate(o, _BARS, BacktestConfig(risk_per_trade_usd=900, **st)))
    t = scaled(t.sort_values("exit_ts").reset_index(drop=True), risk / 900)
    ev = evaluate(t)
    for f in ev:
        ev[f]["2016-26"] = sum(ev[f][w] * y for w, y in YEARS.items()) / sum(YEARS.values())
    return a, (len(t), ev)


def main():
    import multiprocessing as mp
    global _BARS
    _BARS = D.load("1m")
    jobs = [(n, f) for f in FILLS for n in CONFIGS]
    with mp.get_context("fork").Pool(4) as pool:    # speed only; printed in fixed order
        R = dict(pool.map(_job, jobs, chunksize=1))
    print("Friend's strategy: original vs surviving configs; $/yr per account, one account (backtest)")
    print("ratio = 2016-26 $/yr / his original ($900, 1:1) under the same fills\n")
    for fill in FILLS:
        print(f"== fills: {fill}")
        base = R[(next(iter(CONFIGS)), fill)][1]
        for name in CONFIGS:
            n, ev = R[(name, fill)]
            cells = []
            for f in FIRMS:
                e = ev[f]
                ratio = e["2016-26"] / base[f]["2016-26"] if base[f]["2016-26"] > 0 else float("nan")
                cells.append(f"{f} {e['SEARCH']:>7,.0f} / {e['VALIDATE']:>7,.0f} / {e['HOLDOUT']:>7,.0f} | 2016-26 "
                             f"{e['2016-26']:>7,.0f} (x{ratio:.2f})")
            print(f"  {name:<34} n={n:>5} | " + " || ".join(cells))
        print()


if __name__ == "__main__":
    main()
