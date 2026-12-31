"""TENONLY (docs/PREREG_TENONLY_20261231.md): every known $10K programme against plan C in the first year, at most $154 of own money.
uv run python -W ignore -m scripts.tenonly_20261231 list                      writes docs/jx_runs/tenonly_list_20261231.json
SOCKET=.. python3 -I scripts/simrun.py scripts.tenonly_20261231 check | s1 | s1b (survivors, rules read) | s1c (FXC, first payout capped) | s1d (amendment 1) | s2 (FXC, full test)"""
import dataclasses
import glob
import gzip
import json
import multiprocessing as mp
import os
import re
import sys

ARGS = sys.argv[1:]
LIST = "docs/jx_runs/tenonly_list_20261231.json"


def listed():
    """rows of the saved propfirmmap.com pages: (firm, plan, fee, activation, targets, daily limits, loss limits, trailing, split)"""
    P = {}
    for f in sorted(glob.glob("data/public/*render_*.json.gz"), key=os.path.basename):
        try:
            d = json.load(gzip.open(f))
        except (OSError, ValueError):
            continue
        for u, r in d.items() if isinstance(d, dict) else ():
            m = re.search(r"propfirmmap\.com/firms/([a-z0-9-]+)/?$", u)
            if m and isinstance(r, dict) and len(r.get("text", "")) > 1500:
                P[m.group(1)] = re.sub(r"\s+", " ", r["text"])
    head = re.compile(r"[$€]([\d,.]+)(?: (?:coupon \w+ price: )?\$([\d,.]+))?(?: all-in \$([\d,.]+) \+ \$([\d,.]+) activation)? \$(\d+(?:\.\d+)?)K (Instant|\d Steps?) ")
    out, odd = [], []
    for firm, t in P.items():
        ms = list(head.finditer(t))
        for i, m in enumerate(ms):
            if not 9 <= float(m.group(5)) <= 12.5:
                continue
            seg = t[m.end():(ms[i + 1].start() if i + 1 < len(ms) else m.end() + 420)][:460]
            num = lambda x: float(x.replace(",", "").rstrip("."))
            fee, act = (num(m.group(3)), num(m.group(4))) if m.group(4) else (num(m.group(1)), 0.)
            n = 0 if m.group(6) == "Instant" else int(m.group(6)[0])
            size = float(m.group(5)) * 1000
            cells = re.findall(r"P(\d): (.*?)(?= P\d: | \d\d(?:/\d\d)?%? |$)", seg)
            val = []
            for k, x in cells:
                p = re.search(r"(\d+(?:\.\d+)?)%", x)
                d = re.match(r"\$([\d ,]+)", x)
                val.append((int(k), float(p.group(1)) / 100 if p else num(d.group(1).strip().replace(" ", "")) / size if d else None, x))
            steps = max(n, 1)
            groups, cur = [], []
            for v in val:
                if cur and v[0] <= cur[-1][0]:
                    groups.append(cur)
                    cur = []
                cur.append(v)
            groups += [cur] if cur else []
            g = [[v[1] for v in x][:steps] for x in groups]
            if n and len(g) >= 3 and all(v for v in g[0]) and all(v for v in g[2]):
                tg, day, mx = g[0], [v or 1. for v in g[1]], g[2]
            elif n and len(g) == 2 and all(v for v in g[0]) and all(v for v in g[1]):
                tg, day, mx = g[0], [1.] * n, g[1]
            elif not n and g and [v for x in g for v in x if v]:
                w = [v for x in g for v in x if v]
                tg, day, mx = [], [w[-2] if len(w) > 1 else 1.], [w[-1]]
            else:
                odd.append((firm, seg[:140]))
                continue
            if n and (len(tg) != n or len(mx) != n):
                odd.append((firm, seg[:140]))
                continue
            day = (day + day * n)[:max(n, 1)]
            sp = re.search(r" (\d\d|100)(?:% |/\d\d |-\d\d% )", seg)
            sp = float(sp.group(1)) / 100 if sp and .5 <= float(sp.group(1)) / 100 <= 1 else .8
            out.append(dict(src="listed", firm=firm, plan=re.sub(r"\$?\d+K|P1:.*", "", seg[:60]).strip(), fee=fee, act=act, tg=tg, day=day, mx=mx, trail="trail" in seg.lower(), split=sp))
    return out, odd


