"""CFDTIER (docs/PREREG_CFDTIER_20261224.md): FundingPips' tiered funded leverage at each account size.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdtier_20261224
(TIER=B: Addendum B, bigger only after the first payout; TIER=C: Addendum C, the same with the bot's pause on)"""
import copy
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdlast_20261224 as T

F, K, A, C, G, Q, FP, N = T.F, T.K, T.A, T.C, T.G, T.Q, T.FP, T.N
CONTRACT, STEP = 20., .01
TIERS = [(.05, 50), (.10, 30), (.15, 25), (.25, 20), (.50, 10), (1e9, 5)]
SIZES = {5: (.02, 52.), 10: (.02, 77.), 25: (.03, 255.), 50: (.03, 353.), 100: (.03, 666.)}
PART = os.environ.get('TIER', 'A')
SEEDS = {'A': (1, 5, 6), 'B': (7, 8, 9, 10), 'C': (11, 12, 13, 14)}.get(PART, ())
COL = ('mae_usd', 'mfe_usd', 'gross_pnl', 'net_pnl', 'fl_usd')
ANCHOR = '        if P.get("basis", "equity") == "equity":\n'
PAUSE = """        if (funded and fu.get("coast") is not None and st["bal"] >= max(fu["coast"], fu.get("min_pay", 0.0)) * size
                and not (fu.get("coast1") and any(_a > 0 for _, _a in ev))):
            st["days"] += 1
            continue
"""
STR = '(fu["strike"][2] if st.get("struck") else fu["split"])'


def max_lots(room, px):
    """largest position whose cumulative tiered margin is at most `room` dollars"""
    lo = 0.
    for hi, lev in TIERS:
        per = CONTRACT * px / lev
        if room <= (hi - lo) * per:
            return lo + room / per
        room -= (hi - lo) * per
        lo = hi


def cap(k, px):
    """notional cap as a multiple of the account: margin at most two-thirds of the account"""
    return max_lots(2 / 3 * k * 1000, px) * CONTRACT * px / (k * 1000)


def engine():
    """strikes that never expire: 80% -> 40% -> 20% -> closed (a 4-part strike rule); other rules untouched"""
    b0 = C.L.build_sim

    def bs(s=None):
        if s is not None:
            assert s.count(STR) == 1 and s.count(ANCHOR) == 1
            s = s.replace(ANCHOR, PAUSE + ANCHOR)                          # as cfdcoast; no effect unless funded['coast'] is set
            s = s.replace(STR, f'((.8, .4, .2)[min(st["strikes"], 2)] if len(fu.get("strike") or ()) == 4 else {STR})')
        return b0(s)
    C.L.build_sim = bs
    try:
        Q.reset_engine()
    finally:
        C.L.build_sim = b0


def job(j):
    k, lev, risk, tr, strike, q, seed, *sw = j                          # sw: (bigger after payout 1?, pause level, pause only until payout 1?)
    switch, coast, coast1 = (*sw, None, None)[:3] if sw else (0, None, None)
    G["real"], G["nz"] = TR[tr], NEWS
    A.NZ = NEWS
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(seed)
    C.lay_paths()
    np.random.default_rng = old
    d, unit = G["real"], CONTRACT * STEP * 100 / k                          # the engine runs $100K: one lot step of the real account, scaled

    def frame(R, lv, rk, extra=0.0):
        f = T.FRAME(R, lv, rk, extra)
        u = np.minimum(rk * R["size"] / d.S, lv * R["size"] / d.px).to_numpy()
        m = np.floor(u / unit + 1e-9) * unit / u
        out = {a: v * m for a, v in f.items()}
        if switch and rk == risk:                                          # funded trades: also carry today's size, used until the first payout
            C.frame, keep = plain, C.frame
            out.update({"b_" + a: v for a, v in frame(R, 5., .009, extra).items()})
            C.frame = keep
        return out

    def sim2(tf, *a, **kw):
        if "b_net_pnl" not in tf:
            return SIM(tf, *a, **kw)
        now = tf.copy()
        for c in COL:
            now[c] = tf["b_" + c]
        r = SIM(now, *a, **kw)
        pay = [np.datetime64(w, "ns") for w, v in r[4] if v > 0]
        if not pay:
            return r
        big = (tf.entry_ts.dt.tz_localize(None).to_numpy() > min(pay))
        for c in COL:
            now[c] = np.where(big, tf[c], tf["b_" + c])
        r2 = SIM(now, *a, **kw)
        x, y = ([(w, v) for w, v in q[4] if np.datetime64(w, "ns") <= min(pay)] for q in (r, r2))
        assert x == y, (x[-3:], y[-3:])
        return r2
    plain = frame
    SIM = SIM0
    G["sim"] = sim2
    C.frame = frame
    A.BK = copy.deepcopy(BK)
    R, l0, r0, sk = A.BK[N]
    T.limit(R, SIZES[k][0])
    if strike:
        R["funded"]["strike"] = (.01, 3, .4, "stay")
    if coast:
        R["funded"].update(coast=coast, coast1=coast1)
    A.BK[N] = (R, (l0[0], lev), (r0[0], risk), sk)
    o, s = [], k / 100
    for e in A.job((N, q, 0.))[2]:
        x = np.array([-SIZES[k][1] if v < 0 else v * s - (15 if v * s < 500 else 0) for _, v in e])
        dd = np.array([(w - e[0][0]).days if hasattr(w - e[0][0], "days") else (w - e[0][0]) / np.timedelta64(1, "D") for w, _ in e], float)
        i = np.flatnonzero(x > 0)
        o.append((x.sum() / T.YRS * .985, -x[:i[0]].sum() if len(i) else np.inf, dd[i[0]] if len(i) else np.inf, max(0., -np.cumsum(x).min()), x[dd <= 365].sum(), -x[x < 0].sum() / T.YRS, x[i[0]] if len(i) else np.nan))
    return j, np.array(o)


