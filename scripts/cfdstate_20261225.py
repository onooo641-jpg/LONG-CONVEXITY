"""CFDSTATE (docs/PREREG_CFDSTATE_20261225.md): challenge risk by balance band and cleanness.
uv run python -u -m scripts.cfdstate_20261225 fit | s1 | s2"""
import json
import sys
from dataclasses import replace

import numpy as np

ARGS = sys.argv[1:]
import scripts.firms_rules_20261225 as R

N = R.N
OUT = "docs/jx_runs/cfdstate_fit_20261225.txt"
FP = "FundingPips 10K"
CAP = {FP: .017, "WSFunded Ultra 10K": .024, "Blueberry Flex 10K": .0075, "Blueberry Prime 10K": .024, "Finotive 1-Phase 10K": .024, "BrightFunded 10K": .024, "FTMO Swing 10K": .024, "AIFO 2-Step 10K": .024, "CMC Direct 10K": .02,
       "Audacity Ability One 10K": .018, "FXIFY Pay Later 200K 10K": .024}
DX = .0025


def spec(n, now):
    """phases (target, daily, loss), size limit, today's risk per phase"""
    if n == FP:
        return ((.12, .02, .12),), 15.8, (.017,)
    F, a = R.FIRMS[n], now[n]
    return tuple(e[:3] for e in F.evals), F.lev[0], tuple(F.risk[0] * a.er * (a.ph2 if k else 1) for k in range(len(F.evals)))


def sample():
    p = N._P
    T = {c: np.asarray(v, float) for c, v in p["t"]["66"].items() if c in ("S", "px", "pts", "mae", "mfe")}
    i = np.array([k for s in (1, 2) for path in N.paths("16-23", s) for k, _ in path])
    i = np.random.default_rng(1).choice(i, 40000)
    px, S = T["px"][i], T["S"][i]
    c = p["FRAC"] * px / S                                                  # cost in stops
    return dict(r=T["pts"][i] / S - c, mae=T["mae"][i] / S, mfe=T["mfe"][i] / S - c, lev=S / px, clean=np.asarray(p["eff"])[i] >= .5)


def matrices(ph, lev, acts, X):
    """for each label and risk: transition matrix over balances; last two columns = pass, fail"""
    t, daily, d = ph
    g = np.arange(-round(d / DX) + 1, round(t / DX)) * DX
    M = {}
    for lab in (True, False):
        k = X["clean"] == lab
        r, mae, mfe, lv = (X[c][k] for c in ("r", "mae", "mfe", "lev"))
        for a in acts:
            q = np.minimum(a, lev * lv)
            A = np.zeros((len(g), len(g) + 2))
            for j, b in enumerate(g):
                if a == 0:
                    A[j, j] = 1
                    continue
                fail = (b - q * mae <= -d) | (q * mae >= daily * (1 + b))
                win = ~fail & (q * mfe >= t + .0005 - b)
                w = b + q * r
                win |= ~fail & (w >= t)
                z = (w[~fail & ~win] - g[0]) / DX
                lo = np.clip(np.floor(z).astype(int), 0, len(g) - 2)
                f = np.clip(z - lo, 0, 1)
                np.add.at(A[j], lo, 1 - f)
                np.add.at(A[j], lo + 1, f)
                A[j] /= len(q)
                A[j, -2:] = win.mean(), fail.mean()
            M[lab, a] = A
    return g, M, X["clean"].mean()


def solve(g, M, w, pol, ph):
    """-> P(pass), trading mornings per attempt, from balance 0. pol = 4 clean + 4 messy risks"""
    band = np.array([N.band(b, ph[0], ph[2]) for b in g])
    P = np.empty((len(g), len(g) + 2))
    for k in range(4):
        m = band == k
        P[m] = w * M[True, pol[k]][m] + (1 - w) * M[False, pol[4 + k]][m]
    I = np.eye(len(g)) - P[:, :-2]
    s = np.linalg.solve(I, np.c_[P[:, -2], np.ones(len(g))])
    z = np.argmin(abs(g))
    return s[z]


def fit():
    R.load()
    global ST
    ST = R.setup(), sample()
    with R.mp.get_context("fork").Pool(4) as pool:
        for t in pool.imap(fit1, CAP, chunksize=1):
            print("\n".join(t), flush=True)


def fit1(n):
    now, X = ST
    o = []
    for n in (n,):
        phs, lev, cur = spec(n, now)
        cur = [min(range(0, 26), key=lambda x: abs(x / 1000 - c)) / 1000 for c in cur]
        acts = sorted({0., .003, .005, .0075, .01, .0125, .015, .0175, .02, .0225, .024, *cur, CAP[n]})
        acts = [a for a in acts if a <= max(CAP[n], *cur)]
        mats = [matrices(ph, lev, acts, X) for ph in phs]

        def ev(pols):
            v = [solve(*m, q, ph) for m, q, ph in zip(mats, pols, phs)]
            p, d = np.prod([x[0] for x in v]), v[0][1] + (v[0][0] * v[1][1] if len(v) > 1 else 0)
            return 1 / p - 1, d / p                                         # extra fees, mornings until the pass

        base = [(c,) * 8 for c in cur]
        f0, d0 = ev(base)
        o.append(f"{n}: today {'/'.join(f'{c:.2%}' for c in cur)}: extra fees until the pass {f0:.2f}, mornings {d0:.1f}")
        for lam in (.01, .015, .02, .025, .03, .035, .042, .05, .065, .08):
            best, pols = f0 + lam * d0, [list(b) for b in base]
            for _ in range(6):
                moved = False
                for h in range(len(pols)):
                    for k in range(8):
                        for a in acts:
                            c = [list(x) for x in pols]
                            c[h][k] = a
                            if any(c[h][j] > c[h][j + 1] for j in (0, 1, 2, 4, 5, 6)) or c[h][k % 4] == 0 == c[h][k % 4 + 4] or a == 0 and k < 4:
                                continue
                            f, d = ev(c)
                            if f + lam * d < best - 1e-6:
                                best, pols, moved = f + lam * d, c, True
                if not moved:
                    break
            f, d = ev(pols)
            o.append(f"   day price {lam:.3f}: extra fees {f:.2f} ({f / f0 - 1:+.0%}), mornings {d:.1f} ({d / d0 - 1:+.0%})  FIT|{n}|{lam}|{json.dumps(pols)}")
    return o


