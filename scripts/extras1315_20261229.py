"""The passes of EXTRAS on prices nobody tuned on: Nasdaq 2013-15 (docs/PREREG_EXTRAS_20261229.md, amendment 3). The table builder is checked on 2016-23 first.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.extras1315_20261229 [histories per seed]"""
import datetime as dt
import sys

ARGS = sys.argv[1:]
sys.argv = ["x"]

import numpy as np

import scripts.extras_20261229 as E
import scripts.plan1015_20261227 as P

N, SEEDS = E.N, range(1901, 1905)
NAMES = (E.FT, E.CMC, E.FI)
FED = [dt.date(2013, m, d) for m, d in ((1, 30), (3, 20), (5, 1), (6, 19), (7, 31), (9, 18), (10, 30), (12, 18))] + [dt.date(2014, m, d) for m, d in ((1, 29), (3, 19), (4, 30), (6, 18), (7, 30), (9, 17), (10, 29), (12, 17))] \
    + [dt.date(2015, m, d) for m, d in ((1, 28), (3, 18), (4, 29), (6, 17), (7, 29), (9, 17), (10, 28), (12, 16))]


def one(j):
    n, new, q, s, h = j
    l, c = E.PASS[n] if new else (None, 0.)
    return j, np.array([N.stats(E.run(n, p, l=l, c=c))[:7] for p in N.paths(q, s, h)], float)


def show(tag, q, h):
    r = E.Q.pool(one, [(n, new, q, s, h) for n in NAMES for new in (False, True) for s in SEEDS])
    o = {}
    for n in NAMES:
        for new in (False, True):
            x = np.concatenate([r[n, new, q, s, h] for s in SEEDS])
            o[n, new] = x[:, 0].mean()
            print(f"{tag} | {n:22s} {('today', 'new  ')[new]} | {x[:, 0].mean():6,.0f} a year | first money day {N.med(x[:, 2]):3.0f} | own cash {N.med(x[:, 3]):4.0f} / {N.med(x[:, 3], .95):5.0f} | first year {x[:, 4].mean():6,.0f} | below zero after a year {np.mean(x[:, 4] < 0):.0%}"
                  + (f" | {o[n, True] / o[n, False] - 1:+.0%}" if new else ""), flush=True)
    return o


if __name__ == "__main__":
    h = int(ARGS[0]) if ARGS else 200
    E.W, E.L = E.setup()
    keep = set(N._P)
    P.LOAD = P.D.load
    p = N._P
    r = p["real"]
    y = np.array([str(x)[:4] for x in r.day])
    st, new = (r.pts <= -.98 * r.S).to_numpy(), y >= "2024"
    m = (r.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York").dt.hour * 60 + r.ex.dt.minute).to_numpy()
    ten = (r.pts > 0).to_numpy() & (m >= 595) & (m <= 605)
    ref = {k: p[k] for k in ("cap", "FRAC", "YRS", "LO", "HI")} | dict(slip=(-r.pts / r.S)[new & st].to_numpy(), news=p["NEWS"][ten].mean())
    px0 = float(r.px.iloc[-1])
    fed = {d for d in N._fomc()} | set(FED)
    fed |= {d + dt.timedelta(21) for d in fed if d.year < 2021}
    base = show("table 2016-23", "16-23", h)
    for lo, hi in (("2016-01-01", "2024-01-01"), ("2013-01-01", "2016-01-01")):
        b, t = P.table(P.bars("NQ"), lo, hi, px0)
        P.install(b, t, ref, px0)
        gone = keep - set(N._P)
        assert gone <= {"fedday", "fomc", "skip", "cal2", "NEW"}, gone
        N._P["NEW"] = {"": np.zeros(len(t), bool)}                           # these three firms deduct nothing for news
        day = [x if isinstance(x, dt.date) and not isinstance(x, dt.datetime) else dt.date.fromisoformat(str(x)[:10]) for x in N._P["real"].day]
        N._P["fedday"] = np.array([d in fed for d in day])
        print(f"   Fed days in the table: {N._P['fedday'].sum()}")
        N.POOLS["now"] = (lo, hi)
        o = show(f"\nNQ {lo[:4]}-{int(hi[2:4]) - 1}", "now", h)
        if lo[:4] == "2016":
            g = {n: o[n] / base[n] - 1 for n in o}
            print("BUILDER CHECK " + ", ".join(f"{n[0].split()[0]} {('today', 'new')[n[1]]} {v:+.1%}" for n, v in g.items()), "| ok" if max(map(abs, g.values())) <= .1 else "| NOT OK")
