"""CFDRESCUE Part A (docs/PREREG_CFDRESCUE_20261222.md): challenge/funded risk grid on every priced FAIL CFD program.

    uv run python -u -m scripts.cfdrescue_20261222 | tee docs/jx_runs/cfdrescue_20261222.txt
"""
from __future__ import annotations

import glob
import itertools as it
import multiprocessing as mp
import os
import re

import numpy as np
import pandas as pd

import scripts.cfdfirms3_20261217 as F3

P0 = dict(F3.P)                                   # CFDFIRMS3 programs (imported before cfdfirms4 clears F3.P)
import scripts.cfdfirms4_20261221 as F4          # noqa: E402
import scripts.cfdimprove_20261217 as CI          # noqa: E402

ER = (.005, .0075, .01, .015, .02)
RF = (.005, .0075, .01, .0125, .015)
B = F3.B
_G = {}
# Addendum (22 Dec, after the first run): the firms' own max-risk rules, read on official pages, limit the cells
# (challenge max, funded max). Live floating-loss caps get one step of margin below the cap (slippage/spread).
CAPS = {
    **{f"Dolvero 2-Step 100K lev{lv}": (.015, .015) for lv in (4, 8)},           # 2% max risk per trade idea
    **{f"ForexFundsFlow 2-Step 100K lev{lv}": (.02, .015) for lv in (4, 8)}, **{f"FundedChartstead Elite One-Step 100K lev{lv}": (.02, .015) for lv in (4, 8)},
    "Lark Beta Build 001 100K": (.01, .01),                                      # 1% max risk per trade, all stages
    "Blueberry 1-Step Classic 100K [flag]": (.02, .0125),
    "Blueberry 1-Step Classic 100K official": (.02, .0125),
    "Blueberry 1-Step Classic 100K official lev8": (.02, .0125),
    "Blueberry 1-Step Classic 100K official lev8 pd": (.02, .0125),
    **{f"The Prop Trade PayFlex Edge 100K TPT{c}{g}": (.02, .015) for c in (30, 15) for g in ("", " guard")},   # trade-idea risk < 3%, equity protector 3%
    **{f"Shark Funded Lite 2-Step 100K lev{lv} [EA policy unread]": (.0075, .0075) for lv in (4, 12)},   # 1% max floating
    **{f"FXIFY PNPL 1-Step 100K official lev{lv} buf{b}": (.02, .0075) for lv in (4, 8) for b in (2, 4, 6)},  # 1% per symbol/day                        # funded 1.5% per trade idea, live hard breach
    **{f"UZO {s} Step Flex 100K lev{lv}": (.02, .0125) for s in ("One", "Two") for lv in (4, 24)},     # funded 1.5% single-trade loss limit
    **{f"Hex 2-Step Classic 200K lev{x}": (.02, .0125) for x in ("4", "12", "4 8+4", "12 8+4", "12 list price")},   # all positions closed at 2% floating loss
    **{f"Atlas 2-Step {z}K {t} lev{lv}": (.02, .015) for z in (100, 200) for t in ("list", "promo") for lv in (4, 8)},   # funded Protector 2% open loss
    **{f"Atlas 1-Step 100K lev{lv}": (.02, .015) for lv in (4, 8)}, **{f"Atlas Access 200K lev{lv}": (.02, .015) for lv in (4, 8)},
    "Hola Prime 1-Step Prime 100K (+EA add-on assumed 20%)": (.015, .015),       # 2% max risk per idea
    "Hola Prime 2-Step Prime 100K (+EA add-on assumed 20%)": (.015, .015),
    "Hola Prime 2-Step Fly 100K (+EA add-on assumed 20%)": (.015, .015),
    "FXC Funded Two Phase 100K": (.02, .015),                                    # 3% max risk per trade (not binding)
    "Propify 2-Step Flex 100K [fee assumed]": (.02, .0075),                      # funded 1% per instrument incl. slippage
}


