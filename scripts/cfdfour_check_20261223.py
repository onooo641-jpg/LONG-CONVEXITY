"""CFDBIG2 Addendum C check: a separate, simple day-by-day simulator (no shared account code) for the four new firms.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdfour_check_20261223
"""
import copy
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.cfdfour_20261223 as X

L, C = X.L, X.L.C
G = C._G
#            size, fee, targets, daily, max, lev, trade days, good days, cycle, funded days, refund, news rule, risk
F = {"FTMO Standard 100K 1%": ("FTMO 2-Step 100K", 1e5, 594., (.10, .05), .05, .10, 20, 4, 0, 14, 0, True, True, .01),
     "FTMO Swing 100K 0.75%": ("FTMO 2-Step 100K low leverage", 1e5, 594., (.10, .05), .05, .10, 6, 4, 0, 14, 0, True, False, .0075),
     "FTMO Swing 200K 0.75%": ("FTMO 2-Step 200K", 2e5, 1188., (.10, .05), .05, .10, 6, 4, 0, 14, 0, True, False, .0075),
     "BrightFunded 100K 1%": ("BrightFunded 2-Step Bright 100K", 1e5, 524.7, (.08, .05), .04, .08, 8, 0, 3, 14, 0, False, True, .01),
     "BrightFunded 100K 0.75%": ("BrightFunded 2-Step Bright 100K", 1e5, 524.7, (.08, .05), .04, .08, 8, 0, 3, 14, 0, False, True, .0075),
     "The5ers 100K 1%": ("The5ers High Stakes 100K", 1e5, 545., (.10, .05), .05, .10, 8, 0, 3, 14, 0, False, True, .01),
     "The5ers 100K 0.75%": ("The5ers High Stakes 100K", 1e5, 545., (.10, .05), .05, .10, 8, 0, 3, 14, 0, False, True, .0075)}


def simple(spec, path, extra):
    """One account at a time, bought again after a loss. Dates: the path's trades on the 2024-26 calendar the engine uses."""
    _, size, fee, tg, dl, dd, lev, tdays, gdays, cyc, _, refund, news, risk = spec
    days = G["days"]
    phase, bal, nd, ng, start, cash, low = 0, 0., 0, 0, None, -fee, -fee
    refunded, pays = False, 0
    for i, sh in zip(*path):
        S, px, pts, mae, mfe = G["rows"][i]
        day = days[i] + pd.Timedelta(days=int(sh))
        if phase == 2 and start is not None and (day - start).days >= cyc and bal > 0:   # paid before the day's trade
            cash += .8 * bal
            pays += 1
            if refund and not refunded:
                cash, refunded = cash + fee, True
            bal, start = 0., day
        q = min(risk * size / S, lev * size / px)
        cost = q * (.000075 * px + extra)
        pnl = q * pts - cost
        if news and G["nz"][i] and pnl > 0:                      # as the engine: a win closed in the 10:00 news window counts zero
            pnl = 0.
        if phase < 2:
            need = (tg[phase] + .0005) * size - bal
            miss = ng < gdays
            if need <= 0:
                need = .0055 * size if miss else 0.
            elif miss:
                need = max(need, .0055 * size)
            if need > 0 and q * mfe >= need + cost:
                pnl = need
        if min(-q * mae, pnl) <= -dl * size or bal + min(-q * mae, pnl) <= -dd * size:
            phase, bal, nd, ng, start, refunded = 0, 0., 0, 0, None, False
            cash -= fee
            low = min(low, cash)
            continue
        if phase == 2 and start is None:
            start = day
        bal += pnl
        nd += 1
        ng += pnl >= .005 * size
        if phase < 2 and bal >= tg[phase] * size and nd >= tdays and ng >= gdays:
            phase, bal, nd, ng = phase + 1, 0., 0, 0
    y = cash / 2.83
    return (y * .985 if y > 0 else y), -low


def one(j):
    k, q, x = j
    v = np.array([simple(F[k], p, x) for p in G["paths"][q]])
    n = F[k][0]
    R, lev = copy.deepcopy(X.table()[n][0]), F[k][6]
    R["tlock"] = True
    nz = G["nz"].copy()
    if not F[k][12]:
        G["nz"] = np.zeros_like(nz)
    t = C.frame(R, lev, F[k][13], x)
    e = np.array([G["sim"](C.lay(t, p), R, C.LO, C.HI, te=C.lay(t, p))[:2] for p in G["paths"][q]])
    G["nz"] = nz
    return k, q, x, v[:, 0].mean(), np.median(v[:, 1]), e[:, 0].mean(), np.median(e[:, 1]), np.mean(e[:, 0] < 0)


def main():
    C.setup()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    L.B.engine()
    G["days"] = list(pd.to_datetime(G["real"].day))
    G["real"] = G["real"].reset_index(drop=True)
    G["rows"] = G["real"][["S", "px", "pts", "mae", "mfe"]].to_numpy(float).tolist()
    print("account | pool, extra points | simple simulator $/yr, cash | engine $/yr, cash, losing histories")
    with mp.get_context("fork").Pool(4) as p:
        for o in p.imap(one, [(k, q, x) for k in F for q in ("16-23", "24-26") for x in (0., 1., 2.)], chunksize=1):
            print("  {:26s} {} +{:.0f} | {:>7,.0f} {:>6,.0f} | {:>7,.0f} {:>6,.0f} {:.0%}".format(*o), flush=True)


if __name__ == "__main__":
    main()
