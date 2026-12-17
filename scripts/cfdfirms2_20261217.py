"""CFDFIRMS2 (docs/PREREG_CFDFIRMS2_20261217.md): price the new CFD firms (TTT, SpiceProp, FTM, IC Funded).

Same engine and setting rule as CFDBEST Addendum A (each program picks its steadiest of the 650 settings on 2016-23).

    VMODE=run uv run python -m scripts.cfdfirms2_20261217
    VMODE=rerun ...      # re-run of the passes from the saved choice
"""
from __future__ import annotations

import multiprocessing as mp
import os

import numpy as np
import pandas as pd

import scripts.cfdbest_20261217 as B
import scripts.cfdverify_replay_20261217 as R

_ev, _fu = R._ev, R._fu
CELL = ("OD0950", 20, 6, 955)          # placeholder: the setting comes from the steady choice
NEW = {
    "TTT Markets 2-Step": (dict(fee=499.0, evals=[_ev(.08, .04, .08), _ev(.05, .04, .08)],
                                funded=_fu(.04, .08, ("every", 14), split=.8, split_first=.7, refund_n=1)), 20, CELL, .01),
    "SpiceProp 2-Step": (dict(fee=549.0, evals=[_ev(.075, .055, .11), _ev(.05, .045, .11)],
                              funded=_fu(.045, .11, ("every", 14), split=.8, refund_n=1, qd_need=4, qd_pct=.005,
                                         cons=.30, min_pay=.001)), 20, CELL, .01),
    "FTM 2-Step": (dict(fee=998.0, evals=[_ev(.08, .04, .10), _ev(.05, .04, .10)],
                        funded=_fu(.04, .10, ("every", 14), split=.7)), 20, CELL, .01),
    "IC Funded 2-Step Pro": (dict(fee=499.0, evals=[_ev(.10, .05, .10, 3), _ev(.05, .05, .10, 3)],
                                  funded=_fu(.05, .10, ("every", 14), split=.8, refund_n=3, qd_need=3, qd_pct=1e-9)),
                             20, CELL, .01),
}
CONTEXT = {  # context rows, not gating
    "FTM 2-Step at $399": ("FTM 2-Step", dict(fee=399.0)),
    "TTT funded floor trails, locks at start": ("TTT Markets 2-Step", "trail"),
}
CHOICE_FILE = "docs/jx_runs/cfdfirms2_choice.txt"


def _steady(args):
    fam, f, k = args
    st, arrs, M = B._G["st"], B._G["arrs"], B._G["M"]
    trs = B.size(B.walk(st.get(fam, []), arrs, M, f, k))
    return fam, f, k, {n: [R.run_program(trs[n], R.PROGRAMS[n][0], lo, hi)[0] for lo, hi in B.YRS.values()] for n in NEW}


def install():
    B.setup_rules()
    R.PROGRAMS.update(NEW)
    # book_line needs a book name; add each new program as a one-account book
    for n in NEW:
        R.BOOKS[n] = {n: 1}


def run():
    install()
    nq = B.bars("NQ", "2015-01-01", "2026-10-29")
    c = B.mcache(nq)
    base = B.baseline(nq, dict(R.WIN))
    print(f"check: CFDSCALE baseline book 2024-26 {base['24-26'][0]:,.0f} (must be 140,709 with the engine additions)\n")
    B._G.update(st=c["st"], arrs=c["arrs"], M=c["M"])
    jobs = [(fam, f, k) for fam in B.FAMS for f in B.FS for k in B.KS]
    with mp.get_context("fork").Pool(int(os.environ.get("NPROC", os.cpu_count() or 4))) as p:
        rows = p.map(_steady, jobs, chunksize=4)
    choice = {}
    print("Steady choice per new program (mean of 3 worst calendar years 2016-23):")
    for n in NEW:
        sc = {(fam, f, k): (np.mean(sorted(v[n])[:3]), np.mean(v[n])) for fam, f, k, v in rows}
        best = max(sc, key=lambda x: sc[x])
        choice[n] = best
        print(f"  {n:24s} {best[0][0]}{best[0][1]} f {best[1]} k {best[2]}  worst-3 {sc[best][0]:>8,.0f}  8-yr {sc[best][1]:>8,.0f}")
    with open(CHOICE_FILE, "w") as fh:
        for n, (fk, f, k) in choice.items():
            fh.write(f"{n}|{fk[0]}|{fk[1]}|{f}|{k}\n")
    judge(choice, c)


