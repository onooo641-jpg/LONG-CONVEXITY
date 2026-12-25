"""CFDHOUSE, information only: CMC Direct $100K with the two-way rule if US100 carries a commission of 2, 5 or 8 points a round trip (57% share).
HOUSE=A ONLY=CMC CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdhouse_comm_20261225"""
import multiprocessing as mp

import numpy as np

import scripts.cfdhouse_20261225 as H

X, ARM = H.X, (2, 2, 1)


def main():
    H.setup()
    t = X.K.trades()[0]
    yr = np.array([str(d)[:4] for d in t.day])
    s = X.T.slip(t, yr)
    X.TR = {k: X.F.worse(X.T.shrink(s, yr, X.T.SHARE), 1 + k, float(t.px.iloc[-1])) for k in (0, 2, 5, 8)}
    n = next(n for n, z in H.CAP)
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(H.job, [(n, 100, k, q, x, [ARM]) for k in X.TR for q in X.QS for x in (103, 104)]))
    for k in X.TR:
        for q in X.QS:
            print(f"commission {k} points | {q} | " + X.row(*(np.concatenate([r[(n, 100, k, q, x)][a] for x in (103, 104)]) for a in (ARM, H.BASE))))


if __name__ == "__main__":
    main()
