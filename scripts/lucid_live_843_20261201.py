"""#843: Lucid's move-to-live event for the 5-account plans (docs/PREREG_843_LUCID_MOVE_LIVE_20261201.md).

Pieces as #839b (exact recycle() runs per phase), plus a global event: the first 5th payout on any funded account moves
every funded account with >= 1 payout live and closes all other accounts (reserves included); sim restarts 14 days after
the last live account ends. Validation: with the trigger off, the chains equal #839b's.

    uv run python -m scripts.lucid_live_843_20261201 | tee docs/jx_runs/lucid_live_843_20261201.txt
"""
from __future__ import annotations

import sys

import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.p5_through_829_20261201 as T  # noqa: E402
import scripts.reserve_839_20261201 as R9  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from backtest.engine import simulate  # noqa: E402
from backtest.recycle import Policy, recycle  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402
from strategies.session_orb import SessionORBConfig, generate_orders  # noqa: E402

BASE, DLL = M.PRODUCTS["Lucid"]
RULES = M.R(BASE, funded_ladder=((1000.0, 20), (2000.0, 30), (float("inf"), 40)))          # #842
FUNDED = M.R(RULES, instant_funded=True, one_time_price=0.0, reset=0.0, activation=0.0, monthly=0.0, api_monthly=0.0)
LIVE = M.R(FUNDED, funded_ladder=None, ladder=((2000.0, 20), (4000.0, 30), (float("inf"), 40)), funded_loss_limit=2000.0,
           mll_locks_at=2000.0, lock_level=100.0, winning_days_required=0, winning_day_min=0.0, payout_share=0.5,
           payout_cap=float("inf"), payout_min=500.0, max_payouts_per_xfa=None, profit_split=0.9, combine_consistency=None,
           consistency_target=None, realtime_mll=False, daily_loss_limit=None)
COOLDOWN = pd.Timedelta(days=14)
#: Payout timing on sim funded accounts (#852 may set IMMEDIATE); live accounts always LOCK_FIRST.
POLICY = Policy.LOCK_FIRST


def _after(t, ts):
    return t[t["entry_ts"] > ts].reset_index(drop=True) if ts is not None else t


def _tl(t, rules):
    if t.empty:
        return pd.DataFrame(columns=["ts", "event", "delta"])
    pol = POLICY if rules is FUNDED else Policy.LOCK_FIRST
    tl = pd.DataFrame(recycle(t, rules, policy=pol)["timeline"])
    if tl.empty:
        return pd.DataFrame(columns=["ts", "event", "delta"])
    tl = tl.sort_values("ts", kind="mergesort").reset_index(drop=True)
    net = tl["cash"] - tl["cost"]
    tl["delta"] = net.diff().fillna(net)
    return tl[["ts", "event", "delta"]]


def _until(tl, events):
    hit = tl.index[tl["event"].isin(events)]
    if len(hit) == 0:
        return None, tl
    return tl.loc[hit[0], "ts"], tl.loc[: hit[0]]


def eval_phase(t, start):
    return _until(_tl(_after(t, start), RULES), ["passed"])


def funded_phase(t, start):
    end, rows = _until(_tl(_after(t, start), FUNDED), ["funded_bust", "xfa_complete"])
    ev = rows.loc[rows.index[-1], "event"] if end is not None else None
    return end, ev, rows


def live_phase(t, start):
    return _until(_tl(_after(t, start), LIVE), ["funded_bust"])


def chain(t, start, reserve):
    """One slot from `start`: rows [(ts, event, delta)] and funded segments [(start, end, end_event, payout_ts list)]."""
    rows, segs = [], []
    p, d = eval_phase(t, start)
    rows.append(d)
    a = p
    while a is not None:
        e, ev, d = funded_phase(t, a)
        rows.append(d)
        segs.append((a, e, ev, list(d.loc[d["event"] == "payout", "ts"])))
        if not reserve:
            if e is None:
                break
            p, d = eval_phase(t, e)
            rows.append(d)
            a = p
            continue
        r, d = eval_phase(t, a)
        rows.append(d)
        if r is not None and e is not None and r <= e:
            a = e
        else:
            if e is None:
                break
            a = r
    rows = [x for x in rows if len(x)]
    return (pd.concat(rows, ignore_index=True) if rows else pd.DataFrame(columns=["ts", "event", "delta"])), segs


