"""CFDAHEAD (docs/PREREG_CFDAHEAD_20261225.md): bigger funded trades once four fees ahead, at the other CFD firms.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdahead_20261225"""
import multiprocessing as mp

import numpy as np

import scripts.cfdbestsize_20261224 as S
import scripts.cfdlast_20261224 as T                                        # also makes A.job keep the dates

F, K, A, C, G, Q = T.F, T.K, T.A, T.C, T.G, T.Q
CAP = {"Venus 1-Step 100K": (20, .02), "Finotive 1-Phase 100K": (12, .015), "Blueberry Prime 2-Step 100K": (8, .02), "WSFunded Ultra 100K": (8, .02),
       "BrightFunded Bright 100K": (12, .02), "FTMO 2-Step Swing 100K": (9, .02), "AIFO 2-Step 100K (waiting)": (20, .02),
       "CMC Direct 100K (waiting)": (20, .02), "Audacity Ability One 100K (waiting)": (12, .02)}
MULT, AHEAD, QS = (1.25, 1.5, 2.), 4, ("16-23", "24-26")
COL = ("mae_usd", "mfe_usd", "gross_pnl", "net_pnl", "fl_usd")
SIZES = lambda n: [z for z in (10, 100) if z in S.P[n]]


def cash(n, ev, z):
    """one event list -> money in and out of Jx's pocket at size z, as cfdbestsize.money (no FXIFY here)"""
    a = np.array([v for _, v in ev], float)
    pay = np.where(a > 0, a * z / 100, 0.)
    pay = np.where(pay < S.MINPAY.get(n, 0.), 0., pay - 15. * ((pay > 0) & (pay < 500) & (z != 100)))
    return pay - np.where(a < 0, -a, 0.) * S.P[n][z] / S.P[n][100]


def stats(n, ev, z):
    x = cash(n, ev, z)
    d = np.array([(w - ev[0][0]) / np.timedelta64(1, "D") if not hasattr(w - ev[0][0], "days") else (w - ev[0][0]).days for w, _ in ev], float)
    i = np.flatnonzero(x > 0)
    return x.sum() / S.YRS * .985, max(0., -np.cumsum(x).min()), x[d <= 365].sum(), d[i[0]] if len(i) else np.inf, -x[x < 0].sum() / S.YRS


def job(j):
    """-> {(size, arm): histories x stats}; arm 1 = today"""
    n, tr, q, seed, ms = j
    G["real"], G["nz"] = TR[tr], NZ
    A.NZ = NZ
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(seed)
    C.lay_paths()
    np.random.default_rng = old
    out, calls = {(z, m): [] for z in SIZES(n) for m in (1, *ms)}, [0]

    def frame(R, lev, risk, extra=0.0):
        f = FRAME(R, lev, risk, extra)
        calls[0] += 1
        if calls[0] % 2 == 0:                                                # A.job asks for the challenge frame first, then the funded one
            for m in ms:
                b = FRAME(R, max(lev, min(lev * m, CAP[n][0])), max(risk, min(risk * m, CAP[n][1])), extra)
                f.update({f"{m}_{c}": b[c] for c in COL})
        return f

    def sim(tf, *a, **kw):
        base = SIM(tf, *a, **kw)
        ev = sorted(base[4], key=lambda e: e[0])
        ent = tf.entry_ts.dt.tz_localize(None).to_numpy()
        for z in SIZES(n):
            c = np.cumsum(cash(n, ev, z))
            hit = np.flatnonzero((c >= AHEAD * S.P[n][z]) & (np.array([v for _, v in ev]) > 0))
            t0 = np.datetime64(ev[hit[0]][0], "ns") if len(hit) else None
            out[(z, 1)].append(stats(n, ev, z))
            for m in ms:
                e = ev
                if t0 is not None:
                    f, late = tf.copy(), ent > t0
                    for k in COL:
                        f[k] = np.where(late, tf[f"{m}_{k}"], tf[k])
                    e = sorted(SIM(f, *a, **kw)[4], key=lambda x: x[0])
                    x, y = ([(w, v) for w, v in s if np.datetime64(w, "ns") <= t0] for s in (ev, e))
                    assert x == y, (n, z, m, x[-2:], y[-2:])
                out[(z, m)].append(stats(n, e, z))
        return base
    G["sim"], C.frame = sim, frame
    try:
        A.job((n, q, 0.))
    finally:
        G["sim"], C.frame = SIM, FRAME
    return j, {k: np.array(v) for k, v in out.items()}


def row(o, b):
    p = lambda x: np.percentile(x[:, 1], 95)
    return (f"{b[:, 0].mean():8,.0f} -> {o[:, 0].mean():8,.0f} ({o[:, 0].mean() / b[:, 0].mean() - 1:+.0%}) | own cash typical {np.median(b[:, 1]):,.0f} -> {np.median(o[:, 1]):,.0f}, bad {p(b):,.0f} -> {p(o):,.0f}"
            f" | year 1 {np.median(b[:, 2]):,.0f} -> {np.median(o[:, 2]):,.0f} | red {np.mean(b[:, 2] < 0):.1%} -> {np.mean(o[:, 2] < 0):.1%} | days {np.median(b[:, 3]):.0f} | fees/yr {b[:, 4].mean():,.0f} -> {o[:, 4].mean():,.0f}")


