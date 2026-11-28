"""NF21 #627 diagnostics (docs/PREREG_BATCH_NF21_20261128.md addendum 2). Checks only; the #627 rule and verdict are frozen.

    uv run python -m scripts.batch_nf21_diag_20261128 | tee docs/jx_runs/batch_nf21_diag_20261128.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.batch_nf20_20261128 as N

S1 = (pd.Timestamp("2025-04-01"), pd.Timestamp("2026-01-01"))


def with_signals(w, k):
    w = w.sort_values(["netuid", "day"]).copy()
    g = w.groupby("netuid")
    w["n_hist"] = g.cumcount() + 1
    pk, rk = g["px"].shift(k), g["registered_at"].shift(k)
    w["mom"] = (w["px"] / pk - 1).where(rk == w["registered_at"])
    return w


def holds(w, pick, usd, fund, fmean, slip=1.0):
    """Per-subnet holds: list of dicts (start, netuid, ret, yield, slip)."""
    out = []
    for d0, d1 in N.months(w):
        if d0 < S1[0]:
            continue
        snap = w[w["day"] == d0]
        for n in pick(snap):
            h = N.hold(w, n, d0, d1, usd, fund, fmean, slip)
            if h:
                out.append(h)
    return pd.DataFrame(out)


def port(h):
    return h.groupby("start")["ret"].mean() if len(h) else pd.Series(dtype=float)


def stats(s, lo, hi):
    s = s[(s.index >= lo) & (s.index < hi)]
    if len(s) < 2:
        return f"n {len(s)}"
    return f"n {len(s)}, mean {s.mean():+.2%} (t {s.mean() / (s.std(ddof=1) / np.sqrt(len(s))):.2f})"


def main():
    w, _ = N.load()
    usd, (fund, fmean) = N.tao_usd(), N.tao_funding()
    elig = lambda s: s[(s["tao_in"] >= N.MIN_TAO) & (s["n_hist"] >= 4)].dropna(subset=["mom"])  # noqa: E731
    w4 = with_signals(w, 4)
    mom = lambda s: elig(s).nlargest(10, "mom")["netuid"].tolist()  # noqa: E731
    h = holds(w4, mom, usd, fund, fmean)
    p = port(h)
    print("#627 as registered: Stage 1 " + stats(p, *S1) + " | Stage 2 " + stats(p, *N.S2))

    # 1. placebo
    rng = np.random.default_rng(1)
    snaps = {d: elig(w4[w4["day"] == d]) for d, _ in N.months(w4)}
    plac = []
    for _ in range(200):
        pick = lambda s, rng=rng: (lambda e: rng.choice(e["netuid"].to_numpy(), size=min(10, len(e)), replace=False).tolist() if len(e) else [])(elig(s))  # noqa: E731
        pp = port(holds(w4, pick, usd, fund, fmean))
        plac.append(pp[(pp.index >= N.S2[0]) & (pp.index < N.S2[1])].mean())
    plac = np.array(plac)
    s2 = p[(p.index >= N.S2[0]) & (p.index < N.S2[1])].mean()
    print(f"\n1. placebo (10 random eligible subnets, 200 draws): Stage 2 mean of draws {np.mean(plac):+.2%}, 90th pct {np.percentile(plac, 90):+.2%}; "
          f"#627 {s2:+.2%} is at the {(plac < s2).mean():.0%} percentile -> {'above' if s2 > np.percentile(plac, 90) else 'NOT above'} the 90th")
    del snaps

    # 2. decomposition
    h2 = h[(h["start"] >= N.S2[0]) & (h["start"] < N.S2[1])]
    print(f"\n2. decomposition, Stage 2 per-subnet holds (n {len(h2)}): mean total {h2['ret'].mean():+.2%} = model yield {h2['yield'].mean():+.2%} "
          f"+ price/slippage/funding {(h2['ret'] - h2['yield']).mean():+.2%}")
    p0 = port(holds(w4.assign(yld=0.0), mom, usd, fund, fmean))  # yields precomputed in load(): zero them on the frame
    print("   yield set to 0: Stage 1 " + stats(p0, *S1) + " | Stage 2 " + stats(p0, *N.S2))

    # 3. month by month, concentration
    print("\n3. Stage 2 months: " + "; ".join(f"{d.date()} {r:+.1%}" for d, r in p[(p.index >= N.S2[0]) & (p.index < N.S2[1])].items()))
    by = h2.groupby("netuid")["ret"].sum().sort_values(ascending=False)
    tot = h2["ret"].sum()
    print(f"   summed Stage 2 return {tot:+.2f} over {by.size} subnets; top subnet {by.iloc[0] / tot:.0%} (SN{by.index[0]}), top 3 {by.iloc[:3].sum() / tot:.0%}")

    # 4. lookbacks
    print("\n4. lookback sensitivity (top 10, monthly):")
    for k in (2, 3, 6, 8):
        wk = with_signals(w, k)
        pk = port(holds(wk, lambda s: elig(s).nlargest(10, "mom")["netuid"].tolist(), usd, fund, fmean))
        print(f"   {k}-week: Stage 1 {stats(pk, *S1)} | Stage 2 {stats(pk, *N.S2)}")

    # 5. execution
    print(f"\n5. execution: median entry slippage per subnet hold {h2['slip'].median():.2%} (95th pct {h2['slip'].quantile(0.95):.2%})")
    old = N.SIZE
    N.SIZE = 4500.0
    p3 = port(holds(w4, mom, usd, fund, fmean))
    N.SIZE = old
    print("   at $4,500 per subnet: Stage 2 " + stats(p3, *N.S2))

    # 6. yield formula
    last = w[w["day"] == w["day"].max()].set_index("netuid")
    for n in (1, 64):
        if n in last.index:
            print(f"\n6. model staker yield SN{n} at {w['day'].max().date()}: {last.at[n, 'yld'] * 365:.1%}/yr simple" + ("" if n == 1 else ""))
    print("   (compare with published APY snapshots; recorded in the PREREG result)")


if __name__ == "__main__":
    main()