def worse(b, w):
    m = N.med
    return [k for k, no in (("days", m(w[:, 2]) > m(b[:, 2])), ("slow case", m(w[:, 2], .9) > m(b[:, 2], .9)), ("profit", w[:, 0].mean() < b[:, 0].mean()), ("year 1", np.median(w[:, 4]) < np.median(b[:, 4])),
                            ("own cash", m(w[:, 3]) > m(b[:, 3])), ("bad-case cash", m(w[:, 3], .95) > m(b[:, 3], .95)), ("red", np.mean(w[:, 4] < 0) > np.mean(b[:, 4] < 0))) if no]


def runner():
    """-> run(list of (account, arm, end, edge, pool, seed)), today's arm per account"""
    import scripts.cfdagree_20261225 as A
    R.load()
    now = R.setup()
    A.rules()
    base = replace(A.BASE, st=1, ask=True, now=True, rs=2, **A.VER["A"])

    def many(js):
        o = R.many([(n, replace(a, end=z), e, q, s) for n, a, z, e, q, s in js if n != FP])
        f = A.many([(None, replace(a, **(N.QUICK if z else {})), e, q, s) for n, a, z, e, q, s in js if n == FP])
        return lambda n, a, z, e, q, SS: np.concatenate([f[(None, replace(a, **(N.QUICK if z else {})), e, q, s)] if n == FP else o[(n, replace(a, end=z), e, q, s)] for s in SS])
    return many, {n: base if n == FP else now[n] for n in CAP}


def show(o):
    return f"{o[:, 0].mean():6,.0f}/yr, day {N.med(o[:, 2]):3.0f} (slow {N.med(o[:, 2], .9):3.0f}), own cash {N.med(o[:, 3]):4,.0f} / {N.med(o[:, 3], .95):5,.0f}, mean {o[:, 3].mean():5,.0f}, year 1 {np.median(o[:, 4]):6,.0f}, red {np.mean(o[:, 4] < 0):5.1%}, fees/yr {o[:, 5].mean():5,.0f}"


def s1():
    many, now = runner()
    SS, arms = range(921, 925), {n: {} for n in CAP}
    for l in open(OUT):
        if "FIT|" in l:
            _, n, lam, t = l.strip().split("|")
            arms[n].setdefault(replace(now[n], tab=tuple(map(tuple, json.loads(t)))), lam)
    r = many([(n, a, 0, "66", "16-23", s) for n in CAP for a in (now[n], *arms[n]) for s in SS])
    for n in CAP:
        b = r(n, now[n], 0, "66", "16-23", SS)
        print(f"{n}\n   today      {show(b)}")
        ok = {}
        for a, lam in arms[n].items():
            w = r(n, a, 0, "66", "16-23", SS)
            x = worse(b, w)
            print(f"   price {lam:5s}{show(w)} | {'ok' if not x else x}")
            if not x and w[:, 3].mean() <= .95 * b[:, 3].mean():
                ok[a] = w[:, 3].mean()
        if ok:
            c = min(ok, key=ok.get)
            print(f"   PICK|{n}|{json.dumps(c.tab)}", flush=True)
        else:
            print("   no arm", flush=True)


def s2():
    many, now = runner()
    SS = range(925, 937)
    pick = {l.split("|")[1]: replace(now[l.split("|")[1]], tab=tuple(map(tuple, json.loads(l.split("|")[2])))) for l in open("docs/jx_runs/cfdstate_s1_20261225.txt") if "PICK|" in l}
    r = many([(n, a, z, e, q, s) for n, c in pick.items() for a in (now[n], c) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
    for n, c in pick.items():
        fail = []
        print(n, c.tab)
        for z, t in enumerate(("slow", "quick")):
            for e in ("66", "full", "bad"):
                for q in N.POOLS:
                    b, w = (r(n, a, z, e, q, SS) for a in (now[n], c))
                    g = w[:, 0].mean() / b[:, 0].mean() - 1
                    x = worse(b, w) + (["mean cash"] if w[:, 3].mean() >= b[:, 3].mean() else []) if e == "66" else ["profit"] if g < -.01 else []
                    fail += [f"{t} {e} {q} {y}" for y in x]
                    if e == "66":
                        print(f"  {t:5s} {q} today {show(b)}\n{'':>12s} new   {show(w)} | profit {g:+.1%}, mean cash {w[:, 3].mean() / b[:, 3].mean() - 1:+.0%}")
        print(f"RESULT {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)


if __name__ == "__main__":
    {"fit": fit, "s1": s1, "s2": s2}[ARGS[0]]()
