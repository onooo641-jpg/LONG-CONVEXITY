"""CFDREGIME Addendum A: FunderPro current setting vs T_down on the 2024-26 tick replay with the funded 20% margin cap
(leverage 6 on funded; challenge 10).

Run: CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote.csv uv run python -u -m scripts.cfdregime_ticks2_20261221
"""
from __future__ import annotations

import multiprocessing as mp

import scripts.cfdlever_20261219 as L
import scripts.cfdregime_20261221 as RG
import scripts.cfdregime_ticks_20261221 as RT

assert L.QUOTE == "prev"
N = "FunderPro Classic 100K"
FUNDED_RISK, FUNDED_LEV = 0.01, 6.0
_FRAME = RG.frame_m


def frame_cap(recs, rules, lev, risk, cost_mult=1.0):
    return _FRAME(recs, rules, FUNDED_LEV if abs(risk - FUNDED_RISK) < 1e-12 else lev, risk, cost_mult)


def main():
    RT.PASSES.clear()
    RT.PASSES[N] = ("T", "down")
    RG.frame_m = frame_cap
    try:
        RT.main()
    finally:
        RG.frame_m = _FRAME
    print(f"\n  (funded leverage {FUNDED_LEV:g} = FunderPro 20% margin cap x 30; challenge leverage unchanged;"
          f" adopt T_down only at >= 1.05x the re-priced current and cash <= 1.25x)")


if __name__ == "__main__":
    main()
