"""TTPREOPEN Stage 1: TTP Futures Prime 50K (close-only) for Z / W / Session (docs/PREREG_TTPREOPEN_20261209.md).

    uv run python -m scripts.ttp_reopen_20261209 | tee docs/jx_runs/ttp_reopen_20261209.txt
"""
from __future__ import annotations

import dataclasses as dc
import math
import multiprocessing as mp

import numpy as np

import scripts.firmfit_20261208 as FF
from scripts.radar_models import TTP_PRIME50
from scripts.radar_price import flip

P877, C892, M, PF = FF.P877, FF.C892, FF.M, FF.PF
WINS = FF.WINS
FEES_YR = 12 * 49.0                 # CrossTrade per user; TTP Level 1 data free
DAILY_PAUSE = 1000.0                # 50K Daily Pause (Challenge only; open P&L counts: auto-close)
# Official 2026-12-09: close-only breach on balance; $99, reset $79, activation $0; reward 50% of buffer, cap $2,000
# (bought on/after 2 Dec), 5 days >= $150, every 7 days, net rule; contracts 20 / 30 / 40 micros by profit.
RULES = dc.replace(TTP_PRIME50, realtime_mll=False, realtime_eval=False, reset=79.0, payout_cap=2000.0,
                   payout_every_days=7.0, profit_since_payout_required=True,
                   ladder=((2500.0, 20), (5000.0, 30), (math.inf, 40)),
                   activity_min_days=1, activity_min_days_funded=1, activity_day_min=-1e9, activity_window_days=21)
CELLS = [(s, r) for s in ("Z", "W", "Session") for r in (900, 1300)]
MODE = {"dll": True}


def cost(t):
    """Repo default trade cost; Daily Pause: a trade whose open loss reaches $1,000 is closed at -$1,000.
    Applied in both phases although TTP removed it from Earning accounts (conservative)."""
    if not MODE["dll"]:
        return t
    hit = t["mae_usd"].to_numpy() >= DAILY_PAUSE
    return t.assign(net_pnl=np.where(hit, -DAILY_PAUSE, np.maximum(t["net_pnl"].to_numpy(), -DAILY_PAUSE)))


def books(strat, risk, late, n):
    a = FF.accounts(strat, risk, late)
    if strat == "Session" and n == 1:       # one account: the stream with the best 2021-23 result (knowable then)
        return [max(a, key=lambda t: float(M.series(cost(t), RULES, None, "VALIDATE").iloc[-1])
                    if len(M.window(t, "VALIDATE")) > 1 else -1e18)]
    return a[:n]


def price(strat, risk, late, w, n):
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in books(strat, risk, late, n):
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(cost(t), RULES, None, w)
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
    dll, n, strat, risk, late, w = args
    MODE["dll"] = dll
    return args, price(strat, risk, late, w, n)


def coin(strat, risk):
    MODE["dll"] = True
    x = cost(M.window(books(strat, risk, False, 1)[0], "VALIDATE"))
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, RULES, None, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), RULES, None, "VALIDATE").iloc[-1]) / 3
          for _ in range(200)]
    return real, float(np.median(fl)), float(np.mean(np.array(fl) > 0))


def table(R, dll, n, title):
    print(title)
    print(f"  {'strategy':<15}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    worst = {}
    for s, r in CELLS:
        v = {w: min(R[(dll, n, s, r, False, w)][0], R[(dll, n, s, r, True, w)][0]) for w in WINS}
        cash = max(R[(dll, n, s, r, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
        worst[(s, r)] = (v, cash)
        print(f"  {s + ' $' + format(r, ','):<15}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
    best = max(CELLS, key=lambda c: worst[c][0]["VALIDATE"])
    v, cash = worst[best]
    ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
    print(f"  choice: {best[0]} ${best[1]:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 ${v['HOLDOUT']:,.0f}, "
          f"cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'}\n")
    return best


def main() -> int:
    specs = [("friend", s, (r, lt)) for s in ("Z", "W") for r in (900, 1300) for lt in (False, True)]
    specs += [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (kind, a, b), v in pool.map(FF.build, specs, chunksize=1):
            if kind == "own":
                FF._B[("Session", a)] = list(v.values())
            else:
                FF._B[(a, b[0], b[1])] = v
    plans = [(True, 1), (True, 5), (False, 1)]
    jobs = [(d, n, s, r, lt, w) for d, n in plans for s, r in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("TTP Futures Prime 50K, close-only (official 2026-12-09), $99 / reset $79, cap $2,000, every 7 days,\n"
          "contracts 20/30/40 micros by profit, 21-day inactivity; worse of on-time and 1 min late; net $/yr after FX\n"
          f"and CrossTrade (${FEES_YR:,.0f}/yr); max cash 2021-26 incl. fees. Choice by 2021-23.\n")
    best = table(R, True, 1, "VERDICT: 1 account (TTP 'One Account Per IP / Network'), Daily Pause $1,000 on open loss")
    table(R, True, 5, "information: 5 accounts (only if TTP's IP rule allowed it)")
    table(R, False, 1, "information: 1 account, Daily Pause off in Earning (TTP removed it there 14 Jul 2026)")
    real, med, pos = coin(*best)
    print(f"coin flip, verdict choice (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
