"""PLAN1015 (docs/PREREG_PLAN1015_20261227.md): COSTLIM=1 uv run python -u -m scripts.plan1015_20261227"""
import glob
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.fp_budget154b_20261226 as B
from ict import data as D

C, N = B.C, B.N
FRAC1 = None


def bars(mk):
    if mk == "NQ":
        return LOAD("1m", False)
    return pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(f"data/raw/{mk}_v_0_1m_*.parquet"))]).drop_duplicates("ts").sort_values("ts")


def table(b, lo, hi, today):
    """the bot's trade per day from futures bars, prices rescaled so that the last one is today's"""
    b = b[(b.ts >= f"{int(lo[:4]) - 1}-10-01") & (b.ts < hi)].copy()
    k = today / float(b.close.iloc[-1])
    b[["open", "high", "low", "close"]] *= k
    t = b.ts.dt.tz_convert("America/New_York")
    mn = (t.dt.hour * 60 + t.dt.minute).to_numpy()
    m = (mn >= 570) & (mn < 955)
    x = pd.DataFrame({c: b[c].to_numpy(float)[m] for c in ("open", "high", "low", "close")})
    x["m"], x["day"], x["ts"] = mn[m], t.dt.date.to_numpy()[m], b.ts.dt.tz_convert("UTC").dt.tz_localize(None).to_numpy()[m]
    g = x.groupby("day").agg(h=("high", "max"), l=("low", "min"), n=("m", "size"))
    g = g[g.n >= 200]
    med, out = (g.h - g.l).rolling(20).median().shift(1), []
    for day, z in x.groupby("day"):
        M, mi = med.get(day, np.nan), z.m.to_numpy()
        j = np.searchsorted(mi, 576)
        if str(day) < lo or not np.isfinite(M) or mi[0] != 570 or j >= len(mi):
            continue
        O, H, L, Z, T = (z[c].to_numpy() for c in ("open", "high", "low", "close", "ts"))
        mv, S = Z[j - 1] - O[0], .125 * M
        if not mv:
            continue
        d, e = np.sign(mv), O[j]
        up, dn = (H[j:] - e, e - L[j:]) if d > 0 else (e - L[j:], H[j:] - e)
        a, q = (int(np.argmax(v)) if v.any() else 10**6 for v in (dn >= S, up >= 8 * S))
        i = min(a, q, len(up) - 1)
        pts = -S if a <= q and a < 10**6 else 8 * S if q < 10**6 else d * (Z[-1] - e)
        out.append((T[j - 1], T[j + i], S, e, pts, max(dn[:i + 1].max(), 0) if a > q or a == 10**6 else S, max(up[:i + 1].max(), 0), day, abs(mv) / (H[:j].max() - L[:j].min())))
    r = pd.DataFrame(out, columns="ent ex S px pts mae mfe day eff".split())
    r["ent"], r["ex"] = r.ent.astype("datetime64[ns]"), r.ex.astype("datetime64[ns]")
    return b, r


def shrink(h, share):
    h, z, c, s = h.copy(), h.pts.to_numpy(), 7.5e-5 * h.px.to_numpy(), h.S.to_numpy()
    k = z > 0
    x = (((z - c) / s).sum() * share + (c / s).sum() - (z[~k] / s[~k]).sum()) / (z[k] / s[k]).sum()
    h["pts"], h["mfe"] = np.where(k, z * x, z), np.where(k, np.maximum(h.mfe * x, z * x), h.mfe)
    return h


def install(b, r, ref, px0):
    p, worse = N._P, lambda d: d.assign(pts=d.pts - d.px / px0, mfe=np.maximum(d.mfe - d.px / px0, d.pts - d.px / px0))
    s, st = r.copy(), (r.pts <= -.98 * r.S).to_numpy()
    s.loc[st, "pts"] = -s.S[st] * np.random.default_rng(5).choice(ref["slip"], st.sum())
    s["mae"] = np.maximum(s.mae, -s.pts)
    TR = {"full": worse(s), "66": worse(shrink(s, .57))}
    ny = r.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York")
    m = (ny.dt.hour * 60 + ny.dt.minute).to_numpy()
    wk = np.array([d - pd.Timedelta(days=d.weekday()) for d in r.day])
    D.load = lambda *a, **k: b
    d = dict(TR=TR, NEWS=(r.pts > 0).to_numpy() & (m >= 595) & (m <= 605) & (np.random.default_rng(9).random(len(r)) < ref["news"]), cap=ref["cap"], FRAC=ref["FRAC"], YRS=ref["YRS"], LO=ref["LO"], HI=ref["HI"], wk=wk, real=r.drop(columns="eff"))
    import pickle
    p.clear()
    old = pickle.load
    pickle.load = lambda f: d
    try:
        N.load()
    finally:
        pickle.load = old
    p["eff"] = r.eff.tolist()
    return {e: ((t.pts - 7.5e-5 * t.px) / t.S).to_numpy() for e, t in TR.items()}


