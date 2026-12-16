"""CFDSWEEP (docs/PREREG_CFDSWEEP_20261216.md): Z and W on a 1,620-cell grid of CFD prop rule shapes.

    uv run python -m scripts.cfdsweep_20261216 | tee docs/jx_runs/cfdsweep_20261216.txt
"""
from __future__ import annotations

import contextlib
import dataclasses as dc
import io
import itertools
import multiprocessing as mp
import sys

import numpy as np

sys.argv = sys.argv[:1] + ["--lucid-cons", "0.40"]
with contextlib.redirect_stdout(io.StringIO()):
    import scripts.friend_combo_875_20261203 as C875
    import scripts.own_portfolio_822_20261201 as M
    from scripts.profit_levers_877_20261208 import STRATS
from backtest.recycle import Policy, XFARules, recycle  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402

FX = 0.015
TOPSTEP_ROI = 0.49
SIZES = (10_000, 25_000, 50_000, 100_000, 200_000)
PRICE = {10_000: 90.0, 25_000: 190.0, 50_000: 300.0, 100_000: 500.0, 200_000: 1000.0}
RISKS = (0.0025, 0.005, 0.0075, 0.01, 0.0125, 0.015, 0.02, 0.025, 0.03)
BASES = ("realtime", "close-only")
WINS = ("VALIDATE", "HOLDOUT")
N_ACCTS = 5
# key: (type, target, target2, daily, maxloss, trailing, split, consistency)
SHAPES = {
    "A 2-step 10/5, 5% day, 10% static": ("eval", .10, .05, .05, .10, False, .80, None),
    "B 2-step 8/5, 5% day, 10% static": ("eval", .08, .05, .05, .10, False, .80, None),
    "C 2-step 8/4, 4% day, 8% static, 90%": ("eval", .08, .04, .04, .08, False, .90, None),
    "D 1-step 10, 3% day, 6% static": ("eval", .10, None, .03, .06, False, .80, None),
    "E 1-step 10, 4% day, 6% trailing": ("eval", .10, None, .04, .06, True, .80, None),
    "F 1-step 8, 4% day, 5% trailing": ("eval", .08, None, .04, .05, True, .80, None),
    "G instant, 3% day, 5% trailing, 15% cons": ("instant", 0, None, .03, .05, True, .80, .15),
    "H instant, 4% day, 6% static, 20% cons": ("instant", 0, None, .04, .06, False, .80, .20),
    "I instant, no day, 8% trailing, 15% cons": ("instant", 0, None, None, .08, True, .80, .15),
}


def rules(shape, size, basis):
    kind, tg, tg2, daily, ml, trail, split, cons = SHAPES[shape]
    inst = kind == "instant"
    price = PRICE[size] * (2 if inst else 1)
    rt = basis == "realtime"
    return XFARules(
        profit_target=0.0 if inst else tg * size, phase2_target=(tg2 * size) if tg2 else None,
        loss_limit=ml * size, funded_loss_limit=ml * size, static_dd=not trail,
        mll_locks_at=(ml * size) if trail else None, lock_level=0.0,
        daily_loss_limit=(daily * size) if daily else None,
        combine_max_contracts=10_000, winning_day_min=0.0, winning_days_required=0, payout_share=1.0,
        payout_cap=float("inf"), payout_buffer=0.0, payout_min=0.0, profit_split=split, combine_consistency=None,
        consistency_target=cons, consistency_days=1, combine_mll_locks=trail, payout_locks_mll=trail,
        profit_since_payout_required=True, one_time_price=price, reset=price, monthly=0.0, activation=0.0,
        api_monthly=0.0, refund_fee_on_first_payout=not inst and not trail, instant_funded=inst, funded_scaling=False,
        realtime_mll=rt, realtime_eval=rt)


_B: dict = {}


def build(args):
    strat, late = args
    with contextlib.redirect_stdout(io.StringIO()):
        return args, C875._book(C875._bars(), dict(STRATS["original" if strat == "Z" else strat]), 1300.0, late)


def cost(t, risk_usd, pts):
    k = risk_usd / 1300.0
    s = scaled(t, k)   # P&L and MAE scale exactly; cost uses fractional lots (CFD 0.01 lot), not the rounded count
    return s.assign(net_pnl=s["gross_pnl"] - t["contracts"].to_numpy() * k * 2.0 * pts)


def one(t, r, w):
    try:
        s = M.series(t, r, None, w)
        _, yr, cash = M.pstats(s, w)
    except (ValueError, AttributeError, IndexError):
        return 0.0, 0.0
    return N_ACCTS * (yr * (1 - FX) if yr > 0 else yr), N_ACCTS * cash


def cell(args):
    strat, shape, size, rk, basis, pts = args
    r = rules(shape, size, basis)
    out = {}
    for w in WINS:
        vals = [one(cost(_B[(strat, late)], rk * size, pts), r, w) for late in (False, True)]
        out[w] = (min(v[0] for v in vals), max(v[1] for v in vals))
    return args, out


def coin(strat, shape, size, rk, basis):
    r = rules(shape, size, basis)
    t = M.window(cost(_B[(strat, True)], rk * size, 1.5), "HOLDOUT")
    g, comm = t["gross_pnl"].to_numpy(), (t["gross_pnl"] - t["net_pnl"]).to_numpy()
    rng = np.random.default_rng(1)
    pol = Policy.IMMEDIATE if r.mll_locks_at is None else Policy.LOCK_FIRST
    fl = np.array([recycle(M.flip(t, g, comm, rng.choice([-1, 1], len(t))), r, policy=pol)["net"] for _ in range(200)])
    return float(np.median(fl)), float((fl > 0).mean())


