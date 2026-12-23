"""CFDBOOT Addendum A (Venus payout stress) and Part 2 (growing from small cash), docs/PREREG_CFDBOOT_20261223.md.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv LAD=venus|grow uv run python -u -m scripts.cfdladder_20261223
"""
from __future__ import annotations

import copy
import datetime as dt
import inspect
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdboot_20261223 as C
import scripts.cfddeep_firm_20261217 as FM

G, L, FP = C._G, C.L, C.FP
ORDER = ["fxify", "fpips", "venus", "fin1", "blue", "finpro"]
FEE = {"fxify": 5.0, "fpips": 666.0, "venus": 450.0, "fin1": 650.0, "blue": 605.0, "finpro": 914.0}
RES = {"fxify": 1029.0}                          # kept aside while FXIFY's challenge is open
WEEKS, NH = 104, int(os.environ.get("LAD_N", 100))


# ---------------------------------------------------------------- Addendum A
def vjob(j):
    cell, cap, pool, e = j
    R = copy.deepcopy(G["venus0"])               # clean copy: a pool worker runs many jobs
    if cap in ("10K", "5K"):
        R["funded"]["caps"] = [float(cap[:-1]) * 1000] * 500
    if cap == "3 payouts":
        R["funded"]["caps"] = [1e12] * 3 + [0.0] * 500           # nothing more is paid after the third
    G["rules"]["venus"] = R
    if cap == "3 payouts":                                       # the account ends after payout 3: a new fee is due
        o = []
        te, tf = C.frame(R, 20, cell[0], e), C.frame(R, 20, cell[1], e)
        for p in G["paths"][pool][:200]:
            o.append(chain(C.lay(tf, p), C.lay(te, p), R, 3))
        return j, np.array(o)
    return j, np.array(C.runs("venus", pool, *cell, (20, 20), e, 200))


def life_src():
    """Audited engine, stopped at the first lost account (its last event is then not a new purchase)."""
    s = inspect.getsource(FM.firm_sim)
    old = '            ev.append((ex[i], -F["fee"]))\n            buys += 1\n            new_account()\n            continue\n'
    assert s.count(old) == 1
    s = s.replace(old, "            return ev, ent[i]\n")
    a = s.index("    yrs = (hi - lo).days / 365.25")
    return s[:a] + "    return ev, None\n"


def chain(tf, te, R, maxpay):
    """Accounts one after another; each ends at a loss or right after payout number maxpay. -> $/yr, dip."""
    lo, end = C.LO, C.HI
    cash = []
    start = tf.entry_ts.iloc[0]
    while start is not None:
        ev, lost = G["life"](tf[tf.entry_ts >= start], R, start.tz_localize(None), end, te=te[te.entry_ts >= start])
        p = [k for k, x in enumerate(ev[1:], 1) if x[1] > 0]
        stop = ev[p[maxpay - 1]][0] if len(p) >= maxpay else lost
        cash += [(np.datetime64(t), a) for t, a in ev if stop is None or t <= stop]
        nxt = tf.entry_ts[tf.entry_ts.dt.tz_localize(None) > np.datetime64(stop)] if stop is not None else []
        start = nxt.iloc[0] if len(nxt) else None
    s = np.cumsum([a for _, a in sorted(cash, key=lambda x: x[0])])
    yr = s[-1] / ((np.datetime64(end) - np.datetime64(lo)).astype(int) / 365.25)
    s = np.concatenate([[0.0], s])
    return (yr * (1 - FM.FX) if yr > 0 else yr), max(-float((s - np.maximum.accumulate(np.maximum(s, 0))).min()), 0.0)


