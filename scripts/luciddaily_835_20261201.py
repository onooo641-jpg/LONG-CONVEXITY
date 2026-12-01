"""#835: #829's five streams on LucidDaily at 1.5R (docs/PREREG_835_LUCIDDAILY_STREAMS_20261201.md).

    uv run python -m scripts.luciddaily_835_20261201 | tee docs/jx_runs/luciddaily_835_20261201.txt
"""
from __future__ import annotations

import contextlib
import io
import sys

import numpy as np
import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from backtest.engine import simulate  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402
from scripts.radar_price import flip  # noqa: E402
from strategies.session_orb import SessionORBConfig, generate_orders  # noqa: E402

with contextlib.redirect_stdout(io.StringIO()):
    from scripts.marketmix_corrected_20261126 import LD

LDR = M.R(LD, api_monthly=0.0)
STREAMS = [("NQ", "ASIA", 30), ("NQ", "LONDON", 30), ("NQ", "NY", 15), ("ES", "NY", 15), ("ES", "LONDON", 30)]
CACHE = M.CACHE.parent / "own835"


def build():
    CACHE.mkdir(parents=True, exist_ok=True)
    out = {}
    for mk in ("NQ", "ES"):
        need = [(s, L) for m, s, L in STREAMS if m == mk and not (CACHE / f"{mk}_{s}_{L}.parquet").exists()]
        if need:
            b, c = SP.bars(mk), SP.cfg_for(mk)
            lo, hi = SP.MARKETS[mk]
            for s, L in need:
                o = generate_orders(b, SessionORBConfig(session=s, range_minutes=L, target_r=1.5, min_range=lo, max_range=hi))
                M._filled(simulate(o, b, c)).to_parquet(CACHE / f"{mk}_{s}_{L}.parquet", index=False)
                print(f"  built {mk} {s} {L}m 1.5R", flush=True)
    for mk, s, L in STREAMS:
        out[f"{mk}:{s}"] = pd.read_parquet(CACHE / f"{mk}_{s}_{L}.parquet")
    return out


def main() -> int:
    raw = build()
    f, sk = no_cross_hedge(raw)
    print("#835 #829's streams at 1.5R on LucidDaily $85.40 (50% evaluation consistency); anti-hedge skipped "
          + ", ".join(f"{a} {n}" for a, n in sk.items()) + "\n")
    res = {}
    for w in ("JUDGED", "HOLDOUT", "VALIDATE"):
        res[w] = M.pstats(sum(M.series(f[a], LDR, None, w) for a in f), w)
        print(f"  {w:<8} ${res[w][1]:>7,.0f}/yr | cash on hand ${res[w][2]:>7,.0f}")
    rng = np.random.default_rng(1)
    nets = []
    for _ in range(200):
        tot = 0.0
        for t in f.values():
            x = M.window(t, "VALIDATE")
            g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
            tot += float(M.series(flip(x, g, c, rng.choice([-1, 1], len(x))), LDR, None, "VALIDATE").iloc[-1])
        nets.append(tot)
    vflip = float(np.median(nets))
    print(f"  VALIDATE coin-flip portfolio median ${vflip:,.0f} (${vflip / 3:,.0f}/yr)")
    base = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    LR, LDL = M.PRODUCTS["Lucid"]
    for w in ("JUDGED", "HOLDOUT"):
        s10 = sum(M.series(base[a], LR, LDL, w) for a in base) + sum(M.series(f[a], LDR, None, w) for a in f)
        n10 = M.pstats(s10, w)
        print(f"  (information) 10 accounts #829 LucidFlex + #835 LucidDaily, {w}: ${n10[1]:,.0f}/yr, cash on hand ${n10[2]:,.0f}")
    checks = {"net >= $8K/yr": res["JUDGED"][1] >= 8000, "holdout > 0": res["HOLDOUT"][0] > 0, "cash <= $10K": res["JUDGED"][2] <= 10_000,
              "validate coin flip > 0": vflip > 0}
    print("\nPASS checks (replay spot-check separate): " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #835 {'PROVISIONAL PASS (spot-check replay next; usable only if Lucid counts the cap per product)' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
