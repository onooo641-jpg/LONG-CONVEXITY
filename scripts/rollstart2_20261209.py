"""ROLLSTART2: monthly-start cash for each shortlisted firm, one account (docs/PREREG_ROLLSTART2_20261209.md).

    uv run python -m scripts.rollstart2_20261209 ff
    uv run python -m scripts.rollstart2_20261209 nm
"""
from __future__ import annotations

import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

MODE = sys.argv[1] if len(sys.argv) > 1 else "ff"
if MODE == "nm":
    import scripts.nearmiss9_20261209 as NM
    FF, T = NM.FF, None
    CELLS = {"Elevate X Z $1,300": ("Z", 1300, "E1"), "FTMO Pro Session $900": ("Session", 900, "F1")}
else:
    import scripts.firmfit_20261208 as FF
    import scripts.ttp_reopen_20261209 as T
    NM = None
    CELLS = {"Lucid W $1,300": ("W", 1300, "Lucid"), "Lucid Z $1,300": ("Z", 1300, "Lucid"),
             "Topstep Session $1,300": ("Session", 1300, "Topstep"), "DayTraders Z $900": ("Z", 900, "DayTraders $99"),
             "TTP Z $1,300": ("Z", 1300, "TTP"), "TTP Session $1,300": ("Session", 1300, "TTP")}
M, L, C850, C892, PF = FF.M, FF.L, FF.C850, FF.C892, FF.PF
STARTS = pd.date_range("2021-01-01", "2025-10-01", freq="MS")


def curve(firm, t, key):
    """Cumulative cash for one account over window `key` (fees and resets, before CrossTrade/API)."""
    if firm == "Lucid":
        st = [x for x in [M.capped(M.window(C850.recost(t, "A"), key), 1200)] if len(x)]
        rows, _, _ = L.plan(st, False, True, True)
        return L.series(rows, key)
    PF.DAYS = C892.DEFAULT_DAYS
    if firm == "TTP":
        T.MODE["dll"] = True
        return M.series(T.cost(t), T.RULES, None, key)
    if firm.startswith("DayTraders"):
        return M.series(FF.dt_cost(t), FF.DT.eod(99.0, True), FF.DT_DLL, key)
    if firm == "Topstep":
        return M.series(t, C892.TS_RULES, None, key)
    _, rules, dll, _, _, _ = NM.CELLS[firm]
    return M.series(t, rules, dll, key)


def fee_month(firm):
    return C892.API_YR / 12 if firm == "Topstep" else 49.0


def one(args):
    name, start, late = args
    strat, risk, firm = CELLS[name]
    key = f"R{start:%Y%m}"
    M.WIN[key] = (f"{start:%Y-%m-%d}", M.HI)
    books = FF.accounts(strat, risk, late)
    if strat == "Session":                  # best stream in the last full window before the start
        past = "SEARCH" if start < pd.Timestamp("2024-01-01") else "VALIDATE"
        t = max(books, key=lambda b: float(curve(firm, b, past).iloc[-1]) if len(M.window(b, past)) > 1 else -1e18)
    else:
        t = books[0]
    try:
        s = curve(firm, t, key).ffill().fillna(0.0)
    except (AttributeError, ValueError):
        return args, (np.nan,) * 5
    days = np.asarray((s.index - s.index[0]).days, dtype=float)
    s = s - fee_month(firm) * 12 / 365.25 * days
    raw = s + fee_month(firm) * 12 / 365.25 * days
    up = raw.diff() > 0.5
    first = (up.idxmax() - s.index[0]).days / 30.44 if up.any() else np.nan
    hole = -min(0.0, float(s.min()))
    neg = s[s < 0]
    back = (neg.index[-1] - s.index[0]).days / 30.44 if len(neg) else 0.0
    if len(neg) and neg.index[-1] == s.index[-1]:
        back = np.nan
    m_bottom = max((s.idxmin() - s.index[0]).days / 30.44, 1.0)
    return args, (hole, first, back, hole / m_bottom, float(s.iloc[-1]))


def main() -> int:
    need = {(s, r) for s, r, _ in CELLS.values()}
    specs = [("friend", s, (r, lt)) for s, r in need if s != "Session" for lt in (False, True)]
    if any(s == "Session" for s, _ in need):
        specs += [("own", lt, None) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (kind, a, b), v in pool.map(FF.build, specs, chunksize=1):
            if kind == "own":
                FF._B[("Session", a)] = list(v.values())
            else:
                FF._B[(a, b[0], b[1])] = v
    jobs = [(n, s, lt) for n in CELLS for s in STARTS for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(one, jobs, chunksize=1))
    print(f"ROLLSTART2 ({MODE}): one account, fresh start on the 1st of each month 2021-01..2025-10, run to 2026-10;")
    print("fees/resets + CrossTrade $49/mo (Topstep: API $14.50/mo); worse of on-time and 1 min late per start\n")
    for n in CELLS:
        H, F, B, P, N = [], [], [], [], []
        for s in STARTS:
            a, b = R[(n, s, False)], R[(n, s, True)]
            H.append(np.nanmax([a[0], b[0]])); P.append(np.nanmax([a[3], b[3]])); N.append(np.nanmin([a[4], b[4]]))
            F.append(np.nan if np.isnan(a[1]) or np.isnan(b[1]) else max(a[1], b[1]))
            B.append(np.nan if np.isnan(a[2]) or np.isnan(b[2]) else max(a[2], b[2]))
        H, F, B, P, N = map(np.array, (H, F, B, P, N))
        print(f"{n}")
        print(f"  {'':<22}{'median':>9}{'75%':>9}{'90%':>9}{'worst':>9}")
        for lab, x in (("hole $", H), ("1st payout (mo)", F), ("back >= 0 (mo)", B), ("$/mo to bottom", P)):
            y = x[~np.isnan(x)]
            print(f"  {lab:<22}" + ("".join(f"{np.percentile(y, q):>9,.1f}" for q in (50, 75, 90, 100)) if len(y) else "   n/a"))
        print(f"  never paid: {int(np.isnan(F).sum())}/58; still below zero at 2026-10: {int(np.isnan(B).sum())}/58")
        yrs = pd.Series(N, index=STARTS.year).groupby(level=0).mean()
        print("  mean net to 2026-10 by start year: " + ", ".join(f"{y} ${v:,.0f}" for y, v in yrs.items()) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
