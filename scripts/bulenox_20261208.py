"""PROPSEARCH8 addendum C: Bulenox 50K with Jx's five session streams (docs/PREREG_PROPSEARCH8_20261208.md).

    uv run python -m scripts.bulenox_20261208 | tee docs/jx_runs/bulenox_20261208.txt
"""
from __future__ import annotations

import dataclasses as dc
import math
import multiprocessing as mp

import numpy as np

import scripts.firmfit_20261208 as FF
from backtest.recycle import XFARules
from scripts.radar_price import flip, scaled

P877, C892, M, PF = FF.P877, FF.C892, FF.M, FF.PF
WINS = FF.WINS
COMM = 1.88
FEES_YR = 12 * 100.0 + 12 * 49.0      # third-party-API charge (conservative) + CrossTrade, per user

_MOM1 = XFARules(
    profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=70, combine_mll_locks=False,
    combine_max_days=30, one_time_price=143.0, reset=143.0, free_reset_per_rebill=False,
    funded_loss_limit=2000.0, mll_locks_at=2100.0, lock_level=100.0, funded_scaling=False,
    winning_day_min=150.0, winning_days_required=5, consistency_target=0.35, consistency_days=1, payout_needs_both=True,
    payout_buffer=2000.0, payout_cap=1500.0, payout_min=1000.0, payout_goal=(3000.0, 2000.0), profit_split=0.90,
    max_payouts_per_xfa=3, realtime_mll=True, realtime_eval=True, intraday_trail_eval=True, intraday_trail_funded=True,
    monthly=0.0, activation=0.0, api_monthly=0.0,
)
_QUAL1 = dc.replace(
    _MOM1, loss_limit=2500.0, one_time_price=175.0, reset=78.0, funded_loss_limit=2500.0, mll_locks_at=2600.0,
    activation=148.0, winning_days_required=0, winning_day_min=0.0, consistency_target=0.40, consistency_days=10,
    payout_needs_both=False, payout_buffer=2600.0, payout_goal=None, payout_every_days=7.0,
)
PRODUCTS = {   # name -> (rules, per-trade DLL cap)
    "Momentum Opt 1": (_MOM1, None),
    "Momentum Opt 2": (dc.replace(_MOM1, combine_max_contracts=40, intraday_trail_eval=False, intraday_trail_funded=False),
                       1200.0),
    "Qualification Opt 1": (_QUAL1, None),
    "Qualification Opt 2": (dc.replace(_QUAL1, intraday_trail_eval=False, intraday_trail_funded=False,
                                       ladder=((1500.0, 20), (4000.0, 40), (math.inf, 70))), 1100.0),
}
CELLS = [(p, r) for p in PRODUCTS for r in (900, 1300)]


def cost(t):
    return t.assign(net_pnl=t["gross_pnl"] - COMM * t["contracts"])


def books(risk, late):
    return [scaled(t, risk / 1300) for t in FF._B[("Session", late)]]


def price(prod, risk, late, w, rules=None):
    rules = rules or PRODUCTS[prod][0]
    dll = PRODUCTS[prod][1]
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in books(risk, late):
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(cost(t), rules, dll, w)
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
    return args, price(*args)


def coin(prod, risk):
    rules, dll = PRODUCTS[prod]
    x = cost(M.window(books(risk, False)[0], "VALIDATE"))
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, rules, dll, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), rules, dll, "VALIDATE").iloc[-1]) / 3
          for _ in range(200)]
    return real, float(np.median(fl)), float(np.mean(np.array(fl) > 0))


def main() -> int:
    with mp.get_context("fork").Pool(2) as pool:
        for (_, lt, _), v in pool.map(FF.build, [("own", lt, None) for lt in (False, True)], chunksize=1):
            FF._B[("Session", lt)] = list(v.values())
    jobs = [(p, r, lt, w) for p, r in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("Bulenox 50K, Jx's five session streams (one per account, anti-hedged), corrected engine, worse of on-time and\n"
          f"1 min late; net $/yr after fees, FX, commission ${COMM}/micro, per-user fees ${FEES_YR:,.0f}/yr; max cash 2021-26"
          " incl. fees\n")
    print(f"{'product':<22}{'risk':>7}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    worst = {}
    for p, r in CELLS:
        v = {w: min(R[(p, r, False, w)][0], R[(p, r, True, w)][0]) for w in WINS}
        cash = max(R[(p, r, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
        worst[(p, r)] = (v, cash)
        print(f"{p:<22}{'$' + format(r, ','):>7}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
    best = max(CELLS, key=lambda c: worst[c][0]["VALIDATE"])
    v, cash = worst[best]
    ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
    real, med, pos = coin(*best)
    print(f"\nChoice by 2021-23 (worse-of): {best[0]} ${best[1]:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 "
          f"${v['HOLDOUT']:,.0f}, cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'}")
    print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    if best[0].startswith("Qualification"):
        alt = dc.replace(PRODUCTS[best[0]][0], reset=175.0)
        a = [min(price(best[0], best[1], lt, w, alt)[0] for lt in (False, True)) for w in ("VALIDATE", "HOLDOUT")]
        print(f"  information, every bust priced as a $175 rebuy: 2021-23 ${a[0]:,.0f}, 2024-26 ${a[1]:,.0f}")
    print(f"  information, without the $100/mo API charge: +${1200 * 1.0:,.0f}/yr on every row")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
