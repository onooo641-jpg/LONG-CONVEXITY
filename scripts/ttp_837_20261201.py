"""#837: #829 streams on TTP Futures Prime 50K (docs/PREREG_837_TTP_PRIME_STREAMS_20261201.md).

    uv run python -m scripts.ttp_837_20261201 | tee docs/jx_runs/ttp_837_20261201.txt
"""
from __future__ import annotations

import dataclasses
import sys

import numpy as np

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from scripts.radar_models import TTP_PRIME50 as DT_EOD50  # noqa: E402
from scripts.radar_price import flip  # noqa: E402


def main() -> int:
    f = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    print("#837 #829 five streams on TTP Futures Prime 50K (one account each)\n")
    verdict = None
    for price in (99.0,):
        for rt in (True, False):
            rules = dataclasses.replace(DT_EOD50, one_time_price=price, reset=price, realtime_mll=rt)
            res = {w: M.pstats(sum(M.series(t, rules, None, w) for t in f.values()), w) for w in ("JUDGED", "HOLDOUT")}
            rng = np.random.default_rng(1)
            nets = []
            for _ in range(200):
                tot = 0.0
                for t in f.values():
                    x = M.window(t, "VALIDATE")
                    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
                    tot += float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), rules, None, "VALIDATE").iloc[-1])
                nets.append(tot)
            vf = float(np.median(nets)) / 3
            ok = res["JUDGED"][1] >= 8000 and res["HOLDOUT"][0] > 0 and res["JUDGED"][2] <= 10_000 and vf > 0
            print(f"  ${price:.0f}, {'real-time' if rt else 'EOD-only '}: 2021-26 ${res['JUDGED'][1]:>7,.0f}/yr (cash ${res['JUDGED'][2]:>6,.0f}) | "
                  f"holdout ${res['HOLDOUT'][1]:>7,.0f}/yr | VALIDATE coin flip ${vf:>7,.0f}/yr | {'passes' if ok else 'fails'}", flush=True)
            if rt:
                verdict = ok
    print(f"\nVERDICT #837 (judged real-time): {'PASS' if verdict else 'FAIL (see other corners)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
