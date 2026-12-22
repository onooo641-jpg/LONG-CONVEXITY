"""CFDFIRMS4 Stage B (docs/PREREG_CFDFIRMS4_20261221.md): SIMILAR "rules read" programs on the current engine.

Same path as the six current accounts (CFDBOOK): tick replay 2024-26 with the bot's quote rule, plain entry (A1), no close
stop, funded and challenge risk 1% (no per-firm tuning), the program's CFDFIRMS4 setting, its sizing leverage.

Run: CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote.csv uv run python -u -m scripts.cfdfirms4b_20261221
"""
from __future__ import annotations

import multiprocessing as mp
import os

import scripts.cfdfirms3_20261217 as F3

OLD_P, OLD_CF = dict(F3.P), F3.CHOICE_FILE
os.environ.setdefault("CFDF4_BATCH", "1")
import scripts.cfdfirms4_20261221 as F4  # noqa: E402  (replaces F3.P; restored below)

NEW = dict(F3.P)
F3.P.clear()
F3.P.update(OLD_P)
F3.P.update(NEW)
F3.CHOICE_FILE = OLD_CF
STAGE_B = {b: [n for n in F4.BATCH[b]] for b in F4.BATCH}

import scripts.cfdbook_20261221 as BK  # noqa: E402
import scripts.cfdlever_20261219 as L  # noqa: E402
import scripts.cfdquote_20261221 as Q  # noqa: E402

assert L.QUOTE == "prev"
WINS = {"2024-26": ("2024-01-01", BK.END), "2021-23": ("2021-01-01", "2024-01-01"), "2016-20": ("2016-01-01", "2021-01-01")}


def similar(b):
    fn = f"docs/jx_runs/cfdfirms4_b{b}_20261221.txt"
    txt = open(fn if os.path.exists(fn) else fn.replace("20261221", "20261222")).read()
    ok = ("rules read", "flagged") if os.environ.get("CFDF5_ALLOW_FLAGGED") else ("rules read",)   # context only for flagged
    tags = ("SIMILAR", "PASS   ") if os.environ.get("CFDF5_INCLUDE_PASS") else ("SIMILAR",)   # context only for PASS
    out = []
    for n in F4.BATCH[b]:
        for t in tags:
            key = f"{t} {n} "
            if key in txt and any(o in txt.split(key)[1].split("\n")[0] for o in ok):
                out.append(n)
                break
    return out


def one(job):
    n, lev = job
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdimprove_20261217 as CI
    CI.LEV[n] = lev
    if os.environ.get("CFDF5_COMM_USD"):          # CFDFIRMS5: commission context ($ per lot round trip, $1/pt lot)
        import scripts.cfdboost_20261218 as BO
        BO.COMM[n], BO.COMM_USD[n] = 1.0, float(os.environ["CFDF5_COMM_USD"])
    v = L.vname(("A1", None))
    L.FINAL.pop(n, None)
    L._G["dr"] = {"A1": L._G["dr4"][v]}
    BK.O._G["firm"], BK.O._G["add"] = n, ()
    tf, te, rules = L.frames_lever(n, None, "none", 1.0, True)
    R = L.rules_with(rules, None, "flat", .01, None)
    out = {w: L._G["sim"](tf, R, lo, hi, events=True, te=te) for w, (lo, hi) in WINS.items()}
    import scripts.cfdboost_20261218 as BO
    fp = BO.first_pay(tf, te, R) if os.environ.get("CFDF4_FIRSTPAY") else None   # context: as CFDFINAL2's d50/d90 columns
    return (n, lev), {**{w: (r[0], r[1]) for w, r in out.items()}, "fp": fp}


