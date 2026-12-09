"""NEARMISS9: the three PROPSEARCH9 near-misses as fixed cells, judged on 2010-15 (docs/PREREG_NEARMISS9_20261209.md).

    uv run python -m scripts.nearmiss9_20261209 | tee docs/jx_runs/nearmiss9_20261209.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.firmfit_20261208 as FF
import scripts.ps9_elevate_20261209 as EL
import scripts.ps9_ftmo_20261209 as FT
import scripts.ps9_tradeday_20261209 as TD
from ict import data as D
from scripts.radar_price import flip

P877, C892, C875, M, PF = FF.P877, FF.C892, FF.C875, FF.M, FF.PF
C875._bars = lambda: D.load("1m")          # prereg: all years 2010-06..2026-10 (the 2015-12 cut removed)
M.LO = "2010-06-07"                         # addendum A: M._filled also cut trades before 2016
M.WIN["EARLY"] = ("2010-06-07", "2016-01-01")
WINS = ("EARLY", "SEARCH", "VALIDATE", "HOLDOUT")
FEES_YR = 12 * 49.0
NEWS = [(8, 30), (10, 0), (14, 0)]
# cell: (firm, rules, soft daily cap, strategy, risk, account cap)
CELLS = {
    "E1": ("Elevate X", EL.STD, EL.DLL, "Z", 1300, 5),
    "E2": ("Elevate X", EL.STD, EL.DLL, "Z", 900, 5),
    "T1": ("TradeDay EOD", TD.PLANS["EOD"], None, "Z", 900, 5),
    "F1": ("FTMO Pro", FT.PLANS["Pro"], FT.DLL["Pro"], "Session", 900, 3),
}


def news_cut(t):
    """Drop trades whose open interval touches any news minute +-1 on any weekday (New York time). Clock times only."""
    if not len(t):
        return t
    en = t["entry_ts"].dt.tz_convert("America/New_York")
    ex = t["exit_ts"].dt.tz_convert("America/New_York")
    day = en.dt.normalize()
    hit = np.zeros(len(t), dtype=bool)
    for h, m in NEWS:
        c = day + pd.Timedelta(hours=h, minutes=m)
        hit |= ((en <= c + pd.Timedelta(minutes=1)) & (ex >= c - pd.Timedelta(minutes=1))).to_numpy()
    hit &= (en.dt.weekday < 5).to_numpy()
    return t[~hit].reset_index(drop=True)


def price(accts, w, n, rules, dll):
    lo, hi = M.WIN[w]
    PF.DAYS = pd.date_range(lo, hi, freq="D", tz="UTC") if w == "EARLY" else C892.DEFAULT_DAYS
    s = None
    for t in accts[:n]:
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
    cell, late, w, n, cut = args
    _, rules, dll, strat, risk, _ = CELLS[cell]
    accts = FF.accounts(strat, risk, late)
    if cut:
        accts = [news_cut(t) for t in accts]
    return args, price(accts, w, n, rules, dll)


def coin(cell):
    _, rules, dll, strat, risk, _ = CELLS[cell]
    x = M.window(FF.accounts(strat, risk, False)[0], "VALIDATE")
    PF.DAYS = C892.DEFAULT_DAYS
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, rules, dll, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), rules, dll, "VALIDATE").iloc[-1]) / 3
          for _ in range(200)]
    return real, float(np.median(fl)), float(np.mean(np.array(fl) > 0))


def run(pool, jobs):
    return dict(pool.map(job, jobs, chunksize=1))


def main() -> int:
    specs = [("friend", "Z", (r, lt)) for r in (900, 1300) for lt in (False, True)]
    specs += [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (kind, a, b), v in pool.map(FF.build, specs, chunksize=1):
            if kind == "own":
                FF._B[("Session", a)] = list(v.values())
            else:
                FF._B[(a, b[0], b[1])] = v
    early_trades = {c: sum(len(M.window(t, "EARLY")) for t in FF.accounts(CELLS[c][3], CELLS[c][4], False)[:CELLS[c][5]])
                    for c in CELLS}
    with mp.get_context("fork").Pool(4) as pool:
        # account count from VALIDATE cash only (known end of 2023)
        V = run(pool, [(c, lt, "VALIDATE", n, False) for c in CELLS for lt in (False, True)
                       for n in range(1, CELLS[c][5] + 1)])
        NS = {}
        for c in CELLS:
            fit = [n for n in range(1, CELLS[c][5] + 1)
                   if max(V[(c, lt, "VALIDATE", n, False)][1] for lt in (False, True)) <= 15000]
            NS[c] = max(fit) if fit else 1
        R = run(pool, [(c, lt, w, NS[c], cut) for c in CELLS for lt in (False, True) for w in WINS
                       for cut in ((False, True) if c.startswith("E") else (False,))])
    print("NEARMISS9: fixed near-miss cells, worse of on-time and 1 min late; net $/yr after FX, CrossTrade ($588/yr),\n"
          "repo commission $1.24/micro; N = largest account count with 2021-23 cash <= $15,000; cash = max over the 4 windows\n")
    print(f"{'cell':<34}{'N':>3}{'2010-15':>10}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}  verdict")
    for c, (firm, _, _, strat, risk, _) in CELLS.items():
        for cut in ((False, True) if c.startswith("E") else (False,)):
            n = NS[c]
            v = {w: min(R[(c, lt, w, n, cut)][0] for lt in (False, True)) for w in WINS}
            cash = max(R[(c, lt, w, n, cut)][1] for lt in (False, True) for w in ("EARLY", "VALIDATE", "HOLDOUT"))
            rest = v["VALIDATE"] >= 0 and v["HOLDOUT"] >= 3000 and cash <= 15000
            verdict = "PASS" if rest and v["EARLY"] >= 0 else "FAIL"
            if early_trades[c] < 100:     # prereg (F1) + addendum A (all cells): too few 2010-15 trades to judge
                verdict = "UNJUDGED" if rest else "FAIL"
            label = f"{c} {firm} {strat} ${risk:,}" + (" news-cut" if cut else "")
            print(f"{label:<34}{n:>3}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}  {verdict}")
    print("\n2010-15 trades (on-time, first N accounts): " + ", ".join(f"{c} {early_trades[c]}" for c in CELLS))
    for c in CELLS:
        real, med, pos = coin(c)
        print(f"  coin flip {c} (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
