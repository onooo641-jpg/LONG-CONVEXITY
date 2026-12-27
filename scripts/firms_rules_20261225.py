"""CFDRULES3 (docs/PREREG_CFDRULES3_20261225.md): one account at a time at the 12 other CFD firms, written from the firms' official rules.
Shares only the trade table and the shuffled weeks with the old engine. Needs data/cache/fp2_prep.pkl (scripts/fp10k_20261225.py prep).
uv run python -u -m scripts.firms_rules_20261225 rules | stage1 | stage2      (check against the old engine: scripts/firms_check_20261225.py)"""
import itertools
import json
import math
import multiprocessing as mp
import os
import random
import sys
import zlib
from dataclasses import dataclass, replace

import numpy as np

import scripts.fp10k_20261225 as N

DAY = 1440


@dataclass(frozen=True)
class Firm:
    fee: float
    evals: tuple                                                            # (target, daily, max loss, min trading days, min profitable days)
    daily: float
    dd: float
    split: float
    risk: tuple                                                             # challenge, funded
    lev: tuple
    every: int
    first: int = -1                                                         # days to the first request; -1 = every
    size: float = 1e5
    days: int = 0                                                           # trading days per payout
    pdays: int = 0                                                          # profitable days (0.5%) per payout
    cons: float = 0.
    strike: tuple = ()
    trail: bool = False                                                     # FXIFY: trailing on closed balance, stops at the start
    qdays: int = 0                                                          # FXIFY: on demand after this many 0.5% days
    buffer: float = 0.
    thr: float = 0.
    act: float = 0.
    refund: bool = False
    reset: float = 0.                                                       # Blueberry: paid reset of a lost funded account, once
    skip: bool = False
    cyc: bool = False                                                       # later payout cycles count from the first trade of the cycle (official: Venus, BrightFunded)
    # official rules: (slow, quick)
    wait: tuple = (2, 1)
    pwait: tuple = (1, 0)
    proc: tuple = (0, 0)
    arrive: tuple = (5, 2)
    news: str = ""                                                          # "" nothing deducted, "5", "2", "fomc"
    minpay: float = .001
    daybal: bool = False
    com: float = 0.                                                         # commission, round trip, in index points at an index of 29,919
    hi: tuple = ()                                                          # Audacity: (profit in the request, split from there on)
    up: tuple = ()                                                          # CFDUPGRADE: (plain fees ahead, the upgraded Firm bought from then on)
    pback: tuple = ()                                                       # CMCBOT: the fee comes back this many working days after the pass (slow, quick), payout or not
    back: float = 0.                                                        # refund at the first payout if not the whole fee (upgrades are not refunded)


