# ruff: noqa: I001  (firm scripts import P879 first: it sets the #877/AUDITW model flags)
"""Futures time and fees to the first payout, one account, Z $1,300 (context for Jx, 2026-12-18; same layout as
scripts/cfdfirstpay_20261218.py).

Each firm's own PROPSEARCH10 pricer is started on every 2nd trading day of 2024-01..2026-04 (window start .. 2026-10-29).
Its cash series (fees out, payouts in, USD before FX and platform subscriptions) gives: calendar days from the first
purchase to the first payout, fees paid by then (first purchase included), and the first payout. Unpaid by 2026-10-29
counts as not paid.

    uv run python -u -m scripts.futfirstpay_20261218 | tee docs/jx_runs/futfirstpay_20261218.txt
"""
from __future__ import annotations

import contextlib
import io
import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

with contextlib.redirect_stdout(io.StringIO()):
    import scripts.firmfit_20261208 as FF
    import scripts.ps9_elevate_20261209 as EL
    import scripts.ttp_reopen_20261209 as TT
sys.argv = sys.argv[:1]

M = FF.M
HI = "2026-10-29"
RISK = 1300
_orig_series = M.series
_orig_pstats = M.pstats
_CAP: list = []


def _series_raw(t, rules, dll, w):          # M.series without re-basing to 0 (keeps the first purchase fee)
    s = M.daily_from_recycle(M.capped(M.window(t, w), dll), rules)[0]
    lo, hi = M.WIN[w]
    return s[(s.index >= pd.Timestamp(lo, tz="UTC")) & (s.index < pd.Timestamp(hi, tz="UTC"))]


def _pstats_cap(s, w):
    if not _CAP:
        _CAP.append(s.copy())
    return _orig_pstats(s, w)


M.series = _series_raw
M.pstats = _pstats_cap

FIRMS = {
    "Lucid Flex 50K": lambda a, w: FF.price("Lucid", a[:1], w),
    "TTP Prime 50K": lambda a, w: TT.price("Z", RISK, False, w, 1),
    "Elevate X Standard 50K": lambda a, w: EL.price(a, w, 1, EL.STD),
    "Topstep 50K (baseline)": lambda a, w: FF.price("Topstep", a[:1], w),
}


def one(args):
    firm, start = args
    key = f"S{start}"
    M.WIN[key] = (start, HI)
    _CAP.clear()
    try:
        FIRMS[firm](FF.accounts("Z", RISK, False), key)
    except Exception as exc:  # noqa: BLE001
        return firm, start, None, f"{exc.__class__.__name__}: {exc}"[:100]
    if not _CAP:
        return firm, start, None, "no series"
    s = _CAP[0].sort_index()
    d = s.diff()
    d.iloc[0] = s.iloc[0]
    d = d[d != 0]
    pay = d[d > 0]
    if pay.empty:
        return firm, start, None, None
    t1 = pay.index[0]
    fees = -float(d[(d < 0) & (d.index <= t1)].sum())
    days = (t1 - d.index[0]).days if len(d) else np.nan
    return firm, start, (days, fees, float(pay.iloc[0])), None


def setup() -> None:
    (_, a, b), v = FF.build(("friend", "Z", (RISK, False)))
    FF._B[(a, b[0], b[1])] = v


def main() -> int:
    setup()
    z = FF.accounts("Z", RISK, False)[0]
    ent = pd.to_datetime(z.entry_ts).dt.tz_convert(None)
    days = sorted({d.strftime("%Y-%m-%d") for d in ent if pd.Timestamp("2024-01-01") <= d < pd.Timestamp("2026-05-01")})
    starts = days[::2]
    print("Futures first payout, one account, Z $1,300 (worse-of-late not applied: on-time fills), starts every 2nd")
    print(f"trading day 2024-01..2026-04 ({len(starts)} starts), USD before FX and platform fees.\n")
    print(f"{'firm':26s} {'days50':>6s} {'days90':>6s} {'fees50':>8s} {'fees90':>8s} {'1st pay':>8s} {'unpaid':>7s}  errors")
    jobs = [(f, s) for f in FIRMS for s in starts]
    with mp.get_context("fork").Pool(6) as p:
        res = p.map(one, jobs, chunksize=4)
    for f in FIRMS:
        r = [x for x in res if x[0] == f]
        ok = [x[2] for x in r if x[2] is not None]
        err = [x[3] for x in r if x[3]]
        unpaid = sum(1 for x in r if x[2] is None and not x[3])
        if not ok:
            print(f"{f:26s} no payouts; errors {len(err)} {err[:1]}")
            continue
        a = np.array(ok)
        print(f"{f:26s} {np.median(a[:, 0]):>6.0f} {np.percentile(a[:, 0], 90):>6.0f} {np.median(a[:, 1]):>8,.0f}"
              f" {np.percentile(a[:, 1], 90):>8,.0f} {np.median(a[:, 2]):>8,.0f} {unpaid / len(r):>7.0%}  {len(err)}"
              + (f" {err[0]}" if err else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
