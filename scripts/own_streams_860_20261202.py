"""#860 Stage 1 (addendum A): #829's five own streams at IQ Capital Flex 50K, 5 accounts, #841 method
(docs/PREREG_860_FINOTIVE_IQ_OWN_STREAMS_20261202.md).

    uv run python -m scripts.own_streams_860_20261202 | tee docs/jx_runs/own_streams_860_20261202.txt
"""
from __future__ import annotations

import dataclasses as dc

import scripts.iq_friend_874_20261207 as IQ  # IQ_BASE and the AUDITW argv (--lucid-cons 0.40 --mae-dll)
import scripts.own_portfolio_822_20261201 as M
import scripts.p5_robust_829_20261201 as P
import scripts.p5_through_829_20261201 as T
from backtest.recycle import XFARules
from scripts.stream_pool_832_20261201 import bars as sp_bars

RISK = 900.0
READINGS = {"soft DLL": (dc.replace(XFARules(), **IQ.IQ_BASE), 1300.0),
            "hard DLL": (dc.replace(XFARules(), **IQ.IQ_BASE, daily_loss_limit=1300.0), None)}


def iq_cost(t):
    return t.assign(net_pnl=t.net_pnl - IQ.IQ_EXTRA_COMM * t.contracts)


def port(book, rules, dll, w):
    return sum(M.series(iq_cost(t), rules, dll, w) for t in book.values())


def main() -> int:
    bars = {"NQ": sp_bars("NQ"), "ES": sp_bars("ES")}
    books = {"touch": P.book(bars), "through": T.book(bars, "through")}
    print("#860 Stage 1: #829's five own streams at IQ Capital Flex 50K, 5 accounts, risk $900\n")
    print("PASS (per fill rule, worse DLL reading, end-of-day model): 2021-26 >= $5,000/yr, holdout >= $3,000/yr, cash <= $5,000\n")
    for fill, b in books.items():
        same = sum(int((t.exit_ts == t.entry_ts).sum()) for t in b.values()) / sum(len(t) for t in b.values())
        print(f"  {fill}: trades 2016-26 {sum(len(t) for t in b.values())}; exits in the fill minute {same:.2%} "
              f"(upper bound on trades held < 15 s; IQ needs >= 50% held > 15 s)")
    ok_all, worst = True, {}
    for fill, b in books.items():
        cells = []
        for name, (rules, dll) in READINGS.items():
            for model, rr in (("EOD", rules), ("real-time info", dc.replace(rules, realtime_mll=True))):
                j = M.pstats(port(b, rr, dll, "JUDGED"), "JUDGED")
                h = M.pstats(port(b, rr, dll, "HOLDOUT"), "HOLDOUT")
                print(f"  {fill:<8} {name:<9} {model:<15} 2021-26 ${j[1]:>7,.0f}/yr (cash ${j[2]:>6,.0f}) | holdout ${h[1]:>7,.0f}/yr",
                      flush=True)
                if model == "EOD":
                    cells.append((j[1], h[1], j[2]))
        w = (min(c[0] for c in cells), min(c[1] for c in cells), max(c[2] for c in cells))
        worst[fill] = w
        ok = w[0] >= 5000 and w[1] >= 3000 and w[2] <= 5000
        ok_all &= ok
        print(f"  -> {fill} worse reading: ${w[0]:,.0f}/yr, holdout ${w[1]:,.0f}/yr, cash ${w[2]:,.0f}: {'meets' if ok else 'fails'} the bars\n")
    print("VERDICT #860 (IQ Capital Flex 50K, own streams): " + ("PASS on the backtest (compliance questions still open)" if ok_all
                                                                 else "FAIL"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