E1 = lambda t, d, m, days=0, pd=0: (t, d, m, days, pd)
FIRMS = {
    "Finotive 1-Phase": Firm(650, (E1(.10, .04, .075, 0, 3),), .04, .075, .8, (.02, .01), (10, 10), 7, first=0, strike=(.02, 5, .1), arrive=(5, 1), minpay=.01, daybal=True),
    "Finotive 1-Phase Pro": Firm(914, (E1(.10, .04, .08, 0, 3),), .04, .08, .8, (.02, .0125), (10, 10), 7, first=0, strike=(.02, 5, .1), arrive=(5, 1), minpay=.01, daybal=True),
    "Venus 1-Step": Firm(450, (E1(.08, .06, .15),), .06, .15, .95, (.01, .01), (20, 20), 14, days=5, proc=(2, 1), arrive=(4, 2), minpay=100 / .95 / 1e5, cyc=True),
    "Blueberry Prime": Firm(812, (E1(.08, .04, .10), E1(.06, .04, .10)), .04, .10, .8, (.02, .0125), (8, 8), 14, pdays=3, reset=1624., arrive=(14, 2)),
    "Blueberry Flex": Firm(835, (E1(.12, .03, .12),), .03, .12, .85, (.0075, .0075), (8, 8), 14, reset=1670., skip=True, minpay=.01, arrive=(14, 2)),
    "WSFunded Ultra": Firm(529, (E1(.10, .05, .10, 4), E1(.05, .05, .10, 4)), .05, .10, .8, (.02, .0125), (8, 8), 10, first=15, days=4, wait=(5, 2), proc=(2, 1), arrive=(2, 1), news="5", daybal=True),
    "BrightFunded": Firm(524.7, (E1(.08, .04, .08, 0, 3), E1(.05, .04, .08, 0, 3)), .04, .08, .8, (.015, .0125), (8, 8), 14, wait=(3, 1), proc=(1, 0), arrive=(3, 1), news="5", cyc=True),
    "FXIFY Pay Later 200K": Firm(5, (E1(.05, .04, .08),), .04, .08, .9, (.015, .005), (4, 4), 0, first=0, size=2e5, trail=True, qdays=7, buffer=.02, thr=.005, act=1029., wait=(3, 1), proc=(3, 1), news="2",
                                minpay=.00025, daybal=True),
    "FTMO Swing": Firm(594, (E1(.10, .05, .10, 4), E1(.05, .05, .10, 4)), .05, .10, .8, (.0075, .0075), (6, 6), 14, refund=True, pwait=(2, 1), proc=(2, 1), arrive=(4, 2), minpay=.0005),
    "AIFO 2-Step": Firm(449, (E1(.08, .05, .10, 3), E1(.05, .05, .10, 3)), .05, .10, .8, (.01, .01), (20, 20), 14, wait=(1, 1), proc=(3, 1), arrive=(6, 2), news="fomc", daybal=True),
    "CMC Direct": Firm(549, (E1(.10, .04, .06, 3),), .04, .06, .8, (.01, .01), (20, 20), 1, first=0, refund=True, wait=(2, 2), proc=(1, 1), arrive=(3, 1), minpay=.000625, daybal=True, com=1.496, pback=(7, 3)),
    "Audacity Ability One": Firm(549, (E1(.10, .03, .06),), .03, .06, .75, (.01, .01), (8, 8), 14, cons=.5, proc=(3, 1), hi=(.10, .85)),
}
REG = {"Finotive 1-Phase Pro": "Finotive 1-Phase Pro 100K", "Venus 1-Step": "Venus 1-Step 100K", "Finotive 1-Phase": "Finotive 1-Phase 100K", "Blueberry Prime": "Blueberry Prime 2-Step 100K",
       "WSFunded Ultra": "WSFunded Ultra 100K", "BrightFunded": "BrightFunded Bright 100K", "FXIFY Pay Later 200K": "FXIFY Pay Later 200K", "Blueberry Flex": "Blueberry Flex 1-Step 100K",
       "FTMO Swing": "FTMO 2-Step Swing 100K", "AIFO 2-Step": "AIFO 2-Step 100K (waiting)", "CMC Direct": "CMC Direct 100K (waiting)", "Audacity Ability One": "Audacity Ability One 100K (waiting)"}


@dataclass(frozen=True)
class Arm:
    end: int = 0                                                            # 0 = slow, 1 = quick, -1 = old engine's rules
    er: float = 1.                                                          # x the adopted challenge risk
    rf0: float = 1.                                                         # x the adopted funded risk until the first payout
    m: float = 0.                                                           # smallest request, share of the account (at least the firm's minimum)
    pause: float = 9.
    nwait: bool = False
    cf: float = 0.                                                          # CFDAGREE: least cleanness of the opening move on funded accounts
    rf: float = 1.                                                          # x the funded risk (before and after the first payout)
    cf2: float = 0.                                                         # CFDCLEAN2: least cleanness on funded accounts once a payout has ever been made
    ask: bool = False                                                       # CFDDAYS A1: on a due day without a trade (messy morning) ask for the payout that day
    st: int = 0                                                             # messy first funded morning: 0 = clock runs without a trade (wrong), -1 = clock waits, 1 = a trade at 0.1% risk
    ph2: float = 1.                                                         # CFDDAYS amendment 3: x the challenge risk in phase 2
    cyc: int = -1                                                           # -1 = as the firm says, 0 / 1 = off / on; 2 = on, smallest trade only on the account's first morning
    tab: tuple = ()                                                         # CFDSTATE: per phase 8 challenge risks: clean mornings in four balance bands, then messy ones (0 = no trade)
    kp: tuple = ()                                                          # CFDKEEP10: (fees ahead, share of the account left in it at a payout)
    lv: tuple = ()                                                          # CFDEQUAL: size caps x the account, challenge and funded (empty = the firm's)
    com: float = 0.                                                         # AIFOCOST: extra cost in index points a trade at an index of 29,919
    cut: tuple = ()                                                         # CFDVERIFY: (chance a payout is cut, share paid then)
    g2: tuple = ()                                                          # CFDMAX: (fees ahead, x the funded risk, pause) while payouts received minus fees paid is at least that much
    fb: tuple = ()                                                          # CFDFUND: x the funded risk until the account's first payout: below the start, to +2%, above
    rs: str = ""                                                            # CFDDAYS C: Blueberry also resets a failed "1", "12", "2" phase; "f" = only until the first payout ever
    rf2: float = 1.                                                         # x the funded risk from then on
    on: tuple = ("wait", "proc", "arrive", "daybal", "open", "news", "minpay")


