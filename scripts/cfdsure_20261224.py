"""Is profit guaranteed if the firm pays? FundingPips 10K (docs/PREREG_CFDFILL3_20261224.md, addendum 2).
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdsure_20261224"""
import multiprocessing as mp

import numpy as np

import scripts.cfdfill3_20261224 as F

K, A, C, G, Q, FP = F.K, F.A, F.C, F.G, F.Q, F.FP
N, PRICE = "FundingPips 1-Step Flex 100K", 111 / 666


def ten(ev):
    """events of the 100K account -> (day number, money) at $10K"""
    ev = sorted(ev, key=lambda e: e[0])
    t0 = ev[0][0]
    day = [(e[0] - t0).days if hasattr(e[0] - t0, "days") else (e[0] - t0) / np.timedelta64(1, "D") for e in ev]
    a = [e[1] * PRICE if e[1] < 0 else e[1] / 10 - (15 if e[1] < 5000 else 0) for e in ev]
    return np.array(day, float), np.array(a)


A.first = ten


def job(j):
    arm, q = j
    G["real"], G["paths"] = ARMS[arm], PATHS
    G["nz"] = A.NZ = np.zeros(len(ARMS[arm]), bool)
    return j, A.job((N, q, 0.))[2]


def main():
    global ARMS, PATHS
    t = K.trades()[0]
    px0, yr = float(t.px.iloc[-1]), np.array([str(d)[:4] for d in t.day])
    C.setup()
    Q.reset_engine()
    A.BK = A.book()
    G["skip"], G["real"] = np.zeros(len(t), bool), t
    C.lay_paths()
    PATHS = G["paths"]
    h = t.copy()
    for lo, hi in K.POOL.values():
        m = (yr >= lo) & (yr < hi)
        g, c, S = h.pts[m].to_numpy(), FP.FRAC * h.px[m].to_numpy(), h.S[m].to_numpy()
        w = g > 0
        k = (K.rr(t)[m].sum() / 2 + (c / S).sum() - (g[~w] / S[~w]).sum()) / (g[w] / S[w]).sum()
        h.loc[m, "pts"], h.loc[m, "mfe"] = np.where(w, g * k, g), np.where(w, np.maximum(h.mfe[m] * k, g * k), h.mfe[m])
    ARMS = {"full edge": t, "half edge, +1 point": F.worse(h, 1, px0)}
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.map(job, [(a, q) for a in ARMS for q in PATHS if q in K.POOL]))
    print("FundingPips $10K, every payout paid | market | first try pays | payout within $750 of fees | in the red after 1 year / at the end | year 1 bad / typical / good | end bad / typical / good")
    for (a, q), evs in r.items():
        o = []
        for d, x in evs:
            i = np.flatnonzero(x > 0)
            fee = -x[:i[0]].sum() if len(i) else np.inf
            o.append((fee, x[d <= 365].sum(), x.sum()))
        o = np.array(o)
        P = lambda v: " / ".join(f"{np.percentile(v, z):,.0f}" for z in (5, 50, 95))
        print(f"  {a:20s} | {q} | {np.mean(o[:, 0] < 112):.0%} | {np.mean(o[:, 0] <= 750):.1%} | {np.mean(o[:, 1] < 0):.1%} / {np.mean(o[:, 2] < 0):.1%} | {P(o[:, 1])} | {P(o[:, 2])}")


if __name__ == "__main__":
    main()
