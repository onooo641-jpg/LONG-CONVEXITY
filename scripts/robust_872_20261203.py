"""#872 addendum A: robustness of W2 vs W (docs/PREREG_872_FRIEND_COMBO_SEARCH2_20261203.md). B here is W from #868.

    uv run python -m scripts.robust_872_20261203 | tee docs/jx_runs/robust_872_20261203.txt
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

STRICT = {"exit_fill_mode": "through", "entry_fill_mode": "through"}
B = dict(lookback_candles=6, min_penetration=2.0, confirm_within_bars=45, min_fvg_size=0.5, entry_at="mid",
         stop_buffer_points=0.5, target_r=0.5, max_risk_points=60.0)                      # W from #868
W = dict(lookback_candles=3, min_penetration=1.0, confirm_within_bars=75, min_fvg_size=0.75, entry_at="mid",
         stop_buffer_points=0.25, target_r=0.5, max_risk_points=30.0, min_risk_points=5.0, session_end=840,
         require_choch=True)                                                                # W2 from #872
INFO = {
    "#1": dict(lookback_candles=5, min_penetration=0.5, confirm_within_bars=40, min_fvg_size=0.75, entry_at="mid",
               stop_buffer_points=0.0, target_r=0.45, max_risk_points=30.0, min_risk_points=5.0, session_end=840,
               require_choch=False),
    "#3": dict(lookback_candles=3, min_penetration=0.5, confirm_within_bars=40, min_fvg_size=0.5, entry_at="mid",
               stop_buffer_points=0.0, target_r=0.5, max_risk_points=30.0, min_risk_points=3.0, session_end=840,
               require_choch=True),
}
STRESS = {
    "base (strict)": dict(STRICT),
    "R1 1 min late (strict)": {**STRICT, "_late": 1},
    "R2 touch fills": {},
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
    print("#872 addendum A robustness (W = #868 pass, W2 = #872 pass); $/yr per account SEARCH / VALIDATE / HOLDOUT, $1,300 risk\n")
    jobs = [(n, k) for n in STRESS for k in ["B", "W"] + list(INFO)]
    with mp.get_context("fork").Pool(4) as pool:      # speed only: same function per job, printed in fixed order
        R = dict(pool.map(_job, jobs, chunksize=1))
    kills = []
    for name, st in STRESS.items():
        (nb, wb, eb), (nw, ww, ew) = R[(name, "B")], R[(name, "W")]
        ok = all(ew[f][w] >= eb[f][w] for f in FIRMS for w in ("VALIDATE", "HOLDOUT"))
        print(f"  {name:<20} W  n={nb:>5} win {wb:.1%} | {line(eb)}")
        print(f"  {'':<20} W2 n={nw:>5} win {ww:.1%} | {line(ew)}"
              + ("" if name.startswith("base") else f"  -> {'ok' if ok else 'KILL'}"), flush=True)
        if not name.startswith("base") and not ok:
            kills.append(name)
        for k in INFO:
            ni, _, ei = R[(name, k)]
            print(f"  {'':<20} {k} [info] n={ni:>5} | {line(ei)}", flush=True)
    print("\n  R3 coin flip (full 2016-26, 200 runs, seed 1, strict fills):")
    tw = trades(bars, W, STRICT)
    for f, (rules, dll) in FIRMS.items():
        real, dip, fmed, fpos = M.single(tw, rules, dll)
        ok = real > fmed
        print(f"    W2 {f}: real ${real:,.0f} vs coin flip median ${fmed:,.0f} ({fpos:.0%} positive), dip ${dip:,.0f} -> {'ok' if ok else 'KILL'}",
              flush=True)
        if not ok:
            kills.append(f"R3 {f}")
    print(f"\nVERDICT #872 robustness: {'W2 SURVIVES all checks' if not kills else 'W2 KILLED by ' + ', '.join(kills)}")


if __name__ == "__main__":
    main()
