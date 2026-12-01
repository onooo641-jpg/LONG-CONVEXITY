"""#822 addendum A: executable replay of the selected own strategies (docs/PREREG_822_OWN_STRATEGY_PORTFOLIO_20261201.md).

For random days, step every 5 minutes through the day, run the strategy on the 5-minute bars closed by then, and keep the
first version of each order that is knowable (valid_from <= now). Compare with the same generator given the whole day.

    uv run python -m scripts.replay_822_20261201 | tee docs/jx_runs/replay_822_20261201.txt
"""
from __future__ import annotations

import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from ict import data as D
from strategies import registry

NY = "America/New_York"
SEL = ["silver_bullet", "turtle_soup", "ob_retest", "breaker_retest", "ote_retracement", "sfp_reversal"]
N_DAYS, SEED, LOOKBACK_D = 80, 1, 5
_DF = None


def _df():
    global _DF
    if _DF is None:
        _DF = D.load("5m")
    return _DF


def key(o):
    return (pd.Timestamp(o.valid_from).isoformat(), int(o.direction), round(float(o.entry_price), 6),
            round(float(o.stop_price), 6), round(float(o.target_price), 6))


def day_orders(o, day):
    if o.empty:
        return o
    return o[pd.to_datetime(o["trading_date"]).dt.date == pd.Timestamp(day).date()]


def replay(args):
    name, day = args
    df = _df()
    start = pd.Timestamp(day, tz=NY) - pd.Timedelta(days=LOOKBACK_D)
    end = pd.Timestamp(day, tz=NY) + pd.Timedelta(hours=18)            # 18:00 ET on the day
    win = df[(df.ts >= start.tz_convert("UTC")) & (df.ts < end.tz_convert("UTC"))].reset_index(drop=True)
    if win.empty:
        return name, day, "no data", 0, 0
    full = {key(o) for o in day_orders(registry.generate(name, win), day).itertuples()}
    seen = {}
    step = pd.Timedelta(minutes=5)
    t = pd.Timestamp(f"{day} 06:55", tz=NY).tz_convert("UTC")
    stop = pd.Timestamp(f"{day} 16:00", tz=NY).tz_convert("UTC")
    while t <= stop:
        part = win[win.ts + step <= t]                                   # 5-minute bars closed by t
        o = day_orders(registry.generate(name, part), day) if len(part) else pd.DataFrame()
        for r in (o.itertuples() if len(o) else []):
            if pd.Timestamp(r.valid_from) <= t:
                k = key(r)
                sig = (k[0], k[1])
                seen.setdefault(sig, k)                                  # first version sent
        t += step
    live = set(seen.values())
    return name, day, ("identical" if live == full else "differs"), len(full), len(live)


def days_for(seed_off):
    df = _df()
    dates = pd.Series(pd.to_datetime(df["trading_date"]).dt.date.unique())
    dates = dates[(dates >= pd.Timestamp("2016-01-15").date()) & (dates <= pd.Timestamp("2026-10-28").date())]
    rng = np.random.default_rng(SEED + seed_off)
    return [str(d) for d in rng.choice(dates.to_numpy(), N_DAYS, replace=False)]


def main() -> int:
    jobs = [(n, d) for i, n in enumerate(SEL) for d in days_for(i)]
    with ProcessPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(replay, jobs, chunksize=4))
    print("#822 executable replay: first-seen orders (5-minute steps, closed bars only) vs whole-day generator\n")
    ok_all = True
    for n in SEL:
        r = [x for x in res if x[0] == n and x[2] != "no data"]
        same = sum(x[2] == "identical" for x in r)
        share = same / max(len(r), 1)
        orders = sum(x[3] for x in r)
        ok = share >= 0.98
        ok_all &= ok
        bad = [f"{x[1]} (full {x[3]}, live {x[4]})" for x in r if x[2] != "identical"][:6]
        print(f"   {n:<16} days {len(r)}, orders {orders}, identical {same} ({share:.0%}) -> {'ok' if ok else 'FAILS GATE'}"
              + (f"; differs: {', '.join(bad)}" if bad else ""))
    print(f"\nVERDICT replay gate: {'PASS' if ok_all else 'FAIL for the strategies marked'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
