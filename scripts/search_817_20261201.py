"""#817 configuration search on odd-lot tenders (docs/PREREG_817_TENDER_SEARCH_20261201.md).

    uv run python -m scripts.search_817_20261201 | tee docs/jx_runs/search_817_20261201.txt
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

import scripts.batch_nf58_20261201 as B

ES, PS, CS = (1, 3, 5), (0.0, 0.02, 0.05), (2000.0, 5000.0, None)
SHARES, COMM, FEE = 99, 2.0, 50.0
SPLITS = {"search": ("2015-01-01", "2021-01-01"), "validate": ("2021-01-01", "2024-01-01"), "holdout": ("2024-01-01", "2026-11-01")}


def base_deals():
    """#804's complete, sane deals with each deal's daily closes after the filing (same parsers as #804)."""
    f, sn, px = B.load()
    d = B.deals(f, sn, px)
    ok = d[(d["kind"] != "unparsed") & d["final"].notna() & d["p1"].notna()].copy()
    ok = ok[(ok["final"] / ok["p1"]).between(0.5, 2.0)]
    closes = []
    for r in ok.itertuples():
        p = px[(px["ticker"] == r.ticker) & (px["file_date"] == r.file_date.strftime("%Y-%m-%d"))].sort_values("day")
        closes.append(p[p["day"] > r.file_date][["day", "c"]].reset_index(drop=True))
    ok["closes"] = closes
    return ok.reset_index(drop=True)


def trades(ok, E, P, C):
    rows = []
    for r in ok.itertuples():
        cl = r.closes
        if len(cl) < E:
            continue
        entry, day = float(cl["c"].iloc[E - 1]), cl["day"].iloc[E - 1]
        if r.final_day is None or pd.isna(r.final_day) or day >= r.final_day:
            continue
        if (r.hi - entry) / entry < P:
            continue
        cap = SHARES * entry
        if C is not None and cap > C:
            continue
        rows.append({"file_date": r.file_date, "entry_day": day, "end": r.final_day + pd.Timedelta(days=5), "capital": cap,
                     "pl": SHARES * (r.final - entry) - COMM - FEE})
    return pd.DataFrame(rows, columns=["file_date", "entry_day", "end", "capital", "pl"])


def split(t, name):
    lo, hi = SPLITS[name]
    return t[(t["file_date"] >= lo) & (t["file_date"] < hi)]


def tstat(x):
    return x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 1 else np.nan


def main():
    ok = base_deals()
    print(f"#817 odd-lot tender search: {len(ok)} complete #804 deals 2015..2026")
    grid = {}
    for E, P, C in itertools.product(ES, PS, CS):
        t = trades(ok, E, P, C)
        s = split(t, "search")
        grid[(E, P, C)] = {"t": t, "n": len(s), "m": s["pl"].mean() if len(s) else np.nan, "tt": tstat(s["pl"])}
    print("\nSEARCH (2015-2020): n / mean $ / t by setting")
    for k, v in grid.items():
        print(f"   E{k[0]} P{k[1]:.0%} C{'none' if k[2] is None else int(k[2])}: n {v['n']:3d}, mean ${v['m']:+8.1f}, t {v['tt']:5.2f}")
    cand = {k: v for k, v in grid.items() if v["n"] >= 30}
    if not cand:
        print("VERDICT #817 FAIL at step 1 (no setting with >= 30 search deals)")
        return
    best = max(cand, key=lambda k: cand[k]["tt"])
    b = grid[best]
    ei, pi, ci = ES.index(best[0]), PS.index(best[1]), CS.index(best[2])
    nb = []
    for de, dp, dc in ((-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1)):
        a, bb, cc = ei + de, pi + dp, ci + dc
        if 0 <= a < 3 and 0 <= bb < 3 and 0 <= cc < 3:
            nb.append(grid[(ES[a], PS[bb], CS[cc])]["tt"])
    plat = float(np.nanmedian(nb))
    print(f"\nChosen: E{best[0]} P{best[1]:.0%} C{best[2]}: n {b['n']}, mean ${b['m']:+.1f}, t {b['tt']:.2f} (bar 2.5); "
          f"neighbour t {[round(x, 2) for x in nb]}, median {plat:.2f} (bar 1.5)")
    if not (b["tt"] >= 2.5 and plat >= 1.5):
        print("VERDICT #817 FAIL at step 1 (search bar or plateau)")
        return
    t = b["t"]
    v, h = split(t, "validate"), split(t, "holdout")
    print(f"VALIDATE 2021-23: n {len(v)}, mean ${v['pl'].mean():+.1f}, t {tstat(v['pl']):.2f}, total ${v['pl'].sum():+,.0f}")
    if not (len(v) > 1 and v["pl"].mean() > 0 and tstat(v["pl"]) >= 1.5):
        print("VERDICT #817 FAIL at step 2 (validation)")
        return
    print(f"HOLDOUT 2024-26 (one look): n {len(h)}, mean ${h['pl'].mean():+.1f}, t {tstat(h['pl']):.2f}, total ${h['pl'].sum():+,.0f}")
    if not (len(h) > 0 and h["pl"].mean() > 0):
        print("VERDICT #817 FAIL at step 3 (holdout)")
        return
    vh = pd.concat([v, h])
    yrs = (pd.Timestamp("2026-11-01") - pd.Timestamp("2021-01-01")).days / 365.25
    usd = vh["pl"].sum() / yrs
    pk = B.peak_capital(vh["entry_day"], vh["end"], vh["capital"])
    top = vh["pl"].max() / vh["pl"].sum() if vh["pl"].sum() > 0 else 1.0
    print(f"   2021-26: ${usd:,.0f}/yr; peak capital ${pk:,.0f} -> ROI {usd / pk if pk else 0:.0%}/yr; top deal {top:.0%} of profit")
    passed = usd >= 1000 and pk > 0 and usd / pk >= 0.5 and top < 0.30
    print(f"VERDICT #817 {'PASS (forward log #804b already running; broker check before money)' if passed else 'FAIL (size/ROI/concentration)'}")


if __name__ == "__main__":
    main()
