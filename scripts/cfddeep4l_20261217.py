"""CFDDEEP4 Part L (docs/PREREG_CFDDEEP4_20261217.md, Part L + Addendum C): setup levers on the PASS book.
1. promo fees (PropFirmMatch discount price, render cfd53), per program, sensitivity only;
2. account size 50K / 100K / 200K at PFM list prices;
3. combinations holding up to 3 (FTMO, FundingPips) or 2 (others, cap unknown) accounts of one program, <= 6 in total.

    uv run python -m scripts.cfddeep4l_20261217 | tee docs/jx_runs/cfddeep4l_20261217.txt
"""
from __future__ import annotations

import itertools as it
import sys

import numpy as np
import pandas as pd

import scripts.cfddeep2_20261217 as D2
import scripts.cfddeep2_union_20261217 as U
import scripts.cfddeep3_20261217 as N
import scripts.cfddeep4f_20261217 as F
import scripts.cfddeep4g_20261217 as G
import scripts.cfddeep_firms_20261217 as FF

WIN = D2.WIN
E = 1.10
H = 1.2  # Hola EA add-on assumption
# Part F passes (cfddeep4f output): program -> (cell, risk)
PF = {
    "FXIFY 1-Phase 100K": (("OD1100", 60, 4, 955), .01),
    "FXIFY 1-Phase Static 100K": (("OD0945", 30, 6, 955), .01),
    "FXIFY Pro 2-Step 100K": (("OD0950", 20, 6, 955), .01),
    "FundingPips 1-Step Flex 100K": (("OD0950", 20, 6, 955), .01),
    "FundingPips 2-Step Flex 100K": (("OD0950", 20, 6, 955), .01),
    "FundingPips 2-Step Pro 100K": (("OD0950", 20, 6, 955), .0075),
    "FundingPips Zero 100K": (("OD0945", 45, 3, 955), .01),
    "Goat Premium 2-Step 100K": (("OD0945", 30, 6, 955), .01),
    "Goat HERO Instant 100K": (("OD0945", 45, 3, 955), .01),
    "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)": (("OD0935", 30, 6, 810), .01),
    "Hola Prime 2-Step Fly 100K (+EA add-on assumed 20%)": (("OD0950", 20, 6, 810), .01),
    "WSFunded Classic 2-Phase 100K": (("OD0950", 20, 6, 955), .01),
    "WSFunded Ultra 2-Phase 100K": (("OD0950", 20, 6, 955), .01),
    "WSFunded Instant Pro 100K": (("OD0935", 20, 6, 955), .01),
    "BrightFunded 2-Step Bright 100K": (("OD0950", 20, 6, 955), .01),
    "Tradeify FX Direct 100K": (("OD0950", 20, 6, 955), .01),
}
# Addendum D passes (cfddeep4g output)
PG = {
    "Finotive 1-Phase 100K": (("OD0950", 20, 6, 955), .01),
    "Finotive 1-Phase Pro 100K": (("OD1000", 20, 6, 955), .01),
    "Finotive 2-Phase 100K": (("OD0950", 20, 6, 955), .01),
    "Finotive 2-Phase Pro 100K": (("OD0950", 20, 6, 955), .01),
    "Audacity Ability One 100K [flag: Malaysia unread]": (("OD0950", 20, 6, 955), .01),
    "Crypto Fund Trader 2-Phase 100K [flag]": (("OD0950", 20, 6, 955), .01),
    "Crypto Fund Trader 1-Phase 100K [flag]": (("OD0945", 30, 6, 955), .01),
    "FundedElite 1-Step 100K [flag]": (("OD0950", 20, 6, 955), .01),
    "FundedElite 2-Step 100K [flag]": (("OD0950", 20, 6, 955), .01),
    "Blueberry 1-Step Classic 100K [flag]": (("OD0950", 20, 6, 955), .01),
    "Blueberry Prime 2-Step 100K [flag]": (("OD0950", 20, 6, 955), .01),
    "Leveraged ONE 1-Step 100K [flag]": (("OD1100", 15, 6, 955), .01),
    "Leveraged Instant 100K [flag]": (("OD1100", 15, 3, 955), .01),
}
BOOK = {**U.P, **PF, **PG}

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
    "Finotive 1-Phase 100K": 227.50, "Finotive 1-Phase Pro 100K": 319.90, "Finotive 2-Phase 100K": 208.25, "Finotive 2-Phase Pro 100K": 260.40,
    "Audacity Ability One 100K [flag: Malaysia unread]": 559.20, "Crypto Fund Trader 2-Phase 100K [flag]": 528.00,
    "Crypto Fund Trader 1-Phase 100K [flag]": 759.20, "Blueberry 1-Step Classic 100K [flag]": 423.50, "Blueberry Prime 2-Step 100K [flag]": 625.10,
    "Leveraged ONE 1-Step 100K [flag]": 150.40, "Leveraged Instant 100K [flag]": 399.20,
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
    "BrightFunded 2-Step Bright 100K": (277 * E, 477 * E, 947 * E), "FXIFY 1-Phase 100K": (379, 549, 1049),
    "FXIFY 1-Phase Static 100K": (459, 659, None), "FXIFY Pro 2-Step 100K": (375, 599, 1099), "FundingPips 1-Step Flex 100K": (353, 666, None),
    "FundingPips 2-Step Flex 100K": (299, 555, None), "FundingPips 2-Step Pro 100K": (249, 466, 919), "FundingPips Zero 100K": (244, 444, 888),
    "Goat HERO Instant 100K": (356.67, 656.67, 1156.67), "Goat Premium 2-Step 100K": (430, 696.67, 1246.67),
    "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)": (229 * H, 399 * H, None),
    "Hola Prime 2-Step Fly 100K (+EA add-on assumed 20%)": (179 * H, 299 * H, None), "Tradeify FX Direct 100K": (579, 999, None),
    "WSFunded Classic 2-Phase 100K": (319, 563, None), "WSFunded Instant Pro 100K": (299, 499, None), "WSFunded Ultra 2-Phase 100K": (299, 529, None),
    "Finotive 1-Phase 100K": (450, 650, 1160), "Finotive 1-Phase Pro 100K": (514, 914, 1799), "Finotive 2-Phase 100K": (440, 595, 995),
    "Finotive 2-Phase Pro 100K": (469, 744, 1484), "Audacity Ability One 100K [flag: Malaysia unread]": (399, 699, None),
    "Crypto Fund Trader 2-Phase 100K [flag]": (389, 660, 1250), "Crypto Fund Trader 1-Phase 100K [flag]": (495, 949, 1999),
    "FundedElite 1-Step 100K [flag]": (329, 569, 1085), "FundedElite 2-Step 100K [flag]": (329, 519, 989),
    "Blueberry 1-Step Classic 100K [flag]": (340, 605, 1210), "Blueberry Prime 2-Step 100K [flag]": (434, 893, None),
    "Leveraged ONE 1-Step 100K [flag]": (99, 188, 399), "Leveraged Instant 100K [flag]": (299, 499, None),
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


