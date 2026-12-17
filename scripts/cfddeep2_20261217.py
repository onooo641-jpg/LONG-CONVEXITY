"""CFDDEEP2 (docs/PREREG_CFDDEEP2_20261217.md): ~6,900 configs per CFD program, one shared config, firm combinations.

    uv run python -m scripts.cfddeep2_20261217 | tee docs/jx_runs/cfddeep2_20261217.txt
"""
from __future__ import annotations

import itertools as it
import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

import scripts.cfddeep_20261217 as X
import scripts.cfddeep_firms_20261217 as FF
from scripts.cfddeep_firm_20261217 import FX, firm_sim

C = X.C
WIN = X.WIN
ODT = {"OD0935": 575, "OD0940": 580, "OD0945": 585, "OD0950": 590, "OD1000": 600, "OD1015": 615, "OD1030": 630, "OD1100": 660}
RULES = tuple(ODT) + ("ORB5", "ORB15", "ORB30", "PD", "ODPD", "GAPC", "GAPF", "ODF")
SS = (15, 20, 30, 45, 60, 90)
KS = (1, 1.5, 2, 3, 4, 6)
FLATS = (660, 720, 810, 955)
R_FREE = (.005, .0075, .01)
R_CAP = (.005, .0075)
# Addendum A: ThinkCapital Bolt OUT (official ToS: EAs cannot be deployed on any account); Lark OUT (no MT4/MT5/API)
PROGS = [n for n in FF.FIRMS if n not in ("FT+ 1-Step Express 100K", "ThinkCapital Bolt 100K", "Lark 1-Step Max 100K")]


def risks(n):
    return R_CAP if FF.FIRMS[n][2] is not None else R_FREE


def exit_scan(ei0, last, dr, e, S, k):
    ts, hi, lo, cl, td, mn = C._A
    stop, tgt = e - dr * S, e + dr * k * S
    h, l = hi[ei0:last + 1], lo[ei0:last + 1]
    hs = np.nonzero((l <= stop) if dr > 0 else (h >= stop))[0]
    ht = np.nonzero((h >= tgt) if dr > 0 else (l <= tgt))[0]
    fs = hs[0] if len(hs) else 10**9
    ft = ht[0] if len(ht) else 10**9
    if fs == 10**9 and ft == 10**9:
        return last, np.nan
    if fs <= ft:
        return ei0 + fs, stop
    return ei0 + ft, tgt


def rows2(rule, S, k, flat):
    """-> list of (entry_i, exit_i, dir, exit_px or nan, entry_px, first bar of the MAE/MFE window)."""
    ts, hi, lo, cl, td, mn = C._A
    op = C.bars().open.to_numpy()
    out, prev = [], None
    for d, (a, z) in C._DAYS.items():
        m = mn[a:z]
        rth = np.nonzero((m >= 570) & (m <= 955))[0]
        ends = np.nonzero((m >= 570) & (m <= flat))[0]
        if len(rth) == 0 or len(ends) == 0:
            prev = None
            continue
        i930, last = a + rth[0], a + ends[-1]
        today = (op[i930], cl[a + rth[-1]])
        p, prev = prev, today
        if rule.startswith("ORB"):
            n = int(rule[3:])
            rng = np.nonzero((m >= 570) & (m < 570 + n))[0]
            aft = np.nonzero((m >= 570 + n) & (m < 720))[0]
            if len(rng) == 0 or len(aft) == 0:
                continue
            rh, rl = hi[a + rng].max(), lo[a + rng].min()
            for j in a + aft:
                up, dn = hi[j] > rh, lo[j] < rl
                if up and dn:
                    break
                if up or dn:
                    dr = 1 if up else -1
                    e = max(rh, op[j]) if up else min(rl, op[j])
                    if j >= last:
                        break
                    xi, xp = exit_scan(j, last, dr, e, S, k)      # entry bar included (conservative)
                    out.append((j, xi, dr, xp, e, j))
                    break
            continue
        if rule in ("PD", "ODPD", "GAPC", "GAPF") and p is None:
            continue
        tmin = {"PD": 585, "ODPD": 585, "GAPC": 575, "GAPF": 575, "ODF": 585}.get(rule, ODT.get(rule))
        ei_c = np.nonzero((m >= tmin) & (m < 1080))[0]
        if len(ei_c) == 0:
            continue
        ei = a + ei_c[0]
        od = np.sign(cl[ei] - op[i930])
        if rule in ODT:
            dr = od
        elif rule == "ODF":
            dr = -od
        elif rule == "PD":
            dr = np.sign(p[1] - p[0])
        elif rule == "ODPD":
            pd_ = np.sign(p[1] - p[0])
            dr = od if od == pd_ else 0
        else:
            gap = op[i930] - p[1]
            dr = (np.sign(gap) if rule == "GAPC" else -np.sign(gap)) if abs(gap) >= 5 else 0
        if dr == 0 or ei >= last:
            continue
        xi, xp = exit_scan(ei + 1, last, int(dr), cl[ei], S, k)
        out.append((ei, xi, int(dr), xp, cl[ei], ei + 1))
    return out


