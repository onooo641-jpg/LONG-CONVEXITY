"""#832: choose the 5 Lucid streams from a 36-configuration pool (docs/PREREG_832_STREAM_POOL_20261201.md).

    uv run python -m scripts.stream_pool_832_20261201 | tee docs/jx_runs/stream_pool_832_20261201.txt
"""
from __future__ import annotations

import sys

import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import COMMISSION_MNQ, BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import config_for  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402
from strategies.session_orb import SESSIONS, SessionORBConfig, generate_orders  # noqa: E402

MARKETS = {"NQ": (20.0, 150.0), "ES": (8.0, 60.0), "YM": (80.0, 600.0), "RTY": (8.0, 60.0)}
LENGTHS, K = (15, 30, 60), 1.25
CACHE = M.CACHE.parent / "own832"
RULES, DLL = M.PRODUCTS["Lucid"]
P5 = {"JUDGED": 14951.0, "HOLDOUT": 14875.0}
GATED = {("NQ", "ASIA", 30), ("NQ", "LONDON", 30), ("NQ", "NY", 15), ("ES", "NY", 15), ("ES", "LONDON", 30)}


def cfg_for(mk):
    if mk == "NQ":
        return BacktestConfig(risk_per_trade_usd=900)
    if mk == "ES":
        return config_for("ES")
    if mk == "YM":
        return BacktestConfig(risk_per_trade_usd=900.0, tick_value=0.50 * 0.25, commission_per_round_turn=COMMISSION_MNQ,
                              exit_slippage_ticks=1.0 / 0.25)
    return BacktestConfig(risk_per_trade_usd=900.0, tick_value=5.0 * 0.25, commission_per_round_turn=COMMISSION_MNQ,
                          exit_slippage_ticks=0.1 / 0.25)


def bars(mk):
    return D.load("1m") if mk == "NQ" else D.add_time_columns(D.load_raw(f"{mk}_v_0_1m_*.parquet"))


def build():
    CACHE.mkdir(parents=True, exist_ok=True)
    out = {}
    for mk, (lo, hi) in MARKETS.items():
        need = [(s, L) for s in SESSIONS for L in LENGTHS if not (CACHE / f"{mk}_{s}_{L}.parquet").exists()]
        if need:
            b, c = bars(mk), cfg_for(mk)
            for s, L in need:
                o = generate_orders(b, SessionORBConfig(session=s, range_minutes=L, target_r=K, min_range=lo, max_range=hi))
                M._filled(simulate(o, b, c)).to_parquet(CACHE / f"{mk}_{s}_{L}.parquet", index=False)
                print(f"  built {mk} {s} {L}m: {len(o)} orders", flush=True)
            del b
        for s in SESSIONS:
            for L in LENGTHS:
                out[(mk, s, L)] = pd.read_parquet(CACHE / f"{mk}_{s}_{L}.parquet")
    return out


def main() -> int:
    tr = build()
    print("#832 stream pool: NQ/ES/YM/RTY x ASIA/LONDON/NY x L 15/30/60 at LucidFlex (40% rule), 1.25R\n")
    best, flipval = {}, {}
    for (mk, s, L), t in tr.items():
        comm = (t["gross_pnl"] - t["net_pnl"]).median() if len(t) else 0.0
        parts = []
        for w in ("SEARCH", "VALIDATE", "HOLDOUT"):
            real, dip, fmed, fpos = M.single(M.window(t, w), RULES, DLL)
            parts.append(f"{w[:4]} real ${real:>8,.0f} flip ${fmed:>7,.0f}")
            if w == "SEARCH":
                s_real, ok = real, real > 0 and fmed > 0
            if w == "VALIDATE":
                flipval[(mk, s, L)] = fmed
        print(f"  {mk:<3} {s:<6} {L:>2}m {len(t) / 10.83:>4.0f}/yr comm ${comm:>5.1f} | " + " | ".join(parts), flush=True)
        if ok and ((mk, s) not in best or s_real > best[(mk, s)][1]):
            best[(mk, s)] = (L, s_real)
    top = sorted(best.items(), key=lambda kv: -kv[1][1])[:5]
    sel = [(mk, s, L) for (mk, s), (L, _) in top]
    print("\nSELECTED (top 5 by SEARCH real): " + ", ".join(f"{mk} {s} {L}m (${r:,.0f})" for (mk, s), (L, r) in top))
    acct = {f"{mk}:{s}:{L}": tr[(mk, s, L)] for mk, s, L in sel}
    f, sk = no_cross_hedge(acct)
    print("anti-hedge skipped " + ", ".join(f"{a} {n}" for a, n in sk.items()))
    res = {}
    for w in ("JUDGED", "HOLDOUT"):
        res[w] = M.pstats(sum(M.series(f[a], RULES, DLL, w) for a in acct), w)
        print(f"  {w:<8} ${res[w][1]:>7,.0f}/yr | cash on hand ${res[w][2]:>7,.0f}  (#829 P5: ${P5[w]:,.0f}/yr)")
    new = [x for x in sel if x not in GATED]
    print("configurations needing the replay gate: " + (", ".join(f"{a} {b} {c}m" for a, b, c in new) or "none"))
    checks = {">= P5 + $2K": res["JUDGED"][1] >= P5["JUDGED"] + 2000, "holdout > P5": res["HOLDOUT"][1] > P5["HOLDOUT"],
              "cash <= $10K": res["JUDGED"][2] <= 10_000, "validate flip > 0 each": all(flipval[x] > 0 for x in sel)}
    print("\nPASS checks (replay gate separate): " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #832 {'PROVISIONAL PASS (replay gate next)' if all(checks.values()) else 'FAIL (keep #829 P5)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