def free(j):
    """the same plan without a limit on tries"""
    q, s, e = j
    F, a = B.V[C.FP]
    from dataclasses import replace
    a = C.ends(F, replace(a, er=.014, rf00=.014), 0)
    return j, np.array([N.stats(C.World(p, F, a, e, None).run()) for p in N.paths(q, s)])


def show(tag, q, edges):
    J, K = [(q, s, 0, e, C.FP, B.BASE) for e in edges for s in (1901, 1902, 1903)], [(q, s, e) for e in edges for s in (1901, 1902, 1903)]
    with mp.get_context("fork").Pool(4) as p:
        r, f = dict(p.map(B.job, J, 1)), dict(p.map(free, K, 1))
    o = {}
    for e in edges:
        x, y = (np.concatenate(v) for v in ([r[j] for j in J if j[3] == e], [f[j] for j in K if j[2] == e]))
        o[e] = y[:, 0].mean()
        print(f"{tag:12s} {'57% edge' if e == '66' else 'full    '} | $154: {B.show(x)}\n{'':21s} | no limit: ${y[:, 0].mean():,.0f} a year, first payout day {N.med(y[:, 2]):.0f}, own cash {N.med(y[:, 3]):.0f} / {N.med(y[:, 3], .95):.0f}, first year below zero {np.mean(y[:, 4] < 0):.0%}", flush=True)
    return o


if __name__ == "__main__":
    LOAD = D.load
    C.R.load()
    B.V = C.arms()
    p, r = N._P, N._P["real"]
    y = np.array([str(x)[:4] for x in r.day])
    st, new = (r.pts <= -.98 * r.S).to_numpy(), y >= "2024"
    m = (r.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York").dt.hour * 60 + r.ex.dt.minute).to_numpy()
    ten = (r.pts > 0).to_numpy() & (m >= 595) & (m <= 605)
    ref = {k: p[k] for k in ("cap", "FRAC", "YRS", "LO", "HI")} | dict(slip=(-r.pts / r.S)[new & st].to_numpy(), news=p["NEWS"][ten].mean())
    px0 = float(r.px.iloc[-1])
    print(f"today's price {px0:,.0f}; share of winners closed 09:55-10:05 that news days cancel {ref['news']:.0%} ({p['NEWS'].sum()} of {len(r)} trades)")
    base = {q: show(f"table {q}", q, ("66", "full")) for q in ("16-23", "24-26")}
    old = r.assign(eff=p["eff"]).copy()
    for mk, lo, hi in (("NQ", "2016-01-01", "2024-01-01"), ("NQ", "2013-01-01", "2016-01-01"), ("ES", "2010-07-01", "2016-01-01"), ("YM", "2010-07-01", "2016-01-01")):
        b, t = table(bars(mk), lo, hi, px0)
        x = install(b, t, ref, px0)
        k = t.eff.to_numpy() >= .5
        yr = np.array([str(d)[:4] for d in t.day])
        tag = f"{mk} {lo[2:4]}-{int(hi[2:4]) - 1:02d}"
        print(f"\n{tag}: {len(t)} trades, stop {np.median(t.S / t.px):.3%} of price | after costs, in stops: " + "; ".join(f"{'57%' if e == '66' else e} clean {v[k].mean():+.3f} (t {v[k].mean() / v[k].std() * k.sum() ** .5:.1f}), messy {v[~k].mean():+.3f}" for e, v in x.items()))
        print("  clean by year, full edge: " + ", ".join(f"{z} {x['full'][k & (yr == z)].mean():+.2f}" for z in sorted(set(yr))))
        N.POOLS["now"] = (lo, hi)
        o = show(tag, "now", ("66", "full"))
        if lo[:4] == "2016":
            g = o["66"] / base["16-23"]["66"] - 1
            j = old.merge(t, on="day", suffixes=("", "2"))
            print(f"  BUILDER CHECK {g:+.1%} {'ok' if abs(g) <= .1 else 'NOT OK, no result'}; same result within 5% of a stop on {np.mean(abs(j.pts / j.S - j.pts2 / j.S2) < .05):.0%} of {len(j)} days")
