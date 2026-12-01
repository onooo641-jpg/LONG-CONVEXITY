"""#829: ES session opening-range for Lucid's two free slots (docs/PREREG_829_ES_SESSION_ORB_20261201.md).

    uv run python -m scripts.es_session_orb_829_20261201 | tee docs/jx_runs/es_session_orb_829_20261201.txt
"""
from __future__ import annotations

import sys

import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.session_orb_828_20261201 as S8  # noqa: E402
from backtest.engine import simulate  # noqa: E402
from scripts.es_test import bars_for, config_for  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402
from strategies.session_orb import SESSIONS, SessionORBConfig, generate_orders  # noqa: E402

LENGTHS, K = (15, 30, 60), 1.25
NQ3 = [("ASIA", 30), ("LONDON", 30), ("NY", 15)]
CACHE = M.CACHE.parent / "own829"
RULES, DLL = M.PRODUCTS["Lucid"]


def build():
    CACHE.mkdir(parents=True, exist_ok=True)
    keys = [(s, L) for s in SESSIONS for L in LENGTHS]
    if any(not (CACHE / f"ES_{s}_{L}.parquet").exists() for s, L in keys):
        es = bars_for("ES")
        cfg = config_for("ES")
        for s, L in keys:
            o = generate_orders(es, SessionORBConfig(session=s, range_minutes=L, target_r=K, min_range=8.0, max_range=60.0))
            M._filled(simulate(o, es, cfg)).to_parquet(CACHE / f"ES_{s}_{L}.parquet", index=False)
            print(f"  built ES {s} {L}m: {len(o)} orders", flush=True)
    return {x: pd.read_parquet(CACHE / f"ES_{x[0]}_{x[1]}.parquet") for x in keys}


def main() -> int:
    es = build()
    nq = S8.build()
    print("#829 ES session opening-range (MES; range 8-60 pt; 1.25R; LucidFlex 40% rule)\n")
    sel, flipval = [], {}
    for s in SESSIONS:
        best = None
        for L in LENGTHS:
            t = es[(s, L)]
            comm = (t["gross_pnl"] - t["net_pnl"]).median() if len(t) else 0.0
            parts = []
            for w in ("SEARCH", "VALIDATE", "HOLDOUT"):
                real, dip, fmed, fpos = M.single(M.window(t, w), RULES, DLL)
                parts.append(f"{w[:4]} real ${real:>8,.0f} flip ${fmed:>7,.0f} ({fpos:.0%})")
                if w == "SEARCH":
                    s_real, s_ok = real, real > 0 and fmed > 0
                if w == "VALIDATE":
                    flipval[(s, L)] = fmed
            print(f"  ES {s:<6} {L:>2}m  {len(t) / 10.83:>4.0f}/yr, comm ${comm:>5.1f} | " + " | ".join(parts), flush=True)
            if s_ok and (best is None or s_real > best[2]):
                best = (s, L, s_real)
        if best:
            sel.append(best)
    sel = sorted(sel, key=lambda x: -x[2])[:2]
    print("\nKEPT on SEARCH (max 2): " + (", ".join(f"ES {s} {L}m" for s, L, _ in sel) or "none"))
    if not sel:
        print("VERDICT #829 FAIL: no ES configuration kept")
        return 0
    acct3 = {f"NQ:{s}": nq[(s, L, K)] for s, L in NQ3}
    acct5 = {**acct3, **{f"ES:{s}": es[(s, L)] for s, L, _ in sel}}
    f3, _ = no_cross_hedge(acct3)
    f5, sk = no_cross_hedge(acct5)
    print("anti-hedge across all 5 skipped " + ", ".join(f"{a} {n}" for a, n in sk.items()))
    res = {}
    for w in ("JUDGED", "HOLDOUT"):
        r3 = M.pstats(sum(M.series(f3[a], RULES, DLL, w) for a in acct3), w)
        r5 = M.pstats(sum(M.series(f5[a], RULES, DLL, w) for a in acct5), w)
        res[w] = (r3, r5)
        print(f"  {w:<8} #828 3 accounts ${r3[1]:>7,.0f}/yr (cash ${r3[2]:,.0f}) | P5 ${r5[1]:>7,.0f}/yr (cash ${r5[2]:,.0f}) | "
              f"increase ${r5[1] - r3[1]:+,.0f}/yr")
    (j3, j5), (h3, h5) = res["JUDGED"], res["HOLDOUT"]
    checks = {"1+ ES account": len(sel) >= 1, "increase >= $2K/yr": j5[1] - j3[1] >= 2000, "holdout increase > 0": h5[1] - h3[1] > 0,
              "P5 cash <= $10K": j5[2] <= 10_000, "validate flip > 0 each": all(flipval[(s, L)] > 0 for s, L, _ in sel)}
    print("\nPASS checks (replay gate separate): " + ", ".join(f"{a} {'yes' if b else 'NO'}" for a, b in checks.items()))
    print(f"VERDICT #829 {'PROVISIONAL PASS (replay gate next)' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