def fails():
    """(name -> (rules, lev, risk, note), name -> saved choice) for every program whose Stage A verdict is FAIL.
    CFDRESCUE_BATCH=<k>: instead every program of CFDFIRMS4 batch k (addendum 2), with that batch's saved choice."""
    b = os.environ.get("CFDRESCUE_BATCH")
    if b:
        ch = {}
        for ln in open(f"docs/jx_runs/cfdfirms4_b{b}_choice.txt"):
            n, fam, T, f, k = ln.rstrip("\n").split("|")
            ch[n] = ((fam, int(T)), float(f), int(k))
        import pandas as pd
        _tf = pd.read_csv("data/public/cfdlever_us100_eaquote_path.csv", usecols=["rule", "h2"])
        ok = set(_tf.rule[_tf.h2 == 0])
        for n, ((fam, T), f, k) in list(ch.items()):    # CFDRESCUE2 setting rule: no tick data -> bot setting
            if f"{fam}{T}" not in ok:
                print(f"NOTE: {n}: Stage A choice {fam}{T} f{f} k{k} has no tick data; grid at the bot setting OD575 f0.125 k8")
                ch[n] = (("OD", 575), 0.125, 8)
        return {n: F4.BATCH[b][n] for n in ch}, ch
    allp = dict(P0)
    for k, d in F4.BATCH.items():
        if k != "16d":
            allp.update(d)
    srcs = [("docs/jx_runs/cfdfirms3_20261217.txt", "docs/jx_runs/cfdfirms3_choice.txt")]
    for f in sorted(glob.glob("docs/jx_runs/cfdfirms4_b*_2026122[12].txt")):
        m = re.match(r"docs/jx_runs/cfdfirms4_b(\w+?)_2026122[12]\.txt$", f)
        if m and m.group(1) != "16d" and "rerun" not in f:
            srcs.append((f, f"docs/jx_runs/cfdfirms4_b{m.group(1)}_choice.txt"))
    prog, ch = {}, {}
    for out, cf in srcs:
        if not os.path.exists(cf):
            continue
        txt = open(out).read()
        line = [x for x in txt.splitlines() if x.startswith("  FAIL (")]
        if not line:
            continue
        names = [re.sub(r" C[1-4](,C[1-4])*$", "", x.strip()) for x in line[-1].split(":", 1)[1].split(";") if x.strip()]
        saved = {}
        for ln in open(cf):
            n, fam, T, f, k = ln.rstrip("\n").split("|")
            saved[n] = ((fam, int(T)), float(f), int(k))
        for n in names:
            if n in allp and n in saved:
                prog[n], ch[n] = allp[n], saved[n]
    return prog, ch


def frames(c, n, er, rf):
    rules, lev, _, _ = F3.P[n]
    fk, f, k = _G["ch"][n]
    a = _G["arr"][(id(c), n)]
    return F3.frame(a, rules, lev, rf), F3.frame(a, rules, lev, er), rules


def score(job):
    n, er, rf = job
    tf, te, rules = frames(_G["c"], n, er, rf)
    v = [CI.firm_sim2(tf, rules, lo, hi, te=te)[0] for lo, hi in F3.YRS.values()]
    return job, float(np.mean(sorted(v)[:3]))


