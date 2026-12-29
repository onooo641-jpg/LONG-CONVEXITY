"""The $10K table after the checks of 29 December (docs/PREREG_SAMEFIRM_20261229.md, part "Table"): pause and later-account risk as in the settings files, FundingPips' news and
pay-day fixes, the firms' free growth, the two new programmes. COSTLIM=1 uv run python -u -m scripts.firms10k_20261229 table [names] | costs | budget | same | audit | extras | aifo5"""
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]

import numpy as np

import scripts.samefirm_20261229 as M

G, R, N, T = M.G, M.R, M.N, M.T
FP, CMC, AUD = "FundingPips Flex 10K", "CMC Direct 10K", "Audacity 2-Step 10K"
SEEDS = lambda n: range(871, 877) if n == FP else range(311, 315)
PICK = {"CMC": dict(c1=.024, m1=1., f1=.024, g=()), "AUD": dict(c0=.024, m0=1., q0=1., f0=.018, k0=1, c1=.024, m1=1., f1=.024, g=())}      # the two stage-3 passes


def setup():
    """name -> (firm bought first, Arm, keywords for run_s, growth plan); FundingPips = plan C in its own simulator"""
    M.setup()
    v = {n: (F, replace(b, ask=True) if n in G.PLAN else b, {}, G.PLAN.get(n)) for n, (F, b) in M.NOW.items()}
    del v["Audacity Ability One 10K"]
    F, lv = M.CAND["Audacity 2-Step"][1], max(M.CAND["Audacity 2-Step"][2])
    a, rule = M.two_part(F, PICK["AUD"], lv)
    v[AUD] = (F, a, dict(rule=rule), G.PLAN["Audacity Ability One 10K"])
    P, a, kw = M.hybrid("H2 CMC", PICK["CMC"])
    v[CMC] = (P, a, kw, None)
    return {FP: None, **v}


def run(n, p, z=False, e="66", grow=True):
    if n == FP:
        return T.one(T.C.FP, None, None, 0, p, e, z)
    F, a, kw, plan = V[n]
    return R.run_s(p, F, replace(a, end=1) if z else a, e, G=plan if grow else None, **kw)


def job(j):
    n, q, z, s, w = j
    return j, np.array([N.stats(run(n, p, z, grow=w == "now")) for p in N.paths(q, s)])


def line(n, q, z, lab, x):
    d = [N.med(x[:, 2], v) for v in (.1, .25, .75, .9)]
    return (f"{n} | {q} | {('slow', 'quick')[z]} | {lab} | {x[:, 0].mean():,.0f}/yr | first money day {N.med(x[:, 2]):.0f} (10/25/75/90%: {'/'.join(f'{v:.0f}' for v in d)}) | first payout {np.nanmedian(x[:, 6]):.0f} | "
            f"own cash {N.med(x[:, 3]):.0f} / {N.med(x[:, 3], .95):.0f} | year 1 {np.median(x[:, 4]):,.0f} / {x[:, 4].mean():,.0f} | red {100 * np.mean(x[:, 4] < 0):.1f}% | fees/yr {x[:, 5].mean():,.0f}")


LOG = []


def audit(j):
    """every trade of an account: (funded, planned loss, open loss with costs, position / account)"""
    n, q, s = j
    LOG.clear()
    F, a, kw, plan = V[n]
    for p in N.paths(q, s, 60):
        R.run_a(p, F, a, "66", G=plan, **kw)
    return j, np.array(LOG, float)


def extra(j):
    """things counted separately: Finotive's fee back on day 30, BrightFunded's reward, FTMO with the rules of 17 December"""
    n, F, a, plan, q, z, s = j
    return (n, q, z, s), np.array([N.stats(R.run_s(p, F, replace(a, end=1) if z else a, "66", G=plan)) for p in N.paths(q, s)])


def costs(j):
    """profit a year with a 2.5% card fee on every purchase and $10 + 2% off every payout (as in CFDHIDDEN)"""
    n, q, s, on = j
    R.XFER = N.XFER = (10., .02) if on else ()
    out = []
    for p in N.paths(q, s):
        e = run(n, p)
        out.append(N.stats(([(t, v * (1.025 if on and v < 0 else 1.)) for t, v in e[0]], *e[1:])))
    return j, np.array(out)


def pay(j):
    """a fixed budget: (first payout came, its day, its size, first 365 days, long run) per history; a fee given back is no payout"""
    n, usd, q, z, s = j
    out = []
    for p in N.paths(q, s):
        v, d, k = T.money(run(n, p, z), usd + .5)
        out.append((len(k) > 0, d[k[0]] if len(k) else np.nan, v[k[0]] if len(k) else np.nan, v[d <= 365].sum()))
    return j, np.array(out, float)


