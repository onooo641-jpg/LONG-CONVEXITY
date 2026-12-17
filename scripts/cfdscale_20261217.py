"""CFDSCALE (docs/PREREG_CFDSCALE_20261217.md): CFD book with stop = f x m x median range of the 20 previous days.

Uses the CFDVERIFY replay engine (scripts/cfdverify_replay_20261217.py): day-by-day trades, trade-by-trade accounts.

    VMODE=nq  uv run python -m scripts.cfdscale_20261217     # choose f on NQ 2016-23, judge NQ 2024-26, 2x cost, coin flip
    VMODE=oos uv run python -m scripts.cfdscale_20261217     # never-used sets with the chosen f
"""
from __future__ import annotations

import os

import numpy as np
import pandas as pd

import scripts.cfdverify_replay_20261217 as R
from ict import data as D

FS = (0.05, 0.075, 0.10, 0.125, 0.15)
COST_FRAC = 0.000075
CHOSEN_FILE = "docs/jx_runs/cfdscale_chosen_f.txt"


def prior_range(b):
    """trading day -> median 09:30-15:55 range of the 20 previous trading days (NaN when fewer than 20)."""
    rth = b[(b.minutes_from_midnight >= 570) & (b.minutes_from_midnight <= 955)]
    g = rth.groupby("trading_date")
    rng = (g.high.max() - g.low.min()).sort_index()
    med = rng.rolling(20, min_periods=20).median().shift(1)
    return {pd.Timestamp(k): v for k, v in med.items()}


NEWS = False   # CFDVERIFY Addendum B: winning trades exiting 09:55-10:05 New York get zero profit


NEWS_DAYS = None  # None = every weekday (upper bound); else a set of New York dates with a 10:00 high-impact release


def calendar_days(y0=2010, y1=2026):
    """Context estimate of 10:00 ET high-impact US releases: ISM Manufacturing (1st business day), ISM Services (3rd business
    day), JOLTS (1st Tuesday), Conference Board confidence (last Tuesday), UMich sentiment (2nd and last Friday)."""
    out = set()
    for y in range(y0, y1 + 1):
        for mo in range(1, 13):
            days = pd.date_range(f"{y}-{mo:02d}-01", periods=pd.Period(f"{y}-{mo:02d}").days_in_month)
            bd = [d for d in days if d.weekday() < 5]
            tue = [d for d in days if d.weekday() == 1]
            fri = [d for d in days if d.weekday() == 4]
            for d in (bd[0], bd[2], tue[0], tue[-1], fri[1], fri[-1]):
                out.add(d.date())
    return out


def _news_hit(ex):
    t = pd.Timestamp(ex).tz_localize("UTC").tz_convert("America/New_York")
    m = t.hour * 60 + t.minute
    return 595 <= m <= 605 and (NEWS_DAYS is None or t.date() in NEWS_DAYS)


def book_trades(b, f, cost_mult=1.0, dirs=None, cache=None):
    """-> {program: sized trades}. dirs: optional {day: +1/-1} coin."""
    cache = {} if cache is None else cache
    if "M" not in cache:
        cache["M"] = prior_range(b)
    M = cache["M"]
    out = {}
    for n, (Rr, lev, (rule, S0, k, flat), risk) in R.PROGRAMS.items():
        if rule not in cache:
            cache[rule] = R.day_setups(b, rule)
        st, arrs = cache[rule]
        tr = []
        for s in st:
            m = M.get(pd.Timestamp(s["day"]), np.nan)
            if not np.isfinite(m) or m <= 0:
                continue
            S = f * (S0 / 20.0) * m
            d = s["drive"] if dirs is None else dirs[s["day"]]
            t = R.one_trade(s, arrs, d, S, k)
            n_ = min(risk * R.K / (S * 2.0), lev * R.K / (t["px"] * 2.0))
            cost = n_ * 2.0 * COST_FRAC * t["px"] * cost_mult
            net = n_ * 2.0 * t["pts"] - cost
            if NEWS and net > 0 and _news_hit(t["ex"]):
                net = 0.0
            tr.append(dict(ent=t["ent"], ex=t["ex"], net=net, mae=n_ * 2.0 * t["mae"], mfe=n_ * 2.0 * t["mfe"], cost=cost))
        out[n] = tr
    return out, cache