def main() -> int:
    with mp.get_context("fork").Pool(4) as pool:
        for k, v in pool.map(build, [(s, lt) for s in ("Z", "W") for lt in (False, True)], chunksize=1):
            _B[k] = v
    grid = []
    for strat, shape, size, rk, basis in itertools.product(("Z", "W"), SHAPES, SIZES, RISKS, BASES):
        daily = SHAPES[shape][3]
        if daily is not None and rk >= daily:
            continue
        grid.append((strat, shape, size, rk, basis, 1.5))
    print(f"CFDSWEEP: {len(grid)} cells (Z, W x 9 shapes x 5 sizes x 9 risks x 2 bases, risk < daily limit), 5 accounts,\n"
          "worse of on-time and 1-min-late books, US100 cost 1.5 pts/round trip/micro-equivalent, FX 1.5%.\n", flush=True)
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(cell, grid, chunksize=4))

    def roi(o, w):
        cash = max(o[x][1] for x in WINS)
        return o[w][0] / cash if cash > 0 else (float("inf") if o[w][0] > 0 else float("-inf"))

    # context: best cell per shape x strategy x basis on 2021-23 (no holdout shown here)
    print("Best 2021-23 cell per shape (selection window only):")
    print(f"{'strat':<6}{'basis':<11}{'shape':<44}{'size':>8}{'risk':>7}{'21-23 $/yr':>12}{'cash':>9}{'ROI':>7}")
    for strat, basis, shape in itertools.product(("Z", "W"), BASES, SHAPES):
        ks = [k for k in R if k[0] == strat and k[4] == basis and k[1] == shape]
        b = max(ks, key=lambda k: (R[k]["VALIDATE"][0] >= 0, roi(R[k], "VALIDATE")))
        o = R[b]
        print(f"{strat:<6}{basis:<11}{shape:<44}{b[2] // 1000:>7}K{b[3]:>7.2%}{o['VALIDATE'][0]:>12,.0f}"
              f"{max(o[x][1] for x in WINS):>9,.0f}{roi(o, 'VALIDATE'):>7.0%}")
    n_pos = sum(R[k]["VALIDATE"][0] > 0 for k in R)
    print(f"\ncells with 2021-23 $/yr > 0: {n_pos} of {len(R)}")

    print("\nSELECTED (top 10 per basis by 2021-23 ROI, 2021-23 >= 0); 2024-26 read once:")
    hdr = f"{'#':<3}{'strat':<6}{'shape':<44}{'size':>6}{'risk':>7}{'21-23':>9}{'24-26':>9}{'cash':>9}{'ROI':>6}" \
          f"{'2x cost':>9}{'nbrs':>6}{'flip med':>10}{'flip>0':>7}  verdict"
    passes = []
    for basis in BASES:
        ks = [k for k in R if k[4] == basis and R[k]["VALIDATE"][0] >= 0 and R[k]["VALIDATE"][0] > 0]
        top = sorted(ks, key=lambda k: roi(R[k], "VALIDATE"), reverse=True)[:10]
        print(f"\n[{basis}]\n" + hdr)
        for i, k in enumerate(top, 1):
            o = R[k]
            strat, shape, size, rk, _, _ = k
            cash = max(o[x][1] for x in WINS)
            h = o["HOLDOUT"][0]
            hroi = h / cash if cash > 0 else float("nan")
            c2 = cell((strat, shape, size, rk, basis, 3.0))[1]["HOLDOUT"][0]
            j = RISKS.index(rk)
            nb = [RISKS[x] for x in (j - 1, j + 1) if 0 <= x < len(RISKS)]
            nbv = [R[(strat, shape, size, x, basis, 1.5)]["HOLDOUT"][0] for x in nb if (strat, shape, size, x, basis, 1.5) in R]
            nb_ok = all(v > 0 for v in nbv) and len(nbv) == len(nb)
            fm, fp = coin(strat, shape, size, rk, basis)
            ok = h >= 3000 and o["VALIDATE"][0] >= 0 and hroi >= TOPSTEP_ROI and c2 > 0 and nb_ok
            passes += [(basis, k)] if ok else []
            print(f"{i:<3}{strat:<6}{shape:<44}{size // 1000:>5}K{rk:>7.2%}{o['VALIDATE'][0]:>9,.0f}{h:>9,.0f}{cash:>9,.0f}"
                  f"{hroi:>6.0%}{c2:>9,.0f}{'ok' if nb_ok else 'no':>6}{fm:>10,.0f}{fp:>7.0%}  {'PASS' if ok else 'fail'}", flush=True)
    print("\nInfo (not judged): selected cells at 1.0 pt cost, 2024-26 $/yr:")
    for basis in BASES:
        ks = [k for k in R if k[4] == basis and R[k]["VALIDATE"][0] > 0]
        for k in sorted(ks, key=lambda k: roi(R[k], "VALIDATE"), reverse=True)[:3]:
            print(f"  {basis:<11}{k[0]:<3}{k[1]:<44}{k[2] // 1000:>4}K {k[3]:.2%}: "
                  f"${cell((*k[:5], 1.0))[1]['HOLDOUT'][0]:,.0f}/yr")
    if passes:
        print("\nVERDICT: PASS cells -> Stage 0 firm reading: " + "; ".join(f"{b} {k[0]} {k[1]} {k[2] // 1000}K {k[3]:.2%}" for b, k in passes))
    else:
        print("\nVERDICT: no cell passes -> CFD prop family stays KILLED for Z and W")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
