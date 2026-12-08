# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""#892 his original vs W vs Jx's own streams, like for like (docs/PREREG_892_COMPARE_20261208.md).

    uv run python -m scripts.compare_892_20261208 | tee docs/jx_runs/compare_892_20261208.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import pandas as pd

import scripts.lucid_levers_879_20261208 as P879
import scripts.audit_w_20261207 as A
import scripts.lucid_live_843_20261201 as L
import scripts.portfolio_20261120 as PF
from backtest.engine import BacktestConfig, simulate
from ict import data as D
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import scaled
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

P877, C850, C875, M, SP, T = P879.P877, P879.C850, P879.C875, P879.M, P879.SP, P879.T
L.live_phase = P879._orig_live
M.WIN["EARLY"] = ("2010-06-07", "2016-01-01")
M.WIN["FULL"] = ("2016-01-01", "2026-10-29")
WINS = ("EARLY", "SEARCH", "VALIDATE", "HOLDOUT", "FULL", "JUDGED")
TS_RULES = M.R(A.FIRMS_COST["Topstep"][0], api_monthly=0.0)
API_YR = 14.50 * 12
DEFAULT_DAYS = PF.DAYS
_B: dict = {}


def fills(mode):
    """Addendum A: 'after' = the corrected certain-only fill bar; 'before' = the old engine default ('allow')."""
    return C875.FILLS if mode == "after" else {**C875.FILLS, "fill_bar_target": "allow"}


def friend_book(args):
    """C875._book at $1,300 without the 2016 cut (all years 2010-06..2026-10)."""
    kw, mode, late = args
    bars = D.load("1m")
    o = A.snap_orders(generate_orders(bars, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True)))
    if late and len(o):   # addendum B: every order becomes valid 1 minute later (C875 'late')
        o = o.copy()
        o["valid_from"] = o["valid_from"] + pd.Timedelta(minutes=1)
    t = simulate(o, bars, BacktestConfig(risk_per_trade_usd=1300, **fills(mode)))
    return t[t["filled"]].sort_values("exit_ts").reset_index(drop=True)


def own_books(args):
    """The #829 five streams, all years, through entries, then scaled to $1,300 (S50 path)."""
    mode, late = args
    out = {}
    for mk, s, n in [("NQ", "ASIA", 30), ("NQ", "LONDON", 30), ("NQ", "NY", 15), ("ES", "NY", 15), ("ES", "LONDON", 30)]:
        b = SP.bars(mk)
        lo, hi = SP.MARKETS[mk]
        o = T.generate_orders(b, T.SessionORBConfig(session=s, range_minutes=n, target_r=1.25, min_range=lo, max_range=hi))
        if late and len(o):
            o = o.copy()
            o["valid_from"] = o["valid_from"] + pd.Timedelta(minutes=1)
        t = simulate(o, b, dc.replace(SP.cfg_for(mk), entry_fill_mode="through",
                                      fill_bar_target=fills(mode)["fill_bar_target"]))
        out[f"{mk}:{s}:{n}"] = scaled(t[t["filled"]].sort_values("exit_ts").reset_index(drop=True), 1300 / 900)
    return no_cross_hedge(out)[0]


def lucid(args):
    name, w = args
    st = [M.capped(M.window(C850.recost(t, "A"), w), 1200) for t in _B[name]]
    st = [t for t in st if len(t)]
    if not st:
        return args, (0.0, 0.0)
    try:
        rows, _, _ = L.plan(st, False, True, True)
    except ValueError:
        return args, (0.0, 0.0)
    _, yr, cash = M.pstats(L.series(rows, w), w)
    return args, (P877.fx(yr) - P877.CROSSTRADE, cash)


def topstep(args):
    name, w = args
    lo, hi = M.WIN[w]
    PF.DAYS = pd.date_range(lo, hi, freq="D", tz="UTC") if w == "EARLY" else DEFAULT_DAYS
    s = None
    for t in _B[name]:
        tw = M.window(t, w)
        if len(tw) < 2:
            continue
        try:
            x = M.series(t, TS_RULES, None, w)
        except AttributeError:
            continue
        s = x if s is None else s.add(x, fill_value=0.0)
    if s is None:
        return args, (0.0, 0.0)
    _, yr, cash = M.pstats(s.ffill().fillna(0.0), w)
    return args, (P877.fx(yr) - API_YR, cash)


def raw(name, w):
    t = pd.concat([M.window(x, w) for x in _B[name]], ignore_index=True)
    lo, hi = M.WIN[w]
    yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
    k = 1 if name.startswith("Jx own") else 5   # the friend's book is counted once, not 5 times
    n = len(t) // k
    return n / yrs, (t["net_pnl"] > 0).mean() if len(t) else 0.0, t["net_pnl"].sum() / k / yrs


def main() -> int:
    modes = (("before", "before", False), ("after", "after", False), ("after late", "after", True))
    specs = [(n, kw, lab, m, lt) for lab, m, lt in modes for n, kw in (("His original", {}), ("W", dict(P877.STRATS["W"])))]
    with mp.get_context("fork").Pool(2) as pool:
        books = pool.map(friend_book, [(kw, m, lt) for _, kw, _, m, lt in specs], chunksize=1)
        owns = pool.map(own_books, [(m, lt) for _, m, lt in modes], chunksize=1)
    for (n, _, lab, _, _), t in zip(specs, books, strict=True):
        _B[f"{n} {lab}"] = [t] * 5
    for (lab, _, _), own in zip(modes, owns, strict=True):
        _B[f"Jx own {lab}"] = list(own.values())
    order = [f"{n} {lab}" for n in ("His original", "W", "Jx own") for lab, _, _ in modes]
    _B.update({k: _B.pop(k) for k in order})
    names = list(_B)
    jobs = [(n, w) for n in names for w in WINS]
    with mp.get_context("fork").Pool(3) as pool:
        LU = dict(pool.map(lucid, jobs, chunksize=1))
        TS = dict(pool.map(topstep, jobs, chunksize=1))
    print("#892 like-for-like comparison, all at $1,300 risk, strict fills; before / after = fill-bar target allowed / "
          "certain-only (the FILLBAR correction); after late = after, every entry 1 minute late\n")
    head = f"{'':<24}" + "".join(f"{w:>11}" for w in WINS)
    print("5 LucidFlex 50K, net $/yr after FX and CrossTrade")
    print(head)
    for n in names:
        print(f"{n:<24}" + "".join(f"{LU[(n, w)][0]:>11,.0f}" for w in WINS)
              + f"   max cash ${max(LU[(n, w)][1] for w in WINS):,.0f}")
    print("\n5 Topstep 50K Consistency, net $/yr after FX and API")
    print(head)
    for n in names:
        print(f"{n:<24}" + "".join(f"{TS[(n, w)][0]:>11,.0f}" for w in WINS)
              + f"   max cash ${max(TS[(n, w)][1] for w in WINS):,.0f}")
    print("\nOwn money, no firm (one set of trades: the friend's book once, Jx's 5 streams together): "
          "trades/yr, win rate, net $/yr")
    print(head)
    for n in names:
        cells = [raw(n, w) for w in WINS]
        print(f"{n:<24}" + "".join(f"{c[2]:>11,.0f}" for c in cells))
        print(f"{'':<24}" + "".join(f"{f'{c[0]:.0f}/{c[1]:.0%}':>11}" for c in cells))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
