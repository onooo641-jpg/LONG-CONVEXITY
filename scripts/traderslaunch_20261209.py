"""TRADERSLAUNCH: Traders Launch Futures standard 80% for Z, W or the session streams (docs/PREREG_TRADERSLAUNCH_20261209.md).

    uv run python -m scripts.traderslaunch_20261209 | tee docs/jx_runs/traderslaunch_20261209.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import numpy as np

import scripts.firmfit_20261208 as FF
from backtest.recycle import XFARules
from scripts.radar_price import flip, scaled

P877, C892, M, PF = FF.P877, FF.C892, FF.M, FF.PF
WINS = FF.WINS
FEES_YR = 12 * 70.0                 # Quantower licence per user (assumed)
COMM = 1.74


def rules(k):
    """Standard 80% plan of size k x 100K."""
    return XFARules(
        profit_target=2000.0 * k, loss_limit=1000.0 * k, combine_max_contracts=20 * k, combine_mll_locks=True,
        combine_consistency=0.40, combine_max_days=60,
        funded_loss_limit=1000.0 * k, mll_locks_at=1000.0 * k, lock_level=0.0, funded_scaling=False,
        winning_day_min=0.0, winning_days_required=0, consistency_target=None,
        payout_buffer=1000.0 * k, payout_min=500.0, payout_cap=1e9, payout_every_days=1.0, profit_split=0.80,
        one_time_price={1: 159.0, 2: 299.0, 3: 599.0}[k], reset={1: 159.0, 2: 299.0, 3: 599.0}[k],
        free_reset_per_rebill=False, activity_min_days=1, activity_min_days_funded=None, activity_window_days=7,
        realtime_mll=True, realtime_eval=True, intraday_trail_eval=False, intraday_trail_funded=False,
        monthly=0.0, activation=0.0, api_monthly=0.0,
    )


SIZES = {"100K": (1, (300, 500)), "200K": (2, (500, 900)), "300K": (3, (900, 1300))}
CELLS = [(s, z, r) for s in ("Z", "W", "Session") for z, (_, rs) in SIZES.items() for r in rs]


def cost(t):
    return t.assign(net_pnl=t["gross_pnl"] - COMM * t["contracts"])


def accts(strat, risk, late):
    return [scaled(t, risk / 1300) for t in FF.accounts(strat, 1300, late)]


def price(strat, size, risk, late, w, keepalive=False):
    r = rules(SIZES[size][0])
    if keepalive:
        r = dc.replace(r, activity_min_days=None)
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in accts(strat, risk, late):
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(cost(t), r, None, w)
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


def coin(strat, size, risk):
    r = rules(SIZES[size][0])
    x = cost(M.window(accts(strat, risk, False)[0], "VALIDATE"))
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, r, None, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), r, None, "VALIDATE").iloc[-1]) / 3
          for _ in range(200)]
    return real, float(np.median(fl)), float(np.mean(np.array(fl) > 0))


def main() -> int:
    specs = [("friend", s, (1300, lt)) for s in ("Z", "W") for lt in (False, True)]
    specs += [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (kind, a, b), v in pool.map(FF.build, specs, chunksize=1):
            if kind == "own":
                FF._B[("Session", a)] = list(v.values())
            else:
                FF._B[(a, b[0], b[1])] = v
    jobs = [(s, z, r, lt, w) for s, z, r in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("Traders Launch Futures standard 80% (priced as if bots are allowed), 5 accounts, corrected engine, worse of\n"
          f"on-time and 1 min late; net $/yr after FX, commission ${COMM}/micro, Quantower ${FEES_YR:,.0f}/yr per user "
          "(assumed);\nmax cash over 2021-26 incl. fees\n")
    print(f"{'strategy':<10}{'size':>6}{'risk':>8}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    worst = {}
    for s, z, r in CELLS:
        v = {w: min(R[(s, z, r, False, w)][0], R[(s, z, r, True, w)][0]) for w in WINS}
        cash = max(R[(s, z, r, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
        worst[(s, z, r)] = (v, cash)
        print(f"{s:<10}{z:>6}{'$' + format(r, ','):>8}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
    best = max(CELLS, key=lambda c: worst[c][0]["VALIDATE"])
    v, cash = worst[best]
    ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
    real, med, pos = coin(*best)
    print(f"\nChoice by 2021-23 (worse-of): {best[0]} {best[1]} ${best[2]:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 "
          f"${v['HOLDOUT']:,.0f}, cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'}")
    print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    a = [min(price(*best, lt, w, True)[0] for lt in (False, True)) for w in ("VALIDATE", "HOLDOUT")]
    print(f"  information, without the 7-day rule (keep-alive trades): 2021-23 ${a[0]:,.0f}, 2024-26 ${a[1]:,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
