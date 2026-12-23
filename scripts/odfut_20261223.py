# ruff: noqa: I001
"""CFDBIG2 Part 3 ODFUT (docs/PREREG_CFDBIG2_20261223.md): the CFD opening bot on MNQ at the futures firms.

uv run python -u -m scripts.odfut_20261223
"""
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.lucid_levers_879_20261208 as P879  # noqa: F401
import scripts.firmfit_20261208 as FF
import scripts.ps9_elevate_20261209 as EL
import scripts.ttp_reopen_20261209 as TT
import scripts.cfdaudit_20261218 as A
import scripts.cfdboost_20261218 as BO
import scripts.cfdimprove_20261217 as CI

M = FF.M
COMM, SLIP = 1.24, .25                                          # repo default round turn per MNQ; one tick each way
G, FIRMS = {}, ("Lucid", "Topstep", "DayTraders $105", "Elevate X", "TTP Prime")
CELLS = [(r, k, tp) for r in (300, 600, 900, 1300) for k in (4, 8) for tp in (None, 1000.0, 1500.0, 3000.0)]


def book(risk, k, tp, late):
    """tp = take-profit in dollars per day (order fixed at entry); the stop's own minute never counts as a target fill."""
    c = G["c"]
    arrs, MM = c["arrs"], c["M"]
    h, l, cl, ts = arrs
    out = []
    for s in c["st"].get(("OD", 575), []):
        m = MM.get(pd.Timestamp(s["day"]), np.nan)
        if not np.isfinite(m) or m <= 0:
            continue
        S, d, e = .125 * m, s["drive"], s["e"] + late
        if e >= s["last"]:
            continue
        px = cl[e] + d * SLIP
        n = min(int(risk // (S * 2)), 40)
        if n < 1:
            continue
        kk = k if tp is None else min(k, (tp + COMM * n) / (2 * n * S))
        g = CI.leg(arrs, e, s["last"], px, d, S, kk, False)
        pts = g["pts"] - (SLIP if g["kind"] != "target" else 0.0)
        gross = 2 * n * pts
        out.append((ts[e], ts[g["x"]], gross, gross - COMM * n, n, 2 * n * g["mae"], 2 * n * max(g["mfe"], 0.0)))
    t = pd.DataFrame(out, columns=["entry_ts", "exit_ts", "gross_pnl", "net_pnl", "contracts", "mae_usd", "mfe_usd"])
    for x in ("entry_ts", "exit_ts"):
        t[x] = pd.to_datetime(t[x]).dt.tz_localize("UTC") if pd.to_datetime(t[x]).dt.tz is None else pd.to_datetime(t[x])
    t["trading_date"] = t.entry_ts.dt.tz_convert("America/New_York").dt.date
    return t[t.entry_ts >= "2016-01-01"].reset_index(drop=True)


def price(firm, t, w):
    if firm == "Elevate X":
        return EL.price([t] * 5, w, 5, EL.STD)
    if firm == "TTP Prime":
        FF._B[("OD", 0, False)] = t
        return TT.price("OD", 0, False, w, 5)
    return FF.price(firm, [t] * 5, w)


def job(j):
    firm, c, late, w = j
    return j, price(firm, book(*c, late), w)


def main():
    BO.setup()
    A.DR.clear()
    G["c"] = BO._G["NQ"]
    t = book(900, 8, None, 0)
    print("trades", len(t), "per year 2024-26 at $900:", round(t[t.entry_ts >= "2024"].net_pnl.sum() / 2.83), "2021-23:", round(t[(t.entry_ts >= "2021") & (t.entry_ts < "2024")].net_pnl.sum() / 3))
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(f, c, lt, "VALIDATE") for f in FIRMS for c in CELLS for lt in (0, 1)]))
        v = {(f, c): min(r[(f, c, lt, "VALIDATE")][0] for lt in (0, 1)) for f in FIRMS for c in CELLS}
        ch = {f: max(CELLS, key=lambda c: v[(f, c)]) for f in FIRMS}
        r.update(p.imap_unordered(job, [(f, ch[f], lt, w) for f in FIRMS for lt in (0, 1) for w in ("HOLDOUT", "SEARCH")]))
    print("5 accounts per firm, net $/yr, worse of on time and 1 minute late. choice by 2021-23")
    for f in FIRMS:
        c = ch[f]
        q = {w: (min(r[(f, c, lt, w)][0] for lt in (0, 1)), max(r[(f, c, lt, w)][1] for lt in (0, 1))) for w in ("SEARCH", "VALIDATE", "HOLDOUT")}
        cash = max(q["VALIDATE"][1], q["HOLDOUT"][1])
        ok = q["HOLDOUT"][0] >= 3000 and q["VALIDATE"][0] >= 0 and cash <= 15000
        print(f"  {f:16s} risk ${c[0]} target {c[1]}S daily cap {c[2]}: 2016-20 {q['SEARCH'][0]:>8,.0f} | 2021-23 {q['VALIDATE'][0]:>8,.0f} | 2024-26 {q['HOLDOUT'][0]:>8,.0f} | cash {cash:>7,.0f} -> {'PASS' if ok else 'fail'}"
              f"   (cells > 0 on 2021-23: {np.mean([v[(f, x)] > 0 for x in CELLS]):.0%})")


if __name__ == "__main__":
    main()