def stat(o):
    """profit/yr, days, fees to a payout 95%, share within $750, typical out of pocket, year 1 typical, year 1 bad, fees/yr, first payout, red after year 1"""
    return (o[:, 0].mean(), np.median(o[:, 2]), np.sort(o[:, 1])[int(np.ceil(.95 * len(o))) - 1], np.mean(o[:, 1] <= 750), np.median(o[:, 3]),
            np.median(o[:, 4]), np.percentile(o[:, 4], 5), o[:, 5].mean(), np.nanmedian(o[:, 6]), np.mean(o[:, 4] < 0))


HEAD = "profit/yr | days | fees 95% | within $750 | out of pocket | year 1 typical / bad | fees/yr | first payout | red after year 1"
fmt = lambda s: f"{s[0]:7,.0f} | {s[1]:3.0f} | {s[2]:5,.0f} | {s[3]:6.1%} | {s[4]:5,.0f} | {s[5]:7,.0f} / {s[6]:7,.0f} | {s[7]:5,.0f} | {s[8]:5,.0f} | {s[9]:5.1%}"


def main():
    global TR, BK, NEWS, SIM0
    t = K.trades()[0]
    yr = np.array([str(d)[:4] for d in t.day])
    px0 = float(t.px.iloc[-1])
    C.setup()
    engine()
    BK, SIM0 = A.book(), G["sim"]
    NEWS = T.news(t)
    G["skip"] = np.zeros(len(t), bool)
    s = T.slip(t, yr)
    TR = {"full": F.worse(s, 1, px0), "66": F.worse(T.shrink(s, yr, T.SHARE), 1, px0)}
    so = np.flatnonzero(s.pts <= -.98 * s.S)
    b = TR["66"].copy()
    i = b.index[np.random.default_rng(7).choice(so, int(len(so) * .01), replace=False)]
    b.loc[i, "pts"] = -2.5 * b.S[i]
    b["mae"] = np.maximum(b.mae, -b.pts)
    TR["bad"] = b
    c = {k: cap(k, px0) for k in SIZES}
    need = (.009 * t.px / t.S)
    print(f"last price {px0:,.0f}; funded cap as a multiple of the account: " + ", ".join(f"{k}K {v:.1f}x" for k, v in c.items()))
    print(f"0.9% risk needs {need.median():.1f}x on a typical day; days cut by the 5x cap {np.mean(need > 5):.0%}, by the 10K cap {np.mean(need > c[10]):.0%}; average risk at 5x {np.minimum(.009, 5 * t.S / t.px).mean():.2%}")
    lots = np.minimum(.009 * 1e4 / t.S, c[10] * 1e4 / t.px) / CONTRACT * (t.px / px0)
    mg = lambda L: sum(max(0., min(L, h) - l) * CONTRACT * px0 / v for l, (h, v) in zip((0, .05, .10, .15, .25, .5), TIERS))
    print(f"10K position at today's price: {lots.median():.2f} lots typical, margin {mg(lots.median()):,.0f}; largest {lots.max():.2f} lots, margin {mg(lots.max()):,.0f}")
    if PART == 'B':
        return part_b(c)
    if PART == 'C':
        return part_c(c)
    J = [(k, lv, rk, e, False, q, s) for k in SIZES for lv, rk in ((5., .009), (c[k], .009), (c[k], .008)) for e in ("66", "full") for q in K.POOL for s in SEEDS]
    J += [(k, lv, rk, e, st, q, s) for k in SIZES for lv, rk in ((5., .009), (c[k], .009), (c[k], .008)) for e, st in (("66", True), ("bad", False)) for q in K.POOL for s in SEEDS]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, J))
    print("account | case | market | arm |", HEAD, "| change")
    case = {("66", False): f"{T.LAB} edge", ("full", False): "full edge", ("66", True): f"{T.LAB}, strikes apply", ("bad", False): f"{T.LAB}, 1% bad stops"}
    for k in SIZES:
        z = {}
        for e, w in case.items():
            for q in K.POOL:
                for nm, lv, rk in (("today 5x", 5., .009), ("tiers 0.9%", c[k], .009), ("tiers 0.8%", c[k], .008)):
                    z[(nm, e, q)] = v = stat(np.concatenate([r[(k, lv, rk, *e, q, s)] for s in SEEDS]))
                    print(f"  {k}K | {w:18s} | {q} | {nm:10s} | {fmt(v)} | {v[0] / z[('today 5x', e, q)][0] - 1:+.0%}")
        for nm in ("tiers 0.9%", "tiers 0.8%"):
            bad = []
            for q in K.POOL:
                a, b = z[("today 5x", ("66", False), q)], z[(nm, ("66", False), q)]
                bad += [f"{q} {n}" for n, f in (("profit < +10%", b[0] < 1.1 * a[0]), ("days", b[1] > a[1]), ("fees 95%", b[2] > a[2]), ("within $750", b[3] < a[3]), ("out of pocket", b[4] > a[4])) if f]
                bad += [f"{q} full edge"] if z[(nm, ("full", False), q)][0] <= z[("today 5x", ("full", False), q)][0] else []
            for e in (("66", True), ("bad", False)):
                m = lambda n: sum(z[(n, e, q)][0] for q in K.POOL)
                bad += [case[e]] if m(nm) < m("today 5x") else []
            print(f"RESULT {k}K {nm}:", "PASS" if not bad else "FAIL: " + "; ".join(bad))