XFER = tuple(map(float, os.environ["XFER"].split(","))) if os.environ.get("XFER") else ()      # "10,.02" = $10 + 2% of every payout

def load():
    p = N.load()
    if "cal2" in p:
        return p
    os.environ.update(CFDAUDIT4="AC", CFDUS100="1", CFDLEVER_QUOTE="prev", CFDLEVER_OUT="data/public/cfdlever_us100_eaquote_path.csv")   # the import below insists on them
    import scripts.cfdnews2_20261223 as N2
    r = p["real"]
    ny = r.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York")
    m = (ny.dt.hour * 60 + ny.dt.minute).to_numpy()
    fed = N._fomc()
    early = ny.dt.date.map(lambda x: x in fed).to_numpy(bool)
    near = ((m >= 598) & (m <= 602)) | ((m >= 583) & (m <= 587)) | ((m >= 838) & (m <= 842))
    p["cal2"] = p["cal"] & near
    p["fomc"] = early & (m >= 835) & (m <= 845)
    off = N2.calendar_days() | N2.ism() | N2.fomc()
    p["skip"] = np.array([d in off for d in r.day])
    p["NEW"] = {"": np.zeros(len(r), bool), "5": p["cal"], "2": p["cal2"], "fomc": p["fomc"]}
    return p


Back = N.Back


