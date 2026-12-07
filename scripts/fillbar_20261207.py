"""FILLBAR (docs/PREREG_FILLBAR_20261207.md): W and his original at $1,300 with the fill bar's target allowed vs only
when the fill is certain. Corrected AUDITW model (C1-C5).

    uv run python -m scripts.fillbar_20261207 | tee docs/jx_runs/fillbar_20261207.txt
"""
import dataclasses as dc
import multiprocessing as mp

import pandas as pd

import scripts.audit_w_20261207 as A
from backtest.engine import BacktestConfig, simulate
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

NAMES = ("His original at $1,300", "W")
FILLS = ("strict", "touch")
MODES = ("allow", "certain_only")


def job(args):
    name, fill, mode = args
    kw, risk = A.CONFIGS[name]
    o = A.snap_orders(generate_orders(A._BARS, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True)))
    st = A.FILLS[fill][0]
    t = A.M._filled(simulate(o, A._BARS, BacktestConfig(risk_per_trade_usd=risk, fill_bar_target=mode, **st)))
    t = t.sort_values("exit_ts").reset_index(drop=True)
    same = (t.exit_ts == t.entry_ts)
    stats = dict(n=len(t), net=t.net_pnl.sum(), win=(t.net_pnl > 0).mean(), same=same.mean(), same_net=t.net_pnl[same].sum())
    return args, (stats, A.evaluate(t, A.FIRMS_COST, True))


def main():
    from ict import data as D
    A._BARS = D.load("1m")
    jobs = [(n, f, m) for f in FILLS for n in NAMES for m in MODES]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("FILLBAR: fill-bar target 'allow' (old) vs 'certain_only'; corrected model C1-C5, $/yr per account\n")
    for f in FILLS:
        print(f"== fills: {f}")
        for n in NAMES:
            for m in MODES:
                s, ev = R[(n, f, m)]
                print(f"  {n:<24} {m:<13} n={s['n']:>5} raw net ${s['net']:>9,.0f} win {s['win']:.0%} same-bar exits "
                      f"{s['same']:.0%} (net ${s['same_net']:>9,.0f}) | " + " || ".join(
                          f"{k} {ev[k]['2016-26']:>7,.0f} / {ev[k]['HOLDOUT']:>7,.0f}" for k in A.FIRMS_COST))
        print()
    w = R[("W", "strict", "certain_only")][1]
    o = R[("His original at $1,300", "strict", "certain_only")][1]
    cells = [w[k][p] for k in A.FIRMS_COST for p in ("2016-26", "HOLDOUT")]
    if min(cells) < 3000:
        verdict = "WITHDRAWN: W below $3,000/yr on a firm/period under certain_only (fill-bar artefact)"
    elif all(w[k][p] > 0 and w[k][p] >= 1.2 * o[k][p] for k in A.FIRMS_COST for p in ("2016-26", "HOLDOUT")):
        verdict = "W STAYS (>= 1.20 x his original, positive, under certain_only)"
    else:
        verdict = "WEAKENED: W kept only as a candidate pending the forward log"
    print(f"Decision (strict, certain_only): {verdict}")


if __name__ == "__main__":
    main()
