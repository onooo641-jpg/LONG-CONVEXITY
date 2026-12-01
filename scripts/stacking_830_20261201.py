"""#830: two session streams per Lucid account (docs/PREREG_830_STREAM_STACKING_20261201.md).

    uv run python -m scripts.stacking_830_20261201 | tee docs/jx_runs/stacking_830_20261201.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for  # noqa: E402
from scripts.radar_price import flip  # noqa: E402

PAIRS = {"A1": ("NQ:ASIA", "NQ:LONDON"), "A2": ("NQ:ASIA", "ES:NY"), "A3": ("NQ:LONDON", "NQ:NY"),
         "A4": ("NQ:NY", "ES:LONDON"), "A5": ("ES:NY", "ES:LONDON")}
RULES, DLL = M.PRODUCTS["Lucid"]


def stop_after_loss(t):
    """Correction addendum: within each trading date, in entry order, keep trades up to and including the first loser."""
    t = t.sort_values(["trading_date", "entry_ts"]).copy()
    lost_before = t.groupby("trading_date")["net_pnl"].transform(lambda x: (x < 0).cumsum().shift(fill_value=0))
    return t[lost_before == 0]


def per_day(t):
    """One row per trading day; exact for EOD rules once stop_after_loss has been applied (correction addendum)."""
    t = stop_after_loss(t)
    t["_d"] = t["trading_date"]                       # recycle()'s own day key (CME trading date)
    agg = {c: "sum" for c in ("gross_pnl", "net_pnl", "mae_usd") if c in t}
    agg.update({c: "max" for c in ("mfe_usd",) if c in t})
    agg.update({"exit_ts": "max", "entry_ts": "min", "contracts": "max", "direction": "first"})
    for c in t.columns:
        if c not in agg and c != "_d":
            agg[c] = "first"
    out = t.groupby("_d", sort=True).agg(agg).reset_index(drop=True)
    return out.sort_values("exit_ts").reset_index(drop=True)


def accounts(streams):
    return {a: per_day(pd.concat([streams[x] for x in pair])) for a, pair in PAIRS.items()}


def coin(accts, w, runs=200):
    rng = np.random.default_rng(1)
    nets = []
    for _ in range(runs):
        tot = 0.0
        for t in accts.values():
            x = M.window(t, w)
            g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
            tot += float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), RULES, DLL, w).iloc[-1])
        nets.append(tot)
    return float(np.median(nets))


def main() -> int:
    streams = P.book({"NQ": D.load("1m"), "ES": bars_for("ES")})        # the 5 #829 streams, anti-hedged across all
    single = dict(streams)
    stacked = accounts(streams)
    print("#830 two session streams per Lucid account vs one (#829 P5); LucidFlex 40% rule\n")
    print("trades a year per account: single " + ", ".join(f"{a} {len(t) / 10.83:.0f}" for a, t in single.items()))
    print("                           stacked " + ", ".join(f"{a} {len(t) / 10.83:.0f}" for a, t in stacked.items()))
    res = {}
    for lab, acc in (("P5 single", single), ("stacked", stacked)):
        for w in ("JUDGED", "HOLDOUT"):
            res[(lab, w)] = M.pstats(sum(M.series(t, RULES, DLL, w) for t in acc.values()), w)
            net, py, cash = res[(lab, w)]
            print(f"  {lab:<10} {w:<8} ${py:>7,.0f}/yr | cash on hand ${cash:>7,.0f}")
        res[(lab, "coin")] = coin(acc, "JUDGED") / 5.83
        print(f"  {lab:<10} coin-flip median ${res[(lab, 'coin')]:,.0f}/yr")
    a, b = res[("P5 single", "JUDGED")], res[("stacked", "JUDGED")]
    checks = {"stacked >= 1.25 x P5": b[1] >= 1.25 * a[1], "holdout stacked > P5": res[("stacked", "HOLDOUT")][1] > res[("P5 single", "HOLDOUT")][1],
              "cash <= $10K": b[2] <= 10_000, "coin flip stacked > P5": res[("stacked", "coin")] > res[("P5 single", "coin")]}
    print("\nPASS checks: " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #830 {'PASS' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
