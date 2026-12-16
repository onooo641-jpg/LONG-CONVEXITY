"""CFDSWEEP Addendum D (docs/PREREG_CFDSWEEP_20261216.md): Blue Guardian Instant Standard and PropXP Instant on their
published rules (trailing floor, 1:10 index leverage, Guardian Shield, 2-minute hold), W verdict, one account.

    uv run python -m scripts.cfdsweep_real_20261216 | tee docs/jx_runs/cfdsweep_real_20261216.txt
"""
from __future__ import annotations

import dataclasses as dc

import numpy as np

import scripts.cfdsweep_20261216 as S
import scripts.cryptostock_price_20261216 as P

SIZE = 100_000
_cap = P.capped


def bg(price):
    r = S.rules("G instant, 3% day, 5% trailing, 15% cons", SIZE, "realtime")
    return dc.replace(r, loss_limit=.06 * SIZE, funded_loss_limit=.06 * SIZE, mll_locks_at=.06 * SIZE,
                      daily_loss_limit=.03 * SIZE, consistency_target=.20, profit_split=.80,
                      one_time_price=price, reset=price)


def pxp(price):
    r = P.prod(SIZE, 0, .03, .06, price, .90, instant=True)
    return dc.replace(r, consistency_target=.20, consistency_days=1, payout_every_days=14.0)


def shield(s):
    lim = .01 * SIZE
    hit = s["mae_usd"].to_numpy() > lim
    s = s.copy()
    cost = (s["gross_pnl"] - s["net_pnl"]).to_numpy()
    s.loc[hit, "net_pnl"] = -lim - cost[hit]
    s.loc[hit, "gross_pnl"] = -lim
    s.loc[hit, "mae_usd"] = lim
    return s


def twomin(s):
    held = (s["exit_ts"] - s["entry_ts"]).dt.total_seconds().to_numpy()
    s = s.copy()
    m = (held < 120) & (s["gross_pnl"].to_numpy() > 0)
    cost = (s["gross_pnl"] - s["net_pnl"]).to_numpy()
    s.loc[m, "net_pnl"] = -cost[m]
    s.loc[m, "gross_pnl"] = 0.0
    return s


MOD = {}


def capped(t, risk_usd, pts, size, lev):
    s = _cap(t, risk_usd, pts, size, lev)
    f = MOD.get(lev)
    return f(s) if f else s


P.capped = capped
# leverage values are used as keys to attach the extra rule (10 = BG no shield, 10.0001 = BG with shield)
L_SH = 10.0001
MOD[L_SH] = shield
MOD[20.0001] = twomin
MOD[50.0001] = twomin
P.FIRMS = {"Blue Guardian Instant Standard 100K ($779 list)": (bg(779.0), SIZE, (10, L_SH), .03),
           "Blue Guardian Instant Standard 100K ($506 code, context)": (bg(506.0), SIZE, (10, L_SH), .03)}
for p in (500, 750, 1000, 1250, 1500, 2000):
    P.FIRMS[f"PropXP Instant 100K [price ${p:,} assumed]"] = (pxp(float(p)), SIZE, (20.0001, 50.0001), .03)

if __name__ == "__main__":
    for strat in ("W", "Z"):
        k = (strat, False)
        t = S.build(k)[1]
        h = (t["exit_ts"] - t["entry_ts"]).dt.total_seconds()
        print(f"{strat}: {len(t)} trades, held < 2 min: {(h < 120).mean():.1%}, winners < 2 min: {((h < 120) & (t['gross_pnl'] > 0)).mean():.1%}")
    print("lev 10.0001 = Blue Guardian with Guardian Shield; 20.0001/50.0001 = PropXP with 2-min rule\n")
    raise SystemExit(P.main())
