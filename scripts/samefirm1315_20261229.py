"""Both SAMEFIRM passes and plan C on prices nobody tuned on: Nasdaq 2013-15 (docs/PREREG_SAMEFIRM_20261229.md, amendment 5). The table builder is checked on 2016-23 first.
COSTLIM=1 uv run python -u -m scripts.samefirm1315_20261229 [histories per seed]"""
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]
sys.argv = ["x"]

import numpy as np

import scripts.firms10k_20261229 as K
import scripts.plan1015_20261227 as P

M, N, R, T = K.M, K.N, K.R, K.T
SEEDS = range(1901, 1905)


def one(j):
    name, q, s, h = j
    out = []
    for p in N.paths(q, s, h):
        if name == "FundingPips, every morning":
            e = P.C.World(p, *EVERY, "66", None).run()
        else:
            F, a, kw = ARMS[name] if name in ARMS else (None, None, None)
            e = R.run_s(p, F, a, "66", **kw) if F else K.run(K.FP, p)
        v, d, g = T.money(e, 154.5)
        out.append((*N.stats(e)[:7], len(g) > 0 if name.startswith("FundingPips") else np.nan))
    return j, np.array(out, float)


def show(tag, q, h):
    J = [(n, q, s, h) for n in NAMES for s in SEEDS]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(one, J, chunksize=1))
    o = {}
    for n in NAMES:
        x = np.concatenate([r[n, q, s, h] for s in SEEDS])
        o[n] = x[:, 0].mean()
        print(f"{tag} | {n:28s} | {x[:, 0].mean():6,.0f} a year | first money day {N.med(x[:, 2]):3.0f} | own cash {N.med(x[:, 3]):4.0f} / {N.med(x[:, 3], .95):5.0f} | first year {x[:, 4].mean():6,.0f} | below zero after a year {np.mean(x[:, 4] < 0):.0%}"
              + (f" | $154 limit: payout {np.nanmean(x[:, 7]):.0%}" if n.startswith("FundingPips") else ""), flush=True)
    return o


if __name__ == "__main__":
    h = int(ARGS[0]) if ARGS else 200
    V = K.V = K.setup()
    keep = set(N._P)
    LOAD = P.LOAD = P.D.load
    a = M.NOW["Audacity Ability One 10K"]
    c = M.NOW["CMC Direct 10K"]
    ARMS = {"Audacity, Ability One": (*a, {}), "Audacity, 2-Step": V[K.AUD][:3], "CMC, Direct": (c[0], replace(c[1], ask=True), {}), "CMC, Direct then Classic": V[K.CMC][:3]}
    f = P.C.arms()[P.C.FP]
    EVERY = (f[0], P.C.ends(f[0], replace(f[1], er=.014, rf00=.014), 0))
    NAMES = ["FundingPips, every morning", "FundingPips, plan C", *ARMS]
    p = N._P
    r = p["real"]
    y = np.array([str(x)[:4] for x in r.day])
    st, new = (r.pts <= -.98 * r.S).to_numpy(), y >= "2024"
    m = (r.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York").dt.hour * 60 + r.ex.dt.minute).to_numpy()
    ten = (r.pts > 0).to_numpy() & (m >= 595) & (m <= 605)
    ref = {k: p[k] for k in ("cap", "FRAC", "YRS", "LO", "HI")} | dict(slip=(-r.pts / r.S)[new & st].to_numpy(), news=p["NEWS"][ten].mean())
    px0 = float(r.px.iloc[-1])
    base = show("table 2016-23", "16-23", h)
    for lo, hi in (("2016-01-01", "2024-01-01"), ("2013-01-01", "2016-01-01")):
        b, t = P.table(P.bars("NQ"), lo, hi, px0)
        P.install(b, t, ref, px0)
        gone = keep - set(N._P)
        assert gone <= {"fedday", "fomc", "skip", "cal2", "NEW"}, gone      # used only at FTMO Standard, AIFO, Blueberry Flex and WSFunded; a missing one would stop the run
        N._P["NEW"] = {"": np.zeros(len(t), bool)}                           # Audacity and CMC have no news rule; FundingPips' simulator uses PLAN1015's own
        N.POOLS["now"] = (lo, hi)
        o = show(f"\nNQ {lo[:4]}-{int(hi[2:4]) - 1}", "now", h)
        if lo[:4] == "2016":
            g = {n: o[n] / base[n] - 1 for n in o}
            print("BUILDER CHECK " + ", ".join(f"{n} {v:+.1%}" for n, v in g.items()), "| ok" if max(map(abs, g.values())) <= .1 else "| NOT OK")