def base2(rows):
    ts, hi, lo, cl, td, mn = C._A
    res = []
    for ei, xi, d, xp, e, w0 in rows:
        x = cl[xi] if np.isnan(xp) else xp
        sh, sl = hi[w0:xi + 1].max(), lo[w0:xi + 1].min()
        mae = (e - sl) if d > 0 else (sh - e)
        mfe = (sh - e) if d > 0 else (e - sl)
        if not np.isnan(xp) and (xp - e) * d < 0:
            mae = min(mae, abs(e - xp))
        res.append((ts[ei], ts[xi], e, (x - e) * d, max(0.0, mae), max(0.0, mfe), 0, pd.Timestamp(td[xi]).date()))
    return pd.DataFrame(res, columns=["entry_ts", "exit_ts", "entry_price", "pts", "mae_pts", "mfe_pts", "nights", "trading_date"])


def job(cell):
    rule, S, k, flat = cell
    b = base2(rows2(rule, S, k, flat))
    out = {}
    if len(b) < 50:
        return cell, out
    for n in PROGS:
        rules, lev, cap, _ = FF.FIRMS[n]
        for rk in risks(n):
            t = X.trades(b, rules["size"], lev, rk, S)
            out[(n, rk)] = tuple(firm_sim(t, rules, lo, hi)[0] for lo, hi in WIN.values())
    return cell, out


def init_worker():
    C.init()


def detail(n, cell, rk, cm=1.0, slip=0, events=False):
    import scripts.cfddeep_robust_20261217 as RB
    rules, lev, cap, _ = FF.FIRMS[n]
    b = base2(rows2(*cell))
    t = X.trades(b, rules["size"], lev, rk, cell[1])
    if slip:
        t = RB.slip(t, b, slip, cell[1])
    return {w: firm_sim(t, rules, lo, hi, cm, events) for w, (lo, hi) in WIN.items()}


def nbrs(val, n, cell, rk):
    rule, S, k, flat = cell
    rs = risks(n)
    si, ki, ri = SS.index(S), KS.index(k), rs.index(rk)
    out = []
    for a, b, c in it.product(range(si - 1, si + 2), range(ki - 1, ki + 2), range(ri - 1, ri + 2)):
        if (a, b, c) != (si, ki, ri) and 0 <= a < len(SS) and 0 <= b < len(KS) and 0 <= c < len(rs):
            v = val.get(((rule, SS[a], KS[b], flat), rs[c]))
            if v is not None:
                out.append(v[2])
    return float(np.median(out)) if out else -1.0


def gate(n, cell, rk, val):
    d = detail(n, cell, rk, events=True)
    d2 = detail(n, cell, rk, cm=2.0)["24-26"][0]
    s2 = detail(n, cell, rk, slip=2)["24-26"][0]
    nb = nbrs(val, n, cell, rk)
    y, dip = d["24-26"][0], d["24-26"][1]
    ok = d["21-23"][0] >= 0 and y >= 3000 and dip > 0 and y / dip >= .49 and d2 > 0 and s2 > 0 and nb > 0
    return ok, d, d2, s2, nb


def lab(cell, rk):
    rule, S, k, flat = cell
    return f"{rule} S{S} k{k} flat {flat // 60}:{flat % 60:02d} risk {rk:.2%}"


def combo_line(evs, lo, hi):
    lo, hi = pd.Timestamp(lo, tz="UTC"), pd.Timestamp(hi, tz="UTC")
    ev = sorted(it.chain.from_iterable(evs), key=lambda x: x[0])
    s = np.concatenate([[0.0], np.cumsum([a for _, a in ev])])
    dip = max(-float((s - np.maximum.accumulate(np.maximum(s, 0))).min()), 0.0)
    yr = s[-1] / ((hi - lo).days / 365.25)
    return (yr * (1 - FX) if yr > 0 else yr), dip


