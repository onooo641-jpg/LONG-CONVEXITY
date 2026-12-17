"""CFDBEST2 (docs/PREREG_CFDBEST2_20261217.md): best CFD settings and account mix under the confirmed rules."""
from __future__ import annotations

import itertools
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdbest_20261217 as B
import scripts.cfdverify_replay_20261217 as R

PROGS = ["FundingPips 1-Step Flex", "Funded Squad 1-Step Lite", "Goat Premium 2-Step", "Finotive 2-Phase Pro"]
YW = {str(y): (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else "2026-10-29") for y in range(2016, 2027)}
TRAIN = [str(y) for y in range(2016, 2024)]
CUR = {"FundingPips 1-Step Flex": 3, "Funded Squad 1-Step Lite": 1, "Goat Premium 2-Step": 1}
_G = {}


def _cell(args):
    fam, f, k = args
    _, res = B.book(B.size(B.walk(_G["st"].get(fam, []), _G["arrs"], _G["M"], f, k)), YW)
    return (fam, f, k), {n: [res[n][y][0] for y in TRAIN] for n in PROGS}


def lines(res, mix, wins):
    R.BOOKS["mix"] = mix
    R.WINS_NOW = dict(wins)
    return {w: R.book_line(res, "mix", w) for w in wins}


def main():
    B.setup_rules()
    p = R.PROGRAMS["FundingPips 1-Step Flex"]
    R.PROGRAMS["FundingPips 1-Step Flex"] = (p[0], 5, p[2], p[3])
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    _G.update(st=c["st"], arrs=c["arrs"], M=c["M"])
    jobs = [(fam, f, k) for fam in B.FAMS for f in B.FS for k in B.KS]
    with mp.get_context("fork").Pool(int(os.environ.get("NPROC", os.cpu_count() or 4))) as pool:
        rows = dict(pool.map(_cell, jobs, chunksize=4))
    cur = {}
    for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
        n, fam, T, f, k = line.strip().split("|")
        cur[n] = ((fam, int(T)), float(f), int(k))
    print("CFDBEST2 (FundingPips leverage 5, TFW out)\n\nA. setting per program (3 worst years 2016-23)")
    choice = {}
    for n in PROGS:
        sc = {cell: (np.mean(sorted(v[n])[:3]), np.mean(v[n])) for cell, v in rows.items()}
        best = max(sc, key=lambda x: sc[x])
        choice[n] = best
        cs = sc[cur[n]]
        print(f"  {n:26s} {best[0][0]}{best[0][1]} f {best[1]} k {best[2]}  worst-3 {sc[best][0]:>8,.0f} mean {sc[best][1]:>8,.0f}"
              f"  | current {cur[n][0][0]}{cur[n][0][1]} f {cur[n][1]} k {cur[n][2]} worst-3 {cs[0]:>8,.0f} mean {cs[1]:>8,.0f}")
    allw = {**YW, **R.WIN}

    def results(ch):
        trs = B.mixed(c, ch)
        return {n: {w: R.run_program(trs[n], R.PROGRAMS[n][0], lo, hi) for w, (lo, hi) in allw.items()} for n in PROGS}

    res_new, res_cur = results(choice), results({n: cur[n] for n in PROGS})
    print("\nB. mix search (cash <= 15,000 in 16-20 and 21-23; score = mean of 3 worst years 2016-23)")
    cands = []
    for a, b, g, fi in itertools.product(range(4), range(4), range(2), range(3)):
        mix = {k: v for k, v in zip(PROGS, (a, b, g, fi)) if v}
        if not mix:
            continue
        L = lines(res_new, mix, allw)
        if max(L["16-20"][1], L["21-23"][1]) > 15000:
            continue
        yv = [L[y][0] for y in TRAIN]
        cands.append(((np.mean(sorted(yv)[:3]), np.mean(yv)), mix, L))
    cands.sort(key=lambda x: x[0], reverse=True)
    for (s3, sm), mix, L in cands[:8]:
        print(f"  worst-3 {s3:>9,.0f} mean {sm:>9,.0f}  cash {max(L['16-20'][1], L['21-23'][1]):>7,.0f}  24-26 {L['24-26'][0]:>9,.0f}  "
              + ", ".join(f"{k.split()[0]} x{v}" for k, v in mix.items()))
    best_mix = cands[0][1]
    for name, res, mix in (("CURRENT confirmed book (FP x3 + FS + Goat, current settings)", res_cur, CUR),
                           ("CURRENT mix, new settings", res_new, CUR), ("CHOSEN (new settings, chosen mix)", res_new, best_mix)):
        L = lines(res, mix, allw)
        print(f"\n{name}: " + ", ".join(f"{k.split()[0]} x{v}" for k, v in mix.items()))
        print("  windows " + " / ".join(f"{L[w][0]:>9,.0f}" for w in R.WIN) + f"  cash 24-26 {L['24-26'][1]:,.0f}"
              f"  (16-20 {L['16-20'][1]:,.0f}, 21-23 {L['21-23'][1]:,.0f})")
        print("  years   " + "  ".join(f"{y} {L[y][0]:,.0f}" for y in YW))
        if name.startswith("CURRENT confirmed"):
            base = L["24-26"][0]
        if name.startswith("CHOSEN"):
            ok = L["24-26"][0] >= 1.10 * base and L["24-26"][1] <= 15000
            print(f"\nVERDICT: chosen 24-26 {L['24-26'][0]:,.0f} vs 1.10 x current {1.1 * base:,.0f}, cash {L['24-26'][1]:,.0f} -> "
                  f"{'BETTER' if ok else 'current book stays'}")


if __name__ == "__main__":
    main()
