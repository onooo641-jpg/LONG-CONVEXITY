"""#828: session opening-range strategies built to the prop payout shape
(docs/PREREG_828_SESSION_ORB_PROP_SHAPE_20261201.md).

    uv run python -m scripts.session_orb_828_20261201 | tee docs/jx_runs/session_orb_828_20261201.txt
"""
from __future__ import annotations

import sys

import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]          # LucidFlex 40% evaluation rule (#822 addendum C), read by M at import
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402
from strategies.session_orb import SESSIONS, SessionORBConfig, generate_orders  # noqa: E402

LENGTHS = (15, 30, 60)
PRODUCTS = {"Lucid": 1.25, "Topstep": 1.75}
CACHE = M.CACHE.parent / "own828"
YRS = 10.83


def build():
    CACHE.mkdir(parents=True, exist_ok=True)
    keys = [(s, L, k) for s in SESSIONS for L in LENGTHS for k in PRODUCTS.values()]
    need = [x for x in keys if not (CACHE / f"{x[0]}_{x[1]}_{x[2]}.parquet").exists()]
    if need:
        df1m = D.load("1m")
        for s, L, k in need:
            o = generate_orders(df1m, SessionORBConfig(session=s, range_minutes=L, target_r=k))
            M._filled(simulate(o, df1m, BacktestConfig(risk_per_trade_usd=900))).to_parquet(CACHE / f"{s}_{L}_{k}.parquet", index=False)
            print(f"  built {s} {L}m {k}R: {len(o)} orders", flush=True)
    return {x: pd.read_parquet(CACHE / f"{x[0]}_{x[1]}_{x[2]}.parquet") for x in keys}


def main() -> int:
    tr = build()
    print("#828 session opening-range strategies at the prop payout shape (Lucid k 1.25 with the 40% rule; Topstep k 1.75)\n")
    chosen, flipval = {}, {}
    for prod, k in PRODUCTS.items():
        rules, dll = M.PRODUCTS[prod]
        print(f"(1) SINGLE ACCOUNTS, {prod} (k {k})")
        for s in SESSIONS:
            best = None
            for L in LENGTHS:
                t = tr[(s, L, k)]
                comm = (t["gross_pnl"] - t["net_pnl"]).median() if len(t) else 0.0
                parts = []
                for w in ("SEARCH", "VALIDATE", "HOLDOUT"):
                    real, dip, fmed, fpos = M.single(M.window(t, w), rules, dll)
                    parts.append(f"{w[:4]} real ${real:>8,.0f} flip ${fmed:>7,.0f} ({fpos:.0%})")
                    if w == "SEARCH":
                        s_real, s_ok = real, real > 0 and fmed > 0
                    if w == "VALIDATE":
                        flipval[(prod, s, L)] = fmed
                print(f"  {s:<6} {L:>2}m  {len(t) / YRS:>4.0f}/yr, comm ${comm:>5.1f} | " + " | ".join(parts), flush=True)
                if s_ok and (best is None or s_real > best[1]):
                    best = (L, s_real)
            if best:
                chosen[(prod, s)] = best[0]
        print()
    print("CHOSEN on SEARCH: " + (", ".join(f"{p} {s} {L}m" for (p, s), L in chosen.items()) or "none"))
    if not chosen:
        print("VERDICT #828 FAIL: nothing selected")
        return 0

    acct = {f"{p}:{s}": tr[(s, L, PRODUCTS[p])] for (p, s), L in chosen.items()}
    f, sk = no_cross_hedge(acct)
    print("anti-hedge skipped " + ", ".join(f"{a} {n}" for a, n in sk.items()))

    def portfolio(w, extra_friend=0):
        s = sum(M.series(f[a], *M.PRODUCTS[a.split(":")[0]], w) for a in acct)
        if extra_friend:
            ff, _ = no_cross_hedge({**acct, "friend": M.all_trades()[M.FRIEND]})
            s = sum(M.series(ff[a], *M.PRODUCTS[a.split(":")[0]], w) for a in acct) + extra_friend * M.series(ff["friend"], *M.PRODUCTS["Topstep"], w)
        return M.pstats(s, w)

    res = {}
    print(f"\n(2) OWN PORTFOLIO: {len(acct)} accounts ({', '.join(acct)})")
    for w in ("JUDGED", "HOLDOUT"):
        res[w] = portfolio(w)
        net, py, cash = res[w]
        print(f"   {w:<8} net ${net:>9,.0f} (${py:>7,.0f}/yr) | cash on hand ${cash:>7,.0f}")
    print("\n(3) information: own portfolio + 1 Topstep account on the friend's strategy (anti-hedge across all)")
    for w in ("JUDGED", "HOLDOUT"):
        net, py, cash = portfolio(w, extra_friend=1)
        print(f"   {w:<8} net ${net:>9,.0f} (${py:>7,.0f}/yr) | cash on hand ${cash:>7,.0f}")

    checks = {"3+ accounts": len(acct) >= 3, "net >= $8K/yr": res["JUDGED"][1] >= 8000, "cash <= $10K": res["JUDGED"][2] <= 10_000,
              "holdout > 0": res["HOLDOUT"][0] > 0,
              "validate flip > 0 each": all(flipval[(p, s, L)] > 0 for (p, s), L in chosen.items())}
    print("\nPASS checks (replay gate separate): " + ", ".join(f"{a} {'yes' if b else 'NO'}" for a, b in checks.items()))
    print(f"VERDICT #828 {'PROVISIONAL PASS (replay gate next)' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