def main() -> int:
    cells = list(it.product(RULES, SS, KS, FLATS))
    with mp.Pool(initializer=init_worker) as pool:
        res = dict(pool.map(job, cells, chunksize=4))
    C.init()
    print("CFDDEEP2: wider config search per CFD program (docs/PREREG_CFDDEEP2_20261217.md). Per account, list fee, $/yr"
          " after 80%-type split and FX; chosen on mean(2016-20, 2021-23), both >= 0; 2024-26 read once.\n")
    passed = {}
    for n in PROGS:
        val = {(c, rk): res[c][(n, rk)] for c in cells for rk in risks(n) if (n, rk) in res[c]}
        sel = [x for x, v in val.items() if x[0][0] != "ODF" and v[0] >= 0 and v[1] >= 0]
        print(f"== {n}  ({len(val)} configs, {len(sel)} eligible)")
        if not sel:
            print("  FAIL (no eligible config)\n")
            continue
        top = sorted(sel, key=lambda x: val[x][0] + val[x][1], reverse=True)
        cell, rk = top[0]
        ok, d, d2, s2, nb = gate(n, cell, rk, val)
        y, dip = d["24-26"][0], d["24-26"][1]
        print(f"  chosen {lab(cell, rk)}: " + " / ".join(f"{d[w][0]:,.0f}" for w in WIN)
              + f", cash {dip:,.0f}, ROI {y / dip if dip else 0:.0%}, 2x {d2:,.0f}, slip2 {s2:,.0f}, nbrs {nb:,.0f}, "
              f"buys {d['24-26'][2] / X.YRS['24-26']:.1f}/yr, pays {d['24-26'][3] / X.YRS['24-26']:.1f}/yr -> {'PASS' if ok else 'fail'}")
        print(f"  top-20 by 2016-23: median 2024-26 {np.median([val[x][2] for x in top[:20]]):,.0f}; "
              f"ODF best 2016-23 -> 2024-26 {max(((x, v) for x, v in val.items() if x[0][0] == 'ODF'), key=lambda z: z[1][0] + z[1][1])[1][2]:,.0f}")
        if ok:
            passed[n] = (cell, rk, d)
        print()
    # one shared config
    print("== One shared config for every PASS program (chosen on the summed 2016-23 mean, all >= 0)")
    pn = list(passed)
    best, bscore = None, -1e18
    for c in cells:
        if c[0] == "ODF":
            continue
        for rk in R_FREE:
            tot, okc = 0.0, True
            for n in pn:
                r = min(rk, max(risks(n)))
                v = res[c].get((n, r))
                if v is None or v[0] < 0 or v[1] < 0:
                    okc = False
                    break
                tot += v[0] + v[1]
            if okc and pn and tot > bscore:
                best, bscore = (c, rk), tot
    shared = {}
    if best:
        c, rk = best
        tot = 0.0
        for n in pn:
            r = min(rk, max(risks(n)))
            val = {(cc, rr): res[cc][(n, rr)] for cc in cells for rr in risks(n) if (n, rr) in res[cc]}
            ok, d, d2, s2, nb = gate(n, c, r, val)
            shared[n] = (c, r, d) if ok else None
            tot += d["24-26"][0]
            print(f"  {n:<32} {lab(c, r)}: " + " / ".join(f"{d[w][0]:,.0f}" for w in WIN)
                  + f", cash {d['24-26'][1]:,.0f}, 2x {d2:,.0f}, slip2 {s2:,.0f}, nbrs {nb:,.0f} -> {'PASS' if ok else 'fail'}")
        print(f"  sum 2024-26: ${tot:,.0f}/yr\n")
    else:
        print("  none\n")
    # combinations
    for tag, book in (("per-firm configs", passed), ("shared config", {n: v for n, v in shared.items() if v})):
        names = list(book)
        print(f"== Combinations ({tag}): one account at each firm, summed cash line; subset chosen on 2016-23 per budget")
        lines = {}
        for r in range(1, min(6, len(names)) + 1):
            for sub in it.combinations(names, r):
                st = {w: combo_line([book[n][2][w][4] for n in sub], *WIN[w]) for w in WIN}
                lines[sub] = st
        for bud in (5000, 10000, 15000, 20000, 30000):
            el = [s for s, st in lines.items() if max(st["16-20"][1], st["21-23"][1]) <= bud
                  and st["16-20"][0] >= 0 and st["21-23"][0] >= 0]
            if not el:
                print(f"  budget ${bud:,}: none")
                continue
            s = max(el, key=lambda s: lines[s]["16-20"][0] + lines[s]["21-23"][0])
            st = lines[s]
            print(f"  budget ${bud:,}: {', '.join(s)} -> " + " / ".join(f"{st[w][0]:,.0f}" for w in WIN)
                  + f" $/yr; 2024-26 cash {st['24-26'][1]:,.0f}, ROI {st['24-26'][0] / st['24-26'][1] if st['24-26'][1] else 0:.0%}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
