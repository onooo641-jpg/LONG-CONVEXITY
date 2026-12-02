"""PL6 (information): own streams at Lucid (#843) + TTP Prime (#837B) + FFN (#849) together (docs/PREREG_PL6_OWN_THREE_FIRMS_20261202.md).

    uv run python -m scripts.plan_pl6_20261202 | tee docs/jx_runs/plan_pl6_20261202.txt
"""
from __future__ import annotations

import dataclasses as dc

import numpy as np
import pandas as pd

import scripts.lucid_live_843_20261201 as L
from scripts.lucid_live_843_20261201 import M, P, SP, DLL
from scripts.prop_search3_20261126 import ffn_max
from scripts.radar_models import TTP_PRIME50

TTP = dc.replace(TTP_PRIME50, realtime_mll=False, reset=79.0, payout_cap=2000.0)
FFN, FFN_DLL = ffn_max(50, 89.0, 0.0, 100.0)


def lucid(book, w):
    st = [M.capped(M.window(t, w), DLL) for t in book.values()]
    return L.series(L.plan(st, False, True, True)[0], w)


def parts(book, w):
    return {"Lucid": lucid(book, w),
            "TTP": sum(M.series(t, TTP, None, w) for t in book.values()),
            "FFN": sum(M.series(t, FFN, FFN_DLL, w) for t in book.values())}


def aligned(d):
    idx = d["Lucid"].index.union(d["TTP"].index).union(d["FFN"].index)
    return {k: v.reindex(idx).ffill().fillna(0.0) for k, v in d.items()}


def main() -> int:
    book = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    print("PL6 own streams at Lucid + TTP Prime + FFN (5 accounts each), touch fills\n")
    for w in ("JUDGED", "HOLDOUT"):
        d = aligned(parts(book, w))
        tot = sum(d.values())
        line = " | ".join(f"{k} ${M.pstats(v, w)[1]:,.0f}" for k, v in d.items())
        net, py, cash = M.pstats(tot, w)
        print(f"  {w:<7}: total ${py:>7,.0f}/yr, cash ${cash:>6,.0f}  ({line})", flush=True)
    dips = []
    for st in pd.date_range("2016-01-01", "2025-10-01", freq="MS"):
        key = f"S{st:%Y%m}"
        M.WIN[key] = (f"{st:%Y-%m-%d}", M.HI)
        x = sum(aligned(parts(book, key)).values())
        peak = x.cummax().clip(lower=0)
        dips.append(min(float((x - peak).min()), float(min(0.0, x.min()))))
    print(f"\n  worst dip over monthly starts 2016-01..2025-10: ${np.min(dips):,.0f} (median start ${np.median(dips):,.0f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