def books(b, f, wins, cost_mult=1.0, dirs=None, cache=None):
    trs, cache = book_trades(b, f, cost_mult, dirs, cache)
    R.WINS_NOW = dict(wins)
    res = {n: {w: R.run_program(trs[n], R.PROGRAMS[n][0], lo, hi) for w, (lo, hi) in wins.items()} for n in R.PROGRAMS}
    return res, {bk: {w: R.book_line(res, bk, w) for w in wins} for bk in R.BOOKS}, cache


def nq():
    b = R.nq_bars("2015-01-01", "2026-10-29")
    cache = {}
    sel = {}
    print("CFDSCALE: stop = f x m x median range of the 20 previous days; cost 0.0075% of price. $/yr after split and FX.\n")
    print("Choice on NQ 2016-23 ($15K book):")
    for f in FS:
        _, bk, cache = books(b, f, R.WIN, cache=cache)
        v = bk["$15K book"]
        sel[f] = (v["16-20"][0], v["21-23"][0])
        print(f"  f {f:5.3f}: 2016-20 {v['16-20'][0]:>9,.0f}  2021-23 {v['21-23'][0]:>9,.0f}  mean {np.mean(sel[f]):>9,.0f}")
    ok = [f for f in FS if min(sel[f]) >= 0]
    if not ok:
        print("\nno f with both windows >= 0 -> FAIL")
        return
    f = max(ok, key=lambda x: np.mean(sel[x]))
    with open(CHOSEN_FILE, "w") as fh:
        fh.write(f"{f}\n")
    res, bk, cache = books(b, f, R.WIN, cache=cache)
    _, bk2, _ = books(b, f, R.WIN, cost_mult=2.0, cache=cache)
    print(f"\nchosen f = {f}")
    for n in R.PROGRAMS:
        print(f"  {n:28s} " + " / ".join(f"{res[n][w][0]:>9,.0f}" for w in R.WIN) + f"  cash 24-26 {res[n]['24-26'][1]:,.0f}")
    for k_ in R.BOOKS:
        print(f"  {k_:28s} " + " / ".join(f"{bk[k_][w][0]:>9,.0f}" for w in R.WIN) + f"  cash 24-26 {bk[k_]['24-26'][1]:,.0f}"
              + f"  | 2x cost 24-26 {bk2[k_]['24-26'][0]:,.0f}")
    # coin flip, one coin per day for the whole book
    days = sorted({s["day"] for r in ("OD0950", "OD0945", "OD0935") for s in cache[r][0]})
    rng = np.random.default_rng(1)
    runs = {w: [] for w in R.WIN}
    for _ in range(200):
        coin = dict(zip(days, np.where(rng.random(len(days)) < .5, 1, -1)))
        _, bkc, _ = books(b, f, R.WIN, dirs=coin, cache=cache)
        for w in R.WIN:
            runs[w].append(bkc["$15K book"][w][0])
    print("\ncoin flip ($15K book, 200 runs, seed 1): " + "; ".join(
        f"{w} real {bk['$15K book'][w][0]:,.0f} flip median {np.median(runs[w]):,.0f} >0 {np.mean(np.array(runs[w]) > 0):.0%}"
        f" real pctile {np.mean(np.array(runs[w]) < bk['$15K book'][w][0]):.0%}" for w in R.WIN))
    y = bk["$15K book"]["24-26"][0]
    j1 = y >= 50_000 and bk2["$15K book"]["24-26"][0] > 0
    print(f"\nJudge 1 (NQ 2024-26 >= 50,000 and > 0 at 2x cost): {y:,.0f} / {bk2['$15K book']['24-26'][0]:,.0f} -> "
          f"{'met' if j1 else 'NOT met'}")