def coded(prices):
    """programmes of CFDFIRMS3, CFDFIRMS4 and CFDDEEP at $10K"""
    argv, sys.argv = sys.argv, ["x"]
    os.environ.setdefault("CFDF4_BATCH", "1")
    import scripts.cfdfirms3_20261217 as F3
    P = {f"F3 {k}": v for k, v in F3.P.items()}
    import scripts.cfdfirms4_20261221 as F4
    P.update({f"F4 {k}": v for d in F4.BATCH.values() for k, v in d.items()})
    import scripts.cfddeep_firms_20261217 as FF
    P.update({f"FF {k}": (v[0] if isinstance(v, (tuple, list)) else v,) for k, v in FF.FIRMS.items()})
    sys.argv = argv
    out = []
    for k, v in P.items():
        d = v[0]
        if not isinstance(d, dict) or "funded" not in d:
            continue
        s, f = d["size"], d["funded"]
        fee, act = d["fee"], d.get("activation", 0.)
        small = fee <= 15
        out.append(dict(src="coded", firm=k, plan="", fee=fee if small else max(40., .15 * fee * 1e5 / s), act=.17 * act * 1e5 / s, tg=[e["target"] for e in d["evals"]], day=[e["daily"] for e in d["evals"]] or [f["daily"]],
                        mx=[e["dd"] for e in d["evals"]] or [f["dd"]], md=[e.get("min_days", 0) for e in d["evals"]], etr=[bool(e.get("trail")) for e in d["evals"]], trail=bool(f.get("trail")), split=f.get("split", .8),
                        fday=f["daily"], fdd=f["dd"], mode=list(f.get("mode", ("every", 14))), cons=f.get("cons") or 0., fd=f.get("min_days") or 0, buf=f.get("buffer") or 0., cap=f.get("float_cap") or 0., mp=f.get("min_pay") or 0.))
    return out


if __name__ == "__main__" and ARGS[0] == "list":
    a, odd = listed()
    b = coded(a)
    json.dump(a + b, open(LIST, "w"), indent=0)
    print(len(a), "listed rows of", len({x["firm"] for x in a}), "firms,", sum(x["act"] > 0 for x in a), "pay after passing,", sum(not x["tg"] for x in a), "instant;", len(b), "coded programmes; not readable:", len(odd))
    for o in odd:
        print("  ", *o)
    raise SystemExit

import numpy as np

import scripts.split_20261230 as Q
from scripts.simready import init

BUDGET = 154.5


def setup():
    global G, N, X, R
    G = Q.G = Q.A.G = init()
    N = Q.N = Q.A.N = G.N
    Q.A.T, Q.A.C = G.T, G.C
    X, R = G.X, G.R


def firm_of(d):
    """the programme for the general simulator; what is not known is taken in its favour"""
    k = len(d["tg"])
    md = d.get("md") or [0] * k
    ev = tuple(R.E1(d["tg"][i], d["day"][i], d["mx"][i], md[i], 0) for i in range(k))
    mode = d.get("mode") or ["every", 14]
    x = dict(every=int(mode[1]), first=-1)
    if mode[0] != "every":                                                  # on demand
        n, thr = int(mode[1] or 0), float(mode[2] if len(mode) > 2 and mode[2] else 0.)
        x = dict(every=0, first=0, qdays=n) if n and thr else dict(every=1, first=-1, days=n)
    mp_ = d.get("mp") or (mode[3] if mode[0] != "every" and len(mode) > 3 and mode[3] else 0.)
    return X.Firm(float(d["fee"]), ev, d.get("fday", d["day"][-1]), d.get("fdd", d["mx"][-1]), d["split"], (.01, .01), (15., 15.), size=1e4, trail=bool(d["trail"]), act=float(d["act"]), refund=True, wait=(2, 1), pwait=(1, 0), proc=(1, 0),
                  arrive=(5, 2), news="", minpay=max(.01, mp_), cons=d.get("cons", 0.), buffer=d.get("buf", 0.), lo=.002, off=tuple(d.get("off", ())), **{"days": d.get("fd", 0), **({"pdays": d["pd"]} if d.get("pd") else {}), **x})


GRID = [(c, f, z) for c in (.008, .014, .020) for f in (.006, .010, .014) for z in (.03, 9.)]