def main():
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdimprove_20261217 as CI
    b = os.environ["CFDF4_BATCH"]
    names = similar(b)
    ch = {}
    for ln in open(f"docs/jx_runs/cfdfirms4_b{b}_choice.txt"):
        n, fam, T, f, k = ln.strip().split("|")
        ch[n] = ((fam, int(T)), float(f), int(k))
    # CFDFIRMS5 guard (22 Dec): the tick path file only has some entry variants; a choice without ticks used to run
    # silently on near-empty frames (FXIFY PNPL OD615). Use the pre-registered Stage B setting (the bot's OD575 f0.125 k8).
    import pandas as pd
    _tf = pd.read_csv(os.environ.get("CFDLEVER_OUT", "data/public/cfdlever_us100_eaquote_path.csv"), usecols=["rule", "h2"])
    tick_rules = set(_tf.rule[_tf.h2 == 0])   # CFDRESCUE fix (22 Dec): Stage B runs h2=False; OD590 has only h2=1 rows
    for n in names:
        (fam, T), f, k = ch[n]
        if f"{fam}{T}" not in tick_rules:
            print(f"NOTE: {n}: chosen {fam}{T} f{f} k{k} has no tick data; Stage B uses the bot setting OD575 f0.125 k8")
            ch[n] = (("OD", 575), 0.125, 8)
    base = CI.choices
    CI.choices = lambda: {**base(), **{n: ch[n] for n in names}}
    for n in names:
        A.SET[n] = (False, .01, 0)
        CI.LEV[n] = F3.P[n][1]
    BK_main_setup()
    jobs = [(n, F3.P[n][1]) for n in names] + [(n, F4.CONTEXT_LEV[n]) for n in names if n in F4.CONTEXT_LEV]
    if os.environ.get("CFDF5_LEV"):                 # CFDFIRMS5 context: one sizing leverage only
        jobs = [(n, int(os.environ["CFDF5_LEV"])) for n in names]
    with mp.get_context("fork").Pool(min(4, len(jobs))) as p:
        res = dict(p.map(one, jobs))
    print("CFDFIRMS4 Stage B: current engine (2024-26 tick replay, bot quote rule, plain entry, risk 1%, cost x1)\n")
    print(f"  {'program':40s} {'lev':>4s} " + " ".join(f"{w:>9s}" for w in WINS) + f" {'cash 24-26':>10s}")
    for (n, lev), o in res.items():
        print(f"  {n:40s} {lev:>4d} " + " ".join(f"{o[w][0]:>9,.0f}" for w in WINS) + f" {o['2024-26'][1]:>10,.0f}"
              + ("   (context lev)" if lev != F3.P[n][1] else ""))
    if os.environ.get("CFDF4_FIRSTPAY"):
        print("\nFirst payout (context; starts every 2nd trading day 2024-01..2026-04, as CFDFINAL2): days median / 90%,"
              " fees paid by then (median), median 1st payout, share never paid")
        for (n, lev), o in res.items():
            d50, d90, fee, first, unpaid = o["fp"]
            print(f"  {n:40s} {lev:>4d} {d50:>5.0f} {d90:>5.0f} {fee:>7,.0f} {first:>7,.0f} {unpaid:>6.0%}")
    print("\nReference, same engine (CFDBOOK 2024-26 $/yr): Finotive 1-Phase Pro, Finotive 1-Phase, WSFunded Ultra, "
          "FunderPro 29,828, Hola Prime, FundingPips (see docs/jx_runs/cfdbook_20261221.txt)")


def BK_main_setup():
    """The setup part of CFDBOOK.main (tick ΔR table, boost/lever tables, simulator, regime x1, FunderPro cap)."""
    import ast

    import pandas as pd

    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    BO.setup()
    t = pd.read_csv(L.OUT_CSV)
    t["T"] = t.rule.str[2:].astype(int)
    L._G["dr4"] = L.load_dr4(t)
    T2._G["H"] = None
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    L._G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                    for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    L._G["lever"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                     for ln in open("docs/jx_runs/cfdlever_20261219.txt") if ln.strip().startswith("LEVER|")}
    L._G["sim"] = L.build_sim()
    import scripts.cfdregime_20261221 as RG
    RG._G["mult"], RG._G["cap"] = {}, 9.9
    CI.frame = BK.O.frame_cap


if __name__ == "__main__":
    main()