def run(path, F, a, edge="66"):
    p = N._P
    T, ent, ex = p["t"][edge], p["ent"], p["ex"]
    S, PX, PTS, MAE, MFE = (T[c] for c in ("S", "px", "pts", "mae", "mfe"))
    frac, K = p["FRAC"] + (a.com + F.com) / 29919.25, F.size
    lo, hi = (int(np.datetime64(x, "m").astype("int64")) for x in (p["LO"], p["HI"]))
    on = a.on if a.end >= 0 else ()
    e = max(a.end, 0)
    wait, pwait, proc, arrive = ((v[e] if k in on else 0) for k, v in (("wait", F.wait), ("wait", F.pwait), ("proc", F.proc), ("arrive", F.arrive)))
    daybal, opn = F.daybal and "daybal" in on, "open" in on
    nz = p["NEW"][F.news] if "news" in on else (p["NEWS"] if F.refund is False or F.pwait == (1, 0) else p["NEW"][""])
    cyc = F.cyc if a.cyc < 0 else a.cyc > 0
    least = max(a.m, F.minpay if "minpay" in on else 0.) * K
    first = (F.every if F.first < 0 else F.first) if opn or F.first != 0 else F.every
    nw = p["nw"] if a.nwait and F.news in ("5", "2") else {}
    risk = (F.risk[0] * a.er, F.risk[1] * a.rf, F.risk[1] * a.rf0 * a.rf)
    ev, reqs = [(lo, -F.fee)], []
    ph, last, used, tiny = 0, len(F.evals), False, False
    bal = peak = best = 0.
    days = pd = strikes = npay = 0
    struck, due, start, ever = False, None, -1, False
    kept = now_t = 0
    plain = F
    luck = random.Random(zlib.crc32(repr(path[:60]).encode())) if a.cut else None

    def fresh():
        nonlocal bal, peak, best, days, pd, strikes, struck, due, npay, kept
        bal = peak = best = kept = 0.
        days = pd = strikes = npay = 0
        struck, due = False, None

    def part():
        """what a request can take now (0 = nothing), above the firm's own buffer"""
        b, m = bal - F.buffer * K, max(least, F.thr * K if F.qdays else 1e-9)
        keep = a.kp[1] * K if a.kp and sum(v for w, v in ev if w <= now_t) >= a.kp[0] * F.fee else 0.
        return b - keep if b - keep >= m else m if a.kp and b - m >= kept else 0.

    def ready():
        if F.qdays:
            return pd >= F.qdays and part() > 0
        return part() > 0 and days >= F.days and pd >= F.pdays and (not F.cons or best <= F.cons * bal)

    def pay(t):
        nonlocal bal, best, days, pd, struck, npay, peak, ever, kept
        ever = True
        x = part()
        w = t if not arrive else N.wd_add(t // DAY, arrive) * DAY + 720
        v = (F.strike[2] if struck else F.hi[1] if F.hi and x >= F.hi[0] * K - 1e-6 else F.split) * x
        if a.cut and luck.random() < a.cut[0]:
            v = a.cut[1] * x
        v -= (XFER[0] + XFER[1] * v if v > 0 else 0.) if XFER else 15. if K < 5e4 and 0 < v < 500 else 0.  # transfer cost: assumption, or CFDXFER's what-if
        reqs.append(t)
        npay += 1
        if w < hi or not arrive:
            ev.append((w, v))
            if F.refund and npay == 1 and not F.pback:
                ev.append((w, F.back or F.fee))
        kept = bal - F.buffer * K - x if a.kp else 0.
        bal = F.buffer * K + kept
        if F.trail:
            peak = max(peak, F.dd * K)                                      # the floor locks at the start
        best, days, pd, struck = 0., 0, 0, False

    for i, sh in path:
        if F.skip and p["skip"][i]:
            continue
        t0, t1 = ent[i] + sh * DAY, ex[i] + sh * DAY
        now_t = t0
        if t0 < lo or t0 >= hi:
            continue
        day = t0 // DAY
        if day < start:
            continue
        funded = ph == last
        if funded and not F.qdays:
            if not opn:
                while due is not None and due <= t0:
                    if ready():
                        pay(due)
                    if F.pdays:
                        pd = 0
                    due += F.every * DAY
            tiny = due is None
            if due is None:
                due = t0 + (F.every if npay else first) * DAY
                tiny = tiny and not (npay and a.cyc == 2)
        ahead = bool(a.g2) and funded and ever and sum(v for w, v in ev if w <= t0) >= a.g2[0] * plain.fee
        if funded and bal - F.buffer * K - kept >= (a.g2[2] if ahead else a.pause) * K and not ready():
            days += 0                                                       # the bot waits for the date
            if not (opn and not F.qdays and t0 >= due):
                continue
        tiny = funded and not F.qdays and tiny
        if funded and (a.cf and p["eff"][i] < a.cf or ever and a.cf2 and p["eff"][i] < a.cf2):
            if a.ask and opn and not F.qdays and t0 >= due and ready():
                pay(t0)
                done = N.wd_add(day, proc)
                start = done + 1 if proc else -1
                due = None if cyc else (done + F.every) * DAY + t0 % DAY
                continue
            if npay and a.cyc == 2 and due == t0 + F.every * DAY:
                due = None                                                  # no trade: the clock still waits
            if not a.st or not tiny:
                continue                                                    # messy opening move: no trade
            if a.st < 0:
                due = None
                continue
        else:
            tiny = False
        rk = risk[0] * (a.ph2 if ph else 1.) if not funded else risk[1] if npay or ever and a.cf2 else risk[2]
        if funded and ever:
            rk *= a.rf2
        if ahead:
            rk *= a.g2[1]
        if funded and a.fb and not npay:
            rk *= a.fb[0 if bal < -1e-6 else 1 if bal < .02 * K else 2]
        if not funded and a.tab:
            rk = a.tab[ph][N.band(bal / K, F.evals[ph][0], F.evals[ph][2]) + (0 if p.get("eff2", p["eff"])[i] >= .5 else 4)]
            if not rk:
                continue
        if tiny:
            rk = .001
        q = min(rk * K / S[i], (a.lv or F.lev)[funded] * K / PX[i])
        cost = q * frac * PX[i]
        net, mae, mfe = q * PTS[i] - cost, q * MAE[i], q * MFE[i]
        if funded and i in nw and net > 0:
            net = q * PTS[i] * (1 + nw[i]) - cost
        elif net > 0 and nz[i] and (funded or "news" not in on):
            net = 0.
        if not funded:
            tg, daily, dd, md, mpd = F.evals[ph]
            need = (tg + .0005) * K - bal
            if need <= 0:
                need = .0055 * K if pd < mpd else 0.
                if not need:
                    net = mae = 0.
            elif pd < mpd:
                need = max(need, .0055 * K)
            if need > 0 and mfe >= need + cost:
                net = need
        else:
            daily, dd = F.daily, F.dd
        base = K + bal if daybal else K
        floor = -dd * K if not F.trail else min(0., max(-dd * K, peak - dd * K))
        lost = bal - mae <= floor or mae >= daily * base
        if funded and F.strike and not lost and mae >= F.strike[0] * K:
            strikes += 1
            struck = True
            lost = strikes >= F.strike[1]
        if lost:
            if F.reset and not used and (funded or str(ph + 1) in a.rs and not ("f" in a.rs and ever)):
                ev.append((t1, -(F.reset if funded else (.7 if ph == 0 else 1.) * F.fee)))
                used = True
                fresh()
                start = N.wd_add(day, wait) + 1 if wait else -1
            else:
                if plain.up:
                    F = plain.up[1] if sum(v for w, v in ev if w <= t1) >= plain.up[0] * plain.fee else plain
                ev.append((t1, -F.fee))
                used, ph, start = False, 0, -1
                fresh()
            continue
        bal += net
        if F.trail:
            peak = max(peak, bal)
        days += 1
        best = max(best, net)
        pd += net >= .005 * K
        if not funded:
            if bal >= tg * K and days >= md and pd >= mpd:
                ph += 1
                fresh()
                n = wait if ph == last else pwait
                start = N.wd_add(day, n) + 1 if n else -1
                if F.pback and ph == last:
                    ev.append((N.wd_add(day, F.pback[e]) * DAY + 720, Back(F.fee)))
                if F.act and ph == last:
                    ev.append((t1, -F.act))
            continue
        if F.qdays:
            if ready():
                pay(t1)
                start = N.wd_add(day, proc) + 1 if proc else -1
        elif opn and t1 >= due and ready():
            pay(t1)
            done = N.wd_add(day, proc)
            start = done + 1 if proc else -1
            due = None if cyc else (done + F.every) * DAY + t0 % DAY
    if ph == last and not opn and not F.qdays:
        while due is not None and due <= hi:
            if ready():
                pay(due)
            if F.pdays:
                pd = 0
            due += F.every * DAY
    ev = sorted((x for x in ev if x[0] < hi or not isinstance(x[1], Back)), key=lambda x: x[0])
    return ev, reqs, lo


def job(j):
    n, a, e, q, s = j
    return j, np.array([N.stats(run(p, FIRMS[n], a, e)) for p in N.paths(q, s)])


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, sorted(set(jobs), key=str), chunksize=2))


