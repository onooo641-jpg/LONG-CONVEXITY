"""#841: #829's five own streams at every other modelled firm product open to Jx (docs/PREREG_841_OWN_STREAMS_OTHER_FIRMS_20261201.md).

    uv run python -m scripts.own_streams_841_20261201 | tee docs/jx_runs/own_streams_841_20261201.txt
"""
from __future__ import annotations

import dataclasses as dc
import sys

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for  # noqa: E402
from scripts.radar_models import MODELS as MODELS1  # noqa: E402
from scripts.radar_models2 import MODELS2  # noqa: E402
from scripts.radar_price import MODELS, scaled  # noqa: E402

R = dc.replace


def rows(key):
    v = MODELS.get(key) or MODELS1.get(key) or MODELS2[key][1]
    return [(x[0], x[1], x[2]) for x in v]


def products():
    out = [(n, r, k, None, True) for n, r, k in rows("ttp_instant50")]
    s2f, s2f_risk = MODELS2["dt_s2f50"][1][0][1:]
    s2f = R(s2f, payout_goal=(3500.0, 3000.0), payout_buffer=0.0)
    for p_ in (199.0, 342.0):
        out.append((f"DayTraders S2F 50K ${p_:.0f}, DLL $1,250 pause", R(s2f, one_time_price=p_, reset=p_), s2f_risk, 1250.0, True))
    out += [(n, r, k, None, True) for n, r, k in rows("ftmo_growth")]
    out += [(n, r, k, None, True) for n, r, k in rows("blueberry_ascent50")]
    out += [(n + " [info: Malaysia unverified]", r, k, None, False) for n, r, k in rows("tfd_core")]
    return out


def port(book, rules, risk, dll, w):
    return sum(M.series(scaled(t, risk / 900), rules, None if dll is None else dll, w) for t in book.values())


def main() -> int:
    book = P.book({"NQ": D.load("1m"), "ES": bars_for("ES")})
    print("#841 #829's five own streams (1.25R) on other firms' products, 5 accounts each\n")
    print("PASS (real-time model): 2021-26 >= $5,000/yr, holdout >= $3,000/yr, cash <= $5,000\n")
    passed = []
    for name, rules, risk, dll, judged in products():
        res = {}
        for tag, rr in (("rt", rules), ("eod", R(rules, realtime_mll=False, intraday_trail_funded=False))):
            j = M.pstats(port(book, rr, risk, dll, "JUDGED"), "JUDGED")
            h = M.pstats(port(book, rr, risk, dll, "HOLDOUT"), "HOLDOUT")
            res[tag] = (j, h)
        (j, h), (je, he) = res["rt"], res["eod"]
        ok = j[1] >= 5000 and h[1] >= 3000 and j[2] <= 5000
        if ok and judged:
            passed.append(name)
        print(f"  {name:<56} risk ${risk:>5,.0f} | real-time: ${j[1]:>7,.0f}/yr, holdout ${h[1]:>7,.0f}/yr, cash ${j[2]:>6,.0f} "
              f"{'PASS' if ok else 'fail'} | EOD info: ${je[1]:>7,.0f}/yr, holdout ${he[1]:>7,.0f}/yr, cash ${je[2]:>6,.0f}", flush=True)
    print(f"\nVERDICT #841: {'PASS for ' + '; '.join(passed) + ' (usable only once Stage 0 items clear)' if passed else 'FAIL (no product passes)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
