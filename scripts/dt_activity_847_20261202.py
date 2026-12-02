"""#847: DayTraders minimum activity rule on #836 (EOD) and #841 (S2F) (docs/PREREG_847_DAYTRADERS_ACTIVITY_20261202.md).

    uv run python -m scripts.dt_activity_847_20261202 | tee docs/jx_runs/dt_activity_847_20261202.txt
"""
from __future__ import annotations

import dataclasses as dc
import sys

import numpy as np

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from scripts.radar_models import DT_EOD50  # noqa: E402
from scripts.radar_models2 import MODELS2  # noqa: E402
from scripts.radar_price import flip, scaled  # noqa: E402

R = dc.replace
EOD_RISK = 900.0   # #836 used the $900 trades unscaled (mechanical fix to match the original script)


def eod(price, activity):
    r = R(DT_EOD50, one_time_price=price, reset=price, realtime_mll=True)
    if activity:
        r = R(r, activity_min_days=4, activity_min_days_funded=1, activity_day_min=200.0, monthly=5.0)
    return r


def s2f(price, activity):
    base, risk = MODELS2["dt_s2f50"][1][0][1:]
    r = R(base, payout_goal=(3500.0, 3000.0), payout_buffer=0.0, one_time_price=price, reset=price)
    if activity:
        r = R(r, activity_min_days_funded=4, activity_min_days=4, activity_day_min=200.0)
    return r, risk


def port(book, rules, risk, dll, w):
    return sum(M.series(scaled(t, risk / 900), rules, dll, w) for t in book.values())


def main() -> int:
    book = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    print("#847 DayTraders minimum activity rule (4 days >= $200 per rolling 30 on Lifetime; 1 on Monthly)\n")
    res = {}
    for lab, mk in (("EOD 50K $99", lambda a: (eod(99.0, a), EOD_RISK, None)), ("EOD 50K $149", lambda a: (eod(149.0, a), EOD_RISK, None)),
                    ("S2F 50K $199", lambda a: s2f(199.0, a) + (1250.0,)), ("S2F 50K $342", lambda a: s2f(342.0, a) + (1250.0,))):
        for act in (False, True):
            rules, risk, dll = mk(act)
            r = {w: M.pstats(port(book, rules, risk, dll, w), w) for w in ("JUDGED", "HOLDOUT")}
            res[(lab, act)] = r
            print(f"  {lab:<13} {'with activity rule' if act else 'model before':<18}: ${r['JUDGED'][1]:>7,.0f}/yr (cash ${r['JUDGED'][2]:>6,.0f}) | "
                  f"holdout ${r['HOLDOUT'][1]:>7,.0f}/yr", flush=True)
    rules = eod(99.0, True)
    rng = np.random.default_rng(1)
    nets = []
    for _ in range(200):
        tot = 0.0
        for t in book.values():
            x = scaled(M.window(t, "VALIDATE"), EOD_RISK / 900)
            g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
            tot += float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), rules, None, "VALIDATE").iloc[-1])
        nets.append(tot)
    vf = float(np.median(nets)) / 3
    j, h = res[("EOD 50K $99", True)]["JUDGED"], res[("EOD 50K $99", True)]["HOLDOUT"]
    ok836 = j[1] >= 8000 and h[0] > 0 and j[2] <= 10_000 and vf > 0
    j2, h2 = res[("S2F 50K $199", True)]["JUDGED"], res[("S2F 50K $199", True)]["HOLDOUT"]
    ok841 = j2[1] >= 5000 and h2[1] >= 3000 and j2[2] <= 5000
    print(f"\n  #836 at $99 with the rule: VALIDATE coin flip ${vf:,.0f}/yr -> {'still passes' if ok836 else 'FAILS'}")
    print(f"  #841 S2F at $199 with the rule -> {'still passes' if ok841 else 'FAILS'}")
    for lab in ("EOD 50K $99", "S2F 50K $199"):
        a, b = res[(lab, False)]["JUDGED"][1], res[(lab, True)]["JUDGED"][1]
        print(f"  {lab}: ${a:,.0f} -> ${b:,.0f}/yr ({b / a - 1:+.1%}) {'SUPERSEDE' if b < 0.95 * a else 'within 5%'}")
    f = M.all_trades()[M.FRIEND]
    for act in (False, True):
        r = M.pstats(M.series(scaled(f, EOD_RISK / 900), eod(99.0, act), None, "JUDGED"), "JUDGED")
        print(f"  friend's strategy, 1 EOD 50K $99 account, 2021-26, {'with' if act else 'without'} the rule: ${r[1]:,.0f}/yr")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
