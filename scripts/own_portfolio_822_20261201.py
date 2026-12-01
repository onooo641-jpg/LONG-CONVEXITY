"""#822: a prop portfolio of different strategies, one per account (docs/PREREG_822_OWN_STRATEGY_PORTFOLIO_20261201.md).

    uv run python -m scripts.own_portfolio_822_20261201 | tee docs/jx_runs/own_portfolio_822_20261201.txt
"""
from __future__ import annotations

import contextlib
import io
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, "scripts")
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from backtest.recycle import Policy, recycle  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.firms2_20261120 import worst_dip  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402
from scripts.portfolio_20261120 import daily_from_recycle  # noqa: E402
from scripts.radar_price import flip  # noqa: E402
from strategies import or5_retest, registry  # noqa: E402

with contextlib.redirect_stdout(io.StringIO()):
    from scripts.marketmix_corrected_20261126 import LF, TS_CONS, R, capped

LO, HI = "2016-01-01", "2026-10-29"
WIN = {"SEARCH": ("2016-01-01", "2021-01-01"), "VALIDATE": ("2021-01-01", "2024-01-01"), "HOLDOUT": ("2024-01-01", HI),
       "JUDGED": ("2021-01-01", HI)}
OWN = ["po3_judas", "silver_bullet", "turtle_soup", "ob_retest", "breaker_retest", "ote_retracement", "sfp_reversal", "or5_retest"]
FRIEND = "friend_ltf"
PRODUCTS = {"Lucid": (R(LF, api_monthly=0.0), 1200.0), "Topstep": (R(TS_CONS, api_monthly=0.0), None)}
# Addendum C: Lucid's evaluation consistency rule (40%, or 50% with the add-on), missing from LF. --lucid-cons 0.40 applies it.
if "--lucid-cons" in sys.argv:
    PRODUCTS["Lucid"] = (R(LF, api_monthly=0.0, combine_consistency=float(sys.argv[sys.argv.index("--lucid-cons") + 1])), 1200.0)
CACHE = Path(__file__).resolve().parent.parent / "data" / "cache" / "own822"   # gitignored; rebuilt if missing


def _filled(t):
    t = t[t["filled"]]
    t = t[(t.entry_ts >= pd.Timestamp(LO, tz="UTC")) & (t.entry_ts < pd.Timestamp(HI, tz="UTC"))]
    return t.sort_values("exit_ts").reset_index(drop=True)


def all_trades():
    CACHE.mkdir(parents=True, exist_ok=True)
    out, cfg = {}, BacktestConfig(risk_per_trade_usd=900)
    need = [n for n in [FRIEND] + OWN if not (CACHE / f"{n}.parquet").exists()]
    if need:
        df1m = D.load("1m")
        df5m = D.load("5m") if any(n in registry.NAMES for n in need) else None
        for n in need:
            if n == FRIEND:
                o = pd.read_parquet(D.PROCESSED_DIR / "ideas_orders_NQ.parquet")
            elif n == "or5_retest":
                o = or5_retest.generate_orders(df1m)
            else:
                o = registry.generate(n, df5m)
            t = _filled(simulate(o, df1m, cfg))
            t.to_parquet(CACHE / f"{n}.parquet", index=False)
            print(f"  built {n}: {len(t)} filled trades", flush=True)
    for n in [FRIEND] + OWN:
        out[n] = pd.read_parquet(CACHE / f"{n}.parquet")
    return out


def window(t, w):
    lo, hi = WIN[w]
    return t[(t.entry_ts >= pd.Timestamp(lo, tz="UTC")) & (t.entry_ts < pd.Timestamp(hi, tz="UTC"))].reset_index(drop=True)


def single(t, rules, dll):
    if len(t) < 5:
        return 0.0, 0.0, 0.0, 0.0
    t = capped(t, dll)
    pol = Policy.IMMEDIATE if rules.mll_locks_at is None else Policy.LOCK_FIRST
    real = recycle(t, rules, policy=pol)
    g, comm = t["gross_pnl"].to_numpy(), (t["gross_pnl"] - t["net_pnl"]).to_numpy()
    rng = np.random.default_rng(1)
    fl = np.array([recycle(flip(t, g, comm, rng.choice([-1, 1], len(t))), rules, policy=pol)["net"] for _ in range(200)])
    return real["net"], worst_dip(real), float(np.median(fl)), float((fl > 0).mean())


def series(t, rules, dll, w):
    s = daily_from_recycle(capped(window(t, w), dll), rules)[0]
    lo, hi = WIN[w]
    s = s[(s.index >= pd.Timestamp(lo, tz="UTC")) & (s.index < pd.Timestamp(hi, tz="UTC"))]
    return s - (s.iloc[0] if len(s) else 0.0)


