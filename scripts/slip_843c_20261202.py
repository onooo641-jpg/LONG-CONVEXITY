"""#843 addendum C (information): stop-exit slippage 1 vs 3 ticks under the corrected Lucid model.

    uv run python -m scripts.slip_843c_20261202 | tee docs/jx_runs/slip_843c_20261202.txt
"""
from __future__ import annotations

import dataclasses

import scripts.lucid_live_843_20261201 as L
from scripts.lucid_comm_850_20261202 import recost
from scripts.lucid_live_843_20261201 import M, P, SP, DLL, simulate, no_cross_hedge, SessionORBConfig, generate_orders


def book(bars, ticks):
    out = {}
    for mk, s, Ln in P.ACCTS:
        kw = {"min_range": 8.0, "max_range": 60.0} if mk == "ES" else {}
        o = generate_orders(bars[mk], SessionORBConfig(session=s, range_minutes=Ln, target_r=1.25, **kw))
        cfg = dataclasses.replace(SP.cfg_for(mk), exit_slippage_ticks=ticks)
        out[f"{mk}:{s}"] = M._filled(simulate(o, bars[mk], cfg))
    return no_cross_hedge(out)[0]


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    print("#843 addendum C: stop-exit slippage, #829 streams, move-live model, Lucid commissions (#850 A), touch\n")
    for ticks in (1.0, 3.0):
        b = book(bars, ticks)
        out = []
        for w in ("JUDGED", "HOLDOUT"):
            st = [M.capped(M.window(recost(t, "A"), w), DLL) for t in b.values()]
            net, py, cash = M.pstats(L.series(L.plan(st, False, True, True)[0], w), w)
            out.append(f"{w} ${py:>7,.0f}/yr (cash ${cash:>6,.0f})")
        print(f"  {ticks:.0f} tick(s): " + " | ".join(out), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