def one(c, n, choice, wins, cost_mult=1.0):
    fk, f, k = choice[n]
    trs = B.mixed(c, {n: choice[n]}, cost_mult)
    R.WINS_NOW = dict(wins)
    return {w: R.run_program(trs[n], R.PROGRAMS[n][0], lo, hi) for w, (lo, hi) in wins.items()}


def judge(choice, c):
    wins = dict(R.WIN)
    print("\nPer account, $/yr after split, refunds and FX (16-20 / 21-23 / 24-26); cash; buys/pays per yr 24-26; never-used NQ 13-15")
    nq13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    passes = []
    for n in NEW:
        r = one(c, n, choice, wins)
        r2 = one(c, n, choice, wins, 2.0)
        o = one(nq13, n, choice, {"13-15": ("2013-01-01", "2016-01-01")})["13-15"]
        yrs = (pd.Timestamp(wins["24-26"][1]) - pd.Timestamp(wins["24-26"][0])).days / 365.25
        ok = r["24-26"][0] >= 10_000 and r["16-20"][0] >= 0 and o[0] >= 0 and r2["24-26"][0] > 0
        if ok:
            passes.append(n)
        print(f"  {n:24s} " + " / ".join(f"{r[w][0]:>8,.0f}" for w in wins) + f"  cash {r['24-26'][1]:>6,.0f}"
              f"  buys {r['24-26'][2] / yrs:4.1f} pays {r['24-26'][3] / yrs:4.1f}  | 2x cost {r2['24-26'][0]:>8,.0f}"
              f"  | NQ13-15 {o[0]:>8,.0f}  -> {'PASS' if ok else 'FAIL'}")
    # context rows
    for label, (n, mod) in CONTEXT.items():
        P = R.PROGRAMS[n]
        if mod == "trail":
            Rr = dict(P[0], funded=dict(P[0]["funded"], trail=True, lock=0.0))
        else:
            Rr = dict(P[0], **mod)
        R.PROGRAMS[n] = (Rr, P[1], P[2], P[3])
        r = one(c, n, choice, wins)
        R.PROGRAMS[n] = P
        print(f"  context: {label:32s} " + " / ".join(f"{r[w][0]:>8,.0f}" for w in wins))
    # book with the steady $15K book + each pass
    steady = {}
    for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
        n, fam, T, f, k = line.strip().split("|")
        steady[n] = ((fam, int(T)), float(f), int(k))
    allc = dict(steady, **{n: choice[n] for n in passes})
    R.BOOKS["steady+new"] = dict(R.BOOKS["$15K book"], **{n: 1 for n in passes})
    R.WINS_NOW = dict(wins)
    trs = B.mixed(c, allc)
    res = {n: {w: R.run_program(trs[n], R.PROGRAMS[n][0], lo, hi) for w, (lo, hi) in wins.items()} for n in allc}
    a = {w: R.book_line(res, "$15K book", w) for w in wins}
    b = {w: R.book_line(res, "steady+new", w) for w in wins}
    print(f"\nsteady $15K book            " + " / ".join(f"{a[w][0]:>9,.0f}" for w in wins) + f"  cash {a['24-26'][1]:,.0f}")
    print(f"steady book + {len(passes)} new pass(es) " + " / ".join(f"{b[w][0]:>9,.0f}" for w in wins) + f"  cash {b['24-26'][1]:,.0f}"
          f"  (added: {', '.join(passes) or 'none'})")


def rerun():
    install()
    choice = {}
    for line in open(CHOICE_FILE):
        n, fam, T, f, k = line.strip().split("|")
        choice[n] = ((fam, int(T)), float(f), int(k))
    print("RE-RUN from the saved choice")
    judge(choice, B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29")))


if __name__ == "__main__":
    {"run": run, "rerun": rerun}[os.environ.get("VMODE", "run")]()
