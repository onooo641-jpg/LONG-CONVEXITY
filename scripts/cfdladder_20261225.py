"""CFDLADDER (docs/PREREG_CFDLADDER_20261225.md): FundingPips $10K; extra accounts bought by payouts, and challenge size.
PART=A|B (ADD=1 / B: Addendum A / B) CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdladder_20261225"""
import multiprocessing as mp
import os

import numpy as np
import pandas as pd

import scripts.cfdfrisk_20261225 as X

R, C, G, T = X.R, X.C, X.G, X.T
X.AHEAD = 4
FEE, BIG, Q = 77., .014, ("16-23", "24-26")
CASH = lambda v: -FEE if v < 0 else v / 10 - (15 if v / 10 < 500 else 0)   # engine dollars are for $100K
TS = lambda w: np.datetime64(w, "ns")


def ladder(tf, P, a, kw, ev, m, need):
    """events of the first chain + extra accounts: at most m open, each bought only if the pot keeps `need` fees"""
    days = tf.entry_ts.dt.tz_localize(None).to_numpy()
    te, hi, life = kw["te"], a[-1], {}

    def one(i):                                                             # one account bought on trading day i: its events until it fails, and the day it is gone
        if i not in life:
            for span in (60, 160, 400, len(days)):
                s = slice(i, i + span)
                e = sorted(R.SIM0(tf.iloc[s], P, str(days[i])[:10], hi, te=te.iloc[s], events=True)[4], key=lambda x: x[0])
                f = [k for k, (_, v) in enumerate(e) if v < 0]
                if len(f) > 1 or i + span >= len(days):
                    break
            k = f[1] if len(f) > 1 else len(e)
            life[i] = e[:k], int(np.searchsorted(days, TS(e[k][0]))) if len(f) > 1 else len(days)
        return life[i]
    led = [(int(np.searchsorted(days, TS(w))) + (3 if v > 0 else 0), CASH(v)) for w, v in ev]   # payouts usable 3 trading days later
    flow, out, ends = np.zeros(len(days) + 5), list(ev), []
    for i, v in led:
        flow[min(i, len(days) + 4)] += v
    pot = 0.
    for i in range(len(days)):
        pot += flow[i]
        ends = [x for x in ends if x > i]
        if len(ends) < m - 1 and pot - FEE >= need * FEE and i + 1 < len(days):
            e, end = one(i + 1)
            out += e
            for w, v in e:
                k = int(np.searchsorted(days, TS(w)))
                flow[min(max(k + (3 if v > 0 else 0), i + 1), len(days) + 4)] += CASH(v)
            ends.append(end)
    return sorted(out, key=lambda x: x[0])


def challenge(inner, tf, P, a, kw, ahead):
    """two-way: challenge columns x ratio only while the pot is at least `ahead` fees (0 = from day one)"""
    te = kw["te"]

    def run(on):
        t = te.copy()
        for z in R.COL:
            t[z] = np.where(on, te[z] * te.cratio, te[z])
        return inner(tf, P, *a, **{**kw, "te": t})
    ent = te.entry_ts.dt.tz_localize(None).to_numpy()
    if not ahead:
        return run(np.ones(len(te), bool))
    on, sw, r = np.zeros(len(te), bool), [], inner(tf, P, *a, **kw)
    while True:
        ev = sorted(r[4], key=lambda x: x[0])
        c, w = np.cumsum([CASH(v) for _, v in ev]), np.array([TS(t) for t, _ in ev])
        state = len(sw) % 2 == 1
        ok = np.r_[w[1:] != w[:-1], True] & (w > sw[-1] if sw else True) & ((c < ahead * FEE) if state else (c >= ahead * FEE))
        i = np.flatnonzero(ok)
        if not len(i):
            return r
        sw.append(w[i[0]])
        on = np.where(ent > sw[-1], not state, on)
        q = run(on)
        x, y = ([(t, v) for t, v in s if TS(t) <= sw[-1]] for s in (ev, sorted(q[4], key=lambda x: x[0])))
        assert x == y
        r = q


def job(j):
    """(data, market, seed, file 4?, M, N, challenge arm)"""
    e, q, s, b, m, need, ch = j
    cj, unit = R.A.job, R.CONTRACT * R.STEP * 10

    def wrap(x):
        inner, small = G["sim"], C.frame

        def frame(P, lv, rk, extra=0.0):
            o, d = small(P, lv, rk, extra), G["real"]
            u = lambda r, l: np.floor(np.minimum(r * P["size"] / d.S, l * P["size"] / d.px).to_numpy() / unit + 1e-9) * unit
            if rk == .015:
                o["cratio"] = u(ch[0], 40 / 3) / np.maximum(u(rk, lv), 1e-9) if ch else np.ones(len(d))
            elif b and m > 1:
                o["r4"] = np.divide(u(BIG, lv), u(rk, lv), out=np.ones(len(d)), where=u(rk, lv) > 0)
            return o

        def sim(tf, P, *a, **kw):
            r = challenge(inner, tf, P, a, kw, ch[1]) if ch else inner(tf, P, *a, **kw)
            if m > 1:
                f = tf.copy()
                if b:
                    for z in R.COL:
                        f[z] = tf[z] * tf.r4
                r = (*r[:4], ladder(f, P, a, kw, r[4], m, need), *r[5:])
            return r
        G["sim"], C.frame = sim, frame
        return cj(x)
    R.A.job = wrap
    try:
        return j, X.job((10, X.CAP[10], .008, e, False, q, s, 1, .05, 0, *((BIG,) if b else ())))[1]
    finally:
        R.A.job = cj


