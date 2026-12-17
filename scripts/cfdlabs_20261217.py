"""CFDLABS (docs/PREREG_CFDLABS_20261217.md): FundingPips 1 Step Labs (1:20 on Master) in the CFD book."""
from __future__ import annotations

import multiprocessing as mp
import os

import numpy as np

import scripts.cfdbest_20261217 as B
import scripts.cfdverify_replay_20261217 as R

LABS = "FundingPips 1 Step Labs"
K = R.K
YW = {str(y): (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else "2026-10-29") for y in range(2016, 2027)}
TRAIN = [str(y) for y in range(2016, 2024)]
RISKS = (.004, .005, .006, .0075)
FEES = (99.0, 300.0, 500.0)
ORIG_RUN = R.run_program
_G = {}


def labs_rules(fee):
    ph = dict(target=.05, daily=.01, dd=.03, trail=True, lock=0.0, min_days=0)
    fu = dict(daily=.01, dd=.03, trail=True, lock=0.0, mode=("labs",), split=.85)
    return dict(fee=fee, evals=[ph], funded=fu, labs=True)


def run_labs(trades, Rr, lo, hi):
    lo64, hi64 = np.datetime64(lo, "ns"), np.datetime64(hi, "ns")
    F = Rr["funded"]
    cash = [(lo64, -Rr["fee"])]
    a = R.Account(Rr)
    bought, paid = 1, 0
    for t in trades:
        ent, ex = t["ent"], t["ex"]
        if ent < lo64 or ent >= hi64:
            continue
        P = a.phases[a.ph]
        a.peak = max(a.peak, a.bal + t["mfe"])
        a.check_lock(P)
        if a.bal - t["mae"] <= a.floor(P) or t["mae"] + t["cost"] >= P["daily"] * K:
            cash.append((ex, -Rr["fee"]))
            bought += 1
            a.reset()
            continue
        nv = t["net"]
        a.bal += nv
        a.peak = max(a.peak, a.bal)
        a.check_lock(P)
        if not a.funded:
            if a.bal >= P["target"] * K:
                a.ph += 1
                a.bal, a.peak, a.locked = 0., 0., False
            continue
        if nv >= 200 and a.bal >= .03 * K:
            cash.append((ex, F["split"] * 1000.0))
            a.bal -= 1000.0
            paid += 1
    return R.summarise(cash, lo, hi) + (bought, paid, cash)


def run_any(trades, Rr, lo, hi):
    return run_labs(trades, Rr, lo, hi) if Rr.get("labs") else ORIG_RUN(trades, Rr, lo, hi)


R.run_program = run_any


def _cell(args):
    fam, f, k, risk = args
    R.PROGRAMS = {LABS: (labs_rules(500.0), 20, None, risk)}
    _, res = B.book(B.size(B.walk(_G["st"].get(fam, []), _G["arrs"], _G["M"], f, k)), YW, "labs1")
    return (fam, f, k, risk), [res[LABS][y][0] for y in TRAIN]


