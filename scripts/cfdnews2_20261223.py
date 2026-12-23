"""CFDNEWS2 (docs/PREREG_CFDNEWS2_20261223.md): Blueberry and FXIFY Pay Later 200K with no trade on news days.

    CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv CFDF4_FIRSTPAY=1 CFDCOMM_EVAL=1 \
        uv run python -u -m scripts.cfdnews2_20261223
"""
from __future__ import annotations

import datetime as dt
import json
import multiprocessing as mp

import scripts.cfdkeep2_20261223 as K
from scripts.cfdscale_20261217 import calendar_days

L, SB = K.L, K.SB
MON = {m: i for i, m in enumerate("January February March April May June July August September October November December".split(), 1)}


def fomc():
    out = set()
    for f in ("fomc_hist", "fomc_calendar"):
        d = json.load(open(f"data/public/{f}.json"))
        for m in (d["meetings"] if isinstance(d, dict) else d):
            mo = MON.get(m["month_end"]) or next(i for k, i in MON.items() if k[:3] == m["month_end"][:3])
            out.add(dt.date(m["year"], mo, m["day_end"]))
    return out


def ism():
    import pandas as pd
    out = set()
    for y in range(2010, 2027):
        for mo in range(1, 13):
            b = [d.date() for d in pd.bdate_range(f"{y}-{mo:02d}-01", periods=3)]
            out |= {b[0], b[2]}
    return out


def run(job):
    n, cell, c = job
    import scripts.cfdboost_20261218 as BO
    skip = {"N0": set(), "N1": ism() | fomc(), "N2": calendar_days() | ism() | fomc()}[cell]
    base = L.frames_lever.__wrapped__ if hasattr(L.frames_lever, "__wrapped__") else L.frames_lever

    def filt(*a, **k):
        tf, te, rules = base(*a, **k)
        keep = [d not in skip for d in tf.entry_ts.dt.tz_convert("America/New_York").dt.date]
        filt.n = (len(keep), len(keep) - sum(keep))
        return tf[keep].reset_index(drop=True), te[keep].reset_index(drop=True), rules
    filt.__wrapped__ = base
    L.frames_lever = filt
    BO.COMM[n], BO.COMM_USD[n] = (1.0 if c else 0.0), float(c)
    o = SB.one((n, K.F3.P[n][1]))[1]
    return job, o, filt.n


def main():
    K.setup()
    jobs = [(K.BB, "N0", 0), (K.BB, "N1", 0), (K.BB, "N2", 0)] + [(K.FX2, x, 0) for x in ("N0", "N1", "N2")] + [(K.FX2, "N2", 6)] \
        + [(K.FX2, "N2", c) for c in (1, 2, 3)] + [(K.BB, "N2", c) for c in (1, 2)]      # context rows, added after the first run
    print("Ticks 2024-26; $/yr 2024-26 / 2021-23 / 2016-20, cash 2024-26")
    with mp.get_context("fork").Pool(4) as p:
        for (n, cell, c), o, (tot, sk) in p.map(run, jobs, chunksize=1):
            fp = o["fp"]
            print(f"  {n:48s} {cell} ${c}/lot " + " ".join(f"{o[w][0]:>9,.0f}" for w in SB.WINS) + f"  cash {o['2024-26'][1]:>7,.0f}"
                  f"  1st pay {fp[0]:.0f}/{fp[1]:.0f} d, never {fp[4]:.0%}  skipped {sk} of {tot}")


if __name__ == "__main__":
    main()