def rules():
    old = Arm(end=-1)
    steps = [("old rules", old)] + [("only " + k, replace(Arm(), on=(k,))) for k in Arm().on] + [("ALL, slow", Arm()), ("ALL, quick", Arm(end=1))]
    r = many([(n, a, "66", q, s) for n in FIRMS for _, a in steps for q in N.POOLS for s in (301, 302)])
    print("profit/yr (typical day the first money arrives); 2016-23 / 2024-26, 57% edge, 400 histories each")
    for n in FIRMS:
        print(n)
        for k, a in steps:
            o = [np.concatenate([r[(n, a, "66", q, s)] for s in (301, 302)]) for q in N.POOLS]
            print(f"  {k:12s} " + " / ".join(f"{x[:, 0].mean():7,.0f} ({N.med(x[:, 2]):.0f})" for x in o))


def grid(n):
    F = FIRMS[n]
    ms = [m for m in (0., .01, .02, .03, .05) if m == 0 or m > F.minpay]
    return [Arm(m=m, er=er, rf0=rf0, pause=z, nwait=w) for m, er, rf0, z, w in
            itertools.product(ms, (.8, 1., 1.15, 1.3), (.75, 1., 1.25), (9., .02, .03, .05), (False, True) if F.news in ("5", "2") else (False,)) if z >= m]


