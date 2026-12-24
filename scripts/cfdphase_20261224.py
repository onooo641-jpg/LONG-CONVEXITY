"""CFDPHASE (docs/PREREG_CFDPHASE_20261224.md): stop width per phase and a target that waits out the news minutes.
(env as cfdlast) uv run python -u -m scripts.cfdphase_20261224"""
import copy
import multiprocessing as mp

import numpy as np

import scripts.cfdlast_20261224 as T
import scripts.cfdluck2_20261224 as L

F, K, A, C, G, Q, FP, N = T.F, T.K, T.A, T.C, T.G, T.Q, T.FP, T.N
COLS = ["S", "px", "pts", "mae", "mfe"]
BASE = ((.125, 1., False), (.125, 1., .015))                               # funded (stop, target distance, NH), challenge (stop, target distance, risk)
FUND = [(f, k, n) for f in (.10, .125, .15, .20, .25) for k in (1., 1.5) for n in (False, True)]
CHAL = [(f, 1., e) for f in (.075, .10, .125, .15, .20) for e in (.012, .015, .018)]
FEE = 77.


def build(x):
    """-> rows S, px, pts, mae, mfe, minutes held, stopped; one per day"""
    f, k, nh = x
    out = []
    for i, rng in zip(IDX, RNG):
        o, h, l, c = BARS[:, i, 5:]                                        # from 09:35
        d = np.sign(BARS[3, i, 4] - BARS[0, i, 0])
        px, S = o[0], f * rng
        adv, fav = ((px - l), (h - px)) if d > 0 else ((h - px), (px - l))
        hit = np.nan_to_num(fav, nan=-1.) >= k * rng
        if nh:
            hit[20:30] = False                                             # 09:55-10:05: no target
        s, t = np.flatnonzero(np.nan_to_num(adv, nan=-1.) >= S), np.flatnonzero(hit)
        s, t = (s[0] if len(s) else 999), (t[0] if len(t) else 999)
        stop = s <= t and s < 999
        if stop:
            pts, e = -max(S, (px - o[s]) * d), s
        elif t < 999:
            pts, e = (max(k * rng, (o[t] - px) * d) if nh and t == 30 else k * rng), t
        else:
            e = np.flatnonzero(np.isfinite(c))[-1]
            pts = (c[e] - px) * d
        out.append((S, px, pts, max(S if stop else np.nanmax(adv[:e + 1]), 0., -pts), max(0., np.nanmax(fav[:e]) if e else 0., pts), e, stop))
    return x, np.array(out, float)


def table(x):
    r = RAW[x]
    h = REAL.copy()
    h[COLS] = r[:, :5]
    st = r[:, 6] > 0
    h.loc[st, "pts"] = np.minimum(h.pts, -(h.S + (U - 1) * .125 * RNG))[st]     # slip in points, the same for every width
    h["mae"] = np.maximum(h.mae, -h.pts)
    return h, (r[:, 5] >= 20) & (r[:, 5] < 30) & (r[:, 2] > 0)


def shrunk(h, edge):
    if edge != 1:
        z = h.copy()
        for q, m in POOLM.items():
            k = m & (h.pts > 0).to_numpy()
            z.loc[k, "pts"], z.loc[k, "mfe"] = h.pts[k] * W[(q, edge)], np.maximum(h.mfe[k] * W[(q, edge)], h.pts[k] * W[(q, edge)])
        h = z
    return F.worse(h, 1, PX0)


def job(j):
    (fu, ch), q, seed, edge = j
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(seed)
    G["real"] = REAL
    C.lay_paths()
    np.random.default_rng = old
    (tf, nz), (te, _) = table(fu), table((*ch[:2], False))
    tf, te, base = shrunk(tf, edge), shrunk(te, edge), C.frame

    def frame(R, lev, risk, extra=0.0):
        chal = risk == ch[2]
        G["real"], G["nz"] = (te, np.zeros(len(te), bool)) if chal else (tf, nz)
        return base(R, lev, risk, extra)
    C.frame = frame
    A.BK = copy.deepcopy(T.BK)
    R, lev, risk, skip = A.BK[N]
    T.limit(R, .02)
    A.BK[N] = (R, lev, (ch[2], risk[1]), skip)
    A.NZ = nz
    evs = A.job((N, q, 0.))[2]
    C.frame = base
    o = []
    for e in evs:
        x = np.array([-FEE if v < 0 else v / 10 - (15 if v < 5000 else 0) for _, v in e])
        dd = np.array([(w - e[0][0]).days if hasattr(w - e[0][0], "days") else (w - e[0][0]) / np.timedelta64(1, "D") for w, _ in e], float)
        i = np.flatnonzero(x > 0)
        o.append((x.sum() / T.YRS * .985, -x[:i[0]].sum() if len(i) else np.inf, dd[i[0]] if len(i) else np.inf, max(0., -np.cumsum(x).min()), x[dd <= 365].sum(), -x[x < 0].sum() / T.YRS))
    return j, np.array(o)


def stat(o):
    """profit/yr, median days, 95% fees to a payout, share within $750, typical out of pocket, year 1 median, year 1 bad, fees/yr"""
    return (o[:, 0].mean(), np.median(o[:, 2]), np.sort(o[:, 1])[int(np.ceil(.95 * len(o))) - 1], np.mean(o[:, 1] <= 750), np.median(o[:, 3]), np.median(o[:, 4]), np.percentile(o[:, 4], 5), o[:, 5].mean())


