"""#882 Earn2Trade Access 50K priced as if bots were allowed (docs/PREREG_882_UNCLEAR_FIRMS_VALUE_20261208.md).
#879 S50 book (own #829 streams, $1,300, #850 commission, anti-hedge vs W) on 3 Access accounts, no DLL cap.
Top 3 streams ranked on SEARCH only. No move-to-live trigger (LiveSim continues).

    uv run python -m scripts.e2t_access_882_20261208 | tee docs/jx_runs/e2t_access_882_20261208.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import scripts.lucid_levers_879_20261208 as P879  # noqa: I001  (sets the #877 model flags first)
import scripts.lucid_live_843_20261201 as L
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import scaled

P877, C850, C875, M, SP, T = P879.P877, P879.C850, P879.C875, P879.M, P879.SP, P879.T
L.live_phase = P879._orig_live
WINS = ("SEARCH", "VALIDATE", "HOLDOUT", "JUDGED")
_ST: dict = {}


def rules(cap, price, life):
    p, r = {"list": (165.0, 160.0), "promo": (99.0, 94.0)}[price]
    e = dc.replace(L.RULES, one_time_price=p, reset=r, realtime_mll=True, realtime_eval=True, payout_cap=float(cap),
                   payout_min=250.0, max_payouts_per_xfa=(3 if life == "end3" else None), funded_ladder=None,
                   combine_max_days=60, combine_max_contracts=40)
    f = dc.replace(e, instant_funded=True, one_time_price=0.0, reset=0.0, activation=0.0, monthly=0.0, api_monthly=0.0)
    return e, f


def job(args):
    keys, cap, price, life, w = args
    L.RULES, L.FUNDED = rules(cap, price, life)
    st = [M.window(_ST[k], w) for k in keys]
    rows, _, _ = L.plan(st, False, False, False)
    net, yr, cash = M.pstats(L.series(rows, w), w)
    return args, (P877.fx(yr), cash)


def main() -> int:
    P877._BARS = C875._bars()
    own = T.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}, "through")
    friend = C875._book(P877._BARS, P877.STRATS["W"], 1300, False)
    filt, skipped = no_cross_hedge({**own, "friend": friend})
    _ST.update({k: C850.recost(scaled(t, 1300 / 900), "A") for k, t in filt.items() if k != "friend"})
    print("#882 Earn2Trade Access 50K, priced AS IF bots were allowed (own #829 streams at $1,300, no DLL cap, real-time "
          f"floor); anti-hedge skipped {skipped}\nnet $/yr after FX (CrossTrade already paid for Lucid)\n")
    with mp.get_context("fork").Pool(3) as pool:
        rank = dict(pool.map(job, [((k,), 1000, "list", "stay", "SEARCH") for k in _ST], chunksize=1))
        order = sorted(_ST, key=lambda k: -rank[((k,), 1000, "list", "stay", "SEARCH")][0])
        print("One account per stream, SEARCH 2016-20 (ranking only): " + ", ".join(
            f"{k} ${rank[((k,), 1000, 'list', 'stay', 'SEARCH')][0]:,.0f}" for k in order))
        top = tuple(order[:3])
        print(f"Top 3 by SEARCH: {', '.join(top)}\n")
        cases = [(1000, "list", "stay"), (1250, "list", "stay"), (1000, "promo", "stay"), (1000, "list", "end3")]
        R = dict(pool.map(job, [(top, *c, w) for c in cases for w in WINS], chunksize=1))
    for c in cases:
        print(f"  cap ${c[0]:,} {c[1]:<5} {c[2]:<5}: " + " | ".join(
            f"{w} ${R[(top, *c, w)][0]:>7,.0f} (cash ${R[(top, *c, w)][1]:>6,.0f})" for w in WINS))
    b = {w: R[(top, 1000, "list", "stay", w)] for w in WINS}
    ok = b["JUDGED"][0] >= 5000 and b["HOLDOUT"][0] >= 3000 and max(v[1] for v in b.values()) <= 10000
    print(f"\nPass bar (low cap, list price): JUDGED >= $5,000, HOLDOUT >= $3,000, cash <= $10,000 -> {'PASS' if ok else 'FAIL'}")
    print("  " + ("one batched question to Jx (bot policy)" if ok else "dropped, no email"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