def key(o):
    """profit/yr, typical first money day, own cash typical / 95%, year 1 typical, red after year 1"""
    return o[:, 0].mean(), N.med(o[:, 2]), N.med(o[:, 3]), N.med(o[:, 3], .95), np.median(o[:, 4]), np.mean(o[:, 4] < 0)


show = lambda k: f"{k[0]:7,.0f}/yr, day {k[1]:3.0f}, own cash {k[2]:5,.0f} / {k[3]:6,.0f}, year 1 {k[4]:7,.0f}, red {k[5]:5.1%}"


def stage1():
    seeds, best = (301, 302), {}
    for n in (MODE[1:] or list(FIRMS)):
        g = grid(n)
        r = many([(n, a, "66", "16-23", s) for a in g for s in seeds])
        k = {a: key(np.concatenate([r[(n, a, "66", "16-23", s)] for s in seeds])) for a in g}
        b = k[Arm()]
        ok = [a for a in g if k[a][0] >= b[0] and k[a][4] >= b[4] and k[a][2] <= b[2] and k[a][3] <= b[3] and k[a][5] <= b[5] + .01]
        d = min(k[a][1] for a in ok)
        c = max((a for a in ok if k[a][1] <= d + 2), key=lambda a: k[a][0])
        if not (k[c][1] <= b[1] - 5 or k[c][0] >= 1.05 * b[0]):
            c = Arm()
        best[n] = c
        print(f"{n}: {len(ok)} of {len(g)} arms pass\n   today  {show(b)}\n   chosen {show(k[c])} | smallest request {max(c.m, FIRMS[n].minpay):.2%}, challenge risk {FIRMS[n].risk[0] * c.er:.3%}, first funded risk {FIRMS[n].risk[1] * c.rf0:.3%}, pause {c.pause}, news wait {c.nwait}", flush=True)
        w = [a for a in g if replace(a, nwait=False) == Arm() and a.nwait]
        if w:
            print(f"   news wait alone {show(k[w[0]])}")
        print("   ARM", n, "|", json.dumps({x: getattr(c, x) for x in ("m", "er", "rf0", "pause", "nwait")}), flush=True)


def stage2():
    """the arms stage 1 printed, on fresh histories"""
    fix = MODE[1:] == ["wsf"]                                               # the correction: 2.4% on fresh seeds
    SS, E = range(321, 325) if fix else range(311, 315), ("66", "full", "bad")
    arms = {x.split("|")[0].split("ARM")[1].strip(): Arm(**json.loads(x.split("|")[1])) for x in open("docs/jx_runs/firms_stage1_20261225.txt") if " ARM " in x}
    arms = {"WSFunded Ultra": replace(arms["WSFunded Ultra"], er=1.2)} if fix else {n: a for n, a in arms.items() if a != Arm()}
    r = many([(n, replace(a, end=z), e, q, s) for n, c in arms.items() for a in (Arm(), c) for z in (0, 1) for e in E for q in N.POOLS for s in SS])
    for n, c in arms.items():
        print(n, c)
        bad, less, gain = [], [], []
        for z, t in enumerate(("slow", "quick")):
            for e in E:
                for q in N.POOLS:
                    b, k = (key(np.concatenate([r[(n, replace(a, end=z), e, q, s)] for s in SS])) for a in (Arm(), c))
                    print(f"  {t} {e:4s} {q} today {show(b)}\n{'':>20s}new   {show(k)} | profit {k[0] / b[0] - 1:+.0%}")
                    w = f"{t} {e} {q}"
                    bad += [w + " " + x for x, no in (("days", k[1] > b[1]), ("profit", k[0] < .99 * b[0]), ("year 1", k[4] < b[4] - .01 * abs(b[4])), ("own cash", k[2] > b[2] or k[3] > b[3]), ("red", k[5] > b[5] + .01)) if no]
                    if e == "66":
                        less.append(k[1] < b[1])
                        gain.append(k[0] >= 1.05 * b[0])
        ok = not bad and (any(less) or all(gain))
        print("  RESULT", n, "PASS" if ok else "FAIL: " + "; ".join(bad or ["no gain"]), flush=True)


