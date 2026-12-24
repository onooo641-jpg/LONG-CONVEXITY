"""CFDLESS (docs/PREREG_CFDLESS_20261224.md): a smaller start that is worse than a bigger one on no figure.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv LEAN_SEED=1 LESS_POOL=16-23 uv run python -u -m scripts.cfdless_20261224   (then LESS=choose; LESS=confirm)
"""
import itertools
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdmore_20261224 as M

T, S, K, PR, E, W, C, G, A = M.T, M.S, M.K, M.PR, M.E, M.W, M.C, M.G, M.A
STARTS = (350., 500., 600., 750., 1000., 1250., 1500., 2000., 2500., 3000., 5000.)
PLAN = ("T3", 2000., (2e4, True))
RULES = [None, *itertools.product((1.5, 2., 3.), (False, True), (False, True))]
REFS = (1000., 1500., 3000., 5000.)


def gjob(j):
    q, h = j
    lv, lu = S.Lives(q, h, 1.), PR.Lucid(G["paths"][q][h])
    return j, [[[M.grow(lv, lu, c, PLAN, cap, f)[:2] for c in STARTS] for cap in M.CAPS] for f in RULES]


def pjob(j):
    q, h = j
    lv, lu = S.Lives(q, h, 1.), PR.Lucid(G["paths"][q][h])
    return j, [M.grow(lv, lu, c, PLAN, None, None, True) for c in STARTS]


def pocket():
    print("start | market | most money ever paid in: typical / 4 in 5 / 19 in 20 / worst | only the first fee | at most two fees | typical profit 1 / 2 years")
    for i, c in enumerate(STARTS):
        fee = W.F["fpips"][1][E.first_size(c)][0]
        for q in ("24-26", "16-23"):
            a = np.concatenate([np.load(f"data/cache/cfdlessP_{q}_{s}.npy")[:, i] for s in (1, 2, 3, 4)])
            o = a[:, 2]
            print(f"  ${c:>5,.0f} | {q} | " + " / ".join(f"{np.percentile(o, x):,.0f}" for x in (50, 80, 95, 100)) + f" | {np.mean(o <= fee + 1):.0%} | {np.mean(o <= 2 * fee + 1):.0%} | {np.median(a[:, 0]):,.0f} / {np.median(a[:, 1]):,.0f}")


def figs(q, seeds):
    """rule, start -> year 1 median, two-year median, unlucky two years, two-year median in the $25K world, big loss %"""
    o = []
    for s in seeds:
        a = np.load(f"data/cache/cfdless_{q}_{s}.npy")
        o.append([np.median(a[:, :, 0, :, 0], 0), np.median(a[:, :, 0, :, 1], 0), np.percentile(a[:, :, 0, :, 1], 20, axis=0), np.median(a[:, :, 1, :, 1], 0), (a[:, :, 0, :, 1] < -.5 * np.array(STARTS)).mean(0) * 100])
    return np.mean(o, 0)


def fmt(v):
    return "y1 {:>7,.0f} y2 {:>7,.0f} unlucky {:>7,.0f} $25K world {:>7,.0f} big loss {:4.1f}%".format(*v)


def choose():
    f = figs("16-23", (1, 2))
    ix = {c: i for i, c in enumerate(STARTS)}
    for r in REFS:
        ref = f[:, 0, ix[r]]
        print(f"\nreference ${r:,.0f} (2016-23): {fmt(ref)}")
        for c in STARTS:
            if c > r:
                break
            v = f[:, :, ix[c]]
            ok = [i for i in range(len(RULES)) if all(v[k, i] >= (1.05 * ref[k] if ref[k] > 0 else ref[k]) for k in range(4)) and v[4, i] <= ref[4] + 1e-9]
            near = max(range(len(RULES)), key=lambda i: min((v[k, i] - ref[k]) / abs(ref[k]) for k in (0, 1, 3)) - max(0, v[4, i] - ref[4]))
            i = max(ok, key=lambda i: v[1, i]) if ok else near
            print(f"  ${c:>5,.0f} {'CHOSEN' if ok and c < r else 'same start, better' if ok else 'closest'} {RULES[i]}: {fmt(v[:, i])}")
            if ok:
                break


def confirm():
    """LESS_PICK = 'R:start:rule index' separated by commas."""
    for p in os.environ["LESS_PICK"].split(","):
        r, c, i = p.split(":")
        j, k, i = STARTS.index(float(r)), STARTS.index(float(c)), int(i)
        good = True
        print(f"\n${float(c):,.0f} with {RULES[i]} against ${float(r):,.0f} present")
        for q, ss in (("16-23", (1, 2)), ("24-26", (1, 2)), ("16-23", (3, 4)), ("24-26", (3, 4))):
            f = figs(q, ss)
            a, b = f[:, 0, j], f[:, i, k]
            ok = (b[:4] >= a[:4]).all() and b[4] <= a[4] + 1e-9
            good &= ok or (q, ss) == ("16-23", (1, 2))
            print(f"  {q} seeds {ss}: {fmt(a)}\n{'':>22s}-> {fmt(b)} {'ok' if ok else 'WORSE somewhere'}")
        print("  ->", "ADOPT" if good else "FAIL")


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    K.engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    PR.zbook()
    seed = os.environ["LEAN_SEED"]
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(int(seed))
    C.lay_paths()
    np.random.default_rng = old
    n, q = int(os.environ.get("LESS_N", "200")), os.environ["LESS_POOL"]
    if os.environ.get("LESS") == "P":
        with mp.get_context("fork").Pool(4) as p:
            for q in q.split(","):
                np.save(f"data/cache/cfdlessP_{q}_{seed}.npy", np.array([v for _, v in sorted(p.imap_unordered(pjob, [(q, h) for h in range(n)], chunksize=2), key=lambda t: t[0][1])], float))
        return
    with mp.get_context("fork").Pool(4) as p:
        r = np.array([v for _, v in sorted(p.imap_unordered(gjob, [(q, h) for h in range(n)], chunksize=2), key=lambda t: t[0][1])], float)
    if n == 200:
        np.save(f"data/cache/cfdless_{q}_{seed}.npy", r)
        old = f"data/cache/cfdmore_{q}_{seed}.npy"                         # the reference must equal CFDMORE's adopted plan
        i = 3 if int(seed) > 2 else M.PL.index(PLAN)
        print("reference equals CFDMORE:", np.allclose(np.load(old)[:, i][:, :, 1:4, :2], r[:, 0][:, :, [4, 6, 9]]) if os.path.exists(old) else "no file")


if __name__ == "__main__":
    {"choose": choose, "confirm": confirm, "pocket": pocket}.get(os.environ.get("LESS"), main)()
