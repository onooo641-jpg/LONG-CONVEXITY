"""LUCIDLIKE parts A and B (docs/PREREG_LUCIDLIKE_20261209.md).

    uv run python -m scripts.lucidlike_20261209 | tee docs/jx_runs/lucidlike_20261209.txt
"""
from __future__ import annotations

import multiprocessing as mp

import scripts.firmfit_20261208 as FF
import scripts.topstepz_20261209 as TZ

L, M = FF.L, FF.M
WINS = FF.WINS
BASE = {k: getattr(L, k) for k in ("RULES", "FUNDED", "LIVE")}
MONTHLY_5 = 5 * 49.0 * 12


def set_variant(v):
    for k, r in BASE.items():
        setattr(L, k, r if v == "eod" else M.R(r, realtime_mll=True, realtime_eval=True))


def job_a(args):
    strat, late, w, v = args
    set_variant(v)
    return args, FF.price("Lucid", FF.accounts(strat, 1300, late), w)


def job_b(args):
    risk, late, w = args
    return args, TZ.price(FF.accounts("W", risk, late), w)


def main() -> int:
    specs = [("friend", s, (r, lt)) for s in ("Z", "W") for r in (900, 1300) for lt in (False, True)]
    specs += [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (kind, a, b), v in pool.map(FF.build, specs, chunksize=1):
            if kind == "own":
                FF._B[("Session", a)] = list(v.values())
            else:
                FF._B[(a, b[0], b[1])] = v
    with mp.get_context("fork").Pool(4) as pool:
        A = dict(pool.map(job_a, [(s, lt, w, v) for s in ("W", "Z", "Session") for lt in (False, True) for w in WINS
                                  for v in ("eod", "live")], chunksize=1))
        B = dict(pool.map(job_b, [(r, lt, w) for r in (900, 1300) for lt in (False, True) for w in WINS], chunksize=1))
    print("LUCIDLIKE A: Lucid 5 accounts at $1,300, worse of on-time and 1 min late; (i) loss limit on end-of-day balance\n"
          "(as modelled), (ii) on open P&L in real time, (iii) = (ii) minus $49/month per account ($/yr only)\n")
    print(f"{'strategy':<10}{'variant':<16}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    for s in ("W", "Z", "Session"):
        for v, lab in (("eod", "(i) end of day"), ("live", "(ii) live check")):
            yr = {w: min(A[(s, False, w, v)][0], A[(s, True, w, v)][0]) for w in WINS}
            cash = max(A[(s, lt, w, v)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
            print(f"{s:<10}{lab:<16}" + "".join(f"{yr[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
            if v == "live":
                print(f"{s:<10}{'(iii) + monthly':<16}" + "".join(f"{yr[w] - MONTHLY_5:>10,.0f}" for w in WINS))
    print("\nLUCIDLIKE B: W on 5 Topstep 50K (Consistency path), API $174/yr, worse of on-time and 1 min late\n")
    print(f"{'strategy':<12}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    worst = {}
    for r in (900, 1300):
        yr = {w: min(B[(r, False, w)][0], B[(r, True, w)][0]) for w in WINS}
        cash = max(B[(r, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
        worst[r] = (yr, cash)
        print(f"{'W $' + format(r, ','):<12}" + "".join(f"{yr[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
    best = max((900, 1300), key=lambda r: worst[r][0]["VALIDATE"])
    yr, cash = worst[best]
    ok = yr["HOLDOUT"] >= 3000 and yr["VALIDATE"] >= 0 and cash <= 15000
    print(f"Choice by 2021-23 (worse-of): W ${best:,}: 2021-23 ${yr['VALIDATE']:,.0f}, 2024-26 ${yr['HOLDOUT']:,.0f}, "
          f"cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'} (verdict)")
    real, med, pos = FF.coin("Topstep", "W", best)
    print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
