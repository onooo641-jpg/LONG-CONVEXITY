"""NF21 addendum 4: (A) model staker yield vs on-chain dividends; (B) concentration of #627's Stage 2 profit.

    uv run python -m scripts.batch_nf21_yield_20261128 | tee docs/jx_runs/batch_nf21_yield_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_nf20_20261128 as N
import scripts.batch_nf21_diag_20261128 as D


def part_a(w):
    p = N.PUB / "batchnf21y_dividends.parquet"
    print("A. Yield model vs on-chain dividends (top-8 validators per subnet)")
    if not p.exists():
        print("   not available yet\n")
        return
    d = pd.read_parquet(p).dropna(subset=["dividends_raw", "stake_raw"])
    d = d[d["stake_raw"] > 0]
    d["take"] = (d["take_raw"].fillna(11796) / 65535).clip(0, 1)  # default take 18% (11796/65535) where missing
    d["tempo"] = d["tempo"].fillna(360)
    g = d.groupby(["netuid", "when", "block"]).apply(
        lambda x: pd.Series({"measured": (x["dividends_raw"] * (1 - x["take"])).sum() * (7200 / x["tempo"].iloc[0]) / x["stake_raw"].sum(),
                             "n_val": len(x)}), include_groups=False).reset_index()
    snap = w[["day", "netuid", "yld"]].copy()
    days = {"now": snap["day"].max()} | {k: pd.Timestamp(k) for k in ("2026-03-01", "2026-06-01", "2026-09-01", "2026-11-01")}
    out = []
    for r in g.itertuples(index=False):
        t = days.get(r.when)
        s = snap[snap["netuid"] == r.netuid]
        if s.empty or t is None:
            continue
        near = s.iloc[(s["day"] - t).abs().argsort()[:1]]
        model = float(near["yld"].iloc[0])
        out.append({"netuid": r.netuid, "when": r.when, "model_daily": model, "measured_daily": r.measured,
                    "ratio": model / r.measured if r.measured > 0 else np.nan})
    o = pd.DataFrame(out)
    if o.empty:
        print("   no comparable rows\n")
        return
    for r in o.sort_values(["netuid", "when"]).itertuples(index=False):
        print(f"   SN{r.netuid:<4} {r.when:<10} model {r.model_daily * 365:7.1%}/yr  measured {r.measured_daily * 365:7.1%}/yr  ratio {r.ratio:5.2f}")
    med = o["ratio"].median()
    share = ((o["ratio"] >= 0.5) & (o["ratio"] <= 2)).mean()
    print(f"   median model/measured ratio {med:.2f}; share within 0.5..2: {share:.0%} -> "
          f"{'GATE PASSED' if 0.5 <= med <= 2 and share >= 0.5 else 'GATE FAILED: trust only the price-only result'}\n")


def part_b(w):
    print("B. Concentration of #627 Stage 2 profit")
    usd, (fund, fmean) = N.tao_usd(), N.tao_funding()
    w4 = D.with_signals(w, 4)
    elig = lambda s: s[(s["tao_in"] >= N.MIN_TAO) & (s["n_hist"] >= 4)].dropna(subset=["mom"])  # noqa: E731
    h = D.holds(w4, lambda s: elig(s).nlargest(10, "mom")["netuid"].tolist(), usd, fund, fmean)
    h2 = h[(h["start"] >= N.S2[0]) & (h["start"] < N.S2[1])]
    by = h2.groupby("netuid")["ret"].sum().sort_values(ascending=False)
    first = w.groupby(["netuid", "registered_at"])["day"].min()
    for n in by.index[:3]:
        hh = h2[h2["netuid"] == n]
        print(f"   SN{n}: {len(hh)} Stage 2 holds, summed {by[n]:+.2f}")
        for _, r in hh.iterrows():
            row = w[(w["netuid"] == n) & (w["day"] == r['start'])]
            if row.empty:
                continue
            row = row.iloc[0]
            age = (r['start'] - first.get((n, row["registered_at"]), r['start'])).days
            print(f"      {r['start'].date()}: return {r['ret']:+.1%} (model yield {r['yield']:+.1%}); tao_in {row['tao_in']:,.0f} TAO; "
                  f"age in data {age} days; model yield {row['yld'] * 365:.0%}/yr")
    rest = h2[~h2["netuid"].isin(by.index[:3])]
    print(f"   all other subnets: {len(rest)} holds, mean {rest['ret'].mean():+.2%}, mean price-only {(rest['ret'] - rest['yield']).mean():+.2%}\n")


def main():
    w, _ = N.load()
    part_a(w)
    part_b(w)


if __name__ == "__main__":
    main()
