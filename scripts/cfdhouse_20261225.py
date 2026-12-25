"""CFDHOUSE (docs/PREREG_CFDHOUSE_20261225.md): challenges and funded trades bigger once N fees ahead at that firm.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdhouse_20261225
(HOUSE=A: Addendum A, two-way switch; HOUSE=B: Addendum B, from day one; ONLY=text: only accounts whose name contains it)"""
import copy
import itertools
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdahead_20261225 as X
import scripts.cfdtier_20261224 as TI

A, C, G, S = X.A, X.C, X.G, X.S
FT, FT10 = "FTMO 2-Step Swing 100K", "FTMO 2-Step Swing 10K file"
CAP = {(FT10, 10): (9, .01), (FT, 100): (9, .01)}                          # (account, size) -> highest size cap, highest risk
CAP.update({(n, z): X.CAP[n] for n in X.CAP if n.split()[0] in ("BrightFunded", "Venus", "AIFO", "CMC", "Audacity") for z in X.SIZES(n)})
ARMS = [(h, a, b) for h in (2, 4, 8) for a, b in itertools.product((1, 1.5, 2), repeat=2) if (a, b) != (1, 1)]
S1, S2 = (91, 92), range(93, 99)
BASE = "today"
TWO = os.environ.get("HOUSE") == "A"                                       # Addendum A: back to today's size when the lead is gone
if TWO:
    S1, S2 = (101, 102), range(103, 109)
    ARMS = [(h, *m) for h in (2, 4, 8, 12) for m in ((1.5, 1), (1.5, 1.5), (2, 1), (2, 2))]
    CAP = {k: v for k, v in CAP.items() if "Venus" not in k[0]}
DAY1 = os.environ.get("HOUSE") == "B"                                      # Addendum B: bigger challenge from day one
if DAY1:
    S1, S2, ARMS = (111, 112), range(113, 119), [(0, 1.5, 1), (0, 2, 1)]
    CAP = {(n, z): X.CAP[n] for n in X.CAP if n.split()[0] in ("CMC", "Audacity") for z in ((10, 25, 50, 100) if "CMC" in n else (10, 100))}
arms_of = lambda n: [a for a in ARMS if a[1] < 2] if TWO and "FTMO" in n else ARMS


def two_way(run, L, n, z, a, ev):
    """re-run with today's or the bigger size, switched after each dated payment that moves the lead across a[0] fees"""
    ent = {i: L[(i, 1)].entry_ts.dt.tz_localize(None).to_numpy() for i in (0, 1)}
    big, sw, need = {i: np.zeros(len(ent[i]), bool) for i in (0, 1)}, [], a[0] * S.P[n][z]
    for _ in range(200):
        c, w = np.cumsum(X.cash(n, ev, z)), np.array([np.datetime64(t, "ns") for t, _ in ev])
        last = np.r_[w[1:] != w[:-1], True]                                # several payments at one moment: judge after the last
        on, k = (len(sw) % 2 == 1), (w > sw[-1]) if sw else np.ones(len(w), bool)
        hit = np.flatnonzero(k & last & ((c < need) if on else (c >= need)))
        if not len(hit):
            return ev
        t0 = w[hit[0]]
        sw.append(t0)
        fs = []
        for i in (0, 1):
            big[i] = np.where(ent[i] > t0, not on, big[i])
            f = L[(i, 1)].copy()
            for col in X.COL:
                f[col] = np.where(big[i], L[(i, a[1 + i])][col], f[col])
            fs.append(f)
        e = run(*fs)
        x, y = ([(t, u) for t, u in s if np.datetime64(t, "ns") <= t0] for s in (ev, e))
        assert x == y, (n, z, a, x[-2:], y[-2:])
        ev = e
    raise RuntimeError("too many switches")


