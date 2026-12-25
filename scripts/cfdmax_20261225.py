"""CFDMAX (docs/PREREG_CFDMAX_20261225.md): ceiling of funded sizing after the first payout, exact chain on 2016-23.
uv run python -u -m scripts.cfdmax_20261225 s0"""
import json
import multiprocessing as mp
import sys
from dataclasses import replace

import numpy as np

MODE = sys.argv[1:]
import scripts.cfdfund_20261225 as D

C, R, N, FP = D.C, D.R, D.N, D.FP
DX, TOP = .0025, .24


def trans(dd, daily, lev, acts, X):
    g = np.arange(-round(dd / DX) + 1, round(TOP / DX) + 1) * DX
    M, L = {}, {}
    for lab in (True, False):
        k = np.flatnonzero(X["clean"] == lab)[:12000]
        r, mae, lv = (X[c][k] for c in ("r", "mae", "lev"))
        for a in acts:
            q = np.minimum(a, lev * lv)
            A, dead = np.zeros((len(g), len(g))), np.zeros(len(g))
            for j, b in enumerate(g):
                if a == 0:
                    A[j, j] = 1
                    continue
                f = (b - q * mae <= -dd) | (q * mae >= daily * (1 + b))
                z = np.clip((b + (q * r)[~f] - g[0]) / DX, 0, len(g) - 1.001)
                lo = z.astype(int)
                A[j] = (np.bincount(lo, 1 - (z - lo), len(g)) + np.bincount(lo + 1, z - lo, len(g))) / len(q)
                dead[j] = f.mean()
            M[lab, a], L[lab, a] = A, dead
    return g, M, L


