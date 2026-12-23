"""CFDBIG Part C (docs/PREREG_CFDBIG_20261223.md): start small, one account at a time, then fill each firm's own limit from payouts.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv GROW=base|stress|gate uv run python -u -m scripts.cfdbig_grow_20261223
"""
import datetime as dt
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdbig_20261223 as B
import scripts.cfdboot_20261223 as C
import scripts.cfddeep_firm_20261217 as FM

G, FP = C._G, C.FP
NH = int(os.environ.get("LAD_N", 200))
ER = {"fpips": .015, "fxify": .015, "venus": .01, "fin1": .02, "blue": .0075, "finpro": .02}      # Part A results
FEE = {"fxify": 5.0, "fpips": 666.0, "venus": 450.0, "fin1": 650.0, "blue": 605.0, "finpro": 914.0}
RES = {"fxify": 1029.0}
SMALL = {"fpips": (.5, 353.0, 0.0), "fxify": (.25, 5.0, 345.0)}
ORDER = ["fpips", "venus", "fxify", "fin1", "blue", "finpro"]
LIMIT = {"fpips": 4, "venus": 1, "fxify": 1, "fin1": 6, "blue": 1, "finpro": 6}
FIRM = {"fin1": "finotive", "finpro": "finotive"}
ADD = ["fpips", "finpro", "fin1"] * 6                          # order of extra copies once every type is open


class Lives:
    def __init__(self, pool, h, e, lock):
        self.path, self.e, self.c, self.f, self.lock = G["paths"][pool][h], e, {}, {}, lock
        for k in ORDER:
            if k == "finpro":
                continue
            R = {**C.rules_of(k), **({"tlock": True} if lock else {})}
            lv, er, rf = C.ACC[k][3][0], ER[k] if lock else C.ACC[k][1][0], C.ACC[k][1][1]
            sk = G["skip"] if k == "blue" else None
            self.f[k] = (R, C.lay(C.frame(R, lv[1], rf, e), self.path, sk), C.lay(C.frame(R, lv[0], er, e), self.path, sk))
        d = G["real"]
        a, (i, sh) = {**FP.arr(d), "mfe": d.mfe.to_numpy()}, self.path
        self.a = {q: a[q][i] for q in ("S", "px", "pts", "mae", "nz", "mfe")}
        self.a["day"] = np.array([x + dt.timedelta(int(s)) for x, s in zip(a["day"][i], sh)], dtype=object)

    def get(self, k, d):
        if (k, d) not in self.c:
            if k == "finpro":
                ev, lost = G["prolife"](self.a, "1-Step Pro", d.isoformat(), C.HI, ("risk", ER[k], C.ACC[k][1][1]), extra=self.e, events=True, tlock=self.lock)
                ev = [(x, a) for x, a in ev if a > 0]
            else:
                R, tf, te = self.f[k]
                ev, lost = G["life"](tf, R, d.isoformat(), C.HI, te=te)
                ev = [(np.datetime64(x, "D").astype(object), a) for x, a in ev[1:]]
                lost = None if lost is None else np.datetime64(lost, "D").astype(object)
            self.c[(k, d)] = (ev, lost)
        return self.c[(k, d)]


def grow(lv, cash0, copies, venus=True, stop=None, R=2.0, sync=False):
    """Day by day with only known information. stop = a firm pays this much in total, then nothing more and closes all."""
    t0 = dt.date.fromisoformat(C.LO)
    days = sorted(set(lv.a["day"]))
    cash, low, dead, marks = cash0, cash0, None, {}
    open_, npay, paid, shut, peak = [], 0, {}, set(), 0
    types = [k for k in ORDER if venus or k != "venus"]
    fm = lambda k: FIRM.get(k, k)
    for d in days:
        for a in open_:
            for x in [x for x in a["due"] if x[0] <= d]:
                a["due"].remove(x)
                if x[1] > 0:
                    f = fm(a["k"])
                    if f in shut:
                        continue
                    if stop and paid.get(f, 0.0) + x[1] > stop:
                        shut.add(f)
                        continue
                    paid[f] = paid.get(f, 0.0) + x[1]
                    npay += 1
                cash += x[1]
        open_ = [a for a in open_ if not (a["lost"] is not None and a["lost"] < d and not a["due"]) and fm(a["k"]) not in shut]
        live = [a for a in open_ if a["lost"] is None or a["lost"] >= d]
        cnt = {k: sum(a["k"] == k for a in live) for k in types}
        want = [k for k in types if cnt[k] == 0]
        if copies and not [k for k in want if fm(k) not in shut]:
            for k in ADD:
                if cnt[k] < LIMIT[k] and k not in want and (copies == 1 or paid.get(fm(k), 0.0) >= copies):
                    want.append(k)
        bought = 0
        for k in want:
            if fm(k) in shut:
                continue
            if len(live) >= 1 + npay or (copies and bought and cnt[k] >= 1 and not sync):       # a second copy waits for another day
                break
            z, fee, act = SMALL[k] if cash < 1e4 and k in SMALL else (1.0, FEE[k], RES.get(k, 0.0))
            res = sum(a["res"] for a in live if a["act"] > d) + act
            if cash - fee - res < R * sum(a["fee"] for a in live):
                continue
            cash -= fee
            ev, lost = lv.get(k, d)
            due = [(x + dt.timedelta(5), a * z * (1 - FM.FX)) if a > 0 else (x, -act) for x, a in ev]
            ad = next((x for x, a in ev if a < 0), dt.date(2100, 1, 1))
            a = dict(k=k, lost=lost, act=ad, fee=fee, res=act, due=due)
            open_.append(a)
            live.append(a)
            cnt[k] += 1
            bought += 1
        peak = max(peak, len(live))
        low = min(low, cash)
        if dead is None and not live and not any(a["due"] for a in open_) and cash < min((SMALL[k][1] + SMALL[k][2]) if k in SMALL else FEE[k] for k in types):
            dead = d
        for m in (365, 730):
            if m not in marks and (d - t0).days >= m:
                marks[m] = cash - cash0
    return marks.get(365), marks.get(730), cash - cash0, cash0 - low, dead is not None, peak, max(paid.values(), default=0.0)


