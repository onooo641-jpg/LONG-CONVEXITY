"""HANDCHECK (a check of the arithmetic, nothing is tested): plan C's first year written again from its rules, without the account simulators.
COSTLIM=1 uv run python -W ignore -m scripts.handcheck_20270102 dump FILE   (writes the trade list)
uv run python -W ignore scripts/handcheck_20270102.py run FILE
Three versions: 0 = payout asked the next morning, no $111 account; 1 = payout asked right after the day's trade, 14 days counted from the day the account opens; 2 = also the $111 account.
Left out on purpose: news rules."""
import sys

import numpy as np


def dump(f):
    import pandas as pd
    import scripts.finestop_20261231 as F
    F.setup()
    t, clean = F.TAB["now", "66"]
    d = pd.to_datetime(pd.Series(F.Q.N._P["real"].day.values)).to_numpy().astype("datetime64[D]").astype(int)
    np.savez(f, day=d, clean=np.array(clean) >= .5, cost=F.Q.N._P["FRAC"], **{k: np.array(t[k], float) for k in ("S", "px", "pts", "mfe", "mae")})


def workdays(d, n):
    """day d plus n working days; the made-up calendar starts on a Monday (day 0). Until the outside audit this line counted day 0 as a Thursday"""
    while n:
        d += 1
        n -= d % 7 < 5
    return d


def year(path, T, ver, book=None):
    """path = [(day, row)]: one year from the rules -> money, day of the first payout or None, fees, payouts"""
    K, cash, fees, paid, first = 10_000., 0., 0., 0., None
    now = 0
    def buy(price):
        nonlocal cash, fees
        cash -= price * 1.025
        fees += price * 1.025
        if book is not None:
            book.append((now, -price * 1.025))
    buy(77.)
    bal, funded, opens, clock, big = 0., False, 0, None, False
    coming = []                                                            # payouts on their way
    def ask(day):
        nonlocal bal, opens, clock, first
        v = .8 * bal
        v -= 10. + .02 * v
        d = workdays(day, 5)
        coming.append((d, v))
        if book is not None:
            book.append((d, v))
        first = d if first is None else first
        bal, opens = 0., workdays(day, 3) + 1
        clock = opens - 1 + 14
    for day, i in path:
        now = day
        got = sum(v for d, v in coming if d <= day)
        if day < opens:
            continue
        if funded and clock is not None and day >= clock and bal >= 100.:  # ask for the payout, no trade that day
            ask(day)
            continue
        if funded and clock is None:
            clock = day + 14
        before = not coming
        if funded and bal >= (1200. if big else 300.) and not day >= clock:
            continue
        if (funded or before) and not T["clean"][i]:
            continue
        risk = .024 if big else .014 if not funded or before else .0155 if got - fees >= 308. else .011
        S, px = T["S"][i], T["px"][i]
        u = np.floor(min(risk * K / S, (13.33 if big else 15.8) * K / px) / .2 + 1e-9) * .2     # dollars a point, 0.01 lot = $0.20
        cost = u * T["cost"] * px
        net, worst, best = u * T["pts"][i] - cost, u * T["mae"][i] + cost, u * T["mfe"][i] - cost
        if not funded and best >= 1205. - bal:
            net = 1205. - bal
        if bal - worst <= -1200. or worst >= (.03 if big else .02) * (K + bal):               # account lost
            was, big = big, ver == 2 and got - fees >= 616.
            price = (111. if big else 77.) * (1. if big != was else .93 if funded else .88)
            if fees + price * 1.025 - got > 154.5:                         # own money, also after the first payout request (outside audit, 2 Jan)
                break
            buy(price)
            bal, funded, clock, opens = 0., False, None, 0
            continue
        bal += net
        if not funded and bal >= 1200.:
            funded, bal, clock = True, 0., None
            opens = workdays(day, 4) + 1
            clock = opens - 1 + 14 if ver else None
        elif ver and funded and day >= clock and bal >= 100.:
            ask(day)
    pay = sum(v for d, v in coming if d < 365)
    return pay - fees, first if first and first < 366 else None, fees, pay


if __name__ == "__main__":
    if sys.argv[1] == "dump":
        dump(sys.argv[2])
    else:
        T = dict(np.load(sys.argv[2]))
        T["cost"] = float(T["cost"])
        wk = (T["day"] + 3) // 7
        d = lambda s: int(np.datetime64(s).astype("datetime64[D]").astype(int))
        for name, a, b in (("2016-23", d("2016-01-01"), d("2024-01-01")), ("2024-26", d("2024-01-01"), d("2027-01-01"))):
            W = [w for w in np.unique(wk) if a <= w * 7 - 3 < b]
            rows = {w: np.flatnonzero(wk == w) for w in W}
            for ver, seed in ((0, 3315), (1, 3315), (2, 3315), (2, 3316)):
                rng, out = np.random.default_rng(seed), []
                for _ in range(8000):
                    g = [W[(j + c) % len(W)] for j in rng.integers(0, len(W), 14) for c in range(4)][:53]
                    out.append(year([(n * 7 + int(T["day"][i] + 3) % 7, i) for n, w in enumerate(g) for i in rows[w]], T, ver))
                m, f = np.array([x[0] for x in out]), [x[1] for x in out]
                p = np.array([x is not None for x in f])
                print(f"{name} version {ver} (draws {seed}): first year average {m.mean():,.0f}, typical {np.median(m):,.0f} | paid {p.mean():.1%}, typical day {np.median([x for x in f if x is not None]):.0f} | below zero {(m < 0).mean():.1%} | on average fees {np.mean([x[2] for x in out]):,.0f}, payouts {np.mean([x[3] for x in out]):,.0f}")
