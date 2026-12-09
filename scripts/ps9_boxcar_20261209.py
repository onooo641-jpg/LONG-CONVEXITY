"""PROPSEARCH9 addendum B: Boxcar Prime 50K for Z, W or the session streams (docs/PREREG_PROPSEARCH9_20261209.md).

    uv run python -m scripts.ps9_boxcar_20261209 | tee docs/jx_runs/ps9_boxcar_20261209.txt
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
COMM = 0.0                          # repo default $1.24/micro already in net_pnl (Boxcar third-party: $1.00)
BOX = XFARules(
    profit_target=3000.0, loss_limit=2000.0, combine_max_contracts=40, combine_mll_locks=True, combine_consistency=None,
    funded_loss_limit=2000.0, mll_locks_at=2100.0, lock_level=100.0, funded_scaling=False,
    winning_day_min=0.0, winning_days_required=0, consistency_target=0.40, consistency_days=3, payout_needs_both=False,
    payout_buffer=2100.0, payout_goal=(500.0, 500.0), payout_min=500.0, payout_cap=2000.0, profit_split=0.90,
    profit_since_payout_required=True, max_payouts_per_xfa=5,
    one_time_price=150.0, reset=150.0, monthly=0.0, activation=0.0, api_monthly=0.0, free_reset_per_rebill=False,
    realtime_mll=True, realtime_eval=True, intraday_trail_eval=False, intraday_trail_funded=False,
)
LIST = dc.replace(BOX, one_time_price=200.0, reset=200.0)
CAP25 = dc.replace(BOX, payout_cap=2500.0)
CELLS = [(s, r) for s in ("Z", "W", "Session") for r in (900, 1300)]


def cost(t):
    return t if COMM == 0.0 else t.assign(net_pnl=t["net_pnl"] - COMM * t["contracts"])


def price(accts, w, n, rules=BOX):
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in accts[:n]:
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(cost(t), rules, None, w)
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
    strat, risk, late, w, n = args
    return args, price(FF.accounts(strat, risk, late), w, n)


def coin(strat, risk):
    x = cost(M.window(FF.accounts(strat, risk, False)[0], "VALIDATE"))
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, BOX, None, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), BOX, None, "VALIDATE").iloc[-1]) / 3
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
    jobs = [(s, r, lt, w, n) for s, r in CELLS for lt in (False, True) for w in WINS for n in (5,)]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("Boxcar Prime 50K ($150 one-time, no DLL, code ONTRACK), bots allowed; corrected engine, worse of\n"
          f"on-time and 1 min late; net $/yr after FX, CrossTrade (${FEES_YR:,.0f}/yr per user), repo default commission "
          "$1.24/micro;\nmax cash over 2021-26 incl. fees. Verdict on 5 accounts (the funded cap)\n")
    for n in (5,):
        print(f"--- {n} account{'s' if n > 1 else ''}")
        print(f"{'strategy':<15}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
        worst = {}
        for s, r in CELLS:
            v = {w: min(R[(s, r, False, w, n)][0], R[(s, r, True, w, n)][0]) for w in WINS}
            cash = max(R[(s, r, lt, w, n)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
            worst[(s, r)] = (v, cash)
            print(f"{s + ' $' + format(r, ','):<15}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
        best = max(CELLS, key=lambda c: worst[c][0]["VALIDATE"])
        v, cash = worst[best]
        ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
        print(f"Choice by 2021-23 (worse-of): {best[0]} ${best[1]:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 "
              f"${v['HOLDOUT']:,.0f}, cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'}{' (verdict)'}")
        if n == 5:
            real, med, pos = coin(*best)
            print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
            for lab, rr in (("list price $200", LIST), ("later payout cap $2,500", CAP25)):
                a = [min(price(FF.accounts(best[0], best[1], lt), w, 5, rr)[0] for lt in (False, True))
                     for w in ("VALIDATE", "HOLDOUT")]
                print(f"  information, {lab}: 2021-23 ${a[0]:,.0f}, 2024-26 ${a[1]:,.0f}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
