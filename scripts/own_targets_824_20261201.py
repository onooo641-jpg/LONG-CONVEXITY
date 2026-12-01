"""#824: own setups with prop-shaped targets at Lucid (docs/PREREG_824_OWN_SETUPS_PROP_TARGETS_20261201.md).

    uv run python -m scripts.own_targets_824_20261201 | tee docs/jx_runs/own_targets_824_20261201.txt
"""
from __future__ import annotations

import sys

import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]          # addendum C rule, read by M at import
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402
from strategies import breaker_retest, ob_retest, sfp_reversal, silver_bullet, turtle_soup  # noqa: E402

TARGETS = (0.75, 1.0, 1.25)
SETUPS = {
    "silver_bullet": (silver_bullet, silver_bullet.SilverBulletConfig, {}),
    "turtle_soup": (turtle_soup, turtle_soup.TurtleSoupConfig, {"target_mode": "fixed_r"}),
    "ob_retest": (ob_retest, ob_retest.OBRetestConfig, {}),
    "breaker_retest": (breaker_retest, breaker_retest.BreakerConfig, {}),
    "sfp_reversal": (sfp_reversal, sfp_reversal.SFPConfig, {}),
}
CACHE = M.CACHE.parent / "own824"


def build():
    CACHE.mkdir(parents=True, exist_ok=True)
    need = [(n, r) for n in SETUPS for r in TARGETS if not (CACHE / f"{n}_{r}.parquet").exists()]
    if need:
        df1m, df5m = D.load("1m"), D.load("5m")
        for n, r in need:
            mod, cfg_cls, extra = SETUPS[n]
            o = mod.generate_orders(df5m, cfg_cls(target_r=r, **extra))
            o["strategy"] = n
            M._filled(simulate(o, df1m, BacktestConfig(risk_per_trade_usd=900))).to_parquet(CACHE / f"{n}_{r}.parquet", index=False)
            print(f"  built {n} target {r}R", flush=True)
    return {(n, r): pd.read_parquet(CACHE / f"{n}_{r}.parquet") for n in SETUPS for r in TARGETS}


def main() -> int:
    tr = build()
    rules, dll = M.PRODUCTS["Lucid"]
    print(f"#824 own setups with prop-shaped targets, LucidFlex 50K DLL ON with 40% evaluation consistency "
          f"(combine_consistency={rules.combine_consistency})\n")
    keep, flipval = {}, {}
    for n in SETUPS:
        best = None
        for r in TARGETS:
            parts, s_real = [], None
            for w in ("SEARCH", "VALIDATE", "HOLDOUT"):
                real, dip, fmed, fpos = M.single(M.window(tr[(n, r)], w), rules, dll)
                parts.append(f"{w[:4]} real ${real:>8,.0f} flip ${fmed:>7,.0f} ({fpos:.0%})")
                if w == "SEARCH":
                    s_real, s_ok = real, real > 0 and fmed > 0
                if w == "VALIDATE":
                    flipval[(n, r)] = fmed
            print(f"  {n:<15} {r:>4}R  " + " | ".join(parts), flush=True)
            if s_ok and (best is None or s_real > best[1]):
                best = (r, s_real)
        if best:
            keep[n] = best[0]
    print(f"\nCHOSEN on SEARCH: " + (", ".join(f"{n} {r}R" for n, r in keep.items()) or "none"))
    if not keep:
        print("VERDICT #824 FAIL: no setup kept")
        return 0
    f, sk = no_cross_hedge({n: tr[(n, r)] for n, r in keep.items()})
    print("anti-hedge skipped " + ", ".join(f"{k} {v}" for k, v in sk.items()))
    res = {}
    for w in ("JUDGED", "HOLDOUT"):
        s = sum(M.series(f[n], rules, dll, w) for n in keep)
        res[w] = M.pstats(s, w)
        net, py, cash = res[w]
        print(f"  P-own {w:<8} net ${net:>9,.0f} (${py:>7,.0f}/yr) | cash on hand ${cash:>7,.0f}")
    k = len(keep)
    for w in ("JUDGED",):
        net, py, cash = M.pstats(k * M.series(M.all_trades()[M.FRIEND], rules, dll, w), w)
        print(f"  (information) B-{k} {k} x friend {w}: ${py:,.0f}/yr, cash on hand ${cash:,.0f}")
    checks = {"3+ setups": k >= 3, "net >= $8K/yr": res["JUDGED"][1] >= 8000, "cash <= $10K": res["JUDGED"][2] <= 10_000,
              "holdout > 0": res["HOLDOUT"][0] > 0, "validate flip > 0 for each": all(flipval[(n, r)] > 0 for n, r in keep.items())}
    print("\nPASS checks: " + ", ".join(f"{a} {'yes' if b else 'NO'}" for a, b in checks.items()))
    print(f"VERDICT #824 {'PASS (fallback for Lucid; forward log next)' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
