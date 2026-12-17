"""CFDMORE (docs/PREREG_CFDMORE_20261217.md): A = exit variants, B = accounts spread across NQ/ES/YM."""
from __future__ import annotations

import itertools
import multiprocessing as mp
import os

import numpy as np
import pandas as pd

import scripts.cfdbest_20261217 as B
import scripts.cfdscale_20261217 as SC
import scripts.cfdverify_replay_20261217 as R

K = R.K
W = {"FundingPips 1-Step Flex": 3, "Funded Squad 1-Step Lite": 2, "Goat Premium 2-Step": 1}
YW = {str(y): (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else "2026-10-29") for y in range(2016, 2027)}
ALLY = list(range(2016, 2027))
TRAIN = [str(y) for y in range(2016, 2024)]
ALLW = {**YW, **R.WIN}
VARIANTS = [("BASE",), ("BE", 1), ("BE", 2), ("BE", 3), ("TR", 2, 1), ("TR", 2, 2), ("TR", 3, 1), ("TR", 3, 2),
            ("TIME", 720, 0), ("TIME", 780, 0), ("TIME", 720, .5), ("PY", 1), ("PY", 2), ("PY", 3)]


def vname(v):
    return v[0] + ("(" + ",".join(f"{x:g}" for x in v[1:]) + ")" if len(v) > 1 else "")


def confirmed():
    B.setup_rules()
    p = R.PROGRAMS["FundingPips 1-Step Flex"]
    R.PROGRAMS["FundingPips 1-Step Flex"] = (p[0], 5, p[2], p[3])


def cur_choice():
    ch = {}
    for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
        n, fam, T, f, k = line.strip().split("|")
        ch[n] = ((fam, int(T)), float(f), int(k))
    return ch


def trade_x(s, arrs, mins, d, S, k, var, a):
    h, l, c, ts = arrs
    e, last, px = s["e"], s["last"], s["px"]
    sl = slice(e + 1, last + 1)
    if d > 0:
        H, L, C, p = h[sl], l[sl], c[sl], px
    else:
        H, L, C, p = -l[sl], -h[sl], -c[sl], -px
    n = len(H)
    best_prev = np.maximum.accumulate(np.r_[p, H[:-1]])
    stop = np.full(n, p - S)
    ja, padd = 10**9, np.nan
    if var[0] == "BE":
        stop = np.where(best_prev >= p + var[1] * S, p, p - S)
    elif var[0] == "TR":
        stop = np.where(best_prev >= p + var[1] * S, np.maximum(p - S, best_prev - var[2] * S), p - S)
    elif var[0] == "PY" and a > 0:
        hit = H >= p + var[1] * S
        if hit.any():
            ja = int(np.argmax(hit))
            padd = p + var[1] * S
            stop = np.where(np.arange(n) > ja, p, p - S)
    tgt = p + k * S
    hit_s, hit_t = L <= stop, H >= tgt
    js = int(np.argmax(hit_s)) if hit_s.any() else 10**9
    jt = int(np.argmax(hit_t)) if hit_t.any() else 10**9
    if js == jt == 10**9:
        j, xp, kind = n - 1, C[-1], "close"
    elif js <= jt:
        j, xp, kind = js, stop[js], "stop"
    else:
        j, xp, kind = jt, tgt, "tgt"
    if var[0] == "TIME":
        mm = mins[e + 1:last + 1]
        cand = np.flatnonzero(mm >= var[1])
        if len(cand):
            jm = int(cand[0])
            if jm < j and C[jm] - p < var[2] * S:
                j, xp, kind = jm, C[jm], "time"
    added = ja <= j
    pts1 = xp - p
    pts2 = (xp - padd) if added else 0.0
    Lb, Hb = L[:j + 1].copy(), H[:j + 1].copy()
    if kind == "stop":
        Lb[j] = max(Lb[j], stop[j])
    if kind == "tgt":
        Hb[j] = min(Hb[j], tgt)
    idx = np.arange(j + 1)
    on = (idx >= ja) if added else np.zeros(j + 1, bool)
    low = (Lb - p) + a * (Lb - padd) * on if added else (Lb - p)
    high = (Hb - p) + a * (Hb - padd) * on if added else (Hb - p)
    return dict(ent=s["ent"], ex=ts[e + 1 + j], px=px, pts=pts1 + (a * pts2 if added else 0.0), units=1 + (a if added else 0.0),
                mae=max(-float(low.min()), 0.0), mfe=max(float(high.max()), 0.0), d=d, day=s["day"])


