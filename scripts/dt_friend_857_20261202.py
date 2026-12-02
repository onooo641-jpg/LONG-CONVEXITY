"""#857: the friend's strategy on 5 DayTraders EOD 50K accounts, full rules; plus the Lucid own-stream plan beside it
(docs/PREREG_857_DAYTRADERS_FRIEND_20261202.md).

    uv run python -m scripts.dt_friend_857_20261202 | tee docs/jx_runs/dt_friend_857_20261202.txt
"""
from __future__ import annotations

import dataclasses as dc

import numpy as np
import pandas as pd

import scripts.lucid_live_843_20261201 as L
from scripts.lucid_comm_850_20261202 import recost
from scripts.lucid_live_843_20261201 import M, P, SP, DLL, no_cross_hedge
from scripts.radar_models import DT_EOD50
from scripts.radar_price import flip

DT_DLL = 1250.0


def dt_rules(price):
    return dc.replace(DT_EOD50, one_time_price=price, reset=price, realtime_mll=True, activity_min_days=4,
                      activity_min_days_funded=1, activity_day_min=200.0, monthly=5.0)


def dt_cost(t):
    return t.assign(net_pnl=t["gross_pnl"] - 1.02 * t["contracts"])


def lucid_series(book, w):
    st = [M.capped(M.window(recost(t, "A"), w), DLL) for t in book.values()]
    return L.series(L.plan(st, False, True, True)[0], w)


def full_main() -> int:
    """Addendum A: full period and each calendar year (each year a fresh start), 5 accounts at $99."""
    friend = dt_cost(M.all_trades()[M.FRIEND])
    r = dt_rules(99.0)
    print("#857 addendum A: friend on 5 DayTraders EOD 50K, full period and by year ($99)\n")
    M.WIN["FULL"] = ("2016-01-01", M.HI)
    net, py, cash = M.pstats(5 * M.series(friend, r, DT_DLL, "FULL"), "FULL")
    print(f"  2016-01..2026-10: ${py:>8,.0f}/yr, net ${net:,.0f}, cash ${cash:,.0f}")
    for y in range(2016, 2027):
        k = f"Y{y}"
        M.WIN[k] = (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else M.HI)
        net, py, cash = M.pstats(5 * M.series(friend, r, DT_DLL, k), k)
        print(f"  {y}: ${net:>9,.0f} (cash ${cash:>7,.0f})", flush=True)
    return 0


def main() -> int:
    import sys
    if "--full" in sys.argv:
        return full_main()
    friend = dt_cost(M.all_trades()[M.FRIEND])
    print("#857 friend's strategy on DayTraders EOD 50K (activity rule, DLL cap, $1.02 commission), 5 accounts\n")
    for price in (99.0, 105.0):
        r = dt_rules(price)
        for w in ("JUDGED", "HOLDOUT"):
            net, py, cash = M.pstats(5 * M.series(friend, r, DT_DLL, w), w)
            print(f"  (a) ${price:.0f} {w:<7}: 5 accounts ${py:>7,.0f}/yr (cash ${cash:>6,.0f})", flush=True)
    r = dt_rules(99.0)
    rng = np.random.default_rng(1)
    x = M.window(friend, "VALIDATE")
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), r, DT_DLL, "VALIDATE").iloc[-1]) / 3 for _ in range(200)]
    print(f"\n  coin flip, 1 account, VALIDATE: median ${np.median(fl):,.0f}/yr ({np.mean(np.array(fl) > 0):.0%} positive)\n")
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    raw = P.book(bars)
    hedged, skipped = no_cross_hedge({**raw, "friend": friend})
    print("  anti-hedge across Lucid own streams + DayTraders friend skipped: "
          + ", ".join(f"{k} {v}" for k, v in skipped.items()))
    own = {k: v for k, v in hedged.items() if k != "friend"}
    for w in ("JUDGED", "HOLDOUT"):
        lu = lucid_series(own, w)
        dt = 5 * M.series(hedged["friend"], r, DT_DLL, w)
        idx = lu.index.union(dt.index)
        tot = lu.reindex(idx).ffill().fillna(0.0) + dt.reindex(idx).ffill().fillna(0.0)
        print(f"  (b) {w:<7}: Lucid own ${M.pstats(lu, w)[1]:>7,.0f} + DayTraders friend ${M.pstats(dt, w)[1]:>7,.0f} "
              f"= ${M.pstats(tot, w)[1]:>7,.0f}/yr (cash ${M.pstats(tot, w)[2]:>6,.0f})", flush=True)
    dips = []
    for st in pd.date_range("2016-01-01", "2025-10-01", freq="QS"):
        key = f"S{st:%Y%m}"
        M.WIN[key] = (f"{st:%Y-%m-%d}", M.HI)
        lu = lucid_series(own, key)
        dt = 5 * M.series(hedged["friend"], r, DT_DLL, key)
        idx = lu.index.union(dt.index)
        x2 = lu.reindex(idx).ffill().fillna(0.0) + dt.reindex(idx).ffill().fillna(0.0)
        peak = x2.cummax().clip(lower=0)
        dips.append(min(float((x2 - peak).min()), float(min(0.0, x2.min()))))
    print(f"\n  (b) worst dip over quarterly starts 2016-01..2025-10: ${np.min(dips):,.0f} (median ${np.median(dips):,.0f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
