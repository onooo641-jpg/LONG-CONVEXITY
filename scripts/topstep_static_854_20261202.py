"""#854: #829's own streams on Topstep Static Combines (docs/PREREG_854_TOPSTEP_STATIC_OWN_20261202.md).

    uv run python -m scripts.topstep_static_854_20261202 | tee docs/jx_runs/topstep_static_854_20261202.txt
"""
from __future__ import annotations

import sys

import numpy as np

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from scripts.prop_search2_c2_20261126 import DLL_CAP_BASE, static_combine  # noqa: E402
from scripts.radar_price import MODELS, flip, scaled  # noqa: E402


def prep(t, risk):
    t = t.assign(net_pnl=np.maximum(t["net_pnl"].to_numpy(), -DLL_CAP_BASE))
    return scaled(t, risk / 900)


def main() -> int:
    book = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    ts = MODELS["topstep50"][0][1]
    print("#854 #829's own streams on Topstep Static Combines, 5 accounts, real-time loss limit\n")
    passed = []
    for size in (50, 100, 150):
        for path in ("Standard", "Consistency"):
            rules, risk = static_combine(ts, size, path)
            b = {k: prep(t, risk) for k, t in book.items()}
            j = M.pstats(sum(M.series(t, rules, None, "JUDGED") for t in b.values()), "JUDGED")
            h = M.pstats(sum(M.series(t, rules, None, "HOLDOUT") for t in b.values()), "HOLDOUT")
            rng = np.random.default_rng(1)
            nets = []
            for _ in range(200):
                tot = 0.0
                for t in b.values():
                    x = M.window(t, "VALIDATE")
                    g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
                    tot += float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), rules, None, "VALIDATE").iloc[-1])
                nets.append(tot)
            vf = float(np.median(nets)) / 3
            ok = j[1] >= 5000 and h[1] >= 3000 and j[2] <= 10_000 and vf > 0
            if ok:
                passed.append(f"{size}K {path}")
            print(f"  {size:>3}K {path:<11} risk ${risk:>5,.0f}: ${j[1]:>7,.0f}/yr (cash ${j[2]:>6,.0f}) | holdout ${h[1]:>7,.0f}/yr | "
                  f"VALIDATE coin flip ${vf:>7,.0f}/yr | {'PASS' if ok else 'fail'}", flush=True)
    print(f"\nVERDICT #854: {'PASS for ' + ', '.join(passed) if passed else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
