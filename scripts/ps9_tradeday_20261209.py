"""PROPSEARCH9 addendum C: TradeDay Quick Pay 50K for Z, W or the session streams (docs/PREREG_PROPSEARCH9_20261209.md).

    uv run python -m scripts.ps9_tradeday_20261209 | tee docs/jx_runs/ps9_tradeday_20261209.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import numpy as np

import scripts.firmfit_20261208 as FF
from backtest.recycle import XFARules
from scripts.radar_price import flip

P877, C892, M, PF = FF.P877, FF.C892, FF.M, FF.PF
WINS = FF.WINS
FEES_YR = 12 * 49.0                 # CrossTrade per user
N = 5                               # Funded Sim cap
BASE = XFARules(
    profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=50, combine_mll_locks=True, lock_level=0.0,
    combine_consistency=0.30, combine_min_days=5,
    funded_loss_limit=2000.0, mll_locks_at=2000.0, funded_scaling=False, payout_locks_mll=False,
    winning_day_min=0.0, winning_days_required=0, consistency_target=None, payout_needs_both=False,
    payout_buffer=4000.0, payout_min=250.0, payout_cap=1e9, profit_split=0.80, profit_since_payout_required=False,
    funded_gross_cap=10000.0, gross_cap_cashout_split=0.50,
    monthly=0.0, activation=0.0, api_monthly=0.0, free_reset_per_rebill=False,
    realtime_mll=True, realtime_eval=True, intraday_trail_funded=True,
)
PLANS = {
    "EOD": dc.replace(BASE, one_time_price=69.60, reset=69.60, intraday_trail_eval=False),
    "Intraday": dc.replace(BASE, one_time_price=49.60, reset=49.60, intraday_trail_eval=True),
}
LIST = {"EOD": dc.replace(PLANS["EOD"], one_time_price=174.0, reset=174.0),
        "Intraday": dc.replace(PLANS["Intraday"], one_time_price=124.0, reset=124.0)}
CELLS = [(s, r, p) for s in ("Z", "W", "Session") for r in (900, 1300) for p in PLANS]


def price(accts, w, n, rules):
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in accts[:n]:
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(t, rules, None, w)
        except (AttributeError, ValueError):
            continue
        s = x if s is None else s.add(x, fill_value=0.0)
    if s is None:
        return 0.0, 0.0
    s = s.ffill().fillna(0.0)
    _, yr, _ = M.pstats(s, w)
    days = np.asarray((s.index - s.index[0]).days, dtype=float)
    _, _, cash = M.pstats(s - FEES_YR / 365.25 * days, w)
    return P877.fx(yr) - FEES_YR, cash


def job(args):
    strat, risk, plan, late, w = args
    return args, price(FF.accounts(strat, risk, late), w, N, PLANS[plan])


def coin(strat, risk, plan):
    rules = PLANS[plan]
    x = M.window(FF.accounts(strat, risk, False)[0], "VALIDATE")
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, rules, None, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), rules, None, "VALIDATE").iloc[-1]) / 3
          for _ in range(200)]
    return real, float(np.median(fl)), float(np.mean(np.array(fl) > 0))


def main() -> int:
    specs = [("friend", s, (r, lt)) for s in ("Z", "W") for r in (900, 1300) for lt in (False, True)]
    specs += [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (kind, a, b), v in pool.map(FF.build, specs, chunksize=1):
            if kind == "own":
                FF._B[("Session", a)] = list(v.values())
            else:
                FF._B[(a, b[0], b[1])] = v
    jobs = [(s, r, p, lt, w) for s, r, p in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("TradeDay Quick Pay 50K (SALE60: EOD plan $69.60, Intraday plan $49.60, one-time), bots allowed; corrected\n"
          f"engine, worse of on-time and 1 min late; net $/yr after FX, CrossTrade (${FEES_YR:,.0f}/yr per user), repo "
          "default commission $1.24/micro;\nwithdraw above +$4,000 at 80%; account ends at $10,000 gross (rest cashed at "
          "50%); max cash over 2021-26 incl. fees. 5 accounts\n")
    print(f"{'strategy':<24}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    worst = {}
    for c in CELLS:
        s, r, p = c
        v = {w: min(R[(s, r, p, False, w)][0], R[(s, r, p, True, w)][0]) for w in WINS}
        cash = max(R[(s, r, p, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
        worst[c] = (v, cash)
        print(f"{s + ' $' + format(r, ',') + ' ' + p:<24}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
    best = max(CELLS, key=lambda c: worst[c][0]["VALIDATE"])
    v, cash = worst[best]
    ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
    print(f"Choice by 2021-23 (worse-of): {best[0]} ${best[1]:,} {best[2]}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 "
          f"${v['HOLDOUT']:,.0f}, cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'} (verdict)")
    real, med, pos = coin(*best)
    print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    a = [min(price(FF.accounts(best[0], best[1], lt), w, N, LIST[best[2]])[0] for lt in (False, True))
         for w in ("VALIDATE", "HOLDOUT")]
    print(f"  information, list price: 2021-23 ${a[0]:,.0f}, 2024-26 ${a[1]:,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
