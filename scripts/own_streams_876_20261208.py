"""#876: #829's five own streams on Lucid under the conservative fill-bar rule (docs/PREREG_876_OWN_STREAMS_CERTAIN_20261208.md).

    uv run python -m scripts.own_streams_876_20261208 | tee docs/jx_runs/own_streams_876_20261208.txt
"""
from __future__ import annotations

import dataclasses

import pandas as pd

import scripts.lucid_comm_850_20261202 as C
from backtest.engine import simulate
from scripts.lucid_live_843_20261201 import M, P, SP
from scripts.marketmix_20261120 import no_cross_hedge
from strategies.session_orb import SessionORBConfig, generate_orders

PLAN = {"JUDGED": 12920.0, "HOLDOUT": 11812.0}       # #850 through, variant A
CHECK = {"V0": {"JUDGED": 13926.0, "HOLDOUT": 13730.0}, "V1": PLAN}


def book(bars, entry, exit_, fbt, late=0):
    """As scripts.p5_through_829_20261201.book, plus exit fill mode, fill-bar rule and late entries."""
    out = {}
    for mk, s, L in P.ACCTS:
        lo, hi = SP.MARKETS[mk]
        o = generate_orders(bars[mk], SessionORBConfig(session=s, range_minutes=L, target_r=1.25, min_range=lo, max_range=hi))
        if late:
            o = o.assign(valid_from=o["valid_from"] + pd.Timedelta(minutes=late))
            o = o[o["valid_from"] < o["expires_at"]]
        cfg = dataclasses.replace(SP.cfg_for(mk), entry_fill_mode=entry, exit_fill_mode=exit_, fill_bar_target=fbt)
        out[f"{mk}:{s}"] = M._filled(simulate(o, bars[mk], cfg))
    return no_cross_hedge(out)[0]


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    variants = {"V0 touch / touch / allow": ("V0", P.book(bars)),
                "V1 through / touch / allow": ("V1", book(bars, "through", "touch", "allow")),
                "V2 through / touch / certain_only": ("V2", book(bars, "through", "touch", "certain_only")),
                "V3 through / through / certain_only": ("V3", book(bars, "through", "through", "certain_only")),
                "V4 = V3 + entries 1 min late": ("V4", book(bars, "through", "through", "certain_only", late=1))}
    print("#876: #829 P5 (5 Lucid accounts), Lucid micros $1.00 (#850 variant A), #842/#843 Lucid model\n")
    res, ok = {}, True
    for name, (k, b) in variants.items():
        r = C.run(b, "A")
        res[k] = r
        n = sum(len(t) for t in b.values())
        print(f"  {name:<38} JUDGED ${r['JUDGED'][1]:>7,.0f}/yr (cash ${r['JUDGED'][2]:>6,.0f}) | HOLDOUT ${r['HOLDOUT'][1]:>7,.0f}/yr"
              f" | trades 2016-26 {n}", flush=True)
        if k in CHECK:
            d = max(abs(r[w][1] - CHECK[k][w]) for w in ("JUDGED", "HOLDOUT"))
            ok &= d <= 50
            print(f"    reproduces #850 within $50: {'yes' if d <= 50 else 'NO'} (max diff ${d:,.0f})")
        if k == "V1":
            print("    same-bar exit share: " + ", ".join(f"{s} {(t.exit_ts == t.entry_ts).mean():.1%}" for s, t in b.items()))
    if not ok:
        print("\nSTOP: V0/V1 do not reproduce #850; V2-V4 not read")
        return 1
    v3 = res["V3"]
    stands = all(v3[w][1] >= 0.8 * PLAN[w] for w in PLAN)
    print("\n  V3 vs planning figure: " + ", ".join(f"{w} {v3[w][1] / PLAN[w]:.0%}" for w in PLAN))
    print(f"DECISION #876: {'#829 STANDS' if stands else '#829 REVISED: V3 is the new planning figure'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