if __name__ == "__main__":
    V = setup()
    LINE = "net, mae, mfe = q * PTS[i] - cost, q * MAE[i] + cost, q * MFE[i]"
    R.LOG = LOG
    exec(M.sub(M.sub(M.s, "def run_s(", "def run_a("), LINE, LINE + "\n        LOG.append((funded, q * S[i] / K, mae / K, q * PX[i] / K))"), R.__dict__)
    pool = lambda f, J: dict(mp.get_context("fork").Pool(4).imap_unordered(f, J, chunksize=1))
    if ARGS[0] == "table":
        names = [n for n in V if len(ARGS) < 2 or any(a in n for a in ARGS[1:])]
        J = [(n, q, z, s, w) for n in names for q in N.POOLS for z in (False, True) for s in SEEDS(n) for w in (("now", "no growth") if n != FP and V[n][3] else ("now",))]
        r = pool(job, J)
        for n in names:
            for w in ("now", "no growth"):
                for z in (False, True):
                    for q in N.POOLS:
                        k = [(n, q, z, s, w) for s in SEEDS(n)]
                        if k[0] in r:
                            print(line(n, q, z, w, np.concatenate([r[x] for x in k])), flush=True)
    if ARGS[0] == "costs":
        r = pool(costs, [(n, q, s, on) for n in V for q in N.POOLS for s in SEEDS(n) for on in (0, 1)])
        for n in V:
            for q in N.POOLS:
                a, b = (np.concatenate([r[n, q, s, on] for s in SEEDS(n)]) for on in (0, 1))
                print(f"{n:26s} {q} | before costs {a[:, 0].mean():6,.0f} a year | after {b[:, 0].mean():6,.0f} ({b[:, 0].mean() / a[:, 0].mean() - 1:+.1%}) | own cash {N.med(a[:, 3]):.0f} -> {N.med(b[:, 3]):.0f} | below zero after a year {np.mean(b[:, 4] < 0):.1%}", flush=True)
    if ARGS[0] == "budget":                                                 # what a limited budget buys: FundingPips two tries against the two new plans
        for n, usd in ((FP, 154), (AUD, 79), (AUD, 158), (CMC, 149), (CMC, 298)):
            for q in N.POOLS:
                for z in (False, True):
                    x = np.concatenate([v for _, v in sorted(pool(pay, [(n, usd, q, z, s) for s in range(2231, 2235)]).items())])
                    print(f"{n:22s} ${usd} {q} {('slow', 'quick')[z]:5s} | payout {x[:, 0].mean():5.1%} | day {np.nanmedian(x[:, 1]):3.0f} | first payout {np.nanmedian(x[:, 2]):5.0f} | first year {x[:, 3].mean():6,.0f} | below zero {np.mean(x[:, 3] < 0):5.1%} | "
                          f"paid by day 30/45/60/90/120: {' / '.join(f'{np.mean(x[:, 1] <= v):.0%}' for v in (30, 45, 60, 90, 120))}", flush=True)
    if ARGS[0] == "same":                                                   # every account with the same $158 (Jx prepares $154; $158 gives the $79 accounts two tries)
        F, a, kw, pl = V["AIFO 2-Step 10K"]
        V["AIFO 10K at $5 a lot"] = (F, replace(a, com=5.), kw, pl)
        r = pool(pay, [(n, 158, q, False, s) for n in V for q in N.POOLS for s in range(2231, 2235)])
        for n in V:
            for q in N.POOLS:
                x = np.concatenate([r[n, 158, q, False, s] for s in range(2231, 2235)])
                print(f"{n:26s} {q} | payout {x[:, 0].mean():5.1%} | day {np.nanmedian(x[:, 1]):3.0f} | first payout {np.nanmedian(x[:, 2]):5.0f} | first year {x[:, 3].mean():6,.0f} | below zero {np.mean(x[:, 3] < 0):5.1%} | "
                      f"paid by day 60/90/120: {' / '.join(f'{np.mean(x[:, 1] <= v):.0%}' for v in (60, 90, 120))}", flush=True)
    if ARGS[0] == "audit":
        for n in (AUD, CMC):
            r = pool(audit, [(n, q, s) for q in N.POOLS for s in range(331, 335)])
            x = np.concatenate(list(r.values()))
            for f, lab in ((0, "challenge"), (1, "funded")):
                y = x[x[:, 0] == f]
                print(f"{n:22s} {lab:9s} {len(y):6d} trades | planned loss middle {np.median(y[:, 1]):.2%}, most {y[:, 1].max():.2%} | open loss 99% {np.quantile(y[:, 2], .99):.2%}, worst {y[:, 2].max():.2%} | "
                      f"position x account: middle {np.median(y[:, 3]):.1f}, 99% {np.quantile(y[:, 3], .99):.1f}, most {y[:, 3].max():.1f}")
    if ARGS[0] == "aifo5":                                                  # AIFO's commission is not published: $5 a lot at $1 a point = 5 points a trade
        F, a, _, pl = V[n := "AIFO 2-Step 10K"]
        r = pool(extra, [(c, F, replace(a, com=c), pl, q, False, s) for c in (0., 5.) for q in N.POOLS for s in range(311, 315)])
        for c in (0., 5.):
            for q in N.POOLS:
                print(line(n, q, False, f"${c:.0f} a lot", np.concatenate([r[c, q, False, s] for s in range(311, 315)])), flush=True)
    if ARGS[0] == "extras":
        fi, bf, ft = "Finotive 1-Phase 10K", "BrightFunded 10K", "FTMO Swing 10K"
        E1 = R.E1
        X = {"Finotive now": V[fi][:2], "Finotive, fee back on day 30": (replace(V[fi][0], r30=1), V[fi][1]),
             "BrightFunded now": V[bf][:2], "BrightFunded with the reward": (replace(V[bf][0], bonus=(.10, .0195)), V[bf][1]),
             "FTMO now": V[ft][:2], "FTMO with 6% and 3%": (replace(V[ft][0], evals=(E1(.10, .03, .10, 4), E1(.06, .03, .10, 4)), daily=.03), V[ft][1])}
        pl = lambda n: V[fi if n[0] == "F" and n[1] == "i" else bf if n[0] == "B" else ft][3]
        r = pool(extra, [(n, F, a, pl(n), q, z, s) for n, (F, a) in X.items() for q in N.POOLS for z in (False, True) for s in range(311, 315)])
        for n in X:
            for z in (False, True):
                for q in N.POOLS:
                    print(line(n, q, z, "-", np.concatenate([r[n, q, z, s] for s in range(311, 315)])), flush=True)