def arm_of(F, x):
    c, f0, z = x
    f1 = max(f0, .010)
    return R.Arm(tab=((c,) * 4 + (0.,) * 4,) * max(len(F.evals), 1), rf=f1 / F.risk[1], rf0=f0 / f1, cf=.5, cf2=.5, pause=9. if F.days or F.pdays or F.cons or F.qdays else z, ask=True, st=1, lv=(15., 15.))


def job(j):
    k, d, x, q, z, sd, n = j
    if d is None:
        f = lambda p: G.first(G.FP, p, "66", z, Q.A.never)[::2]
    else:
        F = firm_of(d)
        a = arm_of(F, x)
        def f(p):
            ev, lo = R.run_q(p, F, dataclasses.replace(a, end=1) if z else a, "66")[::2]
            if d.get("cap1"):                                                   # first payout capped in dollars, the rest of the profit is lost
                i = next((i for i, (_, v) in enumerate(ev) if v > 0 and not isinstance(v, X.N.Back if hasattr(X, "N") else ())), None)
                if i is not None:
                    ev = [*ev[:i], (ev[i][0], min(ev[i][1], .98 * d["cap1"] - 10.)), *ev[i + 1:]]
            return ev, lo
    return (k, x), np.array([Q.A.totals(*f(p), BUDGET)[:3] for p in G.T.paths_y(q, sd, n, 54 if d is not None else 105)], float)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=4))


day = lambda x: np.median(np.where(x[:, 1] < 365, x[:, 1], 730.))
line = lambda x: f"{x[:, 0].mean():6,.0f} (typical {np.median(x[:, 0]):6,.0f}) | paid {np.mean(x[:, 1] < 365):5.1%} | day {day(x):3.0f} | own cash {x[:, 2].mean():4.0f}"


def rules(d):
    return (round(d["fee"], 1), round(d["act"], 1), tuple(d["tg"]), tuple(d["day"]), tuple(d["mx"]), tuple(d.get("md", ())), d["trail"], d["split"], *(repr(d.get(k)) for k in ("fday", "fdd", "mode", "cons", "fd", "buf", "mp")))


def load(f=LIST):
    u = {}
    for d in json.load(open(f)):
        u.setdefault(rules(d), []).append(d)
    names = [" = ".join(dict.fromkeys((f"{x['firm']} {x['plan']}").strip() for x in v)) for v in u.values()]
    return [(n, v[0]) for n, v in zip(names, u.values())]


