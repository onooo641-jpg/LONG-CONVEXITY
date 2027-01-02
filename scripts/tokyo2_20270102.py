"""TOKYO stage 2 (docs/PREREG_TOKYO_20270102.md): the real Tokyo trade and the real Nasdaq trade of the same day on plan C.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.tokyo2_20270102 check | pick | judge ..."""
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np
import pandas as pd

import scripts.finestop_20261231 as F
import scripts.tokyobar_20270102 as B
from scripts.tokyo_20270102 import bars, score

Q = F.Q
DAY, LAST = 1440, 354                                                      # last bar held: 14:54 Tokyo
KEEP = .57                                                                 # surviving share of the measured edge, as on the Nasdaq


def trade(m, d, S, slip=0.):
    """entry at the open of 09:06, stop S (first), target 8 S, flat at the close of 14:54 -> entry price, points, worst and best open result"""
    k = sorted(x for x in m if 6 <= x <= LAST)
    if not k:
        return None
    px, mae, mfe = m[k[0]][0], 0., 0.
    for x in k:
        o, h, l, c = m[x]
        adv, fav = (px - l, h - px) if d > 0 else (h - px, px - l)
        if adv >= S:
            pts = -(max(S, (px - o) * d) + slip * S)
            return px, pts, max(mae, -pts), mfe
        mfe = max(mfe, min(fav, 8 * S))
        mae = max(mae, adv)
        if fav >= 8 * S:
            return px, 8 * S, mae, 8 * S
    pts = (c - px) * d
    return px, pts, max(mae, -pts), max(mfe, pts)


def load_trades():
    """one row per day with prices: day, S, px, pts, mae, mfe, eff"""
    t = pd.read_csv("data/public/cfdopen2_trades.csv", parse_dates=["day"])
    t = t[t["index"] == "NIKKEI"].sort_values("day")
    g, out = np.random.default_rng(7), []
    x = Q.RAW["now"] if "RAW" in vars(Q) and "now" in Q.RAW else Q.build("now")
    st = ~Q.OLD & (x[:, 2] < -x[:, 0] * .999)
    SL = -x[st, 2] / x[st, 0] - 1                                           # slip beyond the stop, in stops, as measured on the Nasdaq's ticks
    for _, r in t.iterrows():
        m = bars(r.day)
        if not m:
            continue
        d, e = score(m)
        if not np.isfinite(e) or not d:
            continue
        y = trade(m, d, r.S, g.choice(SL))
        if y:
            out.append((r.day, r.S, *y, e))
    return pd.DataFrame(out, columns=["day", "S", "px", "pts", "mae", "mfe", "eff"])


def shrink(t, keep=KEEP, bp=1.5):
    """winners shortened so that `keep` of the average after costs is left: on all mornings and on clean ones, the harsher factor counts, per period"""
    t = t.copy()
    old = (t.day < "2024-01-01").to_numpy()
    c = t.px * bp * 1e-4
    w = np.ones(len(t))
    for m in (old, ~old):
        fs = []
        for pick in (m & (t.eff >= .5).to_numpy(),):
            g, k = ((t.pts - c) / t.S).to_numpy()[pick], t.pts.to_numpy()[pick] > 0
            a = (t.pts / t.S).to_numpy()[pick]
            want = g.mean() * keep if g.mean() > 0 else g.mean()
            fs.append((want + (c / t.S).to_numpy()[pick].mean() - a[~k].sum() / len(a)) / (a[k].sum() / len(a)))
        w[m] = min(1., *fs)
    up = t.pts > 0
    t.loc[up, "pts"] = (t.pts * w)[up]
    t.loc[up, "mfe"] = np.maximum(t.mfe * w, t.pts)[up]
    return t


