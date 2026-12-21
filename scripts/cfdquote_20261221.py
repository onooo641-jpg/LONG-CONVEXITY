"""CFDQUOTE pricing (docs/PREREG_TICKHARNESS_20261219.md Addendum B): every CFD account's real-fill $/yr on the tick
replay with the EA's own quote rule, at the settings left after B2 (limit entry kept only where re-adopted) and B3
(soft stop kept only where it does not lose to the intrabar stop).

Run: CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote.csv uv run python -u -m scripts.cfdquote_20261221
"""
from __future__ import annotations

import ast
import multiprocessing as mp
import os

import pandas as pd

import scripts.cfdlever_20261219 as L

assert L.QUOTE == "prev" and "eaquote" in L.OUT_CSV, "set CFDLEVER_QUOTE=prev and CFDLEVER_OUT to the EA-quote CSV"

# settings after Addendum B (entry variant, soft stop H or None)
AFTER = {"WSFunded Ultra 2-Phase 100K": ("LB60", None),
         "Finotive 1-Phase Pro 100K": ("LB60", None),
         "Finotive 1-Phase 100K": ("A1", None),          # B3: C1.25 off
         "FunderPro Classic 100K": ("A1", 1.5),          # B2: limit off; B3: C1.5 kept
         "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)": ("A1", None),
         "FundingPips 1-Step Flex 100K": ("A1", None)}
BEFORE = {"WSFunded Ultra 2-Phase 100K": ("LB60", None), "Finotive 1-Phase Pro 100K": ("LB60", None),
          "Finotive 1-Phase 100K": ("A1", 1.25), "FunderPro Classic 100K": ("LB30", 1.5),
          "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)": ("A1", None), "FundingPips 1-Step Flex 100K": ("A1", None)}


def one(job):
    n, (e, H), tag = job
    v = L.vname((e, H))
    L.FINAL.clear()
    if H is not None:
        L.FINAL[n] = f"C{H:g}"
    L._G["dr"] = {L.FINAL.get(n, "A1"): L._G["dr4"][v]}
    lever = L._G["lever"].get(n, (None, None, "flat", "none"))
    r = L.evaluate(n, lever, 1.0, True)
    return n, tag, v, r[1]["24-26"], r[1]["16-20"], r[2]


def main():
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    BO.setup()
    t = pd.read_csv(L.OUT_CSV)
    t["T"] = t.rule.str[2:].astype(int)
    L._G["dr4"] = {L.vname(v): {(r.date, int(r.T), int(r.h2)): (int(r.d), float((getattr(r, f"pts_{L.vname(v).replace('.', '_')}") - r.m_pts) / r.S))
                                for r in t.rename(columns=lambda c: c.replace(".", "_")).itertuples()} for v in L.VAR}
    T2._G["H"] = None
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    L._G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                    for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    L._G["lever"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                     for ln in open("docs/jx_runs/cfdlever_20261219.txt") if ln.strip().startswith("LEVER|")}
    L._G["sim"] = L.build_sim()
    jobs = [(n, BEFORE[n], "before") for n in AFTER] + [(n, AFTER[n], "after") for n in AFTER]
    with mp.get_context("fork").Pool(len(jobs)) as p:
        res = p.map(one, jobs)
    print("CFDQUOTE: real-fill $/yr on the tick replay with the EA's own quote rule (0 s delay, last tick at or before"
          " each decision), firm simulator as CFDLEVER L4\n")
    print(f"  {'account':52s} {'v1.25 settings':>16s} {'24-26':>8s}   {'after Addendum B':>16s} {'24-26':>8s} {'16-20':>8s} {'cash':>7s}")
    d = {(n, tag): (v, a, b, c) for n, tag, v, a, b, c in res}
    for n in AFTER:
        vb, ab, _, _ = d[(n, "before")]
        va, aa, ba, ca = d[(n, "after")]
        print(f"  {n:52s} {vb:>16s} {ab:>8,.0f}   {va:>16s} {aa:>8,.0f} {ba:>8,.0f} {ca:>7,.0f}")


if __name__ == "__main__":
    main()