if __name__ == "__main__":
    setup()
    if ARGS[0] == "check":                                                  # the general simulator on plan C's own programme and on two of the ten accounts; and that worse rules give worse results
        fp = dict(fee=77., act=0., tg=[.12], day=[.02], mx=[.12], trail=False, split=.8)
        print("plan C today              ", line(job((0, None, None, "16-23", False, 2979, 300))[1]))
        for nm, d in (("same programme, general  ", fp), ("  second try 12% off", {**fp, "off": (.88, .93)}), ("  daily limit 1.5%", {**fp, "day": [.015]}), ("  loss limit 6%", {**fp, "mx": [.06]}), ("  trailing 12%", {**fp, "trail": True}), ("  fee $120", {**fp, "fee": 120.}),
                      ("  $10 + $77 after passing", {**fp, "fee": 10., "act": 77.}), ("  best day 25%", {**fp, "cons": .25}), ("  target 3%", {**fp, "tg": [.03]}), ("  no challenge, $150", {**fp, "tg": [], "fee": 150.})):
            print(f"{nm:26s}", line(job((0, d, (.014, .014, .03), "16-23", False, 2979, 300))[1]))
    if ARGS[0] in ("s1", "s1d"):                                             # s1d = amendment 1: the pages that were missing, without rule sets already screened
        U = load()
        if ARGS[0] == "s1d":
            old = {rules(d) for _, d in U}
            U = [(n, d) for n, d in load(LIST.replace("list_", "list2_")) if rules(d) not in old]
        dear = [n for n, d in U if d["fee"] * 1.025 > BUDGET]                   # cannot be bought with $154
        U = [(n, d) for n, d in U if d["fee"] * 1.025 <= BUDGET]
        o = {sd: job((0, None, None, "16-23", False, sd, n))[1] for sd, n in ((2979, 150), (2980, 300))}
        print(len(U), "different rule sets that $154 can buy;", len(dear), "cost more and are closed\nplan C, seed 2979:", line(o[2979]), "\nplan C, seed 2980:", line(o[2980]), flush=True)
        r = many([(i, d, x, "16-23", False, 2979, 150) for i, (_, d) in enumerate(U) for x in GRID])
        pick = {i: max(GRID, key=lambda x: r[i, x][:, 0].mean()) for i in range(len(U))}
        w = many([(i, d, pick[i], "16-23", False, 2980, 300) for i, (_, d) in enumerate(U)])
        b, res = o[2980], []
        for i, (n, d) in enumerate(U):
            y = w[i, pick[i]]
            a = y[:, 0].mean() / b[:, 0].mean()
            res.append((a, a >= .9 or a >= .75 and (day(y) <= day(b) - 14 or y[:, 2].mean() <= .7 * b[:, 2].mean()), i, n, d, y))
        res.sort(key=lambda v: -v[0])
        for a, ok, i, n, d, y in res:
            print(f"{'GOES ON' if ok else 'closed '} {a:4.0%} {line(y)} | ${d['fee']:.0f}{f' + {d['act']:.0f}' if d['act'] else ''} target {'/'.join(f'{100 * v:g}' for v in d['tg']) or 'none'} daily {'/'.join(f'{100 * v:g}' for v in d['day'])} "
                  f"loss {'/'.join(f'{100 * v:g}' for v in d['mx'])}{' trailing' if d['trail'] else ''} | {pick[i][0]:.1%} {pick[i][1]:.1%} {'wait' if pick[i][2] < 1 else ''} | {n[:170]}")
        print(f"STAGE1|{sum(v[1] for v in res)} of {len(res)} go on")

    if ARGS[0] == "s1b":                                                    # the survivors again with the rules read on their pages, same seeds and settings, still kill only
        two = dict(day=[.05, .05], mx=[.10, .10], split=.9)
        C = {
            "NEO ACCESS, best day 25%": dict(fee=10., act=99., tg=[.03], day=[.05], mx=[.07], md=[1], split=.7, cons=.25, mp=.01),
            "NEO ACCESS, best day 35%, 80% share": dict(fee=10., act=99., tg=[.03], day=[.05], mx=[.07], md=[1], split=.8, cons=.35, mp=.01),
            "NEO ACCESS, no best-day rule": dict(fee=10., act=99., tg=[.03], day=[.05], mx=[.07], md=[1], split=.7, mp=.01),
            "T4T 1-Step, limit fixed": dict(fee=36., act=0., tg=[.10], day=[.025], mx=[.075], md=[5], split=.8, fd=5, mode=["every", 7]),
            "T4T 1-Step, limit follows the balance": dict(fee=36., act=0., tg=[.10], day=[.025], mx=[.075], md=[5], split=.8, fd=5, mode=["every", 7], trail=True),
            "Atlas 2-Step $50, 5 days a payout": dict(fee=50., act=0., tg=[.08, .05], md=[3, 3], fd=5, **two),
            "Atlas 2-Step $50, 5 winning days a payout": dict(fee=50., act=0., tg=[.08, .05], md=[3, 3], pd=5, **two),
            "FXC 1-Phase, funded 4% / 8%": dict(fee=42., act=0., tg=[.10], day=[.05], mx=[.10], md=[2], fday=.04, fdd=.08, split=.8, fd=2),
            "FXC Instant, limit follows": dict(fee=70., act=0., tg=[], day=[.03], mx=[.05], split=.8, fd=7, trail=True),
            "Instant Lite $120, follows, 3% buffer, best day 25%": dict(fee=120., act=0., tg=[], day=[.03], mx=[.05], split=.8, buf=.03, cons=.25, trail=True),
            "Instant Lite $133, fixed, 3% buffer, best day 25%": dict(fee=133., act=0., tg=[], day=[.03], mx=[.05], split=.8, buf=.03, cons=.25),
            "Hex 2-Step Classic $32": dict(fee=32., act=0., tg=[.06, .04], day=[.04, .04], mx=[.08, .08], split=.9),
            "Hex 2-Step Classic $80 list": dict(fee=80., act=0., tg=[.06, .04], day=[.04, .04], mx=[.08, .08], split=.9),
        }
        for d in C.values():
            d.setdefault("trail", False), d.setdefault("mode", ["every", 14])
        o = {sd: job((0, None, None, "16-23", False, sd, n))[1] for sd, n in ((2979, 150), (2980, 300))}
        print("plan C, seed 2980:", line(o[2980]), flush=True)
        r = many([(i, d, x, "16-23", False, 2979, 150) for i, d in C.items() for x in GRID])
        pick = {i: max(GRID, key=lambda x: r[i, x][:, 0].mean()) for i in C}
        w = many([(i, d, pick[i], "16-23", False, 2980, 300) for i, d in C.items()])
        for i in C:
            c, f, z = pick[i]
            print(f"{w[i, pick[i]][:, 0].mean() / o[2980][:, 0].mean():5.0%} {line(w[i, pick[i]])} | {c:.1%} {f:.1%} {'wait' if z < 1 else ''} | {i}")

    if ARGS[0] == "s1c":                                                    # information: the one programme still above plan C on paper, with its first-payout cap (5% of the account), both markets; how sure its payouts would have to be
        fx = dict(fee=42., act=0., tg=[.10], day=[.05], mx=[.10], md=[2], fday=.04, fdd=.08, split=.8, fd=2, trail=False, mode=["every", 14])
        J = {"no cap": {}, "cap $500 to you": {"cap1": 500.}, "cap $500 of profit ($400 to you)": {"cap1": 400.}}
        for q in ("16-23", "24-26"):
            o = job((0, None, None, q, False, 2980, 300))[1]
            print(q, "\nplan C".ljust(38), line(o), flush=True)
            r = many([(k, {**fx, **c}, x, q, False, 2979, 150) for k, c in J.items() for x in GRID])
            pick = {k: max(GRID, key=lambda x: r[k, x][:, 0].mean()) for k in J}
            w = many([(k, {**fx, **c}, pick[k], q, False, 2980, 300) for k, c in J.items()])
            for k in J:
                m = w[k, pick[k]]
                print(k.ljust(37), line(m), "|", "{:.1%} {:.1%} {}".format(*pick[k]), f"| level with plan C if it pays in {o[:, 0].mean() / m[:, 0].mean():.0%} of cases")