def pstats(s, w):
    lo, hi = WIN[w]
    yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
    peak = s.cummax().clip(lower=0)
    cash = max(-float((s - peak).min()), -min(0.0, float(s.min())))
    net = float(s.iloc[-1])
    return net, net / yrs, cash


def main() -> int:
    tr = all_trades()
    print("#822 prop portfolio of different strategies, one per account\n")
    print("trades per year (2016-01..2026-10): " + ", ".join(f"{n} {len(t) / 10.83:.0f}" for n, t in tr.items()))

    # 1. per strategy, per product, per window
    sel = {}
    for prod, (rules, dll) in PRODUCTS.items():
        print(f"\n(1) SINGLE ACCOUNTS, {prod}")
        for n, t in tr.items():
            parts = []
            for w in ("SEARCH", "VALIDATE", "HOLDOUT"):
                real, dip, fmed, fpos = single(window(t, w), rules, dll)
                parts.append(f"{w[:4]} real ${real:>8,.0f} flip ${fmed:>8,.0f} ({fpos:.0%}) dip ${dip:>7,.0f}")
                if w == "SEARCH" and prod == "Lucid" and n != FRIEND:
                    sel[n] = real > 0 and fmed > 0
            print(f"  {n:<16} " + " | ".join(parts), flush=True)

    chosen = [n for n in OWN if sel.get(n)]
    excl = sys.argv[sys.argv.index("--exclude") + 1].split(",") if "--exclude" in sys.argv else []
    if excl:   # addendum A: strategies that fail the executable replay gate leave P-own
        print(f"\nREPLAY GATE (addendum A) removes: {excl}")
        chosen = [n for n in chosen if n not in excl]
    print(f"\nSELECTED on SEARCH (Lucid real > 0 and flip median > 0): {chosen or 'none'}")

    # correlation with the friend's strategy (monthly account cash flow, Lucid, JUDGED window, unfiltered)
    rules, dll = PRODUCTS["Lucid"]
    base = series(tr[FRIEND], rules, dll, "JUDGED").resample("ME").last().diff()
    cor = {n: float(series(tr[n], rules, dll, "JUDGED").resample("ME").last().diff().corr(base)) for n in OWN}
    print("monthly cash-flow correlation with the friend's account (Lucid, 2021-26): "
          + ", ".join(f"{n} {c:+.2f}" for n, c in cor.items()))

    if len(chosen) < 1:
        print("\nVERDICT #822 FAIL: no strategy selected")
        return 0

    # 2. portfolios
    res = {}
    for prod, (rules, dll) in PRODUCTS.items():
        print(f"\n(2) PORTFOLIOS, {prod} (anti-hedge filter across Jx's accounts)")
        for name, members in (("P-own", chosen), ("P-mix", [FRIEND] + chosen)):
            f, skipped = no_cross_hedge({n: tr[n] for n in members})
            print(f"  {name}: {len(members)} accounts; anti-hedge skipped " + ", ".join(f"{k} {v}" for k, v in skipped.items()))
            for w in ("JUDGED", "HOLDOUT"):
                s = sum(series(f[n], rules, dll, w) for n in members)
                net, py, cash = pstats(s, w)
                res[(prod, name, w)] = (net, py, cash)
                print(f"     {w:<8} net ${net:>9,.0f} (${py:>7,.0f}/yr) | cash on hand ${cash:>8,.0f} | net per $ cash {net / max(cash, 1):.2f}")
        k = len(chosen)
        for w in ("JUDGED", "HOLDOUT"):
            s = k * series(tr[FRIEND], rules, dll, w)
            net, py, cash = pstats(s, w)
            res[(prod, "B-k", w)] = (net, py, cash)
            print(f"  B-{k} ({k} x friend) {w:<8} net ${net:>9,.0f} (${py:>7,.0f}/yr) | cash on hand ${cash:>8,.0f} | "
                  f"net per $ cash {net / max(cash, 1):.2f}")

    n_j, py_j, c_j = res[("Lucid", "P-own", "JUDGED")]
    n_h = res[("Lucid", "P-own", "HOLDOUT")][0]
    nb, _, cb = res[("Lucid", "B-k", "JUDGED")]
    checks = {"3+ strategies": len(chosen) >= 3, "net >= $10K/yr": py_j >= 10_000, "cash on hand <= $15K": c_j <= 15_000,
              "holdout net > 0": n_h > 0, "net per $ cash >= B-k": n_j / max(c_j, 1) >= nb / max(cb, 1)}
    print("\nPASS checks (P-own, Lucid, 2021-01..2026-10): " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #822 {'PASS (forward dry run next)' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