def judge(n, er, rf):
    wins = dict(F3.R.WIN)
    tf, te, rules = frames(_G["c"], n, er, rf)
    r = {w: CI.firm_sim2(tf, rules, lo, hi, te=te) for w, (lo, hi) in wins.items()}
    r2 = CI.firm_sim2(tf, rules, *wins["24-26"], cm=2.0, te=te)
    t13f, t13e, _ = frames(_G["c13"], n, er, rf)
    r13 = CI.firm_sim2(t13f, rules, "2013-01-01", "2016-01-01", te=t13e)
    y, cash = r["24-26"][0], r["24-26"][1]
    ratio = y / cash if cash > 0 else np.inf
    c1 = r["16-20"][0] >= 0 and r["21-23"][0] >= 0
    c2, c3, c4 = r13[0] >= 0, r2[0] > 0, y >= 10_000 and ratio >= 2
    ok = c1 and c2 and c3 and c4
    sim = ok and y >= 15_000 and ratio >= 4
    bad = [x for x, v in (("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4)) if not v]
    return dict(r=r, r2=r2, r13=r13, ratio=ratio, cash=cash, verdict="SIMILAR" if sim else "PASS" if ok else "FAIL " + ",".join(bad))


def flip(n, er, rf):
    """Coin flip at the chosen cell: 200 runs, seed 1, one coin per day; a flipped day takes the opposite drive."""
    c = _G["c"]
    fk, f, k = _G["ch"][n]
    st = c["st"].get(fk, [])
    up = {s["day"]: x for s in st for x in B.walk([dict(s, drive=1)], c["arrs"], c["M"], f, k)}
    dn = {s["day"]: x for s in st for x in B.walk([dict(s, drive=-1)], c["arrs"], c["M"], f, k)}
    keys = [d for d in sorted(up) if d in dn]
    rules, lev, _, _ = F3.P[n]
    au, ad = F3.arrays([up[d] for d in keys]), F3.arrays([dn[d] for d in keys])
    fu_, fd_ = F3.frame(au, rules, lev, rf), F3.frame(ad, rules, lev, rf)
    eu, ed = F3.frame(au, rules, lev, er), F3.frame(ad, rules, lev, er)
    rng = np.random.default_rng(1)
    lo, hi = dict(F3.R.WIN)["24-26"]
    vals = []
    for _ in range(200):
        m = rng.random(len(keys)) < .5
        tf = pd.concat([fu_[m], fd_[~m]]).sort_values("entry_ts").reset_index(drop=True)
        te = pd.concat([eu[m], ed[~m]]).sort_values("entry_ts").reset_index(drop=True)
        vals.append(CI.firm_sim2(tf, rules, lo, hi, te=te)[0])
    return vals


def main():
    prog, ch = fails()
    F3.P.clear()
    F3.P.update(prog)
    F3.setup()
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    c13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    _G.update(c=c, c13=c13, ch=ch, arr={})
    for cc in (c, c13):
        for n, (fk, f, k) in ch.items():
            _G["arr"][(id(cc), n)] = F3.arrays(B.walk(cc["st"].get(fk, []), cc["arrs"], cc["M"], f, k))
    print(f"CFDRESCUE Part A: {len(prog)} FAIL programs x {len(ER) * len(RF)} risk cells (challenge ER x funded RF); "
          "setting = saved Stage A choice; choice = best mean of 3 worst calendar years 2016-23, ties to the baseline.")
    jobs = [(n, er, rf) for n in prog for er, rf in it.product(ER, RF)]
    with mp.get_context("fork").Pool(int(os.environ.get("NPROC", os.cpu_count() or 4))) as p:
        sc = dict(p.map(score, jobs, chunksize=8))
    print(f"\n{'program':62s} {'base->chosen ER/RF':>22s} | {'16-20':>8s} {'21-23':>8s} {'24-26':>8s} {'cash':>7s} {'ratio':>6s} "
          f"{'NQ13-15':>8s} {'2x cost':>8s} | verdict")
    res = {}
    for n in prog:
        base = prog[n][2]
        cm, cf = CAPS.get(n, (1.0, 1.0))
        cells = {(er, rf): sc[(n, er, rf)] for er, rf in it.product(ER, RF) if er <= cm + 1e-12 and rf <= cf + 1e-12}
        bkey = (base, base) if (base, base) in cells else None
        best = max(cells, key=lambda g: (round(cells[g], 6), g == bkey))
        j = judge(n, *best)
        res[n] = (best, j)
        st = "rules read" if (n.startswith(F3.RULES_READ) and "[flag" not in n and "assumed" not in n and "3rd-party" not in n) else "flagged"
        print(f"{n:62s} {base:.2%} -> {best[0]:.2%}/{best[1]:.2%} | " + " ".join(f"{j['r'][w][0]:>8,.0f}" for w in ("16-20", "21-23", "24-26"))
              + f" {j['cash']:>7,.0f} {j['ratio']:>6.1f} {j['r13'][0]:>8,.0f} {j['r2'][0]:>8,.0f} | {j['verdict']} ({st})")
    print("\nChosen-cell score (mean of the 3 worst calendar years 2016-23, $/yr):")
    for n in res:
        b_ = res[n][0]
        print(f"  {n:62s} {sc[(n, b_[0], b_[1])]:>9,.0f}")
    keep = [n for n in res if not res[n][1]["verdict"].startswith("FAIL")]
    if keep:
        print("\nContext: coin flip at the chosen cell (200 runs, seed 1), 2024-26 $/yr")
        for n in keep:
            v = flip(n, *res[n][0])
            real = res[n][1]["r"]["24-26"][0]
            print(f"  {n:62s} real {real:>8,.0f}  flip median {np.median(v):>8,.0f}  real pctile {np.mean(np.array(v) < real):.0%}")
    print("\nSUMMARY: " + (", ".join(f"{res[n][1]['verdict']} {n} ER {res[n][0][0]:.2%} RF {res[n][0][1]:.2%} "
                                    f"{res[n][1]['r']['24-26'][0]:,.0f}/yr" for n in keep) or "no program rescued")
          + f"  ({len(prog)} programs, {len(jobs)} cells searched)")
    with open(os.environ.get("CFDRESCUE_CHOICE", "docs/jx_runs/cfdrescue_choice.txt"), "w") as fh:
        for n, (b, _) in res.items():
            fh.write(f"{n}|{b[0]}|{b[1]}\n")


if __name__ == "__main__":
    main()
