"""CFDRESCUE Stage B (docs/PREREG_CFDRESCUE_20261222.md): rescued programs on the 2024-26 tick replay at their chosen
challenge/funded risk (Part A choice file), same path as CFDFIRMS4 Stage B (bot quote rule, plain entry, cost x1).

    CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv CFDF4_FIRSTPAY=1 \
        uv run python -u -m scripts.cfdrescueb_20261222
"""
from __future__ import annotations

import multiprocessing as mp
import os

import pandas as pd

import scripts.cfdfirms4b_20261221 as SB
import scripts.cfdrescue_20261222 as RS

F3, L, BK = SB.F3, SB.L, SB.BK
RISK = {}


def one(job):
    n, lev = job
    er, rf = RISK[n]
    L._G.setdefault("best", {})[n] = (rf, er, "none")
    return SB.one(job)


def main():
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdimprove_20261217 as CI
    prog, ch = RS.fails()
    F3.P.update(prog)
    txt = open(os.environ.get("CFDRESCUE_OUT", "docs/jx_runs/cfdrescue_20261222.txt")).read().split("Context:")[0]
    names = [n for n in prog if any(f"{n} " in ln and ("| SIMILAR" in ln or "| PASS" in ln) for ln in txt.splitlines())]
    for ln in open(os.environ.get("CFDRESCUE_CHOICE", "docs/jx_runs/cfdrescue_choice.txt")):
        n, er, rf = ln.rstrip("\n").split("|")
        RISK[n] = (float(er), float(rf))
    if os.environ.get("CFDRESCUE_RISK"):            # diagnostic context only: one fixed ER,RF for every program
        er, rf = map(float, os.environ["CFDRESCUE_RISK"].split(","))
        RISK.update({n: (er, rf) for n in RISK})
    _tf = pd.read_csv(os.environ.get("CFDLEVER_OUT", "data/public/cfdlever_us100_eaquote_path.csv"), usecols=["rule", "h2"])
    tick_rules = set(_tf.rule[_tf.h2 == 0])   # CFDRESCUE fix (22 Dec): Stage B runs h2=False; OD590 has only h2=1 rows
    for n in names:
        (fam, T), f, k = ch[n]
        if f"{fam}{T}" not in tick_rules:
            print(f"NOTE: {n}: chosen {fam}{T} f{f} k{k} has no tick data; uses the bot setting OD575 f0.125 k8")
            ch[n] = (("OD", 575), 0.125, 8)
    if os.environ.get("CFDRESCUE_SETTING"):         # diagnostic context only: one fixed setting for every program
        fam, T, f, k = os.environ["CFDRESCUE_SETTING"].split(",")
        ch.update({n: ((fam, int(T)), float(f), int(k)) for n in names})
    base = CI.choices
    CI.choices = lambda: {**base(), **{n: ch[n] for n in names}}
    for n in names:
        A.SET[n] = (False, RISK[n][0], 0)
        CI.LEV[n] = F3.P[n][1]
    SB.BK_main_setup()
    jobs = [(n, F3.P[n][1]) for n in names]
    with mp.get_context("fork").Pool(min(4, len(jobs))) as p:
        res = dict(p.map(one, jobs))
    print("CFDRESCUE Stage B: 2024-26 tick replay (bot quote rule, plain entry, cost x1) at the Part A risks; "
          "2021-23 and 2016-20 on bars\n")
    print(f"  {'program':58s} {'ER/RF':>12s} " + " ".join(f"{w:>9s}" for w in SB.WINS) + f" {'cash 24-26':>10s}")
    for (n, lev), o in res.items():
        print(f"  {n:58s} {RISK[n][0]:.2%}/{RISK[n][1]:.2%} " + " ".join(f"{o[w][0]:>9,.0f}" for w in SB.WINS)
              + f" {o['2024-26'][1]:>10,.0f}")
    if os.environ.get("CFDF4_FIRSTPAY"):
        print("\nFirst payout (context): days median / 90%, fees paid by then, median 1st payout, share never paid")
        for (n, lev), o in res.items():
            d50, d90, fee, first, unpaid = o["fp"]
            print(f"  {n:58s} {d50:>5.0f} {d90:>5.0f} {fee:>7,.0f} {first:>7,.0f} {unpaid:>6.0%}")


if __name__ == "__main__":
    main()
