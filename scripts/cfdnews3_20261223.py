"""CFDNEWS3 (docs/PREREG_CFDNEWS3_20261223.md): trade every day; the news rule hits only trades that exit in the window.

    CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv CFDF4_FIRSTPAY=1 CFDCOMM_EVAL=1 \
        uv run python -u -m scripts.cfdnews3_20261223
"""
from __future__ import annotations

import multiprocessing as mp

import pandas as pd

import scripts.cfdnews2_20261223 as N

K, L, SB = N.K, N.L, N.SB
_BASE = L.frames_lever
W = 3


def violating(tf):
    x = tf.exit_ts.dt.tz_convert("America/New_York")
    d, m = x.dt.date, x.dt.hour * 60 + x.dt.minute
    ten, two = N.calendar_days() | N.ism(), N.fomc()
    return (d.isin(ten) & m.between(600 - W, 600 + W - 1)) | (d.isin(two) & m.between(840 - W, 840 + W - 1))


def run(job):
    n, cell, c = job
    import scripts.cfdboost_20261218 as BO
    st = {}

    def fr(*a, **k):
        tf, te, rules = _BASE(*a, **k)
        v = violating(tf)
        for f in (tf, te):
            if cell == "H1":
                f.loc[v & (f.net_pnl > 0), "net_pnl"] = 0.0
            if cell == "H2":
                for col in ("net_pnl", "gross_pnl"):
                    f.loc[v, col] = -.05 * rules["size"]
                for col in ("mae_usd", "fl_usd"):
                    f.loc[v, col] = .05 * rules["size"]
        d = tf.entry_ts.dt.tz_convert("America/New_York").dt.tz_localize(None)
        r = d >= "2024-01-01"
        days = d[v & r].dt.normalize()
        st.update(n=int(r.sum()), v=int((v & r).sum()), win=int((v & r & (_BASE(*a, **k)[0].net_pnl > 0)).sum()),
                  mx=max([int(((days >= x) & (days < x + pd.Timedelta(days=14))).sum()) for x in days] or [0]))
        return tf, te, rules
    L.frames_lever = fr
    BO.COMM[n], BO.COMM_USD[n] = (1.0 if c else 0.0), float(c)
    return job, SB.one((n, K.F3.P[n][1]))[1], st


def main():
    K.setup()
    jobs = [(n, x, 0) for n in (K.BB, K.FX2) for x in ("H0", "H1", "H2")] + [(n, "H1", c) for n in (K.BB, K.FX2) for c in (1, 2, 3, 6)]
    print("Ticks 2024-26; $/yr 2024-26 / 2021-23 / 2016-20, cash 2024-26")
    with mp.get_context("fork").Pool(4) as p:
        for (n, cell, c), o, s in p.map(run, jobs, chunksize=1):
            fp = o["fp"]
            print(f"  {n:48s} {cell} +{c} " + " ".join(f"{o[w][0]:>9,.0f}" for w in SB.WINS) + f"  cash {o['2024-26'][1]:>7,.0f}"
                  f"  1st pay {fp[0]:.0f}/{fp[1]:.0f} d, fees {fp[2]:,.0f}, first {fp[3]:,.0f}, never {fp[4]:.0%}"
                  f"  2024-26: {s['v']} of {s['n']} trades in window ({s['win']} winners), most in 14 days {s['mx']}")


if __name__ == "__main__":
    main()
