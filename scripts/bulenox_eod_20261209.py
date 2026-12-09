"""LUCIDLIKE2 addendum C: Bulenox 50K Option 2 (EOD) re-priced close-only, Jx's session streams
(docs/PREREG_LUCIDLIKE2_20261209.md).

    uv run python -m scripts.bulenox_eod_20261209 | tee docs/jx_runs/bulenox_eod_20261209.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import numpy as np

import scripts.bulenox_20261208 as BX

FF, M = BX.FF, BX.M
CELLS = [(p, r) for p in ("Momentum Opt 2", "Qualification Opt 2") for r in (900, 1300)]
# close-only breach; DLL counts open P&L (handled in cost below, so the per-trade cap is off)
BX.PRODUCTS = {p: (dc.replace(BX.PRODUCTS[p][0], realtime_mll=False, realtime_eval=False), BX.PRODUCTS[p][1])
               for p, _ in dict.fromkeys(CELLS)}
DLLS = {p: BX.PRODUCTS[p][1] for p in BX.PRODUCTS}
_cost = BX.cost
_prod = {"p": None}


def cost(t):
    """Commission as PROPSEARCH8; a trade whose open loss (incl. commission) reaches the DLL is closed at -DLL."""
    t = _cost(t)
    dll = DLLS[_prod["p"]]
    comm = BX.COMM * t["contracts"]
    hit = (t["mae_usd"] + comm) >= dll
    net = np.where(hit, -dll, np.maximum(t["net_pnl"].to_numpy(), -dll))
    return t.assign(net_pnl=net)


BX.cost = cost
_price = BX.price


def price(prod, risk, late, w, rules=None):
    _prod["p"] = prod
    return _price(prod, risk, late, w, rules)


def job(args):
    return args, price(*args)


def main() -> int:
    with mp.get_context("fork").Pool(2) as pool:
        for (_, lt, _), v in pool.map(FF.build, [("own", lt, None) for lt in (False, True)], chunksize=1):
            FF._B[("Session", lt)] = list(v.values())
    jobs = [(p, r, lt, w) for p, r in CELLS for lt in (False, True) for w in BX.WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("Bulenox 50K Option 2 (EOD) CLOSE-ONLY (breach on closing balance; page: 'based only on your closing account\n"
          "balance. Intraday fluctuations do not affect your threshold'), Jx's five session streams, DLL on open P&L\n"
          f"(trade closed at -DLL), worse of on-time and 1 min late; net $/yr after fees, FX, commission ${BX.COMM}/micro,\n"
          f"per-user fees ${BX.FEES_YR:,.0f}/yr; max cash 2021-26 incl. fees\n")
    print(f"{'product':<22}{'risk':>7}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    worst = {}
    for p, r in CELLS:
        v = {w: min(R[(p, r, False, w)][0], R[(p, r, True, w)][0]) for w in BX.WINS}
        cash = max(R[(p, r, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
        worst[(p, r)] = (v, cash)
        print(f"{p:<22}{'$' + format(r, ','):>7}" + "".join(f"{v[w]:>10,.0f}" for w in BX.WINS) + f"{cash:>10,.0f}")
    best = max(CELLS, key=lambda c: worst[c][0]["VALIDATE"])
    v, cash = worst[best]
    ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
    _prod["p"] = best[0]
    real, med, pos = BX.coin(*best)
    print(f"\nChoice by 2021-23 (worse-of): {best[0]} ${best[1]:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 "
          f"${v['HOLDOUT']:,.0f}, cash ${cash:,.0f} -> {'PASS' if ok else 'FAIL'}")
    print(f"  coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} ({pos:.0%} > 0)")
    print(f"  information, without the $100/mo API charge: +${1200 * 1.0:,.0f}/yr on every row")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
