"""CFDPROOF (docs/PREREG_CFDPROOF_20261224.md): the edge measured with the luck of picking taken out.
uv run python -u -m scripts.cfdproof_20261224"""
import itertools
import multiprocessing as mp

import numpy as np

import scripts.cfdluck2_20261224 as L

GRID = list(itertools.product((575, 580, 585, 590, 600, 615, 630), (.05, .075, .10, .125, .15, .20), (3, 4, 6, 8, 10)))
BOT = GRID.index((575, .125, 8))


def cell(x):
    return L.trade(*NQ, *x)


def main():
    global NQ
    NQ = L.tables("NQ")
    with mp.get_context("fork").Pool(4) as p:
        R = p.map(cell, GRID, chunksize=6)
    days = np.unique(np.concatenate([r[0] for r in R]))
    M = np.full((len(days), len(GRID)), np.nan)
    for j, (d, r) in enumerate(R):
        M[np.searchsorted(days, d), j] = r
    out = (days < np.datetime64("2013-01-01")) | (days >= np.datetime64("2026-10-29"))
    b = M[:, BOT]
    for n, m in (("NQ 2010-12", days < np.datetime64("2013-01-01")), ("NQ 29 Oct - 1 Dec 2026", days >= np.datetime64("2026-10-29"))):
        x = b[m & np.isfinite(b)]
        print(f"outside the window, {n}: {len(x)} trades" + (f", average {x.mean():+.3f}" if len(x) else ""))
    M, days = M[~out], days[~out]
    ok = np.isfinite(M)
    X = np.where(ok, M, 0.)
    n, mu = ok.sum(0), X.sum(0) / ok.sum(0)
    t = mu / (np.nanstd(M, 0, ddof=1) / n ** .5)
    best = int(np.argmax(t))
    print(f"\n1. {len(GRID)} settings, {n[BOT]} trades for the bot's setting, 2013 - Oct 2026")
    print(f"  bot {GRID[BOT]}: average {mu[BOT]:+.3f}, t {t[BOT]:.2f}, rank {1 + (t > t[BOT]).sum()}; best {GRID[best]}: {mu[best]:+.3f}, t {t[best]:.2f}; settings above 0: {np.mean(mu > 0):.0%}; middle setting {np.median(mu):+.3f}")
    wk = (days.astype("datetime64[D]").astype(int) - 4) // 28
    u, i = np.unique(wk, return_inverse=True)
    Z = np.where(ok, M - mu, 0.)
    S, C = np.zeros((len(u), len(GRID))), np.zeros((len(u), len(GRID)))
    np.add.at(S, i, Z)
    np.add.at(C, i, ok.astype(float))
    sd = np.nanstd(M, 0, ddof=1)
    g, mx, own = np.random.default_rng(1), [], []
    for _ in range(5000):
        k = np.bincount(g.integers(0, len(u), len(u)), minlength=len(u)).astype(float)
        c = k @ C
        z = (k @ S) / c / (sd / c ** .5)
        mx.append(z.max())
        own.append(z[BOT])
    mx, own = np.array(mx), np.array(own)
    print(f"  best of {len(GRID)} worthless settings reaches the bot's t in {np.mean(mx >= t[BOT]):.1%} of histories, the best setting's t in {np.mean(mx >= t[best]):.1%}; the bot's setting alone (no picking) {np.mean(own >= t[BOT]):.2%}")

    y = days.astype("datetime64[Y]").astype(int) + 1970
    ys = np.unique(y)
    A = np.array([X[y == q].sum(0) for q in ys])
    A2 = np.array([(X[y == q] ** 2).sum(0) for q in ys])
    N = np.array([ok[y == q].sum(0) for q in ys]).astype(float)
    ins, outs, low, bots, picks = [], [], [], [], []
    for h in itertools.combinations(range(len(ys)), len(ys) // 2):
        a = np.zeros(len(ys), bool)
        a[list(h)] = True
        m = A[a].sum(0) / N[a].sum(0)
        s = (A2[a].sum(0) / N[a].sum(0) - m ** 2) ** .5
        j = int(np.argmax(m / s * N[a].sum(0) ** .5))
        o = A[~a].sum(0) / N[~a].sum(0)
        ins.append(m[j]); outs.append(o[j]); low.append(o[j] < np.median(o)); bots.append(o[BOT]); picks.append(j)
    ins, outs, bots = map(np.array, (ins, outs, bots))
    print(f"\n2. Pick on 7 years, measure on the other 7 ({len(ins)} splits)")
    print(f"  picked half {ins.mean():+.3f}, other half {outs.mean():+.3f} -> share that survives {outs.mean() / ins.mean():.0%}; other half at or below 0 in {np.mean(outs <= 0):.1%}; below the middle setting in {np.mean(low):.1%}")
    v, c = np.unique(picks, return_counts=True)
    print("  picked most: " + ", ".join(f"{GRID[a]} {k / len(picks):.0%}" for k, a in sorted(zip(c, v), reverse=True)[:4]))
    print(f"\n3. Bot's setting in {len(bots)} halves of the years: average {bots.mean():+.3f}, worst half {bots.min():+.3f}, above 0 in {np.mean(bots > 0):.1%}")
    print("  by year: " + "  ".join(f"{q} {A[k, BOT] / N[k, BOT]:+.2f}" for k, q in enumerate(ys)))


if __name__ == "__main__":
    main()
