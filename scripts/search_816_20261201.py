"""#816 configuration search on new-listing hourly bids (docs/PREREG_816_LISTING_SEARCH_20261201.md).

    uv run python -m scripts.search_816_20261201 | tee docs/jx_runs/search_816_20261201.txt
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

PUB = __import__("pathlib").Path(__file__).resolve().parent.parent / "data" / "public"
DS, XS, WS = (0.04, 0.06, 0.08, 0.10, 0.12, 0.15), (0, 1, 2), (24, 72, 168)
CAP, SHARE, MINVOL, COST = 1500.0, 0.01, 20_000.0, 0.0007
SPLITS = {"search": ("2023-06-01", "2025-01-01"), "validate": ("2025-01-01", "2026-01-01"), "holdout": ("2026-01-01", "2026-11-01")}


def load():
    d = pd.read_parquet(PUB / "batchr3_binance_new_1h.parquet")
    d["ts"] = pd.to_datetime(d["t"], unit="ms", utc=True)
    d = d.drop_duplicates(["coin", "ts"]).sort_values(["coin", "ts"]).reset_index(drop=True)
    coins = []
    for coin, g in d.groupby("coin", sort=False):
        coins.append((coin, g["ts"].to_numpy(), g[["o", "h", "l", "c", "v_usd"]].to_numpy(float)))
    return coins


def fills(coins, D, X, W, through=0.002, cost=COST):
    """Executable rule: bid = previous close x (1-D) for each hour in the first W hours; fill if low <= bid x (1-through);
    price min(bid, open); exit at the close X hours later; one position per coin at a time."""
    out = []
    for coin, ts, a in coins:
        o, h, l, c, v = a.T
        t0 = ts[0]
        end = t0 + np.timedelta64(W, "h")
        n = len(ts)
        busy = -1
        for i in range(1, n):
            if ts[i] >= end:
                break
            if i <= busy or not (h[i] > l[i] and v[i] >= MINVOL) or not (c[i - 1] > 0):
                continue
            bid = c[i - 1] * (1 - D)
            if not l[i] <= bid * (1 - through):
                continue
            j = i + X
            if j >= n or not c[j] > 0:
                continue
            px = min(bid, o[i]) if o[i] > 0 else bid
            out.append((coin, t0, ts[i], ts[j], c[j] / px - 1 - cost, min(CAP, SHARE * v[i])))
            busy = j
    f = pd.DataFrame(out, columns=["coin", "listed", "ts", "exit", "ret", "size"])
    f["listed"] = pd.to_datetime(f["listed"], utc=True)
    f["pnl"] = f["ret"] * f["size"]
    return f


def tstat(r):
    return r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan


def split(f, name):
    lo, hi = SPLITS[name]
    return f[(f["listed"] >= pd.Timestamp(lo, tz="UTC")) & (f["listed"] < pd.Timestamp(hi, tz="UTC"))]


def peak_capital(f):
    """Largest total size open in the same hour (positions run from the fill hour to the exit hour)."""
    if f.empty:
        return 0.0
    ev = pd.concat([pd.DataFrame({"t": f["ts"], "x": f["size"]}), pd.DataFrame({"t": f["exit"] + pd.Timedelta(hours=1), "x": -f["size"]})])
    return float(ev.groupby("t")["x"].sum().sort_index().cumsum().max())


def line(lab, g):
    if len(g) < 2:
        return f"{lab}: n {len(g)}"
    return f"{lab}: fills {len(g)}, mean {g['ret'].mean():+.3%} (t {tstat(g['ret']):.2f}), win {(g['ret'] > 0).mean():.0%}, P&L ${g['pnl'].sum():,.0f}"


def main():
    coins = load()
    print(f"#816 new-listing hourly bid search: {len(coins)} Binance listings 2023-06..2026-10 (delisted included)")
    grid = {}
    for D, X, W in itertools.product(DS, XS, WS):
        f = fills(coins, D, X, W)
        s = split(f, "search")
        grid[(D, X, W)] = {"f": f, "n": len(s), "m": s["ret"].mean() if len(s) else np.nan, "t": tstat(s["ret"]) if len(s) > 1 else np.nan}
    print("\nSEARCH split (listings 2023-06..2024-12): t by setting (rows D, columns X/W)")
    hdr = "   D     " + " ".join(f"X{X}/W{W:<4}" for X in XS for W in WS)
    print(hdr)
    for D in DS:
        print(f"   {D:.0%}  " + " ".join(f"{grid[(D, X, W)]['t']:9.2f}" for X in XS for W in WS))
    ok = {k: v for k, v in grid.items() if v["n"] >= 200}
    best = max(ok, key=lambda k: ok[k]["t"])
    b = grid[best]
    print(f"\nChosen on SEARCH: D {best[0]:.0%}, X {best[1]}h, W {best[2]}h: fills {b['n']}, mean {b['m']:+.3%}, t {b['t']:.2f} "
          f"(bar t >= 3.0)")
    di, xi, wi = DS.index(best[0]), XS.index(best[1]), WS.index(best[2])
    nb = []
    for dd, dx, dw in ((-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1)):
        a, bb, cc = di + dd, xi + dx, wi + dw
        if 0 <= a < len(DS) and 0 <= bb < len(XS) and 0 <= cc < len(WS):
            nb.append(grid[(DS[a], XS[bb], WS[cc])]["t"])
    plateau = float(np.nanmedian(nb)) if nb else np.nan
    print(f"   plateau: neighbour t {[round(x, 2) for x in nb]}, median {plateau:.2f} (bar >= 2.0)")
    base = grid[(0.08, 0, 72)]["f"]
    print("   base #733 setting (D 8%, X 0, W 72) for reference: " + line("all", base))
    if not (b["t"] >= 3.0 and plateau >= 2.0):
        print("VERDICT #816 FAIL at step 1 (search bar or plateau); no second grid on this data")
        return
    f = b["f"]
    fs = fills(coins, *best, through=0.01, cost=2 * COST)
    v, hd = split(f, "validate"), split(f, "holdout")
    vs, hs = split(fs, "validate"), split(fs, "holdout")
    print("\n" + line("VALIDATE 2025 listings", v) + " | stress " + line("", vs))
    if not (len(v) > 1 and v["ret"].mean() > 0 and tstat(v["ret"]) >= 2 and vs["ret"].mean() > 0):
        print("VERDICT #816 FAIL at step 2 (validation)")
        return
    print(line("HOLDOUT 2026 listings (one look)", hd) + " | stress " + line("", hs))
    if not (len(hd) > 1 and hd["ret"].mean() > 0 and tstat(hd["ret"]) >= 1.5 and hs["ret"].mean() > 0):
        print("VERDICT #816 FAIL at step 3 (holdout)")
        return
    vh = pd.concat([v, hd])
    yrs = (pd.Timestamp("2026-11-01") - pd.Timestamp("2025-01-01")).days / 365.25
    usd = vh["pnl"].sum() / yrs
    pk = peak_capital(vh)
    top10 = vh["pnl"].nlargest(10).sum() / vh["pnl"].sum() if vh["pnl"].sum() > 0 else 1.0
    by = vh.groupby(vh["listed"].dt.year)["ret"].agg(["mean", "size"])
    print(f"   2025-26 together: ${usd:,.0f}/yr; peak capital ${pk:,.0f} -> ROI {usd / pk if pk else 0:.0%}/yr; top-10 fills "
          f"{top10:.0%} of profit; by listing year " + ", ".join(f"{y} {r['mean']:+.2%} ({int(r['size'])})" for y, r in by.iterrows()))
    passed = usd >= 1000 and pk > 0 and usd / pk >= 0.5 and top10 < 0.5
    print(f"VERDICT #816 {'PASS (forward test on HL/Aster listings, radar N17, before money)' if passed else 'FAIL (size/ROI/concentration)'}")


if __name__ == "__main__":
    main()
