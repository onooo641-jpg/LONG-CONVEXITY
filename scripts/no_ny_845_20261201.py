"""#845: own-stream Lucid plans without NY streams (docs/PREREG_845_NO_NY_OWN_PLAN_20261201.md).

    uv run python -m scripts.no_ny_845_20261201 | tee docs/jx_runs/no_ny_845_20261201.txt
"""
from __future__ import annotations

import dataclasses

import scripts.lucid_live_843_20261201 as L
from scripts.lucid_live_843_20261201 import M, SP, DLL, simulate, no_cross_hedge, SessionORBConfig, generate_orders

A = [("NQ", "ASIA", 30), ("NQ", "LONDON", 30), ("ES", "LONDON", 30)]
OPTIONS = {"A (3 accounts)": A,
           "B (5, copies)": A + [("NQ", "LONDON", 30), ("NQ", "ASIA", 30)],
           "C (5, other lengths)": A + [("NQ", "LONDON", 15), ("NQ", "ASIA", 60)]}
P5_843 = {"touch": 13259.0, "through": 12237.0}


def stream(bars, mk, s, L_, mode, cache):
    k = (mk, s, L_, mode)
    if k not in cache:
        lo, hi = SP.MARKETS[mk]
        o = generate_orders(bars[mk], SessionORBConfig(session=s, range_minutes=L_, target_r=1.25, min_range=lo, max_range=hi))
        cfg = dataclasses.replace(SP.cfg_for(mk), entry_fill_mode=mode)
        cache[k] = M._filled(simulate(o, bars[mk], cfg))
    return cache[k]


def book(bars, accts, mode, cache):
    raw = {f"{mk}:{s}:{L_}#{i}": stream(bars, mk, s, L_, mode, cache) for i, (mk, s, L_) in enumerate(accts)}
    return no_cross_hedge(raw)[0]


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    cache, res = {}, {}
    print("#845 Lucid own plans without NY streams (#843 move-live model, #842 ladder, anti-hedge across accounts)\n")
    for fill, mode in (("touch", "touch"), ("through", "through")):
        for name, accts in OPTIONS.items():
            b = book(bars, accts, mode, cache)
            r = {}
            for w in ("SEARCH", "JUDGED", "HOLDOUT"):
                st = [M.capped(M.window(t, w), DLL) for t in b.values()]
                rows, n, paused = L.plan(st, False, True, True)
                r[w] = M.pstats(L.series(rows, w), w) + (n,)
            res[(fill, name)] = r
            print(f"  {fill:<7} {name:<22} SEARCH ${r['SEARCH'][1]:>7,.0f}/yr | JUDGED ${r['JUDGED'][1]:>7,.0f}/yr (cash ${r['JUDGED'][2]:>6,.0f}, "
                  f"events {r['JUDGED'][3]}) | HOLDOUT ${r['HOLDOUT'][1]:>7,.0f}/yr | vs P5 (#843) {r['JUDGED'][1] / P5_843[fill] - 1:+.0%}",
                  flush=True)
    pick = max(("B (5, copies)", "C (5, other lengths)"), key=lambda n: res[("touch", n)]["SEARCH"][1])
    r = res[("touch", pick)]
    checks = {"JUDGED >= $9,000/yr": r["JUDGED"][1] >= 9000, "HOLDOUT >= $7,000/yr": r["HOLDOUT"][1] >= 7000,
              "cash <= $10K": r["JUDGED"][2] <= 10_000}
    print(f"\nChosen on SEARCH: {pick}")
    print("PASS checks: " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items())
          + ("; replay gate needed for NQ LONDON 15 and NQ ASIA 60" if pick.startswith("C") else "; no new configuration (no replay needed)"))
    print(f"VERDICT #845 {'PASS' if all(checks.values()) else 'FAIL'}" + (" (pending replay gate)" if pick.startswith("C") and all(checks.values()) else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
