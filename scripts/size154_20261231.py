"""SIZE154 (docs/PREREG_SIZE154_20261231.md): accounts above $12.5K that the same $154 can buy, against plan C in the first year
uv run python -W ignore -m scripts.size154_20261231 list                       writes docs/jx_runs/size154_list_20261231.json
SOCKET=.. python3 -I scripts/simrun.py scripts.size154_20261231 s1"""
import inspect
import json
import re
import sys

ARGS = sys.argv[1:]
LIST = "docs/jx_runs/size154_list_20261231.json"

if __name__ == "__main__" and ARGS[0] == "list":
    import gzip

    import scripts.tenonly_pages_20261231 as T
    src = inspect.getsource(T.cards).replace("if not 9 <= float(m.group(1)) <= 12.5:", "if not 12.5 < float(m.group(1)) <= 1000:").replace('r = dict(src="page31dec",', 'r = dict(size=size, src="page31dec",')
    exec(src, T.__dict__)
    a, odd = T.cards(json.load(gzip.open(T.PAGES)))
    t = open("scripts/tenonly_20261231.py").read()
    t = t[t.index("import dataclasses"):t.index("def coded(prices):")].replace("if not 9 <= float(m.group(5)) <= 12.5:", "if not 12.5 < float(m.group(5)) <= 1000:").replace('out.append(dict(src="listed",', 'out.append(dict(size=size, src="listed",')
    ns = {}
    exec(t, ns)
    b, odd2 = ns["listed"]()
    u = [x for x in b + a if (x["fee"] + x["act"]) * 1.025 <= 154.5]
    json.dump(u, open(LIST, "w"), indent=0)
    print(len(a) + len(b), "accounts above $12.5K at", len({x["firm"] for x in a + b}), "firms (", len(b), "on the December pages,", len(a), "on the pages of 31 December );", len(odd) + len(odd2), "not readable")
    print(len(u), "cost at most $154 with everything paid before the first payout, at", len({x["firm"] for x in u}), "firms;", sum((x["fee"] + x["act"]) * 2.05 <= 154.5 for x in u), "of them can be bought twice")
    for k in (15, 20, 25, 30, 50, 60, 100, 150, 200, 300):
        n = [x for x in u if round(x["size"] / 1000) == k]
        print(f"   ${k}K: {len(n)}, from ${min((x['fee'] + x['act'] for x in n), default=0):.0f}")
    raise SystemExit

import multiprocessing as mp

import numpy as np

import scripts.tenonly_20261231 as O

BUDGET = 154.5


def firm_of(d):
    G, R, X = O.G, O.R, O.X
    k = len(d["tg"])
    return X.Firm(float(d["fee"]), tuple(R.E1(d["tg"][i], d["day"][i], d["mx"][i], 0, 0) for i in range(k)), d.get("fday", d["day"][-1]), d.get("fdd", d["mx"][-1]), d["split"], (.01, .01), (15., 15.), size=float(d["size"]), trail=bool(d["trail"]),
                  act=float(d["act"]), refund=True, wait=(2, 1), pwait=(1, 0), proc=(1, 0), arrive=(5, 2), news="", minpay=.01, lo=.002, every=14, first=-1, days=0)


def arms(d):
    L, D = min(d["mx"]), min(d["day"])
    fL, fD = d.get("fdd", d["mx"][-1]), d.get("fday", d["day"][-1])
    c = sorted({round(min(k * L, .024, D / 1.2), 5) for k in (.08, .12, .20, .30)}) if d["tg"] else [.01]
    f = sorted({round(min(k * fL, .024, fD / 1.2), 5) for k in (.08, .12, .20)})
    return [(x, y, z) for x in c for y in f for z in (.03, 9.)]


def job(j):
    i, d, x, q, sd, n = j
    if d is None:
        f = lambda p: O.G.first(O.G.FP, p, "66", False, O.Q.A.never)[::2]
    else:
        F, (c, f0, z) = firm_of(d), x
        a = O.R.Arm(tab=((c,) * 4 + (0.,) * 4,) * max(len(F.evals), 1), rf=f0 / .01, rf0=1., cf=.5, cf2=.5, pause=z, ask=True, st=1, lv=(15., 15.))
        f = lambda p: O.R.run_q(p, F, a, "66")[::2]
    return (i, x), np.array([O.Q.A.totals(*f(p), BUDGET)[:3] for p in O.G.T.paths_y(q, sd, n, 105 if d is None else 54)], float)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, J, chunksize=8))


rules = lambda d: (d["size"], round(d["fee"], 1), round(d["act"], 1), tuple(d["tg"]), tuple(d["day"]), tuple(d["mx"]), d["trail"], d["split"], d.get("fday"), d.get("fdd"))


def load():
    u = {}
    for d in json.load(open(LIST)):
        u.setdefault(rules(d), []).append(d)
    return [(" = ".join(dict.fromkeys(f"{x['firm']} {x['plan'][-44:]}".strip() for x in v)), v[0]) for v in u.values()]


if __name__ == "__main__" and ARGS[0] == "s1":
    O.setup()
    U = load()
    b = job((0, None, None, "16-23", 2992, 300))[1]
    print(len(U), "different rule sets\nplan C:", O.line(b), flush=True)
    r = many([(i, d, x, "16-23", 2991, 100) for i, (_, d) in enumerate(U) for x in arms(d)])
    pick = {i: max(arms(d), key=lambda x: r[i, x][:, 0].mean()) for i, (_, d) in enumerate(U)}
    w = many([(i, d, pick[i], "16-23", 2992, 300) for i, (_, d) in enumerate(U)])
    P, res = np.mean(b[:, 1] < 365), []
    for i, (n, d) in enumerate(U):
        y = w[i, pick[i]]
        a, p = y[:, 0].mean() / b[:, 0].mean(), np.mean(y[:, 1] < 365)
        res.append(("GOES ON" if a >= .9 and p >= P - .10 else "bigger but riskier" if a >= 1.5 else "closed", a, n, d, y, pick[i]))
    res.sort(key=lambda v: (("GOES ON", "bigger but riskier", "closed").index(v[0]), -v[1]))
    for k, a, n, d, y, x in res:
        pc = lambda v: "/".join(f"{100 * z:.3g}" for z in v)
        print(f"{k:18s} {a:5.0%} {O.line(y)} | ${d['size'] / 1000:.0f}K ${d['fee']:.0f}{f' + {d['act']:.0f}' if d['act'] else ''} target {pc(d['tg']) or 'none'} daily {pc(d['day'])} loss {pc(d['mx'])}{' trailing' if d['trail'] else ''} | {x[0]:.2%} {x[1]:.2%} {'wait' if x[2] < 1 else ''} | {n[:150]}")
    print("STAGE1|" + "|".join(f"{k} {sum(v[0] == k for v in res)}" for k in ("GOES ON", "bigger but riskier", "closed")))
