"""CFDVERIFY V1-V3 (docs/PREREG_CFDVERIFY_20261217.md): independent day-by-day replay of the CFD book.

Written from the rules, not from the CFDDEEP code: it reads 1-minute bars (ict.data or any frame with ts/open/high/low/close),
builds one opening-drive trade per day, and walks each prop account trade by trade (fee, evaluation, funded, payouts,
breach -> buy again). Only the comparison step (V1) imports the CFDDEEP modules, to read their figures.

    VMODE=v1 uv run python -m scripts.cfdverify_replay_20261217     # replay vs CFDDEEP4 figures
    VMODE=v2 ...                                                    # coin flip, 200 runs, seed 1
    VMODE=v3 ...                                                    # 2010-06 .. 2015-12, never used
"""
from __future__ import annotations

import os

import numpy as np
import pandas as pd

K = 100_000
COST_PTS = 1.5      # round trip, NQ points
FX = 0.015          # off a positive yearly total
WIN = {"16-20": ("2016-01-01", "2021-01-01"), "21-23": ("2021-01-01", "2024-01-01"), "24-26": ("2024-01-01", "2026-10-29")}


def _ev(target, daily, dd, min_days=0):
    return dict(target=target, daily=daily, dd=dd, trail=False, lock=0.0, min_days=min_days)


def _fu(daily, dd, mode, split=.8, trail=False, lock=0.0, **kw):
    return dict(daily=daily, dd=dd, trail=trail, lock=lock, mode=mode, split=split, **kw)


# Firm rules as read in CFDDEEP4 (PropFirmMatch tables + official pages; see the prereg). (rules, leverage, cell, risk)
PROGRAMS = {
    "FundingPips 1-Step Flex": (dict(fee=666.0, evals=[_ev(.12, .03, .12)], funded=_fu(.03, .12, ("every", 14))),
                                20, ("OD0950", 20, 6, 955), .01),
    "Funded Squad 1-Step Lite": (dict(fee=729.0, evals=[_ev(.10, .03, .07)], funded=_fu(.03, .07, ("every", 14), split=.9)),
                                 20, ("OD0950", 20, 6, 955), .01),
    "Goat Premium 2-Step": (dict(fee=697.0, evals=[_ev(.10, .04, .10), _ev(.05, .04, .10)],
                                 funded=_fu(.04, .10, ("ondemand", 7, .005, .0), split=.85)), 10, ("OD0945", 30, 6, 955), .01),
    "Finotive 2-Phase Pro": (dict(fee=744.0, evals=[_ev(.075, .05, .10), _ev(.05, .05, .10)], funded=_fu(.05, .10, ("every", 7))),
                             20, ("OD0950", 20, 6, 955), .01),
    "TFW Rapid PRO": (dict(fee=1133.0, evals=[], funded=_fu(.03, .06, ("ondemand", 5, .005, .05), trail=True, lock=-.03,
                                                            min_pay=.01, caps=[5000.0, 5000.0], float_cap=.01)),
                      10, ("OD0935", 20, 4, 955), .0075),
}
BOOKS = {"$15K book": {"Funded Squad 1-Step Lite": 1, "TFW Rapid PRO": 1, "FundingPips 1-Step Flex": 3, "Goat Premium 2-Step": 1},
         "$20K book": {"Funded Squad 1-Step Lite": 1, "TFW Rapid PRO": 1, "FundingPips 1-Step Flex": 3, "Finotive 2-Phase Pro": 1}}
# CFDDEEP4 Part L list-fee figures ($/yr 16-20, 21-23, 24-26), docs/jx_runs/cfddeep4l_20261217.txt
REF = {"Funded Squad 1-Step Lite": (7600, 36836, 35753), "TFW Rapid PRO": (13213, 20795, 23253),
       "FundingPips 1-Step Flex": (11798, 34060, 37515), "Goat Premium 2-Step": (2044, 29589, 22731),
       "Finotive 2-Phase Pro": (7576, 32630, 32778)}
REF_BOOK = {"$15K book": (58250, 189400, 194283), "$20K book": (63782, 192441, 204329)}
ENTRY_MIN = {"OD0935": 575, "OD0945": 585, "OD0950": 590}


# ---------------------------------------------------------------- bars and daily trades
def nq_bars(lo="2015-01-01", hi="2026-10-29"):
    from ict import data as D
    b = D.load("1m")
    b = b[(b.ts >= pd.Timestamp(lo, tz="UTC")) & (b.ts < pd.Timestamp(hi, tz="UTC"))]
    return b[["ts", "open", "high", "low", "close", "trading_date", "minutes_from_midnight"]].reset_index(drop=True)


