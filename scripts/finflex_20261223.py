"""FINFLEX: Finotive Futures Flex 50K, FIRMFIT matrix and bar (docs/PREREG_FINFLEX_20261223.md).

    uv run python -m scripts.finflex_20261223 | tee docs/jx_runs/finflex_20261223.txt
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
COMM = 1.88                         # assumed (commission not published)
DLL = None                          # no daily loss limit
FIN = XFARules(
    profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=40, combine_mll_locks=True, combine_consistency=0.40,
    funded_loss_limit=2000.0, mll_locks_at=2000.0, lock_level=0.0, funded_scaling=False,
    winning_day_min=125.0, winning_days_required=5, consistency_target=None,
    payout_buffer=0.0, payout_goal=(500.0, 500.0), payout_min=250.0, payout_cap=2000.0, profit_split=0.90,
    max_payouts_per_xfa=5, one_time_price=240.0, reset=240.0, free_reset_per_rebill=False,
    realtime_mll=True, realtime_eval=True, intraday_trail_eval=False, intraday_trail_funded=False,
    monthly=0.0, activation=0.0, api_monthly=0.0,
)
PROMO = dc.replace(FIN, one_time_price=72.0, reset=72.0)
NOCAP = dc.replace(FIN, payout_cap=1e9)
CLOSED = dc.replace(FIN, realtime_mll=False, realtime_eval=False)
CELLS = [(s, r) for s in ("Z", "W", "Session") for r in (900, 1300)]


def cost(t, comm=COMM):
    return t.assign(net_pnl=t["gross_pnl"] - comm * t["contracts"])


def price(accts, w, comm=COMM, rules=FIN):
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in accts:
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(cost(t, comm), rules, DLL, w)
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
    strat, risk, late, w = args
    return args, price(FF.accounts(strat, risk, late), w)


def coin(strat, risk):
    x = cost(M.window(FF.accounts(strat, risk, False)[0], "VALIDATE"))
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, FIN, DLL, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), FIN, DLL, "VALIDATE").iloc[-1]) / 3
          for _ in range(200)]
    return real, float(np.median(fl)), float(np.mean(np.array(fl) > 0))


def worse(strat, risk, w, **kw):
    return min(price(FF.accounts(strat, risk, lt), w, **kw)[0] for lt in (False, True))


def main() -> int:
    specs = [("friend", s, (r, lt)) for s in ("Z", "W") for r in (900, 1300) for lt in (False, True)]
    specs += [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (kind, a, b), v in pool.map(FF.build, specs, chunksize=1):
            if kind == "own":
                FF._B[("Session", a)] = list(v.values())
            else:
                FF._B[(a, b[0], b[1])] = v
    jobs = [(s, r, lt, w) for s, r in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("Finotive Futures Flex 50K at $240 list (unknowns priced as in the pre-registration),\n"
          "5 accounts, corrected engine, worse of on-time and 1 min late; net $/yr after FX, CrossTrade "
          f"(${FEES_YR:,.0f}/yr per user),\ncommission ${COMM}/micro (assumed), no DLL; "
          "max cash over 2021-26 incl. fees\n")
    print(f"{'strategy':<15}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    worst = {}
    for s, r in CELLS:
        v = {w: min(R[(s, r, False, w)][0], R[(s, r, True, w)][0]) for w in WINS}
        cash = max(R[(s, r, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
        worst[(s, r)] = (v, cash)
        print(f"{s + ' $' + format(r, ','):<15}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
    best = max(CELLS, key=lambda c: worst[c][0]["VALIDATE"])
    v, cash = worst[best]
    ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
    real, med, pos = coin(*best)
    print(f"\nChoice by 2021-23 (worse-of): {best[0]} ${best[1]:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 ${v['HOLDOUT']:,.0f}, "
          f"cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'}")
    print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    for label, kw in (("commission $1.24/micro", {"comm": 1.24}), ("commission $2.50/micro", {"comm": 2.50}),
                      ("$72 promo price", {"rules": PROMO}), ("no payout cap", {"rules": NOCAP}),
                      ("limit on closed P&L only", {"rules": CLOSED})):
        a = [worse(*best, w, **kw) for w in ("VALIDATE", "HOLDOUT")]
        print(f"  information, {label}: 2021-23 ${a[0]:,.0f}, 2024-26 ${a[1]:,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
