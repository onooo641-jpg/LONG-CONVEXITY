"""CFDSPREAD (docs/PREREG_CFDSPREAD_20261225.md): four FundingPips $10K from payouts, then $10K accounts at other firms from the same pot.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdspread_20261225   (ADD=1: Addendum A)"""
import copy
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdbestsize_20261224 as B
import scripts.cfdladder_20261225 as L

R, C, G, T, X, TS, FEE = L.R, L.C, L.G, L.T, L.X, L.TS, L.FEE
OTHER = {"P": "Blueberry Prime 2-Step 100K", "T": "FTMO 2-Step Swing 100K", "F": "Finotive 1-Phase 100K"}
PRICE = {"FP": FEE, **{k: B.P[n][10] for k, n in OTHER.items()}}
PAY = lambda v: v / 10 - (15 if v / 10 < 500 else 0)
ARMS = [("", 8, 4)] + [(f, n, 4) for f in ("P", "PT", "PTF") for n in (8, 16)]                # other firms, fees left in the pot, FundingPips accounts at most
S1, S2 = (151, 152), range(153, 159)
if os.environ.get("ADD"):                                                   # Addendum A
    ARMS = ARMS[:1] + [(f, n, m) for f, m in (("", 8), ("PTF", 4), ("PTF", 8)) for n in (32, 48)]
    S1, S2 = (161, 162), range(163, 169)


def firm(k):
    """rules and frames of one other firm's $10K preset (engine size $100K)"""
    P, lev, risk, skip = copy.deepcopy(R.BK[OTHER[k]])
    P["tlock"] = True
    P.pop("reset", None)
    if k == "T":
        P["funded"]["coast"], lev, risk = .03, (6, 6), (.01, .0075)
    keep, G["nz"] = G["nz"], np.zeros(len(G["real"]), bool) if k == "T" else G["nz"]
    fr = [T.FRAME(P, lev[i], risk[i], 0.) for i in (0, 1)]
    G["nz"] = keep
    return P, fr, G["skip"] if skip else None


def book(days, life, first, fs, need, m, stop=None):
    """dated cash flows. first = events of Jx's own FundingPips account; life(firm, i) = one account bought on trading day i"""
    n, flow, out, ends = len(days), np.zeros(len(days) + 5), [], {}
    dead = lambda k, w: stop is not None and k == "FP" and TS(w) > stop       # FundingPips stops paying (information run)

    def add(k, e, now):
        for w, v in e:
            if dead(k, w):
                continue
            c = -PRICE[k] if v < 0 else PAY(v)
            out.append((w, c))
            i = int(np.searchsorted(days, TS(w))) + (3 if v > 0 else 0)
            flow[min(max(i, now), n + 4)] += c
    add("FP", first, 0)
    pot, fp = 0., []
    for i in range(n - 1):
        pot += flow[i]
        fp = [x for x in fp if x > i]
        if len(fp) < 3:
            if pot - FEE >= 8 * FEE and not dead("FP", days[i]):
                e, end = life("FP", i + 1)
                add("FP", e, i + 1)
                fp.append(end)
            continue
        if len(fp) < m - 1 and pot - FEE >= need * FEE and not dead("FP", days[i]):
            e, end = life("FP", i + 1)
            add("FP", e, i + 1)
            fp.append(end)
            continue
        for k in fs:
            if ends.get(k, 0) <= i and pot - PRICE[k] >= need * FEE:
                e, ends[k] = life(k, i + 1)
                add(k, e, i + 1)
                break
    return sorted(out, key=lambda x: x[0])


def stats(e):
    x = np.array([v for _, v in e])
    d = np.array([(TS(w) - TS(e[0][0])) / np.timedelta64(1, "D") for w, _ in e])
    i = np.flatnonzero(x > 0)
    return (x.sum() / T.YRS * .985, -x[:i[0]].sum() if len(i) else np.inf, int(d[i[0]]) if len(i) else np.inf, max(0., -np.cumsum(x).min()), x[d <= 365].sum(), -x[x < 0].sum() / T.YRS)


def job(j):
    e, q, s, arms = j
    cj, out = R.A.job, {(a, z): [] for a in arms for z in (0, 1)}

    def wrap(x):
        inner, F, h = G["sim"], {k: firm(k) for k in {c for a in arms for c in a[0]}}, [0]

        def sim(tf, P, *a, **kw):
            path = G["paths"][q][h[0]]
            h[0] += 1
            r = inner(tf, P, *a, **kw)
            days, hi, seen = tf.entry_ts.dt.tz_localize(None).to_numpy(), a[-1], {}
            N = len(days)
            D = {"FP": (P, tf, kw["te"])}

            def life(k, i):
                if (k, i) not in seen:
                    if k not in D:
                        p, fr, sk = F[k]
                        assert sk is None
                        D[k] = (p, C.lay(fr[1], path), C.lay(fr[0], path))
                    p, f, te = D[k]
                    for span in (60, 160, 400, N):
                        c = slice(i, i + span)
                        ev = sorted(R.SIM0(f.iloc[c], p, str(days[i])[:10], hi, te=te.iloc[c], events=True)[4], key=lambda y: y[0])
                        m = [t for t, (_, v) in enumerate(ev) if v < 0]
                        if len(m) > 1 or i + span >= N:
                            break
                    seen[(k, i)] = (ev[:m[1]], int(np.searchsorted(days, TS(ev[m[1]][0])))) if len(m) > 1 else (ev, N)
                return seen[(k, i)]
            ev = sorted(r[4], key=lambda y: y[0])
            for y in arms:
                out[(y, 0)].append(stats(book(days, life, ev, *y)))
                out[(y, 1)].append(stats(book(days, life, ev, *y, stop=days[0] + np.timedelta64(365, "D"))))
            return r
        G["sim"] = sim
        return cj(x)
    R.A.job = wrap
    try:
        X.job((10, X.CAP[10], .008, e, False, q, s, 1, .05, 0))
    finally:
        R.A.job = cj
    return j[:3], {k: np.array(v) for k, v in out.items()}


def main():
    X.setup()
    Q, base = L.Q, ARMS[0]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [("66", Q[0], s, ARMS) for s in S1]))
        g = lambda a, e=("66", Q[0]), S=S1, z=0: np.concatenate([r[(*e, s)][(a, z)] for s in S])
        for a in ARMS[1:]:
            print("STAGE 1", a, "|", L.row(g(a), g(base)), flush=True)
        c = lambda a: (np.median(g(a)[:, 3]), np.percentile(g(a)[:, 3], 95), -np.median(g(a)[:, 4]))
        ok = [a for a in ARMS[1:] if all(x <= y for x, y in zip(c(a), c(base)))]
        if not ok:
            return print("RESULT: no arm keeps own cash and first year, FAIL")
        best = max(ok, key=lambda a: g(a)[:, 0].mean())
        print("chosen", best, flush=True)
        r = dict(p.imap_unordered(job, [(e, q, s, [base, best]) for e in ("66", "full", "half", "bad") for q in Q for s in S2]))
    f = lambda e, q, z=0: (g(best, (e, q), S2, z), g(base, (e, q), S2, z))
    for e in ("66", "full", "half", "bad"):
        for q in Q:
            print(f"PASS CHECK | {T.LAB if e == '66' else e} | {q} | {L.row(*f(e, q))}")
    for q in Q:
        print(f"information, FundingPips stops paying after a year | {q} | {L.row(*f('66', q, 1))}")
    bad = L.failed(f)
    print("RESULT:", "PASS" if not bad else "FAIL: " + "; ".join(bad))


if __name__ == "__main__":
    main()
