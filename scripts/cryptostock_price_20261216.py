"""CRYPTOSTOCK Stage 1 (docs/PREREG_CRYPTOSTOCK_PROP_20261216.md): W (verdict) and Z (context) on one account each at
Propr 1-Step Max, MyFundedPerps (as if allowed) and Velotrade, with the CFDSWEEP engine plus a leverage cap.

    uv run python -m scripts.cryptostock_price_20261216 | tee docs/jx_runs/cryptostock_price_20261216.txt
"""
from __future__ import annotations

import contextlib
import dataclasses as dc
import io
import multiprocessing as mp
import sys

import numpy as np

import scripts.cfdsweep_20261216 as S

RISKS = S.RISKS
WINS = S.WINS
TOPSTEP_ROI = 0.49


def prod(size, target, daily, ml, price, split, instant=False):
    """Static-floor product, payout immediately (full sweep back to start)."""
    return dc.replace(
        S.rules("H instant, 4% day, 6% static, 20% cons", size, "realtime"),
        profit_target=0.0 if instant else target * size, phase2_target=None, loss_limit=ml * size,
        funded_loss_limit=ml * size, daily_loss_limit=(daily * size) if daily else None, profit_split=split,
        consistency_target=None, one_time_price=price, reset=price, refund_fee_on_first_payout=False,
        instant_funded=instant)


def two_step(size, t1, t2, daily, ml, price, split):
    return dc.replace(prod(size, t1, daily, ml, price, split), phase2_target=t2 * size)


# name -> (rules, size, leverage options, daily limit)
FIRMS = {
    "Propr 1-Step Max 25K, DLL on": (prod(25_000, .10, .03, .05, 249.0, .80), 25_000, (40,), .03),
    "Propr 1-Step Max 25K, DLL off": (prod(25_000, .10, None, .05, 438.0, .80), 25_000, (40,), None),
    "Propr 1-Step Max 50K, DLL on": (prod(50_000, .10, .03, .05, 495.0, .80), 50_000, (40,), .03),
    "Propr 1-Step Max 50K, DLL off [price assumed]": (prod(50_000, .10, None, .05, 871.0, .80), 50_000, (40,), None),
    "MFP Direct 25K [as if allowed, price assumed]": (prod(25_000, 0, None, .04, 900.0, .95, instant=True), 25_000, (40,), None),
    "MFP Elite 50K no DLL [as if allowed, price assumed]": (prod(50_000, .10, None, .05, 1090.0, .90), 50_000, (40,), None),
    "Velotrade Classic 1-Step 100K [price assumed]": (prod(100_000, .10, .04, .07, 499.0, .80), 100_000, (20, 50), .04),
    "Velotrade Classic 2-Step 100K [price assumed]": (two_step(100_000, .10, .05, .05, .10, 399.0, .80), 100_000, (20, 50), .05),
}


def capped(t, risk_usd, pts, size, lev):
    s = S.cost(t, risk_usd, pts)
    notional_per_micro = t["entry_price"].to_numpy() * 2.0
    want = t["contracts"].to_numpy() * risk_usd / 1300.0
    cap = lev * size / notional_per_micro
    f = np.minimum(1.0, cap / np.maximum(want, 1e-9))
    for c in ("net_pnl", "gross_pnl", "mae_usd", "mfe_usd"):
        if c in s.columns:
            s[c] = s[c] * f
    return s


def one(t, r, w):
    try:
        _, yr, cash = S.M.pstats(S.M.series(t, r, None, w), w)
    except (ValueError, AttributeError, IndexError):
        return 0.0, 0.0
    return (yr * (1 - S.FX) if yr > 0 else yr), cash


def cell(args):
    firm, strat, rk, pts, lev = args
    r, size, _, _ = FIRMS[firm]
    out = {}
    for w in WINS:
        v = [one(capped(S._B[(strat, late)], rk * size, pts, size, lev), r, w) for late in (False, True)]
        out[w] = (min(x[0] for x in v), max(x[1] for x in v))
    return args, out


def main() -> int:
    with mp.get_context("fork").Pool(4) as pool:
        for k, v in pool.map(S.build, [(s, lt) for s in ("Z", "W") for lt in (False, True)], chunksize=1):
            S._B[k] = v
    jobs = []
    for f, (_, _, levs, daily) in FIRMS.items():
        for strat in ("W", "Z"):
            for rk in RISKS:
                if daily is not None and rk >= daily:
                    continue
                for lev in levs:
                    for pts in (1.5, 3.0):
                        jobs.append((f, strat, rk, pts, lev))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(cell, jobs, chunksize=2))
    print("CRYPTOSTOCK Stage 1: one account per firm (copy bans), worse of on-time/late, leverage-capped, 1.5 pts cost,\n"
          "FX 1.5%; risk chosen by 2021-23 ROI; 2024-26 read once. $/yr per account.\n")
    print(f"{'firm':<52}{'strat':<6}{'lev':>4}{'risk':>7}{'21-23':>9}{'24-26':>9}{'cash':>8}{'ROI':>6}{'2x cost':>9}{'nbrs':>6}  verdict")
    for f, (_, _, levs, _) in FIRMS.items():
        for strat in ("W", "Z"):
            worst = None
            for lev in levs:
                ks = [k for k in R if k[0] == f and k[1] == strat and k[4] == lev and k[3] == 1.5]

                def roi(k):
                    o = R[k]
                    cash = max(o[w][1] for w in WINS)
                    return o["VALIDATE"][0] / cash if cash > 0 else -1e9

                ok_ks = [k for k in ks if R[k]["VALIDATE"][0] >= 0]
                if not ok_ks:
                    row = (lev, None)
                else:
                    row = (lev, max(ok_ks, key=roi))
                if worst is None or (row[1] is None) or (worst[1] is not None and R[row[1]]["HOLDOUT"][0] < R[worst[1]]["HOLDOUT"][0]):
                    worst = row
            lev, k = worst
            if k is None:
                print(f"{f:<52}{strat:<6}{lev:>4}{'':>7}  no risk step with 2021-23 >= 0  -> {'KILL' if strat == 'W' else 'info'}")
                continue
            o = R[k]
            cash = max(o[w][1] for w in WINS)
            h = o["HOLDOUT"][0]
            hroi = h / cash if cash > 0 else float("nan")
            c2 = R[(f, strat, k[2], 3.0, lev)]["HOLDOUT"][0]
            j = RISKS.index(k[2])
            nb = [(f, strat, RISKS[x], 1.5, lev) for x in (j - 1, j + 1) if 0 <= x < len(RISKS)]
            nbv = [R[n]["HOLDOUT"][0] for n in nb if n in R]
            nb_ok = all(v > 0 for v in nbv)
            ok = h >= 3000 and o["VALIDATE"][0] >= 0 and hroi >= TOPSTEP_ROI and c2 > 0 and nb_ok
            tag = ("PASS" if ok else "fail") if strat == "W" else "info"
            print(f"{f:<52}{strat:<6}{lev:>4}{k[2]:>7.2%}{o['VALIDATE'][0]:>9,.0f}{h:>9,.0f}{cash:>8,.0f}{hroi:>6.0%}{c2:>9,.0f}"
                  f"{'ok' if nb_ok else 'no':>6}  {tag}", flush=True)
    return 0


if __name__ == "__main__":
    with contextlib.redirect_stdout(io.StringIO()) if False else contextlib.nullcontext():
        raise SystemExit(main())
