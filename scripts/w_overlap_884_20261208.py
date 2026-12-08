"""#884 W vs the friend's original: trade overlap (docs/PREREG_884_W_FRIEND_OVERLAP_20261208.md).

    uv run python -m scripts.w_overlap_884_20261208 | tee docs/jx_runs/w_overlap_884_20261208.txt
"""
from __future__ import annotations

import pandas as pd

import scripts.profit_levers_877_20261208 as P877  # noqa: I001
import scripts.friend_combo_875_20261203 as C875


def overlap(w, o, lo=None):
    if lo is not None:
        w = w[w["entry_ts"] >= pd.Timestamp(lo, tz="UTC")]
        o = o[o["entry_ts"] >= pd.Timestamp(lo, tz="UTC")]
    out = {"W trades": len(w), "original trades": len(o)}
    od = o.groupby("trading_date")
    same = {m: 0 for m in (1, 5, 30)}
    opp = anyd = 0
    for r in w.itertuples():
        if r.trading_date not in od.groups:
            continue
        anyd += 1
        g = od.get_group(r.trading_date)
        dt = (g["entry_ts"] - r.entry_ts).abs()
        for m in same:
            same[m] += bool(((g["direction"] == r.direction) & (dt <= pd.Timedelta(minutes=m))).any())
        opp += bool(((g["direction"] != r.direction) & (g["entry_ts"] < r.exit_ts) & (g["exit_ts"] > r.entry_ts)).any())
    n = max(len(w), 1)
    out.update({f"same dir within {m} min": f"{same[m] / n:.1%}" for m in same})
    out.update({"opposite, open at the same time": f"{opp / n:.1%}", "original trades same day": f"{anyd / n:.1%}"})
    return out


def main() -> int:
    bars = C875._bars()
    w = C875._book(bars, P877.STRATS["W"], 1300, False)
    o = C875._book(bars, P877.STRATS["original"], 1300, False)
    print("#884 W vs friend's original (certain_only, strict fills), share of W trades\n")
    for label, lo in (("2016-01..2026-10", None), ("2024-01..2026-10", "2024-01-01")):
        print(label)
        for k, v in overlap(w, o, lo).items():
            print(f"  {k:<34} {v}")
        print()
    s5 = overlap(w, o)["same dir within 5 min"]
    x = float(s5.rstrip("%"))
    print("Reading (prereg): " + ("< 10%: different strategy in practice" if x < 10 else
                                  "10-30%: grey zone" if x <= 30 else "> 30%: matches too often; W at Topstep stays out"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
