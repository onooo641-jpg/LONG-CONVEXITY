"""NEXTFIRM (docs/PREREG_NEXTFIRM_20261229.md): one $10K account at a time; after the first payout the next one is bought at another firm.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.nextfirm_20261229 check | s1 | s2 NAME.."""
import multiprocessing as mp
import pickle
import sys
from dataclasses import dataclass, fields, replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdfair_20261225 as X
import scripts.firms10k_20261229 as K10

M, G, R, N, T, sub = K10.M, K10.G, K10.R, K10.N, K10.T, K10.M.sub
FP, CMC, AUD = K10.FP, K10.CMC, K10.AUD
S_ = T.S_

s = M.s
i0, i1 = s.index("                if plain.up:\n"), s.index("                isre = bool(F.off) and not isre\n")
s = s[:i0] + """                if later is not None and ever:
                    to = later if sum(v for w, v in ev if w <= t1) >= (1 + cushion) * later[0].fee else home
                    if to is not cur:                                           # the next account is another firm's
                        cur = to
                        F, a, G = to
                        plain, K, lvl, retry, isre = F, F.size, 0, True, True
                        last, cyc, risk = len(F.evals), F.cyc if a.cyc < 0 else a.cyc > 0, (F.risk[0] * a.er, F.risk[1] * a.rf, F.risk[1] * a.rf0 * a.rf)
                        wait, pwait, proc, arrive = ((v[e] if k in on else 0) for k, v in (("wait", F.wait), ("wait", F.pwait), ("proc", F.proc), ("arrive", F.arrive)))
                        first, daybal = F.every if F.first < 0 else F.first, F.daybal and "daybal" in on
                        frac = p["FRAC"] + (a.com + F.com) / 29919.25
                        nz, nw = p["NEW"][F.news], p["nw"] if a.nwait and F.news in ("5", "2") else {}
                        if log is not None:
                            log.append(("firm", t1, F.fee, sum(v for w, v in ev if w <= t1)))
                if plain.up:
                    F = plain.up[1] if sum(v for w, v in ev if w <= t1) >= plain.up[0] * plain.fee else plain
""" + s[i1:]
s = sub(s, "                cum, chain, gave = 0., 0., False\n", """                cum, chain, gave = 0., 0., False
                if F.day1 and ph == last and n and not F.qdays:                 # a smallest trade by hand on the day the funded account opens starts the payout clock ($1)
                    due = (start - 1 + first) * DAY
                    bal -= 1.
""")
s = sub(s, "def run_s(", "def run_n(")
s = sub(s, "later=None, lv0=()):\n", "later=None, lv0=(), cushion=0.):\n")
s = sub(s, "    plain = F\n", "    plain = F\n    home = cur = (F, a, G)\n")
exec(s, R.__dict__)


@dataclass(frozen=True)
class Firm(M.Firm):
    day1: bool = False                                                      # the payout clock starts by hand on the day the funded account opens


def firm(F, **k):
    f = {x.name: getattr(F, x.name) for x in fields(F)}
    if f["up"]:
        f["up"] = (f["up"][0], firm(f["up"][1], **k))
    return Firm(**{**f, **k})


def setup():
    V = {n: v and (firm(v[0]), v[1], {k: firm(x) if k == "later" else x for k, x in v[2].items()}, v[3]) for n, v in K10.setup().items()}
    K10.V = V
    F, x = firm(M.FPP["1-Step Flex"], day1=True), T.V[T.C.FP][1]
    risk = .014
    a = R.Arm(tab=((risk,) * 8,), rf=x.rf0 / F.risk[1], rf0=risk / x.rf0, cf=.5, cf2=.5, ask=True, st=1, nwait=True, pause=x.pause, g2=(x.n1, x.rf1 / x.rf0, x.pause))
    V[FP] = (F, a, dict(rule=lambda ph, b, clean, ev: risk if clean else 0.), None)                                            # plan C, without the $111 version
    P, b, kw, _ = V[CMC]
    kw = dict(kw)
    V[CMC] = (P, b, {**kw, "later": (kw["later"], b, None)}, None)
    f5 = lambda t: (t[0], replace(t[1], com=5.), t[3])
    L = {"CMC Classic": V[CMC][2]["later"], "Audacity 2-Step": (V[AUD][0], V[AUD][1], V[AUD][3]), "AIFO at $5 a lot": f5(V["AIFO 2-Step 10K"]),
         "Finotive": (V["Finotive 1-Phase 10K"][0], V["Finotive 1-Phase 10K"][1], V["Finotive 1-Phase 10K"][3]), "FundingPips": (F, a, None)}
    return V, L


def run(n, p, z=False, e="66", l=None, c=0., log=None, cut=()):
    """l = None: today's plan; otherwise the later firm"""
    if l is None and n == FP:
        return T.one(T.C.FP, None, None, 0, p, e, z)
    F, a, kw, plan = V[n]
    q = (lambda x: replace(x, end=1)) if z else (lambda x: x)
    kw = {**kw, "cushion": -1e9} if l is None else {**kw, "later": L[l], "cushion": c}
    if "later" in kw:
        k = kw["later"]
        kw["later"] = (k[0], q(replace(k[1], cut=cut) if cut else k[1]), k[2])
    return R.run_n(p, F, q(a), e, G=plan, log=log, **kw)


def job(j):
    n, l, c, q, z, sd, e = j[:7]
    return j, np.array([N.stats(run(n, p, z, e, l, c, cut=j[7] if len(j) > 7 else ())) for p in N.paths(q, sd)])


def pool(f, J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(f, J, chunksize=1))


