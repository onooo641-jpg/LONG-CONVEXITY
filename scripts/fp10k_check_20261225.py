"""CFDRULES2 check 1: with the old rules on, the new simulator must equal the old engine history by history.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -m scripts.fp10k_check_20261225"""
import multiprocessing as mp

import numpy as np

import scripts.cfdone_20261225 as S
import scripts.fp10k_20261225 as N

ARMS = [(("V", .022), N.Arm(**N.OLD)), (("R", .014), N.Arm(**N.OLD, v3=False))]


def job(j):
    (o, n), e, q, s = j
    x = S.job((e, q, s, o))[1][0.]                                          # profit, fees before the payout, days, own cash, year 1, fees a year
    y = np.array([N.stats(N.run(p, n, e)) for p in N.paths(q, s)])[:, [0, 1, 2, 3, 4, 5]]
    d = np.abs(np.nan_to_num(x, posinf=-1) - np.nan_to_num(y, posinf=-1)).max(1)
    return f"CHECK {o} {e} {q} seed {s}: {np.mean(d < .02):.1%} of 200 histories identical | profit {x[:, 0].mean():,.2f} vs {y[:, 0].mean():,.2f} | first differing {np.flatnonzero(d >= .02)[:5].tolist()}"


if __name__ == "__main__":
    S.X.setup()
    N.load()
    with mp.get_context("fork").Pool(4) as p:
        for x in p.imap_unordered(job, [(a, e, q, 191) for a in ARMS for e in ("66", "bad") for q in N.POOLS]):
            print(x, flush=True)
