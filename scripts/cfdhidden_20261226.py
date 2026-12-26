"""CFDHIDDEN (docs/PREREG_CFDHIDDEN_20261226.md): uv run python -u -m scripts.cfdhidden_20261226 cost | idle"""
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdcross_20261226 as P

R, N, FP, C, DAY = P.R, P.N, P.FP, P.C, P.DAY
SC = {"A today": (0., (), 0.), "B realistic": (.025, (10., .02), 0.), "C harsh": (.105, (10., .03), 1.)}
STEPS = (2, 4, 6, 8, 10, 12, 16, 20)


def cost(j):
    n, fa, q, s, (up, xfer, pts) = j
    R.XFER = N.XFER = xfer
    N._P["FRAC"] = BASE + pts / 29919.25
    out = []
    for p in N.paths(q, s):
        ev, req, lo = P.Pair(p, fa, None, "66").run()
        out.append(N.stats(([(t, v * (1 + up) if v < 0 else v) for t, v in ev], req, lo)))
    return (n, q, s, (up, xfer, pts)), np.array(out)


class Gaps(P.Pair):
    """longest pause between two trades of the same account, in days, per account that traded"""

    def __init__(self, *a):
        super().__init__(*a)
        self.last, self.gap, self.all = {}, {}, {0: [], 1: []}

    def failed(self, k, t, fee):
        self.all[k].append(self.gap.pop(k, 0))
        self.last.pop(k, None)
        super().failed(k, t, fee)


def idle(j):
    n, main, spare, q, s = j
    tot = {0: [], 1: []}
    for p in N.paths(q, s, 100):
        w = Gaps(p, main, spare, "66")
        # wrap each account's stepper: a trade today closes the pause
        old = P.Book.mk if hasattr(P.Book, "mk") else None
        opened = w.open

        def open_(k, t=None):
            opened(k, t)
            g = w.g[k]

            class G:
                def send(self, x):
                    did, on = g.send(x)
                    if did:
                        d = (N._P["ent"][x[0]] + x[1] * DAY) // DAY
                        if k in w.last:
                            w.gap[k] = max(w.gap.get(k, 0), d - w.last[k])
                        w.last[k] = d
                    return did, on
            w.g[k] = G()
        w.open = open_
        w.run()
        for k in (0, 1):
            tot[k] += w.all[k] + ([w.gap[k]] if k in w.gap else [])
    return n, tot


if __name__ == "__main__":
    R.load()
    V = C.arms()
    if len(ARGS) > 1:
        V = {n: x for n, x in V.items() if any(n.startswith(y) for y in ARGS[1].split(","))}
    BASE = N._P["FRAC"]
    seeds = lambda n: range(871, 877) if n == FP else range(311, 315)
    if ARGS[0] == "cost":
        S = {**SC, **{f"B +{k}": (.025, (10., .02), float(k)) for k in STEPS}}
        with mp.get_context("fork").Pool(4) as p:
            r = dict(p.imap_unordered(cost, [(n, V[n], q, s, c) for n in V for q in N.POOLS for k, c in S.items() for s in (seeds(n) if k in SC else seeds(n)[:2])]))
        for n in V:
            for q in N.POOLS:
                al = lambda k: np.concatenate([r[(n, q, s, S[k])] for s in (seeds(n) if k in SC else seeds(n)[:2])])
                y = [al("B realistic")[:, 0].mean()] + [al(f"B +{k}")[:, 0].mean() for k in STEPS]
                be = float("inf")
                for (x0, y0), (x1, y1) in zip(zip((0, *STEPS), y), zip(STEPS, y[1:])):
                    if y0 > 0 >= y1:
                        be = x0 + (x1 - x0) * y0 / (y0 - y1)
                        break
                print(f"{n:24s} {q} " + " | ".join(f"{k}: {al(k)[:, 0].mean():6,.0f}/yr day {N.med(al(k)[:, 2]):3.0f} cash {N.med(al(k)[:, 3]):4.0f} red {np.mean(al(k)[:, 4] < 0):5.1%}" for k in SC) + f" | break-even +{be:.1f} points", flush=True)
    else:
        J = [(n, V[n], None, q, 1041) for n in V for q in N.POOLS] + [(f"{m} + spare", V[m], V[FP], q, 1041) for m in (FP, "AIFO 2-Step 10K", "Finotive 1-Phase 10K") for q in N.POOLS]
        with mp.get_context("fork").Pool(4) as p:
            for n, t in p.imap(idle, J):
                for k in (0, 1):
                    if t[k]:
                        x = np.array(t[k])
                        print(f"{n:38s} account {'main' if not k else 'spare'}: longest pause {x.max():3.0f} days, over 21 days {np.mean(x > 21):5.1%}, over 30 days {np.mean(x > 30):5.1%} of {len(x)} accounts", flush=True)
