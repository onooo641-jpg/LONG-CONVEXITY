"""ZPORT-NTSL: Rev One Flex 50K priced on the trades the NTSL port can make (LateMode=1), not the research book
(docs/PREREG_ZPORT_NTSL_20261216.md). Same pricing as scripts/propsearch10_g_20261216 (close-only kill-only upper bound,
5 accounts, CrossTrade-equivalent fee kept for comparability).

    uv run python -m scripts.zport_ntsl_revone | tee docs/jx_runs/zport_ntsl_revone.txt
"""
from __future__ import annotations

import dataclasses as dc

import pandas as pd

import scripts.propsearch10_g_20261216 as G
import scripts.zport_ntsl_expected as X
from scripts.friend_combo_875_20261203 import _bars

M = G.M


def main() -> int:
    bars = _bars()
    rows = []
    for risk in G.RISKS:
        _, port = X.port_trades(bars, float(risk), 40)
        t = M._filled(port).sort_values("exit_ts").reset_index(drop=True)
        for name, rules in (("Rev One Flex 50K (verdict basis)", G.REV),
                            ("Rev One, open-P&L breach (info)", dc.replace(G.REV, realtime_mll=True, realtime_eval=True))):
            v = {w: G.price([t] * 5, w, 5, rules) for w in G.WINS}
            cash = max(c for _, c in v.values())
            rows.append((name, risk, v["VALIDATE"][0], v["HOLDOUT"][0], cash, len(t)))
    print("ZPORT-NTSL: Rev One Flex 50K on the NTSL port's trades (LateMode=1, cap 40 micros), 5 accounts, close-only "
          "upper bound as Addendum G\n(G's figure, research book worse of on-time/late: $1,300 -> 2021-23 +$14,706, "
          "2024-26 $38,799/yr, cash $13,582, ROI 286%)\n")
    print(f"{'plan':<36}{'risk':>6}{'trades':>8}{'2021-23':>10}{'2024-26':>10}{'cash':>9}{'ROI':>7}")
    for name, risk, a, b, cash, n in rows:
        print(f"{name:<36}{risk:>6,}{n:>8,}{a:>10,.0f}{b:>10,.0f}{cash:>9,.0f}{(b / cash if cash > 0 else float('nan')):>7.0%}")
    return 0


if __name__ == "__main__":
    pd.set_option("display.width", 200)
    raise SystemExit(main())
