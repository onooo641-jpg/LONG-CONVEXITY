"""CFDRULES3 check 1: old rules on -> equal to the old engine, history by history.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -m scripts.firms_check_20261225"""
import multiprocessing as mp
import pickle

import numpy as np

import scripts.cfdall66_20261224 as X
import scripts.firms_rules_20261225 as M

A, C, G, S, T = X.A, X.C, X.G, X.S, X.T


DEBUG = [0]


def job(j):
    del DEBUG[1:]
    n, q = j
    G["real"] = TR
    if n == "Finotive 1-Phase Pro":
        ns, f = G["pro"], G["pro"]["replay"]
        G["pro"] = {**ns, "replay": lambda *a, **k: f(*a, **{**k, "perks": False})}
    e = A.job((M.REG[n], q, 0.))[2]
    F, out = M.FIRMS[n], []
    if n == "Finotive 1-Phase Pro":
        G["pro"] = ns
    for (i, sh), ev in zip(G["paths"][q], e):
        y = M.run([(int(a), int(b)) for a, b in zip(i, sh)], F, M.Arm(on=("open", "minpay", "news")) if "Pro" in n and "Fin" in n else M.Arm(end=-1))[0]
        x = sorted(ev, key=lambda z: z[0])
        g = lambda z: (sum(v for _, v in z), sum(-v for _, v in z if v < 0), sum(v > 0 for _, v in z))
        if DEBUG and abs(g(x)[0] - g(y)[0]) > 1 and len(DEBUG) < 3:
            DEBUG.append(1)
            k = next((k for k, (u, w) in enumerate(zip(x, y)) if abs(u[1] - w[1]) > .5), min(len(x), len(y)))
            show = lambda z: [(str(np.datetime64(int(t), "m") if isinstance(t, int) else t)[:16], round(v)) for t, v in z[max(0, k - 2):k + 3]]
            print(n, q, "OLD", show(x), "NEW", show(y), flush=True)
        out.append(np.array(g(x)) - np.array(g(y)))
    d = np.abs(np.array(out))
    return f"{n:22s} {q}: {np.mean(d.max(1) < 1):6.1%} identical | largest difference in total profit {d[:, 0].max():,.2f}, mean {np.array(out)[:, 0].mean():,.2f} | first {np.flatnonzero(d.max(1) >= 1)[:4].tolist()}"


if __name__ == "__main__":
    C.setup()
    A.NZ = G["nz"]
    X.Q.reset_engine()
    G["pro"] = S.B.pro_engine()
    TR = pickle.load(open(M.N.PREP, "rb"))["TR"]["66"]                      # the same trade table on both sides (57% of the edge)
    A.BK = A.book()
    M.load()
    fk = {}
    with mp.get_context("fork").Pool(4) as p:
        for x in p.imap(job, [(n, q) for n in M.FIRMS for q in ("24-26", "16-23")]):
            print(x, flush=True)
