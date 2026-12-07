"""FILLBAR-B step 1 (docs/PREREG_FILLBAR_B_20261207.md): list the ambiguous fill-bar trades of W and his original
(strict, corrected model, fill_bar_target="allow"): target exit inside the fill bar, bar opened on the far side of the
entry. Also writes the trade books for both fill-bar modes (data/cache/fillbar_b/*.parquet, gitignored) for step 3.

    uv run python -m scripts.fillbar_b_list_20261207
"""
import dataclasses as dc
import multiprocessing as mp
from pathlib import Path

import pandas as pd

import scripts.audit_w_20261207 as A
from backtest.engine import BacktestConfig, simulate
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

NAMES = {"orig": "His original at $1,300", "W": "W"}
OUT = Path("data/public/fillbar_b_minutes.csv")
CACHE = Path("data/cache/fillbar_b")


def book(args):
    key, mode = args
    kw, risk = A.CONFIGS[NAMES[key]]
    o = A.snap_orders(generate_orders(A._BARS, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True)))
    st = A.FILLS["strict"][0]
    t = A.M._filled(simulate(o, A._BARS, BacktestConfig(risk_per_trade_usd=risk, fill_bar_target=mode, **st)))
    return args, t.sort_values("entry_ts").reset_index(drop=True)


def main():
    from ict import data as D
    A._BARS = D.load("1m")
    bars = A._BARS.set_index("ts")
    jobs = [(k, m) for k in NAMES for m in ("allow", "certain_only")]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(book, jobs, chunksize=1))
    CACHE.mkdir(parents=True, exist_ok=True)
    rows = []
    for k in NAMES:
        a, c = R[(k, "allow")], R[(k, "certain_only")]
        assert len(a) == len(c) and (a.entry_ts.values == c.entry_ts.values).all(), "fills must match"
        a.to_parquet(CACHE / f"{k}_allow.parquet"); c.to_parquet(CACHE / f"{k}_certain.parquet")
        changed = (a.exit_ts != c.exit_ts) | (a.exit_reason != c.exit_reason) | ((a.net_pnl - c.net_pnl).abs() > 1e-6)
        for i in a.index[changed]:
            r = a.loc[i]
            b = bars.loc[r.entry_ts]
            rows.append(dict(model=k, i=int(i), minute=r.entry_ts, direction=int(r.direction), entry=float(r.entry_fill),
                             stop=float(r.stop_price) if "stop_price" in r else float("nan"),
                             target=float(r.exit_price), open=float(b.open), high=float(b.high), low=float(b.low),
                             close=float(b.close), net_allow=float(r.net_pnl), net_certain=float(c.loc[i].net_pnl)))
    df = pd.DataFrame(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    hours = df.minute.dt.floor("h")
    print(f"ambiguous trades: W {int((df.model == 'W').sum())}, original {int((df.model == 'orig').sum())}; "
          f"distinct hour files needed (incl. the hour before): {pd.concat([hours, hours - pd.Timedelta(hours=1)]).nunique()}")
    print(f"net impact allow - certain: W ${df[df.model == 'W'].eval('net_allow - net_certain').sum():,.0f}, "
          f"original ${df[df.model == 'orig'].eval('net_allow - net_certain').sum():,.0f}")


if __name__ == "__main__":
    main()
