"""Description for docs/PREREG_NEXTTRY_20261230.md: what ONE try at each $10K account brings (2016-23, slow, 57% edge, card and payout costs in).
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.pertry_20261230"""
import multiprocessing as mp

import numpy as np

from scripts.simready import init

DAY = 1440
back = lambda v: isinstance(v, N.Back)


def one(j):
    n, sd = j
    out = []
    for p in N.paths("16-23", sd):
        ev, gone, lo = G.first(n, p, "66", False, lambda t, ev, fail: fail and not any(v > 0 and not back(v) for w, v in ev))
        pays = [((t - lo) // DAY, float(v)) for t, v in ev if v > 0 and not back(v)]
        fees = [((t - lo) // DAY, float(v)) for t, v in ev if v < 0]
        if gone:
            out.append((0, (gone[0] - lo) // DAY, sum(1.025 * v for d, v in fees) + sum(float(v) for t, v in ev if back(v)), np.nan, np.nan))
        elif pays:
            d0, v0 = min(pays)
            out.append((1, d0, np.nan, v0, sum(float(v) * (1.025 if v < 0 else 1.) for t, v in ev if (t - lo) // DAY < 365)))
        else:
            out.append((-1, *[np.nan] * 4))
    return j, np.array(out, float)


if __name__ == "__main__":
    G = init()
    N = G.N
    names = [G.FP] + [n for n in G.W if n != G.FP]
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(one, [(n, s) for n in names for s in range(2721, 2725)], chunksize=1))
    print("one try at                 | chance of a payout | days until lost | days to the first payout, typical | a lost try costs | first payout | first-year money if it works | chance x that, minus lost tries")
    for n in names:
        x = np.concatenate([r[n, s] for s in range(2721, 2725)])
        a, b = x[x[:, 0] == 1], x[x[:, 0] == 0]
        c = len(a) / (len(a) + len(b))
        print(f"{n:26s} | {c:5.1%} | {b[:, 1].mean():5.1f} | {np.median(a[:, 1]):4.0f} | {b[:, 2].mean():5.0f} | {np.median(a[:, 3]):4.0f} | {a[:, 4].mean():6,.0f} | {c * a[:, 4].mean() + (1 - c) * b[:, 2].mean():6,.0f}")
