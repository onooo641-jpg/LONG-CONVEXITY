"""CFDAHEAD2 / CFDP2 (docs/PREREG_CFDAHEAD2_20261225.md). PART=A: size up only 8, 12 or 20 fees ahead. PART=B: phase 2 with its own size.
PART=A CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdahead2_20261225"""
import copy
import itertools
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdahead_20261225 as X

A, C, G, Q = X.A, X.C, X.G, X.Q
PART = os.environ.get("PART", "A")
S1, S2, W = (81, 82), range(83, 89), (8, 12, 20)
FA = [n for n in X.CAP if n.split()[0] in ("Finotive", "FTMO", "AIFO", "CMC", "Audacity")]
FB = [n for n in X.CAP if n.split()[0] in ("Blueberry", "WSFunded", "BrightFunded", "FTMO", "AIFO")]
GRID = (.5, .75, 1, 1.5, 2)
ARMB = [a for a in itertools.product(GRID, GRID) if a != (1, 1)]


def job_a(j):
    """(firm, data, market, seed, threshold, sizes) -> {(size, (m, threshold)): stats}, (size, 1): today"""
    *k, h, ms = j
    X.AHEAD = h
    _, r = X.job((*k, ms))
    return tuple(k), {(z, m if m == 1 else (m, h)): v for (z, m), v in r.items()}


def engine():
    """challenge trades of phase 2 use the columns p2_* of the challenge frame"""
    b0, line = C.L.build_sim, "        mae, mfe, net, fl = A_f if funded else A_e\n"
    import inspect
    src = inspect.getsource(b0)
    assert src.count('"        mae, mfe, net, fl = A_f if funded else A_e\\n"') == 1
    src = src.replace('"        mae, mfe, net, fl = A_f if funded else A_e\\n"', '"        mae, mfe, net, fl = A_f if funded else (A_2 if st[\'phase\'] == 1 else A_e)\\n"')
    old = '''"        A_e = (te.mae_usd.to_numpy(), te.mfe_usd.to_numpy(), te.net_pnl.to_numpy() - (cm - 1.0) * c_e, fl_e)\\n"'''
    assert src.count(old) == 1
    src = src.replace(old, old + '''
        "        A_2 = tuple(te['p2_' + _c].to_numpy() for _c in ('mae_usd', 'mfe_usd', 'net_pnl', 'fl_usd')) if 'p2_net_pnl' in te else A_e\\n"''')
    ns = dict(C.L.__dict__)
    exec(compile(src, "build_sim_p2", "exec"), ns)
    C.L.build_sim = ns["build_sim"]
    try:
        Q.reset_engine()
    finally:
        C.L.build_sim = b0


def job_b(j):
    n, tr, q, seed, arms = j
    G["real"], G["nz"] = X.TR[tr], X.NZ
    A.NZ = X.NZ
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(seed)
    C.lay_paths()
    np.random.default_rng = old
    R, lev, risk, skip = copy.deepcopy(A.BK[n])
    assert len(R["evals"]) == 2, (n, len(R["evals"]))
    R["tlock"] = True
    if "Swing" in n:
        G["nz"] = np.zeros(len(G["real"]), bool)
    fr = lambda m: C.frame(R, max(lev[0], min(lev[0] * m, X.CAP[n][0])) if m > 1 else lev[0] * m, min(risk[0] * m, .025), 0.)
    F = {m: fr(m) for m in {x for a in (*arms, (1, 1)) for x in a}}
    tf, sk = C.frame(R, lev[1], risk[1], 0.), G["skip"] if skip else None
    out = {(z, a): [] for z in X.SIZES(n) for a in ((1, 1), *arms)}
    for p in G["paths"][q]:
        t = C.lay(tf, p, sk)
        for a in ((1, 1), *arms):
            te = F[a[0]].copy()
            for c in X.COL:
                te["p2_" + c] = F[a[1]][c]
            ev = sorted(X.SIM(t, R, C.LO, C.HI, te=C.lay(te, p, sk), events=True)[4], key=lambda e: e[0])
            for z in X.SIZES(n):
                out[(z, a)].append(X.stats(n, ev, z))
    return (n, tr, q, seed), {k: np.array(v) for k, v in out.items()}


def collect(p, f, jobs):
    r = {}
    for k, d in p.imap_unordered(f, jobs):
        r.setdefault(k, {}).update(d)
    return r


def main():
    X.setup()
    if PART == "B":
        engine()
        X.SIM = G["sim"]
    names = FA if PART == "A" else FB
    base = 1 if PART == "A" else (1, 1)
    arms = [(m, h) for h in W for m in X.MULT] if PART == "A" else ARMB
    jobs = ((lambda n, e, q, s, ar: [(n, e, q, s, h, tuple(m for m, y in ar if y == h)) for h in sorted({y for _, y in ar})]) if PART == "A"
            else (lambda n, e, q, s, ar: [(n, e, q, s, tuple(ar))]))
    f = job_a if PART == "A" else job_b
    lab = (lambda a: f"x{a[0]} once {a[1]} fees ahead") if PART == "A" else (lambda a: f"phase 1 x{a[0]}, phase 2 x{a[1]}")
    pick = {}
    with mp.get_context("fork").Pool(4) as p:
        r = collect(p, f, [x for n in names for e in ("57", "bad") for s in S1 for x in jobs(n, e, X.QS[0], s, arms)])
        print("STAGE 1, 2016-23, seeds 81-82")
        for n in names:
            g = lambda z, a: lambda e, q: tuple(np.concatenate([r[(n, e, q, s)][(z, k)] for s in S1]) for k in (a, base))
            gain = lambda z, a: g(z, a)("57", X.QS[0])[0][:, 0].mean() / g(z, a)("57", X.QS[0])[1][:, 0].mean()
            groups = [(z,) for z in X.SIZES(n)] if PART == "A" else [tuple(X.SIZES(n))]
            for zs in groups:
                c = {a: [w for z in zs for w in X.checks(g(z, a), False) if PART == "A" or ("own cash" in w or "days" in w)] for a in arms}
                rel = {a: np.mean([gain(z, a) for z in zs]) for a in arms}
                for a in sorted(arms, key=rel.get, reverse=True)[:6 if PART == "B" else 9]:
                    print(f"  {n} | {'/'.join(f'${z}K' for z in zs)} | {lab(a)} | {rel[a] - 1:+.0%} | {'; '.join(c[a]) or 'ok'}")
                ok = [a for a in arms if not c[a] and rel[a] >= 1.1]
                if ok:
                    pick[(n, zs)] = max(ok, key=rel.get)
                print(f"  {n} {zs}: {lab(pick[(n, zs)]) + ' goes on' if ok else 'STOPS'}", flush=True)
        r = collect(p, f, [x for (n, zs), a in pick.items() for e in X.TR for q in X.QS for s in S2 for x in jobs(n, e, q, s, [a])])
    # part A: two sizes of one firm may use different arms, so results are merged per (firm, data, market, seed)
    print("STAGE 2, seeds 83-88")
    for (n, zs), a in pick.items():
        for z in zs:
            g = lambda e, q: tuple(np.concatenate([r[(n, e, q, s)][(z, k)] for s in S2]) for k in (a, base))
            for e in X.TR:
                for q in X.QS:
                    print(f"  {n} | ${z}K | {lab(a)} | {e:4s} | {q} | {X.row(*g(e, q))}")
            bad = X.checks(g)
            print(f"RESULT {n} ${z}K {lab(a)}:", "PASS" if not bad else "FAIL: " + "; ".join(bad), flush=True)


if __name__ == "__main__":
    main()