def oos():
    f = float(open(CHOSEN_FILE).read().strip())
    sets = {"NQ 2013-15": ("NQ", "2013-01-01", "2016-01-01"), "ES 2010-15": ("ES", "2010-06-07", "2016-01-01"),
            "YM 2010-15": ("YM", "2010-06-07", "2016-01-01"), "RTY 2017-26": ("RTY", "2017-07-10", "2026-10-29")}
    print(f"CFDSCALE never-used data, f = {f} (chosen on NQ 2016-23). $/yr after split and FX; cost 0.0075% of price.\n")
    out = {}
    for name, (mk, lo, hi) in sets.items():
        if mk == "NQ":
            b = R.nq_bars("2012-10-01", hi)
        else:
            b = D.add_time_columns(D.load_raw(f"{mk}_v_0_1m_*.parquet"))
            b = b[(b.ts >= pd.Timestamp(lo, tz="UTC") - pd.Timedelta(days=45)) & (b.ts < pd.Timestamp(hi, tz="UTC"))]
            b = b[["ts", "open", "high", "low", "close", "trading_date", "minutes_from_midnight"]].reset_index(drop=True)
        w = {name: (lo, hi)}
        res, bk, _ = books(b, f, w)
        _, bk2, _ = books(b, f, w, cost_mult=2.0)
        out[name] = bk["$15K book"][name][0]
        print(f"== {name}")
        for n in R.PROGRAMS:
            y, dip, bo, pa, _ = res[n][name]
            print(f"  {n:28s} {y:>9,.0f} $/yr  cash {dip:>6,.0f}  buys {bo}  pays {pa}")
        for k_ in R.BOOKS:
            print(f"  {k_:28s} {bk[k_][name][0]:>9,.0f} $/yr  cash {bk[k_][name][1]:,.0f}  | 2x cost {bk2[k_][name][0]:,.0f}")
    neg_other = sum(out[s] < 0 for s in ("ES 2010-15", "YM 2010-15", "RTY 2017-26"))
    kill = out["NQ 2013-15"] < 0 or neg_other >= 2
    allpos = all(v >= 0 for v in out.values())
    print("\n$15K book: " + ", ".join(f"{k} {v:,.0f}" for k, v in out.items()))
    print(f"Judge 2: {'KILL' if kill else 'no kill'}; all four >= 0: {'yes' if allpos else 'no'}")


def us100_mode(mode, loader):
    f = float(open(CHOSEN_FILE).read().strip())
    b, _ = loader()
    wins = R.WIN if mode == "scale" else {"12-15": ("2012-01-01", "2016-01-01")}
    res, bk, _ = books(b, f, wins)
    print(f"\nCFDSCALE on US100 CFD prices, f = {f}, {'2016-26' if mode == 'scale' else '2012-15'}:")
    for n in R.PROGRAMS:
        print(f"  {n:28s} " + " / ".join(f"{res[n][w][0]:>9,.0f}" for w in wins))
    for k_ in R.BOOKS:
        print(f"  {k_:28s} " + " / ".join(f"{bk[k_][w][0]:>9,.0f}" for w in wins) + f"  cash {bk[k_][list(wins)[-1]][1]:,.0f}")


def years():
    """Context only: $15K book by calendar year (NQ 2013-26, ES/YM 2011-15), each year a fresh start (fees at Jan 1)."""
    f = float(open(CHOSEN_FILE).read().strip())
    print(f"CFDSCALE f = {f}: $15K book by calendar year (context, not a test)\n")
    data = {"NQ": R.nq_bars("2012-10-01", "2026-10-29")}
    for mk in ("ES", "YM"):
        b = D.add_time_columns(D.load_raw(f"{mk}_v_0_1m_*.parquet"))
        data[mk] = b[b.ts < pd.Timestamp("2016-01-01", tz="UTC")][["ts", "open", "high", "low", "close", "trading_date",
                                                                    "minutes_from_midnight"]].reset_index(drop=True)
    for mk, b in data.items():
        y0, y1 = (2013, 2026) if mk == "NQ" else (2011, 2015)
        wins = {str(y): (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else "2026-10-29") for y in range(y0, y1 + 1)}
        _, bk, _ = books(b, f, wins)
        print(f"{mk}: " + "  ".join(f"{w} {bk['$15K book'][w][0]:,.0f}" for w in wins))


