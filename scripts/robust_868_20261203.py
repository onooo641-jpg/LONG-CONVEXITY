"""#868 addendum J: robustness of the passing combination W vs the benchmark B (docs/PREREG_868_FRIEND_COMBO_SEARCH_20261202.md).

    uv run python -m scripts.robust_868_20261203 | tee docs/jx_runs/robust_868_20261203.txt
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

B = {"target_r": 0.75}
W = dict(lookback_candles=6, min_penetration=2.0, confirm_within_bars=45, min_fvg_size=0.5, entry_at="mid",
         stop_buffer_points=0.5, target_r=0.5, max_risk_points=60.0)
INFO = {
    "#2": dict(lookback_candles=3, min_penetration=0.5, confirm_within_bars=30, min_fvg_size=0.5, entry_at="mid",
               stop_buffer_points=0.5, target_r=0.5, max_risk_points=60.0),
    "#3": dict(lookback_candles=6, min_penetration=1.0, confirm_within_bars=60, min_fvg_size=0.5, entry_at="mid",
               stop_buffer_points=0.5, target_r=0.5, max_risk_points=60.0),
}
STRESS = {
    "base": {},
    "R1 exit through": {"exit_fill_mode": "through"},
    "R2 entry through": {"entry_fill_mode": "through"},
    "R3 both through": {"exit_fill_mode": "through", "entry_fill_mode": "through"},
    "R4 entry 1 min late": {"_late": 1},
}


def trades(bars, kw, stress):
    o = generate_orders(bars, dc.replace(LTFSweepConfig(), **kw))
    st = dict(stress)
    if st.pop("_late", 0):
        o = o.copy()
        o["valid_from"] = o["valid_from"] + pd.Timedelta(minutes=1)
    t = M._filled(simulate(o, bars, BacktestConfig(risk_per_trade_usd=900, **st)))
    return scaled(t.sort_values("exit_ts").reset_index(drop=True), 1300 / 900)


def line(ev):
    return " | ".join(f"{f} " + " / ".join(f"${ev[f][w]:>7,.0f}" for w in WINS) for f in FIRMS)


_BARS = None


def _job(a):
    name, key = a
    kw = {"B": B, "W": W}.get(key) or INFO[key]
    t = trades(_BARS, kw, STRESS[name])
    return (name, key), (len(t), (t.net_pnl > 0).mean(), evaluate(t))


def main():
    import multiprocessing as mp
    global _BARS
    _BARS = bars = D.load("1m")
    print("#868 addendum J robustness; $/yr per account SEARCH / VALIDATE / HOLDOUT, $1,300 risk\n")
    jobs = [(n, k) for n in STRESS for k in ["B", "W"] + list(INFO)]
    with mp.get_context("fork").Pool(4) as pool:      # speed only: same function per job, printed in fixed order
        R = dict(pool.map(_job, jobs, chunksize=1))
    kills = []
    for name, st in STRESS.items():
        (nb, wb, eb), (nw, ww, ew) = R[(name, "B")], R[(name, "W")]
        ok = all(ew[f][w] >= eb[f][w] for f in FIRMS for w in ("VALIDATE", "HOLDOUT"))
        print(f"  {name:<20} B  n={nb:>5} win {wb:.1%} | {line(eb)}")
        print(f"  {'':<20} W  n={nw:>5} win {ww:.1%} | {line(ew)}"
              + ("" if name == "base" else f"  -> {'ok' if ok else 'KILL'}"), flush=True)
        if name != "base" and not ok:
            kills.append(name)
        for k in INFO:
            ni, _, ei = R[(name, k)]
            print(f"  {'':<20} {k} [info] n={ni:>5} | {line(ei)}", flush=True)
    print("\n  R5 coin flip (full 2016-26, 200 runs, seed 1):")
    tw = trades(bars, W, {})
    for f, (rules, dll) in FIRMS.items():
        real, dip, fmed, fpos = M.single(tw, rules, dll)
        ok = real > fmed
        print(f"    W {f}: real ${real:,.0f} vs coin flip median ${fmed:,.0f} ({fpos:.0%} positive), dip ${dip:,.0f} -> {'ok' if ok else 'KILL'}",
              flush=True)
        if not ok:
            kills.append(f"R5 {f}")
    print(f"\nVERDICT #868 robustness: {'W SURVIVES all checks' if not kills else 'W KILLED by ' + ', '.join(kills)}")


if __name__ == "__main__":
    main()
