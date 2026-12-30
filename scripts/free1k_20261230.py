"""FREE1K (docs/PREREG_FREE1K_20261230.md): BrightFunded's free $1,000 challenge, one per person
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.free1k_20261230"""
import itertools
import multiprocessing as mp

import numpy as np

from scripts.simready import init

DAY = 1440


def one(p, rc, rf, cc, cf, keep, e="66"):
    """-> payouts [(day, dollars received)], passed"""
    P = N._P
    t, ent, eff = P["t"][e], P["ent"], P["eff"]
    lo = int(np.datetime64(P["LO"], "m").astype("int64"))
    funded, bal, lim, days, start, due, out = False, 0., -.06, 0, -1, None, []
    for i, sh in p:
        t0 = ent[i] + sh * DAY
        if t0 < lo or t0 // DAY < start:
            continue
        d = (t0 - lo) // DAY
        if funded and due is not None and d >= due:
            v = .8 * 1000 * (bal - keep)
            v -= 10 + .02 * v
            if v >= 25:
                out.append((d + 6, v))                                          # 4 working days
                bal, due = keep, d + 14
                if bal <= lim + 1e-9:
                    return out, True
        if eff[i] < .5 and (cf if funded else cc):
            continue
        u = (rf if funded else rc) / t["S"][i]                                  # share of the account per index point
        cost = u * P["FRAC"] * t["px"][i]
        net, lowest, high = u * t["pts"][i] - cost, u * t["mae"][i] - cost, u * t["mfe"][i] - cost
        lost = t["pts"][i] <= -.98 * t["S"][i]
        if funded and due is None:
            due = d + 30
        days += 1
        if lost:                                                                # the high came first, then the stop
            lim = min(0., max(lim, bal + high - .06))
        if bal + min(lowest, net) <= lim or min(lowest, net) <= -.03:
            return out, funded
        if not funded and bal + high >= .10 and not lost:
            net = max(net, .10 - bal)                                           # closed at the target
        bal += net
        lim = min(0., max(lim, bal - .06, bal - net + high - .06 if not lost else -1.))
        if bal <= lim:
            return out, funded
        if not funded and bal >= .10 - 1e-9:
            wait = max(0, 5 - days)                                             # missing trading days: tiny trades by hand
            funded, bal, lim, start = True, 0., -.06, N.wd_add(t0 // DAY, wait + 3)
    return out, funded


def job(j):
    a, q, sd, e = j
    r = []
    for p in N.paths(q, sd, 500):
        o, ok = one(p, *a, e)
        r.append((sum(v for d, v in o if d < 365), ok, bool(o), o[0][0] if o else np.nan, o[0][1] if o else np.nan))
    return j, np.array(r, float)


if __name__ == "__main__":
    N = init().N
    grid = list(itertools.product((.01, .014, .018, .024), (.007, .01, .014, .02), (0, 1), (0, 1), (0., .03, .06)))
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(job, [(a, "16-23", s, "66") for a in grid for s in (2821, 2822)], chunksize=4))
        m = sorted(((np.mean([r[a, "16-23", s, "66"][:, 0].mean() for s in (2821, 2822)]), a) for a in grid), reverse=True)
        print("best of", len(grid), "on 2016-23, first-year money per history: " + " | ".join(f"${v:.1f} {a}" for v, a in m[:4]), "| worst", f"${m[-1][0]:.1f}")
        a = m[0][1]
        f = dict(P.imap_unordered(job, [(a, q, s, e) for q in N.POOLS for s in (2823, 2824) for e in ("66", "full")], chunksize=1))
    for q in N.POOLS:
        for e in ("66", "full"):
            x = np.concatenate([f[a, q, s, e] for s in (2823, 2824)])
            print(f"{q} edge {e:4s}: passes {x[:, 1].mean():.0%} | any payout {x[:, 2].mean():.0%}, first one day {np.nanmedian(x[:, 3]):.0f}, ${np.nanmedian(x[:, 4]):.0f} | first-year money on average ${x[:, 0].mean():.1f}")