P10 = {"Finotive 1-Phase": 110, "Blueberry Prime": 112, "Blueberry Flex": 155, "WSFunded Ultra": 79, "BrightFunded": 96, "FXIFY Pay Later 200K": 5, "FTMO Swing": 98, "AIFO 2-Step": 79, "CMC Direct": 149, "Audacity Ability One": 79}


def table():
    """every account with the settings now in use, both ends of the official times, $100K (FXIFY $200K) and $10K; and the new against the old settings at $10K"""
    SS, now = range(311, 315), setup()
    r = many([(n, replace(a, end=z), "66", q, s) for n in now for a in {now[n], Arm()} for z in (0, 1) for q in N.POOLS for s in SS])
    for n in now:
        for q in N.POOLS:
            for z, t in enumerate(("slow", "quick")):
                for lab, a in (("now", now[n]),) + ((("before", Arm()),) if now[n] != Arm() else ()):
                    print(f"{n:26s} | {q} | {t:5s} | {lab:6s} | {N.line(np.concatenate([r[(n, replace(a, end=z), '66', q, s)] for s in SS]))}")


CLEAN = {"Venus 1-Step": 1.5, "WSFunded Ultra": 1.5, "BrightFunded": 1.5, "FTMO Swing": 1.5, "AIFO 2-Step": 1.5}                                                                  # CFDAGREE: accounts that pass -> x the funded risk

# CFDCLEAN2: the filter only once a payout has ever been made; -> (x funded risk from then on, x first funded risk)
LATE = {"Finotive 1-Phase": (1.5, 1.), "Blueberry Prime": (1.5, 1.), "CMC Direct": (1.25, .75), "FundingPips Flex": (1.5, 1.), "Audacity Ability One": (1.25, 1.), "Finotive 1-Phase Pro": (1., 1.)}