def part_b(c):
    case = {("66", False): f"{T.LAB} edge", ("full", False): "full edge", ("66", True): f"{T.LAB}, strikes apply", ("bad", False): f"{T.LAB}, 1% bad stops"}
    arms = {"today 5x": lambda k: ((5., .009), ()), "0.8% after payout 1": lambda k: ((c[k], .008), (1,)), "0.8% from day one": lambda k: ((c[k], .008), ())}
    key = lambda n, k, e, q, s: (k, *arms[n](k)[0], *e, q, s, *arms[n](k)[1])
    ks = (5, 10, 25, 50)
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [key(n, k, e, q, s) for n in arms for k in ks for e in case for q in K.POOL for s in SEEDS]))
    print("account | case | market | arm |", HEAD, "| change")
    for k in ks:
        z = {}
        for e, w in case.items():
            for q in K.POOL:
                for n in arms:
                    z[(n, e, q)] = v = stat(np.concatenate([r[key(n, k, e, q, s)] for s in SEEDS]))
                    print(f"  {k}K | {w:18s} | {q} | {n:19s} | {fmt(v)} | {v[0] / z[('today 5x', e, q)][0] - 1:+.0%}")
        bad, n = [], "0.8% after payout 1"
        for q in K.POOL:
            a, b = z[("today 5x", ("66", False), q)], z[(n, ("66", False), q)]
            bad += [f"{q} {x}" for x, f in (("profit < +10%", b[0] < 1.1 * a[0]), ("days", b[1] > a[1]), ("fees 95%", b[2] > a[2]), ("within $750", b[3] < a[3]), ("out of pocket", b[4] > a[4]), ("year 1", b[5] < a[5]), ("red", b[9] > a[9])) if f]
            bad += [f"{q} full edge"] if z[(n, ("full", False), q)][0] <= z[("today 5x", ("full", False), q)][0] else []
        for e in (("66", True), ("bad", False)):
            m = lambda x: sum(z[(x, e, q)][0] for q in K.POOL)
            bad += [case[e]] if m(n) < m("today 5x") else []
        print(f"RESULT {k}K {n}:", "PASS" if not bad else "FAIL: " + "; ".join(bad))


def part_c(c):
    pz = {10: .05, 25: .03, 50: .03}
    arms = {"today, pause": lambda k: (5., .009, (0, pz[k], 0)), "bigger, pause kept": lambda k: (c[k], .008, (1, pz[k], 0)), "bigger, pause until payout 1": lambda k: (c[k], .008, (1, pz[k], 1))}
    key = lambda n, k, q, s: (k, *arms[n](k)[:2], "66", False, q, s, *arms[n](k)[2])
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [key(n, k, q, s) for n in arms for k in pz for q in K.POOL for s in SEEDS]))
    z = {(n, k, q): stat(np.concatenate([r[key(n, k, q, s)] for s in SEEDS])) for n in arms for k in pz for q in K.POOL}
    old, *new = arms
    print("account | market | arm |", HEAD, "| change")
    for (n, k, q), v in sorted(z.items(), key=lambda x: (x[0][1], x[0][2], list(arms).index(x[0][0]))):
        print(f"  {k}K | {q} | {n:28s} | {fmt(v)} | {v[0] / z[(old, k, q)][0] - 1:+.0%}")
    q0 = list(K.POOL)[0]
    best = max(new, key=lambda n: sum(z[(n, k, q0)][0] / z[(old, k, q0)][0] for k in pz))
    print("chosen on", q0, ":", best)
    for k in pz:
        bad = [f"{q} {x}" for q in K.POOL for a, b in [(z[(old, k, q)], z[(best, k, q)])] for x, f in (("profit < +10%", b[0] < 1.1 * a[0]), ("days", b[1] > a[1]), ("fees 95%", b[2] > a[2]), ("within $750", b[3] < a[3]), ("out of pocket", b[4] > a[4])) if f]
        print(f"RESULT {k}K {best}:", "PASS" if not bad else "FAIL: " + "; ".join(bad))


if __name__ == "__main__":
    main()
