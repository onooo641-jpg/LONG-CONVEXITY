"""CFDBIG2 Addendum C, information: tries and days until the first payout, FTMO (Standard, Swing), BrightFunded, The5ers; +1 point, 2024-26 days.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdfour_tries_20261223
"""
import copy
import multiprocessing as mp

import numpy as np

import scripts.cfdfour_20261223 as X

L, C = X.L, X.L.C
G = C._G


def job(j):
    n, er, rf = j
    R, lev = copy.deepcopy(X.table()[n])
    R["tlock"] = True
    if n.startswith("FTMO") and "low" in n:
        G["nz"] = np.zeros_like(G["nz"])                          # Swing: no news rule
    te, tf = C.frame(R, lev, er, 1.0), C.frame(R, lev, rf, 1.0)
    tries, days, yr, cash, buys = [], [], [], [], []
    for p in G["paths"]["24-26"]:
        y, c, b, _, ev = G["sim"](C.lay(tf, p), R, C.LO, C.HI, te=C.lay(te, p), events=True)[:5]
        ev = sorted(ev, key=lambda e: e[0])
        k = next((i for i, e in enumerate(ev) if e[1] > 0 and abs(e[1] - R["fee"]) > 1e-6), None)
        tries.append(99 if k is None else sum(1 for e in ev[:k + 1] if e[1] < 0))
        days.append(np.nan if k is None else (ev[k][0] - ev[0][0]) / np.timedelta64(1, "D"))
        yr.append(y), cash.append(c), buys.append(b)
    t = np.array(tries)
    return (f"  {n:38s} {er:.2%}/{rf:.2%} mean {np.mean(yr):>7,.0f} cash {np.median(cash):>6,.0f} | first payout: median {np.nanmedian(days):.0f} days, {np.median(t):.0f} challenges bought"
            f"; paid within 1/2/3/5 challenges {np.mean(t <= 1):.0%}/{np.mean(t <= 2):.0%}/{np.mean(t <= 3):.0%}/{np.mean(t <= 5):.0%} | challenges bought a year {np.mean(buys) / 2.83:.1f}")


def main():
    C.setup()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    L.B.engine()
    J = [(n, *r) for n in ("FTMO 2-Step 100K", "FTMO 2-Step 100K low leverage", "BrightFunded 2-Step Bright 100K", "The5ers High Stakes 100K") for r in ((.005, .005), (.0075, .0075), (.01, .01))]
    with mp.get_context("fork").Pool(4, maxtasksperchild=1) as p:
        print("200 histories, 2024-26 days, +1 point. 'low leverage' = FTMO Swing (6x, no news rule)")
        for x in p.imap(job, J, chunksize=1):
            print(x, flush=True)


if __name__ == "__main__":
    main()
