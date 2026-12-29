"""CFDRULES2 (docs/PREREG_CFDRULES2_20261225.md): one FundingPips 1-Step Flex $10K at a time, written from the official rules in real dollars.
Shares only the trade table and the shuffled weeks with the old engine. Needs data/cache/fp2_prep.pkl:
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -m scripts.fp10k_20261225 prep
then: uv run python -u -m scripts.fp10k_20261225 rules | stage1 | stage2 [ARM]   (check against the old engine: scripts/fp10k_check_20261225.py)"""
import bisect
import datetime as dt
import math
import multiprocessing as mp
import os
import pickle
import sys
from dataclasses import dataclass, replace

import numpy as np

PREP = "data/cache/fp2_prep.pkl"
K, UNIT, CONTRACT_FEE = 10_000., .2, 15.                                    # account; smallest position (0.01 lot x contract 20); transfer cost under $500
XFER = tuple(map(float, os.environ["XFER"].split(","))) if os.environ.get("XFER") else ()      # CFDXFER: "10,.02" = $10 + 2% of every payout
FEE2, FEE3 = 77., 111.
DAY = 1440
NW_FIX = os.environ.get("NW_FIX", "1") == "1"                               # 0 = the runs before the news-wait fix
PAY_DAY = os.environ.get("PAY_DAY", "1") == "1"                             # 29 Dec: a paused bot makes no trade on the pay day either (the payout is asked for first); 0 = the runs before
FILE_LEV = float(os.environ.get("FILE_LEV", "15"))                         # 29 Dec: size limit of the funded settings files (the runs before used 15.84)
NEWS_EVAL = os.environ.get("NEWS_EVAL", "1") == "1"                         # 29 Dec: news trading is allowed in the challenge (official page); 0 = the runs before, which cancelled 10 winners there too
POOLS = {"16-23": ("2016-01-01", "2024-01-01"), "24-26": ("2024-01-01", None)}
_P = {}


@dataclass(frozen=True)
class Arm:
    er: float = .015                                                        # challenge risk, $77 version
    rf00: float = .009                                                      # funded risk before the first payout, at most lv00 x the account (file 2)
    lv00: float = 5.
    rf0: float = .008                                                       # funded risk before 4 fees ahead (file 3)
    rf1: float = .014                                                       # after
    v3: bool = True                                                         # re-buy the 3% version once 8 fees ahead
    er3: float = .02
    rf3: float = .022
    first3: float = 0.                                                      # >0: the first account is the 3% version at this challenge risk
    m1: float = .01                                                         # smallest first request, share of the account
    m2: float = .01
    levc: float = 20.                                                       # challenge size limit, x the account ($77 version)
    pause: float = .05
    # official rules (False/0 = old engine)
    wait: int = 4                                                           # working days between the pass and a tradable funded account
    proc: int = 3                                                           # working days without trading after a request
    arrive: int = 5                                                         # working days from the request to the money
    daybal: bool = True                                                     # daily limit on the day's starting balance
    open: bool = True                                                       # the payout date stays open
    news: int = 2                                                           # 1 = harsh (every day), 2 = calendar (Amendment 1)

    nwait: bool = False                                                     # Amendment 2: no target exit 09:40-09:50 and 09:55-10:05 on the funded account
    # CFDMORE (docs/PREREG_CFDMORE_20261225.md); the defaults change nothing
    p2: float = 0.                                                          # pause after the first payout (0 = pause)
    p3: float = 0.                                                          # pause on the 3% version (0 = pause)
    m3: float = 0.                                                          # smallest later request on the 3% version (0 = m2)
    n1: float = 4.                                                          # fees ahead for rf1
    n3: float = 8.                                                          # fees ahead for the 3% version
    qc: float = -9.                                                         # drop a challenge at or below this balance
    qf: float = -9.                                                         # drop a funded account at or below this balance
    slip: float = 0.                                                        # stress: share of losing trades that fill 20% beyond the stop
    L1: float = 0.                                                          # CFDLOCK: close the trade at this balance until the first payout (0 = off)
    L2: float = 0.                                                          # the same after it, 2% version
    rq: bool = False                                                        # on the due date ask before trading
    qg: float = 4.                                                          # only with this many fees ahead
    cc: float = 0.                                                          # CFDAGREE: least cleanness of the opening move in challenges (0 = take every trade)
    cf: float = 0.                                                          # the same on funded accounts
    # CFDCLEAN2 (docs/PREREG_CFDCLEAN2_20261225.md); the defaults change nothing
    mc: float = 1.                                                          # challenge size on messy mornings (cleanness under 0.5), x the normal size
    c2: float = 0.                                                          # funded: from this cleanness the size is x xh, below it x xl (0 = off)
    xl: float = 1.
    xh: float = 1.
    rs: int = 0                                                             # CFDDAYS C: reset price after a failure (12% / 7% off): 1 = always, 2 = not for an account that is itself a reset
    tab: tuple = ()                                                         # CFDSTATE: challenge risks on the 2% version by balance band, clean then messy
    tk: float = 0.                                                          # CFDTRY: `tab` only while more than this many fees are out of pocket (0 = always)
    g2: tuple = ()                                                          # CFDMAX: (fees ahead, funded risk, pause) on the 2% version while at least that many fees ahead
    fb: tuple = ()                                                          # CFDFUND: x rf00 by balance until the first payout: below the start, to +2%, above
    kp: tuple = ()                                                          # CFDKEEP10: (fees ahead, share of the account left in it at a payout)
    cyc: bool = False                                                       # CFDDAYS: later cycles count from the first trade after the payout
    ask: bool = False                                                       # CFDDAYS A1: on a due day without a trade (messy morning) ask for the payout that day
    now: bool = False                                                       # CFDDAYS A2: the clock starts with a smallest trade on the day the account opens
    st: int = 0                                                             # messy first funded morning: 0 = clock runs without a trade (wrong), -1 = clock waits for a trade, 1 = smallest trade