HEAD = "profit/yr | days | fees 95% | within $750 | out of pocket | year 1 typical / bad | fees/yr"
fmt = lambda s: f"{s[0]:6,.0f} | {s[1]:3.0f} | {s[2]:5,.0f} | {s[3]:6.1%} | {s[4]:4,.0f} | {s[5]:6,.0f} / {s[6]:6,.0f} | {s[7]:4,.0f}"


def prepare():
    global BARS, IDX, RNG, REAL, U, PX0, POOLM, W, RAW
    days, BARS = L.tables("NQ")
    t = K.trades()[0]
    at = {d: i for i, d in enumerate(days)}
    ix = [at.get(np.datetime64(d, "D"), -1) for d in t.day]
    ok = np.array([i >= 0 and np.isfinite(BARS[[0, 3, 0], i, [0, 4, 5]]).all() and np.isfinite(BARS[3, i, 5:]).sum() > 100 and BARS[0, i, 0] != BARS[3, i, 4] for i in ix])
    REAL = t[ok].reset_index(drop=True)
    IDX, RNG = np.array(ix)[ok], REAL.S.to_numpy() / .125
    yr = np.array([str(d)[:4] for d in REAL.day])
    r = (-t.pts / t.S)[(t.day.astype(str) >= "2024").to_numpy() & (t.pts <= -.98 * t.S).to_numpy()].to_numpy()
    U, PX0 = np.maximum(np.random.default_rng(5).choice(r, len(REAL)), 1.), float(REAL.px.iloc[-1])
    POOLM = {q: (yr >= lo) & (yr < hi) for q, (lo, hi) in K.POOL.items()}
    with mp.get_context("fork").Pool(4) as p:
        RAW = dict(p.imap_unordered(build, sorted({*FUND, *((*c[:2], False) for c in CHAL)})))
    h, W = table(BASE[0])[0], {}
    for q, m in POOLM.items():
        z, c, S = h.pts[m].to_numpy(), FP.FRAC * h.px[m].to_numpy(), h.S[m].to_numpy()
        k = z > 0
        for e in (.66, .5):
            W[(q, e)] = (K.rr(h)[m].sum() * e + (c / S).sum() - (z[~k] / S[~k]).sum()) / (z[k] / S[k]).sum()
    C.setup()
    Q.reset_engine()
    T.BK = A.book()
    G["skip"], G["real"] = np.zeros(len(REAL), bool), REAL


def run(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, jobs))


def main():
    prepare()
    print(f"{len(REAL)} days; trade average, points per $ of position (x 10,000), after costs: funded setting | 2016-23 | 2024-26")
    for x in FUND:
        h = table(x)[0]
        v = (h.pts / h.px - FP.FRAC) * 1e4
        print(f"  {x} | " + " | ".join(f"{v[m].mean():5.2f} (t {v[m].mean() / v[m].std() * m.sum() ** .5:.2f})" for m in POOLM.values()))
    q = "16-23"
    r = run([((f, BASE[1]), q, 1, .66) for f in FUND])
    b = stat(r[(BASE, q, 1, .66)])
    fine = lambda s: s[1] <= b[1] and s[2] <= b[2] and s[3] >= b[3]
    print("STEP 1, funded, 2016-23 seed 1:", HEAD)
    for f in FUND:
        s = stat(r[((f, BASE[1]), q, 1, .66)])
        print(f"  {str(f):22s} | {fmt(s)} | {s[0] / b[0] - 1:+.0%} {'' if fine(s) else 'not allowed'}")
    fu = max((f for f in FUND if fine(stat(r[((f, BASE[1]), q, 1, .66)]))), key=lambda f: stat(r[((f, BASE[1]), q, 1, .66)])[0])
    r = run([((fu, c), q, 1, .66) for c in CHAL])
    print("STEP 2, challenge, with funded", fu)
    for c in CHAL:
        s = stat(r[((fu, c), q, 1, .66)])
        print(f"  {str(c):22s} | {fmt(s)} | {s[0] / b[0] - 1:+.0%} {'' if fine(s) else 'not allowed'}")
    ch = max((c for c in CHAL if fine(stat(r[((fu, c), q, 1, .66)]))), key=lambda c: stat(r[((fu, c), q, 1, .66)])[0], default=BASE[1])
    new = (fu, ch)
    print("CHOSEN funded", fu, "challenge", ch)
    arms = {"today": BASE, "chosen": new, "funded change only": (fu, BASE[1])}
    cells = {"16-23": (5, 6), "24-26": (1, 5, 6)}
    r = run([(a, q, s, e) for a in {*arms.values()} for q in cells for s in cells[q] for e in (.66, 1.)])
    print("CONFIRMATION:", HEAD)
    good = True
    for e in (.66, 1.):
        for q in cells:
            z = {n: stat(np.concatenate([r[(a, q, s, e)] for s in cells[q]])) for n, a in arms.items()}
            for n, s in z.items():
                print(f"  edge {e:.0%} {q} {n:20s} | {fmt(s)} | {s[0] / z['today'][0] - 1:+.0%}")
            a, c = z["today"], z["chosen"]
            good &= c[0] > a[0] if e == 1 else c[0] >= 1.1 * a[0] and c[1] <= a[1] and c[2] <= a[2] and c[4] <= a[4]
    print("RESULT:", "PASS" if good else "FAIL")


if __name__ == "__main__":
    main()