def edges():
    """the trade tables of scripts/reinvest_20261231.py: 66 = the counted edge, weak = winners -10%, none = no edge after costs"""
    N = G.N
    Q.OWN_T, own = N._P["t"], N._P["eff"]
    base = Q.prepare()
    Q.EXTRA = list(own)[len(base):]
    T = {"66": (Q.table(base, Q.W), base[:, 6]), "weak": (Q.table(base, [.9 * w for w in Q.W]), base[:, 6])}
    t = {k: np.array(v, float) for k, v in T["66"][0].items()}
    for m in Q.PER:
        k = m & (base[:, 6] > 0)
        w, c = k & (t["pts"] > 0), N._P["FRAC"] * t["px"] / t["S"]
        t["pts"][w] *= (c[k].sum() - (t["pts"] / t["S"])[k & ~w].sum()) / (t["pts"] / t["S"])[w].sum()
    T["none"] = ({k: v.tolist() for k, v in t.items()}, base[:, 6])
    return T


FXC = dict(fee=42., act=0., tg=[.10], day=[.05], mx=[.10], md=[3], fday=.04, fdd=.08, split=.8, trail=False, mode=["demand1", 14], fd=3, cap1=400., refund=False)


def fxc(j):
    """one cell of stage 2: plan C (x None) or FXC with the setting x = (challenge, funded before, after, wait at), risks x 0.95; com below 0 = a position of at most -com times the account"""
    x, q, z, sd, n, com = j
    com, cap = max(com, 0.), -com if com < 0 else 15.
    if x is None:
        return j, job((0, None, None, q, z, sd, n))[1]
    F = X.Firm(42., (R.E1(.10, .05, .10, 3, 0),), .04, .08, .8, (.01, .01), (15., 15.), 14, first=0, size=1e4, days=3, wait=(2, 1), pwait=(1, 0), proc=(1, 0), arrive=(5, 2), minpay=.001, lo=.002, com=com)
    c, f0, f1, w = (*(.95 * v for v in x[:3]), x[3])
    a = R.Arm(tab=((c,) * 4 + (0.,) * 4,), rf=f1 / .01, rf0=f0 / f1, cf=.5, cf2=.5, pause=w, ask=True, st=1, lv=(cap, cap), end=int(z))
    out = []
    for p in G.T.paths_y(q, sd, n, 54):
        ev, lo = R.run_q(p, F, a, "66")[::2]
        i = next((i for i, (_, v) in enumerate(ev) if v > 0), None)
        if i is not None:
            ev = [*ev[:i], (ev[i][0], min(ev[i][1], .98 * 400. - 10.)), *ev[i + 1:]]
        out.append(Q.A.totals(ev, lo, BUDGET)[:3])
    return j, np.array(out, float)


