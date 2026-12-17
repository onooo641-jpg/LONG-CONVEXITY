"""CFDDEEP Stage 2 (docs/PREREG_CFDDEEP_20261217.md): config search per CFD program.

    uv run python -m scripts.cfddeep_20261217 | tee docs/jx_runs/cfddeep_20261217.txt
"""
from __future__ import annotations

import itertools as it
import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

import scripts.cfdnew_indep_20261216 as G
import scripts.tfw_price_20261216 as T

C = T.C
WIN = T.WIN
RULES = ("OD0945", "OD1000", "OD1030", "OD1100", "PD0945", "ODF1000")
SS = (20, 30, 45, 60, 90, 120)
KS = (1, 2, 3, 4, 6)
FLATS = (720, 955)
R_CAP1 = (.0025, .005, .0075, .009)
R_FREE = (.005, .0075, .01, .015, .02, .03)
YRS = {w: (pd.Timestamp(b) - pd.Timestamp(a)).days / 365.25 for w, (a, b) in WIN.items()}


def tfw(size, fee):
    def run(t, lo, hi, cm=1.0):
        y, dip, *_ = T.sim(t, size, fee, lo, hi, "lock", "pessimistic", cm)
        return y, dip
    return run


def ofp(name):
    fee, floor, daily, cons, mindays, minw, *_ = G.CASES[name]

    def run(t, lo, hi, cm=1.0):
        if cm != 1.0:
            t = t.assign(net_pnl=t.net_pnl - (cm - 1.0) * (t.gross_pnl - t.net_pnl))
        y, dip, *_ = G.indep(t, fee, floor, daily, cons, mindays, minw, lo, hi)
        return y, dip
    return run


# program -> (size, leverage, risk grid, {fee label: runner}); first runner is the judged (list) fee
PROGS = {
    "TFW Rapid PRO 100K": (100_000, 10, R_CAP1, {"list $1,133": tfw(100_000, 1133.0), "code $679": tfw(100_000, 679.0)}),
    "TFW Rapid PRO 50K": (50_000, 10, R_CAP1, {"list $733": tfw(50_000, 733.0), "code $439": tfw(50_000, 439.0)}),
    "OFP Classic 100K": (100_000, 20, R_FREE, {"$335": ofp("Classic $335")}),
    "OFP Plus 100K": (100_000, 20, R_FREE, {"$670": ofp("Plus $670")}),
}


def rows(rule, S, k, flat):
    ts, hi, lo, cl, td, mn = C._A
    op = C.bars().open.to_numpy()
    out, prev = [], None
    tmin = {"OD0945": 585, "OD1000": 600, "OD1030": 630, "OD1100": 660, "PD0945": 585, "ODF1000": 600}[rule]
    for d, (a, z) in C._DAYS.items():
        m = mn[a:z]
        o930 = np.nonzero((m >= 570) & (m < 1080))[0]   # RTH only (evening session bars have m >= 1080)
        rth_end = np.nonzero(m <= 955)[0]
        ends = np.nonzero(m <= flat)[0]
        if len(o930) == 0 or len(rth_end) == 0 or len(ends) == 0:
            prev = None
            continue
        i930 = a + o930[0]
        today = (op[i930], cl[a + rth_end[-1]])
        ei_c = np.nonzero((m >= tmin) & (m < 1080))[0]
        last = a + ends[-1]
        if len(ei_c) == 0:
            prev = today
            continue
        ei = a + ei_c[0]
        if rule == "ODF1000":
            dr = -np.sign(cl[ei] - op[i930])
        elif rule.startswith("OD"):
            dr = np.sign(cl[ei] - op[i930])
        else:
            dr = np.sign(prev[1] - prev[0]) if prev is not None else 0
        prev = today
        if dr == 0 or ei >= last:
            continue
        e = cl[ei]
        stop, tgt = e - dr * S, e + dr * k * S
        h, l = hi[ei + 1:last + 1], lo[ei + 1:last + 1]
        hs = np.nonzero((l <= stop) if dr > 0 else (h >= stop))[0]
        ht = np.nonzero((h >= tgt) if dr > 0 else (l <= tgt))[0]
        fs = hs[0] if len(hs) else 10**9
        ft = ht[0] if len(ht) else 10**9
        if fs == 10**9 and ft == 10**9:
            out.append((ei, last, int(dr), np.nan))
        elif fs <= ft:
            out.append((ei, ei + 1 + fs, int(dr), stop))
        else:
            out.append((ei, ei + 1 + ft, int(dr), tgt))
    return out


def trades(b, size, lev, rk, S, cost=G.PTS):
    return C.book(b, lambda x: np.full(len(x), rk * size / (S * 2.0)), size, lev, cost, 0.0)


_B = {}


