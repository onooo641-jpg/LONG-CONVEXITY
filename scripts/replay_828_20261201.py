"""#828 executable replay gate: step minute by minute through each session, run the strategy on the 1-minute bars closed so
far, keep the first version of each knowable order, compare with the whole-day generator. 60 random days per configuration.

    uv run python -m scripts.replay_828_20261201 SESSION:L:K [SESSION:L:K ...] | tee docs/jx_runs/replay_828_20261201.txt
"""
from __future__ import annotations

import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from ict import data as D
from strategies.session_orb import ALL_SESSIONS as SESSIONS, SessionORBConfig, generate_orders

N_DAYS, SEED = 60, 1
_DF = None


MARKET = "ES" if "--es" in sys.argv else "NQ"


def _df():
    global _DF
    if _DF is None:
        _DF = D.add_time_columns(D.load_raw("ES_v_0_1m_*.parquet")) if MARKET == "ES" else D.load("1m")
    return _DF


def key(r):
    return (pd.Timestamp(r.valid_from).isoformat(), int(r.direction), round(float(r.entry_price), 6),
            round(float(r.stop_price), 6), round(float(r.target_price), 6))


def replay(args):
    cfg, day = args
    df = _df()
    d = pd.Timestamp(day).date()
    win = df[(df.ts >= pd.Timestamp(day, tz="UTC") - pd.Timedelta(days=2)) & (df.ts < pd.Timestamp(day, tz="UTC") + pd.Timedelta(days=1))]
    win = win[win["trading_date"] == d].reset_index(drop=True)
    if win.empty:
        return cfg, day, "no data"
    full = {key(r) for r in generate_orders(win, cfg).itertuples()}
    open_m, deadline_m, _ = SESSIONS[cfg.session]
    from strategies.base import minute_cutoff
    t0, t1 = minute_cutoff(win, open_m), minute_cutoff(win, deadline_m)
    seen = {}
    for t in pd.date_range(t0, t1, freq="1min"):
        part = win[win.ts + pd.Timedelta(minutes=1) <= t]
        if part.empty:
            continue
        for r in generate_orders(part, cfg).itertuples():
            if pd.Timestamp(r.valid_from) <= t:
                seen.setdefault((key(r)[0], key(r)[1]), key(r))
    return cfg, day, "identical" if set(seen.values()) == full else "differs"


def main() -> int:
    cfgs = []
    for a in [x for x in sys.argv[1:] if not x.startswith("--")]:
        s, L, k = a.split(":")
        rng_kw = {"min_range": 8.0, "max_range": 60.0} if MARKET == "ES" else {}
        cfgs.append(SessionORBConfig(session=s, range_minutes=int(L), target_r=float(k), **rng_kw))
    dates = pd.Series(sorted(_df()["trading_date"].unique()))
    dates = dates[(dates >= pd.Timestamp("2016-01-15").date()) & (dates <= pd.Timestamp("2026-10-28").date())].to_numpy()
    jobs = []
    for i, c in enumerate(cfgs):
        rng = np.random.default_rng(SEED + i)
        jobs += [(c, str(d)) for d in rng.choice(dates, N_DAYS, replace=False)]
    with ProcessPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(replay, jobs, chunksize=4))
    print(f"#828/#829 executable replay, {MARKET} (1-minute steps, closed bars only) vs whole-day generator\n")
    ok_all = True
    for c in cfgs:
        r = [x for x in res if x[0] == c and x[2] != "no data"]
        same = sum(x[2] == "identical" for x in r)
        share = same / max(len(r), 1)
        ok_all &= share >= 0.98
        print(f"   {c.session:<6} {c.range_minutes}m {c.target_r}R: days {len(r)}, identical {same} ({share:.0%}) -> {'ok' if share >= 0.98 else 'FAILS GATE'}"
              + (f"; differs: {[x[1] for x in r if x[2] != 'identical'][:5]}" if same < len(r) else ""))
    print(f"\nVERDICT replay gate (#828/#829): {'PASS' if ok_all else 'FAIL'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
