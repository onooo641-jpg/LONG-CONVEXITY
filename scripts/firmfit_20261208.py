# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""FIRMFIT: which strategy fits which firm, with loosened firm criteria (docs/PREREG_FIRMFIT_20261208.md).

    uv run python -m scripts.firmfit_20261208 | tee docs/jx_runs/firmfit_20261208.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np

import scripts.lucid_levers_879_20261208 as P879
import scripts.compare_892_20261208 as C892
import scripts.dt_activity_847_20261202 as DT
import scripts.lucid_live_843_20261201 as L
import scripts.portfolio_20261120 as PF
from scripts.iq_friend_874_20261207 import IQ, IQ_EXTRA_COMM
from scripts.radar_price import flip, scaled

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
L.live_phase = P879._orig_live
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CT, API = P877.CROSSTRADE, C892.API_YR
DT_DLL = 1250.0
ALLOWED = {"Lucid": ("Z", "W", "Session"), "DayTraders $105": ("Z", "W", "Session"),
           "DayTraders $99": ("Z", "W", "Session"), "Topstep": ("Session",), "IQ": ("Session",)}
_B: dict = {}


def dt_cost(t):
    return t.assign(net_pnl=t["gross_pnl"] - 1.02 * t["contracts"])


def accounts(strat, risk, late):
    """Five account books: Z/W = the same book five times; Session = one stream per account."""
    if strat == "Session":
        return [scaled(t, risk / 1300) for t in _B[("Session", late)]]
    return [_B[(strat, risk, late)]] * 5


def price(firm, accts, w):
    if firm == "Lucid":
        st = [t for t in (M.capped(M.window(C850.recost(t, "A"), w), 1200) for t in accts) if len(t)]
        try:
            rows, _, _ = L.plan(st, False, True, True)
        except ValueError:
            return 0.0, 0.0
        _, yr, cash = M.pstats(L.series(rows, w), w)
        return P877.fx(yr) - CT, cash
    if firm.startswith("DayTraders"):
        rules, dll, cost, fee = DT.eod(105.0 if "105" in firm else 99.0, True), DT_DLL, dt_cost, CT
    elif firm == "Topstep":
        rules, dll, cost, fee = C892.TS_RULES, None, (lambda t: t), API
    else:
        rules, dll = IQ["IQ soft DLL"]
        cost, fee = (lambda t: t.assign(net_pnl=t.net_pnl - IQ_EXTRA_COMM * t.contracts)), CT
    PF.DAYS = C892.DEFAULT_DAYS
    s = None
    for t in accts:
        if len(M.window(t, w)) < 2:
            continue
        try:
            x = M.series(cost(t), rules, dll, w)
        except (AttributeError, ValueError):
            continue
        s = x if s is None else s.add(x, fill_value=0.0)
    if s is None:
        return 0.0, 0.0
    _, yr, cash = M.pstats(s.ffill().fillna(0.0), w)
    return P877.fx(yr) - fee, cash


def job(args):
    firm, strat, risk, late, w = args
    return args, price(firm, accounts(strat, risk, late), w)


def coin(firm, strat, risk):
    """Information: 1 account, VALIDATE, 200 coin flips (seed 1), on-time book, firm rules via M.series."""
    t = accounts(strat, risk, False)[0]
    x = M.window(t, "VALIDATE")
    if firm.startswith("DayTraders"):
        x, rules, dll = dt_cost(x), DT.eod(105.0 if "105" in firm else 99.0, True), DT_DLL
    elif firm == "Lucid":
        x, (rules, dll) = C850.recost(x, "A"), M.PRODUCTS["Lucid"]
    elif firm == "Topstep":
        rules, dll = C892.TS_RULES, None
    else:
        x, (rules, dll) = x.assign(net_pnl=x.net_pnl - IQ_EXTRA_COMM * x.contracts), IQ["IQ soft DLL"]
    rng = np.random.default_rng(1)
    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
    real = float(M.series(x, rules, dll, "VALIDATE").iloc[-1]) / 3
    fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), rules, dll, "VALIDATE").iloc[-1]) / 3
          for _ in range(200)]
    return real, float(np.median(fl)), float(np.mean(np.array(fl) > 0))


def build(args):
    kind, a, b = args
    bars = C875._bars()
    if kind == "own":
        return args, C892.own_books(("after", a))
    return args, C875._book(bars, {} if a == "Z" else dict(P877.STRATS["W"]), float(b[0]), b[1])


def main() -> int:
    specs = [("friend", s, (r, lt)) for s in ("Z", "W") for r in (900, 1300) for lt in (False, True)]
    specs += [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (kind, a, b), v in pool.map(build, specs, chunksize=1):
            if kind == "own":
                _B[("Session", a)] = list(v.values())
            else:
                _B[(a, b[0], b[1])] = v
    cells = [(f, s, r) for f, ss in ALLOWED.items() for s in ss for r in (900, 1300)]
    jobs = [(f, s, r, lt, w) for f, s, r in cells for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print("FIRMFIT: strategy x firm, 5 accounts, corrected engine (certain-only), worse of on-time and 1 min late;\n"
          "net $/yr after fees, FX, CrossTrade ($588/yr per user) or Topstep API; max cash over 2021-26\n")
    print(f"{'firm':<17}{'strategy':<15}{'2016-20':>10}{'2021-23':>10}{'2024-26':>10}{'max cash':>10}")
    worst = {}
    for f, s, r in cells:
        v = {w: min(R[(f, s, r, False, w)][0], R[(f, s, r, True, w)][0]) for w in WINS}
        cash = max(R[(f, s, r, lt, w)][1] for lt in (False, True) for w in ("VALIDATE", "HOLDOUT"))
        worst[(f, s, r)] = (v, cash)
        print(f"{f:<17}{s + ' $' + format(r, ','):<15}" + "".join(f"{v[w]:>10,.0f}" for w in WINS) + f"{cash:>10,.0f}")
    print("\nChoice per firm by 2021-23 (worse-of); 2024-26 read once. PASS: 2024-26 >= $3,000, 2021-23 >= $0, cash <= $15,000")
    chosen = {}
    for f in ALLOWED:
        best = max((c for c in cells if c[0] == f), key=lambda c: worst[c][0]["VALIDATE"])
        v, cash = worst[best]
        ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and cash <= 15000
        chosen[f] = (best[1], ok)
        real, med, pos = coin(f, best[1], best[2])
        print(f"  {f:<17} -> {best[1]} ${best[2]:,}: 2021-23 ${v['VALIDATE']:,.0f}, 2024-26 ${v['HOLDOUT']:,.0f}, cash ${cash:,.0f}"
              f" -> {'PASS' if ok else 'fail'} | coin flip (1 acct, 2021-23): real ${real:,.0f}/yr, flips median ${med:,.0f} "
              f"({pos:.0%} > 0)", flush=True)
    lucid_s = chosen["Lucid"][0]
    sup = any(ok and s != lucid_s for f, (s, ok) in chosen.items() if f != "Lucid")
    print(f"\nTHEORY 'different strategies fit different firms': {'SUPPORTED' if sup else 'NOT SUPPORTED'}"
          f" (Lucid's choice: {lucid_s})")
    print("FIRMS PASSING: " + (", ".join(f"{f} ({s})" for f, (s, ok) in chosen.items() if ok) or "none"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