def job(cell):
    rule, S, k, flat = cell
    b = C.base(rows(rule, S, k, flat))
    out = {}
    for p, (size, lev, risks, runs) in PROGS.items():
        run = next(iter(runs.values()))
        for rk in risks:
            t = trades(b, size, lev, rk, S)
            out[(p, rk)] = {w: run(t, lo, hi) for w, (lo, hi) in WIN.items()}
    return cell, out


def init_worker():
    C.init()


def main() -> int:
    cells = list(it.product(RULES, SS, KS, FLATS))
    with mp.Pool(initializer=init_worker) as pool:
        res = dict(pool.map(job, cells, chunksize=2))
    C.init()
    print("CFDDEEP Stage 2: config search per CFD program (docs/PREREG_CFDDEEP_20261217.md).")
    print("Per account, $/yr after fees and 80% split, FX 1.5%; chosen on mean(2016-20, 2021-23) with both >= 0 (ODF excluded);"
          " 2024-26 read once.\n")
    for p, (size, lev, risks, runs) in PROGS.items():
        allc = [(c, rk) for c in cells for rk in risks]
        val = {(c, rk): res[c][(p, rk)] for c, rk in allc}
        sel = [(c, rk) for c, rk in allc if c[0] != "ODF1000" and val[(c, rk)]["16-20"][0] >= 0 and val[(c, rk)]["21-23"][0] >= 0]
        score = lambda x: (val[x]["16-20"][0] + val[x]["21-23"][0]) / 2
        print(f"== {p}  ({len(allc)} cells, {len(sel)} with 2016-20 and 2021-23 >= 0)")
        if not sel:
            print("  no eligible cell -> FAIL\n")
            continue
        top = sorted(sel, key=score, reverse=True)
        (rule, S, k, flat), rk = best = top[0]
        b = C.base(rows(rule, S, k, flat))
        t = trades(b, size, lev, rk, S)
        own = t.net_pnl.sum() / ((t.exit_ts.max() - t.entry_ts.min()).days / 365.25)
        lab = f"{rule} S={S} k={k} flat {flat // 60}:{flat % 60:02d} risk {rk:.2%}"
        print(f"  chosen: {lab}   ({len(t)} trades, own capital ${own:,.0f}/yr 2016-26)")
        print(f"  {'fee':<12}{'cost':>5}{'16-20':>9}{'21-23':>9}{'24-26':>9}{'cash':>8}{'ROI':>6}")
        for fl, run in runs.items():
            for cm in (1.0, 2.0):
                r = {w: run(t, lo, hi, cm) for w, (lo, hi) in WIN.items()}
                y, dip = r["24-26"]
                print(f"  {fl:<12}{cm:>4.0f}x" + "".join(f"{r[w][0]:>9,.0f}" for w in WIN)
                      + f"{dip:>8,.0f}{(y / dip if dip else 0):>6.0%}")
                if fl == next(iter(runs)) and cm == 1.0:
                    j = r
                if fl == next(iter(runs)) and cm == 2.0:
                    j2 = r
        si, ki, ri = SS.index(S), KS.index(k), risks.index(rk)
        nb = []
        for dS, dk, dr in it.product((-1, 0, 1), repeat=3):
            if (dS, dk, dr) == (0, 0, 0):
                continue
            a, b2, c2 = si + dS, ki + dk, ri + dr
            if 0 <= a < len(SS) and 0 <= b2 < len(KS) and 0 <= c2 < len(risks):
                nb.append(val[((rule, SS[a], KS[b2], flat), risks[c2])]["24-26"][0])
        nbm = float(np.median(nb))
        y, dip = j["24-26"]
        ok = j["21-23"][0] >= 0 and y >= 3000 and dip > 0 and y / dip >= .49 and j2["24-26"][0] > 0 and nbm > 0
        hair = float(np.median([val[x]["24-26"][0] for x in top[:20]]))
        ceil = max(allc, key=lambda x: val[x]["24-26"][0])
        print(f"  neighbours ({len(nb)}) median 2024-26: ${nbm:,.0f}; top-20 by 2016-23, median 2024-26: ${hair:,.0f}")
        print(f"  in-sample ceiling (2024-26 best, context only): {ceil[0]} risk {ceil[1]:.2%}: ${val[ceil]['24-26'][0]:,.0f}")
        odf = max(((c, rk) for c, rk in allc if c[0] == "ODF1000"), key=score)
        print(f"  ODF control best on 2016-23: {odf[0]} risk {odf[1]:.2%}: "
              + " / ".join(f"${val[odf][w][0]:,.0f}" for w in WIN))
        print("  top 5 by 2016-23: " + "; ".join(
            f"{c[0]} S{c[1]} k{c[2]} f{c[3]} r{rk:.2%} -> 24-26 ${val[(c, rk)]['24-26'][0]:,.0f}" for c, rk in top[:5]))
        print(f"  VERDICT: {'PASS' if ok else 'fail'}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
