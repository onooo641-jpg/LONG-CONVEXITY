"""CFDDAYS (docs/PREREG_CFDDAYS_20261225.md): waiting days that can be cut out of the payout chain.
uv run python -u -m scripts.cfddays_20261225 a [quick] | firms | b | c1 | c2 | fpreset"""
import sys
from dataclasses import replace

import numpy as np

ARGS = sys.argv[1:]


def test(b, w, tol=1.02):
    """what is worse in w: arrays of histories"""
    import scripts.fp10k_20261225 as N
    m = N.med
    return [k for k, no in (("days", m(w[:, 2]) >= m(b[:, 2])), ("slow case", m(w[:, 2], .9) > m(b[:, 2], .9)), ("profit", w[:, 0].mean() < b[:, 0].mean()),
                            ("year 1", np.median(w[:, 4]) < .99 * np.median(b[:, 4])), ("own cash", m(w[:, 3]) > m(b[:, 3]) + .5), ("bad-case cash", m(w[:, 3], .95) > tol * m(b[:, 3], .95) + .5),
                            ("red", np.mean(w[:, 4] < 0) > np.mean(b[:, 4] < 0) + .01)) if no]


def part_a(quick):
    import scripts.cfdagree_20261225 as A
    N = A.N
    A.rules()
    SS, t = range(851, 863), "quick" if quick else "slow"
    B = replace(A.BASE, st=1, **A.VER["A"], **(N.QUICK if quick else {}))
    V = {"A1 ask on a messy day": replace(B, ask=True), "A2 clock on the opening day": replace(B, now=True), "A1 + A2": replace(B, ask=True, now=True)}
    r = A.many([(None, a, e, q, s) for a in (B, *V.values()) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
    al = lambda a, e, q: np.concatenate([r[(None, a, e, q, s)] for s in SS])
    for q in N.POOLS:
        print(f"{t} {q} today {N.line(al(B, '66', q))}")
    for n, a in V.items():
        fail = []
        for e in ("66", "full", "bad"):
            for q in N.POOLS:
                b, w = al(B, e, q), al(a, e, q)
                g = w[:, 0].mean() / b[:, 0].mean() - 1
                fail += [f"{e} {q} {x}" for x in (test(b, w) if e == "66" else ["profit"] if g < -.01 else [])]
                if e == "66":
                    print(f"{t} {q} {n} {N.line(w)} | {g:+.1%}")
        print(f"RESULT {t} {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)


def firms():
    import scripts.firms_rules_20261225 as R
    R.load()
    now = R.setup(days=False, fair=False)
    N, SS = R.N, range(851, 855)
    ns = [n for n, a in now.items() if (a.cf or a.cf2) and (n.endswith(" 10K") or n + " 10K" not in now)]
    f = lambda n, z, k: replace(now[n], end=z, ask=k)
    r = R.many([(n, f(n, z, k), e, q, s) for n in ns for z in (0, 1) for k in (False, True) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
    for n in ns:
        fail = []
        for z, t in enumerate(("slow", "quick")):
            for e in ("66", "full", "bad"):
                for q in N.POOLS:
                    b, w = (np.concatenate([r[(n, f(n, z, k), e, q, s)] for s in SS]) for k in (False, True))
                    g = w[:, 0].mean() / b[:, 0].mean() - 1
                    fail += [f"{t} {e} {q} {x}" for x in ([x for x in test(b, w) if x != "days" or N.med(w[:, 2]) > N.med(b[:, 2])] if e == "66" else ["profit"] if g < -.01 else [])]
                    if e == "66":
                        print(f"  {t:5s} {q} today {R.show(R.key(b))}\n{'':>12s} new   {R.show(R.key(w))} | {g:+.1%}")
        print(f"RESULT {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)


def part_b():
    from ict import data as D
    b = D.load("1m", False)
    b = b[b.ts < "2024-01-01"]
    t = b.ts.dt.tz_convert("America/New_York")
    mn, day = (t.dt.hour * 60 + t.dt.minute).to_numpy(), t.dt.date.to_numpy()
    X = b[["open", "high", "low", "close"]].to_numpy(float)
    ab = t.dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")      # New York wall-clock minutes
    for name, a, n in (("20:00 Tokyo", 1200, 355), ("02:00 Frankfurt", 120, 445), ("03:00 London", 180, 385), ("08:30 US data", 510, 55)):
        rg, out = [], []
        for i in np.flatnonzero(mn == a):
            z = np.searchsorted(ab, ab[i] + n)
            if z - i < .6 * n:
                continue
            med = np.median(rg[-20:]) if len(rg) >= 20 else np.nan
            rg.append(X[i:z, 1].max() - X[i:z, 2].min())
            j = np.searchsorted(ab, ab[i] + 6)
            mv = X[j - 1, 3] - X[i, 0]
            if not np.isfinite(med) or not mv or j >= z:
                continue
            S, d, e = .125 * med, np.sign(mv), X[j, 0]
            H, L = X[j:z, 1], X[j:z, 2]
            up, dn = (H - e, e - L) if d > 0 else (e - L, H - e)
            p, g = (np.argmax(v) if v.any() else 10**6 for v in (dn >= S, up >= 8 * S))
            out.append((day[i].year, abs(mv) / np.ptp(X[i:j, 1:3]), (-1 if p <= g and p < 10**6 else 8 if g < 10**6 else d * (X[z - 1, 3] - e) / S) - 2 / S, S))
        o = np.array(out)
        for lab, k in (("all", o[:, 1] >= 0), ("clean", o[:, 1] >= .5)):
            v = [o[k & (o[:, 0] >= x) & (o[:, 0] <= y), 2] for x, y in ((2016, 2023), (2016, 2019), (2020, 2023), (2010, 2015))]
            tt = v[0].mean() / v[0].std() * len(v[0]) ** .5
            ok = v[0].mean() >= .25 and tt >= 2 and min(x.mean() for x in v) > 0
            print(f"{name:16s} {lab:5s} trades {len(v[0]):5d}, stop {np.median(o[(o[:, 0] >= 2016), 3]):.0f} points | 2016-23 {v[0].mean():+.3f} (t {tt:+.1f}) | halves {v[1].mean():+.3f} {v[2].mean():+.3f} | 2010-15 {v[3].mean():+.3f} | {'PASS' if ok else 'fail'}")


def part_c(stage):
    import scripts.firms_rules_20261225 as R
    R.load()
    now, N = R.setup(days=False, fair=False), R.N
    if stage == 1:
        pol = {"Blueberry Prime 10K": ("2", "2f", "12", "12f"), "Blueberry Flex 10K": ("1", "1f")}
        SS, Z, E, Q = range(861, 865), (0,), ("66",), ("16-23",)
    elif stage == 3:
        pol, SS, Z, E, Q = {"Blueberry Prime": ("2",)}, range(865, 871), (0, 1), ("66", "full", "bad"), N.POOLS
    else:
        pol = {x.split("|")[0].split("CHOICE")[1].strip(): (x.split("|")[1].strip(),) for x in open("docs/jx_runs/cfddays_c1_20261225.txt") if "CHOICE" in x and x.split("|")[1].strip() != "none"}
        SS, Z, E, Q = range(865, 871), (0, 1), ("66", "full", "bad"), N.POOLS
    f = lambda n, z, p: replace(now[n], end=z, rs=p)
    r = R.many([(n, f(n, z, p), e, q, s) for n, v in pol.items() for z in Z for p in ("", *v) for e in E for q in Q for s in SS])
    for n, v in pol.items():
        good = {}
        for p in v:
            fail, gain = [], []
            for z in Z:
                for e in E:
                    for q in Q:
                        b, w = (np.concatenate([r[(n, f(n, z, k), e, q, s)] for s in SS]) for k in ("", p))
                        g = w[:, 0].mean() / b[:, 0].mean() - 1
                        bad = [x for x in test(b, w, 1.) if x != "days" or N.med(w[:, 2]) > N.med(b[:, 2])] if e == "66" else ["profit"] if g < -.01 else []
                        fail += [f"{('slow', 'quick')[z]} {e} {q} {x}" for x in bad]
                        if e == "66":
                            gain.append(g >= .02 or N.med(w[:, 2]) < N.med(b[:, 2]))
                            print(f"  {('slow', 'quick')[z]:5s} {q} today {R.show(R.key(b))}\n{'':>12s} {p:4s}  {R.show(R.key(w))} | {g:+.1%}")
            if stage == 1:
                good.update({p: w[:, 0].mean()} if not fail else {})
                print(f"  {n} {p}: {'ok' if not fail else fail}")
            else:
                print(f"RESULT {n} {p}:", "PASS" if not fail and all(gain) else "FAIL: " + "; ".join(fail or ["no gain"]), flush=True)
        if stage == 1:
            print("CHOICE", n, "|", max(good, key=good.get) if good else "none", flush=True)


def fpreset():
    import scripts.cfdagree_20261225 as A
    N = A.N
    A.rules()
    SS = range(861, 869)
    for t, x in (("slow", {}), ("quick", N.QUICK)):
        B = replace(A.BASE, st=1, ask=True, now=True, **A.VER["A"], **x)
        V = {"no reset": B, "reset, not twice in a row": replace(B, rs=2), "reset always": replace(B, rs=1)}
        r = A.many([(None, a, "66", q, s) for a in V.values() for q in N.POOLS for s in SS])
        for q in N.POOLS:
            b = np.concatenate([r[(None, B, "66", q, s)] for s in SS])
            for n, a in V.items():
                w = np.concatenate([r[(None, a, "66", q, s)] for s in SS])
                print(f"{t} {q} {n:26s} {N.line(w)} | {w[:, 0].mean() / b[:, 0].mean() - 1:+.1%} | worse: {test(b, w, 1.)}", flush=True)


def phases(stage):
    import scripts.firms_rules_20261225 as R
    R.load()
    now, N = R.setup(days=False, fair=False), R.N
    now["Blueberry Prime 10K"] = replace(now["Blueberry Prime 10K"], rs="2")
    ns = ["Blueberry Prime 10K", "WSFunded Ultra 10K", "AIFO 2-Step 10K", "FTMO Swing 10K"]
    if stage == 1:
        SS = range(881, 885)
        for n in ns:
            b0, cap = now[n], .025 if n.startswith("WSF") else .024
            r0 = R.FIRMS[n].risk[0] * b0.er
            g = [replace(b0, er=b0.er * x, ph2=y / x) for x in (.85, 1., 1.15, 1.3) for y in (.6, .8, 1., 1.25) if max(x, y) * r0 <= cap + 1e-9 or x == y == 1]
            r = R.many([(n, a, "66", "16-23", s) for a in g for s in SS])
            k = {a: np.concatenate([r[(n, a, "66", "16-23", s)] for s in SS]) for a in g}
            b = k[b0]
            ok = [a for a in g if a != b0 and not [x for x in test(b, k[a], 1.) if x != "days"]]
            d = lambda a: N.med(k[a][:, 2])
            fast = [a for a in ok if d(a) <= d(b0) - 2]
            rich = [a for a in ok if k[a][:, 0].mean() >= 1.03 * b[:, 0].mean() and d(a) <= d(b0)]
            c = min(fast, key=lambda a: (d(a), -k[a][:, 0].mean())) if fast else max(rich, key=lambda a: k[a][:, 0].mean()) if rich else None
            print(f"{n}: {len(g)} arms, {len(ok)} no worse\n  today  {R.show(R.key(b))}")
            if c:
                print(f"  chosen {R.show(R.key(k[c]))} | phase 1 {R.FIRMS[n].risk[0] * c.er:.3%}, phase 2 {R.FIRMS[n].risk[0] * c.er * c.ph2:.3%}\n  PICK {n} | {c.er} | {c.ph2}", flush=True)
        return
    SS, EE = (range(885, 891), ("66", "full", "bad")) if stage == 2 else (range(901, 925), ("66",))
    pick = {x.split("|")[0].split("PICK")[1].strip(): tuple(map(float, x.split("|")[1:])) for x in open("docs/jx_runs/cfddays_ph1_20261225.txt") if "PICK" in x}
    A = {n: (now[n], replace(now[n], er=e, ph2=y)) for n, (e, y) in pick.items()}
    r = R.many([(n, replace(a, end=z), e, q, s) for n, v in A.items() for a in v for z in (0, 1) for e in EE for q in N.POOLS for s in SS])
    for n, v in A.items():
        fail, gain = [], []
        for z, t in enumerate(("slow", "quick")):
            for e in EE:
                for q in N.POOLS:
                    b, w = (np.concatenate([r[(n, replace(a, end=z), e, q, s)] for s in SS]) for a in v)
                    g = w[:, 0].mean() / b[:, 0].mean() - 1
                    fail += [f"{t} {e} {q} {x}" for x in ([x for x in test(b, w, 1.) if x != "days" or N.med(w[:, 2]) > N.med(b[:, 2])] if e == "66" else ["profit"] if g < -.01 else [])]
                    if e == "66":
                        gain.append(g >= .02 or N.med(w[:, 2]) < N.med(b[:, 2]))
                        print(f"  {t:5s} {q} today {R.show(R.key(b))}\n{'':>12s} new   {R.show(R.key(w))} | {g:+.1%}")
        print(f"RESULT {n}:", "PASS" if not fail and all(gain) else "FAIL: " + "; ".join(fail or ["no gain"]), flush=True)


def strict():
    """amendment 2: later payout cycles count from the first trade of the cycle"""
    import scripts.cfdagree_20261225 as A
    import scripts.firms_rules_20261225 as R
    N, SS = A.N, range(871, 877)
    R.load()
    now = R.setup(days=False, fair=False)
    lab = {0: "today's figures", 1: "strict clock, bot v1.34", 2: "strict clock, bot v1.33"}
    ns = [n for n in now if not n.startswith(("FXIFY", "CMC")) and (n.endswith(" 10K") or n + " 10K" not in now or n == "BrightFunded")]
    r = R.many([(n, replace(now[n], cyc=c), "66", q, s) for n in ns for c in lab for q in N.POOLS for s in SS])
    for n in ns:
        for q in N.POOLS:
            o = {c: np.concatenate([r[(n, replace(now[n], cyc=c), "66", q, s)] for s in SS]) for c in lab}
            for c in lab:
                print(f"{n:26s} {q} {lab[c]:24s} {R.show(R.key(o[c]))} | {o[c][:, 0].mean() / o[0][:, 0].mean() - 1:+.1%}", flush=True)
    A.rules()
    for t, x in (("slow", {}), ("quick", N.QUICK)):
        B = replace(A.BASE, st=1, ask=True, now=True, rs=2, **A.VER["A"], **x)
        r = A.many([(None, a, "66", q, s) for a in (B, replace(B, cyc=True)) for q in N.POOLS for s in SS])
        for q in N.POOLS:
            b, w = (np.concatenate([r[(None, a, "66", q, s)] for s in SS]) for a in (B, replace(B, cyc=True)))
            print(f"FundingPips 10K {t} {q} trade by hand after each payout {N.line(b)}\n{'':>25s} only the bot's trade           {N.line(w)} | {w[:, 0].mean() / b[:, 0].mean() - 1:+.1%}", flush=True)


if __name__ == "__main__":
    {"a": lambda: part_a("quick" in ARGS), "firms": firms, "b": part_b, "c1": lambda: part_c(1), "c2": lambda: part_c(2), "c3": lambda: part_c(3), "fpreset": fpreset, "strict": strict, "ph1": lambda: phases(1), "ph2": lambda: phases(2), "ph3": lambda: phases(3)}[ARGS[0]]()
