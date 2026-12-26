"""CFDRELAY (docs/PREREG_CFDRELAY_20261226.md): uv run python -u -m scripts.cfdrelay_20261226 check | s1 | s2 [firm] | idle
The adopted simulators are turned into step-by-step accounts by editing their source text; `check` proves the edit changes nothing with the spare off."""
import inspect
import multiprocessing as mp
import os
import re
import sys
from dataclasses import replace

import numpy as np

ARGS = sys.argv[1:]                                                         # some imports below overwrite sys.argv

import scripts.cfdagree_20261225 as A
import scripts.cfdfair_20261225 as X
import scripts.firms_rules_20261225 as R

N = R.N
DAY = N.DAY
FP = "FundingPips 10K"


def sub(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a)
    return s.replace(a, b)


MESSY = """        if not funded and W.spare and p["eff"][i] < .5:                     # CFDRELAY2: the spare on a messy morning
            rk *= W.mc
            if not rk:
                continue
"""


COSTLIM = bool(os.environ.get("COSTLIM"))                                  # CFDHIDDEN part D: the trade's own cost counts toward the loss limits


def gen_firms():
    s = inspect.getsource(R.run)
    if COSTLIM:
        s = sub(s, "q * MAE[i], q * MFE[i]", "q * MAE[i] + cost, q * MFE[i]")
    s = sub(s, 'def run(path, F, a, edge="66"):', 'def gen_f(W, F, a, edge="66", second=False):')
    s = sub(s, "ev, reqs = [(lo, -F.fee)], []", "ev, reqs = W.ev, W.req")
    s = sub(s, "repr(path[:60])", "repr(W.path[:60])")
    s = sub(s, "    plain = F\n", "    plain = F\n    if second and plain.up:\n        F = plain.up[1] if W.pot(W.t) >= plain.up[0] * plain.fee else plain\n    W.fee[W.me] = F.fee\n    if not second:\n        ev.append((lo, -F.fee))\n")
    s = re.sub(r"\bever\b", "W.ever", s)
    s = sub(s, "struck, due, start, W.ever = False, None, -1, False", "struck, due, start = False, None, -1")
    s = sub(s, "npay, peak, W.ever, kept", "npay, peak, kept")
    s = sub(s, "    for i, sh in path:\n", "    did = False\n    while True:\n        i, sh, go = yield did, ph == last\n        did = False\n")
    s = sub(s, "        funded = ph == last\n        if funded and not F.qdays:\n",
            "        funded = ph == last\n        if not go:                                                          # another account trades today: only a due request\n"
            "            if funded and opn and not F.qdays and due is not None and t0 >= due and ready():\n                pay(t0)\n                done = N.wd_add(day, proc)\n                start = done + 1 if proc else -1\n"
            "                due = None if cyc else (done + F.every) * DAY + t0 % DAY\n            continue\n        if funded and not F.qdays:\n")
    s = sub(s, "        if tiny:\n            rk = .001\n", MESSY + "        did = True\n        if tiny:\n            rk = .001\n")
    s = sub(s, "                ev.append((t1, -F.fee))\n", "                W.failed(t1, F.fee)\n")
    i = s.index("    if ph == last and not opn and not F.qdays:")
    return s[:i]


def gen_fp():
    s = inspect.getsource(N.run)
    if COSTLIM:
        s = sub(s, "u * MAE[i], u * MFE[i]", "u * MAE[i] + cost, u * MFE[i]")
    s = sub(s, 'def run(path, a, edge="66"):', 'def gen_p(W, a, edge="66", second=False):')
    s = sub(s, "    three = a.first3 > 0\n", "    three = a.first3 > 0 or second and W.pt >= a.n3 * FEE2 and a.v3\n")
    s = sub(s, "    ev = [(lo, -(FEE3 if three else FEE2))]\n    req, coming, pot, paid = [], [], ev[0][1], math.inf\n    first_chain, locked, big = True, None, math.inf",
            "    ev, req = W.ev, W.req\n    W.fee[W.me] = FEE3 if three else FEE2\n    if not second:\n        ev.append((lo, -W.fee[0]))\n        W.pt = -W.fee[0]\n    locked = None if not second else a.rf1 if W.pt >= a.n1 * FEE2 else a.rf0")
    s = sub(s, "er = a.first3 if three else a.er\n", "er = (a.first3 or a.er3) if three else a.er\n")
    s = sub(s, "nonlocal bal, pot, big, paid, base", "nonlocal bal, base")
    s = sub(s, "    for i, sh in path:\n", "    did = False\n    while True:\n        i, sh, go = yield did, funded\n        did = False\n")
    for v, w in (("pot", "pt"), ("coming", "coming"), ("paid", "paid"), ("big", "big"), ("first_chain", "chain")):
        s = re.sub(rf"(?<![.\w]){v}\b", "W." + w, s)
    s = sub(s, "            if day < start_day:\n                continue\n            if not a.open:\n",
            "            if day < start_day:\n                continue\n            if not go:\n                if due is not None and t0 >= due and part():\n                    pay(t0, t0)\n                    req_n += 1\n                    done = wd_add(day, a.proc)\n"
            "                    start_day = done + 1\n                    due = None if a.cyc else (done + 14) * DAY + t0 % DAY\n                continue\n            if not a.open:\n")
    s = sub(s, "        if (a.cf if funded else a.cc) and p[", "        if not go:\n            continue\n        if (a.cf if funded else a.cc) and p[")
    s = sub(s, "        u = math.floor(min(rk * K", MESSY + "        did = True\n        u = math.floor(min(rk * K")
    s = sub(s, "            ev.append((t1, -fee))\n            W.pt -= fee\n", "            W.failed(t1, fee)\n")
    i = s.index("    if funded and not a.open:\n        while due")
    return s[:i]


