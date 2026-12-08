"""#883 one LucidFlex 50K account on $500: which strategy/settings (docs/PREREG_883_ONE_ACCOUNT_500_20261208.md).

    uv run python -m scripts.one_account_883_20261208 | tee docs/jx_runs/one_account_883_20261208.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.budget_own_881_20261208 as B881  # noqa: I001  (sets the #877 model flags first)
import scripts.lucid_live_843_20261201 as L
from scripts.radar_price import scaled

P877, C850, C875, M, SP, T = B881.P877, B881.C850, B881.C875, B881.M, B881.SP, B881.T
CT_MO, BUDGET = 49.0, 500.0
WINS = ("SEARCH", "VALIDATE", "HOLDOUT", "JUDGED")
BUNDLES = {"NQ3": ("NQ:ASIA", "NQ:LONDON", "NQ:NY"), "ES2": ("ES:LONDON", "ES:NY"),
           "MIX3": ("NQ:ASIA", "ES:LONDON", "ES:NY")}
_C: dict = {}


def lucid(t):
    return M.capped(C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True)


def start_job(args):
    name, s0 = args
    r = B881.plan_from([_C[name]], s0).sort_values("ts", kind="mergesort")
    ts = pd.DatetimeIndex(r["ts"])
    d = r["delta"].to_numpy()
    months = np.maximum((ts - s0).days.to_numpy() / 30.44, 0.0)
    cash = np.concatenate([[0.0], np.cumsum(d)]) - CT_MO * (np.concatenate([[0.0], months]) + 1)
    pay = r[r["event"] == "payout"]
    n12 = d[ts < s0 + pd.DateOffset(months=12)].sum() - 12 * CT_MO
    return args, dict(worst=float(cash.min()), net12=float(n12),
                      days=(pd.Timestamp(pay["ts"].iloc[0]) - s0).days if len(pay) else np.nan)


def win_job(args):
    name, w = args
    rows, _, _ = L.plan([M.window(_C[name], w)], False, True, True)
    net, yr, cash = M.pstats(L.series(rows, w), w)
    return args, P877.fx(yr) - 12 * CT_MO


def main() -> int:
    P877._BARS = C875._bars()
    own = T.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}, "through")
    for r in (1300, 900):
        _C[f"W ${r}"] = lucid(C875._book(P877._BARS, P877.STRATS["W"], r, False))
        _C[f"friend original ${r}"] = lucid(C875._book(P877._BARS, P877.STRATS["original"], r, False))
    for k, t in own.items():
        _C[f"{k} $1300"] = lucid(scaled(t, 1300 / 900))
    for b, ks in BUNDLES.items():
        # sessions never overlap: one row per day (#877 addendum A `daily`), then the $1,200 DLL cap on the day
        day = P877.daily(C850.recost(pd.concat([scaled(own[k], 1300 / 900) for k in ks]), "A"))
        _C[f"{b} $1300"] = M.capped(day, 1200).sort_values("exit_ts").reset_index(drop=True)
    tz = _C["W $1300"]["entry_ts"].dt.tz
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz=tz))
    with mp.get_context("fork").Pool(3) as pool:
        W = dict(pool.map(win_job, [(n, w) for n in _C for w in WINS], chunksize=1))
        S = dict(pool.map(start_job, [(n, s) for n in _C for s in starts], chunksize=4))
    print("#883 one LucidFlex 50K account, $500 budget, CrossTrade $49/mo counted; certain_only, strict fills\n")
    print(f"{'candidate':<24}{'SEARCH':>9}{'VALID':>9}{'HOLD':>9}{'JUDGED':>9} | $500 covers (all / 2024-25) | 12-mo net median,"
          " <$0 | 1st payout")
    res = {}
    for n in _C:
        d = pd.DataFrame([S[(n, s)] for s in starts])
        r24 = pd.DataFrame([S[(n, s)] for s in starts if s.year >= 2024])
        cov, cov24 = (d.worst >= -BUDGET).mean(), (r24.worst >= -BUDGET).mean()
        res[n] = (cov, d.net12.median())
        print(f"{n:<24}" + "".join(f"{W[(n, w)]:>9,.0f}" for w in WINS)
              + f" | {cov:>5.0%} / {cov24:>4.0%}               | ${d.net12.median():>7,.0f}, {(d.net12 < 0).mean():>4.0%}"
              f" | {d.days.median():>4.0f} d (90% cash ${-d.worst.quantile(0.10):,.0f})")
    elig = [n for n in _C if W[(n, "JUDGED")] > 0 and W[(n, "HOLDOUT")] > 0]
    best = max(res[n][0] for n in elig) if elig else None
    top = [n for n in elig if res[n][0] >= best - 0.05]
    pick = max(top, key=lambda n: res[n][1]) if top else None
    print(f"\nEligible (JUDGED and HOLDOUT > $0): {', '.join(elig) or 'none'}")
    print(f"PICK (highest $500 coverage, tie within 5 pts -> higher 12-mo median): {pick}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
