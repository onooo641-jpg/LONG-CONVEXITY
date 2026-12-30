"""LASTTRY (docs/PREREG_LASTTRY_20261230.md, description only): both FundingPips tries failed, what then? FXIFY's $5 challenge or a third FundingPips try
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.lasttry_20261230 [s2 | ten | fp3]"""
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.nexttry2_20261230 as B

FX = "FXIFY Pay Later 200K 10K"
TWO, ACT = 1.025 * (77 + 67.76), 1.025 * 79
ARMS = {"0 plan C, stop after two tries": (None, 154.5), "1 FXIFY for $5, one try": (1, TWO + 1.025 * 5 + ACT + .5), "2 FXIFY for $5, up to three tries": (3, TWO + 3 * 1.025 * 5 + ACT + .5),
        "3 third FundingPips try": ("FP", 1.025 * (77 + 71.61 + 77) + .5)}


def tries(k):
    """leave the account at the k-th failure without a payout asked for"""
    left = [k]

    def quit(t, ev, fail):
        if fail and not B.A.paid(ev):
            left[0] -= 1
            return left[0] == 0
        return False
    return quit


def one(p, arm):
    lo = int(np.datetime64(B.N._P["LO"], "m").astype("int64"))
    if arm == "FP":
        return *B.life(B.FP, None, p), False, False
    ev, gone = B.begin(B.FP, p, "66", False, tries(2))
    third, due = bool(gone), False
    if gone and arm:
        n0 = len(ev)
        ev, _ = B.begin(FX, p, "66", False, tries(arm), list(ev), gone[0])
        due = any(abs(float(v) + 79) < 1e-6 for _, v in ev[n0:] if v < 0)
    return sorted(ev, key=lambda v: v[0]), lo, third, due


def job(j):
    a, q, s = j
    out = []
    for p in B.T.paths_y(q, s, 500, B.A.WEEKS):
        ev, lo, third, due = one(p, ARMS[a][0])
        out.append((*B.A.totals(ev, lo, ARMS[a][1]), third, due))
    return j, np.array(out, float)


def check(j):
    q, s = j
    P = B.T.paths_y(q, s, 500, B.A.WEEKS)
    new, old = (np.array([B.A.totals(*f(p)[:2], 154.5) for p in P], float) for f in (lambda p: one(p, None), lambda p: B.life(B.FP, None, p)))
    free = np.array([B.A.totals(*B.life(B.FP, None, p), np.inf) for p in P], float)
    return int((np.abs(new - old).max(axis=1) > 1e-6).sum()), int((np.abs(free - old).max(axis=1) > 1e-6).sum())


def job2(j):
    """stop after two tries, and the same history with up to three $5 tries at FXIFY after them; first try at n, second one at FundingPips"""
    n, q, z, e, s, m = j
    lo, out = int(np.datetime64(B.N._P["LO"], "m").astype("int64")), []
    fee = 77. if n == B.FP else 84. if n == FX else B.G.W[n][0].fee
    own = 154.5 if n == B.FP else 1.025 * (fee + 77) + 10.5                  # the own money of the dashboard's first-year table
    two = 1.025 * (fee + (71.61 if n == B.FP else 77))
    for p in B.T.paths_y(q, s, m, B.A.WEEKS):
        if n == B.FP:
            ev, gone = B.begin(n, p, e, z, tries(2))
        else:
            ev, gone = B.begin(n, p, e, z, tries(1))
            if gone:                                                         # second try: FundingPips by plan C, left at its first failure without a payout
                ev, gone = second(p, gone[0], list(ev), e, z)
        a = B.A.totals(sorted(ev, key=lambda v: v[0]), lo, own)
        n0 = len(ev)
        if gone:
            ev, _ = B.begin(FX, p, e, z, tries(3), list(ev), gone[0])
        due = any(abs(float(v) + 79) < 1e-6 for _, v in ev[n0:] if v < 0)
        b = B.A.totals(sorted(ev, key=lambda v: v[0]), lo, own + 15.375 + ACT)
        out.append((*a, *b, bool(gone), due, b[2] > two + 15.875 and not due and bool(gone)))
    return j, np.array(out, float)


def job3(j):
    """plan C stopped after two tries, and with a third FundingPips try at the full price"""
    q, z, e, s = j
    out = []
    for p in B.T.paths_y(q, s, 500, B.A.WEEKS):
        ev, lo = B.life(B.FP, None, p, e, z)
        out.append((*B.A.totals(ev, lo, 154.5), *B.A.totals(ev, lo, ARMS["3 third FundingPips try"][1]), 0, 0, 0))
    return j, np.array(out, float)


def second(p, t, before, e, z):
    """FundingPips by plan C from minute t on, stopped at its first failure if nothing was ever paid -> all events, the minute it was left"""
    ev = B.A.plan_c(p, t, before, e, z)
    ev.sort(key=lambda v: v[0])
    soon = lambda i: [y for y in ev if y[0] <= ev[i][0] + 8 * 1440]          # a payout asked for before the failure may still be on its way (a new account can't pay within 8 days)
    k = next((i for i, (_, v) in enumerate(ev) if i and v < 0 and not B.A.paid(before + soon(i))), None)
    return (before + ev, None) if k is None else (before + ev[:k], (ev[k][0], True))


