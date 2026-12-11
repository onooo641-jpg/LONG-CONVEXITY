"""W vs Z on ONE LucidFlex 50K at $1,300, current Lucid model, all three windows (FWDSWITCH rule-3 replay).

    uv run python -m scripts.wz_compare_20261211
"""
from __future__ import annotations

import scripts.fwdswitch_score as F

F.CANDS = ("ltf_sweep#868W",)
WINS = (("2016-01-01", "2021-01-01"), ("2021-01-01", "2024-01-01"), ("2024-01-01", "2026-10-29"))

if __name__ == "__main__":
    print("W vs Z, one LucidFlex 50K, $1,300, $/yr after FX and CrossTrade, worse of on-time / 1 min late")
    for lo, hi in WINS:
        r, msg = F.replay(lo, hi)
        print(f"  {lo}..{hi}: Z ${r['ltf_sweep']:,.0f}  W ${r['ltf_sweep#868W']:,.0f} {msg}", flush=True)
