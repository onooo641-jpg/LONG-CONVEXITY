"""#852: Lucid payout timing, LOCK_FIRST vs IMMEDIATE (docs/PREREG_852_LUCID_PAYOUT_TIMING_20261202.md).

    uv run python -m scripts.payout_timing_852_20261202 | tee docs/jx_runs/payout_timing_852_20261202.txt
"""
from __future__ import annotations

import scripts.lucid_live_843_20261201 as L
from backtest.recycle import Policy
from scripts.lucid_comm_850_20261202 import recost
from scripts.lucid_live_843_20261201 import M, P, T, SP, DLL

WINS = ("SEARCH", "VALIDATE", "HOLDOUT", "JUDGED")


def run(book, pol):
    L.POLICY = pol
    out = {}
    for w in WINS:
        st = [M.capped(M.window(recost(t, "A"), w), DLL) for t in book.values()]
        rows, n, _ = L.plan(st, False, True, True)
        out[w] = M.pstats(L.series(rows, w), w) + (n,)
    return out


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    print("#852 Lucid payout timing (sim funded accounts), #843 model, #850 commissions, 5 accounts\n")
    res = {}
    for fill, book in (("touch", P.book(bars)), ("through", T.book(bars, "through"))):
        for pol in (Policy.LOCK_FIRST, Policy.IMMEDIATE):
            r = run(book, pol)
            res[(fill, pol)] = r
            print(f"  {fill:<7} {pol.value:<10}: " + " | ".join(f"{w} ${r[w][1]:>7,.0f}/yr (cash ${r[w][2]:>5,.0f}, ev {r[w][3]})" for w in WINS),
                  flush=True)
    a, b = res[("touch", Policy.LOCK_FIRST)], res[("touch", Policy.IMMEDIATE)]
    pick = Policy.IMMEDIATE if b["SEARCH"][1] > a["SEARCH"][1] else Policy.LOCK_FIRST
    checks = {"IMMEDIATE chosen on SEARCH": pick is Policy.IMMEDIATE, "VALIDATE higher": b["VALIDATE"][1] > a["VALIDATE"][1],
              "HOLDOUT higher": b["HOLDOUT"][1] > a["HOLDOUT"][1], "JUDGED >= 1.05x": b["JUDGED"][1] >= 1.05 * a["JUDGED"][1],
              "cash <= $10K": b["JUDGED"][2] <= 10_000}
    print(f"\n  LOCK_FIRST touch JUDGED ${a['JUDGED'][1]:,.0f} (must equal #850 A $13,926)")
    print("PASS checks: " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #852 {'PASS: request payouts as soon as eligible' if all(checks.values()) else 'FAIL: keep waiting for the lock'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
