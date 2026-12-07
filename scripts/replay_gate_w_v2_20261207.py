"""AUDITW output 2: replay gate v2 (docs/PREREG_AUDITW_20261207.md). Live engine vs whole-day backtest, matched on
valid_from, side, entry, stop and target; last 60 Databento sessions; before (legacy stop leg) and after the C1 fix.

    uv run python -m scripts.replay_gate_w_v2_20261207 | tee docs/jx_runs/replay_gate_w_v2_20261207.txt
"""
import dataclasses as dc
import logging

import pandas as pd

import bridge.signals as signals
import scripts.forward_822 as F
from ict import data as D

MODELS = ["ltf_sweep", "ltf_sweep#868W"]
NY = "America/New_York"
_ORIG = signals.generate_orders


def use_leg(closed_only: bool):
    signals.generate_orders = lambda bars, cfg: _ORIG(bars, dc.replace(cfg, stop_leg_closed_only=closed_only))


def compare(name, bars, day):
    placed = F.run_model(name, bars, day)
    whole = F.whole_day(name, bars, day)
    want = {}
    for _, r in (whole.iterrows() if len(whole) else []):
        key = f"{pd.Timestamp(r['valid_from']).isoformat()}|{'buy' if r['direction'] > 0 else 'sell'}"
        want[key] = (float(r["entry_price"]), float(r["stop_price"]), float(r["target_price"]))
    n_match = n_price_diff = n_missing = 0
    stop_diffs = []
    for p in placed:
        w = want.get(p["key"])
        if w is None:
            n_missing += 1
            continue
        got = (float(p["entry"]), float(p["stop"]), float(p["target"]))
        if all(abs(a - b) < 1e-6 for a, b in zip(got, w)):
            n_match += 1
        else:
            n_price_diff += 1
            stop_diffs.append(abs(got[1] - w[1]))
    return len(placed), n_match, n_price_diff, n_missing, stop_diffs


def main():
    logging.disable(logging.WARNING)
    bars = D.load("1m")
    t = D.add_time_columns(bars)
    days = sorted(t.loc[t["minutes_from_midnight"].between(9 * 60 + 30, 15 * 60), "trading_date"].astype(str).unique())[-61:-1]
    print(f"Replay gate v2: live engine vs whole-day backtest, {len(days)} sessions {days[0]}..{days[-1]} (Databento)")
    print("A session passes when every placed order matches a whole-day order on valid_from, side, entry, stop, target.\n")
    for closed_only, label in ((False, "legacy stop leg (pre-audit)"), (True, "C1 fix (closed bars only)")):
        use_leg(closed_only)
        for name in MODELS:
            ok_days = placed = price = miss = 0
            diffs = []
            for day in days:
                lo = pd.Timestamp(day, tz=NY) - pd.Timedelta(days=4)
                hi = pd.Timestamp(day, tz=NY) + pd.Timedelta(days=1)
                b = bars[(bars["ts"] >= lo.tz_convert("UTC")) & (bars["ts"] < hi.tz_convert("UTC"))].reset_index(drop=True)
                n, m, pdiff, mi, sd = compare(name, b, day)
                placed += n
                price += pdiff
                miss += mi
                diffs += sd
                ok_days += (pdiff == 0 and mi == 0)
            md = f"; mean stop gap {sum(diffs) / len(diffs):.2f} pts" if diffs else ""
            print(f"  {label:<30} {name:<16} sessions matching {ok_days}/{len(days)}; orders placed {placed}, "
                  f"price mismatch {price}, not in backtest {miss}{md}")
    use_leg(True)


if __name__ == "__main__":
    main()