def pooled(J):
    with mp.get_context("fork").Pool(4) as P:
        return dict(P.imap_unordered(fxc, J, chunksize=1))


if __name__ == "__main__" and ARGS[0] == "s2":
    T = edges()
    Q.use(*T["66"])
    X2 = [(c, f0, f1, w) for c in (.014, .017, .020, .024) for f0 in (.006, .008, .010, .014) for f1 in (.010, .014) for w in (.03, .05, 9.)]
    r = pooled([(x, "16-23", False, sd, 250, 0.) for x in [None, *X2] for sd in (2981, 2982)])
    M = {x: np.concatenate([r[x, "16-23", False, sd, 250, 0.] for sd in (2981, 2982)]) for x in [None, *X2]}
    ok = [x for x in X2 if np.median(M[x][:, 1]) <= np.median(M[None][:, 1])]
    best = max(ok, key=lambda x: M[x][:, 0].mean())
    print("choice, 2016-23 slow, seeds 2981-2982\nplan C ", line(M[None]))
    for x in sorted(ok, key=lambda x: -M[x][:, 0].mean())[:6]:
        print("FXC    ", line(M[x]), "|", x)
    print("chosen:", best, flush=True)
    for e in T:
        Q.use(*T[e])
        J = [(x, q, z, sd, 500, 0.) for x in (None, best) for q in ("16-23", "24-26") for z in (False, True) for sd in range(2983, 2991)]
        if e == "66":
            J += [(best, q, False, sd, 500, com) for q in ("16-23", "24-26") for sd in range(2983, 2991) for com in (1., 2.)]
        r = pooled(J)
        for q in ("16-23", "24-26"):
            for z in (False, True):
                o, w = (np.concatenate([r[x, q, z, sd, 500, 0.] for sd in range(2983, 2991)]) for x in (None, best))
                bad = [n for n, f in (("average", o[:, 0].mean() > w[:, 0].mean()), ("typical", np.median(o[:, 0]) > np.median(w[:, 0])), ("paid", (o[:, 1] < 365).mean() > (w[:, 1] < 365).mean()), ("day", np.median(w[:, 1]) > np.median(o[:, 1])), ("own cash", w[:, 2].mean() > o[:, 2].mean()), ("below zero", (w[:, 0] < 0).mean() > (o[:, 0] < 0).mean())) if f]
                print(f"\n{e} {q} {'quick' if z else 'slow'}\nplan C ", line(o), f"| below zero {(o[:, 0] < 0).mean():.1%}\nFXC    ", line(w), f"| below zero {(w[:, 0] < 0).mean():.1%} | average {w[:, 0].mean() / o[:, 0].mean() - 1:+.1%} | level if it pays in {o[:, 0].mean() / w[:, 0].mean():.0%} | worse: {', '.join(bad) or 'nothing'}", flush=True)
                if e == "66" and not z:
                    for com in (1., 2.):
                        w = np.concatenate([r[best, q, z, sd, 500, com] for sd in range(2983, 2991)])
                        print(f"  +{com:.0f} point ", line(w))


if __name__ == "__main__" and ARGS[0] == "s2cap":                           # information: "at most 40% of equity in one position" read as margin at 1:100, 1:20 and 1:10
    Q.use(*edges()["66"])
    best, caps = (.024, .010, .014, 9.), (0., -8., -4.)
    r = pooled([(x, q, False, sd, 250, com) for q in ("16-23", "24-26") for sd in range(2983, 2991) for x, com in [(None, 0.), *((best, c) for c in caps)]])
    for q in ("16-23", "24-26"):
        print(q, "plan C                 ", line(np.concatenate([r[None, q, False, sd, 250, 0.] for sd in range(2983, 2991)])))
        for com, t in zip(caps, ("1:100, up to 15 x       ", "1:20, up to 8 x         ", "1:10, up to 4 x         ")):
            print(q, t, line(np.concatenate([r[best, q, False, sd, 250, com] for sd in range(2983, 2991)])))