def job(j):
    n, z, tr, q, seed, arms = j
    G["real"], G["nz"] = X.TR[tr], X.NZ
    A.NZ = X.NZ
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(seed)
    C.lay_paths()
    np.random.default_rng = old
    R, lev, risk, skip = copy.deepcopy(BK[n])
    R["tlock"] = True
    if "Swing" in n:
        G["nz"] = np.zeros(len(G["real"]), bool)
    top, rmax = CAP[(n, z)]
    fr = lambda i, m: C.frame(R, max(lev[i], min(lev[i] * m, top)), max(risk[i], min(risk[i] * m, rmax)), 0.)
    F = {(i, m): fr(i, m) for i in (0, 1) for m in (1, 1.5, 2)}
    sk, out = G["skip"] if skip else None, {a: [] for a in (BASE, *arms)}
    for p in G["paths"][q]:
        L = {k: C.lay(f, p, sk) for k, f in F.items()}
        run = lambda te, tf: sorted(X.SIM(tf, R, C.LO, C.HI, te=te, events=True)[4], key=lambda e: e[0])
        ev = run(L[(0, 1)], L[(1, 1)])
        c, v = np.cumsum(X.cash(n, ev, z)), np.array([v for _, v in ev])
        out[BASE].append(X.stats(n, ev, z))
        done = {}
        for a in arms:
            if DAY1:
                out[a].append(X.stats(n, run(L[(0, a[1])], L[(1, 1)]), z))
                continue
            if TWO:
                out[a].append(X.stats(n, two_way(run, L, n, z, a, ev), z))
                continue
            hit = np.flatnonzero((c >= a[0] * S.P[n][z]) & (v > 0))
            if not len(hit):
                out[a].append(out[BASE][-1])
                continue
            t0 = np.datetime64(ev[hit[0]][0], "ns")
            if (t0, *a[1:]) not in done:
                fs = []
                for i, m in ((0, a[1]), (1, a[2])):
                    f = L[(i, 1)].copy()
                    late = f.entry_ts.dt.tz_localize(None).to_numpy() > t0
                    for k in X.COL:
                        f[k] = np.where(late, L[(i, m)][k], f[k])
                    fs.append(f)
                e = run(*fs)
                x, y = ([(w, u) for w, u in s if np.datetime64(w, "ns") <= t0] for s in (ev, e))
                assert x == y, (n, z, a, x[-2:], y[-2:])
                done[(t0, *a[1:])] = X.stats(n, e, z)
            out[a].append(done[(t0, *a[1:])])
    return j[:5], {k: np.array(v) for k, v in out.items()}


def setup():
    global BK, CAP
    CAP = {k: v for k, v in CAP.items() if os.environ.get("ONLY", "") in k[0]}
    X.setup()
    TI.engine()                                                            # adds the pause (only where funded['coast'] is set)
    X.SIM = G["sim"]
    BK = {n: A.BK[n] for n, _ in CAP if n in A.BK}
    R, lev, risk, sk = copy.deepcopy(A.BK[FT])
    R["funded"]["coast"] = .03
    BK[FT10] = (R, (6, 6), (.01, .0075), sk)
    S.P[FT10] = S.P[FT]


def main():
    setup()
    lab = lambda a: f"once {a[0]} fees ahead: challenge x{a[1]}, funded x{a[2]}"
    pick = {}
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(n, z, e, X.QS[0], s, arms_of(n)) for n, z in CAP for e in ("57", "bad") for s in S1]))
        print(f"STAGE 1, 2016-23, seeds {S1[0]}-{S1[-1]}")
        for n, z in CAP:
            g = lambda a: lambda e, q: tuple(np.concatenate([r[(n, z, e, q, s)][k] for s in S1]) for k in (a, BASE))
            rel = {a: (lambda o, b: o[:, 0].mean() / b[:, 0].mean())(*g(a)("57", X.QS[0])) for a in arms_of(n)}
            c = {a: X.checks(g(a), False) for a in arms_of(n)}
            ok = [a for a in arms_of(n) if not c[a] and rel[a] >= 1.1]
            for a in sorted(arms_of(n), key=rel.get, reverse=True)[:5]:
                print(f"  {n} | ${z}K | {lab(a)} | {rel[a] - 1:+.0%} | {'; '.join(c[a]) or 'ok'}")
            if ok:
                pick[(n, z)] = max(ok, key=rel.get)
            print(f"  {n} ${z}K: {lab(pick[(n, z)]) + f' ({rel[pick[(n, z)]] - 1:+.0%}) goes on' if ok else 'STOPS'}", flush=True)
        r = dict(p.imap_unordered(job, [(n, z, e, q, s, [a]) for (n, z), a in pick.items() for e in X.TR for q in X.QS for s in S2]))
    print(f"STAGE 2, seeds {S2[0]}-{S2[-1]}")
    for (n, z), a in pick.items():
        g = lambda e, q: tuple(np.concatenate([r[(n, z, e, q, s)][k] for s in S2]) for k in (a, BASE))
        for e in X.TR:
            for q in X.QS:
                print(f"  {n} | ${z}K | {e:4s} | {q} | {X.row(*g(e, q))}")
        bad = X.checks(g)
        print(f"RESULT {n} ${z}K, {lab(a)}:", "PASS" if not bad else "FAIL: " + "; ".join(bad), flush=True)


if __name__ == "__main__":
    main()
