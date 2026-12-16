"""CFDSWEEP Addendum C: Z on the real instant-static products, 2016-2020 out-of-sample, at the risk/leverage chosen in
Addendum B (docs/PREREG_CFDSWEEP_20261216.md).

    uv run python -m scripts.cfdsweep_zoos_20261216 | tee docs/jx_runs/cfdsweep_zoos_20261216.txt
"""
from __future__ import annotations

import multiprocessing as mp

import scripts.cfdsweep_instant_20261216 as I

P = I.P
S = P.S
CHOSEN = {  # from docs/jx_runs/cfdsweep_instant_20261216.txt (Z rows): product -> (risk, leverage)
    "Blue Guardian Instant 100K [price $1,000 assumed]": (0.02, 50),
    "Blue Guardian Instant 100K [price $2,000 assumed]": (0.02, 50),
    "IFUNDS Instant 100K ($2,200, 50% split)": (0.03, 20),
    "OFP Instant 100K ($1,499, monthly)": (0.025, 20),
    "PropXP Instant 100K [price $1,000 assumed, 14d]": (0.02, 50),
}


def job(a):
    f, pts = a
    r, size, _, _ = P.FIRMS[f]
    rk, lev = CHOSEN[f]
    v = [P.one(P.capped(S._B[("Z", late)], rk * size, pts, size, lev), r, "SEARCH") for late in (False, True)]
    return a, min(x[0] for x in v), max(x[1] for x in v)


def main() -> int:
    with mp.get_context("fork").Pool(2) as pool:
        for k, v in pool.map(S.build, [("Z", False), ("Z", True)], chunksize=1):
            S._B[k] = v
    with mp.get_context("fork").Pool(4) as pool:
        R = {a: (y, c) for a, y, c in pool.map(job, [(f, p) for f in CHOSEN for p in (1.5, 3.0)])}
    print("CFDSWEEP Addendum C: Z, 2016-2020 (never used here), one account, worse of on-time/late, leverage-capped\n")
    print(f"{'product':<52}{'risk':>6}{'lev':>5}{'16-20 $/yr':>12}{'cash':>9}{'2x cost':>10}  verdict")
    for f, (rk, lev) in CHOSEN.items():
        y, c = R[(f, 1.5)]
        y2, _ = R[(f, 3.0)]
        ok = y > 0 and y2 > 0
        print(f"{f:<52}{rk:>6.1%}{lev:>5}{y:>12,.0f}{c:>9,.0f}{y2:>10,.0f}  {'survives -> firm pages' if ok else 'KILL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