def plan(streams, reserve, trigger=True, live_income=True):
    out, S, n_events, paused = [], None, 0, 0.0
    while True:
        ch = [chain(t, S, reserve) for t in streams]
        Ts = [s[1] for _, segs in ch for s in segs if s[2] == "xfa_complete"]
        if not trigger or not Ts:
            out += [r for r, _ in ch]
            break
        Tt = min(Ts)
        n_events += 1
        out += [r[r["ts"] <= Tt] for r, _ in ch]
        ends = []
        for t, (_, segs) in zip(streams, ch):
            if any(s[0] <= Tt and (s[1] is None or s[1] >= Tt) and any(x <= Tt for x in s[3]) for s in segs):
                if not live_income:
                    ends.append(Tt)
                    continue
                e, d = live_phase(t, Tt)
                out.append(d)
                ends.append(e)
        if any(e is None for e in ends):
            break
        S = max(ends) + COOLDOWN
        paused += (S - Tt).total_seconds() / 86400
    rows = pd.concat([x for x in out if len(x)], ignore_index=True)
    return rows, n_events, paused


def series(rows, w):
    lo, hi = M.WIN[w]
    s = pd.Series(rows["delta"].to_numpy(), index=pd.DatetimeIndex(rows["ts"])).sort_index()
    days = pd.date_range(lo, hi, freq="D", tz="UTC")
    return s.groupby(s.index.floor("D")).sum().reindex(days, fill_value=0.0).cumsum()


def nq3(bars):
    out = {}
    for mk, s, L in P.ACCTS:
        if mk != "NQ":
            continue
        o = generate_orders(bars["NQ"], SessionORBConfig(session=s, range_minutes=L, target_r=1.25))
        out[f"NQ:{s}"] = M._filled(simulate(o, bars["NQ"], SP.cfg_for("NQ")))
    return no_cross_hedge(out)[0]


def friend_main() -> int:
    """Addendum A: the friend's strategy on 5 LucidFlex 50K accounts (Plan E's Lucid half)."""
    friend = M.all_trades()[M.FRIEND]
    print("#843 addendum A: friend's strategy, 5 LucidFlex 50K accounts (copies), #842 scaling plan\n")
    out = {}
    for lab, trig, inc in (("before (no event)", False, True), ("A: move live (judged)", True, True),
                           ("B: decline live (info)", True, False)):
        for w in ("JUDGED", "HOLDOUT"):
            x = M.capped(M.window(friend, w), DLL)
            rows, n, paused = plan([x] * 5, False, trig, inc)
            net, py, cash = M.pstats(series(rows, w), w)
            out[(lab, w)] = py
            print(f"  {lab:<24} {w:<7} ${py:>7,.0f}/yr, cash ${cash:>6,.0f}, events {n}, paused {paused:>5.0f} days", flush=True)
    b, a = out[("before (no event)", "JUDGED")], out[("A: move live (judged)", "JUDGED")]
    print(f"\n  A vs before: {a / b - 1:+.1%}; A vs old Plan E Lucid share $29,282/yr: {a / 29282 - 1:+.1%} "
          f"{'SUPERSEDE' if a < 0.95 * 29282 else 'within 5%'}")
    return 0


def delay_main() -> int:
    """Addendum B: entries 1 and 2 minutes late, variant A, touch fills."""
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    print("#843 addendum B: late entries under the move-live model (#842 ladder), 5 accounts, touch fills\n")
    for d in (0, 1, 2):
        book = P.book(bars, delay=d)
        out = []
        for w in ("JUDGED", "HOLDOUT"):
            st = [M.capped(M.window(t, w), DLL) for t in book.values()]
            rows, n, _ = plan(st, False, True, True)
            net, py, cash = M.pstats(series(rows, w), w)
            out.append(f"{w} ${py:>7,.0f}/yr (cash ${cash:>6,.0f}, events {n})")
        print(f"  {d} min late: " + " | ".join(out), flush=True)
    return 0


