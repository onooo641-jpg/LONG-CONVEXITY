"""#850: Lucid's real commissions; minis + micros vs micros only (docs/PREREG_850_LUCID_COMMISSIONS_20261202.md).

    uv run python -m scripts.lucid_comm_850_20261202 | tee docs/jx_runs/lucid_comm_850_20261202.txt
"""
from __future__ import annotations

import numpy as np

import scripts.lucid_live_843_20261201 as L
from scripts.lucid_live_843_20261201 import M, P, T, SP, DLL

MICRO, MINI = 1.00, 3.50


def recost(t, variant):
    if variant == "0":
        return t
    n = t["contracts"].to_numpy().astype(int)
    cost = MICRO * n if variant == "A" else MINI * (n // 10) + MICRO * (n % 10)
    return t.assign(net_pnl=t["gross_pnl"].to_numpy() - cost)


def run(book, variant):
    out = {}
    for w in ("JUDGED", "HOLDOUT"):
        st = [M.capped(M.window(recost(t, variant), w), DLL) for t in book.values()]
        out[w] = M.pstats(L.series(L.plan(st, False, True, True)[0], w), w)
    return out


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    books = {"touch": P.book(bars), "through": T.book(bars, "through")}
    print("#850 Lucid commissions: 0 model ($1.24/micro) | A Lucid micros ($1.00) | B minis $3.50 + micros $1.00\n")
    for k, t in books["touch"].items():
        n = t["contracts"].to_numpy().astype(int)
        print(f"  {k:<10} median {int(np.median(n))} micros/trade; cost per trade 0 ${np.mean(1.24 * n):.2f}, A ${np.mean(MICRO * n):.2f}, "
              f"B ${np.mean(MINI * (n // 10) + MICRO * (n % 10)):.2f}")
    res = {}
    for fill, book in books.items():
        for v in ("0", "A", "B"):
            r = run(book, v)
            res[(fill, v)] = r
            print(f"  {fill:<7} {v}: JUDGED ${r['JUDGED'][1]:>7,.0f}/yr (cash ${r['JUDGED'][2]:>6,.0f}) | HOLDOUT ${r['HOLDOUT'][1]:>7,.0f}/yr", flush=True)
    a, b = res[("touch", "A")], res[("touch", "B")]
    build = b["JUDGED"][1] >= 1.10 * a["JUDGED"][1] and b["HOLDOUT"][1] > a["HOLDOUT"][1]
    print(f"\n  B vs A (touch): JUDGED {b['JUDGED'][1] / a['JUDGED'][1] - 1:+.1%}, HOLDOUT {b['HOLDOUT'][1] / a['HOLDOUT'][1] - 1:+.1%}")
    print(f"DECISION #850: {'BUILD minis + micros in the bot' if build else 'keep micros only'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
