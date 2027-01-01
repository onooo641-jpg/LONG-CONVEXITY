"""CALMVALUE (calculation, no market tested): how good must a calm trade (win or lose one stop of 0.25 M) on the skipped messy mornings be to help the first year?
SOCKET=... python3 -I scripts/simrun.py scripts.calmvalue_20270101 RISK WHERE ACCOUNT|ACCOUNT.. (RISK = its risk against the bot's; WHERE = idle: every morning on which the bot is idle, first: challenges until the first payout is asked for, funded; FP = plan C).
Later challenges keep the bot's own messy-morning trades: there they are not idle mornings."""
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.finestop_20261231 as F

Q = F.Q
MEANS, SEEDS = (0., .05, .10, .15), range(3053, 3057)


def made_up(base, m, rho, g):
    """messy mornings get a win or a loss of one stop (0.25 M), shuffled, averaging m stops after costs; rho = its risk against the bot's"""
    x, messy = base.copy(), np.flatnonzero(base[:, 6] <= 0)
    Sc, px = .25 * Q.RNG[messy], base[messy, 1]
    cost = ((px / Q.PX0 + Q.N._P["FRAC"] * px) / Sc)
    p = (1 + m + cost.mean()) / 2
    win = g.permutation(len(messy)) < round(p * len(messy))
    x[messy, 0], x[messy, 2] = Sc / rho, np.where(win, Sc, -Sc)
    x[messy, 3], x[messy, 4] = np.where(win, .5 * Sc, Sc), np.where(win, Sc, .5 * Sc)
    x[messy, 5:] = 1., 1.
    return x, p


def hook():
    """as Q.hook, with a third set of trades for the challenges after the first payout"""
    E, G = Q.G.E, Q.G
    line = "        day = t0 // DAY\n"
    x = E.sub(Q.A.T.x, line, line + "        S, PX, PTS, MAE, MFE, eff = p['fu'] if funded else p['ch'] if W.paid == np.inf else p['lc']\n")
    exec(x.replace('p["eff"][i]', "eff[i]"), Q.N.__dict__)
    s = E.sub(G.s, line, line + "        S, PX, PTS, MAE, MFE, eff = p['fu'] if ph == last else p['ch'] if not ever else p['lc']\n")
    assert "eff2" not in Q.N._P
    exec(s.replace('p.get("eff2", p["eff"])[i]', "eff[i]").replace('p["eff"][i]', "eff[i]"), G.R.__dict__)


def job(j):
    n, a, where, q, z, e, s, k = j
    G, P, now = F.G, Q.N._P, ("now", e)
    Q.use(*F.TAB[now])
    hook()
    P["lc"], P["ch"], P["fu"] = Q.six(now), Q.six((a, e) if where in ("idle", "first") else now), Q.six((a, e) if where in ("idle", "funded") else now)
    f = (lambda p: G.first(n, p, "66", z, Q.A.never)[::2]) if n == G.FP else (lambda p: Q.A.life(n, "B", p, "66", z))
    return j, np.array([Q.A.totals(*f(p), Q.BUDGET[n]) for p in G.T.paths_y(q, s, k, Q.A.WEEKS)], float)


def plain(x, base):
    """as Q.table, but the made-up rows keep their size (the 57% haircut is already inside m)"""
    a, b = Q.table(x, Q.W), Q.table(x, [1., 1.])
    return {k: np.where(base[:, 6] > 0, a[k], b[k]).tolist() for k in a}


if __name__ == "__main__":
    base = F.setup()
    G = F.G
    arms = {}
    for m in MEANS:
        x, p = made_up(base, m, float(ARGS[0]), np.random.default_rng(7))
        F.TAB[m, "66"] = plain(x, base), x[:, 6]
        arms[m] = p
    for n in " ".join(ARGS[2:]).split("|"):
        n = G.FP if n == "FP" else n
        k = 400
        J = [(n, a, ARGS[1] if a != "now" else "all", q, False, "66", s, k) for a in ("now", *MEANS) for q in F.N.POOLS for s in SEEDS]
        with mp.get_context("fork").Pool(4) as p:
            r = dict(p.imap_unordered(job, J, chunksize=1))
        print(f"\n## {n}, calm trade at {ARGS[0]} x the bot's risk, {dict(idle='on all idle mornings', first='first challenges only', funded='funded account only')[ARGS[1]]}")
        for q in F.N.POOLS:
            b = None
            for a in ("now", *MEANS):
                y = np.concatenate([r[n, a, ARGS[1] if a != "now" else "all", q, False, "66", s, k] for s in SEEDS])
                b = Q.key(y)[0] if b is None else b
                print(f"{q} {'today' if a == 'now' else f'calm {a:+.2f} ({arms[a]:.0%} wins)':24s} {Q.show(y)} | {Q.key(y)[0] / b - 1:+.1%}", flush=True)