OLD = dict(wait=0, proc=0, arrive=0, daybal=False, open=False, news=0)
QUICK = dict(wait=2, proc=1, arrive=2)


def load():
    if not _P:
        d = pickle.load(open(PREP, "rb"))
        r = d["real"]
        mins = lambda s: (s.to_numpy().astype("datetime64[m]").astype("int64")).tolist()
        _P.update(d, ent=mins(r.ent), ex=mins(r.ex))
        ny = r.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York")
        m = (ny.dt.hour * 60 + ny.dt.minute).to_numpy()
        _P["zone"] = ((m >= 595) & (m <= 605)) | ((m >= 835) & (m <= 845))
        day = [x for x in r.day]
        fomc, bd = _fomc(), [_bday(x) for x in day]
        dom = np.array([x.day for x in day])
        n13, ten = np.isin(bd, (1, 3)), (m >= 595) & (m <= 605)
        early = ny.dt.date.map(lambda x: x in fomc).to_numpy(bool)
        g = np.random.default_rng(3)
        _P["cal"] = (ten & (dom >= 19) & (dom <= 27)) | ((m >= 580) & (m <= 590) & (n13 | ((dom >= 20) & (dom <= 25)))) | (early & (((m >= 835) & (m <= 845)) | ((m >= 865) & (m <= 935)))) | (g.random(len(r)) < .02)
        _P["nw"] = _newswait(r, m)
        _P["late"] = _P["cal"] & (m < 950) & np.array([i not in _P["nw"] for i in range(len(r))])
        _P["slip"] = np.random.default_rng(5).random(len(r))
        _P["speech"] = np.random.default_rng(3).random(len(r)) < .03
        _P["ix"] = {w: np.flatnonzero(d["wk"] == w).tolist() for w in set(d["wk"])}
        _P["pth"] = _path(r)
        _P["cut"] = _cut(d["TR"], r)
        _P["t"] = {e: {c: t[c].to_numpy(float).tolist() for c in ("S", "px", "pts", "mae", "mfe")} for e, t in d["TR"].items()}
    return _P