def install(tk, bp, share, flagged=.5):
    """trade lists twice as long: place M + i = the Tokyo trade on the day of Nasdaq trade i; -> which days have one (clean only)"""
    N, P = Q.N, Q.N._P
    B.OLDP = getattr(B, "OLDP", None) or dict(P)
    P.update(B.OLDP)
    Q.use(*F.TAB["now", "66"])
    exec(B.patch(Q.A.T.x), N.__dict__)
    full = P["t"]["66"]
    M, k = len(P["ent"]), len(full["S"])
    ent = np.array(P["ent"])
    at = {d: n for n, d in enumerate(tk.day.to_numpy().astype("datetime64[D]").astype(int))}
    j = np.array([at.get(int(e // DAY), -1) for e in ent])
    on = (j >= 0) & np.where(j >= 0, tk.eff.to_numpy()[j] >= flagged, False)
    a = {c: np.where(j >= 0, tk[c].to_numpy(float)[j], 1.) for c in ("S", "px", "pts", "mae", "mfe")}
    a["pts"] = a["pts"] - a["px"] * (bp * 1e-4 - P["FRAC"])                  # the engine itself charges FRAC
    a["mae"] = np.maximum(a["mae"] + a["px"] * (bp * 1e-4 - P["FRAC"]), -a["pts"])
    P["t"] = {**P["t"], "66": {c: [*full[c], *np.zeros(M - k), *a[c]] for c in full}}
    P["ent"] = [*P["ent"], *(ent // DAY * DAY + 6).tolist()]
    P["ex"] = [*P["ex"], *(ent // DAY * DAY + LAST + 1).tolist()]
    P["eff"] = [*P["eff"], *[1.] * M]
    for c in ("NEWS", "zone", "cal", "speech", "slip", "cal2", "fomc", "skip", "late", "fedday"):
        v = np.asarray(P[c])
        P[c] = np.r_[v, np.full(M, 9. if c == "slip" else 0, v.dtype if c != "slip" else float)]
    N.M0, N.PHI, N.SAFE = M, share, B.SAFE
    return on, M


def paths(q, s, k):
    """as the simulator, but the early period starts in 2018, when the Japanese prices start"""
    T = Q.G.T
    old = dict(Q.N.POOLS)
    Q.N.POOLS["16-23"] = ("2018-03-01", old["16-23"][1])
    try:
        return T.paths_y(q, s, k, Q.A.WEEKS)
    finally:
        Q.N.POOLS.update(old)


def job(j):
    """arm = None (today) or (challenge risk, funded risk before the first payout, Tokyo share); bp = cost of the Tokyo trade; keep"""
    from dataclasses import replace
    arm, q, z, bp, keep, s, k = j
    G, N = Q.G, Q.N
    on, M = install(shrink(RAW, keep), bp, arm[2] if arm else 1.)
    er, rf = arm[:2] if arm else (.014, .014)
    f = (lambda p: [y for i, sh in p for y in (((M + i, sh), (i, sh)) if on[i] else ((i, sh),))]) if arm else (lambda p: p)
    b = replace(G.T.V[G.C.FP][1], er=er, rf00=rf, cc=.5, **(N.QUICK if z else {}))
    out = []
    for p in paths(q, s, k):
        w = G.Leave(f(p), None, b, "66", None) if hasattr(G, "Leave") else None
        if w is None:
            ev, _, lo = G.first(G.FP, f(p), "66", z, Q.A.never)
        else:
            w.first, w.rule, w.ea, w.quit = True, None, None, Q.A.never
            ev, _, lo = w.run()
        out.append(Q.A.totals(ev, lo, 154.5))
    return j, np.array(out, float)


def many(J):
    with mp.get_context("fork").Pool(4) as P:
        return dict(P.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


def line(y):
    d = y[:, 1]
    return (f"first year {y[:, 0].mean():5,.0f} (typical {np.median(y[:, 0]):5,.0f}) | paid {np.mean(d < 366):.1%} | day of the paid: average {d[d < 366].mean():5.1f}, typical {np.median(d[d < 366]):3.0f} | "
            f"by 45/60/90 {np.mean(d <= 45):.0%}/{np.mean(d <= 60):.0%}/{np.mean(d <= 90):.0%} | own cash {y[:, 2].mean():5.1f} | below zero {np.mean(y[:, 0] < 0):.1%} | two years {y[:, 3].mean():6,.0f}")


def main():
    global RAW
    F.setup()
    RAW = load_trades()
    if ARGS[0] == "check":
        r = many([(a, q, False, 1.5, KEEP, 3175, 60) for a in (None, (.014, .014, 0.), (.014, .014, 1.)) for q in Q.N.POOLS])
        for q in Q.N.POOLS:
            o = r[None, q, False, 1.5, KEEP, 3175, 60]
            f = lambda a: int((abs(r[a, q, False, 1.5, KEEP, 3175, 60] - o) > 1e-6).any(1).sum())
            print(q, "histories of 60 that differ from today: Tokyo with size 0 (must be 0)", f((.014, .014, 0.)), "| with Tokyo", f((.014, .014, 1.)))


if __name__ == "__main__":
    main()
