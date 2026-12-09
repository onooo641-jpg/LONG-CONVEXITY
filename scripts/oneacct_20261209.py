"""ONEACCT: each shortlisted firm on ONE account (docs/PREREG_ONEACCT_20261209.md).

    uv run python -m scripts.oneacct_20261209 ff   # Lucid, Topstep, DayTraders (firmfit model)
    uv run python -m scripts.oneacct_20261209 nm   # Elevate X, FTMO Pro (nearmiss9 model)
"""
from __future__ import annotations

import multiprocessing as mp
import sys

MODE = sys.argv[1] if len(sys.argv) > 1 else "ff"
if MODE == "nm":
    import scripts.nearmiss9_20261209 as NM
    FF = NM.FF
    CELLS = {"Elevate X": ("Z", 1300, "E1"), "FTMO Pro": ("Session", 900, "F1")}
else:
    import scripts.firmfit_20261208 as FF
    NM = None
    CELLS = {"Lucid": ("W", 1300, None), "Topstep": ("Session", 1300, None), "DayTraders $99": ("Z", 900, None)}
M = FF.M
WINS = ("VALIDATE", "HOLDOUT")


def one(firm, book, w):
    if NM is None:
        return FF.price(firm, [book], w)
    _, rules, dll, _, _, _ = NM.CELLS[CELLS[firm][2]]
    return NM.price([book], w, 1, rules, dll)


def job(args):
    firm, late, w = args
    strat, risk, _ = CELLS[firm]
    accts = FF.accounts(strat, risk, late)
    if strat == "Session":          # one account: the stream with the best 2021-23 result (knowable at 2024-01)
        book = max(accts, key=lambda t: one(firm, t, "VALIDATE")[0])
    else:
        book = accts[0]
    return args, one(firm, book, w)


def main() -> int:
    need = {(s, r) for s, r, _ in CELLS.values()}
    specs = [("friend", s, (r, lt)) for s, r in need if s != "Session" for lt in (False, True)]
    if any(s == "Session" for s, _ in need):
        specs += [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (kind, a, b), v in pool.map(FF.build, specs, chunksize=1):
            if kind == "own":
                FF._B[("Session", a)] = list(v.values())
            else:
                FF._B[(a, b[0], b[1])] = v
    jobs = [(f, lt, w) for f in CELLS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print(f"ONEACCT ({MODE}): one account per firm, worse of on-time/late, cash = max over 2021-23 and 2024-26")
    print(f"  {'firm':<16}{'cell':<16}{'2021-23':>10}{'2024-26':>10}{'cash':>10}{'ROI':>8}")
    for f, (s, r, _) in CELLS.items():
        v = {w: min(R[(f, False, w)][0], R[(f, True, w)][0]) for w in WINS}
        cash = max(R[(f, lt, w)][1] for lt in (False, True) for w in WINS)
        roi = v["HOLDOUT"] / cash if cash > 0 else float("nan")
        print(f"  {f:<16}{s + ' $' + format(r, ','):<16}{v['VALIDATE']:>10,.0f}{v['HOLDOUT']:>10,.0f}{cash:>10,.0f}{roi:>8.0%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
