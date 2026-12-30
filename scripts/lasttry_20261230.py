"""LASTTRY (docs/PREREG_LASTTRY_20261230.md, description only): both FundingPips tries failed, what then? FXIFY's $5 challenge or a third FundingPips try
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.lasttry_20261230"""
import multiprocessing as mp

import numpy as np

import scripts.nexttry2_20261230 as B

FX = "FXIFY Pay Later 200K 10K"
TWO, ACT = 1.025 * (77 + 67.76), 1.025 * 79
ARMS = {"0 plan C, stop after two tries": (None, 154.5), "1 FXIFY for $5, one try": (1, TWO + 1.025 * 5 + ACT + .5), "2 FXIFY for $5, up to three tries": (3, TWO + 3 * 1.025 * 5 + ACT + .5),
        "3 third FundingPips try": ("FP", 1.025 * (77 + 2 * 67.76) + .5)}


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


if __name__ == "__main__":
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