def trades_program(n, setups, arrs, mins, M, f, k, var):
    _, lev, _, risk = R.PROGRAMS[n]
    out = []
    for s in setups:
        m = M.get(pd.Timestamp(s["day"]), np.nan)
        if not np.isfinite(m) or m <= 0:
            continue
        S = f * m
        cap = lev * K / (s["px"] * 2.0)
        u = min(risk * K / (S * 2.0), cap)
        a = min(1.0, max(0.0, (cap - u) / u)) if var[0] == "PY" else 0.0
        t = trade_x(s, arrs, mins, s["drive"], S, k, var, a)
        cost = u * 2.0 * SC.COST_FRAC * t["px"] * t["units"]
        net = u * 2.0 * t["pts"] - cost
        if SC.NEWS and net > 0 and SC._news_hit(t["ex"]):
            net = 0.0
        out.append(dict(ent=t["ent"], ex=t["ex"], net=net, mae=u * 2.0 * t["mae"], mfe=u * 2.0 * t["mfe"], cost=cost, d=t["d"]))
    return out


def runs(tr, n):
    return {w: R.run_program(tr, R.PROGRAMS[n][0], lo, hi) for w, (lo, hi) in ALLW.items()}


def score(yearly, years):
    v = [yearly[str(y)] for y in years]
    return np.mean(sorted(v)[:3]), np.mean(v)


def book_lines(res_by_acct, weights):
    R.BOOKS["m"] = weights
    R.WINS_NOW = dict(ALLW)
    return {w: R.book_line(res_by_acct, "m", w) for w in ALLW}