def row(o, b):
    p = lambda x: np.percentile(x[:, 3], 95)
    m = lambda c: f"{np.median(b[:, c]):,.0f} -> {np.median(o[:, c]):,.0f}"
    return (f"{b[:, 0].mean():6,.0f} -> {o[:, 0].mean():7,.0f} ({o[:, 0].mean() / b[:, 0].mean() - 1:+.0%}) | days {m(2)} | own cash {m(3)}, bad {p(b):,.0f} -> {p(o):,.0f}"
            f" | year 1 {m(4)}, bad {np.percentile(b[:, 4], 5):,.0f} -> {np.percentile(o[:, 4], 5):,.0f} | red {np.mean(b[:, 4] < 0):.1%} -> {np.mean(o[:, 4] < 0):.1%} | fees/yr {b[:, 5].mean():,.0f} -> {o[:, 5].mean():,.0f}")


def failed(g):
    """g(data, market) -> (new, today)"""
    bad, p = [], lambda x: np.percentile(x[:, 3], 95)
    for q in Q:
        o, b = g("66", q)
        bad += [f"{q} {w}" for w, c in (("profit < +10%", o[:, 0].mean() < 1.1 * b[:, 0].mean()), ("days", np.median(o[:, 2]) > np.median(b[:, 2])), ("own cash", np.median(o[:, 3]) > np.median(b[:, 3])),
                ("bad own cash", p(o) > p(b)), ("year 1", np.median(o[:, 4]) < np.median(b[:, 4])), ("red", np.mean(o[:, 4] < 0) > np.mean(b[:, 4] < 0) + .01)) if c]
        bad += [f"{q} {e} edge" for e in ("full", "half") if g(e, q)[0][:, 0].mean() < g(e, q)[1][:, 0].mean()]
    st = [[x[:, 0].mean() for x in g("bad", q)] for q in Q]
    return bad + (["bad stops"] if sum(o for o, _ in st) < sum(b for _, b in st) else [])


def main():
    X.setup()
    S1, S2, E, part = (121, 122), range(123, 129), ("66", "full", "half", "bad"), os.environ["PART"]
    base, ns = (False, 1, 0, None), (0, 2, 4)
    if os.environ.get("ADD"):                                               # Addendum A
        S1, S2, ns = (131, 132), range(133, 139), (6, 8, 12)
    with mp.get_context("fork").Pool(4) as p:
        last = os.environ.get("ADD") == "B"                                 # Addendum B: N = 8 fixed
        go = lambda js: dict(p.imap_unordered(job, sorted(set(js), key=str)))
        arms = [(False, 4, n, None) for n in ns] if part == "A" else [(False, 1, 0, (.02, n)) for n in (2, 4)]
        if last:
            S1, S2, arms = (), range(141, 147), []
        r = go([("66", Q[0], s, *a) for a in (base, *arms) for s in S1])
        g = lambda a: np.concatenate([r[("66", Q[0], s, *a)] for s in S1])
        for a in arms:
            print("STAGE 1", a, "|", row(g(a), g(base)), flush=True)
        ok = [(False, 4, 8, None)]
        c = lambda a: (np.median(g(a)[:, 3]), np.percentile(g(a)[:, 3], 95))
        ok = ok if last else [a for a in arms if c(a)[0] <= c(base)[0] and c(a)[1] <= c(base)[1]]
        if not ok:
            return print("RESULT: no arm keeps own cash, FAIL")
        best = ok[0] if last else max(ok, key=lambda a: g(a)[:, 0].mean())
        print("chosen", best, flush=True)
        n = best[2]
        if part == "A":
            js = [(best, base, E, "PASS CHECK, files 1-3"), ((True, 4, n, None), (True, 1, 0, None), E, "PASS CHECK, with file 4")]
            js += [((b, m, n, None), (b, 1, 0, None), ("66",), "information") for b in (False, True) for m in (2, 3, 8)]
        else:
            js = [(best, base, E, "PASS CHECK"), ((False, 1, 0, (.015, 0)), base, ("66",), "information, 13.3x cap from day one")]
        js = [x for i, x in enumerate(js) if os.environ.get("ONLY") is None or str(min(i, 2)) in os.environ["ONLY"]]
        for a, b, es, name in js:
            z = go([(e, q, s, *x) for x in (a, b) for e in es for q in Q for s in S2])
            f = lambda e, q: tuple(np.concatenate([z[(e, q, s, *x)] for s in S2]) for x in (a, b))
            for e in es:
                for q in Q:
                    print(f"{name} | {a} | {T.LAB if e == '66' else e} | {q} | {row(*f(e, q))}")
            if len(es) > 1:
                bad = failed(f)
                print(f"RESULT {a}:", "PASS" if not bad else "FAIL: " + "; ".join(bad), flush=True)


if __name__ == "__main__":
    main()