def official(fp_lev):
    """CFDVERIFY Addendum B: book re-priced on the official rules read in render cfd60."""
    global NEWS
    g = R.PROGRAMS["Goat Premium 2-Step"]
    gr = dict(g[0], evals=[dict(e, min_days=3) for e in g[0]["evals"]], funded=dict(g[0]["funded"], day_cap=.04))
    R.PROGRAMS["Goat Premium 2-Step"] = (gr, 8, g[2], g[3])
    p = R.PROGRAMS["FundingPips 1-Step Flex"]
    R.PROGRAMS["FundingPips 1-Step Flex"] = (p[0], fp_lev, p[2], p[3])
    NEWS = True


def rules2():
    f = float(open(CHOSEN_FILE).read().strip())
    print(f"CFDVERIFY Addendum B re-price (CFDSCALE f = {f}): Goat lev 8, $4,000 daily profit cap, 3 profitable days per step;"
          " winning exits 09:55-10:05 NY get zero; FundingPips index leverage 20 vs 5.\n")
    sets = {"NQ 2013-15": ("NQ", "2013-01-01", "2016-01-01"), "ES 2010-15": ("ES", "2010-06-07", "2016-01-01"),
            "YM 2010-15": ("YM", "2010-06-07", "2016-01-01"), "RTY 2017-26": ("RTY", "2017-07-10", "2026-10-29")}
    data = {"NQ": R.nq_bars("2012-10-01", "2026-10-29")}
    for mk in ("ES", "YM", "RTY"):
        b = D.add_time_columns(D.load_raw(f"{mk}_v_0_1m_*.parquet"))
        data[mk] = b[["ts", "open", "high", "low", "close", "trading_date", "minutes_from_midnight"]].reset_index(drop=True)
    global NEWS_DAYS
    if os.environ.get("NEWSCAL"):
        NEWS_DAYS = calendar_days()
        print("(context: news days from the rule-based calendar, not every weekday)\n")
    base = {n: v for n, v in R.PROGRAMS.items()}
    for lev in (20, 5):
        R.PROGRAMS.clear(); R.PROGRAMS.update(base)
        official(lev)
        res, bk, cache = books(data["NQ"], f, R.WIN)
        print(f"== FundingPips index leverage 1:{lev}")
        for n in R.PROGRAMS:
            print(f"  {n:28s} " + " / ".join(f"{res[n][w][0]:>9,.0f}" for w in R.WIN) + f"  cash 24-26 {res[n]['24-26'][1]:,.0f}")
        for k_ in R.BOOKS:
            print(f"  {k_:28s} " + " / ".join(f"{bk[k_][w][0]:>9,.0f}" for w in R.WIN) + f"  cash 24-26 {bk[k_]['24-26'][1]:,.0f}")
        line = []
        for name, (mk, lo, hi) in sets.items():
            _, bko, _ = books(data[mk], f, {name: (lo, hi)})
            line.append(f"{name} {bko['$15K book'][name][0]:,.0f} (cash {bko['$15K book'][name][1]:,.0f})")
        print("  never-used, $15K book: " + "; ".join(line) + "\n")
    R.PROGRAMS.clear(); R.PROGRAMS.update(base)
    NEWS = False


if __name__ == "__main__":
    {"nq": nq, "oos": oos, "years": years, "rules2": rules2}[os.environ.get("VMODE", "nq")]()
