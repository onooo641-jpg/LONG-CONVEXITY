"""CFDONE (docs/PREREG_CFDONE_20261225.md): one FundingPips $10K at a time; funded risk above 1.4% once ahead, or the 3% version for re-buys.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdone_20261225   (CONFIRM=1: V 2.2% on seeds 181-186, no stage 1)"""
import copy
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdladder_20261225 as L

R, C, G, T, X, TS = L.R, L.C, L.G, L.T, L.X, L.TS
FEE, FEE3, NEED = 77., 111., 8
BASE, ARMS = ("R", .014), [("R", .015), ("R", .016), ("R", .017), ("V", .014), ("V", .018), ("V", .022)]
PAY = lambda v: v / 10 - (15 if v / 10 < 500 else 0)
UNIT = R.CONTRACT * R.STEP * 10


def frame(P, lev, risk):
    """frame with the 0.01 lot step of a $10K account, as cfdtier.job"""
    d = G["real"]
    u = np.minimum(risk * P["size"] / d.S, lev * P["size"] / d.px).to_numpy()
    m = np.floor(u / UNIT + 1e-9) * UNIT / u
    return {a: v * m for a, v in T.FRAME(P, lev, risk, 0.).items()}


def stats(e, cut=0.):
    x = np.array([v for _, v in e])
    f = np.flatnonzero(x < 0)[1:]
    x[f] *= 1 - cut                                                         # reset discount on every fee after the first
    d = np.array([(TS(w) - TS(e[0][0])) / np.timedelta64(1, "D") for w, _ in e])
    i = np.flatnonzero(x > 0)
    return (x.sum() / T.YRS * .985, -x[:i[0]].sum() if len(i) else np.inf, int(d[i[0]]) if len(i) else np.inf, max(0., -np.cumsum(x).min()), x[d <= 365].sum(), -x[x < 0].sum() / T.YRS)


def job(j):
    e, q, s, a = j
    cj, out = R.A.job, {0.: [], .07: [], .12: []}

    def wrap(x):
        inner, h, F = G["sim"], [0], None
        P2 = copy.deepcopy(R.A.BK[R.N][0])
        P2["tlock"] = True
        if a[0] == "V":
            P3 = copy.deepcopy(P2)
            T_ = [*P3["evals"], P3["funded"]]
            for y in T_:
                assert y["daily"] == .02
                y["daily"] = .03
            ch = frame(P2, *(R.A.BK[R.N][i][0] for i in (1, 2)))
            F = {"3": (P3, frame(P3, 40 / 3, .02), frame(P3, X.CAP[10], a[1])), "4": (P2, ch, frame(P2, X.CAP[10], .014)), "f3": (P2, ch, frame(P2, X.CAP[10], .008))}

        def sim(tf, P, *k, **kw):
            path = G["paths"][q][h[0]]
            h[0] += 1
            r = inner(tf, P, *k, **kw)
            ev = sorted(r[4], key=lambda y: y[0])
            cash = [(w, -FEE if v < 0 else PAY(v)) for w, v in ev]
            if F:
                days, hi, lay, pot, i = tf.entry_ts.dt.tz_localize(None).to_numpy(), k[-1], {}, 0., None
                for n, (w, v) in enumerate(cash):
                    if v < 0 and n and pot >= NEED * FEE:
                        i, cash = int(np.searchsorted(days, TS(w))), cash[:n]
                        break
                    pot += v
                while i is not None and i < len(days):
                    t = "3" if pot >= NEED * FEE else "4" if pot >= 4 * FEE else "f3"
                    if t not in lay:
                        p, te, fu = F[t]
                        lay[t] = p, C.lay(te, path), C.lay(fu, path)
                    p, te, fu = lay[t]
                    for span in (60, 160, 400, len(days)):
                        c = slice(i, i + span)
                        y = sorted(R.SIM0(fu.iloc[c], p, str(days[i])[:10], hi, te=te.iloc[c], events=True)[4], key=lambda z: z[0])
                        m = [z for z, (_, v) in enumerate(y) if v < 0]
                        if len(m) > 1 or i + span >= len(days):
                            break
                    new = [(w, -(FEE3 if t == "3" else FEE) if v < 0 else PAY(v)) for w, v in (y[:m[1]] if len(m) > 1 else y)]
                    cash += new
                    pot += sum(v for _, v in new)
                    i = int(np.searchsorted(days, TS(y[m[1]][0]))) if len(m) > 1 else None
            for c in out:
                out[c].append(stats(cash, c))
            return r
        G["sim"] = sim
        return cj(x)
    R.A.job = wrap
    try:
        X.job((10, X.CAP[10], .008, e, False, q, s, 1, .05, 0, a[1] if a[0] == "R" else .014))
    finally:
        R.A.job = cj
    return j, {k: np.array(v) for k, v in out.items()}


def verdict(f, Q):
    for e in ("66", "full", "half", "bad"):
        for q in Q:
            print(f"PASS CHECK | {T.LAB if e == '66' else e} | {q} | {L.row(f(e, q), f(e, q, BASE))}")
    bad = [b for b in L.failed(lambda e, q: (f(e, q), f(e, q, BASE))) if "profit" not in b]
    bad += [f"{q} profit < +5%" for q in Q if f("66", q)[:, 0].mean() < 1.05 * f("66", q, BASE)[:, 0].mean()]
    print("RESULT:", "PASS" if not bad else "FAIL: " + "; ".join(bad))


def main():
    X.setup()
    S1, S2, Q = (171, 172), range(173, 179), L.Q
    if os.environ.get("CONFIRM"):
        with mp.get_context("fork").Pool(4) as p:
            r = dict(p.imap_unordered(job, [(e, q, s, a) for a in (BASE, ("V", .022)) for e in ("66", "full", "half", "bad") for q in Q for s in range(181, 187)]))
        return verdict(lambda e, q, a=("V", .022), k=0.: np.concatenate([r[(e, q, s, a)][k] for s in range(181, 187)]), Q)
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(e, Q[0], s, a) for a in (BASE, *ARMS) for e in ("66", "bad") for s in S1]))
        g = lambda a, e="66": np.concatenate([r[(e, Q[0], s, a)][0.] for s in S1])
        for a in ARMS:
            print("STAGE 1", a, "|", L.row(g(a), g(BASE)), f"| bad stops {g(BASE, 'bad')[:, 0].mean():,.0f} -> {g(a, 'bad')[:, 0].mean():,.0f}", flush=True)
        c = lambda a: (np.median(g(a)[:, 3]), np.percentile(g(a)[:, 3], 95), -g(a, "bad")[:, 0].mean())
        ok = [a for a in ARMS if all(x <= y for x, y in zip(c(a), c(BASE)))]
        best = max(ok, key=lambda a: g(a)[:, 0].mean()) if ok else None
        print("chosen", best, flush=True)
        r = dict(p.imap_unordered(job, [(e, q, s, a) for a in {BASE, best or BASE} for e in ("66", "full", "half", "bad") for q in Q for s in S2]))
    f = lambda e, q, a=best, k=0.: np.concatenate([r[(e, q, s, a)][k] for s in S2])
    for q in Q:
        for k in (.07, .12):
            print(f"information, reset {k:.0%} off, reference | {q} | {L.row(f('66', q, BASE, k), f('66', q, BASE))}")
    if best is None:
        return print("RESULT: FAIL at stage 1")
    verdict(f, Q)


if __name__ == "__main__":
    main()