def main():
    B.setup_rules()
    R.BOOKS["labs1"] = {LABS: 1}
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    _G.update(st=c["st"], arrs=c["arrs"], M=c["M"])
    base_programs = dict(R.PROGRAMS)
    jobs = [(fam, f, k, r) for fam in B.FAMS for f in B.FS for k in B.KS for r in RISKS]
    with mp.get_context("fork").Pool(int(os.environ.get("NPROC", os.cpu_count() or 4))) as pool:
        rows = dict(pool.map(_cell, jobs, chunksize=8))
    sc = {cell: (np.mean(sorted(v)[:3]), np.mean(v)) for cell, v in rows.items()}
    best = max(sc, key=lambda x: sc[x])
    fam, f, k, risk = best
    print(f"CFDLABS: chosen on 2016-23 (fee $500): {fam[0]}{fam[1]} f {f} k {k} risk {risk:.2%}  worst-3 {sc[best][0]:,.0f}  "
          f"mean {sc[best][1]:,.0f}")
    for r in RISKS:
        b2 = max((x for x in sc if x[3] == r), key=lambda x: sc[x])
        print(f"  best at risk {r:.2%}: {b2[0][0]}{b2[0][1]} f {b2[1]} k {b2[2]}  worst-3 {sc[b2][0]:,.0f} mean {sc[b2][1]:,.0f}")
    choice = {}
    for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
        n, fm, T, ff, kk = line.strip().split("|")
        choice[n] = ((fm, int(T)), float(ff), int(kk))
    allw = {**R.WIN, **YW}
    walked_labs = B.walk(c["st"].get(fam, []), c["arrs"], c["M"], f, k)
    print("\nOne Labs account, chosen setting ($/yr 16-20 / 21-23 / 24-26, cash 24-26):")
    labs_res = {}
    for fee in FEES:
        R.PROGRAMS = {LABS: (labs_rules(fee), 20, None, risk)}
        _, res = B.book(B.size(walked_labs), allw, "labs1")
        labs_res[fee] = res[LABS]
        print(f"  fee ${fee:>5,.0f}: " + " / ".join(f"{res[LABS][w][0]:>9,.0f}" for w in R.WIN)
              + f"  cash {res[LABS]['24-26'][1]:,.0f}  accounts bought 24-26 {res[LABS]['24-26'][2]}  payouts {res[LABS]['24-26'][3]}")
    # other programs at confirmed rules
    R.PROGRAMS = dict(base_programs)
    p = R.PROGRAMS["FundingPips 1-Step Flex"]
    R.PROGRAMS["FundingPips 1-Step Flex"] = (p[0], 5, p[2], p[3])
    trs = B.mixed(c, {n: choice[n] for n in ("FundingPips 1-Step Flex", "Funded Squad 1-Step Lite", "Goat Premium 2-Step")})
    res = {n: {w: R.run_program(trs[n], R.PROGRAMS[n][0], lo, hi) for w, (lo, hi) in allw.items()} for n in trs}
    R.WINS_NOW = dict(allw)
    books = {"CURRENT FP Flex x3 + FS x2 + Goat": {"FundingPips 1-Step Flex": 3, "Funded Squad 1-Step Lite": 2, "Goat Premium 2-Step": 1},
             "(a) Labs x3 + FS x2 + Goat": {LABS: 3, "Funded Squad 1-Step Lite": 2, "Goat Premium 2-Step": 1},
             "(b) Labs x5 + FS x2 + Goat": {LABS: 5, "Funded Squad 1-Step Lite": 2, "Goat Premium 2-Step": 1},
             "Labs x5 alone": {LABS: 5}}
    out = {}
    for fee in FEES:
        res[LABS] = labs_res[fee]
        print(f"\nBooks at Labs fee ${fee:,.0f}:")
        for name, mix in books.items():
            if fee != FEES[-1] and name.startswith("CURRENT"):
                continue
            R.BOOKS["x"] = mix
            L = {w: R.book_line(res, "x", w) for w in allw}
            out[(fee, name)] = L
            print(f"  {name:34s} " + " / ".join(f"{L[w][0]:>9,.0f}" for w in R.WIN) + f"  cash 24-26 {L['24-26'][1]:>7,.0f}"
                  f"  (16-20 {L['16-20'][1]:,.0f}, 21-23 {L['21-23'][1]:,.0f})")
            print(f"  {'':34s} years " + " ".join(f"{y[2:]}:{L[y][0] / 1000:,.0f}K" for y in YW))
    cur = out[(500.0, "CURRENT FP Flex x3 + FS x2 + Goat")]["24-26"][0]
    a = out[(500.0, "(a) Labs x3 + FS x2 + Goat")]["24-26"]
    ok = a[0] >= 1.10 * cur and a[1] <= 15000
    print(f"\nVERDICT (fee $500): book (a) 24-26 {a[0]:,.0f} vs 1.10 x current {1.1 * cur:,.0f}, cash {a[1]:,.0f} -> "
          f"{'BETTER' if ok else 'current book stays'}")


if __name__ == "__main__":
    main()