exec(gen_firms(), R.__dict__)
exec(gen_fp(), N.__dict__)


class World:
    """the money and the calendar shared by the accounts; keep = plain fees that must stay ahead after buying a spare (None = no spare)"""

    def __init__(self, path, F, a, edge, keep, mc=1.):
        self.path, self.F, self.keep = path, F, keep
        self.ev, self.req, self.coming = [], [], []
        self.pt, self.paid, self.big, self.chain, self.ever = 0., np.inf, np.inf, True, False
        self.fee, self.me, self.t, self.owed, self.idle, self.days = {}, 0, 0, {}, 0, 0
        self.mk = lambda second: R.gen_f(self, F, a, edge, second) if F else N.gen_p(self, a, edge, second)
        self.maxday, self.full, self.mc, self.spare = 0, False, mc, False
        self.unit = F.fee if F else N.FEE2
        self.size = F.size if F else N.K

    def pot(self, t):
        return sum(v for w, v in self.ev if w <= t)

    def failed(self, t, fee):
        """an account failed: its replacement is paid at once unless the other account is alive"""
        other = [k for k in self.acc if k != self.me and k not in self.owed]
        if other:
            self.owed[self.me] = fee
        else:
            self.buy(t, fee)

    def buy(self, t, fee):
        self.ev.append((t, -fee))
        self.pt -= fee

    def run(self):
        ent, lo, hi = N._P["ent"], *(int(np.datetime64(N._P[k], "m").astype("int64")) for k in ("LO", "HI"))
        self.acc, self.bought, self.state = {0: self.mk(False)}, {0: 0}, {}
        self.state[0] = next(self.acc[0])[1]
        n = 0
        for i, sh in self.path:
            t0 = ent[i] + sh * DAY
            if t0 < lo or t0 >= hi:
                continue
            self.t = t0
            if self.keep is not None:
                pot = self.pot(t0)
                got = any(v > 0 and w <= t0 for w, v in self.ev)
                for k in list(self.owed):
                    if len(self.owed) == len(self.acc) or pot - self.owed[k] >= self.keep * self.unit:
                        fee = self.owed.pop(k)
                        self.buy(t0, fee if not self.full else N.FEE3 if fee > N.FEE2 else N.FEE2)
                        n += 1
                        self.bought[k] = n
                if len(self.acc) == 1 and got and pot - self.unit * 1.5 >= self.keep * self.unit:
                    self.me = 1
                    self.acc[1] = self.mk(True)
                    self.state[1] = next(self.acc[1])[1]
                    self.buy(t0, self.fee[1])
                    n += 1
                    self.bought[1] = n
            go, cnt = True, 0
            for k in sorted((k for k in self.acc if k not in self.owed), key=lambda k: (not self.state[k], self.bought[k])):
                self.me = k
                self.spare = any(self.state[x] for x in self.acc if x != k and x not in self.owed)
                did, self.state[k] = self.acc[k].send((i, sh, go))
                go = go and not did
                cnt += did
            self.maxday = max(self.maxday, cnt)
            self.days += 1
            self.idle += go
        self.ev.sort(key=lambda x: x[0])
        return self.ev, self.req, lo


def job(j):
    n, F, a, e, q, s, keep, *mc = j
    out = []
    for p in N.paths(q, s):
        w = World(p, F, a, e, keep, *mc)
        out.append((*N.stats(w.run()), w.idle / max(w.days, 1)))
    return j, np.array(out)


def many(jobs):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, jobs, chunksize=1))


