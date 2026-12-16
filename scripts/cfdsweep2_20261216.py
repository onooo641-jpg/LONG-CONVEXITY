"""CFDSWEEP2 Stage 1 (docs/PREREG_CFDSWEEP2_20261216.md): close-only (balance-based) CFD shapes, one account,
leverage-capped (1:20, 1:50 separately), payouts every 14 days, 2016-20 out-of-sample kill check.

    uv run python -m scripts.cfdsweep2_20261216 | tee docs/jx_runs/cfdsweep2_20261216.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import scripts.cfdsweep_20261216 as S
import scripts.cryptostock_price_20261216 as P

SIZE = 100_000
P.WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
LEVS = (20, 50)


def rules(shape):
    r = S.rules(shape, SIZE, "close-only")
    price = 1000.0 if S.SHAPES[shape][0] == "instant" else 500.0
    return dc.replace(r, one_time_price=price, reset=price, payout_every_days=14.0)


P.FIRMS = {sh: (rules(sh), SIZE, LEVS, S.SHAPES[sh][3]) for sh in S.SHAPES}


def main() -> int:
    with mp.get_context("fork").Pool(4) as pool:
        for k, v in pool.map(S.build, [(s, lt) for s in ("Z", "W") for lt in (False, True)], chunksize=1):
            S._B[k] = v
    jobs = [(f, st, rk, pts, lev) for f, (_, _, levs, daily) in P.FIRMS.items() for st in ("W", "Z")
            for rk in S.RISKS if daily is None or rk < daily for lev in levs for pts in (1.5, 3.0)]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(P.cell, jobs, chunksize=2))
    print("CFDSWEEP2 Stage 1: close-only (balance-based) shapes, 100K, one account, payouts every 14 days, leverage cap,\n"
          "worse of on-time/late, 1.5 pts (2x = 3 pts), FX 1.5%; risk chosen on 2021-23; then 2024-26 and 2016-20 read.\n")
    print(f"{'shape':<46}{'st':<3}{'lev':>4}{'risk':>7}{'21-23':>9}{'24-26':>9}{'cash':>8}{'ROI':>6}{'24-26 2x':>9}"
          f"{'16-20':>9}{'16-20 2x':>9}  verdict")
    surv = 0
    for f in P.FIRMS:
        for st in ("W", "Z"):
            for lev in LEVS:
                ks = [k for k in R if k[0] == f and k[1] == st and k[4] == lev and k[3] == 1.5 and R[k]["VALIDATE"][0] >= 0]
                if not ks:
                    print(f"{f:<46}{st:<3}{lev:>4}   no risk with 2021-23 >= 0  KILL")
                    continue

                def cash(k):
                    return max(R[k][w][1] for w in P.WINS)
                k = max(ks, key=lambda k: R[k]["VALIDATE"][0] / cash(k) if cash(k) > 0 else -1e9)
                o, o2 = R[k], R[(f, st, k[2], 3.0, lev)]
                c = cash(k)
                h = o["HOLDOUT"][0]
                roi = h / c if c > 0 else float("nan")
                ok = (h >= 3000 and roi >= P.TOPSTEP_ROI and o2["HOLDOUT"][0] > 0 and o["SEARCH"][0] > 0
                      and o2["SEARCH"][0] > 0)
                surv += ok
                print(f"{f:<46}{st:<3}{lev:>4}{k[2]:>7.2%}{o['VALIDATE'][0]:>9,.0f}{h:>9,.0f}{c:>8,.0f}{roi:>6.0%}"
                      f"{o2['HOLDOUT'][0]:>9,.0f}{o['SEARCH'][0]:>9,.0f}{o2['SEARCH'][0]:>9,.0f}  {'SURVIVE' if ok else 'KILL'}",
                      flush=True)
    print(f"\nStage 1 survivors: {surv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
