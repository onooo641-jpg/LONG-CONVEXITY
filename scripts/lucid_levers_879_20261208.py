"""#879 Lucid levers for the own streams: account size, live bonus, payout timing, price (docs/PREREG_879_LUCID_LEVERS_20261208.md).

    uv run python -m scripts.lucid_levers_879_20261208 | tee docs/jx_runs/lucid_levers_879_20261208.txt

Re-uses the #877 Part D pipeline unchanged (own streams after the anti-hedge filter against W at Topstep, #850 commission,
#843 move-to-live). Bigger sizes swap the rule objects of scripts/lucid_live_843_20261201 inside each worker.
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import pandas as pd

import scripts.profit_levers_877_20261208 as P877  # noqa: I001  (sets the AUDITW/#875 model flags first)
import scripts.friend_combo_875_20261203 as C875
import scripts.lucid_comm_850_20261202 as C850
import scripts.lucid_live_843_20261201 as L
from backtest.recycle import Policy
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import scaled

M, SP, T = P877.M, P877.SP, P877.T
FX, CROSSTRADE = P877.FX, P877.CROSSTRADE
WINS = ("SEARCH", "VALIDATE", "HOLDOUT", "JUDGED")
INF = float("inf")
SIZES = {   # target, MLL, eval max, funded ladder, min day, payout cap, live ladder, DLL, base price/reset, list price/reset, bonus
    50: (3000, 2000, 40, ((1000.0, 20), (2000.0, 30), (INF, 40)), 150, 2000, ((2000.0, 20), (4000.0, 30), (INF, 40)), 1200,
         (80.5, 80.0), (115.0, 90.0), (4000, 2000)),
    100: (6000, 3000, 60, ((1000.0, 30), (2000.0, 40), (3000.0, 50), (INF, 60)), 200, 2500,
          ((2000.0, 30), (4000.0, 40), (6000.0, 50), (INF, 60)), 1800, (195.0, 195.0), (279.0, 195.0), (6000, 3000)),
    150: (9000, 4500, 100, ((1000.0, 40), (2000.0, 50), (3000.0, 60), (4500.0, 80), (INF, 100)), 250, 3000,
          ((2000.0, 40), (4000.0, 50), (6000.0, 60), (9000.0, 80), (INF, 100)), 2700, (265.0, 265.0), (379.0, 265.0),
          (9000, 4500)),
}
VARIANTS = {"S50": (50, 1300), "S100a": (100, 1300), "S100b": (100, 1950), "S150a": (150, 1300), "S150b": (150, 2925)}
_OWN = None
_SEGS: list = []
_BASE = (L.RULES, L.FUNDED, L.LIVE, L.POLICY)


def set_size(size, price):
    tgt, mll, emax, fl, wdm, cap, ll, dll, base, lst, _ = SIZES[size]
    p, r = base if price == "base" else lst
    rules0, funded0, live0, _pol = _BASE
    if size == 50:
        L.RULES = dc.replace(rules0, one_time_price=p, reset=r)
        L.FUNDED, L.LIVE = funded0, live0
        return dll
    common = dict(profit_target=float(tgt), loss_limit=float(mll), funded_loss_limit=float(mll), mll_locks_at=float(mll + 100),
                  combine_max_contracts=emax, funded_ladder=fl, winning_day_min=float(wdm), payout_cap=float(cap))
    L.RULES = dc.replace(rules0, **common, one_time_price=p, reset=r)
    L.FUNDED = dc.replace(funded0, **common)
    L.LIVE = dc.replace(live0, loss_limit=float(mll), funded_loss_limit=float(mll), mll_locks_at=float(mll),
                        combine_max_contracts=emax, ladder=ll)
    return dll


_orig_live = L.live_phase


def _live_rec(t, start):
    e, d = _orig_live(t, start)
    _SEGS.append((t, start, e))
    return e, d


L.live_phase = _live_rec


def bonus(size, w):
    """Approximate repeatable live bonus (prereg): n-th bonus when cumulative live P&L >= n x target and >= 20n trade days;
    live ladder applied pro rata on cumulative P&L (payouts not deducted)."""
    tgt, pay = SIZES[size][10]
    ll = SIZES[size][6]
    lo, hi = M.WIN[w]
    tot = 0.0
    for t, start, end in _SEGS:
        x = t[t["entry_ts"] > start]
        if end is not None:
            x = x[x["entry_ts"] <= end]
        cum, n, days = 0.0, 0, set()
        for r in x.itertuples():
            cap = next(c for lim, c in ll if cum < lim)
            k = min(int(r.contracts), cap) / r.contracts if r.contracts else 0.0
            cum += float(r.net_pnl) * k
            days.add(r.trading_date)
            while cum >= (n + 1) * tgt and len(days) >= 20 * (n + 1):
                n += 1
                if pd.Timestamp(lo, tz="UTC") <= r.exit_ts <= pd.Timestamp(hi, tz="UTC") + pd.Timedelta(days=1):
                    tot += 0.9 * pay
    yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
    return tot / yrs


def job(args):
    v, price, policy, w = args
    size, risk = VARIANTS[v]
    dll = set_size(size, price)
    L.POLICY = Policy.IMMEDIATE if policy == "immediate" else Policy.LOCK_FIRST
    _SEGS.clear()
    st = [M.capped(M.window(C850.recost(scaled(t, risk / 900), "A"), w), dll) for t in _OWN.values()]
    rows, n_live, _ = L.plan(st, False, True, True)
    net, yr, cash = M.pstats(L.series(rows, w), w)
    b = bonus(size, w) if price == "base" and policy == "lock" else None
    return args, (P877.fx(yr) - CROSSTRADE, cash, n_live, b)


def main() -> int:
    global _OWN
    P877._BARS = C875._bars()
    own = T.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}, "through")
    friend = C875._book(P877._BARS, P877.STRATS["W"], 1300, False)
    filt, skipped = no_cross_hedge({**own, "friend": friend})
    _OWN = {k: v for k, v in filt.items() if k != "friend"}
    print("#879 Lucid levers, own streams on 5 LucidFlex accounts (#877 Part D pipeline; anti-hedge vs W at Topstep "
          f"skipped {skipped}); net $/yr after FX and CrossTrade\n")
    jobs = [(v, pr, "lock", w) for v in VARIANTS for pr in ("base", "list") for w in WINS]
    jobs += [("S50", "base", "immediate", w) for w in WINS]
    with mp.get_context("fork").Pool(2) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    for pr in ("base", "list"):
        print(f"Price: {pr}")
        for v in VARIANTS:
            size, risk = VARIANTS[v]
            print(f"  {v:<6} {size}K ${risk:>5,}: " + " | ".join(
                f"{w} ${R[(v, pr, 'lock', w)][0]:>7,.0f} (cash ${R[(v, pr, 'lock', w)][1]:>6,.0f}, live events "
                f"{R[(v, pr, 'lock', w)][2]})" for w in WINS), flush=True)
        print()
    print("Live bonus (information, approximate; base price): $/yr added if paid as read")
    for v in VARIANTS:
        print(f"  {v:<6}: " + " | ".join(f"{w} +${R[(v, 'base', 'lock', w)][3]:>6,.0f}" for w in WINS))
    print("\nPayout timing (information): S50 IMMEDIATE vs LOCK_FIRST")
    print("  " + " | ".join(f"{w} ${R[('S50', 'base', 'immediate', w)][0]:>7,.0f} vs ${R[('S50', 'base', 'lock', w)][0]:>7,.0f}"
                            for w in WINS))

    print("\nDecision (prereg): a bigger size replaces S50 only if SEARCH, VALIDATE >= S50 and HOLDOUT >= S50 at base price,"
          " cash <= $10,000")
    s50 = {w: R[("S50", "base", "lock", w)] for w in WINS}
    ok = {}
    for v in ("S100a", "S100b", "S150a", "S150b"):
        x = {w: R[(v, "base", "lock", w)] for w in WINS}
        good = all(x[w][0] >= s50[w][0] for w in ("SEARCH", "VALIDATE", "HOLDOUT")) and max(x[w][1] for w in WINS) <= 10000
        flip = R[(v, "list", "lock", "VALIDATE")][0] < R[("S50", "list", "lock", "VALIDATE")][0]
        ok[v] = good
        print(f"  {v}: {'qualifies' if good else 'no'}" + (" (price-dependent: list price reverses VALIDATE)" if good and flip else ""))
    for s in ("100", "150"):
        a, b = f"S{s}a", f"S{s}b"
        if ok[a] and ok[b]:
            better_b = all(R[(b, "base", "lock", w)][0] > R[(a, "base", "lock", w)][0] for w in ("SEARCH", "VALIDATE"))
            ok[a if better_b else b] = False
    winners = [v for v in ok if ok[v]]
    if winners:
        best = max(winners, key=lambda v: R[(v, "base", "lock", "VALIDATE")][0])
        print(f"  DECISION: ADOPT {best} for the Lucid half (forward log first; DLL Q26 and checkout price to confirm)")
    else:
        print("  DECISION: keep LucidFlex 50K at $1,300")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
