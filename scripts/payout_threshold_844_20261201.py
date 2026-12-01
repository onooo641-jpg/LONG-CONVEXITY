"""#844: payout request threshold at Lucid under the move-to-live model (docs/PREREG_844_LUCID_PAYOUT_THRESHOLD_20261201.md).

    uv run python -m scripts.payout_threshold_844_20261201 | tee docs/jx_runs/payout_threshold_844_20261201.txt
"""
from __future__ import annotations

import scripts.lucid_live_843_20261201 as L
from scripts.lucid_live_843_20261201 import M, P, T, SP, DLL

XS = (500.0, 1000.0, 1500.0, 2000.0)
WINS = ("SEARCH", "VALIDATE", "HOLDOUT", "JUDGED")


def run(book, x):
    L.FUNDED = M.R(L.FUNDED, payout_min=x)
    out = {}
    for w in WINS:
        st = [M.capped(M.window(t, w), DLL) for t in book.values()]
        rows, n, paused = L.plan(st, False, True, True)
        out[w] = M.pstats(L.series(rows, w), w) + (n,)
    return out


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    books = {"touch": P.book(bars), "through": T.book(bars, "through")}
    print("#844 Lucid payout threshold X (ask only when the allowed payout >= X), #843 move-live model, 5 accounts\n")
    res = {}
    for fill, book in books.items():
        for x in XS:
            r = run(book, x)
            res[(fill, x)] = r
            print(f"  {fill:<7} X ${x:>5,.0f}: " + " | ".join(f"{w} ${r[w][1]:>7,.0f}/yr (cash ${r[w][2]:>5,.0f}, ev {r[w][3]})" for w in WINS),
                  flush=True)
    pick = max(XS, key=lambda x: res[("touch", x)]["SEARCH"][1])
    b, c = res[("touch", 500.0)], res[("touch", pick)]
    checks = {"chosen X != $500": pick != 500.0, "VALIDATE higher": c["VALIDATE"][1] > b["VALIDATE"][1],
              "HOLDOUT higher": c["HOLDOUT"][1] > b["HOLDOUT"][1], "JUDGED >= 1.05x": c["JUDGED"][1] >= 1.05 * b["JUDGED"][1],
              "cash <= $10K": c["JUDGED"][2] <= 10_000}
    print(f"\nChosen on SEARCH (touch): X = ${pick:,.0f}")
    print("PASS checks: " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #844 {'PASS' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