show = M.show
own = {CMC: "CMC Classic", AUD: "Audacity 2-Step", "AIFO 2-Step 10K": "AIFO at $5 a lot", "Finotive 1-Phase 10K": "Finotive", FP: "FundingPips"}


def chk(j):
    kind, n, q, sd, z = j
    bad, x, y = 0, [], []
    for p in N.paths(q, sd, 40):
        if kind == "same":                                                  # later firm = the same firm
            F, a, kw, plan = V[n]
            F0, a0, kw0, plan0 = V0[n]
            b = (lambda v: replace(v, end=1)) if z else (lambda v: v)
            new = R.run_n(p, F, b(a), "66", G=plan, cushion=-1e9, **{**kw, "later": (kw["later"][0], b(kw["later"][1]), None) if "later" in kw else (F, b(a), plan)})
            bad += not G.same(R.run_s(p, F0, b(a0), "66", G=plan0, **kw0), new)
        else:
            F, a, kw, plan = V[FP]
            x.append(N.stats(R.run_n(p, F, replace(a, end=1) if z else a, "66", **kw)))
            b = replace(T.V[T.C.FP][1], er=.014, rf00=.014, cc=.5, v3=False)
            if z:
                b = replace(b, **N.QUICK)
            w = T.C.World(p, None, b, "66", None)
            w.first, w.rule, w.ea = True, None, None
            y.append(N.stats(w.run()))
    return j, (bad, np.array(x), np.array(y))


if __name__ == "__main__":
    V, L = setup()
    if ARGS[0] == "check":
        V0 = K10.setup()
        r = pool(chk, [("same", n, q, sd, z) for n in V if n != FP for q in N.POOLS for sd, z in ((2291, False), (2292, True))] + [("fp", FP, q, 2293, z) for q in N.POOLS for z in (False, True)])
        for n in V:
            if n != FP:
                print(f"{n:26s} histories that differ from today's table when the later firm is the same: {sum(v[0] for k, v in r.items() if k[1] == n)} of {40 * sum(k[1] == n for k in r)}")
        for k, (_, x, y) in sorted(r.items(), key=str):
            if k[0] == "fp":
                print(f"plan C without the $111 version {k[2]} {'quick' if k[4] else 'slow'}: general {show(x)}\n{'':46s} own     {show(y)} | profit {x[:, 0].mean() / y[:, 0].mean() - 1:+.2%}")
    if ARGS[0] == "s1":
        sd = range(2301, 2304)
        A = [(None, 0.)] + [(l, c) for l in L if l != "FundingPips" for c in (0., 2., 4.)]
        r = pool(job, [(FP, l, c, "16-23", False, s, "66") for l, c in A for s in sd])
        al = lambda l, c: np.concatenate([r[FP, l, c, "16-23", False, s, "66"] for s in sd])
        o = al(None, 0.)
        print(f"plan C today            {show(o)}")
        w = {(l, c): al(l, c) for l, c in A[1:]}
        for (l, c), x in sorted(w.items(), key=lambda v: -v[1][:, 0].mean()):
            print(f"then {l:16s} c {c:.0f} {show(x)} | {x[:, 0].mean() / o[:, 0].mean() - 1:+.1%} {X.worse(o, x) or 'not worse'}")
        ok = sorted((k for k in w if not X.worse(o, w[k])), key=lambda k: -w[k][:, 0].mean())
        if not ok or w[ok[0]][:, 0].mean() < 1.05 * o[:, 0].mean():
            print("STAGE1|KILLED")
        else:
            two = next((k for k in ok if k[0] != ok[0][0]), None)
            pickle.dump((ok[0], two), open(f"{S_}/nextfirm_pick.pkl", "wb"))
            print(f"STAGE1|goes on|{ok[0]}|runner-up {two}")
    if ARGS[0] == "s2":
        P1, P2 = pickle.load(open(f"{S_}/nextfirm_pick.pkl", "rb"))
        E, sd = ("66", "full", "bad"), range(2311, 2315)
        for n in [x for x in V if any(k in x for k in ARGS[1:])]:
            l, c = P1 if own.get(n) != P1[0] else P2
            J = [(n, *m, q, z, s, e) for m in ((None, 0.), (l, c)) for q in N.POOLS for z in (False, True) for e in E for s in sd if e == "66" or not z]
            r = pool(job, J)
            al = lambda m, q, z, e: np.concatenate([r[(n, *m, q, z, s, e)] for s in sd])
            print(f"## {n}, later {l}, c {c:.0f}")
            bad, gain = [], []
            for e in E:
                for z in (False, True) if e == "66" else (False,):
                    for q in N.POOLS:
                        o, x = al((None, 0.), q, z, e), al((l, c), q, z, e)
                        g, w = x[:, 0].mean() / o[:, 0].mean() - 1, X.worse(o, x)
                        print(f"  {e:4s} {q} {('slow', 'quick')[z]:5s} now {show(o)}\n{'':18s}new {show(x)} | {g:+.1%} {w or 'not worse'}", flush=True)
                        if e == "66":
                            gain.append(g)
                            bad += [f"{q} {('slow', 'quick')[z]}: {w}"] if w else []
                            bad += [f"{q} {('slow', 'quick')[z]}: only {g:+.1%}"] if g < .05 else []
                        elif g < 0:
                            bad.append(f"{e} {q}: {g:+.1%}")
            print(f"STAGE2|{n}|{'PASS' if not bad else 'FAIL'}|{l}|{', '.join(f'{g:+.1%}' for g in gain)}|{'; '.join(map(str, bad))}", flush=True)
