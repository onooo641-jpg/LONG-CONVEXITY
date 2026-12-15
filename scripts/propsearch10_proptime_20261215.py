"""PROPSEARCH10 Addendum D: PropTime USA "Funded Futures" 50K on Z, day-by-day replay
(docs/PREREG_PROPSEARCH10_20261215.md, Addendum D).

    uv run python -m scripts.propsearch10_proptime_20261215 | tee docs/jx_runs/propsearch10_proptime_20261215.txt
"""
from __future__ import annotations

import contextlib
import io
import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

with contextlib.redirect_stdout(io.StringIO()):
    import scripts.firmfit_20261208 as FF

sys.argv = sys.argv[:1]
P877, M = FF.P877, FF.M
WINS = ("VALIDATE", "HOLDOUT")
RISKS = (900, 1300)
N = 5
FEES_YR = 12 * 49.0                     # CrossTrade per user
TARGET, TRAIL, LOCK_AT, CONS, MIN_DAYS, PHASE_DAYS, MAX_MICROS = 4500.0, 2500.0, 2500.0, 0.25, 4, 60, 30
PAYOUTS = (1000.0, 1500.0, 1500.0, 3000.0)
RITHMIC = 100.0
PRICES = {"promo": 288.75 + RITHMIC, "list": 525.0 + RITHMIC}


def replay(t, price, open_breach):
    """One account, recycled. Returns a daily cumulative cash Series (purchases negative, phase payouts positive)."""
    t = t.sort_values("exit_ts")
    cash, out = 0.0, {}
    st = None

    def new_plan():
        return {"phase": 0, "bal": 0.0, "peak": 0.0, "best": 0.0, "days": 0, "start": None}

    for d, g in t.groupby("trading_date", sort=True):
        d = pd.Timestamp(d)
        if st is None:
            st, cash = new_plan(), cash - price
        if st["start"] is None:
            st["start"] = d
        floor = 0.0 if st["peak"] >= LOCK_AT else st["peak"] - TRAIL
        day, breached = 0.0, False
        for pnl, n, mae in zip(g["net_pnl"], g["contracts"], g["mae_usd"]):
            k = min(int(n), MAX_MICROS) / n if n else 0.0
            if open_breach and st["bal"] - float(mae) * k <= floor:
                day += floor - st["bal"]
                st["bal"], breached = floor, True
                break
            st["bal"] += float(pnl) * k
            day += float(pnl) * k
        st["best"] = max(st["best"], day)
        st["days"] += 1
        if breached or st["bal"] <= floor:                      # close-only check at the day's close
            st = None
        else:
            st["peak"] = max(st["peak"], st["bal"])
            if st["bal"] >= TARGET and st["best"] <= CONS * st["bal"] and st["days"] >= MIN_DAYS:
                cash += PAYOUTS[st["phase"]]
                ph = st["phase"] + 1
                st = None if ph == len(PAYOUTS) else {**new_plan(), "phase": ph}
            elif (d - st["start"]).days >= PHASE_DAYS:
                st = None                                         # phase expired: plan lost
        out[d] = cash
    return pd.Series(out, dtype=float)


def price(accts, w, n, plan_price, open_breach):
    a = M.window(accts[0], w)
    if len(a) < 2:
        return 0.0, 0.0
    s = replay(a, plan_price, open_breach) * n                    # Z: the same book on every account (Stage A)
    _, yr, _ = M.pstats(s, w)
    days = np.asarray((s.index - s.index[0]).days, dtype=float)
    _, _, cash = M.pstats(s - FEES_YR / 365.25 * days, w)
    return P877.fx(yr) - FEES_YR, cash


PLANS = {"PropTime 50K close-only, promo (verdict)": ("promo", False, True),
         "PropTime 50K close-only, list (info)": ("list", False, False),
         "PropTime 50K open-P&L breach, promo (info)": ("promo", True, False)}


def job(args):
    plan, risk, late, w, n = args
    a = FF.accounts("Z", risk, late)
    if plan == "Topstep 50K (baseline)":
        return args, FF.price("Topstep", a[:n], w)
    key, ob, _ = PLANS[plan]
    return args, price(a, w, n, PRICES[key], ob)


def main() -> int:
    specs = [("friend", "Z", (r, lt)) for r in RISKS for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (_, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    plans = ["Topstep 50K (baseline)", *PLANS]
    jobs = [(p, r, lt, w, n) for p in plans for r in RISKS for lt in (False, True) for w in WINS for n in (1, N)]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))

    def cell(p, r, n):
        v = {w: min(R[(p, r, lt, w, n)][0] for lt in (False, True)) for w in WINS}
        cash = max(R[(p, r, lt, w, n)][1] for lt in (False, True) for w in WINS)
        return v, cash, (v["HOLDOUT"] / cash if cash > 0 else float("nan"))

    print("PROPSEARCH10 Addendum D: PropTime USA Funded Futures 50K, Z; worse of on-time and 1 min late; net $/yr after\n"
          "plan fees (+$100 Rithmic), FX and CrossTrade; cash = max hole 2021-26; ROI = 2024-26 $/yr / cash\n")
    print(f"{'plan':<44}{'risk':>6}{'accts':>6}{'2021-23':>10}{'2024-26':>10}{'cash':>9}{'ROI':>7}")
    for p in plans:
        for r in RISKS:
            for n in (1, N):
                v, cash, roi = cell(p, r, n)
                print(f"{p:<44}{r:>6,}{n:>6}{v['VALIDATE']:>10,.0f}{v['HOLDOUT']:>10,.0f}{cash:>9,.0f}{roi:>7.0%}")
    print("\nVerdict (5 accounts; risk chosen by 2021-23; PASS: 2024-26 >= $3,000, 2021-23 >= 0, ROI >= Topstep's)")
    for p, (_, _, verdict) in PLANS.items():
        r = max(RISKS, key=lambda x: cell(p, x, N)[0]["VALIDATE"])
        v, cash, roi = cell(p, r, N)
        ts_roi = cell("Topstep 50K (baseline)", r, N)[2]
        ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and roi >= ts_roi
        tag = ("PASS" if ok else "FAIL") if verdict else "info"
        print(f"  {p:<44} ${r:,}: 2021-23 {v['VALIDATE']:>8,.0f}, 2024-26 {v['HOLDOUT']:>8,.0f}, cash {cash:>7,.0f}, "
              f"ROI {roi:>5.0%} vs Topstep {ts_roi:.0%} -> {tag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