def _path(r):
    """row -> (best open profit so far as a share of the final best, New York minute, profit at the open two minutes after each news window), raw index points, from 1-minute bars"""
    from ict import data as D
    b = D.load("1m", False)[["ts", "open", "high", "low"]]
    ts = b.ts.dt.tz_convert("UTC").dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")
    ny = b.ts.dt.tz_convert("America/New_York")
    nm = (ny.dt.hour * 60 + ny.dt.minute).to_numpy()
    op, hi, lo = (b[c].to_numpy(float) for c in ("open", "high", "low"))
    fv, ad = r.mfe.to_numpy(float), r.mae.to_numpy(float)
    out = []
    for i, (e, x) in enumerate(zip(r.ent.to_numpy().astype("datetime64[m]").astype("int64"), r.ex.to_numpy().astype("datetime64[m]").astype("int64"))):
        a, z = np.searchsorted(ts, (e + 1, x + 1))                                    # `ent` is the signal minute: the entry is the next open
        z = max(z, a + 1)
        o = op[a]
        up, dn = hi[a:z].max() - o, o - lo[a:z].min()
        d = 1. if abs(up - fv[i]) + abs(dn - ad[i]) <= abs(dn - fv[i]) + abs(up - ad[i]) else -1.    # the side whose best and worst price fit the table
        fav = np.maximum.accumulate((hi[a:z] - o) if d > 0 else (o - lo[a:z])).clip(0)
        after = {end: (d * (op[a:z][nm[a:z] >= end + 1][0] - o) if (nm[a:z] >= end + 1).any() else None) for end in (590, 605)}
        top = float(fav[-1]) or 1.
        out.append(((fav / top).tolist(), nm[a:z].tolist(), after, top))
    return out


def _cut(TR, r):
    """the winners' haircut of each table against the full one, by period; used on the losers' best price"""
    y = np.array([str(x)[:4] for x in r.day])
    out = {}
    for e, t in TR.items():
        c = np.ones(len(r))
        for m in (y < "2024", y >= "2024"):
            k = m & (TR["full"].pts.to_numpy() > 5 * r.S.to_numpy())
            c[m] = np.median(t.pts.to_numpy()[k] / TR["full"].pts.to_numpy()[k])
        out[e] = np.minimum(c, 1.).tolist()
    return out


def lock(p, i, edge, u, need, cost, net, loser, mfe):
    """result of a trade that is closed when it has made `need` dollars after costs"""
    if loser:
        mfe *= p["cut"][edge][i]
    if mfe < need + cost:
        return net
    rel, minute, after, top = p["pth"][i]
    k = min(bisect.bisect_left(rel, (need + cost) / mfe - 1e-9), len(rel) - 1)
    m = minute[k]
    end = 590 if 580 <= m <= 590 else 605 if 595 <= m <= 605 else 0
    if not end:
        return 0. if p["speech"][i] else need
    if after[end] is None:                                                  # the trade was over inside the window
        return net
    return u * (after[end] * mfe / u / top - 1) - cost


def _newswait(r, m):
    """row -> index points gained by leaving at the first minute after the window instead of at the target inside it (1 point worse at today's price)"""
    import pandas as pd

    from ict import data as D
    bars = D.load("1m", False)[["ts", "open", "high", "low"]].set_index("ts")
    bars.index = bars.index.tz_convert("UTC").tz_localize(None)
    b = bars["open"]
    o, px0 = {}, float(r.px.iloc[-1])
    for i in np.flatnonzero((r.pts > 0).to_numpy() & (((m >= 580) & (m <= 590)) | ((m >= 595) & (m <= 605)))):
        end = 590 if m[i] <= 590 else 605
        x0, x1, x2 = (b.asof(z) for z in (r.ent.iloc[i] + pd.Timedelta(minutes=1), r.ex.iloc[i], r.ex.iloc[i] + pd.Timedelta(minutes=int(end + 1 - m[i]))))
        d, seg = np.sign(x1 - x0), bars.loc[r.ent.iloc[i] + pd.Timedelta(minutes=1):r.ex.iloc[i]]
        best = seg.high.max() - x0 if d > 0 else x0 - seg.low.min()
        # fixed 25 Dec: from the target price (never beyond the bars' best price), not from the open of the minute it was hit in; equals the MT5 replay on its 6 trades
        gain = d * (x2 - x0) - min(r.pts.iloc[i], best) if NW_FIX else d * (x2 - x1)
        o[int(i)] = (gain - r.px.iloc[i] / px0) / r.pts.iloc[i]
    return o