def day_setups(b, rule):
    """Per trading day: entry index, entry price, the post-entry bars up to the 15:55 bar, and the drive direction.
    Everything here is known at the entry bar's close except the post-entry bars, which only the exit uses."""
    tmin = ENTRY_MIN[rule]
    o, h, l, c = (b[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    mins = b.minutes_from_midnight.to_numpy()
    ts = b.ts.dt.tz_convert(None).to_numpy()
    td = pd.to_datetime(b.trading_date).to_numpy()
    cut = np.flatnonzero(td[1:] != td[:-1]) + 1
    starts, ends = np.r_[0, cut], np.r_[cut, len(b)]
    out = []
    for a, z in zip(starts, ends):
        m = mins[a:z]
        in_rth = np.flatnonzero((m >= 570) & (m <= 955))
        if not len(in_rth):
            continue
        first, last = a + in_rth[0], a + in_rth[-1]
        cand = np.flatnonzero((m >= tmin) & (m < 1080))
        if not len(cand):
            continue
        e = a + cand[0]
        if e >= last:
            continue
        drive = np.sign(c[e] - o[first])
        if drive == 0:
            continue
        out.append(dict(e=e, last=last, px=c[e], drive=int(drive), ent=ts[e], day=td[e]))
    return out, (h, l, c, ts)


def one_trade(s, arrs, d, S, k):
    """Walk the bars after entry: stop first if a bar touches both; else flat at the 15:55 close."""
    h, l, c, ts = arrs
    e, last, px = s["e"], s["last"], s["px"]
    stop, tgt = px - d * S, px + d * k * S
    hh, ll = h[e + 1:last + 1], l[e + 1:last + 1]
    hit_s = (ll <= stop) if d > 0 else (hh >= stop)
    hit_t = (hh >= tgt) if d > 0 else (ll <= tgt)
    js = np.argmax(hit_s) if hit_s.any() else 10**9
    jt = np.argmax(hit_t) if hit_t.any() else 10**9
    if js == jt == 10**9:
        j, xp = len(hh) - 1, c[last]
    elif js <= jt:
        j, xp = js, stop
    else:
        j, xp = jt, tgt
    win_h, win_l = hh[:j + 1].max(), ll[:j + 1].min()
    adverse = (px - win_l) if d > 0 else (win_h - px)
    favour = (win_h - px) if d > 0 else (px - win_l)
    if js <= jt and js < 10**9:
        adverse = min(adverse, S)
    return dict(ent=s["ent"], ex=ts[e + 1 + j], px=px, pts=(xp - px) * d, mae=max(adverse, 0.0), mfe=max(favour, 0.0))


def trades_for(setups, arrs, S, k, dirs=None):
    return [one_trade(s, arrs, s["drive"] if dirs is None else int(dirs[i]), S, k) for i, s in enumerate(setups)]


def size_trades(tr, lev, risk):
    """Micros ($2/pt): risk% of 100K over the stop, capped at leverage x 100K notional. Cost 1.5 pts round trip."""
    out = []
    for t in tr:
        S = t["S"]
        n = min(risk * K / (S * 2.0), lev * K / (t["px"] * 2.0))
        cost = n * 2.0 * COST_PTS
        out.append(dict(ent=t["ent"], ex=t["ex"], net=n * 2.0 * t["pts"] - cost, mae=n * 2.0 * t["mae"],
                        mfe=n * 2.0 * t["mfe"], cost=cost))
    return out


# ---------------------------------------------------------------- the prop account, trade by trade
class Account:
    def __init__(self, R):
        self.R = R
        self.phases = R["evals"] + [R["funded"]]
        self.reset()

    def reset(self):
        self.ph, self.bal, self.peak, self.locked, self.days, self.qd, self.npay, self.best, self.review = 0, 0., 0., False, 0, 0, 0, 0., None

    @property
    def funded(self):
        return self.ph == len(self.phases) - 1

    def floor(self, P):
        if not P["trail"]:
            return -P["dd"] * K
        if self.locked:
            return P["lock"] * K
        return max(-P["dd"] * K, self.peak - P["dd"] * K)

    def check_lock(self, P):
        if P["trail"] and self.peak - P["dd"] * K >= P["lock"] * K:
            self.locked = True


def run_program(trades, R, lo, hi):
    """-> ($/yr after FX, worst dip of cumulative cash, accounts bought, payouts, cash events)."""
    lo64, hi64 = np.datetime64(lo, "ns"), np.datetime64(hi, "ns")
    F = R["funded"]
    cash = [(lo64, -R["fee"])]
    a = Account(R)
    bought, paid = 1, 0

    def payout(when):
        nonlocal paid
        avail = a.bal
        caps = F.get("caps", [])
        amt = min(avail, caps[a.npay]) if a.npay < len(caps) else avail
        split = F.get("split_first", F["split"]) if a.npay == 0 else F["split"]
        cash.append((when, split * amt))
        if F.get("refund_n") and a.npay + 1 == F["refund_n"]:
            cash.append((when, R["fee"]))      # fee refunded with the n-th payout (once per funded account)
        paid += 1
        a.npay += 1
        a.bal -= avail                       # the whole balance leaves the account (conservative for capped payouts)
        a.qd, a.best, a.days = 0, 0., 0

    def reviews_until(now):
        while a.review is not None and a.review <= now:
            if (a.bal >= max(F.get("min_pay", 0.0) * K, 1e-9) and a.days >= F.get("min_days", 0)
                    and a.qd >= F.get("qd_need", 0) and (not F.get("cons") or a.best <= F["cons"] * a.bal)):
                payout(a.review)
            a.review = a.review + np.timedelta64(int(F["mode"][1]), "D")

    for t in trades:
        ent, ex = t["ent"], t["ex"]
        if ent < lo64 or ent >= hi64:
            continue
        P = a.phases[a.ph]
        if a.funded and F["mode"][0] == "every":
            reviews_until(ent)
            if a.review is None:
                a.review = ent + np.timedelta64(int(F["mode"][1]), "D")
        a.peak = max(a.peak, a.bal + t["mfe"])        # trailing floor sees the best open profit first (pessimistic)
        a.check_lock(P)
        breach = a.bal - t["mae"] <= a.floor(P) or t["mae"] >= P["daily"] * K
        if a.funded and F.get("float_cap") and t["mae"] + t["cost"] >= F["float_cap"] * K:
            breach = True
        if breach:
            cash.append((ex, -R["fee"]))
            bought += 1
            a.reset()
            continue
        nv = min(t["net"], P["day_cap"] * K) if P.get("day_cap") else t["net"]   # profit above a daily cap does not count
        a.bal += nv
        a.peak = max(a.peak, a.bal)
        a.check_lock(P)
        a.days += 1
        a.best = max(a.best, nv)
        if not a.funded:
            if a.bal >= P["target"] * K and a.days >= P["min_days"]:
                a.ph += 1
                a.bal, a.peak, a.locked, a.days, a.best = 0., 0., False, 0, 0.
            continue
        if F["mode"][0] == "every" and F.get("qd_need") and nv >= F["qd_pct"] * K:
            a.qd += 1
        if F["mode"][0] == "ondemand":
            _, need_days, day_pct, thr = F["mode"]
            if nv >= day_pct * K:
                a.qd += 1
            if a.qd >= need_days and a.bal >= max(thr, F.get("min_pay", 0.0)) * K:
                payout(ex)
    if a.funded and F["mode"][0] == "every":
        reviews_until(hi64)
    return summarise(cash, lo, hi) + (bought, paid, cash)


def summarise(cash, lo, hi):
    yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
    cash = sorted(cash, key=lambda x: x[0])
    s = np.r_[0.0, np.cumsum([v for _, v in cash])]
    dip = max(-float((s - np.maximum.accumulate(np.maximum(s, 0))).min()), 0.0)
    yr = s[-1] / yrs
    return (yr * (1 - FX) if yr > 0 else yr), dip


# ---------------------------------------------------------------- runs
def all_trades(b, dirs_by_rule=None):
    out, cache = {}, {}
    for n, (R, lev, (rule, S, k, flat), risk) in PROGRAMS.items():
        assert flat == 955
        if rule not in cache:
            cache[rule] = day_setups(b, rule)
        st, arrs = cache[rule]
        dirs = None if dirs_by_rule is None else dirs_by_rule(rule, st)
        tr = trades_for(st, arrs, S, k, dirs)
        for t in tr:
            t["S"] = S
        out[n] = size_trades(tr, lev, risk)
    return out, cache


def book_line(results, book, w):
    cash = []
    for n, m in BOOKS[book].items():
        cash += results[n][w][4] * m
    lo, hi = WINS_NOW[w]
    return summarise(cash, lo, hi)


WINS_NOW = dict(WIN)


def v1():
    b = nq_bars()
    trs, _ = all_trades(b)
    res = {n: {w: run_program(trs[n], PROGRAMS[n][0], lo, hi) for w, (lo, hi) in WIN.items()} for n in PROGRAMS}
    # reference: CFDDEEP buys/pays through its own code (comparison only)
    import scripts.cfddeep2_20261217 as D2
    import scripts.cfddeep3_20261217 as N
    import scripts.cfddeep4f_20261217 as F4
    import scripts.cfddeep4g_20261217 as G4
    import scripts.cfddeep_firms_20261217 as FF
    FF.FIRMS.update(N.NEW)
    FF.FIRMS.update(F4.NEWF)
    FF.FIRMS.update(G4.NEWG)
    D2.C.init()
    refname = {n: n + " 100K" for n in PROGRAMS}
    print("V1 independent replay vs CFDDEEP4 (per account, list fee, $/yr after split and FX). Pass: within max(2%, $300)"
          " and buys/pays within 0.5 a year.\n")
    ok_all = True
    for n in PROGRAMS:
        R, lev, cell, rk = PROGRAMS[n]
        ref = D2.detail(refname[n], cell, rk)
        print(f"== {n}  {cell[0]} S{cell[1]} k{cell[2]} risk {rk:.2%}")
        for i, w in enumerate(WIN):
            y, dip, bo, pa, _ = res[n][w]
            ry, rdip, rbo, rpa = ref[w]
            yrs = (pd.Timestamp(WIN[w][1]) - pd.Timestamp(WIN[w][0])).days / 365.25
            ok = abs(y - ry) <= max(.02 * abs(ry), 300) and abs(bo - rbo) / yrs <= .5 and abs(pa - rpa) / yrs <= .5
            ok_all &= ok
            print(f"  {w}: replay {y:>9,.0f} $/yr cash {dip:>6,.0f} buys {bo / yrs:4.1f}/yr pays {pa / yrs:4.1f}/yr | "
                  f"CFDDEEP {ry:>9,.0f} cash {rdip:>6,.0f} buys {rbo / yrs:4.1f} pays {rpa / yrs:4.1f} | published {REF[n][i]:>7,} "
                  f"-> {'match' if ok else 'MISMATCH'}")
    for bk in BOOKS:
        print(f"\n{bk}: " + " / ".join(f"{book_line(res, bk, w)[0]:,.0f}" for w in WIN)
              + f" $/yr (published " + " / ".join(f"{x:,}" for x in REF_BOOK[bk]) + f"), 2024-26 cash {book_line(res, bk, '24-26')[1]:,.0f}")
    print(f"\nV1 verdict: {'PASS (independent replay matches)' if ok_all else 'MISMATCH (see rows)'}")
    return res


def v2(runs=200, seed=1):
    b = nq_bars()
    real, cache = all_trades(b)
    resr = {n: {w: run_program(real[n], PROGRAMS[n][0], lo, hi) for w, (lo, hi) in WIN.items()} for n in PROGRAMS}
    # one coin per trading day, shared by every program (one random trader running the whole book)
    days = sorted({s["day"] for st, _ in cache.values() for s in st})
    rng = np.random.default_rng(seed)
    names = list(PROGRAMS)
    book_runs = {bk: {w: [] for w in WIN} for bk in BOOKS}
    prog_runs = {n: {w: [] for w in WIN} for n in names}
    # both directions per day are walked once; each run picks one by its coin (same exits as walking them again)
    both = {d: all_trades(b, lambda rule, st, d=d: [d] * len(st))[0] for d in (1, -1)}
    dayk = {n: [s["day"] for s in cache[PROGRAMS[n][2][0]][0]] for n in names}
    for r in range(runs):
        coin = dict(zip(days, np.where(rng.random(len(days)) < .5, 1, -1)))
        trs = {n: [both[coin[dk]][n][i] for i, dk in enumerate(dayk[n])] for n in names}
        res = {n: {w: run_program(trs[n], PROGRAMS[n][0], lo, hi) for w, (lo, hi) in WIN.items()} for n in names}
        for n in names:
            for w in WIN:
                prog_runs[n][w].append(res[n][w][0])
        for bk in BOOKS:
            for w in WIN:
                book_runs[bk][w].append(book_line(res, bk, w)[0])
    print(f"V2 coin flip: {runs} runs, seed {seed}, one random direction per day for the whole book; same entry time, stop,"
          " target, flat time, sizing and firm rules. $/yr after split and FX.\n")
    print(f"{'program':28s} " + "  ".join(f"{w:>34s}" for w in WIN))
    print(f"{'':28s} " + "  ".join(f"{'real':>9s} {'flip med':>9s} {'>0':>5s} {'pctile':>7s}" for _ in WIN))
    for n in names + list(BOOKS):
        cells = []
        for w in WIN:
            if n in BOOKS:
                y, arr = book_line(resr, n, w)[0], np.array(book_runs[n][w])
            else:
                y, arr = resr[n][w][0], np.array(prog_runs[n][w])
            cells.append(f"{y:>9,.0f} {np.median(arr):>9,.0f} {np.mean(arr > 0):>5.0%} {np.mean(arr < y):>7.0%}")
        print(f"{n:28s} " + "  ".join(cells))
    for bk in BOOKS:
        y = book_line(resr, bk, "24-26")[0]
        med = np.median(book_runs[bk]["24-26"])
        pct = np.mean(np.array(book_runs[bk]["24-26"]) < y)
        verdict = ("signal adds (real >= 90th pct)" if pct >= .9 else
                   "signal hurts: quote coin-flip median" if y < med else "structure carries it; signal not proven")
        print(f"\n{bk} 2024-26: real {y:,.0f}, coin-flip median {med:,.0f}, real at {pct:.0%} -> {verdict}")


def v3():
    global WINS_NOW
    lo, hi = os.environ.get("V3LO", "2010-06-07"), "2016-01-01"     # Addendum A: V3a uses V3LO=2013-01-01
    b = nq_bars(lo, "2016-01-01")
    trs, cache = all_trades(b)
    WINS_NOW = {"10-15": (lo, hi)}   # key kept for both V3 and V3a
    res = {n: {"10-15": run_program(trs[n], PROGRAMS[n][0], lo, hi)} for n in PROGRAMS}
    yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
    print(f"V3 {lo} .. 2015-12-31 (never used for any choice): NQ 1m, same frozen configs and rules. "
          f"Days with a trade: " + ", ".join(f"{r} {len(c[0])}" for r, c in cache.items()) + "\n")
    for n in PROGRAMS:
        y, dip, bo, pa, _ = res[n]["10-15"]
        print(f"  {n:28s} {y:>9,.0f} $/yr  cash {dip:>6,.0f}  buys {bo / yrs:4.1f}/yr  pays {pa / yrs:4.1f}/yr")
    for bk in BOOKS:
        y, dip = book_line(res, bk, "10-15")
        print(f"\n{bk}: {y:,.0f} $/yr, cash {dip:,.0f} -> {'KILL (< 0)' if y < 0 else 'survives (>= 0)'}")




def years():
    """Context only (not a test): book $/yr per calendar year 2013-2026 and the median 09:30-15:55 range in points."""
    global WINS_NOW
    b = nq_bars("2013-01-01", "2026-10-29")
    trs, _ = all_trades(b)
    rth = b[(b.minutes_from_midnight >= 570) & (b.minutes_from_midnight <= 955)]
    g = rth.groupby("trading_date")
    rng = (g.high.max() - g.low.min())
    px = g.close.last()
    yrs = pd.to_datetime(rng.index).year
    print("Context (not a test): $15K book by calendar year, with the median daily 09:30-15:55 range\n")
    print(f"{'year':6s} {'days':>5s} {'NQ':>7s} {'range pts':>9s} {'range %':>8s} {'20pt stop / range':>17s} {'$15K book $/yr':>15s}")
    for y in range(2013, 2027):
        lo, hi = f"{y}-01-01", (f"{y + 1}-01-01" if y < 2026 else "2026-10-29")
        WINS_NOW = {"y": (lo, hi)}
        res = {n: {"y": run_program(trs[n], PROGRAMS[n][0], lo, hi)} for n in PROGRAMS}
        m = yrs == y
        print(f"{y:<6d} {m.sum():>5d} {px[m].median():>7,.0f} {rng[m].median():>9.0f} {(rng[m] / px[m]).median():>8.2%} "
              f"{20 / rng[m].median():>17.0%} {book_line(res, '$15K book', 'y')[0]:>15,.0f}")


if __name__ == "__main__":
    {"v1": v1, "v2": v2, "v3": v3, "years": lambda: years()}[os.environ.get("VMODE", "v1")]()
