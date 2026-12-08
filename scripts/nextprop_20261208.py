"""PROPSEARCH8 Stage 1: NextPropTrader 50K priced as if allowed, FIRMFIT matrix and bar (docs/PREREG_PROPSEARCH8_20261208.md
addendum A).

    uv run python -m scripts.nextprop_20261208 | tee docs/jx_runs/nextprop_20261208.txt
"""
from __future__ import annotations

import math
import multiprocessing as mp

import numpy as np

import scripts.firmfit_20261208 as FF
from backtest.recycle import XFARules
from scripts.radar_price import flip

P877, C892, M, PF = FF.P877, FF.C892, FF.M, FF.PF
WINS = FF.WINS
EUR = 1.20
FEES_YR = 12 * 95 * EUR + 12 * 49.0      # funded fee per trader + CrossTrade per user
COMM = 1.24
NPT = XFARules(
    profit_target=3000.0, loss_limit=2500.0, combine_max_contracts=50, combine_mll_locks=True,
    funded_loss_limit=2500.0, mll_locks_at=2500.0, lock_level=0.0, payout_locks_mll=True,
    winning_day_min=0.0, winning_days_required=0, consistency_target=0.20, consistency_lifetime=True,
    payout_share=1.0, payout_cap=1e9, payout_buffer=2500.0, payout_min=50.0, payout_every_days=7.0, profit_split=1.0,
    funded_ladder=((2500.0, 10), (5000.0, 20), (7500.0, 30), (10000.0, 40), (math.inf, 50)),
    one_time_price=169 * EUR, reset=169 * EUR, free_reset_per_rebill=False, combine_max_days=30, combine_min_days=5,
    realtime_mll=True, realtime_eval=True, intraday_trail_eval=True, intraday_trail_funded=True,
    monthly=0.0, activation=0.0, api_monthly=0.0,
)
CELLS = [(s, r) for s in ("Z", "W", "Session") for r in (900, 1300)]


def cost(t, comm=COMM):
    return t.assign(net_pnl=t["gross_pnl"] - comm * t["contracts"])


def price(accts, w, comm=COMM):
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in accts:
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(cost(t, comm), NPT, None, w)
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
    strat, risk, late, w, comm = args
    return args, price(FF.accounts(strat, risk, late), w, comm)


def coin(strat, risk):
    x = cost(M.window(FF.accounts(strat, risk, False)[0], "VALIDATE"))
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, NPT, None, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), NPT, None, "VALIDATE").iloc[-1]) / 3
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
    jobs = [(s, r, lt, w, COMM) for s, r in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("NextPropTrader 50K (priced as if bots and NinjaTrader-via-Rithmic are allowed), 5 accounts, corrected engine,\n"
          f"worse of on-time and 1 min late; net $/yr after fees, FX, EUR95/mo funded fee + CrossTrade (${FEES_YR:,.0f}/yr per user),"
          f"\ncommission ${COMM}/micro (assumed); max cash over 2021-26 incl. monthly fees\n")
    print(f"{'strategy':<15}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    worst = {}
    for s, r in CELLS:
        v = {w: min(R[(s, r, False, w, COMM)][0], R[(s, r, True, w, COMM)][0]) for w in WINS}
        cash = max(R[(s, r, lt, w, COMM)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
        worst[(s, r)] = (v, cash)
        print(f"{s + ' $' + format(r, ','):<15}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
    best = max(CELLS, key=lambda c: worst[c][0]["VALIDATE"])
    v, cash = worst[best]
    ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
    real, med, pos = coin(*best)
    print(f"\nChoice by 2021-23 (worse-of): {best[0]} ${best[1]:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 ${v['HOLDOUT']:,.0f}, "
          f"cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'}")
    print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    alt = [min(price(FF.accounts(best[0], best[1], lt), w, 1.50)[0] for lt in (False, True)) for w in ("VALIDATE", "HOLDOUT")]
    print(f"  information, commission $1.50/micro: 2021-23 ${alt[0]:,.0f}, 2024-26 ${alt[1]:,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
