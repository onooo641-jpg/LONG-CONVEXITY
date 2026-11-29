"""Batch NF48 #778: #529 wick bids on Bursa Malaysia stocks (docs/PREREG_BATCH_NF48_20261129.md).

    uv run python -m scripts.batch_nf48_20261129 | tee docs/jx_runs/batch_nf48_20261129.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_wk_20261128 as WK

FX = 4.4
SIDE_COST = 0.0010 + 0.0015 + 0.0003
MIN_PX, MIN_VALUE_MYR, VALUE_MULT, MIN_BARS = 0.20, 100_000.0, 100.0, 60
LO, SPLIT, HI = pd.Timestamp("2015-01-01"), pd.Timestamp("2022-01-01"), pd.Timestamp("2026-11-27")


def tick(p):
    return np.where(p < 1, 0.005, np.where(p < 10, 0.01, np.where(p < 100, 0.02, 0.10)))


def floor_tick(p):
    tk = tick(p)
    return np.floor(p / tk + 1e-9) * tk


def load():
    d = pd.read_parquet(WK.PUB / "batchnf48_bursa_1d.parquet")
    d["day"] = pd.to_datetime(d["t"], unit="s", utc=True).dt.tz_convert("Asia/Kuala_Lumpur").dt.tz_localize(None).dt.normalize()
    d = d.drop_duplicates(["sym", "day"]).rename(columns={"sym": "coin"})
    d = d[(d["c"] > 0) & (d["l"] > 0) & (d["day"] >= LO) & (d["day"] <= HI)]
    d["value_myr"] = d["v"] * d["c"]
    d["usdvol"] = d["value_myr"] / FX
    n = d.groupby("coin")["day"].transform("size")
    d = d[n >= MIN_BARS].sort_values(["coin", "day"]).reset_index(drop=True)
    ev = pd.read_parquet(WK.PUB / "batchnf48_bursa_events.parquet")
    ev["day"] = pd.to_datetime(ev["t"], unit="s", utc=True).dt.tz_convert("Asia/Kuala_Lumpur").dt.tz_localize(None).dt.normalize()
    return d, set(zip(ev["sym"], ev["day"]))


def fills(cd, kind, through, cmult, events=frozenset()):
    """Registered #389/#522 fills on Bursa with tick rounding, trading-day contiguity, value floor and corporate-action exclusion."""
    out = []
    for coin, g in cd.groupby("coin"):
        g = g.sort_values("day").reset_index(drop=True)
        if len(g) < 32:
            continue
        gap = g["day"].diff().dt.days
        prev = g["c"].shift()
        ev_day = pd.Series([(coin, x) in events for x in g["day"]])
        bad = ev_day | ev_day.shift(fill_value=False)  # event day and the bar after it
        if kind == "389":
            raw, hold = prev * 0.85, 0
            ok = (gap <= 5) & prev.notna() & (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30))
        else:
            x = (4 * g["c"].pct_change().rolling(30).std().shift()).clip(0.05, 0.30)
            raw, hold = prev * (1 - x), 1
            span = (g["day"] - g["day"].shift(31)).dt.days
            ok = (gap <= 5) & (span <= 45) & x.notna() & prev.notna()
        lvl = pd.Series(floor_tick(raw.fillna(0).to_numpy()), index=g.index).where(raw.notna())
        size = np.minimum(WK.CAP_FILL, WK.VOL_SHARE * g["usdvol"])
        deep = (g["value_myr"] >= MIN_VALUE_MYR) & (g["value_myr"] >= VALUE_MULT * size * FX)
        hit = ok & deep & ~bad & (prev >= MIN_PX) & (lvl > 0) & (g["l"] <= lvl * (1 - through))
        for i in np.flatnonzero(hit.fillna(False).to_numpy()):
            j = i + hold
            if j >= len(g) or (hold and (g["day"].iloc[j] - g["day"].iloc[i]).days > 5):
                continue
            r = g.iloc[i]
            px = min(float(lvl.iloc[i]), float(r["o"]))
            out.append({"coin": coin, "day": r["day"], "ret": float(g["c"].iloc[j]) / px - 1 - cmult * 2 * SIDE_COST,
                        "size": float(size.iloc[i]), "gap_open": float(r["o"]) <= float(lvl.iloc[i])})
    return pd.DataFrame(out, columns=["coin", "day", "ret", "size", "gap_open"])


def book(d, through, cmult, events):
    return D1.combined(fills(d, "389", through, cmult, events), fills(d, "522", through, cmult, events))


def stats(f, lo, hi):
    g = f[(f["day"] >= lo) & (f["day"] < hi)]
    if g.empty:
        return {"n": 0}
    g = D1.pot(g.copy())
    r = g["ret"]
    yrs = max((hi - lo).days, 1) / 365.25
    daily = g.groupby("day")["pnl"].sum().sort_values()
    tot = g["pnl"].sum()
    return {"n": len(g), "m": r.mean(), "t": r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 1 else np.nan,
            "usd": tot / yrs, "ex1": daily.iloc[:-1].sum() / yrs, "win": (r > 0).mean(),
            "top10": g["pnl"].nlargest(10).sum() / tot if tot > 0 else np.nan, "gap": g["gap_open"].mean()}


def fm(s):
    if not s.get("n"):
        return "no fills"
    return (f"fills {s['n']}, mean {s['m']:+.2%} (t {s['t']:.2f}, win {s['win']:.0%}), ${s['usd']:,.0f}/yr, without best day "
            f"${s['ex1']:,.0f}/yr, top-10 {s['top10']:.0%} of P&L, filled at a gap-down open {s['gap']:.0%}")


def main():
    d, events = load()
    print(f"NF48 #778: {d['coin'].nunique()} Bursa stocks with >= {MIN_BARS} bars, {d['day'].min().date()}..{d['day'].max().date()}; "
          f"corporate-action dates {len(events)}")
    h = book(d, 0.02, 3.0, events)
    b = book(d, 0.005, 1.0, events)
    s1, s2 = stats(h, LO, SPLIT), stats(h, SPLIT, HI + pd.Timedelta(days=1))
    print(f"   Stage 1 (2015-2021, harsh): {fm(s1)}")
    print(f"   Stage 2 (2022-2026, harsh): {fm(s2)}")
    print(f"   base case 2022-2026 (0.5% through, costs x1): {fm(stats(b, SPLIT, HI + pd.Timedelta(days=1)))}")
    bad = []
    for y in range(2015, 2027):
        s = stats(h, pd.Timestamp(f"{y}-01-01"), pd.Timestamp(f"{y + 1}-01-01"))
        if s.get("n"):
            print(f"   {y} (harsh): fills {s['n']}, mean {s['m']:+.2%}, ${s['usd']:,.0f}/yr")
            if s["n"] >= 20 and s["m"] < -0.01:
                bad.append(y)
    if s1.get("n", 0) >= 30 and s1["m"] <= 0:
        v = "KILL (Stage 1)"
    else:
        ok = (s2.get("n", 0) >= 30 and s2["m"] >= 0.003 and s2["t"] >= 2 and s2["usd"] >= 3000 and s2["ex1"] > 0 and not bad)
        v = "PASS (forward log first: survivorship)" if ok else f"FAIL{' (bad years ' + str(bad) + ')' if bad else ''}"
    print(f"   VERDICT {v}")


if __name__ == "__main__":
    main()
