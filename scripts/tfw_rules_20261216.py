"""TFWPRICE Addendum B: rule-based entries (RB1 opening drive, RB2 prior day, RB3 gap fade) with the passing bracket.

    uv run python -m scripts.tfw_rules_20261216 | tee docs/jx_runs/tfw_rules_20261216.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

import scripts.tfw_price_20261216 as T

C, G = T.C, T.G
S, K, RK, SIZE = 60, 4, .009, 100_000


def rows(rule):
    ts, hi, lo, cl, td, mn = C._A
    op = C.bars().open.to_numpy()
    out, prev = [], None
    for d, (a, z) in C._DAYS.items():
        m = mn[a:z]
        o930 = np.nonzero(m >= 570)[0]
        ends = np.nonzero(m <= 955)[0]
        if len(o930) == 0 or len(ends) == 0:
            prev = None
            continue
        i930, last = a + o930[0], a + ends[-1]
        today = (op[i930], cl[last])
        t_entry = 600 if rule == "RB1" else 585
        ei_c = np.nonzero(m >= t_entry)[0]
        if len(ei_c) == 0 or prev is None:
            prev = today
            continue
        ei = a + ei_c[0]
        if rule == "RB1":
            dr = np.sign(cl[ei] - op[i930])
        elif rule == "RB2":
            dr = np.sign(prev[1] - prev[0])
        else:
            gap = op[i930] - prev[1]
            dr = -np.sign(gap) if abs(gap) >= 5 else 0
        prev = today
        if dr == 0 or ei >= last:
            continue
        e = cl[ei]
        stop, tgt = e - dr * S, e + dr * K * S
        h, l = hi[ei + 1:last + 1], lo[ei + 1:last + 1]
        hs = np.nonzero((l <= stop) if dr > 0 else (h >= stop))[0]
        ht = np.nonzero((h >= tgt) if dr > 0 else (l <= tgt))[0]
        fs = hs[0] if len(hs) else 10**9
        ft = ht[0] if len(ht) else 10**9
        if fs == 10**9 and ft == 10**9:
            out.append((ei, last, int(dr), np.nan))
        elif fs <= ft:
            out.append((ei, ei + 1 + fs, int(dr), stop))
        else:
            out.append((ei, ei + 1 + ft, int(dr), tgt))
    return out


def main() -> int:
    C.init()
    print("TFWPRICE Addendum B: rule-based entries, stop 60 / target 240 pts, risk 0.9%, flat 15:55, 100K Rapid PRO Way.")
    print("Judged: 'lock', 1% floating rule, list $1,133; $679 = live code price. $/yr after fees, 80% split, FX 1.5%.\n")
    print(f"{'rule':<5}{'fee':>7}{'cost':>5}{'16-20':>9}{'21-23':>9}{'24-26':>9}{'cash':>8}{'ROI':>6}{'buys/yr':>8}"
          f"{'pays/yr':>8}  own-capital $/yr 2016-26  verdict")
    yrs = (pd.Timestamp(T.WIN["24-26"][1]) - pd.Timestamp(T.WIN["24-26"][0])).days / 365.25
    for rule in ("RB1", "RB2", "RB3"):
        b = C.base(rows(rule))
        t = C.book(b, lambda x: np.full(len(x), RK * SIZE / (S * 2.0)), SIZE, T.LEV, G.PTS, 0.0)
        own = t.net_pnl.sum() / ((t.exit_ts.max() - t.entry_ts.min()).days / 365.25)
        res = {}
        for fee in (1133.0, 679.0):
            for cm in (1.0, 2.0):
                res[(fee, cm)] = {w: T.sim(t, SIZE, fee, lo, hi, "lock", "pessimistic", cm) for w, (lo, hi) in T.WIN.items()}
        r = res[(1133.0, 1.0)]
        ok = (r["21-23"][0] >= 0 and r["24-26"][0] >= 3000 and r["24-26"][1] > 0
              and r["24-26"][0] / r["24-26"][1] >= .49 and res[(1133.0, 2.0)]["24-26"][0] > 0)
        for (fee, cm), r in res.items():
            print(f"{rule:<5}{fee:>7,.0f}{cm:>4.0f}x" + "".join(f"{r[w][0]:>9,.0f}" for w in T.WIN)
                  + f"{r['24-26'][1]:>8,.0f}{(r['24-26'][0] / r['24-26'][1]) if r['24-26'][1] else 0:>6.0%}"
                  + f"{r['24-26'][2] / yrs:>8.1f}{r['24-26'][3] / yrs:>8.1f}  {own:>10,.0f} ({len(t)} trades)"
                  + (f"  {'PASS' if ok else 'fail'}" if (fee, cm) == (1133.0, 1.0) else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
