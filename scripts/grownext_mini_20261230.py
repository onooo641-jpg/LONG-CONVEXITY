"""A second, separate program for the key figure of GROWNEXT: what one $100K Audacity 2-Step account (bought again at $549 after every failure, paid from payouts) makes.
Written from the firm's rules, without any code of the simulators; only the list of trades and the random calendars are shared.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.grownext_mini_20261230"""
import sys

sys.argv = ["x"]

import numpy as np

import scripts.grownext_20261230 as G

DAY = 1440
HOL = None


def workdays(day, n):
    """the calendar day n working days after `day` (days since 1970, 1 Jan 1970 = Thursday)"""
    while n:
        day += 1
        n -= (day + 3) % 7 < 5
    return day


def account(trades, start, end, K=100_000., fee=549., risk=.024, most=20.):
    """trades: (open minute, close minute, stop, price, result, worst, best, clean) in points -> [(minute, dollars)]"""
    TARGET, DAILY, MAXLOSS = (.10, .05), (.075, .05, .05), (.15, .10, .10)
    cash = [(start, -fee)]
    stage = money = traded = payouts = 0
    next_day, claim = 0, None

    def claim_now(minute):
        nonlocal money, payouts, next_day, claim
        share = .85 if money >= .10 * K else .75
        out = share * money
        out -= 10 + .02 * out                                               # bank and card costs
        day = minute // DAY
        arrives = workdays(day, 5) * DAY + 720
        payouts += 1
        if arrives < end:
            cash.append((arrives, out))
            if payouts == 1:
                cash.append((arrives, fee))                                 # the fee comes back with the first payout
        money, done = 0., workdays(day, 3)                                  # no trading while the payout is processed
        next_day = done + 1
        return done

    for t0, t1, stop, price, result, worst, best, clean in trades:
        day = t0 // DAY
        if t0 < start or t0 >= end or day < next_day:
            continue
        size = min(risk * K / stop, most * K / price)
        cost = size * price * (.000075 + 1.0762320143884891 / 29919.25)      # spread, and $10 a lot
        pnl, down = size * result - cost, size * worst + cost
        if stage == 2:
            opening = claim is None
            if opening:
                claim = t0 + 14 * DAY
            if not clean:
                if opening:                                                 # the smallest trade starts the clock
                    size = min(.001 * K / stop, most * K / price)
                    cost = size * price * (.000075 + 1.0762320143884891 / 29919.25)
                    pnl, down = size * result - cost, size * worst + cost
                else:
                    if t0 >= claim and money >= .011 * K:
                        claim = (claim_now(t0) + 14) * DAY + t0 % DAY
                    continue
        else:
            missing = TARGET[stage] * K + .0005 * K - money
            if missing <= 0:
                pnl = down = 0.                                             # target reached, only days are missing
            elif size * best >= missing + cost:
                pnl = missing
        if down >= DAILY[stage] * K or money - down <= -MAXLOSS[stage] * K:
            cash.append((t1, -fee))
            stage = traded = payouts = 0
            money, next_day, claim = 0., 0, None
            continue
        money += pnl
        traded += 1
        if stage < 2 and money >= TARGET[stage] * K and traded >= 4:
            stage, money, traded, next_day = stage + 1, 0., 0, workdays(day, 2) + 1
        elif stage == 2 and t1 >= claim and money >= .011 * K:
            claim = (claim_now(t1) + 14) * DAY + t0 % DAY
    return cash


if __name__ == "__main__":
    import datetime as dt
    G.W, G.L = G.E.setup()
    G.E.W, G.E.L = G.W, G.L
    G.X.W, G.X.L = G.W, G.L
    G.G3.T.V = G.G3.C.arms()
    G.G3.T.B = G.G3.T.big()
    F, a = G.specs()["Audacity 2-Step"][3]
    p0 = G.N.load()
    p0["HI"] = (dt.date.fromisoformat(str(p0["LO"])[:10]) + dt.timedelta(1100)).isoformat()
    G.R.XFER = G.N.XFER = (10., .02)
    P = G.N._P
    lo, hi = (int(np.datetime64(P[k], "m").astype("int64")) for k in ("LO", "HI"))
    T = P["t"]["66"]
    col = [np.asarray(T[c], float) for c in ("S", "px", "pts", "mae", "mfe")]
    for q in G.N.POOLS:
        one, two, same = [], [], 0
        for h in G.paths(q, 2690, 300):
            mine = account([(int(P["ent"][i]) + sh * DAY, int(P["ex"][i]) + sh * DAY, *(c[i] for c in col), P["eff"][i] >= .5) for i, sh in h], lo, hi)
            sim = G.R.run_q(h, F, a, "66", ever0=True)[0]
            x, y = (sorted((int(t), round(float(v), 2)) for t, v in e) for e in (mine, sim))
            same += len(x) == len(y) and all(u[0] == v[0] and abs(u[1] - v[1]) < .02 for u, v in zip(x, y))
            f = lambda e: [sum(v for t, v in e if (t - lo) // DAY < z) for z in (365, 731)] + [sum(v == -549. for _, v in e)]
            one.append(f(mine)), two.append(f(sim))
        a1, a2 = np.array(one, float), np.array(two, float)
        print(f"{q}: $100K Audacity from day 0, average after 1 / 2 years: separate program {a1[:, 0].mean():,.0f} / {a1[:, 1].mean():,.0f} | simulator {a2[:, 0].mean():,.0f} / {a2[:, 1].mean():,.0f}"
              f" | identical to the cent in {same} of {len(a1)} histories | accounts bought in 3 years {a1[:, 2].mean():.1f} / {a2[:, 2].mean():.1f}")
