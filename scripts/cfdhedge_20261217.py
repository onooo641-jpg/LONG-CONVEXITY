"""CFDHEDGE (docs/PREREG_CFDHEDGE_20261217.md): CFD book that is flat whenever Z has an opposite order resting or open.

    uv run python -m scripts.cfdhedge_20261217
"""
from __future__ import annotations

import collections

import numpy as np
import pandas as pd

import scripts.cfdscale_20261217 as SC
import scripts.cfdverify_replay_20261217 as R
from backtest.engine import BacktestConfig, simulate
from ict import data as D

MIN = np.timedelta64(60, "s")


def z_intervals():
    z = simulate(pd.read_parquet(D.PROCESSED_DIR / "ideas_orders_NQ.parquet"), D.load("1m"), BacktestConfig(risk_per_trade_usd=1300))
    by_day = collections.defaultdict(list)
    for _, r in z.iterrows():
        start = r.valid_from
        end = r.exit_ts if bool(r.filled) else r.expires_at
        if pd.isna(start) or pd.isna(end):
            continue
        s = np.datetime64(start.tz_convert(None), "ns")
        e = np.datetime64(pd.Timestamp(end).tz_convert(None), "ns")
        by_day[pd.Timestamp(s).date()].append((s, e, int(r.direction)))
    return by_day, int(z.filled.sum())


def book_trades(b, f, mode, Z, cache, stats):
    M = cache["M"] if "M" in cache else cache.setdefault("M", SC.prior_range(b))
    out = {}
    for n, (Rr, lev, (rule, S0, k, flat), risk) in R.PROGRAMS.items():
        if rule not in cache:
            cache[rule] = R.day_setups(b, rule)
        st, arrs = cache[rule]
        ts = arrs[3]
        tr = []
        st_ = stats.setdefault(rule, collections.Counter())
        count = n == next(x for x in R.PROGRAMS if R.PROGRAMS[x][2][0] == rule)
        for s in st:
            m = M.get(pd.Timestamp(s["day"]), np.nan)
            if not np.isfinite(m) or m <= 0:
                continue
            S = f * (S0 / 20.0) * m
            d = s["drive"]
            t0 = s["ent"] + MIN
            s2 = s
            if mode != "none":
                ivs = Z.get(pd.Timestamp(s["ent"]).date(), [])
                active = [iv for iv in ivs if iv[0] <= t0 < iv[1]]
                if mode == "B" and active:
                    if count and active[0][2] != d:
                        st_["followed Z"] += 1
                    d = active[0][2]
                elif any(iv[2] != d for iv in active):
                    if count:
                        st_["skipped"] += 1
                    continue
                later = [iv[0] for iv in ivs if t0 < iv[0] <= ts[s["last"]] + MIN and iv[2] != d]
                if later:
                    j = int(np.searchsorted(ts, min(later) - MIN, side="right")) - 1
                    if j <= s["e"]:
                        if count:
                            st_["skipped"] += 1
                        continue
                    if j < s["last"]:
                        s2 = dict(s, last=j)
                        if count:
                            st_["closed early (if not stopped first)"] += 1
            t = R.one_trade(s2, arrs, d, S, k)
            if mode == "A" and count:
                ivs = Z.get(pd.Timestamp(s["ent"]).date(), [])
                if any(iv[2] != d and iv[0] < t["ex"] + MIN and iv[1] > t0 for iv in ivs):
                    st_["OVERLAP LEFT"] += 1
            n_ = min(risk * R.K / (S * 2.0), lev * R.K / (t["px"] * 2.0))
            cost = n_ * 2.0 * SC.COST_FRAC * t["px"]
            net = n_ * 2.0 * t["pts"] - cost
            if SC.NEWS and net > 0 and SC._news_hit(t["ex"]):
                net = 0.0
            tr.append(dict(ent=t["ent"], ex=t["ex"], net=net, mae=n_ * 2.0 * t["mae"], mfe=n_ * 2.0 * t["mfe"], cost=cost))
        out[n] = tr
    return out


def run(b, f, mode, Z):
    stats = {}
    trs = book_trades(b, f, mode, Z, {}, stats)
    R.WINS_NOW = dict(R.WIN)
    res = {n: {w: R.run_program(trs[n], R.PROGRAMS[n][0], lo, hi) for w, (lo, hi) in R.WIN.items()} for n in R.PROGRAMS}
    return {w: R.book_line(res, "$15K book", w) for w in R.WIN}, stats


def main():
    f = float(open(SC.CHOSEN_FILE).read().strip())
    Z, nz = z_intervals()
    b = R.nq_bars("2015-01-01", "2026-10-29")
    print(f"CFDHEDGE: CFD $15K book (CFDSCALE f {f}) kept flat against Z's opposite orders/positions. Z fills 2010-26: {nz}.\n")
    base = dict(R.PROGRAMS)
    for label, setup in (("CFDSCALE rules", None), ("official rules, news calendar, FP 1:20", 20),
                         ("official rules, news calendar, FP 1:5", 5)):
        R.PROGRAMS.clear()
        R.PROGRAMS.update(base)
        SC.NEWS, SC.NEWS_DAYS = False, None
        if setup:
            SC.official(setup)
            SC.NEWS_DAYS = SC.calendar_days()
        print(f"== {label}  ($/yr 2016-20 / 2021-23 / 2024-26, cash 2024-26)")
        res = {}
        for mode in ("none", "A", "B"):
            bk, stats = run(b, f, mode, Z)
            res[mode] = bk
            st = "; ".join(f"{r}: " + ", ".join(f"{k} {v}" for k, v in c.items()) for r, c in stats.items() if c)
            print(f"  {mode:5s} " + " / ".join(f"{bk[w][0]:>9,.0f}" for w in R.WIN) + f"  cash {bk['24-26'][1]:,.0f}"
                  + (f"   [{st}]" if st else ""))
        a, n0 = res["A"], res["none"]
        ok = a["24-26"][0] >= .5 * n0["24-26"][0] and all(a[w][0] >= 0 for w in R.WIN)
        print(f"  reading: A keeps {a['24-26'][0] / n0['24-26'][0]:.0%} of 2024-26 -> "
              f"{'run both (rule A)' if ok else 'do not run both at once'}\n")
    R.PROGRAMS.clear()
    R.PROGRAMS.update(base)
    SC.NEWS, SC.NEWS_DAYS = False, None


if __name__ == "__main__":
    main()
