"""CFDNEW Addendum A (docs/PREREG_CFDNEW_20261216.md): OFP on its own rules (1% Rule products vs Instant Plus),
random brackets (structure) and N1/N2/N3, fees $300-$2,000 (breakeven), risk/L chosen on 2016-20.

    uv run python -m scripts.cfdnew_ofp_20261216 | tee docs/jx_runs/cfdnew_ofp_20261216.txt
"""
from __future__ import annotations

import multiprocessing as mp
import sys

import numpy as np

import scripts.cfdnew_20261216 as C

M, P = C.M, C.P
WS = ("SEARCH", "VALIDATE", "HOLDOUT")
FEES = (300.0, 600.0, 1000.0, 1500.0, 2000.0)
SIZE, LEV = 100_000, 20
PRODS = {"OFP-R (1% Rule, 5% overall)": (.05, True), "OFP-PLUS (no risk limit, 6% overall)": (.06, False)}


def rules(prod, fee):
    ml, _ = PRODS[prod]
    return C.inst(ml, .03, None, .80, fee, 28.0)


def rule1(t, on):
    if on:
        t = t.copy()
        t.loc[t.mae_usd.to_numpy() >= 0.01 * SIZE, "mae_usd"] = 1e12
    return t


def series2(t, prod):
    """daily series at fee 0 and 1000 per window: any fee is s0 + f/1000*(s1-s0) exactly."""
    out = {}
    for w in WS:
        try:
            s0 = M.series(t, rules(prod, 0.0), None, w)
            s1 = M.series(t, rules(prod, 1000.0), None, w)
        except (ValueError, AttributeError, IndexError):
            s0 = s1 = None
        out[w] = (s0, s1)
    return out


def stat(ss, w, fee):
    s0, s1 = ss[w]
    if s0 is None:
        return 0.0, 0.0
    s = s0 + fee / 1000.0 * (s1 - s0)
    _, yr, cash = M.pstats(s, w)
    return (yr * (1 - C.S.FX) if yr > 0 else yr), cash


def rnd_cell(args):
    seed, s_pts, k, rk, pts, prod = args
    b = C.base(C.random_rows(seed, s_pts, k))
    t = C.book(b, lambda x: np.full(len(x), rk * SIZE / (s_pts * 2.0)), SIZE, LEV, pts, 0.0)
    ss = series2(rule1(t, PRODS[prod][1]), prod)
    return args, {f: {w: stat(ss, w, f) for w in WS} for f in FEES}


def n_cell(args):
    name, L, pts, prod = args
    t = C.book(C._S2[name], lambda x: L * SIZE / (x.entry_price.to_numpy() * 2.0), SIZE, LEV, pts, C.SWAP)
    ss = series2(rule1(t, PRODS[prod][1]), prod)
    return args, {f: {w: stat(ss, w, f) for w in WS} for f in FEES}



def judge(R, keys, c2key, nbkeys, fee, own_ok=True):
    def cash(k):
        return max(R[k][fee][w][1] for w in WS)
    ok_ks = [k for k in keys if R[k][fee]["SEARCH"][0] >= 0]
    if not ok_ks:
        return None
    k = max(ok_ks, key=lambda k: R[k][fee]["SEARCH"][0] / cash(k) if cash(k) > 0 else -1e9)
    o = R[k][fee]
    c = cash(k)
    h = o["HOLDOUT"][0]
    roi = h / c if c > 0 else float("nan")
    c2 = R[c2key(k)][fee]["HOLDOUT"][0]
    nb = [R[n][fee]["HOLDOUT"][0] for n in nbkeys(k) if n in R]
    ok = (o["VALIDATE"][0] >= 0 and h >= 3000 and roi >= P.TOPSTEP_ROI and c2 > 0 and all(v > 0 for v in nb) and own_ok)
    return k, o, c, roi, c2, all(v > 0 for v in nb), ok


