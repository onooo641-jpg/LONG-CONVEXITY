"""FFN2: Funded Futures Network Standard MAX 50K for Z, W or the session streams (docs/PREREG_FFN2_20261209.md).

    uv run python -m scripts.ffn2_20261209 | tee docs/jx_runs/ffn2_20261209.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp
import sys

import numpy as np

import scripts.firmfit_20261208 as FF
from scripts.prop_search3_20261126 import ffn_max
from scripts.radar_price import flip

P877, C892, M, PF = FF.P877, FF.C892, FF.M, FF.PF
WINS = FF.WINS
FEES_YR = 12 * 49.0                 # CrossTrade per user
ADD_A = "--addendum-a" in sys.argv
COMM = 0.0                          # repo default per-trade cost already in net_pnl (as #849)


def ffn(price_):
    r, dll = ffn_max(50, price_, 120.0, 100.0)
    r = dc.replace(r, activity_min_days=3, activity_min_days_funded=3, activity_day_min=-1e9, activity_window_days=29)
    if ADD_A:   # addendum A: evaluation needs 5 winning days >= $150 and 40% consistency (article 2.3)
        r = dc.replace(r, combine_min_winning_days=5, winning_day_min=150.0, combine_consistency=0.40)
    return r, dll


FIN, DLL = ffn(89.0)
LIST, PROMO = ffn(178.0)[0], ffn(71.20)[0]
CELLS = [(s, r) for s in ("Z", "W", "Session") for r in (900, 1300)]


def cost(t, comm=COMM):
    return t if comm == 0.0 else t.assign(net_pnl=t["net_pnl"] - comm * t["contracts"])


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
    print(("ADDENDUM A (eval: 5 winning days >= $150, 40% consistency)\n" if ADD_A else "") + "FFN Standard MAX 50K at $89 (50% off) + $120 activation, 3-in-29 activity rule (bots priced as allowed),\n"
          "5 accounts, corrected engine, worse of on-time and 1 min late; net $/yr after FX, CrossTrade "
          f"(${FEES_YR:,.0f}/yr per user),\nrepo default trade cost, DLL ${DLL:,.0f} per-trade cap; "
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
    for label, kw in (("$178 list price", {"rules": LIST}), ("$71.20 (today's 60% code)", {"rules": PROMO})):
        a = [worse(*best, w, **kw) for w in ("VALIDATE", "HOLDOUT")]
        print(f"  information, {label}: 2021-23 ${a[0]:,.0f}, 2024-26 ${a[1]:,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
