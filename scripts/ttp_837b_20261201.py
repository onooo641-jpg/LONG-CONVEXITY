"""#837 addendum A: TTP Futures Prime on the verified close-only drawdown: 5 streams vs 4 (no ASIA); friend's strategy.

    uv run python -m scripts.ttp_837b_20261201 | tee docs/jx_runs/ttp_837b_20261201.txt
"""
from __future__ import annotations

import dataclasses
import sys

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from scripts.radar_models import TTP_PRIME50  # noqa: E402

RULES = dataclasses.replace(TTP_PRIME50, realtime_mll=False, reset=79.0)   # verified: close-only drawdown; reset $79 (PROP_VERIFY)
if "--cap2000" in sys.argv:   # addendum B: accounts bought on or after 2 Dec 2026 (TTP page 836079)
    RULES = dataclasses.replace(RULES, payout_cap=2000.0)
if "--every7" in sys.argv:    # addendum C: one reward every 7 days (TTP page 836079)
    RULES = dataclasses.replace(RULES, payout_every_days=7)


def comm_main() -> int:
    """Addendum D: commission sensitivity, 5 streams."""
    f = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    print("#837 addendum D: TTP Prime 50K, own streams, commission per micro round trip (addendum C rules)\n")
    for c in (1.00, 1.24, 1.50, 2.00):
        g = {k: t.assign(net_pnl=t["gross_pnl"] - c * t["contracts"]) for k, t in f.items()}
        out = []
        for w in ("JUDGED", "HOLDOUT"):
            net, py, cash = M.pstats(sum(M.series(t, RULES, None, w) for t in g.values()), w)
            out.append(f"{w} ${py:>7,.0f}/yr (cash ${cash:>6,.0f})")
        print(f"  ${c:.2f}/micro: " + " | ".join(out), flush=True)
    return 0


def main() -> int:
    if "--comm" in sys.argv:
        return comm_main()
    f = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    print("#837 addendum A: TTP Futures Prime 50K, close-only drawdown (verified), $99 / reset $79"
          + (", payout cap $2,000 (addendum B)" if "--cap2000" in sys.argv else "")
          + (", one reward per 7 days (addendum C)" if "--every7" in sys.argv else "") + "\n")
    for lab, names in (("5 streams", list(f)), ("4 streams (no ASIA)", [a for a in f if "ASIA" not in a])):
        for w in ("JUDGED", "HOLDOUT"):
            net, py, cash = M.pstats(sum(M.series(f[a], RULES, None, w) for a in names), w)
            print(f"  {lab:<20} {w:<8} ${py:>7,.0f}/yr | cash on hand ${cash:>7,.0f}", flush=True)
    real, dip, fmed, fpos = M.single(M.all_trades()[M.FRIEND], RULES, None)
    print(f"\n  friend's strategy, 1 account, 2016-26: real ${real:,.0f} (${real / 10.83:,.0f}/yr) | coin flip ${fmed:,.0f} ({fpos:.0%}) | dip ${dip:,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
