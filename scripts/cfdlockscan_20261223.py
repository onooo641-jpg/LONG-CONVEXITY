"""CFDBIG2 Part 1 LOCKSCAN (docs/PREREG_CFDBIG2_20261223.md): every coded CFD program with the challenge closing at the target.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdlockscan_20261223
"""
import copy
import os
import multiprocessing as mp

import numpy as np

import scripts.cfdbig_20261223 as B
import scripts.cfdboot_20261223 as C
import scripts.cfdboost_20261218 as BO
import scripts.cfddeep_firms_20261217 as D
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdfirms4_20261221 as F4
import scripts.cfdrescue_20261222 as RS

G = C._G
SAFE = bool(os.environ.get("LOCK_SAFE"))                        # Correction A: at most 1% risk in every phase
ER, RF = (.01, .015, .02), (.005, .0075, .01, .0125, .015)
P = {}
for src in (D.FIRMS, F3.programs(), *[v for k, v in F4.BATCH.items() if k not in ("16d", "3g")]):
    for n, v in src.items():
        P[n] = (v[0], v[1])


def runs(n, pool, er, rf, extra, nh, lock):
    R, lev = copy.deepcopy(P[n][0]), P[n][1]
    R["tlock"] = lock
    x = extra + (BO.COMM_USD.get(n, 1.0) * BO.COMM.get(n, 0.0))
    te, tf = C.frame(R, lev, er, x), C.frame(R, lev, rf, x)
    return np.array([G["sim"](C.lay(tf, p), R, C.LO, C.HI, te=C.lay(te, p))[:2] for p in G["paths"][pool][:nh]])


def job(j):
    try:
        return j, runs(*j)
    except Exception as e:                                      # a rule shape this engine does not know: reported, not hidden
        return j, repr(e)


def main():
    C.setup()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    B.engine()
    cap = {n: RS.CAPS.get(n, (.02, .015)) for n in P}
    if SAFE:
        cap = {n: (min(a, .01), min(b, .01)) for n, (a, b) in cap.items()}
    with mp.get_context("fork").Pool(4) as p:
        s1 = dict(p.imap_unordered(job, [(n, "24-26", min(.015, cap[n][0]), min(.01, cap[n][1]), 0.0, 30, k) for n in P for k in (False, True)], chunksize=2))
        key = lambda n, k: (n, "24-26", min(.015, cap[n][0]), min(.01, cap[n][1]), 0.0, 30, k)
        bad = {n: s1[key(n, True)] for n in P if isinstance(s1[key(n, True)], str)}
        live = [n for n in P if n not in bad and s1[key(n, True)][:, 0].mean() >= 5000]
        print(f"programs {len(P)}; not simulated {len(bad)}; dropped at Stage 1 {len(P) - len(bad) - len(live)}; alive {len(live)}", flush=True)
        for n, e in bad.items():
            print("  not simulated:", n, e[:90])
        print("  dropped:", "; ".join(f"{n} {s1[key(n, True)][:, 0].mean():,.0f}" for n in P if n not in bad and n not in live))
        cells = {n: [(e, r) for e in ER for r in RF if e <= cap[n][0] + 1e-9 and r <= cap[n][1] + 1e-9] or [cap[n]] for n in live}
        g = dict(p.imap_unordered(job, [(n, "16-23", *c, 1.0, 30, True) for n in live for c in cells[n]], chunksize=2))
        ch = {n: max(cells[n], key=lambda c: g[(n, "16-23", *c, 1.0, 30, True)][:, 0].mean()) for n in live}
        W = [("16-23", 1.0), ("24-26", 0.0), ("24-26", 1.0), ("24-26", 2.0)]
        r = dict(p.imap_unordered(job, [(n, q, *ch[n], e, 200, k) for n in live for q, e in W for k in ((True, False) if e == 1.0 else (True,))], chunksize=1))
    out = []
    for n in live:
        v = {(q, e): C.stat(r[(n, q, *ch[n], e, 200, True)]) for q, e in W}
        o = {q: C.stat(r[(n, q, *ch[n], 1.0, 200, False)])[0] for q in ("16-23", "24-26")}
        a = v[("24-26", 1.0)]
        why = [w for w, ok in (("<10K", a[0] >= 10_000), ("cash", a[0] >= 2 * a[3]), ("lose>10%", a[2] <= .10), ("16-23<0", v[("16-23", 1.0)][0] >= 0), ("+2pt", v[("24-26", 2.0)][0] > 0)) if not ok]
        out.append((n, ch[n], v, o, why))
    out.sort(key=lambda x: (bool(x[4]), -x[2][("24-26", 1.0)][0]))
    print("\nprogram | risk challenge/funded | 24-26 mean +0 / +1 / +2 (+1 without lock) | lose | cash 50%/90% | 16-23 +1 (without lock) | verdict")
    for n, c, v, o, why in out:
        a = v[("24-26", 1.0)]
        print(f"  {n:62s} {c[0]:.1%}/{c[1]:.2%} {v[('24-26', 0.0)][0]:>7,.0f} {a[0]:>7,.0f} {v[('24-26', 2.0)][0]:>7,.0f} ({o['24-26']:>7,.0f}) {a[2]:>4.0%} {a[3]:>6,.0f}/{a[4]:>6,.0f}"
              f" {v[('16-23', 1.0)][0]:>7,.0f} ({o['16-23']:>7,.0f})  {'PASS' if not why else 'fail ' + ','.join(why)}")


if __name__ == "__main__":
    main()
