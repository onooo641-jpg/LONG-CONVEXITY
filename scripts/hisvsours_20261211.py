# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""HISVSOURS: Z $900 at Topstep (the friend's setup) vs Z $1,300 at Lucid (Jx's plan), one account each
(docs/PREREG_HISVSOURS_20261211.md).

    uv run python -m scripts.hisvsours_20261211
"""
from __future__ import annotations

import multiprocessing as mp

import scripts.firmfit_20261208 as FF
from ict import data as D

P877, C875, M = FF.P877, FF.C875, FF.M
_DEFAULT_BARS = C875._bars
M.WIN["EARLY"] = ("2010-06-07", "2016-01-01")
WINS = ("EARLY", "SEARCH", "VALIDATE", "HOLDOUT")
import sys

CELLS = {"HIS": ("Topstep", 900), "TS1300": ("Topstep", 1300), "LU900": ("Lucid", 900), "OURS": ("Lucid", 1300)}
if "--his500" in sys.argv:   # addendum A: his forward log's ~$500 risk, 2016-26 windows only
    CELLS = {"HIS500": ("Topstep", 500)}
    WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
_B: dict = {}


def build(args):
    risk, late, allyears = args
    bars = D.load("1m") if allyears else _DEFAULT_BARS()
    return args, C875._book(bars, {}, float(risk), late)


def job(args):
    c, late, w = args
    firm, risk = CELLS[c]
    if w == "EARLY":
        M.LO = "2010-06-07"
    return args, FF.price(firm, [_B[(risk, late, w == "EARLY")]], w)


def main() -> int:
    risks = sorted({r for _, r in CELLS.values()})
    specs = [(r, lt, a) for r in risks for lt in (False, True) for a in (False, True) if a is False or "EARLY" in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        _B.update(pool.map(build, specs, chunksize=1))
    jobs = [(c, lt, w) for c in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(c, w): min(R[(c, False, w)][0], R[(c, True, w)][0]) for c in CELLS for w in WINS}
    cash = {c: max(R[(c, lt, w)][1] for lt in (False, True) for w in ("SEARCH", "VALIDATE", "HOLDOUT")) for c in CELLS}
    print("HISVSOURS: Z, ONE 50K account, $/yr after FX and platform fee (Topstep API $174 / CrossTrade $588), "
          "worse of on-time / 1 min late; 2010-15 = information\n")
    print(f"  {'cell':<8}{'firm':<9}{'risk':>6}" + "".join(f"{w:>11}" for w in WINS) + f"{'worst cash':>12}")
    for c, (firm, risk) in CELLS.items():
        print(f"  {c:<8}{firm:<9}{risk:>6,}" + "".join(f"{V[(c, w)]:>11,.0f}" for w in WINS) + f"{cash[c]:>12,.0f}")
    if "OURS" not in CELLS:
        return 0
    print(f"\n  {'OURS-HIS':<23}" + "".join(f"{V[('OURS', w)] - V[('HIS', w)]:>+11,.0f}" for w in WINS))
    print(f"  {'risk effect TS1300-HIS':<23}" + "".join(f"{V[('TS1300', w)] - V[('HIS', w)]:>+11,.0f}" for w in WINS))
    print(f"  {'firm effect LU900-HIS':<23}" + "".join(f"{V[('LU900', w)] - V[('HIS', w)]:>+11,.0f}" for w in WINS))
    ok = [round(V[("OURS", w)]) for w in ("SEARCH", "VALIDATE", "HOLDOUT")] == [1325, 2981, 5794]
    print(f"\n  OURS reproduces ZLEVERS R1300: {'YES' if ok else 'NO (run void)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
