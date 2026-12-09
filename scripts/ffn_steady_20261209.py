"""FFN STEADY 50K + Standard MAX with the Promotion Review closure (docs/PREREG_LUCIDLIKE2_20261209.md addendum B).

    uv run python -m scripts.ffn_steady_20261209 | tee docs/jx_runs/ffn_steady_20261209.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import numpy as np

import scripts.firmfit_20261208 as FF
from scripts.prop_search3_20261126 import ffn_max
from scripts.radar_price import flip

P877, C892, M, PF = FF.P877, FF.C892, FF.M, FF.PF
WINS = FF.WINS
FEES_YR = 12 * 49.0                 # CrossTrade per user
CELLS = [(s, r) for s in ("Z", "W", "Session") for r in (900, 1300)]


def activity(r):
    return dc.replace(r, activity_min_days=3, activity_min_days_funded=3, activity_day_min=-1e9, activity_window_days=29)


def steady(price_, reset, review, live=False):
    r, _ = ffn_max(50, price_, 0.0, reset)
    r = dc.replace(activity(r), combine_consistency=0.52, combine_min_winning_days=2, winning_day_min=150.0,
                   consistency_target=None, winning_days_required=5, payout_buffer=2000.0, payout_min=500.0,
                   payout_cap=1250.0, early_payouts=(3, 1000.0, 0.90), profit_split=0.90,
                   profit_since_payout_required=True, max_payouts_per_xfa=review,
                   realtime_mll=live, realtime_eval=live)
    return r, 0.0                   # no daily loss limit


def standard_max(review):           # FFN2's model ($89 + $120 activation, addendum A eval rules) + review closure
    r, dll = ffn_max(50, 89.0, 120.0, 100.0)
    r = dc.replace(activity(r), combine_min_winning_days=5, winning_day_min=150.0, combine_consistency=0.40,
                   max_payouts_per_xfa=review)
    return r, dll


PLANS = {
    "STEADY close-only, review after 2nd payout (VERDICT)": steady(114.50, 90.0, 2),
    "STEADY close-only, review after 4th payout (info)": steady(114.50, 90.0, 4),
    "STEADY live check, review after 2nd payout (info)": steady(114.50, 90.0, 2, live=True),
    "STEADY close-only, $229 list, review after 2nd (info)": steady(229.0, 180.0, 2),
    "Standard MAX, review after 2nd payout (corrected FFN2)": standard_max(2),
    "Standard MAX, review after 4th payout (info)": standard_max(4),
}
VERDICT = next(iter(PLANS))


def price(accts, w, plan):
    rules, dll = PLANS[plan]
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in accts:
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(t, rules, dll, w)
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
    plan, strat, risk, late, w = args
    return args, price(FF.accounts(strat, risk, late), w, plan)


def coin(strat, risk, plan):
    rules, dll = PLANS[plan]
    x = M.window(FF.accounts(strat, risk, False)[0], "VALIDATE")
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, rules, dll, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), rules, dll, "VALIDATE").iloc[-1]) / 3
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
    jobs = [(p, s, r, lt, w) for p in PLANS for s, r in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("FFN STEADY 50K and Standard MAX 50K with the Promotion Review closure (article 4.3), bots priced as allowed,\n"
          "5 accounts, corrected engine, worse of on-time and 1 min late; net $/yr after FX, CrossTrade "
          f"(${FEES_YR:,.0f}/yr per user),\nrepo default trade cost; max cash over 2021-26 incl. fees. "
          "Choice by 2021-23 within each plan.\n")
    for plan in PLANS:
        print(plan)
        print(f"  {'strategy':<15}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
        worst = {}
        for s, r in CELLS:
            v = {w: min(R[(plan, s, r, False, w)][0], R[(plan, s, r, True, w)][0]) for w in WINS}
            cash = max(R[(plan, s, r, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
            worst[(s, r)] = (v, cash)
            print(f"  {s + ' $' + format(r, ','):<15}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
        best = max(CELLS, key=lambda c: worst[c][0]["VALIDATE"])
        v, cash = worst[best]
        ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
        print(f"  choice: {best[0]} ${best[1]:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 ${v['HOLDOUT']:,.0f}, "
              f"cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'}")
        if plan == VERDICT or plan.startswith("Standard MAX, review after 2nd"):
            real, med, pos = coin(*best, plan)
            print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
