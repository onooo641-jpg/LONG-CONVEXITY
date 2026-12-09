"""TOPSTEPZ: Z on 5 Topstep 50K accounts, FIRMFIT method (docs/PREREG_TOPSTEPZ_20261209.md).

    uv run python -m scripts.topstepz_20261209 | tee docs/jx_runs/topstepz_20261209.txt
"""
from __future__ import annotations

import multiprocessing as mp

import pandas as pd

import scripts.firmfit_20261208 as FF
from ict import data as D

P877, C892, C875, M, PF = FF.P877, FF.C892, FF.C875, FF.M, FF.PF
C875._bars = lambda: D.load("1m")          # all years, so 2010-15 can be shown (information)
M.LO = "2010-06-07"
M.WIN["EARLY"] = ("2010-06-07", "2016-01-01")
WINS = ("EARLY", "SEARCH", "VALIDATE", "HOLDOUT")
RISKS = (900, 1300)


def price(accts, w):
    lo, hi = M.WIN[w]
    PF.DAYS = pd.date_range(lo, hi, freq="D", tz="UTC") if w == "EARLY" else C892.DEFAULT_DAYS
    s = None
    for t in accts:
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(t, C892.TS_RULES, None, w)
        except (AttributeError, ValueError):
            continue
        s = x if s is None else s.add(x, fill_value=0.0)
    if s is None:
        return 0.0, 0.0
    _, yr, cash = M.pstats(s.ffill().fillna(0.0), w)
    return P877.fx(yr) - C892.API_YR, cash


def job(args):
    risk, late, w = args
    return args, price(FF.accounts("Z", risk, late), w)


def main() -> int:
    specs = [("friend", "Z", (r, lt)) for r in RISKS for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (_, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    with mp.get_context("fork").Pool(4) as pool:     # fork after the books exist
        R = dict(pool.map(job, [(r, lt, w) for r in RISKS for lt in (False, True) for w in WINS], chunksize=1))
    print("TOPSTEPZ: Z on 5 Topstep 50K (Consistency path), corrected engine, worse of on-time and 1 min late;\n"
          f"net $/yr after FX and Topstep API (${C892.API_YR:,.0f}/yr); max cash over 2021-26. 2010-15 = information\n")
    print(f"{'strategy':<12}{'2010-15':>10}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    worst = {}
    for r in RISKS:
        v = {w: min(R[(r, False, w)][0], R[(r, True, w)][0]) for w in WINS}
        cash = max(R[(r, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
        worst[r] = (v, cash)
        print(f"{'Z $' + format(r, ','):<12}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
    best = max(RISKS, key=lambda r: worst[r][0]["VALIDATE"])
    v, cash = worst[best]
    ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
    print(f"Choice by 2021-23 (worse-of): Z ${best:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 ${v['HOLDOUT']:,.0f}, "
          f"cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'} (verdict)")
    real, med, pos = FF.coin("Topstep", "Z", best)
    print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