def daily(evs, lo, hi):
    lo, hi = pd.Timestamp(lo), pd.Timestamp(hi)
    idx = pd.date_range(lo.normalize(), hi.normalize(), freq="D")
    if not evs:
        return np.zeros(len(idx), dtype=np.float32)
    t = pd.DatetimeIndex([pd.Timestamp(x).tz_localize(None) if pd.Timestamp(x).tzinfo else pd.Timestamp(x) for x, _ in evs])
    t = pd.DatetimeIndex(np.clip(t.values, idx[0].to_datetime64(), idx[-1].to_datetime64())).normalize()
    e = pd.Series([a for _, a in evs], index=t).groupby(level=0).sum().reindex(idx, fill_value=0.0)
    return e.values.astype(np.float32)


def screen(M, A, yrs):
    yr, dip = np.empty(len(M)), np.empty(len(M))
    for a in range(0, len(M), 20000):
        P = np.cumsum(M[a:a + 20000] @ A, axis=1)
        pk = np.maximum.accumulate(np.maximum(P, 0), axis=1)
        dip[a:a + 20000] = np.maximum((pk - P).max(axis=1), 0)
        yr[a:a + 20000] = P[:, -1] / yrs
    return yr, dip


BEAM = 3000


def combos(book, names, caps, label):
    caps = np.array(caps)
    m = len(names)
    mats, yrs = {}, {}
    for w in SEL:
        lo, hi = WIN[w]
        mats[w] = np.stack([daily(book[n][w][4], lo, hi) for n in names])
        yrs[w] = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
    print(f"\n== {label}: beam search over {m} programs (<= 6 accounts, beam {BEAM}); chosen on 2016-23, 2024-26 read once")
    eye = np.eye(m, dtype=np.float32)
    for bud in BUDGETS:
        beam = np.zeros((1, m), dtype=np.float32)
        top = {}
        for _ in range(6):
            M = (beam[:, None, :] + eye[None, :, :]).reshape(-1, m)
            M = M[(M <= caps).all(axis=1)]
            M = np.unique(M, axis=0)
            s1, s2 = screen(M, mats["16-20"], yrs["16-20"]), screen(M, mats["21-23"], yrs["21-23"])
            fit = s1[0] + s2[0]
            keep = np.maximum(s1[1], s2[1]) <= bud * 1.05
            full = keep & (s1[0] >= 0) & (s2[0] >= 0)
            for i in np.where(full)[0]:
                top[tuple(int(x) for x in M[i])] = float(fit[i])
            if len(top) > 6000:
                top = dict(sorted(top.items(), key=lambda kv: -kv[1])[:3000])
            idx = np.where(keep)[0]
            beam = M[idx[np.argsort(-fit[idx])][:BEAM]]
            if not len(beam):
                break
        best, found = None, 0
        for cnt, _ in sorted(top.items(), key=lambda kv: -kv[1])[:3000]:
            if found >= 30:
                break
            sub = [(names[j], c) for j, c in enumerate(cnt) if c]
            st = {w: D2.combo_line([book[n][w][4] for n, c in sub for _ in range(c)], *WIN[w]) for w in WIN}
            if st["16-20"][0] < 0 or st["21-23"][0] < 0 or max(st["16-20"][1], st["21-23"][1]) > bud:
                continue
            found += 1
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
    FF.FIRMS.update(G.NEWG)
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
    inc = ("WSFunded Instant Pro", "FundingPips Zero", "Goat HERO", "Leveraged Instant")
    rd = [n for n in names if "[flag" not in n and not n.startswith(inc)]
    combos(book, rd, [3 if n.startswith(CAP3) else 2 for n in rd], "3d. As 3b, rules-read programs only (no flagged firms, no incomplete instants)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
