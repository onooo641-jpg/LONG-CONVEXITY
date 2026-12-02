"""#848: Lucid 30-day and TTP 21-day inactivity limits, without keep-alive trades (docs/PREREG_848_INACTIVITY_20261202.md).

    uv run python -m scripts.inactivity_848_20261202 | tee docs/jx_runs/inactivity_848_20261202.txt
"""
from __future__ import annotations

import dataclasses as dc

import scripts.lucid_live_843_20261201 as L
from scripts.lucid_live_843_20261201 import M, P, SP, DLL
from scripts.radar_models import TTP_PRIME50

ACT = dict(activity_min_days=1, activity_min_days_funded=1, activity_day_min=-1e9)


def lucid(book, act):
    if act:
        L.RULES = dc.replace(L.RULES, activity_window_days=30, **ACT)
        L.FUNDED = dc.replace(L.FUNDED, activity_window_days=30, **ACT)
    out = {}
    for w in ("JUDGED", "HOLDOUT"):
        st = [M.capped(M.window(t, w), DLL) for t in book.values()]
        out[w] = M.pstats(L.series(L.plan(st, False, True, True)[0], w), w)
    return out


def ttp(book, act):
    r = dc.replace(TTP_PRIME50, realtime_mll=False, reset=79.0, payout_cap=2000.0)
    if act:
        r = dc.replace(r, activity_window_days=21, **ACT)
    return {w: M.pstats(sum(M.series(t, r, None, w) for t in book.values()), w) for w in ("JUDGED", "HOLDOUT")}


def main() -> int:
    book = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    print("#848 inactivity limits without keep-alive trades, #829 streams, 5 accounts, touch fills\n")
    for lab, fn in (("Lucid (30 days, #843 model)", lucid), ("TTP Prime (21 days, $2,000 cap)", ttp)):
        a, b = fn(book, False), fn(book, True)
        for w in ("JUDGED", "HOLDOUT"):
            print(f"  {lab:<32} {w:<7}: keep-alive ${a[w][1]:>7,.0f}/yr -> none ${b[w][1]:>7,.0f}/yr ({b[w][1] / a[w][1] - 1:+.1%}), "
                  f"cash ${a[w][2]:,.0f} -> ${b[w][2]:,.0f}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