def main() -> int:
    if "--friend" in sys.argv:
        return friend_main()
    if "--delay" in sys.argv:
        return delay_main()
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    books = {"touch": P.book(bars), "through": T.book(bars, "through")}
    print("#843 Lucid move-to-live event, 5 LucidFlex 50K accounts (#829 streams; #842 scaling plan)\n")
    # validation: trigger off == #839b pieces
    R9.RULES, R9.FUNDED = RULES, FUNDED
    ok = True
    for w in ("JUDGED", "HOLDOUT"):
        st = [M.capped(M.window(t, w), DLL) for t in books["touch"].values()]
        for res in (False, True):
            a = sum(float(series(plan([x], res, trigger=False)[0], w).iloc[-1]) for x in st)
            b = sum(float(R9.series(R9.slot(x, res), w).iloc[-1]) for x in st)
            ok &= abs(a - b) < 1.0
            print(f"  validation {w:<7} reserve={res!s:<5}: trigger off ${a:,.0f} vs #839b pieces ${b:,.0f}")
    print(f"  validation {'OK' if ok else 'FAILED'}\n")
    res = {}
    for fill, book in books.items():
        for reserve in (False, True):
            for lab, trig, inc in (("before (no event)", False, True), ("A: move live (judged)", True, True),
                                   ("B: decline live (info)", True, False)):
                for w in ("JUDGED", "HOLDOUT"):
                    st = [M.capped(M.window(t, w), DLL) for t in book.values()]
                    rows, n, paused = plan(st, reserve, trig, inc)
                    s = series(rows, w)
                    net, py, cash = M.pstats(s, w)
                    res[(fill, reserve, lab, w)] = (py, cash)
                    print(f"  {fill:<7} {'reserves' if reserve else 'no reserve':<10} {lab:<24} {w:<7} ${py:>7,.0f}/yr, cash ${cash:>6,.0f}, "
                          f"events {n}, paused {paused:>5.0f} days", flush=True)
    nq = nq3(bars)
    st = [M.capped(M.window(t, "JUDGED"), DLL) for t in nq.values()]
    rows, n, _ = plan(st, False, True, True)
    nq_py = M.pstats(series(rows, "JUDGED"), "JUDGED")[1]
    print(f"\n  #828 three NQ accounts under A, 2021-26: ${nq_py:,.0f}/yr (events {n})")
    print("\nRe-judging (judged = variant A):")
    for fill in books:
        b0, a0 = res[(fill, False, "before (no event)", "JUDGED")][0], res[(fill, False, "A: move live (judged)", "JUDGED")]
        b1, a1 = res[(fill, True, "before (no event)", "JUDGED")][0], res[(fill, True, "A: move live (judged)", "JUDGED")]
        h0, h1 = res[(fill, False, "A: move live (judged)", "HOLDOUT")][0], res[(fill, True, "A: move live (judged)", "HOLDOUT")][0]
        print(f"  {fill}: #829 P5 ${b0:,.0f} -> ${a0[0]:,.0f}/yr ({a0[0] / b0 - 1:+.1%}) {'SUPERSEDE' if a0[0] < 0.95 * b0 else 'within 5%'}; "
              f"cash ${a0[1]:,.0f} {'ok' if a0[1] <= 10_000 else 'FAILS'}; vs #828 3 accounts +${a0[0] - nq_py:,.0f} "
              f"{'ok' if a0[0] - nq_py >= 2000 else 'FAILS'}")
        print(f"  {fill}: #839b ${b1:,.0f} -> ${a1[0]:,.0f}/yr ({a1[0] / b1 - 1:+.1%}) {'SUPERSEDE' if a1[0] < 0.95 * b1 else 'within 5%'}; "
              f">= 1.2 x no reserve {'yes' if a1[0] >= 1.2 * a0[0] else 'NO'} ({a1[0] / a0[0]:.2f}x); holdout {'yes' if h1 > h0 else 'NO'}; "
              f"cash {'ok' if a1[1] <= 10_000 else 'FAILS'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