def show(n, x):
    q = list(x)
    f = lambda g: " / ".join(g(x[k]) for k in q)
    gain = [x[k][:, 4].mean() / x[k][:, 0].mean() - 1 for k in q]
    pts = [100 * (np.mean(x[k][:, 5] < 365) - np.mean(x[k][:, 1] < 365)) for k in q]
    print(f"{n:34s} first year {f(lambda y: f'{y[:, 0].mean():,.0f}')} -> {f(lambda y: f'{y[:, 4].mean():,.0f}')} ({' / '.join(f'{g:+.1%}' for g in gain)}) | paid within a year {f(lambda y: f'{np.mean(y[:, 1] < 365):.1%}')} -> "
          f"{f(lambda y: f'{np.mean(y[:, 5] < 365):.1%}')} ({' / '.join(f'{v:+.1f}' for v in pts)}) | below zero {f(lambda y: f'{np.mean(y[:, 0] < 0):.0%}')} -> {f(lambda y: f'{np.mean(y[:, 4] < 0):.0%}')} | own cash average "
          f"{f(lambda y: f'{y[:, 2].mean():.0f}')} -> {f(lambda y: f'{y[:, 6].mean():.0f}')}, at most {f(lambda y: f'{y[:, 6].max():.0f}')} | both failed {f(lambda y: f'{y[:, 8].mean():.1%}')}, $79 due {f(lambda y: f'{y[:, 9].mean():.1%}')}, over $16 extra without a pass {f(lambda y: f'{y[:, 10].sum():.0f}')}")
    return gain, pts


def more(what):
    B.ready()
    N = B.N
    with mp.get_context("fork").Pool(4) as P:
        if what == "s2":
            cells = [(z, e) for z, e in ((False, "66"), (True, "66"), (False, "full"), (False, "bad"))]
            r = dict(P.imap_unordered(job2, [(B.FP, q, z, e, s, 500) for q in N.POOLS for z, e in cells for s in range(2921, 2929)], chunksize=1))
            bad = []
            for z, e in cells:
                g, p = show(f"{'quick' if z else 'slow'}, {dict([('66', '57% of the edge'), ('full', 'whole edge'), ('bad', 'bad stops')])[e]}", {q: np.concatenate([r[B.FP, q, z, e, s, 500] for s in range(2921, 2929)]) for q in N.POOLS})
                bad += [f"{z} {e}"] if (min(g) < .01 or min(p) < 5 if e == "66" else e == "bad" and min(g) < -.01) else []
            print("RESULT|" + ("FAIL: " + ", ".join(bad) if bad else "ADVICE for both tries failed"))
        elif what == "fp3":
            cells = [(z, e) for z, e in ((False, "66"), (True, "66"), (False, "full"), (False, "bad"))]
            r = dict(P.imap_unordered(job3, [(q, z, e, s) for q in N.POOLS for z, e in cells for s in range(2921, 2929)], chunksize=1))
            for z, e in cells:
                show(f"{'quick' if z else 'slow'}, {dict([('66', '57% of the edge'), ('full', 'whole edge'), ('bad', 'bad stops')])[e]}", {q: np.concatenate([r[q, z, e, s] for s in range(2921, 2929)]) for q in N.POOLS})
        else:
            names = [n for n in B.G.W if n != B.FP]
            r = dict(P.imap_unordered(job2, [(n, q, False, "66", s, 500) for n in names for q in N.POOLS for s in range(2931, 2935)], chunksize=1))
            for n in names:
                g, p = show(n, {q: np.concatenate([r[n, q, False, "66", s, 500] for s in range(2931, 2935)]) for q in N.POOLS})
                print(f"RESULT|{n}|{'FAIL' if min(g) < .01 or min(p) < 5 else 'ADVICE for both tries failed'}")


if __name__ == "__main__" and ARGS:
    more(ARGS[0])
elif __name__ == "__main__":
    B.ready()
    N, sd = B.N, range(2911, 2915)
    with mp.get_context("fork").Pool(4) as P:
        c = np.array(P.map(check, [(q, s) for q in N.POOLS for s in sd], chunksize=1)).sum(axis=0)
        r = dict(P.imap_unordered(job, [(a, q, s) for a in ARMS for q in N.POOLS for s in sd], chunksize=1))
    print(f"check: arm 0 against plan C from the old code: {c[0]} of 4000 histories differ (the same comparison without the $154 limit, must differ: {c[1]})")
    al = {a: {q: np.concatenate([r[a, q, s] for s in sd]) for q in N.POOLS} for a in ARMS}
    o = al["0 plan C, stop after two tries"]
    for a in ARMS:
        f = lambda g: " / ".join(g(al[a][q]) for q in N.POOLS)
        up = " / ".join(f"{al[a][q][:, 0].mean() / o[q][:, 0].mean() - 1:+.1%}" for q in N.POOLS)
        ch = " / ".join(f"{100 * (np.mean(al[a][q][:, 1] < 365) - np.mean(o[q][:, 1] < 365)):+.1f}" for q in N.POOLS)
        print(f"\n## {a}\n   first year {f(lambda y: f'{y[:, 0].mean():,.0f}')} ({up}) | middle {f(lambda y: f'{np.median(y[:, 0]):,.0f}')} | paid by day 90 {f(lambda y: f'{np.mean(y[:, 1] <= 90):.1%}')}, by day 180 {f(lambda y: f'{np.mean(y[:, 1] <= 180):.1%}')}, "
              f"within a year {f(lambda y: f'{np.mean(y[:, 1] < 365):.1%}')} ({ch} points) | below zero {f(lambda y: f'{np.mean(y[:, 0] < 0):.1%}')}")
        print(f"   own cash: average {f(lambda y: f'{y[:, 2].mean():.1f}')}, middle {f(lambda y: f'{np.median(y[:, 2]):.0f}')}, at most {f(lambda y: f'{y[:, 2].max():.1f}')}, above $154 in {f(lambda y: f'{np.mean(y[:, 2] > 154.5):.1%}')} | "
              f"both tries failed in {f(lambda y: f'{np.mean(y[:, 4]):.1%}')}, $79 due in {f(lambda y: f'{np.mean(y[:, 5]):.1%}')}")