def setup(clean=True, late=True, days=True, state=True, ahead=True, fair=True, equal=True, last=True, upgrade=True):
    """adds the $10K accounts and FundingPips $100K; -> the settings in use per account"""
    txt = open("docs/jx_runs/firms_stage2_20261225.txt").read()
    arms = {x.split("|")[0].split("ARM")[1].strip(): Arm(**json.loads(x.split("|")[1])) for x in open("docs/jx_runs/firms_stage1_20261225.txt") if " ARM " in x}
    arms["WSFunded Ultra"] = replace(arms["WSFunded Ultra"], er=1.2)        # the correction in the pre-registration
    now = {n: arms[n] if f"RESULT {n} PASS" in txt or n == "BrightFunded" else Arm() for n in FIRMS}   # BrightFunded: kept by newsfix_20261225 (larger sample)
    FIRMS["FundingPips Flex"] = Firm(666, (E1(.12, .03, .12),), .03, .12, .8, (.015, .009), (20, 5), 14, wait=(4, 2), proc=(3, 1), arrive=(5, 2), news="5", minpay=.01, daybal=True)
    now["FundingPips Flex"] = Arm(nwait=True)
    now = {n: replace(a, cf=.5, rf=CLEAN[n]) if clean and n in CLEAN else a for n, a in now.items()}
    for n, f in P10.items():
        F = FIRMS[n]
        FIRMS[n + " 10K"] = replace(F, size=1e4, fee=float(f), act=79. if F.act else 0., reset=2. * f if F.reset else 0., minpay=max(F.minpay, 62.5 / 1e4 if "CMC" in n else 50. / 1e4 if "FXIFY" in n or "FTMO" in n else .01))
        now[n + " 10K"] = now[n]
    if clean:
        from scripts.cfdagree_20261225 import rules
        rules()                                                             # loads the cleanness per day
        now["FTMO Swing 10K"] = replace(now["FTMO Swing"], er=4 / 3, pause=.03)    # as its settings file
    if clean and late:
        for n, (x, f) in LATE.items():
            for m in {n, n + " 10K"} & set(now):
                now[m] = replace(now[m], cf2=.5, rf2=x, rf0=f)
        now["FXIFY Pay Later 200K 10K"] = replace(now["FXIFY Pay Later 200K 10K"], cf2=.5, rf2=1.5)
        now = {n: replace(a, st=1) for n, a in now.items()}
    if clean and late and days:                                             # CFDDAYS
        now["FTMO Swing 10K"] = replace(now["FTMO Swing 10K"], er=1.3 / .75, ph2=1. / 1.3)
        for n in ("Blueberry Prime", "Blueberry Prime 10K"):
            now[n] = replace(now[n], rs="2")
        for n in ("Finotive 1-Phase", "Finotive 1-Phase 10K", "Finotive 1-Phase Pro", "FundingPips Flex"):
            now[n] = replace(now[n], ask=True)
        for l in open("docs/jx_runs/cfdstate_s1_20261225.txt") if state else ():        # CFDSTATE: three of the four picks passed
            if "PICK|" in l and "Audacity" not in l:
                n, t = l.strip().split("|")[1:]
                now[n] = replace(now[n], tab=tuple(map(tuple, json.loads(t))))
        if state and ahead:
            now["AIFO 2-Step 10K"] = replace(now["AIFO 2-Step 10K"], g2=(16, 1.5, 9.))     # CFDMAX: accepted by Jx (missed the strict rule by $4 of own cash in one cell)
            if fair:                                                        # CFDFAIR: Audacity challenge 1.3%, funded 1.5% (1.875% after the first payout), pause 5%, requests from 2%, clean mornings only
                a = now["Audacity Ability One 10K"]
                now["Audacity Ability One 10K"] = replace(a, er=1.3, rf=1.5, rf0=1., rf2=1.25, pause=.05, m=.02, cf=.5, cf2=.5)
                a = now["Blueberry Prime 10K"]
                now["Blueberry Prime 10K"] = replace(a, er=1.2, rf0=.75, rf2=a.rf2 * 1.25)
            if upgrade and last:                                            # CFDUPGRADE part D: once 8 plain fees ahead, buy with 90% split (+20%) and daily payouts (+10%)
                F = FIRMS["AIFO 2-Step 10K"]
                FIRMS["AIFO 2-Step 10K"] = replace(F, up=(8, replace(F, fee=F.fee * 1.3, split=.9, every=1, first=14)))
            if fair and equal and last:                                     # CFDKEEP10 part S: Audacity at a 20x size cap (1:100), challenge 1.5%, funded 1.05 / 1.5%, 2.25% once 8 fees ahead
                now["Audacity Ability One 10K"] = replace(now["Audacity Ability One 10K"], er=1.3 * 1.15, rf0=.7, rf2=1., g2=(8, 1.5, .05), lv=(20., 20.), ask=True)
            if fair and equal:                                              # CFDEQUAL: size caps at two-thirds of the margin (Finotive 12x), re-tuned
                a = now["Finotive 1-Phase 10K"]
                now["Finotive 1-Phase 10K"] = replace(a, er=1.2, m=.02, pause=.05, cf=.5, lv=(12., 12.))
                a = now["FTMO Swing 10K"]
                now["FTMO Swing 10K"] = replace(a, rf0=.75, rf2=.8, pause=9., cf2=.5, ask=True, lv=(6, 10.), g2=(4, 1.25, 9.), tab=((.024,) * 4 + (.023, .023, .023, .024), (.023, .023, .024, .024, 0., 0., 0., .023)))
                a = now["FXIFY Pay Later 200K 10K"]
                now["FXIFY Pay Later 200K 10K"] = replace(a, cf=.5, ask=True, lv=(20 / 3, 20 / 3))
    return now


if __name__ == "__main__":
    MODE = sys.argv[1:]                                                     # read before the imports in load(), which change sys.argv
    load()
    {"rules": rules, "stage1": stage1, "stage2": stage2, "table": table}[MODE[0]]()
