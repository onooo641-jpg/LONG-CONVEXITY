"""Batch NF32 #668-#669: #627's monthly momentum rule on HL spot tokens and HL perps (docs/PREREG_BATCH_NF32_20261128.md).

    uv run python -m scripts.batch_nf32_20261128 | tee docs/jx_runs/batch_nf32_20261128.txt
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

PUB = Path(__file__).resolve().parent.parent / "data" / "public"
SPLIT, END = pd.Timestamp("2025-07-01"), pd.Timestamp("2026-11-01")


def frames(df, key, lo):
    df = df.copy()
    df["day"] = pd.to_datetime(df["t"], unit="ms").dt.normalize()
    df = df[(df["c"] > 0)].drop_duplicates([key, "day"])
    df["usd"] = df["v"] * df["c"]
    df["traded"] = (df["h"] > df["l"]) & (df["v"] > 0)
    c = df.pivot(index="day", columns=key, values="c").sort_index()
    full = pd.date_range(max(c.index.min(), lo), END + pd.Timedelta(days=40), freq="D")
    return (c.reindex(full), df.pivot(index="day", columns=key, values="usd").reindex(full).fillna(0.0),
            df.pivot(index="day", columns=key, values="traded").reindex(full).fillna(False).astype(bool))


def run(c, usd, tr, hedge, minvol, cost, pick=None, rng=None, cost_mult=1.0):
    rows = []
    ff = c.ffill()
    for m in pd.date_range(c.index.min() + pd.offsets.MonthBegin(2), END, freq="MS"):
        d0, d1 = m, m + pd.offsets.MonthBegin(1)
        if d1 not in c.index or not (hedge.get(d0) > 0 and hedge.get(d1) > 0):
            continue
        hist = c.loc[:d0].notna().sum() >= 60
        med = usd.loc[d0 - pd.Timedelta(days=29):d0].median()
        r28 = ff.loc[d0] / ff.loc[d0 - pd.Timedelta(days=28)] - 1
        ok = hist & (med >= minvol) & tr.loc[d0] & tr.loc[d1] & r28.notna()
        e = r28[ok]
        if len(e) < 10:
            continue
        sel = rng.choice(e.index.to_numpy(), size=10, replace=False) if rng is not None else e.nlargest(10).index
        hr = hedge[d1] / hedge[d0] - 1
        rets = c.loc[d1, sel] / c.loc[d0, sel] - 1 - hr - cost_mult * cost
        rows.append({"start": d0, "ret": float(rets.mean())})
    return pd.DataFrame(rows)


def summ(e, lo, hi):
    g = e[(e["start"] >= lo) & (e["start"] < hi)] if len(e) else e
    if len(g) < 2:
        return dict(n=len(g))
    r = g["ret"]
    return dict(n=len(g), m=r.mean(), t=r.mean() / (r.std(ddof=1) / np.sqrt(len(r))), win=(r > 0).mean(),
                ex3=r.sort_values().iloc[:-3].sum() if len(r) > 3 else np.nan)


def report(num, label, c, usd, tr, hedge, minvol, cost):
    e, e15 = run(c, usd, tr, hedge, minvol, cost), run(c, usd, tr, hedge, minvol, cost, cost_mult=1.5)
    a, b, b15 = summ(e, pd.Timestamp("2000-01-01"), SPLIT), summ(e, SPLIT, END), summ(e15, SPLIT, END)
    rng = np.random.default_rng(1)
    plac = []
    for _ in range(200):
        p = run(c, usd, tr, hedge, minvol, cost, rng=rng)
        plac.append(p[(p["start"] >= SPLIT) & (p["start"] < END)]["ret"].mean())
    plac = np.array(plac)
    f = lambda s: f"n {s['n']}, mean {s['m']:+.2%} (t {s['t']:.2f}, win {s['win']:.0%}), sum without 3 best {s['ex3']:+.2%}" if s.get("m") is not None else f"n {s['n']}"  # noqa: E731
    print(f"{num} {label}")
    print(f"   Stage 1: {f(a)}")
    print(f"   Stage 2: {f(b)}")
    print(f"   costs x1.5 Stage 2 mean {b15.get('m', np.nan):+.2%}")
    if b.get("m") is not None:
        print(f"   placebo (200 random 10-token portfolios) Stage 2: mean {np.nanmean(plac):+.2%}, 90th pct {np.nanpercentile(plac, 90):+.2%}; "
              f"momentum at the {(plac < b['m']).mean():.0%} percentile")
    if a.get("n", 0) >= 6 and a.get("m", 1) is not None and not (a["m"] > 0):
        v = "KILL (Stage 1)"
    else:
        ok = b.get("n", 0) >= 10 and b["m"] >= 0.03 and b["t"] >= 2 and b["ex3"] > 0 and b15.get("m", -1) > 0
        v = "PASS" if ok else "FAIL"
    print(f"   VERDICT {v}\n")


def main():
    s = pd.read_parquet(PUB / "fivehigh_hl_spot_1d.parquet")
    s = s[s["label"].str.endswith("/USDC")].rename(columns={"label": "tok"})
    h = pd.read_parquet(PUB / "uncharted_385_candles.parquet")
    hd = h.assign(day=pd.to_datetime(h["t"], unit="ms").dt.normalize()).drop_duplicates(["coin", "day"]).pivot(index="day", columns="coin", values="c")
    c, usd, tr = frames(s, "tok", pd.Timestamp("2024-11-01"))
    print(f"HL spot USDC tokens {c.shape[1]}; HL perps {h['coin'].nunique()}\n")
    report("#668", "HL spot tokens: 28-day momentum top 10, monthly, HYPE-hedged", c, usd, tr, hd["HYPE"].reindex(c.index), 20_000, 2 * (0.0007 + 0.005) + 0.0009)
    hp = h[h["coin"] != "BTC"]
    c2, usd2, tr2 = frames(hp, "coin", pd.Timestamp("2023-04-01"))
    report("#669", "HL perps: 28-day momentum top 10, monthly, BTC-hedged", c2, usd2, tr2, hd["BTC"].reindex(c2.index), 1_000_000, 2 * 0.00045 + 0.0009)


if __name__ == "__main__":
    main()
