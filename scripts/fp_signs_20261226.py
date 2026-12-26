"""FundingPips $10K: what an early sign has meant for the first payout and the first year. Description only, no setting depends on it. COSTLIM=1 uv run python -m scripts.fp_signs_20261226"""
import multiprocessing as mp

import numpy as np

import scripts.cfdrelay_20261226 as C

R, N = C.R, C.N
R.load()
F, a = C.arms()[C.FP]


def job(j):
    q, s = j
    aa, o = C.ends(F, a, 0), []
    for p in N.paths(q, s):
        ev, _, lo = C.World(p, F, aa, "66", None).run()
        e = [((t - lo) // N.DAY, v) for t, v in ev]
        d = next((x for x in e if x[1] > 0), (9999, np.nan))
        buys = [t for t, v in e if v < 0 and t <= d[0]]                     # purchases up to the first payout; the first is day 0
        k = [(buys[n] if n < len(buys) else 9999) for n in range(1, 9)]      # day of the 1st..8th failure before any payout
        o.append((d[0], d[1], len(buys) - 1, sum(v for t, v in e if t <= 365), -sum(v for t, v in e if v < 0 and t <= d[0]), *k))
    return j, np.array(o, float)


if __name__ == "__main__":
    J = [(q, s) for q in N.POOLS for s in range(443, 451)]
    with mp.Pool(4) as p:
        r = dict(p.map(job, J))
    for q in N.POOLS:
        x = np.concatenate([r[q, s] for s in range(443, 451)])
        day, amt, n, y1, fees = x[:, :5].T
        print(f"== {q} {len(x)} histories, slow official times")
        for lab, m in [(f"{k} failed before the first payout", n == k) for k in range(4)] + [("4-6 failed", (n >= 4) & (n <= 6)), ("7+ failed", n >= 7)]:
            print(f"  {lab:36s} {np.mean(m):5.1%} | payout day {np.median(day[m]):4.0f} | amount {np.nanmedian(amt[m]):4.0f} | fees {np.median(fees[m]):4.0f} | year 1 {np.median(y1[m]):6,.0f} | year 1 loss {np.mean(y1[m] < 0):5.1%}")
        for k in (1, 2, 3, 4, 7):
            f = x[:, 4 + k]
            m = f < 9999
            print(f"  just had failure {k}, no payout yet: {np.mean(m):5.1%} of histories | first payout after another {np.median(day[m] - f[m]):4.0f} days | year 1 {np.median(y1[m]):6,.0f} | year 1 loss {np.mean(y1[m] < 0):5.1%}")
        for t in (30, 60, 90, 120):
            m = day > t
            print(f"  no payout by day {t:3d}: {np.mean(m):5.1%} | year 1 {np.median(y1[m]):6,.0f} | year 1 loss {np.mean(y1[m] < 0):5.1%} | paid by then: year 1 {np.median(y1[~m]):6,.0f}, loss {np.mean(y1[~m] < 0):5.1%}")