BASE = [("today: no lock, one each", 5000.0, 0, 0, True, None), ("lock, one each", 5000.0, 1, 0, True, None), ("lock + copies", 5000.0, 1, 1, True, None),
        ("lock + copies, no Venus", 5000.0, 1, 1, False, None), ("today, start $3K", 3000.0, 0, 0, True, None), ("lock + copies, start $3K", 3000.0, 1, 1, True, None),
        ("lock + copies, no Venus, $3K", 3000.0, 1, 1, False, None)]
STRESS = [(f"{'copies' if c else 'one each'}, no Venus, each firm stops at ${s / 1e3:.0f}K", 5000.0, 1, c, False, s) for s in (25e3, 50e3, 100e3) for c in (0, 1)]

GATE = [(f"{n}, {'never stops' if not s else f'stops at ${s / 1e3:.0f}K'}", c0, 1, c, False, s) for c0 in (5000.0, 3000.0) for s in (None, 25e3, 50e3, 100e3)
        for n, c in (("one each", 0), ("copies after $10K", 1e4), ("copies after $20K", 2e4))]


def job(j):
    pool, e, h, cases = j
    lv = {q: Lives(pool, h, e, bool(q)) for q in {c[2] for c in cases}}
    return (pool, e, h), [grow(lv[lk], c0, cp, vn, st) for _, c0, lk, cp, vn, st in cases]


def setup():
    C.setup()
    d = G["real"]
    G["real"] = d.assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, d.pts))
    B.engine()
    s = B.pro_src()                                             # same patch, then cut at the account's end (as cfdladder)
    i = s.index("            s = None\n")
    s = s[:i] + "            return ev, d\n" + s[i:]
    ns = dict(FP.__dict__)
    exec(compile(s[:s.index("    ev.sort(key=lambda x: x[0])")] + "    return ev, None\n", "prolife", "exec"), ns)
    ns["LEV"] = 10.0
    G["prolife"] = ns["replay"]


def main():
    setup()
    cases = {"base": BASE, "stress": STRESS, "gate": GATE}[os.environ.get("GROW", "base")]
    pools = os.environ.get("POOLS", "16-23,24-26").split(",")
    es = [float(x) for x in os.environ.get("EX", "1").split(",")]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(q, e, h, cases) for q in pools for e in es for h in range(NH)], chunksize=2))
    for q in pools:
        for e in es:
            print(f"\n{q} pool, +{e:.0f} point, {NH} histories. own profit in cash: 1y 5%/median | 2y 5%/median | 2.8y 5%/median | worst own cash median/90% | wiped | below start after 2y | most accounts (median) | most paid by one firm")
            for n, c in enumerate(cases):
                x = np.array([r[(q, e, h)][n] for h in range(NH)], float)
                P = lambda i, v: np.percentile(x[:, i], v)
                print(f"  {c[0]:42s} {P(0, 5):>8,.0f} {P(0, 50):>8,.0f} | {P(1, 5):>8,.0f} {P(1, 50):>8,.0f} | {P(2, 5):>8,.0f} {P(2, 50):>9,.0f} | {P(3, 50):>6,.0f} {P(3, 90):>6,.0f}"
                      f" | {x[:, 4].mean():>4.0%} | {np.mean(x[:, 1] < 0):>4.0%} | {P(5, 50):>3.0f} | {P(6, 50):>8,.0f}")


if __name__ == "__main__":
    main()
