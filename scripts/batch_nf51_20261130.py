"""Batch NF51 #784-#786: favourite-longshot bias on Polymarket closed markets (docs/PREREG_BATCH_NF51_20261130.md, addendum 1).

    uv run python -m scripts.batch_nf51_20261130 | tee docs/jx_runs/batch_nf51_20261130.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_wk_20261128 as WK

SPLIT = pd.Timestamp("2025-01-01", tz="UTC")
SLIP = 0.001
IDEAS = {784: ("favourite >= 0.90, 7 days before the end of trading", 7, 0.90),
         785: ("favourite >= 0.90, 1 day before the end of trading", 1, 0.90),
         786: ("deep favourite >= 0.97, 7 days before the end of trading", 7, 0.97)}


CATS = [("crypto", r"bitcoin|\bbtc\b|ethereum|\beth\b|solana|\bsol\b|\bxrp\b|\bdoge|crypto|token|\bcoin"),
        ("politics", r"election|president|trump|biden|harris|senate|congress|governor|prime minister|parliament|\bvote|\bpoll"),
        ("macro", r"\bfed\b|\brate|inflation|\bcpi\b|\bgdp\b|recession|unemployment"),
        ("sports", r"\bvs\.?\b|\bnba\b|\bnfl\b|\bnhl\b|\bmlb\b|\bufc\b|premier league|champions league|\bmatch\b|\bgame\b|win the|grand prix|\bopen\b")]


def category(given, q):
    """Addendum 2: gamma category if present, else keyword classes on the question (first match in the registered order)."""
    if given:
        return str(given)
    import re
    for name, pat in CATS:
        if re.search(pat, str(q or ""), re.I):
            return name
    return "other"


def resolved(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return 1 if v >= 0.999 else (0 if v <= 0.001 else None)


def trades(mk, hist, days, thr, half_spread):
    """One position per market: the side priced >= thr at (last price point - days); held to resolution."""
    h = hist.sort_values(["id", "t"])
    last = h.groupby("id")["t"].max()
    out = []
    by = dict(tuple(h.groupby("id")))
    for m in mk.itertuples(index=False):
        r0 = resolved(m.final0)
        r1 = resolved(m.final1)
        if r0 is None or r1 is None or r0 + r1 != 1 or m.id not in by:
            continue
        g = by[m.id]
        t_entry = last[m.id] - days * 86_400
        pre = g[g["t"] <= t_entry]
        if pre.empty:
            continue
        p0 = float(pre["p"].iloc[-1])
        if p0 >= thr:
            price, win = p0, r0
        elif 1 - p0 >= thr:
            price, win = 1 - p0, r1
        else:
            continue
        cost = min(price + half_spread + SLIP * price, 0.999)
        out.append({"id": m.id, "end": pd.Timestamp(int(last[m.id]), unit="s", tz="UTC"), "category": category(m.category, m.q),
                    "price": price, "win": win, "ret": (win - cost) / cost, "vol": m.vol})
    return pd.DataFrame(out, columns=["id", "end", "category", "price", "win", "ret", "vol"])


def judge(t):
    s1, s2 = t[t["end"] < SPLIT], t[t["end"] >= SPLIT]
    res = {}
    for lab, g in (("Stage 1", s1), ("Stage 2", s2)):
        r = g["ret"]
        n = len(r)
        res[lab] = {"n": n, "m": r.mean() if n else np.nan, "t": r.mean() / (r.std(ddof=1) / np.sqrt(n)) if n > 1 else np.nan,
                    "win": g["win"].mean() if n else np.nan, "px": g["price"].mean() if n else np.nan}
    cats = s2.groupby("category")["ret"].agg(["size", "mean", "sum"])
    big = cats[cats["size"] >= 30]
    cat_ok = bool((big["mean"] > 0).all()) if len(big) else True
    top3 = cats.sort_values("sum", ascending=False).index[:3]
    tail_ok = bool(s2[~s2["category"].isin(top3)]["ret"].sum() > 0) if len(s2) else False
    a, b = res["Stage 1"], res["Stage 2"]
    if a["n"] >= 30 and a["m"] <= 0:
        v = "KILL (Stage 1)"
    else:
        ok = b["n"] >= 100 and b["m"] >= 0.005 and b["t"] >= 2 and cat_ok and tail_ok
        v = "PASS" if ok else "FAIL"
    return res, cats, cat_ok, tail_ok, v


def main():
    mk = pd.read_parquet(WK.PUB / "batchnf51_markets.parquet")
    hist = pd.read_parquet(WK.PUB / "batchnf51_hist.parquet")
    print(f"NF51: Polymarket closed binary markets with volume >= $100K: {len(mk)}; with price history {hist['id'].nunique()}")
    for k, (lab, days, thr) in IDEAS.items():
        base, harsh = trades(mk, hist, days, thr, 0.01), trades(mk, hist, days, thr, 0.02)
        res, cats, cat_ok, tail_ok, v = judge(harsh)
        rb, *_ = judge(base)
        print(f"\n#{k} {lab}")
        for st in ("Stage 1", "Stage 2"):
            x, y = res[st], rb[st]
            print(f"   {st} (harsh): n {x['n']}, mean {x['m']:+.2%} (t {x['t']:.2f}), win rate {x['win']:.1%} at avg price {x['px']:.3f}; "
                  f"base mean {y['m']:+.2%}")
        big = cats[cats["size"] >= 30].sort_values("size", ascending=False)
        print("   Stage 2 categories (n >= 30): " + ("; ".join(f"{c} n {int(r['size'])} {r['mean']:+.2%}" for c, r in big.iterrows()) or "none"))
        s2 = harsh[harsh["end"] >= SPLIT]
        print(f"   categories all positive: {cat_ok}; positive without the 3 best categories: {tail_ok}; "
              f"median market volume ${s2['vol'].median():,.0f}" if len(s2) else "   no Stage 2 trades")
        print(f"   VERDICT {v}")


if __name__ == "__main__":
    main()