def part_a():
    confirmed()
    ch = cur_choice()
    b = B.bars("NQ", "2015-01-01", "2026-10-29")
    c = B.mcache(b)
    mins = b.minutes_from_midnight.to_numpy()
    res = {}
    for n in W:
        fam, f, k = ch[n]
        for v in VARIANTS:
            res[(n, v)] = runs(trades_program(n, c["st"].get(fam, []), c["arrs"], mins, c["M"], f, k, v), n)
    # check: BASE reproduces the engine
    chk = B.mixed(c, {n: ch[n] for n in W})
    for n in W:
        ref = R.run_program(chk[n], R.PROGRAMS[n][0], *R.WIN["24-26"])[0]
        print(f"check {n}: BASE 24-26 {res[(n, ('BASE',))]['24-26'][0]:,.0f} vs engine {ref:,.0f}")
    print("\nA. per program 2016-23 worst-3 / mean (fresh account each year), 24-26 continuous")
    for n in W:
        print(f"  {n}")
        for v in VARIANTS:
            y = {k_: res[(n, v)][k_][0] for k_ in YW}
            s3, sm = score(y, range(2016, 2024))
            print(f"    {vname(v):11s} {s3:>9,.0f} / {sm:>9,.0f}   24-26 {res[(n, v)]['24-26'][0]:>9,.0f}")
    wf, wb = {}, {}
    print("\nwalk-forward:")
    for Y in range(2019, 2027):
        tot, picks = 0.0, []
        for n, m in W.items():
            best = max(VARIANTS, key=lambda v: score({k_: res[(n, v)][k_][0] for k_ in YW}, [y for y in ALLY if y < Y]))
            tot += m * res[(n, best)][str(Y)][0]
            picks.append(f"{n.split()[0]}:{vname(best)}")
        wf[Y], wb[Y] = tot, sum(m * res[(n, ("BASE",))][str(Y)][0] for n, m in W.items())
        print(f"  {Y} {wf[Y]:>10,.0f} vs BASE {wb[Y]:>10,.0f}   " + "  ".join(picks))
    af, ab = np.mean(list(wf.values())), np.mean(list(wb.values()))
    fixed = {n: max(VARIANTS, key=lambda v: score({k_: res[(n, v)][k_][0] for k_ in YW}, range(2016, 2024))) for n in W}
    Lb = book_lines({n: res[(n, ("BASE",))] for n in W}, W)
    Lf = book_lines({n: res[(n, fixed[n])] for n in W}, W)
    print(f"\nWF 2019-26 {af:,.0f} vs BASE {ab:,.0f} ({af / ab:.2f}x)")
    for lab, L in (("BASE", Lb), ("FIXED " + ", ".join(f"{n.split()[0]}:{vname(fixed[n])}" for n in W), Lf)):
        print(f"  {lab}: " + " / ".join(f"{L[w][0]:,.0f}" for w in R.WIN) + f"  cash 24-26 {L['24-26'][1]:,.0f}")
        print("     years " + " ".join(f"{y[2:]}:{L[y][0] / 1000:,.0f}K" for y in YW))
    ok = af >= 1.10 * ab and Lf["24-26"][0] >= 1.10 * Lb["24-26"][0] and Lf["24-26"][1] <= 15000
    print(f"VERDICT A: {'BETTER' if ok else 'no change'}")


_G = {}


def _cell(args):
    fam, f, k = args
    _, res = B.book(B.size(B.walk(_G["st"].get(fam, []), _G["arrs"], _G["M"], f, k)), {y: YW[y] for y in TRAIN})
    return (fam, f, k), {n: [res[n][y][0] for y in TRAIN] for n in W}


def never_opposite(accts):
    """accts: {name: trades with d}. Entry-time order; skip a trade if another account is open opposite at its entry."""
    ev = sorted(((t["ent"], an, i) for an, tr in accts.items() for i, t in enumerate(tr)), key=lambda x: (x[0], x[1]))
    open_ = []
    keep = {an: [] for an in accts}
    for ent, an, i in ev:
        t = accts[an][i]
        open_ = [o for o in open_ if o[1] > ent]
        if any(o[2] != t["d"] and o[0] != an for o in open_):
            continue
        keep[an].append(t)
        open_.append((an, t["ex"], t["d"]))
    return keep