def arms():
    now = R.setup()
    A.rules()
    v = {n: (R.FIRMS[n], now[n]) for n in now if n.endswith("10K")}
    if COSTLIM:                                                             # CFDHIDDEN F3: 1% limits as an immediate loss of the account
        for n in ("FXIFY Pay Later 200K 10K", "Blueberry Flex 10K"):
            F, x = v[n]
            v[n] = (replace(F, daily=.01, evals=tuple((e[0], .01, *e[2:]) for e in F.evals) if "Flex" in n else F.evals), x)
    v[FP] = (None, replace(A.BASE, st=1, ask=True, now=True, rs=2, **A.VER["A"]))
    return v


ends = lambda F, a, quick: a if not quick else replace(a, end=1) if F else replace(a, **N.QUICK)
show = lambda o: f"{o[:, 0].mean():6,.0f} | day {N.med(o[:, 2]):3.0f} | cash {N.med(o[:, 3]):4.0f} / {N.med(o[:, 3], .95):5.0f} | year 1 {np.median(o[:, 4]):6,.0f} | red {np.mean(o[:, 4] < 0):5.1%} | fees {o[:, 5].mean():5,.0f} | no trade {o[:, -1].mean():4.0%}"

if __name__ == "__main__":
    R.load()
    V, mode = arms(), ARGS[0]
    if mode == "check":
        for n, (F, a) in V.items():
            bad, idle = 0, []
            for q in N.POOLS:
                for p in N.paths(q, 931, 30):
                    w = World(p, F, a, "66", None)
                    x, y = w.run(), N.stats(R.run(p, F, a) if F else N.run(p, a))
                    bad += not np.allclose(N.stats(x), y, equal_nan=True)
                    idle.append(w.idle / w.days)
            print(f"{n:26s} different histories: {bad} of 60 | evenings without a trade {np.mean(idle):.0%}", flush=True)
    ACC = [n for n in V if not n.startswith("AIFO")]                        # AIFO: one account only
    if mode == "s1":
        SS, KEEP = range(931, 935), (0, 1, 2, 4)
        r = many([(n, *V[n], "66", q, s, k) for n in ACC for q in N.POOLS for s in SS for k in (None, *KEEP)])
        al = lambda n, q, k: np.concatenate([r[(n, *V[n], "66", q, s, k)] for s in SS])
        for n in ACC:
            ok = {}
            for q in N.POOLS:
                print(f"{n:24s} {q} now       {show(al(n, q, None))}")
            for k in KEEP:
                g = {q: X.gain(al(n, q, None), al(n, q, k))[0] for q in N.POOLS}
                w = {q: X.worse(al(n, q, None), al(n, q, k)) for q in N.POOLS}
                for q in N.POOLS:
                    print(f"{n:24s} {q} keep {k}    {show(al(n, q, k))} | {g[q]:+.1%} {w[q] or 'not worse'}")
                if not any(w.values()) and min(g.values()) >= .03:
                    ok[k] = min(g.values())
            print(f"PICK|{n}|{max(ok, key=ok.get) if ok else 'none'}", flush=True)
    if mode == "s2":
        import time
        picks = {x.split("|")[1]: int(x.split("|")[2]) for x in open("docs/jx_runs/cfdrelay_s1_20261226.txt") if x.startswith("PICK|") and "none" not in x}
        picks = {n: k for n, k in picks.items() if len(ARGS) < 2 or n.startswith(ARGS[1])}
        SS = {n: range(941, 953 if n == FP else 947) for n in picks}
        r = many([(n, V[n][0], ends(*V[n], z), e, q, s, k) for n, kk in picks.items() for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS[n] for k in (None, kk)])
        for n, kk in picks.items():
            fail = []
            al = lambda z, e, q, k: np.concatenate([r[(n, V[n][0], ends(*V[n], z), e, q, s, k)] for s in SS[n]])
            for z, t in enumerate(("slow", "quick")):
                for q in N.POOLS:
                    for e in ("66", "full", "bad"):
                        o, w = al(z, e, q, None), al(z, e, q, kk)
                        g, bad = X.gain(o, w)[0], X.worse(o, w)
                        if e == "66":
                            print(f"{n:22s} {t:5s} {q} now    {show(o)}\n{n:22s} {t:5s} {q} relay  {show(w)} | {g:+.1%} {bad or 'not worse'}")
                            fail += [f"{t} {q} {b}" for b in bad] + ([f"{t} {q} gain"] if g < .03 else [])
                        else:
                            print(f"{n:22s} {t:5s} {q} edge {e:4s} {o[:, 0].mean():6,.0f} -> {w[:, 0].mean():6,.0f}")
                            fail += [f"{t} {q} {e} profit"] if w[:, 0].mean() < o[:, 0].mean() else []
            print(f"RESULT {n} keep {kk}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)
    if mode == "extra":                                                     # what it looks like, and stresses that cannot change the verdict
        n, R_ = (FP, 4) if len(ARGS) < 2 else (next(x for x in V if x.startswith(ARGS[1])), int(ARGS[2]))
        F, a = V[n]
        for q in N.POOLS:
            for lab, keep, full in (("now", None, 0), ("relay", R_, 0), *((("relay, late replacements at full price", 4, 1),) if n == FP else ())):
                out, gap, npay, two, buys = [], [], [], [], []
                for s in (953, 954, 955):
                    for p in N.paths(q, s):
                        w = World(p, F, a, "66", keep)
                        if full:
                            w.full = True
                        ev, req, lo = w.run()
                        out.append((*N.stats((ev, req, lo)), w.idle / w.days))
                        t = sorted(x for x, v in ev if v > 0)
                        gap += list(np.diff(t) / DAY)
                        npay.append(len(t) / N._P["YRS"])
                        buys.append(sum(v < 0 for _, v in ev) / N._P["YRS"])
                        two.append(w.maxday)
                print(f"{q} {lab:40s} {show(np.array(out))} | payouts/yr {np.mean(npay):4.1f}, days between payouts typical {np.median(gap):3.0f}, 90% {np.percentile(gap, 90):3.0f}, longest-gap average "
                      f"{np.mean([g for g in gap if g > 30]):3.0f} ({np.mean(np.array(gap) > 60):.0%} over 60 days) | accounts bought/yr {np.mean(buys):.1f} | most trades on one day {max(two)}", flush=True)
    if mode in ("t1", "t2"):                                                # CFDRELAY2
        G = [(k, m) for k in (4, 8, 16) for m in (1., .5, 0.)]
        base = {n: (4, 1.) if n == FP else (None, 1.) for n in V}
        sel = [n for n in V if not n.startswith("AIFO") and (len(ARGS) < 2 or any(n.startswith(x) for x in ARGS[1].split(",")))]
    if mode == "t1":
        SS = range(961, 964)
        r = many([(n, *V[n], "66", q, s, *k) for n in sel for q in N.POOLS for s in SS for k in {base[n], *G}])
        al = lambda n, q, k: np.concatenate([r[(n, *V[n], "66", q, s, *k)] for s in SS])
        for n in sel:
            ok = {}
            for q in N.POOLS:
                print(f"{n:24s} {q} base        {show(al(n, q, base[n]))}")
            for k in G:
                if k == base[n]:
                    continue
                g = {q: X.gain(al(n, q, base[n]), al(n, q, k))[0] for q in N.POOLS}
                w = {q: X.worse(al(n, q, base[n]), al(n, q, k)) for q in N.POOLS}
                for q in N.POOLS:
                    print(f"{n:24s} {q} R{k[0]:<2d} M{k[1]:<4.1f}   {show(al(n, q, k))} | {g[q]:+.1%} {w[q] or 'not worse'}")
                if not any(w.values()) and min(g.values()) >= .03:
                    ok[k] = min(g.values())
            print(f"PICK2|{n}|{'%d,%.1f' % max(ok, key=ok.get) if ok else 'none'}", flush=True)
    if mode == "t2":
        pk = {x.split("|")[1]: x.strip().split("|")[2] for x in open("docs/jx_runs/cfdrelay2_s1_20261226.txt") if x.startswith("PICK2|") and "none" not in x}
        for n in (n for n in sel if n in pk):
            k, SS, fail = (int(pk[n].split(",")[0]), float(pk[n].split(",")[1])), range(971, 983), []
            r = many([(n, V[n][0], ends(*V[n], z), e, q, s, *c) for z in (0, 1) for e in ("66", "full", "bad") for q in N.POOLS for s in SS for c in (base[n], k)])
            al = lambda z, e, q, c: np.concatenate([r[(n, V[n][0], ends(*V[n], z), e, q, s, *c)] for s in SS])
            for z, t in enumerate(("slow", "quick")):
                for q in N.POOLS:
                    for e in ("66", "full", "bad"):
                        o, w = al(z, e, q, base[n]), al(z, e, q, k)
                        g, bad = X.gain(o, w)[0], X.worse(o, w)
                        if e == "66":
                            print(f"{n:22s} {t:5s} {q} base   {show(o)}\n{n:22s} {t:5s} {q} relay  {show(w)} | {g:+.1%} {bad or 'not worse'}")
                            fail += [f"{t} {q} {b}" for b in bad] + ([f"{t} {q} gain"] if g < .03 else [])
                        else:
                            print(f"{n:22s} {t:5s} {q} edge {e:4s} {o[:, 0].mean():6,.0f} -> {w[:, 0].mean():6,.0f}")
                            fail += [f"{t} {q} {e} profit"] if w[:, 0].mean() < o[:, 0].mean() else []
            print(f"RESULT2 {n} R {k[0]} M {k[1]}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)