def setup():
    global TR, NZ, SIM, FRAME
    t = K.trades()[0]
    yr = np.array([str(d)[:4] for d in t.day])
    px0 = float(t.px.iloc[-1])
    C.setup()
    NZ = G["nz"]
    Q.reset_engine()
    SIM, FRAME = G["sim"], C.frame
    A.BK = {n: A.book()[n] for n in CAP}
    s = T.slip(t, yr)
    TR = {"full": F.worse(s, 1, px0), "57": F.worse(T.shrink(s, yr, T.SHARE), 1, px0), "half": F.worse(T.shrink(s, yr, .5), 1, px0)}
    so = np.flatnonzero(s.pts <= -.98 * s.S)
    b = TR["57"].copy()
    i = b.index[np.random.default_rng(7).choice(so, int(len(so) * .01), replace=False)]
    b.loc[i, "pts"] = -2.5 * b.S[i]
    b["mae"] = np.maximum(b.mae, -b.pts)
    TR["bad"] = b


def checks(g, base_edges=True):
    """g(edge, market) -> (new, today) stats; -> list of failed checks (docs/PREREG_CFDAHEAD_20261225.md)"""
    bad, p = [], lambda x: np.percentile(x[:, 1], 95)
    for q in (QS if base_edges else QS[:1]):
        o, b = g("57", q)
        bad += [f"{q} {w}" for w, c in (("profit < +10%", o[:, 0].mean() < 1.1 * b[:, 0].mean()), ("days", np.median(o[:, 3]) > np.median(b[:, 3])),
                ("own cash", np.median(o[:, 1]) > np.median(b[:, 1]) + .5), ("bad own cash", p(o) > p(b) + .5),
                ("year 1", np.median(o[:, 2]) < np.median(b[:, 2])), ("red", np.mean(o[:, 2] < 0) > np.mean(b[:, 2] < 0) + .01)) if c]
        bad += [f"{q} {e} edge" for e in ("full", "half") if base_edges and g(e, q)[0][:, 0].mean() < g(e, q)[1][:, 0].mean()]
    st = [[x[:, 0].mean() for x in g("bad", q)] for q in (QS if base_edges else QS[:1])]
    return bad + (["bad stops"] if sum(o for o, _ in st) < sum(b for _, b in st) else [])


def main():
    setup()
    pick = {}
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(n, e, "16-23", x, MULT) for n in CAP for e in ("57", "bad") for x in (61, 62)]))
        g = lambda n, e, z, m: np.concatenate([r[(n, e, "16-23", x, MULT)][(z, m)] for x in (61, 62)])
        print("STAGE 1, 2016-23, seeds 61-62")
        for n in CAP:
            rel = {}
            for m in MULT:
                for e in ("57", "bad"):
                    rel[(m, e)] = np.mean([g(n, e, z, m)[:, 0].mean() / g(n, e, z, 1)[:, 0].mean() for z in SIZES(n)])
                for z in SIZES(n):
                    print(f"  {n} | ${z}K | x{m} | {row(g(n, '57', z, m), g(n, '57', z, 1))}")
            ok = [m for m in MULT if rel[(m, "bad")] >= 1]
            best = max(ok, key=lambda m: rel[(m, "57")], default=None)
            go = best is not None and rel[(best, "57")] >= 1.1
            print(f"  {n}: {'x' + str(best) if best else 'none'} {'goes on' if go else 'STOPS'} ({', '.join(f'x{m} {rel[(m, chr(53) + chr(55))] - 1:+.0%}, bad stops {rel[(m, chr(98) + chr(97) + chr(100))] - 1:+.0%}' for m in MULT)})", flush=True)
            if go:
                pick[n] = best
        S2 = range(63, 67)
        r = dict(p.imap_unordered(job, [(n, e, q, x, (m,)) for n, m in pick.items() for e in TR for q in QS for x in S2]))
    print("STAGE 2, seeds 63-66")
    for n, m in pick.items():
        g = lambda e, q, z, a: np.concatenate([r[(n, e, q, x, (m,))][(z, a)] for x in S2])
        for z in SIZES(n):
            bad, st = [], []
            for e in ("57", "full", "half", "bad"):
                for q in QS:
                    o, b = g(e, q, z, m), g(e, q, z, 1)
                    print(f"  {n} | ${z}K | x{m} | {e:4s} | {q} | {row(o, b)}")
                    if e == "57":
                        bad += [f"{q} {w}" for w, c in (("profit < +10%", o[:, 0].mean() < 1.1 * b[:, 0].mean()), ("days", np.median(o[:, 3]) > np.median(b[:, 3])),
                                ("own cash", np.median(o[:, 1]) > np.median(b[:, 1]) + .5), ("bad own cash", np.percentile(o[:, 1], 95) > np.percentile(b[:, 1], 95) + .5),
                                ("year 1", np.median(o[:, 2]) < np.median(b[:, 2])), ("red", np.mean(o[:, 2] < 0) > np.mean(b[:, 2] < 0) + .01)) if c]
                    elif e == "bad":
                        st.append((b[:, 0].mean(), o[:, 0].mean()))
                    elif o[:, 0].mean() < b[:, 0].mean():
                        bad.append(f"{q} {e} edge")
            if sum(v for _, v in st) < sum(v for v, _ in st):
                bad.append("bad stops")
            print(f"RESULT {n} ${z}K x{m}:", "PASS" if not bad else "FAIL: " + "; ".join(bad), flush=True)


if __name__ == "__main__":
    main()
