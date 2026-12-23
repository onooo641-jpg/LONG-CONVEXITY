"""CFDBIG3 Part 2 (docs/PREREG_CFDBIG3_20261223.md): risk per phase and official scaling plans at FTMO Swing and BrightFunded.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdgrow_20261223
"""
import functools
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.cfdlockscan_20261223 as L

C = L.C
G = C._G
#        size, fee, t1, t2, daily, max, lev, trade days, good days, refund, news rule | scaling: +share, from split, later split, scale-ups before the later split
FIRM = {"FTMO Swing 100K": ((1e5, 594., .10, .05, .05, .10, 6., 4, 0, 1, 0), (.25, .90, .90, 1), (.0075, .0075)),
        "BrightFunded 100K": ((1e5, 524.7, .08, .05, .04, .08, 8., 0, 3, 0, 1), (.30, .80, 1.0, 3), (.01, .01))}


def sim(rows, nz, idx, day, spec, sc, rc, rf, extra, grow):
    """One account at a time, one trade a day. Money of a day is known at its close; scale-ups are asked on the first payout day after 4 months."""
    size0, fee, t1, t2, dl, dd, lev, tdays, gdays, refund, news = spec
    phase, bal, nd, ng, start, cash, low = 0, 0., 0, 0, -1, -fee, -fee
    refunded, tries, size, ups, wstart, wprofit, wpays = False, 1, size0, 0, -1, 0., 0
    mon, mstart, goodm, tot_ups, life = 0., -1, 0, 0, 0
    for j in range(len(idx)):
        S, px, pts, mae, mfe = rows[idx[j]]
        t = day[j]
        if phase == 2 and start >= 0 and t - start >= 14 and bal > 0:
            split = .8 if ups == 0 else (sc[1] if ups < sc[3] else sc[2])
            cash += split * bal
            wpays += 1
            if refund and not refunded:
                cash += fee
                refunded = True
            bal, start = 0., t
        if phase == 2 and grow and wstart >= 0:
            if t - mstart >= 30:
                goodm += mon > 0
                mon, mstart = 0., t
            if t - wstart >= 121:
                if wprofit >= .10 * size and wpays >= 2 and bal >= 0 and goodm >= 2 and size < 4 * size0:
                    size += sc[0] * size0
                    ups += 1
                    tot_ups += 1
                wstart, wprofit, wpays, goodm, mon, mstart = t, 0., 0, 0, 0., t
        risk = rf if phase == 2 else rc
        q = min(risk * size / S, lev * size / px)
        cost = q * (.000075 * px + extra)
        pnl = q * pts - cost
        if news and nz[idx[j]] and pnl > 0:
            pnl = 0.
        if phase < 2:
            need = ((t1 if phase == 0 else t2) + .0005) * size - bal
            miss = ng < gdays
            if need <= 0:
                need = .0055 * size if miss else 0.
            elif miss:
                need = max(need, .0055 * size)
            if need > 0 and q * mfe >= need + cost:
                pnl = need
        worst = min(-q * mae, pnl)
        if worst <= -dl * size or bal + worst <= -dd * size:
            phase, bal, nd, ng, start, refunded = 0, 0., 0, 0, -1, False
            size, ups, wstart = size0, 0, -1
            tries += 1
            cash -= fee
            low = min(low, cash)
            continue
        if phase == 2 and start < 0:
            start = wstart = mstart = t
            wprofit, wpays, goodm, mon = 0., 0, 0, 0.
        bal += pnl
        if phase == 2:
            wprofit += pnl
            mon += pnl
            life += 1
        nd += 1
        ng += pnl >= .005 * size
        if phase < 2 and bal >= (t1 if phase == 0 else t2) * size and nd >= tdays and ng >= gdays:
            phase, bal, nd, ng = phase + 1, 0., 0, 0
    return cash, -low, tries, tot_ups


@functools.lru_cache(None)
def run(k, q, x, rc, rf, grow=0, lev=None):
    spec, sc, _ = FIRM[k]
    spec = tuple(float(a) for a in (spec if lev is None else (*spec[:6], lev, *spec[7:])))
    v = np.array([sim(G["arr"], G["nz2"], i, d, spec, sc, rc, rf, x, grow) for i, d in G["lp"][q]])
    y = v[:, 0] / 2.83
    return np.where(y > 0, y * .985, y).mean(), v[:, 1].mean() * 0 + np.median(v[:, 1]), np.mean(v[:, 0] < 0), v[:, 2].mean() / 2.83, v[:, 3].mean()


_run = run


def _job(*a):
    return _run(*a)


def main():
    C.setup()
    r = G["real"].reset_index(drop=True)
    r = r.assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, r.pts))
    G["arr"] = r[["S", "px", "pts", "mae", "mfe"]].to_numpy(float).tolist()
    G["nz2"] = np.asarray(G["nz"]).astype(bool).tolist()
    days = pd.to_datetime(r.day).to_numpy("datetime64[D]").astype(np.int64)
    G["lp"] = {q: [(np.asarray(i).tolist(), (days[np.asarray(i)] + np.asarray(s, np.int64)).tolist()) for i, s in G["paths"][q]] for q in ("16-23", "24-26")}
    f = lambda v: f"{v[0]:>7,.0f} (cash {v[1]:>5,.0f}, lose {v[2]:>4.0%}, {v[3]:.1f} challenges/yr)"
    for k, (_, _, base) in FIRM.items():
        with mp.get_context("fork").Pool(4) as p:
            js = [(k, q, 1., a, b) for q in ("16-23", "24-26") for a in (.005, .0075, .01, .0125, .015) for b in (.005, .0075, .01, .0125)]
            pre = dict(zip(js, p.starmap(_job, js, chunksize=1)))
        globals()["run"] = (lambda pre: lambda *a: pre[a] if a in pre else _run(*a))(pre)
        print(f"\n== {k}: current {base[0]:.2%}/{base[1]:.2%}; +1 point")
        for q in ("16-23", "24-26"):
            print(f"  {q} current: +0 {f(run(k, q, 0., *base))} | +1 {f(run(k, q, 1., *base))}")
        cs = [(a, b) for a in (.005, .0075, .01, .0125, .015) for b in (.005, .0075, .01, .0125) if not (k[0] == "F" and max(a, b) > .01)]
        for q in ("16-23", "24-26"):
            print(f"  {q} grid (challenge/funded): " + "; ".join(f"{a:.2%}/{b:.2%} {run(k, q, 1., a, b)[0]:,.0f}" for a, b in cs))
        a0 = run(k, "16-23", 1., *base)
        best = max(cs, key=lambda c: run(k, "16-23", 1., *c)[0])
        o, n, n0 = run(k, "24-26", 1., *base), run(k, "24-26", 1., *best), run(k, "16-23", 1., *best)
        ok = n[0] >= 1.1 * o[0] and n0[0] >= 1.1 * a0[0] and n[2] <= .10 and n[1] <= 1.25 * o[1]
        print(f"  chosen {best}: 16-23 {f(n0)} | 24-26 {f(n)} | +0 24-26 {f(run(k, '24-26', 0., *best))} -> {'ADOPT' if ok else 'keep current'}")
        for c in {base, best}:
            for q in ("16-23", "24-26"):
                print(f"  scaling plan at {c}, {q}: " + " | ".join(f"+{x:.0f} {run(k, q, x, *c)[0]:,.0f} -> {run(k, q, x, *c, 1)[0]:,.0f} ({run(k, q, x, *c, 1)[4]:.1f} scale-ups per history)" for x in (0., 1., 2.)))


if __name__ == "__main__":
    main()