# ---------------------------------------------------------------- Part 2
class Lives:
    """One history: outcome of an account bought on a given trading day, computed on demand."""

    def __init__(self, pool, h, e, blocked=()):
        self.path, self.e, self.c = G["paths"][pool][h], e, {}
        self.f = {}
        for k in ORDER:
            if k == "finpro":
                continue
            R = C.rules_of(k)
            er, rf = C.ACC[k][1]
            lv = C.ACC[k][3][0]
            sk = G["skip"] if k == "blue" else None
            self.f[k] = (R, C.lay(C.frame(R, lv[1], rf, e), self.path, sk), C.lay(C.frame(R, lv[0], er, e), self.path, sk))
        a = FP.arr(G["real"])
        i, sh = self.path
        self.a = {q: a[q][i] for q in ("S", "px", "pts", "mae", "nz")}
        self.a["day"] = np.array([x + dt.timedelta(int(s)) for x, s in zip(a["day"][i], sh)], dtype=object)
        FP.LEV = 10.0

    def get(self, k, d):
        """-> (list of (date, amount) after the purchase, date lost or None)."""
        if (k, d) not in self.c:
            if k == "finpro":
                ev, lost = G["prolife"](self.a, "1-Step Pro", d.isoformat(), C.HI, ("risk", *C.ACC[k][1]), extra=self.e, events=True)
                ev = [(x, a) for x, a in ev if a > 0]
            else:
                R, tf, te = self.f[k]
                ev, lost = G["life"](tf, R, d.isoformat(), C.HI, te=te)
                ev = [(np.datetime64(x, "D").astype(object), a) for x, a in ev[1:]]
                lost = None if lost is None else np.datetime64(lost, "D").astype(object)
            self.c[(k, d)] = (ev, lost)
        return self.c[(k, d)]


def grow(lv, cash0, R, names, one=False, small=False):
    """Day by day: receive money (5 days after a payout), buy while the reserve rule holds. -> own profit at 1y, 2y, worst cash, wiped."""
    t0 = dt.date.fromisoformat(C.LO)
    days = sorted(set(lv.a["day"]))
    days = [d for d in days if (d - t0).days < 7 * WEEKS]
    cash, low, wiped, y1 = cash0, cash0, None, None
    open_, due, npay = {}, [], 0
    for d in days:
        for x in [x for x in due if x[0] <= d]:
            cash += x[1]
            npay += x[1] > 0
            due.remove(x)
        for k in [k for k, v in open_.items() if v["lost"] is not None and v["lost"] < d]:
            del open_[k]
        for k in names:
            if k in open_:
                continue
            if one and len(open_) >= 1 + npay:
                break
            z, fee, act_ = SMALL[k] if small and cash < 1e4 and k in SMALL else (1.0, FEE[k], RES.get(k, 0.0))
            res = sum(v["res"] for v in open_.values() if v["act"] > d) + act_
            if cash - fee - res >= R * sum(v["fee"] for v in open_.values()):
                cash -= fee
                ev, lost = lv.get(k, d)
                ev = [(x, a * z if a > 0 else -act_) for x, a in ev]
                act = next((x for x, a in ev if a < 0), None)
                open_[k] = dict(lost=lost, act=act if act else dt.date(2100, 1, 1), fee=fee, res=act_)
                due += [(x + dt.timedelta(5) if a > 0 else x, a * (1 - FM.FX) if a > 0 else a) for x, a in ev]
        low = min(low, cash)
        if wiped is None and not open_ and not any(a > 0 for _, a in due) and cash < min(
                (SMALL[k][1] + SMALL[k][2]) if small and k in SMALL else FEE[k] + RES.get(k, 0.0) for k in names):
            wiped = d
        if y1 is None and (d - t0).days >= 365:
            y1 = cash - cash0
    return y1, cash - cash0, cash0 - low, wiped is not None


CASES = [(c, r, "all") for c in (1500.0, 3000.0, 5000.0, 10000.0) for r in (1.0, 2.0)] + [(1e9, 0.0, "all")]
CASES += [(c, 1.0, "no Venus") for c in (1500.0, 3000.0, 5000.0)] + [(1500.0, 0.0, "FXIFY only"), (3000.0, 1.0, "FXIFY + FundingPips")]
SETS = {"all": ORDER, "no Venus": [k for k in ORDER if k != "venus"], "FXIFY only": ["fxify"], "FXIFY + FundingPips": ["fxify", "fpips"]}


SMALL = {"fpips": (.5, 353.0, 0.0), "fxify": (.25, 5.0, 345.0)}         # size vs the full account, fee, activation
V1 = ["venus", "fpips", "fxify", "fin1", "blue", "finpro"]
V2 = ["fpips", "venus", "fxify", "fin1", "blue", "finpro"]
VAR = {"V0 base": (ORDER, {}), "V1 Venus first": (V1, {}), "V2 FundingPips first": (V2, {}), "V3 one by one": (ORDER, dict(one=True)),
       "V4 small sizes": (ORDER, dict(small=True)), "V5 one by one, small, FP first": (V2, dict(one=True, small=True))}
VCASES = [(v, c, nv) for nv in (False, True) for v in VAR for c in (3000.0, 5000.0)]


