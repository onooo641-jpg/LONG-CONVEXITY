# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""OWNFIT: Jx's own strategies chosen per firm on 2021-23, loosened bar (docs/PREREG_OWNFIT_20261208.md).

    uv run python -m scripts.ownfit_20261208 | tee docs/jx_runs/ownfit_20261208.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp
from pathlib import Path

import numpy as np
import pandas as pd

import scripts.lucid_levers_879_20261208 as P879
import scripts.compare_892_20261208 as C892
import scripts.dt_activity_847_20261202 as DT
import scripts.portfolio_20261120 as PF
import scripts.topstep_indep_888_20261208 as T888
from backtest.engine import simulate
from ict import data as D
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import flip, scaled
from strategies import or5_retest, registry
from strategies.gap_overnight import GapConfig, ONBConfig, gap_orders, onb_orders
from strategies.session_orb import SessionORBConfig, generate_orders

P877, C875, M, SP = P879.P877, P879.C875, P879.M, P879.SP
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CACHE = Path(__file__).resolve().parent.parent / "data" / "cache" / "ownfit"
FIRMS = ("Topstep", "DayTraders $105")
DT_DLL = 1250.0
_S: dict = {}     # (name, late) -> book at $900


def build(args):
    """One pool stream, on time or 1 min late, at $900 (as #888's build_market, plus the late variant)."""
    spec, late = args
    f = CACHE / f"{T888.key(spec).replace(' ', '_')}_{int(late)}.parquet"
    if f.exists():
        return args, pd.read_parquet(f)
    fam, mk, a = spec
    b = SP.bars(mk)
    cfg = dc.replace(SP.cfg_for(mk), **C875.FILLS)
    lo, hi = SP.MARKETS[mk]
    if fam == "ICT":
        b5 = D.load("5m") if mk == "NQ" else D.add_time_columns(D.resample_1m_to_5m(b[["ts", "open", "high", "low", "close", "volume"]]))
        o = registry.generate(a[0], b5)
    elif fam == "OR5":
        o = or5_retest.generate_orders(b)
    elif fam == "GAP":
        o = gap_orders(b, GapConfig(*a))
    elif fam == "ONB":
        o = onb_orders(b, ONBConfig(*a))
    else:
        o = generate_orders(b, SessionORBConfig(session="NY", range_minutes=a[0], target_r=1.25, min_range=lo, max_range=hi))
    if late and len(o):
        o = o.copy()
        o["valid_from"] = o["valid_from"] + pd.Timedelta(minutes=1)
    t = M._filled(simulate(o, b, cfg)) if len(o) else pd.DataFrame()
    t = t.sort_values("exit_ts").reset_index(drop=True) if "exit_ts" in t else pd.DataFrame()
    CACHE.mkdir(parents=True, exist_ok=True)
    t.to_parquet(f)
    return args, t


def series(firm, t, risk, w):
    if t.empty or "exit_ts" not in t or len(M.window(t, w)) < 2:
        return None
    t = scaled(t, risk / 900)
    PF.DAYS = C892.DEFAULT_DAYS
    try:
        if firm == "Topstep":
            return M.series(t, C892.TS_RULES, None, w)
        return M.series(t.assign(net_pnl=t["gross_pnl"] - 1.02 * t["contracts"]), DT.eod(105.0, True), DT_DLL, w)
    except (AttributeError, ValueError):
        return None


def fee(firm):
    return C892.API_YR if firm == "Topstep" else P877.CROSSTRADE


def one(args):
    firm, name, risk, w = args
    vals = []
    for late in (False, True):
        s = series(firm, _S[(name, late)], risk, w)
        vals.append(0.0 if s is None else P877.fx(M.pstats(s, w)[1]))
    return args, min(vals)


def setval(args):
    firm, names, risks, w = args
    out = []
    for late in (False, True):
        s = None
        for n, r in zip(names, risks, strict=True):
            x = series(firm, _S[(n, late)], r, w)
            if x is not None:
                s = x if s is None else s.add(x, fill_value=0.0)
        if s is None:
            out.append((0.0, 0.0))
            continue
        _, yr, cash = M.pstats(s.ffill().fillna(0.0), w)
        out.append((P877.fx(yr) - fee(firm), cash))
    return args, (min(o[0] for o in out), max(o[1] for o in out))


def spearman(a, b):
    ra, rb = np.argsort(np.argsort(a)), np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


def family(name):
    if ":" in name:           # session streams, e.g. NQ:ASIA:30: one family per market+session
        return name
    p = name.split()
    return f"{p[0]} {p[1]}"


