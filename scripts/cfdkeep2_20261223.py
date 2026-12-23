"""CFDKEEP2 (docs/PREREG_CFDKEEP2_20261223.md): Blueberry traded by hand (Part B, bars) and FXIFY Pay Later 200K (Part F, ticks).

    CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv CFDF4_FIRSTPAY=1 CFDCOMM_EVAL=1 [KEEP2=B|F] \
        uv run python -u -m scripts.cfdkeep2_20261223
"""
from __future__ import annotations

import copy
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdfirms4_20261221 as F4
import scripts.cfdfirms4b_20261221 as SB

F3, L = SB.F3, SB.L
BB = "Blueberry 1-Step Classic 100K official lev8 pd"
FX = "FXIFY PNPL 1-Step 100K official lev4 buf2"
FX2 = "FXIFY PNPL 1-Step 200K official lev4 buf2"
RISK = {BB: (.0075, .0075), FX: (.0075, .005), FX2: (.0075, .005)}


def setup():
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdimprove_20261217 as CI
    P = {n: F4.BATCH["22"][n] for n in (BB, FX)}
    r = copy.deepcopy(P[FX])
    r[0].update(size=200_000.0, activation=1029.0)
    P[FX2] = r
    F3.P.update(P)
    base = CI.choices
    CI.choices = lambda: {**base(), **{n: (("OD", 575), 0.125, 8) for n in P}}
    for n in P:
        A.SET[n] = (False, RISK[n][0], 0)
        CI.LEV[n] = P[n][1]
    SB.BK_main_setup()
    for n in P:
        L._G["best"][n] = (RISK[n][1], RISK[n][0], "none")


def hand(job):
    """One hand-trading cell on bars: entry D minutes after the signal bar, flat at `end` New York minutes."""
    D, end = job
    import scripts.cfdboost_20261218 as BO
    c = BO._G["NQ"]
    h, l, cl, ts = c["arrs"]
    mins = c["b"].minutes_from_midnight.to_numpy()
    out, late = [], 0
    orig = c.setdefault("st0", c["st"])          # a pool worker runs several jobs: always start from the untouched signals
    for s in orig[("OD", 575)]:
        e = s["e"] + D
        last = s["last"]
        if end is not None:
            k = s["e"] + int(np.searchsorted(mins[s["e"]:last + 1], end))
            last = min(last, k)
        if e >= last:
            continue
        late += mins[e] != mins[s["e"]] + D          # a missing minute bar shifts the entry; counted, kept
        out.append({**s, "e": e, "px": cl[e], "last": last, "ent": ts[e] if D else s["ent"]})
    c["st"] = {**orig, ("OD", 575): out}
    SB.BK.O._G["firm"], SB.BK.O._G["add"] = BB, ()
    L.FINAL.pop(BB, None)
    tf, te, rules = L.frames_lever(BB, None, "none", 1.0, False)
    R = L.rules_with(rules, None, "flat", .01, None)
    r = {w: L._G["sim"](tf, R, lo, hi, events=True, te=te) for w, (lo, hi) in SB.WINS.items()}
    fp = BO.first_pay(tf, te, R)
    return job, {w: (x[0], x[1]) for w, x in r.items()}, fp, len(out), late


def fx(job):
    n, spr = job
    import scripts.cfdboost_20261218 as BO
    BO.COMM[n], BO.COMM_USD[n] = (1.0 if spr else 0.0), float(spr)
    return job, SB.one((n, F3.P[n][1]))[1]


def main():
    part = os.environ.get("KEEP2", "BF")          # not sys.argv: an imported module rewrites it
    setup()
    ctx = mp.get_context("fork")
    if "B" in part:
        jobs = [(0, None)] + [(d, e) for e in (None, 720) for d in (1, 2, 3)]
        print("Part B: Blueberry 1-Step 100K by hand, 1-minute bars (2024-26 / 2021-23 / 2016-20 $/yr, cash 2024-26)")
        with ctx.Pool(4) as p:
            for (d, e), o, fp, n, late in p.map(hand, jobs, chunksize=1):
                print(f"  entry +{d} min, flat {'15:55' if e is None else '12:00'}  " + " ".join(f"{o[w][0]:>9,.0f}" for w in SB.WINS)
                      + f"  cash {o['2024-26'][1]:>7,.0f}  1st pay {fp[0]:.0f}/{fp[1]:.0f} d, never {fp[4]:.0%}  trades {n}, shifted {late}")
    if "F" in part:
        jobs = [(BB, 0), (FX, 0)] + [(FX2, s) for s in (0, 1, 2, 3, 6)]      # 6 = raw feed at $6/lot (third-party), context
        print("Part F: ticks 2024-26, extra round-trip spread in points, both phases (2024-26 / 2021-23 / 2016-20 $/yr, cash 2024-26)")
        with ctx.Pool(4) as p:
            for (n, s), o in p.map(fx, jobs, chunksize=1):
                fp = o["fp"]
                print(f"  {n:48s} +{s} pt " + " ".join(f"{o[w][0]:>9,.0f}" for w in SB.WINS)
                      + f"  cash {o['2024-26'][1]:>7,.0f}  1st pay {fp[0]:.0f}/{fp[1]:.0f} d, fees {fp[2]:,.0f}, never {fp[4]:.0%}")


if __name__ == "__main__":
    main()
