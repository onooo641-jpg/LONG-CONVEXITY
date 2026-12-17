"""CFDDEEP4 Part L (docs/PREREG_CFDDEEP4_20261217.md, Part L + Addendum C): setup levers on the PASS book.
1. promo fees (PropFirmMatch discount price, render cfd53), per program, sensitivity only;
2. account size 50K / 100K / 200K at PFM list prices;
3. combinations holding up to 3 (FTMO, FundingPips) or 2 (others, cap unknown) accounts of one program, <= 6 in total.

    uv run python -m scripts.cfddeep4l_20261217 | tee docs/jx_runs/cfddeep4l_20261217.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

import scripts.cfddeep2_20261217 as D2
import scripts.cfddeep2_union_20261217 as U
import scripts.cfddeep3_20261217 as N
import scripts.cfddeep4f_20261217 as F
import scripts.cfddeep_firms_20261217 as FF

WIN = D2.WIN
E = 1.10
H = 1.2  # Hola EA add-on assumption
# Part F passes (cfddeep4f output): program -> (cell, risk)
PF: dict = {}
BOOK = {**U.P, **PF}

# PFM discount price on 2026-12-17 (None = no discount shown -> list fee kept)
PROMO = {
    "FTMO 1-Step 100K": 399 * E, "Ment 1-Step Static 100K": 712.50, "WSFunded Rapid 100K": 238.05, "CTI 1-Step 100K": 381.65,
    "CTI 2-Step 100K": 466.65, "FXIFY 2-Phase Classic 100K": 356.85, "Goat 1-Step 100K": 186.00, "Goat 2-Step GOAT 100K": 234.45,
    "Tradeify FX Classic 100K": 457.50, "Atmos Standard 2-Step 100K": 384.30, "Atmos Instant 100K": 454.30,
    "Hola Prime 1-Step Prime 100K (+EA add-on assumed 20%)": 494.10 * H, "Hola Prime 2-Step Prime 100K (+EA add-on assumed 20%)": 467.10 * H,
    "Hola Prime 2-Step Lite 100K (+EA add-on assumed 20%)": 359.10 * H,
    "FXIFY 1-Phase 100K": 356.85, "FXIFY 1-Phase Static 100K": 428.35, "FXIFY Lightning 100K": 259.35, "FXIFY Pro 2-Step 100K": 389.35,
    "FXIFY Trailing 2-Step 100K": 356.85, "Goat Premium 2-Step 100K": 313.50, "Goat HERO Instant 100K": 295.50, "Goat Blitz 1-Step 100K": 296.10,
    "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)": 359.10 * H, "Hola Prime 2-Step Fly 100K (+EA add-on assumed 20%)": 269.10 * H,
    "WSFunded Classic 2-Phase 100K": 253.35, "WSFunded Ultra 2-Phase 100K": 238.05, "WSFunded Instant Pro 100K": 224.55,
    "Tradeify FX Direct 100K": 499.50,
}
# PFM list price by size (50K, 100K, 200K; None = not listed)
SIZES = {
    "FTMO 1-Step 100K": (319 * E, 499 * E, 999 * E), "FundingPips 2-Step Std 100K": (349, 652, None),
    "Ment 1-Step Static 100K": (450, 750, 1500), "WSFunded Rapid 100K": (299, 529, None), "CTI 1-Step 100K": (299, 449, None),
    "CTI 2-Step 100K": (329, 549, None), "FXIFY 2-Phase Classic 100K": (379, 549, None), "Goat 1-Step 100K": (246.67, 413.33, 746.67),
    "Goat 2-Step GOAT 100K": (346, 521, None), "Tradeify FX Classic 100K": (419, 915, None), "Atmos Standard 2-Step 100K": (329, 549, 989),
    "Atmos Instant 100K": (374, 649, None), "Hola Prime 1-Step Prime 100K (+EA add-on assumed 20%)": (329 * H, 549 * H, 1109 * H),
    "Hola Prime 2-Step Prime 100K (+EA add-on assumed 20%)": (309 * H, 519 * H, 1039 * H),
    "Hola Prime 2-Step Lite 100K (+EA add-on assumed 20%)": (239 * H, 399 * H, None),
}
CAP3 = ("FTMO", "FundingPips")
BUDGETS = (5000, 10000, 15000, 20000, 30000)
SEL = ("16-20", "21-23")


def with_rules(n, **chg):
    rules, lev, cap, note = FF.FIRMS[n]
    FF.FIRMS[n] = (dict(rules, **chg), lev, cap, note)
    try:
        cell, rk = BOOK[n]
        return D2.detail(n, cell, rk, events=True)
    finally:
        FF.FIRMS[n] = (rules, lev, cap, note)


def fmt(d):
    return " / ".join(f"{d[w][0]:,.0f}" for w in WIN) + f", cash {d['24-26'][1]:,.0f}"


def multisets(m, caps, tot):
    out = []

    def rec(i, cur, left):
        if i == m:
            if sum(cur):
                out.append(tuple(cur))
            return
        for c in range(0, min(caps[i], left) + 1):
            cur.append(c)
            rec(i + 1, cur, left - c)
            cur.pop()
    rec(0, [], tot)
    return np.array(out, dtype=np.float32)


def daily(evs, lo, hi):
    idx = pd.date_range(pd.Timestamp(lo), pd.Timestamp(hi), freq="D")
    s = pd.Series(0.0, index=idx)
    if evs:
        e = pd.Series([a for _, a in evs], index=pd.DatetimeIndex([pd.Timestamp(t).tz_localize(None) if pd.Timestamp(t).tzinfo
                                                                   else pd.Timestamp(t) for t, _ in evs]).normalize())
        s = s.add(e.groupby(level=0).sum(), fill_value=0.0)
    return s.values.astype(np.float32)


def screen(M, mats, w):
    lo, hi = WIN[w]
    yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
    A = mats[w]
    yr, dip = np.empty(len(M)), np.empty(len(M))
    for a in range(0, len(M), 20000):
        P = np.cumsum(M[a:a + 20000] @ A, axis=1)
        pk = np.maximum.accumulate(np.maximum(P, 0), axis=1)
        dip[a:a + 20000] = np.maximum((pk - P).max(axis=1), 0)
        yr[a:a + 20000] = P[:, -1] / yrs
    return yr, dip


def combos(book, names, caps, label):
    M = multisets(len(names), caps, 6)
    mats = {w: np.stack([daily(book[n][w][4], *WIN[w]) for n in names]) for w in WIN}
    sc = {w: screen(M, mats, w) for w in SEL}
    fit = sc["16-20"][0] + sc["21-23"][0]
    print(f"\n== {label}: {len(M):,} multisets of {len(names)} programs (<= 6 accounts); chosen on 2016-23, 2024-26 read once")
    for bud in BUDGETS:
        ok = (sc["16-20"][0] >= 0) & (sc["21-23"][0] >= 0) & (np.maximum(sc["16-20"][1], sc["21-23"][1]) <= bud * 1.05)
        cand = np.where(ok)[0]
        cand = cand[np.argsort(-fit[cand])][:30]
        best = None
        for i in cand:
            sub = [(names[j], int(c)) for j, c in enumerate(M[i]) if c]
            st = {w: D2.combo_line([book[n][w][4] for n, c in sub for _ in range(c)], *WIN[w]) for w in WIN}
            if st["16-20"][0] < 0 or st["21-23"][0] < 0 or max(st["16-20"][1], st["21-23"][1]) > bud:
                continue
            f = st["16-20"][0] + st["21-23"][0]
            if best is None or f > best[0]:
                best = (f, sub, st)
        if best is None:
            print(f"  budget ${bud:,}: none")
            continue
        _, sub, st = best
        cash = st["24-26"][1]
        print(f"  budget ${bud:,}: " + ", ".join(f"{n}{' x' + str(c) if c > 1 else ''}" for n, c in sub) + " -> "
              + " / ".join(f"{st[w][0]:,.0f}" for w in WIN) + f" $/yr; 2024-26 cash {cash:,.0f}, ROI {st['24-26'][0] / cash if cash else 0:.0%}")


def main() -> int:
    FF.FIRMS.update(N.NEW)
    FF.FIRMS.update(F.NEWF)
    D2.C.init()
    print("CFDDEEP4 Part L: setup levers on the PASS book. Per account $/yr 2016-20 / 2021-23 / 2024-26, cash = 2024-26 worst dip.\n")
    book = {n: D2.detail(n, c, rk, events=True) for n, (c, rk) in BOOK.items()}
    promo = {}
    print("== 1. Promo fees (PFM discount, 2026-12-17; sensitivity only)")
    for n in BOOK:
        fee = FF.FIRMS[n][0]["fee"]
        p = PROMO.get(n)
        if p is None:
            promo[n] = book[n]
            print(f"  {n:<55} no discount shown (fee {fee:,.0f}): {fmt(book[n])}")
            continue
        promo[n] = with_rules(n, fee=p)
        print(f"  {n:<55} fee {fee:,.0f} -> {p:,.0f}: {fmt(book[n])}  ->  {fmt(promo[n])}")
    print("\n== 2. Account size at PFM list prices (same % rules and config)")
    for n, fees in SIZES.items():
        if n not in BOOK:
            continue
        parts = []
        for sz, f in zip((50_000, 100_000, 200_000), fees):
            if f is None:
                continue
            d = with_rules(n, size=sz, fee=f)
            y, c = d["24-26"][0], d["24-26"][1]
            parts.append(f"{sz // 1000}K fee {f:,.0f}: {d['16-20'][0]:,.0f} / {d['21-23'][0]:,.0f} / {y:,.0f}, cash {c:,.0f}"
                         f" ({y / c if c else 0:.0%})")
        print(f"  {n}\n     " + "\n     ".join(parts))
    names = list(BOOK)
    caps3 = [3 if n.startswith(CAP3) else 2 for n in names]
    combos(book, names, [1] * len(names), "3a. One account per program (reference, same screening)")
    combos(book, names, caps3, "3b. Up to 3 (FTMO, FundingPips) / 2 (others, cap unknown) accounts per program")
    combos(promo, names, caps3, "3c. Sensitivity: as 3b at promo fees")
    return 0


if __name__ == "__main__":
    sys.exit(main())