def _fomc():
    import json
    mon = {x: i for i, x in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
    out = set()
    for f in ("fomc_hist", "fomc_calendar"):
        d = json.load(open(f"data/public/{f}.json"))
        out |= {dt.date(x["year"], mon[x["month_end"][:3]], x["day_end"]) for x in (d["meetings"] if isinstance(d, dict) else d)}
    return out


def _bday(x):
    """how many weekdays of the month have passed, including x"""
    return sum(dt.date(x.year, x.month, k).weekday() < 5 for k in range(1, x.day + 1))


def paths(q, seed, n=200):
    """the old engine's shuffles: blocks of four consecutive weeks, drawn with replacement -> lists of (row, shift in days)"""
    p = load()
    lo = dt.date.fromisoformat(p["LO"])
    w0 = lo - dt.timedelta(lo.weekday())
    slot = [w0 + dt.timedelta(7 * k) for k in range(148)]
    a, b = POOLS[q]
    w = [x for x in sorted(p["ix"]) if x >= dt.date.fromisoformat(a) and (b is None or x < dt.date.fromisoformat(b))]
    rng, out = np.random.default_rng(seed), []
    for _ in range(n):
        s = [w[(j + c) % len(w)] for j in rng.integers(0, len(w), len(slot) // 4 + 1) for c in range(4)][:len(slot)]
        out.append([(i, (t - v).days) for t, v in zip(slot, s) for i in p["ix"][v]])
    return out


def wd_add(day, n):
    """calendar day number (days since 1970) n working days after `day`"""
    while n:
        day += 1
        if (day + 3) % 7 < 5:                                               # 1970-01-01 was a Thursday
            n -= 1
    return day


def rk_usd(u, stop):
    """dollars lost at the stop"""
    return u * stop


def run(path, a, edge="66"):
    """-> list of (minute, dollars); fees negative at the purchase, payouts positive at arrival; and the request minutes"""
    p = load()
    T, ent, ex = p["t"][edge], p["ent"], p["ex"]
    S, PX, PTS, MAE, MFE = (T[c] for c in ("S", "px", "pts", "mae", "mfe"))
    cap, frac, old_news = min(p["cap"], FILE_LEV), p["FRAC"], p["NEWS"]
    lo, hi = (int(np.datetime64(x, "m").astype("int64")) for x in (p["LO"], p["HI"]))
    three = a.first3 > 0
    isreset = False
    ev = [(lo, -(FEE3 if three else FEE2))]
    req, coming, pot, paid = [], [], ev[0][1], math.inf
    first_chain, locked, big = True, None, math.inf                            # locked: funded risk fixed at the purchase (old engine, after the first re-buy beyond 8 fees)
    funded, bal, due, start_day = False, 0., None, -1
    er = a.first3 if three else a.er

    base = 0.

    def part():
        """what a request can take now (0 = nothing): all above the cushion, else the smallest request without touching the cushion so far"""
        least = max((a.m1 if not req_n else a.m3 if three and a.m3 else a.m2) * K, 1e-9)
        keep = a.kp[1] * K if a.kp and pot >= a.kp[0] * FEE2 else 0.
        return bal - keep if bal - keep >= least else least if a.kp and bal - least >= base else 0.

    def pay(minute, when):
        nonlocal bal, pot, big, paid, base
        paid = min(paid, when)                                              # sizes change from the next trade on
        x = part()
        v = .8 * x
        v -= (XFER[0] + XFER[1] * v if v > 0 else 0.) if XFER else CONTRACT_FEE if v < 500 else 0.
        w = when if not a.arrive else wd_add(when // DAY, a.arrive) * DAY + 720
        req.append(minute)
        bal = base = bal - x if a.kp else 0.
        if a.arrive:
            coming.append((w, v))
        else:
            ev.append((w, v))
            pot += v
            big = min(big, w) if pot >= a.n1 * FEE2 else big
        ev.append((w, v)) if a.arrive and w < hi else None

    for i, sh in path:
        t0 = ent[i] + sh * DAY
        if t0 < lo or t0 >= hi:
            continue
        day = t0 // DAY
        while coming and coming[0][0] <= t0:
            w, v = coming.pop(0)
            pot += v
            big = min(big, w) if pot >= a.n1 * FEE2 else big
        if funded:
            if day < start_day:
                continue
            if not a.open:
                while due is not None and due <= t0:
                    if part():
                        pay(due, due)
                        req_n += 1
                        if a.proc:
                            start_day = wd_add(due // DAY, a.proc) + 1
                    due += 14 * DAY
                if day < start_day:
                    continue
            tiny = due is None
            if due is None:
                due = t0 + 14 * DAY
            hold = bal - base >= (a.g2[2] if a.g2 and not three and t0 > paid and pot >= a.g2[0] * FEE2 else (a.p3 or a.pause) if three else (a.p2 or a.pause) if t0 > paid else a.pause) * K
            if (a.rq or PAY_DAY and hold) and a.open and t0 >= due and part():
                pay(t0, t0)                                                 # ask first, no trade that day
                req_n += 1
                done = wd_add(day, a.proc)
                start_day = done + 1
                due = None if a.cyc else (done + 14) * DAY + t0 % DAY
                continue
            if hold and not (a.open and t0 >= due):
                continue
        if (a.cf if funded else a.cc) and p["eff"][i] < (a.cf if funded else a.cc):
            if funded and a.ask and a.open and t0 >= due and part():
                pay(t0, t0)
                req_n += 1
                done = wd_add(day, a.proc)
                start_day = done + 1
                due = None if a.cyc else (done + 14) * DAY + t0 % DAY
                continue
            if not funded or not a.st or not tiny:
                continue                                                    # messy opening move: no trade
            if a.st < 0:
                due = None
                continue
        else:
            tiny = False
        # today's position
        rk = er if not funded else a.rf3 if three else (locked if locked is not None else a.rf1 if t0 > big else a.rf0)
        lev = cap if funded else (40 / 3 if three else a.levc)
        if funded and first_chain and t0 <= paid:
            rk, lev = a.rf00 * (a.fb[0 if bal < -1e-6 else 1 if bal < .02 * K else 2] if a.fb else 1.), min(a.lv00, FILE_LEV)
        if funded and not three and a.g2 and t0 > paid and pot >= a.g2[0] * FEE2:
            rk = a.g2[1]
        if not funded and a.mc != 1 and p["eff"][i] < .5:
            rk *= a.mc
        elif funded and a.c2:
            rk = min(rk * (a.xh if p["eff"][i] >= a.c2 else a.xl), .024 if three else .0165)
        if not funded and not three and a.tab and (not a.tk or pot < -a.tk * FEE2):
            rk = a.tab[0][band(bal / K, .12, .12) + (0 if p["eff"][i] >= .5 else 4)]
            if not rk:
                continue
        u = math.floor(min(rk * K / S[i], lev * K / PX[i]) / UNIT + 1e-9) * UNIT
        if tiny:
            u = UNIT
        cost = u * frac * PX[i]
        net, mae, mfe = u * PTS[i] - cost, u * MAE[i], u * MFE[i]
        nw = p["nw"].get(i) if a.nwait and funded else None
        net0 = net
        if nw is not None and net > 0:
            net = u * PTS[i] * (1 + nw) - cost
        elif net > 0 and (old_news[i] and (funded or not NEWS_EVAL) or (funded and (a.news == 2 and p["cal"][i] or a.news == 1 and (p["zone"][i] or p["speech"][i])))):
            net = 0.
        if not funded:                                                      # the bot closes at the target (+0.05%)
            need = .1205 * K - bal
            if need > 0 and mfe >= need + cost:
                net = need
        lk = 0. if not funded or (three and not (first_chain and t0 <= paid)) else a.L1 if first_chain and t0 <= paid else a.L2
        if lk and lk * K > bal:
            net = lock(p, i, edge, u, lk * K - bal, cost, net, net0 <= 0, mfe)
        limit = (.03 if three else .02) * (K + bal if a.daybal else K)
        if a.slip and net < 0 and p["slip"][i] < a.slip:                    # CFDMORE stress: this stop fills 20% worse
            net -= .2 * rk_usd(u, S[i])
            mae += .2 * rk_usd(u, S[i])
        t1 = ex[i] + sh * DAY
        dead = bal - mae <= -.12 * K or mae >= limit
        if dead or (bal + net <= (a.qf if funded else a.qc) * K and pot >= a.qg * FEE2):    # breach (or dropped): buy again at once
            three0 = three
            if pot >= a.n3 * FEE2 and a.v3:
                first_chain, three = False, True
            elif not first_chain or three:
                three = False
            locked = None if first_chain else (a.rf1 if pot >= a.n1 * FEE2 else a.rf0)
            fee = FEE3 if three else FEE2
            if a.rs and three == three0 and not (a.rs == 2 and isreset):      # same product again: the dashboard's reset
                fee *= .93 if funded else .88
                isreset = True
            else:
                isreset = False
            ev.append((t1, -fee))
            pot -= fee
            er = a.er3 if three else a.er
            funded, bal, due, start_day, base = False, 0., None, -1, 0.
            continue
        bal += net
        if not funded:
            if bal >= .12 * K:
                funded, bal, due, req_n = True, 0., None, 0
                start_day = wd_add(day, a.wait) + 1 if a.wait else -1
                if a.now and a.wait:
                    due = (start_day - 1 + 14) * DAY
                    bal -= 1.
            continue
        if a.open and t1 >= due and part():    # request after today's close
            pay(t1, t1)
            req_n += 1
            done = wd_add(day, a.proc)
            start_day = done + 1
            due = None if a.cyc else (done + 14) * DAY + t0 % DAY
    if funded and not a.open:
        while due is not None and due <= hi:
            if part():
                pay(due, due)
                req_n += 1
            due += 14 * DAY
    ev.sort(key=lambda x: x[0])
    return ev, req, lo


def band(b, target, loss):
    """balance band of a challenge: 0 below -1/3 of the loss limit, 1 below the start, 2 to half the target, 3 above"""
    return 0 if b <= -loss / 3 else 1 if b < -1e-9 else 2 if b < target / 2 - 1e-9 else 3


class Back(float):
    """CMCBOT: a fee paid back at the pass; not a payout, so not "the first money" """


def stats(r):
    """profit/yr, fees before the first payout, day the first payout arrives, own cash, first 365 days, fees/yr, first payout, day of the first request"""
    ev, req, lo = r
    x = np.array([v for _, v in ev])
    d = np.array([(m - lo) // DAY for m, _ in ev])
    k = np.flatnonzero([v > 0 and not isinstance(v, Back) for _, v in ev])
    y = _P["YRS"]
    return (x.sum() / y * .985, -x[:k[0]].sum() if len(k) else np.inf, d[k[0]] if len(k) else np.inf, max(0., -np.cumsum(x).min()), x[d <= 365].sum(),
            -x[x < 0].sum() / y, x[k[0]] if len(k) else np.nan, (req[0] - lo) // DAY if req else np.inf)


def job(j):
    a, e, q, s = j
    return j, np.array([stats(run(p, a, e)) for p in paths(q, s)])


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, sorted(set(jobs), key=str), chunksize=1))


med = lambda v, x=.5: float(np.sort(v)[int(np.ceil(x * len(v))) - 1])


def line(o):
    return (f"{o[:, 0].mean():6,.0f}/yr | first money day {med(o[:, 2]):4.0f} (10/25/75/90%: {med(o[:, 2], .1):.0f}/{med(o[:, 2], .25):.0f}/{med(o[:, 2], .75):.0f}/{med(o[:, 2], .9):.0f}), requested day {med(o[:, 7]):3.0f}"
            f" | first payout {np.nanmedian(o[:, 6]):4.0f} | own cash {med(o[:, 3]):3.0f} / {med(o[:, 3], .95):4.0f} | year 1 {np.median(o[:, 4]):5,.0f} / {np.percentile(o[:, 4], 5):5,.0f} | red {np.mean(o[:, 4] < 0):5.1%} | fees/yr {o[:, 5].mean():5,.0f}")


def rules():
    base = Arm(**OLD)
    steps = [("old rules", base)]
    for n, k in (("funded account opens on working day 5", dict(wait=4)), ("no trading while a payout is processed", dict(proc=3)), ("money 5 working days after the request", dict(arrive=5)),
                 ("daily limit on the day's balance", dict(daybal=True)), ("news calendar", dict(news=2)), ("harsh news rule", dict(news=1)), ("payout date stays open", dict(open=True, proc=0))):
        steps.append(("only: " + n, replace(base, **k)))
    steps += [(f"ALL official, {t}, {d}", replace(Arm(), open=o, **k)) for t, k in (("slow", {}), ("quick", QUICK)) for d, o in (("lost dates", False), ("date stays open", True))]
    steps.append(("ALL official, slow, lost dates, harsh news", replace(Arm(), open=False, news=1)))
    r = many([(a, "66", q, s) for _, a in steps for q in POOLS for s in range(201, 204)])
    for q in POOLS:
        for n, a in steps:
            print(f"{q} | {n:45s} | {line(np.concatenate([r[(a, '66', q, s)] for s in range(201, 204)]))}")


if __name__ == "__main__":
    if sys.argv[1] == "prep":
        import scripts.cfdfrisk_20261225 as X
        X.setup()
        R = X.R
        real = R.G["real"]
        pickle.dump(dict(TR=R.TR, NEWS=R.NEWS, cap=X.CAP[10], FRAC=R.T.FP.FRAC, YRS=R.T.YRS, LO=R.C.LO, HI=R.C.HI, wk=np.array([R.T.FP.week(d) for d in real.day]), real=real), open(PREP, "wb"))
    else:
        load()
        import scripts.fp10k_speed_20261225 as Z
        {"rules": rules, "stage1": Z.stage1, "stage2": Z.stage2, "follow": Z.follow}[sys.argv[1]]()