def main() -> int:
    C.init()
    for n in ("N1", "N2", "N3"):
        C._S2[n] = C.base(C.strat_rows(n))
    print("CFDNEW OFP: own rules, 100K, one account, 80% split, payouts on 28-day reviews (Addendum B) or every 28 days (A), index 1:20.\n"
          "1% Rule = breach when a trade's floating loss reaches 1% of size. Risk/L chosen on 2016-20 per fee.\n")
    # random brackets: aggregate seed medians
    risks = {p: ((.0025, .005, .0075) if on else (.005, .01, .02)) for p, (_, on) in PRODS.items()}
    jobs = [(seed, s, k, rk, pts, p) for p in PRODS for seed in range(1, 21) for s in (15, 30, 60) for k in (1, 2, 4)
            for rk in risks[p] for pts in (1.5, 3.0)]
    with mp.get_context("fork").Pool(4) as pool:
        raw = dict(pool.imap_unordered(rnd_cell, jobs, chunksize=2))
    R = {}
    for (seed, s, k, rk, pts, p), v in raw.items():
        R.setdefault((p, s, k, rk, pts), []).append(v)
    RM = {key: {f: {w: (float(np.median([x[f][w][0] for x in vs])), float(np.median([x[f][w][1] for x in vs])))
                    for w in WS} for f in FEES} for key, vs in R.items()}
    hdr = f"{'fee':>6}{'cell':>22}{'16-20':>9}{'21-23':>9}{'24-26':>9}{'cash':>8}{'ROI':>6}{'2x cost':>9}{'nbrs':>6}  verdict"
    print("RANDOM BRACKETS (zero edge; median of 20 seeds):")
    for p in PRODS:
        print(f"\n{p}\n{hdr}")
        for f in FEES:
            keys = [k for k in RM if k[0] == p and k[4] == 1.5]
            rs = risks[p]
            res = judge(RM, keys, lambda k: (*k[:4], 3.0),
                        lambda k: [(*k[:3], rs[j], 1.5) for j in (rs.index(k[3]) - 1, rs.index(k[3]) + 1) if 0 <= j < len(rs)], f)
            if res is None:
                print(f"{f:>6,.0f}   no cell with 2016-20 >= 0  KILL")
                continue
            k, o, c, roi, c2, nb, ok = res
            print(f"{f:>6,.0f}{f'S={k[1]} k={k[2]} {k[3]:.2%}':>22}{o['SEARCH'][0]:>9,.0f}{o['VALIDATE'][0]:>9,.0f}"
                  f"{o['HOLDOUT'][0]:>9,.0f}{c:>8,.0f}{roi:>6.0%}{c2:>9,.0f}{'ok' if nb else 'no':>6}  {'PASS' if ok else 'fail'}")
    own = {"N1": False, "N2": False, "N3": True}   # Stage 2 own-capital check (cfdnew_20261216.txt)
    jobs = [(n, L, pts, p) for n in C._S2 for L in C.LS for pts in (1.5, 3.0) for p in PRODS]
    with mp.get_context("fork").Pool(4) as pool:
        RN = dict(pool.map(n_cell, jobs, chunksize=2))
    print("\nN1/N2/N3 (swap 7%/yr; own-capital edge required: only N3 has one):")
    for p in PRODS:
        print(f"\n{p}\n{'strat':<6}{hdr}")
        for n in C._S2:
            for f in FEES:
                keys = [k for k in RN if k[0] == n and k[3] == p and k[2] == 1.5]
                LS = C.LS
                res = judge(RN, keys, lambda k: (k[0], k[1], 3.0, k[3]),
                            lambda k: [(k[0], LS[j], 1.5, k[3]) for j in (LS.index(k[1]) - 1, LS.index(k[1]) + 1) if 0 <= j < len(LS)],
                            f, own[n])
                if res is None:
                    print(f"{n:<6}{f:>6,.0f}   no L with 2016-20 >= 0  KILL")
                    continue
                k, o, c, roi, c2, nb, ok = res
                print(f"{n:<6}{f:>6,.0f}{f'L={k[1]}':>22}{o['SEARCH'][0]:>9,.0f}{o['VALIDATE'][0]:>9,.0f}{o['HOLDOUT'][0]:>9,.0f}"
                      f"{c:>8,.0f}{roi:>6.0%}{c2:>9,.0f}{'ok' if nb else 'no':>6}  {'PASS' if ok else 'fail'}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