def bjob(j):
    pool, e, h = j
    lv = Lives(pool, h, e)
    return j, [grow(lv, c, 2.0, [k for k in VAR[v][0] if not (nv and k == "venus")], **VAR[v][1]) for v, c, nv in VCASES]


def plans(p):
    jobs = [(q, e, h) for q in C.POOLS for e in (1.0, 0.0) for h in range(NH)]
    r = dict(p.imap_unordered(bjob, jobs, chunksize=2))
    for q in C.POOLS:
        for e in (1.0, 0.0):
            print(f"\n{q} pool, +{e:.0f} point, {NH} histories: wiped out | 2y profit 5% / median | still down after 1y / 2y | median 1y profit")
            for n, (v, c, nv) in enumerate(VCASES):
                x = np.array([r[(q, e, h)][n] for h in range(NH)], float)
                print(f"  {v:32s} {'no Venus' if nv else 'all six':8s} start ${c:,.0f}: {x[:, 3].mean():>4.0%} | {np.percentile(x[:, 1], 5):>8,.0f} {np.median(x[:, 1]):>9,.0f}"
                      f" | {np.mean(x[:, 0] < 0):>4.0%} {np.mean(x[:, 1] < 0):>4.0%} | {np.median(x[:, 0]):>9,.0f}")


def gjob(j):
    pool, e, h = j
    lv = Lives(pool, h, e)
    return j, [grow(lv, c, r, SETS[s]) for c, r, s in CASES]


def main():
    C.setup()
    G["venus0"] = C.rules_of("venus")
    G["life"] = L.build_sim(life_src())
    s = inspect.getsource(FP.replay)
    i = s.index("            s = None\n")
    s = s[:i] + "            return ev, d\n" + s[i:]
    j = s.index("    ev.sort(key=lambda x: x[0])")
    ns = dict(FP.__dict__)
    exec(compile(s[:j] + "    return ev, None\n", "prolife", "exec"), ns)
    G["prolife"] = ns["replay"]
    with mp.get_context("fork").Pool(4) as p:
        if os.environ.get("LAD", "venus") == "venus":
            cells = [(.01, .01), (.015, .0125), (.02, .015)]
            caps = ["none", "10K", "5K", "3 payouts"]
            r = dict(p.imap_unordered(vjob, [(c, k, q, e) for c in cells for k in caps for q in C.POOLS for e in (0.0, 1.0)]))
            print("Venus 1-Step 100K, 200 histories: mean $/yr, 5%, share losing, cash 50% / 90%")
            for q in C.POOLS:
                for e in (0.0, 1.0):
                    for k in caps:
                        print(f"  {q} +{e:.0f}pt payouts {k:10s} " + "   ".join(
                            f"{c[0]:.1%}/{c[1]:.2%}: {t[0]:>7,.0f} {t[1]:>7,.0f} {t[2]:>4.0%} {t[3]:>5,.0f}/{t[4]:>5,.0f}"
                            for c in cells for t in [C.stat(r[(c, k, q, e)])]))
            return
        if os.environ["LAD"] == "plans":
            return plans(p)
        jobs = [(q, e, h) for q in C.POOLS for e in (0.0, 1.0) for h in range(NH)]
        r = dict(p.imap_unordered(gjob, jobs, chunksize=2))
    for q in C.POOLS:
        for e in (0.0, 1.0):
            print(f"\n{q} pool, +{e:.0f} point, {NH} histories of 2 years: own profit in cash after 1y (5% / median), 2y (5% / median), "
                  "worst own cash used (median / 90%), wiped out, still down after 2y")
            for n, (c, R, s) in enumerate(CASES):
                x = np.array([r[(q, e, h)][n] for h in range(NH)], float)
                nm = "buy all at once, re-buy always" if c > 1e8 else f"start ${c:,.0f}, reserve {R:g}x, {s}"
                print(f"  {nm:48s} {np.percentile(x[:, 0], 5):>9,.0f} {np.median(x[:, 0]):>9,.0f} | {np.percentile(x[:, 1], 5):>9,.0f} {np.median(x[:, 1]):>9,.0f}"
                      f" | {np.median(x[:, 2]):>7,.0f} {np.percentile(x[:, 2], 90):>7,.0f} | {x[:, 3].mean():>5.0%} {np.mean(x[:, 1] < 0):>5.0%}")


if __name__ == "__main__":
    main()
