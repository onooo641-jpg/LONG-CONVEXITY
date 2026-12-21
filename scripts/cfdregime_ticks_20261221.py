"""CFDREGIME Stage 2: the Stage 1 passes on the 2024-26 US100 tick replay with the bot's quote rule (real-fill $/yr).

Run: CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote.csv uv run python -u -m scripts.cfdregime_ticks_20261221
"""
from __future__ import annotations

import multiprocessing as mp

import scripts.cfdlever_20261219 as L
import scripts.cfdquote_20261221 as Q
import scripts.cfdregime_20261221 as RG

assert L.QUOTE == "prev"
PASSES = {"Finotive 1-Phase 100K": ("D", "up"), "FunderPro Classic 100K": ("T", "down")}
CUR = {"Finotive 1-Phase 100K": (("A1", None), 26561), "FunderPro Classic 100K": (("A1", 1.5), 31875)}


def one(job):
    n, v = job
    RG._G["mult"] = RG._G["mults"][RG.vname(v)]
    RG._G["cap"] = 9.9
    r = Q.one((n, CUR[n][0], RG.vname(v)))
    return r


def main():
    import pandas as pd
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    import ast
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
    CI.frame = RG.frame_m
    feat = RG.features(BO._G["NQ"])
    RG._G["mults"] = {RG.vname(v): RG.multipliers(feat, v) for v in RG.VARS}
    jobs = [(n, ("BASE",)) for n in PASSES] + [(n, v) for n, v in PASSES.items()]
    with mp.get_context("fork").Pool(4) as p:
        res = p.map(one, jobs)
    print("CFDREGIME Stage 2: 2024-26 real-fill $/yr on the US100 tick replay, bot quote rule; PASS needs >= 1.05x the"
          " current setting\n")
    d = {(n, tag): (v, a, b, c) for n, tag, v, a, b, c in res}
    for n, v in PASSES.items():
        _, a0, b0, c0 = d[(n, "BASE")]
        _, a1, b1, c1 = d[(n, RG.vname(v))]
        print(f"  {n:28s} current {a0:>8,.0f} (cash {c0:>6,.0f})   {RG.vname(v):7s} {a1:>8,.0f} (cash {c1:>6,.0f})"
              f"  {a1 / a0:.2f}x  16-20 bars {b1:>7,.0f}  -> {'STAGE 2 PASS' if a1 >= 1.05 * a0 else 'FAIL'}")


if __name__ == "__main__":
    main()