def one(n):
    now, X = _G["now"], _G["X"]
    a = now[n]
    if n == FP:
        dd, daily, lev, split, every, proc, pdays, least, fee, rk, pause, wait = .12, .02, N._P["cap"], .8, 14, a.proc, 0, a.m2, 75., a.rf1, a.p2 or a.pause, a.wait
        tabs = [(a.er,) * 8]
        phs = [(.12, .02, .12)]
        lc = a.levc
    else:
        F = R.FIRMS[n]
        dd, daily, lev, split, every, proc, pdays, least, fee, rk, pause, wait = F.dd, F.daily, F.lev[1], F.split, F.every, F.proc[0], F.pdays, max(a.m, F.minpay), F.fee, F.risk[1] * a.rf * a.rf2, a.pause, F.wait[0]
        tabs = a.tab or [(F.risk[0] * a.er * (a.ph2 if k else 1.),) * 8 for k in range(len(F.evals))]
        phs = [e[:3] for e in F.evals]
        lc = F.lev[0]
    P, T = 1., 0.
    for ph, t in zip(phs, tabs):
        g, M, w = C.matrices(ph, lc, sorted(set(t)), X)
        p, m = C.solve(g, M, w, t, ph)[:2]
        T, P = T + P * m, P * p
    T, cost = T / P + wait * len(phs), fee / P                               # mornings and fees until funded again
    acts = [0.] + sorted({round(rk, 6), *np.arange(.0025, D.CAP[n] + 1e-9, .00125).round(6)})
    g, M, L = trans(dd, daily, lev, acts, X)
    w = X["clean"].mean()
    K, nb, i0 = max(1, round(every * 5 / 7) + 1), len(g), int(np.argmin(abs(g)))
    pq = {lab: X["r"][X["clean"] == lab] for lab in (True, False)}
    up = {(lab, x): float(np.mean(np.minimum(x, lev * X["lev"][X["clean"] == lab]) * pq[lab] >= .005)) if x else 0. for lab in (True, False) for x in acts}
    money = np.where(g >= least - 1e-9, split * g * 1e4 - 15. * (split * g * 1e4 < 500), -1e9)

    def value(rate, best):
        Vk = np.zeros((pdays + 1, nb))                                      # value at the start of a morning with the payout date reached
        lost = -cost - rate * T
        pol = {}

        def step(V, due):
            """V[pd] = value after today's trade if nothing is paid"""
            U = np.empty_like(V)
            E = V.copy()
            if due:
                E[pdays] = np.maximum(E[pdays], money - rate * proc) if best else np.where(money > 0, money - rate * proc, E[pdays])
            for d in range(pdays + 1):
                tot = 0.
                for lab, pr in ((True, w), (False, 1 - w)):
                    Q = []
                    for x in acts:
                        u = min(1., up[lab, x] / max(1e-9, 1 - L[lab, x].mean())) if d < pdays else 0.
                        Q.append(M[lab, x] @ ((1 - u) * E[d] + u * E[min(d + 1, pdays)]) + L[lab, x] * lost)
                    Q = np.array(Q)
                    if best:
                        k = Q.argmax(0)
                    else:
                        k = np.full(nb, acts.index(round(rk, 6)) if lab else 0)
                        k[g >= pause - 1e-9] = 0
                    pol[due, d, lab] = np.array(acts)[k]
                    tot = tot + pr * Q[k, np.arange(nb)]
                U[d] = tot - rate
            return U
        for _ in range(150):
            new = step(Vk, True)
            if np.abs(new - Vk).max() < .01:
                break
            Vk = new
        V, hist = step(Vk, True), {}
        for k in range(K - 1, 0, -1):
            V = step(V, False)
            hist[k] = {q: v.copy() for q, v in pol.items()}
        return V[0][i0], hist

    out = [f"{n}: loss limit {dd:.0%} / {daily:.0%} a day, risk now {rk:.3%} clean only, pause {pause:.0%}, {K} mornings to the date; funded again after {T:.0f} mornings and ${cost:.0f}"]
    res = {}
    for best in (False, True):
        lo, hi = -50., 400.
        for _ in range(22):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if value(m, best)[0] > 0 else (lo, m)
        res[best] = lo * 252
        if best:
            h = value(lo, True)[1]
            for k in sorted({1, max(1, K // 2), K - 1} & set(h)):
                for lab in (True, False):
                    p = h[k][False, 0, lab] if (False, 0, lab) in h[k] else None
                    if p is not None:
                        out.append(f"   morning {k:2d} {'clean' if lab else 'messy'}: " + ", ".join(f"{b:+.0%} {p[int(np.argmin(abs(g - b)))]:.2%}" for b in (-.09, -.06, -.04, -.02, 0, .01, .02, .03, .04, .06, .08, .12) if b > -dd))
    out.insert(1, f"   a year: today's rule {res[False]:6,.0f}, best possible {res[True]:6,.0f} ({res[True] / res[False] - 1:+.0%})")
    return "\n".join(out)


_G = {}


def s0():
    many, now = D.runner()
    _G.update(now=now, X=C.sample())
    with mp.get_context("fork").Pool(4) as p:
        for x in p.imap(one, [n for n in D.CAP if "FXIFY" not in n and "Audacity" not in n]):
            print(x, flush=True)


F1 = "docs/jx_runs/cfdmax_{}_20261225.txt"


def fam(n, now):
    if n == FP:
        return [(G, x, z) for G in (2, 4, 8, 12) for x in (.014, .015, .0162) for z in (.03, .06, 9.) if (x, z) != (.014, .03)]
    a, F = now[n], R.FIRMS[n]
    top = D.CAP[n] / (F.risk[1] * a.rf * a.rf2)
    xs = sorted({min(x, top) for x in (1., 1.25, 1.5, 1.75, 2., 2.5)})
    return [(G, x, z) for G in (2, 4, 8, 12) for x in xs for z in sorted({a.pause, .06, 9.}) if (x, z) != (1., a.pause)]


ACC = [n for n in D.CAP if "Finotive" not in n]


def s1a(k):
    many, now = D.runner()
    SS, mine = (1021, 1022), ACC[int(k)::2]
    arms = {n: [replace(now[n], g2=g) for g in fam(n, now)] for n in mine}
    r = many([(n, x, 0, "66", "16-23", s) for n in mine for x in (now[n], *arms[n]) for s in SS])
    for n in mine:
        b, ok = r(n, now[n], 0, "66", "16-23", SS), []
        for x in arms[n]:
            w = r(n, x, 0, "66", "16-23", SS)
            if not set(C.worse(b, w)) & {"days", "own cash", "bad-case cash"}:
                ok.append((w[:, 0].mean(), x.g2, w))
        print(f"{n}: {len(arms[n])} arms, {len(ok)} without more cash or days\n   today              {C.show(b)}")
        for m, g, w in sorted(ok, key=lambda x: -x[0])[:6]:
            print(f"   {g[0]:2d} x{g[1]:.4g} {g[2]:.2f}   {C.show(w)} | {m / b[:, 0].mean() - 1:+.1%}\n   GO|{n}|{json.dumps(g)}", flush=True)


def s1b(late=False):
    many, now = D.runner()
    SS, go = range(1023, 1029), {}
    if late:                                                                # amendment 2
        SS = range(1041, 1049)
        for n in ("AIFO 2-Step 10K", "CMC Direct 10K", "FTMO Swing 10K", "FXIFY Pay Later 200K 10K"):
            top = D.CAP[n] / (R.FIRMS[n].risk[1] * now[n].rf * now[n].rf2)
            go[n] = [replace(now[n], g2=(G, x, 9.)) for G in (16, 24, 32) for x in sorted({1.5, 2., min(top, 2.5)})]
    for h in () if late else ("s1a0", "s1a1"):
        for l in open(F1.format(h)):
            if "GO|" in l:
                n, g = l.strip().split("|")[1:]
                go.setdefault(n, []).append(replace(now[n], g2=tuple(json.loads(g))))
    r = many([(n, x, 0, "66", "16-23", s) for n in go for x in (now[n], *go[n]) for s in SS])
    for n in go:
        b, ok = r(n, now[n], 0, "66", "16-23", SS), {}
        print(f"{n}\n   today              {C.show(b)}")
        for x in go[n]:
            w = r(n, x, 0, "66", "16-23", SS)
            bad, g = C.worse(b, w), w[:, 0].mean() / b[:, 0].mean() - 1
            print(f"   {x.g2[0]:2d} x{x.g2[1]:.4g} {x.g2[2]:.2f}   {C.show(w)} | {g:+.1%} {bad or 'ok'}")
            if not bad and g >= .05:
                ok[x] = g
        print(f"   PICK|{n}|{json.dumps(max(ok, key=ok.get).g2)}" if ok else "   no arm", flush=True)


def s2(SS=range(1049, 1061)):
    many, now = D.runner()
    pick = {l.split("|")[1]: replace(now[l.split("|")[1]], g2=tuple(json.loads(l.strip().split("|")[2]))) for l in open(F1.format("s1c")) if "PICK|" in l}
    r = many([(n, x, z, e, q, s) for n, c in pick.items() for x in (now[n], c) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
    for n, c in pick.items():
        fail = []
        print(n, c.g2)
        for z, t in enumerate(("slow", "quick")):
            for e in ("66", "full", "bad"):
                for q in N.POOLS:
                    o, w = (r(n, x, z, e, q, SS) for x in (now[n], c))
                    g = w[:, 0].mean() / o[:, 0].mean() - 1
                    x = C.worse(o, w) + (["profit under +3%"] if g < .03 else []) if e == "66" else ["profit"] if g < -.01 else []
                    fail += [f"{t} {e} {q} {y}" for y in x]
                    print(f"  {t:5s} {e:4s} {q} today {C.show(o)}\n{'':>17s} new   {C.show(w)} | profit {g:+.1%}")
        print(f"RESULT {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)


if __name__ == "__main__":
    {"s0": s0, "s1a0": lambda: s1a(0), "s1a1": lambda: s1a(1), "s1b": s1b, "s1c": lambda: s1b(True), "s2": s2}[MODE[0]]()
