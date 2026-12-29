"""DAY1 (docs/PREREG_DAY1_20261229.md): a smallest trade by hand on the day the funded account opens, at the other $10K accounts.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.day1_20261229 check | run NAME.. | table NAME.."""
import multiprocessing as mp
import sys
from dataclasses import dataclass, fields, replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.nextfirm_20261229 as Q

K10, M, R, N, X = Q.K10, Q.M, Q.R, Q.N, Q.X
A = ("FTMO Swing 10K", K10.AUD, "BrightFunded 10K", "Blueberry Prime 10K", "Blueberry Flex 10K", "WSFunded Ultra 10K", "AIFO 2-Step 10K")
s = Q.s
CYC = "due = None if cyc else (done + F.every) * DAY + t0 % DAY"
assert s.count(CYC) == 5, s.count(CYC)
s = s.replace(CYC, "due = None if cyc and not F.hand else (done + F.every) * DAY + t0 % DAY")
s = M.sub(s, "        bal = F.buffer * K + kept\n", "        bal = F.buffer * K + kept - (1. if F.hand else 0.)\n")
s = M.sub(s, "def run_n(", "def run_d(")
exec(s, R.__dict__)


@dataclass(frozen=True)
class Firm(Q.Firm):
    hand: bool = False                                                      # B: every later payout cycle too starts by hand on the day the account trades again ($1)


def firm(F, **k):
    f = {x.name: getattr(F, x.name) for x in fields(F)}
    if f["up"]:                                                             # AIFO's paid upgrades: the later accounts too
        f["up"] = (f["up"][0], firm(f["up"][1], **k))
    return Firm(**{**f, **k})


def setup():
    V = {n: v for n, v in K10.setup().items() if n in A}
    F, a, kw, plan = V["FTMO Swing 10K"]
    V["FTMO Swing 10K"] = (replace(F, wait=(4, 1)), a, kw, plan)                # FTMO's page: the review after the Verification takes 1 to 4 working days
    return {n: (firm(v[0]), *v[1:]) for n, v in V.items()}


def run(n, p, z=False, e="66", w="now"):
    F, a, kw, plan = V[n]
    F = F if w == "now" else firm(F, day1=True, hand=w == "B")
    return R.run_d(p, F, replace(a, end=1) if z else a, e, G=plan, cushion=-1e9, **kw)


def job(j):
    n, w, q, z, sd, e = j
    return j, np.array([N.stats(run(n, p, z, e, w)) for p in N.paths(q, sd)])


def chk(j):
    n, q, z, sd = j
    F, a, kw, plan = V0[n]
    return j, sum(not K10.G.same(R.run_s(p, F, replace(a, end=1) if z else a, "66", G=plan, **kw), run(n, p, z)) for p in N.paths(q, sd, 40))


def pool(f, J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(f, J, chunksize=1))


show = lambda x: (f"{x[:, 0].mean():6,.0f} a year | first year {x[:, 4].mean():6,.0f} | first money day {N.med(x[:, 2]):3.0f} (average {np.nanmean(x[:, 2]):5.1f}) | own cash {N.med(x[:, 3]):4.0f} / {N.med(x[:, 3], .95):5.0f} | "
                  f"first payout {np.nanmedian(x[:, 6]):4.0f} | red {np.mean(x[:, 4] < 0):5.1%}")

if __name__ == "__main__":
    V = setup()
    if ARGS[0] == "check":                                                  # without the hand trade: today's table to the cent (FTMO: with the corrected 4 days on both sides)
        V0 = {n: v for n, v in K10.setup().items() if n in A}
        F, *r = V0["FTMO Swing 10K"]
        V0["FTMO Swing 10K"] = (replace(F, wait=(4, 1)), *r)
        r = pool(chk, [(n, q, z, 2320) for n in A for q in N.POOLS for z in (False, True)])
        for n in A:
            print(f"{n:22s} histories that differ from today's table: {sum(v for k, v in r.items() if k[0] == n)} of 160")
    if ARGS[0] == "run":
        E, sd = ("66", "full", "bad"), range(2321, 2327)
        for n in [x for x in A if any(k in x for k in ARGS[1:])]:
            arms = ("B", "A") if n == "BrightFunded 10K" else ("A",)
            r = pool(job, [(n, w, q, z, s_, e) for w in ("now", *arms) for q in N.POOLS for z in (False, True) for e in E for s_ in sd if e == "66" or not z])
            al = lambda w, q, z, e: np.concatenate([r[n, w, q, z, s_, e] for s_ in sd])
            for w in arms:
                print(f"## {n}, {w}")
                bad = []
                for e in E:
                    for z in (False, True) if e == "66" else (False,):
                        for q in N.POOLS:
                            o, x = al("now", q, z, e), al(w, q, z, e)
                            g, v = x[:, 0].mean() / o[:, 0].mean() - 1, X.worse(o, x) if e == "66" else []
                            d = np.nanmean(x[:, 2]) - np.nanmean(o[:, 2])
                            print(f"  {e:4s} {q} {('slow', 'quick')[z]:5s} now {show(o)}\n{'':18s}new {show(x)} | {g:+.1%}, {d:+.1f} days {v or 'not worse'}", flush=True)
                            lab = f"{e} {q} {('slow', 'quick')[z]}"
                            bad += [f"{lab}: {v}"] if v else []
                            bad += [f"{lab}: profit {g:+.1%}"] if g < 0 else []
                            bad += [f"{lab}: {d:+.1f} days"] if e == "66" and d >= 0 else []
                print(f"RESULT|{n}|{w}|{'PASS' if not bad else 'FAIL'}|{'; '.join(bad)}", flush=True)
