"""#874 (docs/PREREG_874_IQ_FRIEND_20261207.md): W ($1,300) and his original ($900) at IQ Capital Flex 50K, both
fill-bar rules, DLL soft (per-trade cap) and hard (first hit ends the account), next to Lucid and Topstep.

    uv run python -m scripts.iq_friend_874_20261207 | tee docs/jx_runs/iq_friend_874_20261207.txt
"""
import dataclasses as dc
import multiprocessing as mp

import scripts.audit_w_20261207 as A
from backtest.engine import BacktestConfig, simulate
from backtest.recycle import XFARules
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

NAMES = ("His original ($900)", "W")
MODES = ("allow", "certain_only")
IQ_BASE = dict(profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=50, funded_loss_limit=2000.0,
               mll_locks_at=2000.0, winning_day_min=250.0, winning_days_required=5, payout_share=0.50, payout_cap=1000.0,
               payout_locks_mll=True, profit_since_payout_required=True, profit_split=0.90, one_time_price=139.0,
               reset=139.0, monthly=0.0, free_reset_per_rebill=False, ladder=((float("inf"), 50),),
               realtime_mll=False, realtime_eval=False, activity_min_days=1, activity_min_days_funded=1,
               activity_day_min=-1e9, activity_window_days=8, api_monthly=49.0)
IQ = {"IQ soft DLL": (A.M.R(XFARules(), **IQ_BASE), 1300.0),
      "IQ hard DLL": (A.M.R(XFARules(), **IQ_BASE, daily_loss_limit=1300.0), None)}
IQ_EXTRA_COMM = 2 * 0.75 - 1.24      # $/contract round turn above the engine's MNQ rate


def job(args):
    name, mode = args
    kw, risk = A.CONFIGS[name]
    o = A.snap_orders(generate_orders(A._BARS, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True)))
    st = A.FILLS["strict"][0]
    t = A.M._filled(simulate(o, A._BARS, BacktestConfig(risk_per_trade_usd=risk, fill_bar_target=mode, **st)))
    t = t.sort_values("exit_ts").reset_index(drop=True)
    tiq = t.assign(net_pnl=t.net_pnl - IQ_EXTRA_COMM * t.contracts)
    return args, (len(t), A.evaluate(t, A.FIRMS_COST, True), A.evaluate(tiq, IQ, True))


def main():
    from ict import data as D
    A._BARS = D.load("1m")
    jobs = [(n, m) for n in NAMES for m in MODES]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    cols = list(A.FIRMS_COST) + list(IQ)
    print("#874: $/yr per account, strict fills, corrected model; cells are 2016-26 / HOLDOUT 2024-26\n")
    print(f"{'strategy':<22}{'fill bar':<14}" + "".join(f"{c:>22}" for c in cols))
    for (n, m), (k, base, iq) in R.items():
        ev = {**base, **iq}
        print(f"{n:<22}{m:<14}" + "".join(f"{ev[c]['2016-26']:>10,.0f} / {ev[c]['HOLDOUT']:>7,.0f}  " for c in cols)
              + f"  n={k}")
    print()
    for n in NAMES:
        base, iq = R[(n, "certain_only")][1:]
        cells = [(iq[c][p], base["Lucid"][p]) for c in IQ for p in ("2016-26", "HOLDOUT")]
        ok = all(v >= 3000 and v > lu for v, lu in cells)
        print(f"Decision {n} (certain_only): {'PASS' if ok else 'FAIL'}: IQ >= $3,000 and above Lucid in every cell")


if __name__ == "__main__":
    main()
