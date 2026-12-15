# ruff: noqa: I001  (zideas imports P879 first: it sets the #877/AUDITW model flags)
"""TSNOACT: Z at Topstep 50K, Standard vs No Activation Fee path, $900/$1,300/$1,750 (3.5%) risk, Monte Carlo
(docs/PREREG_TSNOACT_20261215.md).

    uv run python -m scripts.tsnoact_20261215 | tee docs/jx_runs/tsnoact_20261215.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.zideas_20261215 as ZI
import scripts.compare_892_20261208 as C892
from backtest.recycle import Policy, recycle
from scripts.radar_price import flip

C875 = ZI.C875
STD = C892.TS_RULES
NOACT = dc.replace(STD, monthly=95.0, reset=95.0, activation=0.0)
PATHS = {"Standard": STD, "NoActivation": NOACT}
API_MO = 14.50
WINS = {"2016-20": ("2016-01-01", "2021-01-01"), "2021-23": ("2021-01-01", "2024-01-01"),
        "2024-26": ("2024-01-01", "2026-10-30"), "2016-26": ("2016-01-01", "2026-10-30")}
MAIN = (900.0, 1300.0, 1750.0)
SWEEP = tuple(float(x) for x in range(700, 2001, 100)) + (1750.0,)
N_MC, N_FLIP = 1000, 200
_B: dict = {}


def build(risk):
    return risk, C875._book(C875._bars(), {}, risk, True)


def yrs(w):
    return (pd.Timestamp(WINS[w][1]) - pd.Timestamp(WINS[w][0])).days / 365.25


def win(t, w):
    lo, hi = (pd.Timestamp(x, tz="UTC") for x in WINS[w])
    return t[(t["entry_ts"] >= lo) & (t["entry_ts"] < hi)].sort_values("exit_ts").reset_index(drop=True)


def api(w):
    return API_MO * round(yrs(w) * 12)


def hole(r, w):
    """Deepest cumulative net (incl. API month by month) = cash needed."""
    tl = pd.DataFrame(r["timeline"])
    if tl.empty:
        return 0.0
    s0 = pd.Timestamp(WINS[w][0], tz="UTC")
    months = np.ceil((pd.DatetimeIndex(tl["ts"]).tz_convert("UTC") - s0).days / 30.44 + 1e-9)
    return float(min(0.0, (tl["net"].to_numpy() - API_MO * months).min()))


def boot(t, rng):
    """Whole trading days resampled with replacement, laid on the real calendar of trade days in order."""
    day = pd.to_datetime(t["trading_date"])
    days = day.drop_duplicates().sort_values().to_numpy()
    groups = {pd.Timestamp(d): g for d, g in t.groupby(day)}
    pick = rng.integers(0, len(days), len(days))
    parts = []
    for tgt, i in zip(days, pick):
        g = groups[pd.Timestamp(days[i])].copy()
        shift = pd.Timestamp(tgt) - pd.Timestamp(days[i])
        g["entry_ts"] += shift
        g["exit_ts"] += shift
        g["trading_date"] = type(t["trading_date"].iloc[0])(pd.Timestamp(tgt).date()) if not isinstance(
            t["trading_date"].iloc[0], pd.Timestamp) else pd.Timestamp(tgt)
        parts.append(g)
    return pd.concat(parts).sort_values("exit_ts").reset_index(drop=True)


def real(args):
    path, risk, w = args
    t = win(_B[risk], w)
    r = recycle(t, PATHS[path], policy=Policy.LOCK_FIRST)
    att = r["funded_earned"] + r["combine_busts"]
    return args, dict(net=(r["net"] - api(w)) / yrs(w), hole=hole(r, w), passes=r["funded_earned"],
                      pr=r["funded_earned"] / att if att else float("nan"), payouts=r["payouts"],
                      paid=r["gross_payout"], cost=r["cost"] + api(w), fbusts=r["funded_busts"])


def mc(args):
    path, risk, w = args
    t = win(_B[risk], w)
    rng = np.random.default_rng(1)
    nets, holes = [], []
    for _ in range(N_MC):
        r = recycle(boot(t, rng), PATHS[path], policy=Policy.LOCK_FIRST)
        nets.append((r["net"] - api(w)) / yrs(w))
        holes.append(-hole(r, w))
    g, comm = t["gross_pnl"].to_numpy(), (t["gross_pnl"] - t["net_pnl"]).to_numpy()
    rng = np.random.default_rng(1)
    fl = np.array([(recycle(flip(t, g, comm, rng.choice([-1, 1], len(t))), PATHS[path],
                            policy=Policy.LOCK_FIRST)["net"] - api(w)) / yrs(w) for _ in range(N_FLIP)])
    return args, dict(nets=np.array(nets), holes=np.array(holes), flips=fl)


def main() -> int:
    with mp.get_context("fork").Pool(4) as pool:
        _B.update(pool.map(build, sorted(set(SWEEP))))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(real, [(p, r, w) for p in PATHS for r in sorted(set(SWEEP)) for w in WINS]))
        M = dict(pool.map(mc, [(p, r, w) for p in PATHS for r in MAIN for w in ("2024-26", "2016-26")]))
    print("TSNOACT: Z (friend's GitHub strategy, default settings), Topstep 50K Consistency, ONE account, 1 min late")
    print("Standard $49/mo + $49 reset + $149 activation; No-Activation $95/mo + $95 reset + $0; API $14.50/mo both\n")
    print("A. Real replay, net per year after all fees")
    print(f"{'risk':>7}{'path':>14}" + "".join(f"{w:>11}" for w in WINS) + f"{'pass% 24-26':>13}{'cash 24-26':>12}")
    for risk in MAIN:
        for p in PATHS:
            s = R[(p, risk, "2024-26")]
            print(f"{risk:>7,.0f}{p:>14}" + "".join(f"{R[(p, risk, w)]['net']:>+11,.0f}" for w in WINS)
                  + f"{s['pr']:>13.0%}{-s['hole']:>12,.0f}")
    print("\nB. Monte Carlo (1,000 day-bootstraps, seed 1): net per year percentiles, chance > 0, cash needed")
    for w in ("2024-26", "2016-26"):
        print(f"--- {w} ---")
        print(f"{'risk':>7}{'path':>14}{'P5':>9}{'P25':>9}{'P50':>9}{'P75':>9}{'P95':>9}{'>0':>6}"
              f"{'cash P50':>10}{'P90':>8}{'P99':>8}{'flip med':>10}{'flip>=real':>11}")
        for risk in MAIN:
            for p in PATHS:
                m, s = M[(p, risk, w)], R[(p, risk, w)]
                q = np.percentile(m["nets"], [5, 25, 50, 75, 95])
                h = np.percentile(m["holes"], [50, 90, 99])
                print(f"{risk:>7,.0f}{p:>14}" + "".join(f"{x:>+9,.0f}" for x in q) + f"{(m['nets'] > 0).mean():>6.0%}"
                      + f"{h[0]:>10,.0f}{h[1]:>8,.0f}{h[2]:>8,.0f}{np.median(m['flips']):>+10,.0f}"
                      + f"{(m['flips'] >= s['net']).mean():>11.0%}")
    print("\nC. Risk sweep, real replay, net per year (best risk picked on 2021-23, then read 2024-26)")
    print(f"{'risk':>7}" + "".join(f"{p[:6] + ' ' + w:>18}" for p in PATHS for w in ("2021-23", "2024-26")))
    for risk in sorted(set(SWEEP)):
        print(f"{risk:>7,.0f}" + "".join(f"{R[(p, risk, w)]['net']:>+18,.0f}" for p in PATHS for w in ("2021-23", "2024-26")))
    for p in PATHS:
        best = max(sorted(set(SWEEP)), key=lambda r: R[(p, r, "2021-23")]["net"])
        print(f"  {p}: best on 2021-23 = ${best:,.0f} -> 2024-26 ${R[(p, best, '2024-26')]['net']:+,.0f}/yr")
    print("\nD. Pre-registered check for 'No-Activation $1,750 is best'")
    na = {r: R[("NoActivation", r, "2024-26")]["net"] for r in MAIN}
    m = M[("NoActivation", 1750.0, "2024-26")]
    checks = {"(a) beats Standard $1,750 and NoAct $900/$1,300 in 2024-26":
              na[1750.0] > max(R[("Standard", 1750.0, "2024-26")]["net"], na[900.0], na[1300.0]),
              "(b) 2021-23 >= 0": R[("NoActivation", 1750.0, "2021-23")]["net"] >= 0,
              "(c) MC median > 0 and chance > 0 >= 60%": np.median(m["nets"]) > 0 and (m["nets"] > 0).mean() >= 0.6}
    for k, v in checks.items():
        print(f"  {k}: {'yes' if v else 'NO'}")
    fp = (m["flips"] >= R[("NoActivation", 1750.0, "2024-26")]["net"]).mean()
    print(f"  (d) coin flips >= real {fp:.0%} -> {'edge' if fp < 0.05 else 'structure, not edge'}")
    print(f"  VERDICT: {'PASS' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
