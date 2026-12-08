"""ZSEARCH2: a statistical second search on Z's code (docs/PREREG_ZSEARCH2_20261208.md).

    uv run python -m scripts.zsearch2_20261208 --stage 0 | tee docs/jx_runs/zsearch2_stage0_20261208.txt
    uv run python -m scripts.zsearch2_20261208           | tee docs/jx_runs/zsearch2_20261208.txt
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
C875_DIR = ROOT / "data" / "cache" / "combo875"
Z_ONE = {"Lucid": {"SEARCH": 1479.0, "VALIDATE": 1976.0, "HOLDOUT": 5171.0}}   # orig1300 row, friend_combo_875 output
YRS = {"SEARCH": 5.0, "VALIDATE": 3.0, "HOLDOUT": 2026.83 - 2024.0}


def rank(x):
    return np.argsort(np.argsort(x)).astype(float)


def spearman(a, b, n=2000, seed=1):
    ra, rb = rank(a), rank(b)
    r = float(np.corrcoef(ra, rb)[0, 1])
    rnd = np.random.default_rng(seed)
    null = np.array([np.corrcoef(ra, rnd.permutation(rb))[0, 1] for _ in range(n)])
    return r, float((np.abs(null) >= abs(r)).mean())


def stage0() -> bool:
    rows = [json.loads(f.read_text()) for f in sorted(C875_DIR.glob("combo_*.json"))]
    lu = [r["ev"]["Lucid"] for r in rows]
    past = np.array([(e["SEARCH"] * YRS["SEARCH"] + e["VALIDATE"] * YRS["VALIDATE"]) / 8.0 for e in lu])
    hold = np.array([e["HOLDOUT"] for e in lu])
    val = np.array([e["VALIDATE"] for e in lu])
    srch = np.array([e["SEARCH"] for e in lu])
    print(f"ZSEARCH2 Stage 0: does picking settings have skill? {len(rows)} corrected-engine settings, Lucid one account,"
          " worse of on-time and 1 min late, $/yr\n")
    for lab, a, b in (("2016-20 -> 2021-23", srch, val), ("2021-23 -> 2024-26", val, hold), ("2016-23 -> 2024-26", past, hold)):
        r, p = spearman(a, b)
        print(f"  rank correlation {lab}: rho {r:+.3f} (permutation p {p:.3f})")
    r, _ = spearman(past, hold)
    top = np.argsort(-past)[:50]
    z = (Z_ONE["Lucid"]["SEARCH"] * 5 + Z_ONE["Lucid"]["VALIDATE"] * 3) / 8
    print(f"\n  2024-26: top 50 by 2016-23 mean ${hold[top].mean():,.0f} | all 1,000 mean ${hold.mean():,.0f}"
          f" | median ${np.median(hold):,.0f} | Z ${Z_ONE['Lucid']['HOLDOUT']:,.0f}")
    print(f"  2016-23: top 50 mean ${past[top].mean():,.0f} | all mean ${past.mean():,.0f} | Z ${z:,.0f}")
    print(f"  settings beating Z in 2024-26: {(hold > Z_ONE['Lucid']['HOLDOUT']).mean():.0%} of all; "
          f"{(hold[top] > Z_ONE['Lucid']['HOLDOUT']).mean():.0%} of the top 50")
    for q in (10, 25, 50, 100, 200):
        t = np.argsort(-past)[:q]
        print(f"    top {q:>3} by 2016-23: 2024-26 mean ${hold[t].mean():>7,.0f}")
    kill = r < 0.10 or hold[top].mean() <= hold.mean()
    print(f"\nSTAGE 0: {'KILL picking one best setting (B1, B2)' if kill else 'selection shows skill: B1, B2 continue'};"
          " the neighbour ensemble (A) runs regardless")
    return kill


if __name__ == "__main__":
    if "--stage" in sys.argv and sys.argv[sys.argv.index("--stage") + 1] == "0":
        stage0()


# ---------------------------------------------------------------- method A: neighbour ensemble (addendum A)
NEIGH = [("lookback_candles", 3), ("lookback_candles", 5), ("min_penetration", 0.5), ("confirm_within_bars", 40),
         ("min_fvg_size", 0.25), ("min_fvg_size", 0.75), ("entry_at", "shallow"), ("entry_at", "deep"),
         ("stop_buffer_points", 0.5), ("stop_buffer_points", 2.0), ("target_r", 0.75), ("target_r", 1.25),
         ("max_risk_points", 90.0), ("min_risk_points", 3.0), ("session_end", 14 * 60)]
_BARS: list = []


def _bk(args):
    import scripts.lucid_levers_879_20261208 as P879
    kw, risk, late = args
    return P879.C875._book(_BARS[0], kw, risk, late)


def stage_a() -> None:
    import multiprocessing as mp

    import pandas as pd

    import scripts.lucid_levers_879_20261208 as P879  # sets the #877 model flags first
    import scripts.lucid_live_843_20261201 as L
    P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
    L.live_phase = P879._orig_live
    _BARS.append(C875._bars())
    kws = [{}] + [{k: v} for k, v in NEIGH]
    jobs = [(kw, 1300.0, late) for late in (False, True) for kw in [{}]] + \
           [(kw, 1300.0 / len(kws), late) for late in (False, True) for kw in kws]
    cache = ROOT / "data" / "cache" / "zsearch2" / "books_A.pkl"
    if cache.exists():
        books = pd.read_pickle(cache)
    else:
        with mp.get_context("fork").Pool(4) as pool:
            books = pool.map(_bk, jobs, chunksize=1)
        cache.parent.mkdir(parents=True, exist_ok=True)
        pd.to_pickle(books, cache)
    Z = {False: books[0], True: books[1]}
    n = len(kws)
    A = {False: pd.concat(books[2:2 + n], ignore_index=True).sort_values("exit_ts", kind="mergesort").reset_index(drop=True),
         True: pd.concat(books[2 + n:], ignore_index=True).sort_values("exit_ts", kind="mergesort").reset_index(drop=True)}

    def daymerge(t):
        """Addendum B: one row per trading day (P&L and MAE summed, first entry, last exit); no trade dropped."""
        if t.empty or t.groupby("trading_date").size().max() <= 1:
            return t
        agg = {c: "first" for c in t.columns if c != "trading_date"}
        agg.update(net_pnl="sum", entry_ts="min", exit_ts="max")
        if "mae_usd" in t:
            agg["mae_usd"] = "sum"
        d = t.groupby("trading_date", as_index=False, sort=True).agg(agg)
        return d.sort_values("exit_ts", kind="mergesort").reset_index(drop=True)

    def five(t, w):
        st = [daymerge(M.capped(M.window(C850.recost(t, "A"), w), 1200))] * 5
        try:
            rows, _, _ = L.plan(st, False, True, True)
        except ValueError:
            return 0.0, 0.0
        _, yr, cash = M.pstats(L.series(rows, w), w)
        return P877.fx(yr) - P877.CROSSTRADE, cash

    print("ZSEARCH2 method A: Z + 15 one-step neighbours, each at $1,300/16, vs Z at $1,300; 5 LucidFlex 50K (S50 "
          "pipeline), certain-only, net $/yr after FX and CrossTrade\n")
    print(f"{'':<34}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}{'trades':>8}")
    res = {}
    for name, B in (("Z", Z), ("A: neighbour ensemble", A)):
        for late in (False, True):
            vals = {w: five(B[late], w) for w in ("SEARCH", "VALIDATE", "HOLDOUT")}
            res[(name, late)] = vals
            print(f"{name + (' (1 min late)' if late else ' (on time)'):<34}" + "".join(f"{vals[w][0]:>10,.0f}" for w in vals)
                  + f"{max(v[1] for v in vals.values()):>10,.0f}{len(B[late]):>8,}")
    worst = {nm: {w: min(res[(nm, False)][w][0], res[(nm, True)][w][0]) for w in ("VALIDATE", "HOLDOUT")} for nm in ("Z", "A: neighbour ensemble")}
    cash = {nm: max(res[(nm, lt)][w][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT")) for nm in worst}
    a, z = worst["A: neighbour ensemble"], worst["Z"]
    ok = a["HOLDOUT"] >= 1.2 * z["HOLDOUT"] and a["VALIDATE"] >= z["VALIDATE"] and cash["A: neighbour ensemble"] <= 1.25 * cash["Z"]
    print(f"\nworse of on-time and late: Z 2021-23 ${z['VALIDATE']:,.0f}, 2024-26 ${z['HOLDOUT']:,.0f} | "
          f"A 2021-23 ${a['VALIDATE']:,.0f}, 2024-26 ${a['HOLDOUT']:,.0f}")
    print(f"METHOD A: {'PASS (forward-log candidate)' if ok else 'FAIL (Z stays)'}")


if __name__ == "__main__" and "--stage" in sys.argv and sys.argv[sys.argv.index("--stage") + 1] == "A":
    stage_a()