def part_b():
    confirmed()
    ch = cur_choice()
    caches, setting = {}, {"NQ": {n: ch[n] for n in W}}
    for mk in ("NQ", "ES", "YM"):
        b = B.bars(mk, "2015-01-01", "2026-10-29")
        caches[mk] = (B.mcache(b), b.minutes_from_midnight.to_numpy())
        if mk == "NQ":
            continue
        c = caches[mk][0]
        _G.update(st=c["st"], arrs=c["arrs"], M=c["M"])
        jobs = [(fam, f, k) for fam in B.FAMS for f in B.FS for k in B.KS]
        with mp.get_context("fork").Pool(int(os.environ.get("NPROC", os.cpu_count() or 4))) as pool:
            rows = dict(pool.map(_cell, jobs, chunksize=4))
        setting[mk] = {}
        for n in W:
            sc = {cell: (np.mean(sorted(v[n])[:3]), np.mean(v[n])) for cell, v in rows.items()}
            setting[mk][n] = max(sc, key=lambda x: sc[x])
    print("B. settings per market (steady rule, 2016-23):")
    for mk in setting:
        print(f"  {mk}: " + "; ".join(f"{n.split()[0]} {s[0][0]}{s[0][1]} f {s[1]} k {s[2]}" for n, s in setting[mk].items()))
    base_tr = {}
    for mk in setting:
        c, mins = caches[mk]
        for n in W:
            fam, f, k = setting[mk][n]
            base_tr[(mk, n)] = trades_program(n, c["st"].get(fam, []), c["arrs"], mins, c["M"], f, k, ("BASE",))
    mk3 = ("NQ", "ES", "YM")
    fp = list(itertools.combinations_with_replacement(mk3, 3))
    fs = list(itertools.combinations_with_replacement(mk3, 2))
    assigns = [dict(FP=a, FS=b_, GT=(g,)) for a in fp for b_ in fs for g in mk3]
    prog = {"FP": "FundingPips 1-Step Flex", "FS": "Funded Squad 1-Step Lite", "GT": "Goat Premium 2-Step"}
    out = {}
    for asg in assigns:
        accts = {}
        for key, mks in asg.items():
            for i, mk in enumerate(mks):
                accts[f"{key}{i}:{mk}"] = base_tr[(mk, prog[key])]
        kept = never_opposite(accts)
        res = {an: runs(tr, prog[an[:2]]) for an, tr in kept.items()}
        R.BOOKS["m"] = {an: 1 for an in res}
        R.WINS_NOW = dict(ALLW)
        L = {w: R.book_line(res, "m", w) for w in ALLW}
        out[tuple((k_, v) for k_, v in asg.items())] = L
    lab = lambda a: " ".join(f"{k_}:{'/'.join(v)}" for k_, v in a)  # noqa: E731
    allnq = tuple((k_, v) for k_, v in dict(FP=("NQ",) * 3, FS=("NQ",) * 2, GT=("NQ",)).items())
    sc = {a: score({y: L[y][0] for y in YW}, range(2016, 2024)) for a, L in out.items()}
    top = sorted(sc, key=lambda a: sc[a], reverse=True)[:8]
    print("\ntop assignments by 2016-23 worst-3 / mean (with never-opposite rule), 24-26, cash 24-26:")
    for a in top + [allnq]:
        L = out[a]
        print(f"  {lab(a):34s} {sc[a][0]:>9,.0f} / {sc[a][1]:>9,.0f}  24-26 {L['24-26'][0]:>9,.0f}  cash {L['24-26'][1]:>7,.0f}")
    wf, wb = {}, {}
    print("\nwalk-forward:")
    for Y in range(2019, 2027):
        best = max(out, key=lambda a: score({y: out[a][y][0] for y in YW}, [y for y in ALLY if y < Y]))
        wf[Y], wb[Y] = out[best][str(Y)][0], out[allnq][str(Y)][0]
        print(f"  {Y} {wf[Y]:>10,.0f} vs all-NQ {wb[Y]:>10,.0f}   {lab(best)}")
    af, ab = np.mean(list(wf.values())), np.mean(list(wb.values()))
    fixed = top[0]
    print(f"\nWF 2019-26 {af:,.0f} vs all-NQ {ab:,.0f} ({af / ab:.2f}x)")
    for nm, a in (("all-NQ", allnq), ("FIXED " + lab(fixed), fixed)):
        L = out[a]
        print(f"  {nm}: " + " / ".join(f"{L[w][0]:,.0f}" for w in R.WIN) + f"  cash 24-26 {L['24-26'][1]:,.0f}")
        print("     years " + " ".join(f"{y[2:]}:{L[y][0] / 1000:,.0f}K" for y in YW))
    Lf, Lb = out[fixed], out[allnq]
    ok = af >= 1.10 * ab and Lf["24-26"][0] >= 1.10 * Lb["24-26"][0] and Lf["24-26"][1] <= 15000
    print(f"VERDICT B: {'BETTER' if ok else 'no change'}")


if __name__ == "__main__":
    {"A": part_a, "B": part_b}[os.environ.get("VMODE", "A")]()