def main() -> int:
    specs = [s for mk in ("NQ", "ES", "YM", "RTY") for s in T888.specs_for(mk)]
    with mp.get_context("fork").Pool(4) as pool:
        for (spec, late), t in pool.map(build, [(s, lt) for s in specs for lt in (False, True)], chunksize=1):
            _S[(T888.key(spec), late)] = t
        owns = pool.map(C892.own_books, [("after", False), ("after", True)], chunksize=1)
    for late, own in zip((False, True), owns, strict=True):
        for k, t in own.items():
            _S[(k, late)] = scaled(t, 900 / 1300)
    names = sorted({k for k, _ in _S})
    fr = C875._book(C875._bars(), {}, 1300, False)
    ov = {n: T888.overlap(_S[(n, False)], fr) for n in names}
    jobs = [(f, n, r, w) for f in FIRMS for n in names for r in (900, 1300) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(one, jobs, chunksize=4))
    print("OWNFIT: own strategy pool (60 #888 streams + 5 session streams), one account each, corrected engine, worse of on-time and "
          "1 min late, net $/yr after FX (fees per set below)\n")
    for f in FIRMS:
        print(f"== {f}")
        print(f"{'stream':<26}{'2016-20':>9}{'2021-23':>9}{'2024-26':>9}  (at $900) | {'2021-23':>9}{'2024-26':>9} (at $1,300)"
              f" | same/opp with Z")
        for n in sorted(names, key=lambda n: -max(R[(f, n, r, 'VALIDATE')] for r in (900, 1300))):
            print(f"{n:<26}" + "".join(f"{R[(f, n, 900, w)]:>9,.0f}" for w in WINS) + "            | "
                  + "".join(f"{R[(f, n, 1300, w)]:>9,.0f}" for w in ("VALIDATE", "HOLDOUT"))
                  + f"             | {ov[n][0]:.0%}/{ov[n][1]:.0%}")
        v = np.array([R[(f, n, 900, "VALIDATE")] for n in names])
        h = np.array([R[(f, n, 900, "HOLDOUT")] for n in names])
        top = np.argsort(-v)[:10]
        rho = spearman(v, h)
        kill = rho < 0.10 or h[top].mean() <= h.mean()
        print(f"\n  Stage 0: rho 2021-23 -> 2024-26 {rho:+.2f}; top-10 by 2021-23 average ${h[top].mean():,.0f} in 2024-26 vs pool "
              f"${h.mean():,.0f} -> {'KILL' if kill else 'continue'}")
        if kill:
            print()
            continue
        elig = [n for n in names if f != "Topstep" or (ov[n][1] < 0.30 and ov[n][0] < 0.10)]
        best_r = {n: max((900, 1300), key=lambda r: R[(f, n, r, "VALIDATE")]) for n in elig}
        ranked = sorted(elig, key=lambda n: -R[(f, n, best_r[n], "VALIDATE")])
        pick, fams = [], set()
        for n in ranked:
            if family(n) in fams or R[(f, n, best_r[n], "VALIDATE")] <= 0:
                continue
            pick.append(n)
            fams.add(family(n))
            if len(pick) == 5:
                break
        hedged, skipped = no_cross_hedge({n: _S[(n, False)] for n in pick})
        hedged_late, _ = no_cross_hedge({n: _S[(n, True)] for n in pick})
        for n in pick:
            _S[(n, False)], _S[(n, True)] = hedged[n], hedged_late[n]
        print("  chosen on 2021-23 (risk per stream): " + ", ".join(f"{n} ${best_r[n]:,}" for n in pick)
              + f" | anti-hedge skipped {sum(skipped.values())}")
        with mp.get_context("fork").Pool(3) as pool:
            S = dict(pool.map(setval, [(f, tuple(pick), tuple(best_r[n] for n in pick), w) for w in WINS], chunksize=1))
        v = {w: S[(f, tuple(pick), tuple(best_r[n] for n in pick), w)] for w in WINS}
        cash = max(x[1] for x in v.values())
        ok = v["HOLDOUT"][0] >= 3000 and v["VALIDATE"][0] >= 0 and cash <= 15000
        print(f"  5-account set: 2016-20 ${v['SEARCH'][0]:,.0f} | 2021-23 ${v['VALIDATE'][0]:,.0f} | 2024-26 "
              f"${v['HOLDOUT'][0]:,.0f} | max cash ${cash:,.0f} -> {'PASS' if ok else 'fail'}")
        if f == "Topstep":
            print(f"  vs session-only set (FIRMFIT 2021-23 $4,302): {'ADOPT' if ok and v['VALIDATE'][0] > 4302 else 'keep session-only'}")
        rng = np.random.default_rng(1)
        for n in pick:
            x = M.window(scaled(_S[(n, False)], best_r[n] / 900), "VALIDATE")
            if f != "Topstep":
                x = x.assign(net_pnl=x["gross_pnl"] - 1.02 * x["contracts"])
            rules, dll = (C892.TS_RULES, None) if f == "Topstep" else (DT.eod(105.0, True), DT_DLL)
            g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
            try:
                fl = [float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), rules, dll, "VALIDATE").iloc[-1]) / 3
                      for _ in range(200)]
                print(f"    coin flip {n:<24} median ${np.median(fl):,.0f}/yr ({np.mean(np.array(fl) > 0):.0%} > 0)")
            except (AttributeError, ValueError):
                print(f"    coin flip {n:<24} n/a")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
