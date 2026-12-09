"""EODREPRICE addendum A: Goat Funded Futures EOD 50K priced as if allowed (docs/PREREG_EODREPRICE_20261209.md).

    uv run python -m scripts.goat_eod_20261209 | tee docs/jx_runs/goat_eod_20261209.txt

Rules from Goat's own help centre (captures data/radar/snapshots/own_goatfut__d2df389d__3731d6b3.txt, __48081c77.txt).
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
FEES_YR = 12 * 49.0                 # CrossTrade per user (NinjaTrader)
COMM = 1.88                         # assumed (commission not read)
N = 5                               # max 5 funded across plans
DLL = 1250.0                        # funded soft daily loss limit (positions closed, paused to next day)
GOAT = XFARules(
    profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=50, combine_mll_locks=True, combine_consistency=0.50,
    funded_loss_limit=2000.0, mll_locks_at=2000.0, lock_level=0.0, funded_scaling=False,
    winning_day_min=100.0, winning_days_required=7, consistency_target=0.30, consistency_days=1, payout_needs_both=True,
    payout_every_days=15.0, payout_share=0.50, payout_buffer=None, payout_min=500.0, payout_cap=2000.0,
    early_payouts=(1, 1500.0, 0.80), profit_split=0.80,
    one_time_price=69.0, reset=69.0, free_reset_per_rebill=False, monthly=0.0, activation=0.0, api_monthly=0.0,
    activity_min_days=1, activity_min_days_funded=1, activity_window_days=14,
    realtime_mll=False, realtime_eval=False, intraday_trail_eval=False, intraday_trail_funded=False,
)
PLANS = {"close-only $69": GOAT,                                                    # verdict
         "close-only $138": dc.replace(GOAT, one_time_price=138.0, reset=138.0),   # information: price unknown
         "live check $69": dc.replace(GOAT, realtime_mll=True, realtime_eval=True)}  # information: the conflicting line
CELLS = [(s, r) for s in ("Z", "W", "Session") for r in (900, 1300)]


def cost(t):
    return t.assign(net_pnl=t["gross_pnl"] - COMM * t["contracts"])


def price(accts, w, rules):
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in accts[:N]:
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(cost(t), rules, DLL, w)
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
    return args, price(FF.accounts(strat, risk, late), w, PLANS[plan])


def coin(strat, risk):
    x = cost(M.window(FF.accounts(strat, risk, False)[0], "VALIDATE"))
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, GOAT, DLL, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), GOAT, DLL, "VALIDATE").iloc[-1]) / 3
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
    jobs = [(s, r, p, lt, w) for s, r in CELLS for p in PLANS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("Goat Funded Futures EOD 50K, priced as if Malaysia and the strategy are allowed (both risk); EOD drawdown judged on\n"
          "closing balance (Goat's own example); 7 winning days >= $100, 30% funded consistency, 50% of profit per request,\n"
          f"caps $1,500 then $2,000 (conservative), 80% split, requests twice a month; 5 accounts; corrected engine, worse of\n"
          f"on-time and 1 min late; net $/yr after FX, CrossTrade (${FEES_YR:,.0f}/yr), commission ${COMM}/micro (assumed)\n")
    worst = {}
    for p in PLANS:
        print(f"--- {p}{' (verdict)' if p == 'close-only $69' else ' (information)'}")
        print(f"{'strategy':<15}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
        for s, r in CELLS:
            v = {w: min(R[(s, r, p, False, w)][0], R[(s, r, p, True, w)][0]) for w in WINS}
            cash = max(R[(s, r, p, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
            worst[(s, r, p)] = (v, cash)
            print(f"{s + ' $' + format(r, ','):<15}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
        print()
    best = max(CELLS, key=lambda c: worst[(*c, "close-only $69")][0]["VALIDATE"])
    v, cash = worst[(*best, "close-only $69")]
    ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
    print(f"Choice by 2021-23 (worse-of, close-only $69): {best[0]} ${best[1]:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 "
          f"${v['HOLDOUT']:,.0f}, cash ${cash:,.0f} -> {'PASS (risk: Malaysia, price)' if ok else 'FAIL'} (verdict)")
    real, med, pos = coin(*best)
    print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
