"""CFDAGREE at the other CFD firms: funded trades only on clean mornings (docs/PREREG_CFDAGREE_20261225.md, amendment 2).
uv run python -u -m scripts.cfdagree_firms_20261225 [follow]"""
import sys
from dataclasses import replace

import numpy as np

import scripts.fp10k_20261225 as N

if __name__ == "__main__":
    follow, sys.argv = "follow" in sys.argv, sys.argv[:1]
    import scripts.firms_rules_20261225 as R
    from scripts.cfdagree_20261225 import rules
    R.load()
    rules()
    now = R.setup(False, fair=False)
    names = [n for n in now if not n.endswith(" 10K") and n != "FundingPips Flex"]
    lim = lambda n: min(R.FIRMS[n].daily, R.FIRMS[n].strike[0] if R.FIRMS[n].strike else 1) / 1.2
    arms = {n: [replace(now[n], cf=.5, rf=x) for x in (1., 1.25, 1.5) if R.FIRMS[n].risk[1] * max(1, now[n].rf0) * x < lim(n)] for n in names}
    small = lambda n: n + " 10K" if n + " 10K" in now else n
    al = lambda r, n, a, e, q, SS: np.concatenate([r[(n, a, e, q, s)] for s in SS])

    def bad(o, b, need, cash=1.):
        x, y = R.key(o), R.key(b)
        return [w for w, no in (("profit", x[0] < (1 + need) * y[0]), ("days", x[1] > y[1]), ("own cash", x[2] > y[2] + .5), ("bad-case cash", x[3] > cash * y[3] + .5), ("year 1", x[4] < y[4]), ("red", x[5] > y[5] + .01)) if no]

    S1, S2 = (721, 722), range(761, 773) if follow else range(731, 737)
    if follow:                                                              # amendment 3
        now["FTMO Swing"] = now["FTMO Swing 10K"] = replace(now["FTMO Swing"], er=4 / 3, pause=.03)
        pick = {n: replace(now[n], cf=.5) for n in ("Finotive 1-Phase", "Finotive 1-Phase Pro", "Blueberry Flex", "CMC Direct", "FundingPips Flex")}
        pick["FTMO Swing 10K"] = replace(now["FTMO Swing 10K"], cf=.5, rf=1.5)
        names = []
    r = R.many([(small(n), a, "66", "16-23", s) for n in names for a in (now[n], *arms[n]) for s in S1]) if names else {}
    pick = pick if follow else {}
    for n in names:
        b = al(r, small(n), now[n], "66", "16-23", S1)
        print(f"{small(n)}\n   today    {R.show(R.key(b))}")
        ok = []
        for a in arms[n]:
            o = al(r, small(n), a, "66", "16-23", S1)
            f = bad(o, b, .05)
            print(f"   x{a.rf:<5g}   {R.show(R.key(o))} | {R.key(o)[0] / R.key(b)[0] - 1:+.0%} | {f or 'ok'}")
            ok += [(R.key(o)[0], a.rf, a)] if not f else []
        if ok:
            pick[n] = max(ok)[2]
    print("\nSTAGE 2:", {n: a.rf for n, a in pick.items()}, flush=True)
    E = ("66", "full", "bad")
    r = R.many([(m, replace(a, end=z), e, q, s) for n in pick for m in {n, small(n)} for a in (now[n], pick[n]) for z in (0, 1) for e in E for q in N.POOLS for s in S2])
    for n, a in pick.items():
        for m in sorted({n, small(n)}):
            fail = []
            for z, t in enumerate(("slow", "quick")):
                for e in E:
                    for q in N.POOLS:
                        b, o = (al(r, m, replace(x, end=z), e, q, S2) for x in (now[n], a))
                        g = o[:, 0].mean() / b[:, 0].mean() - 1
                        if e == "66":
                            print(f"  {t:5s} {q} today {R.show(R.key(b))}\n{'':>12s} new   {R.show(R.key(o))} | {g:+.0%}")
                            fail += [f"{t} {q} {x}" for x in bad(o, b, 0. if z else .05, 1.02)]
                        elif g < -.01:
                            fail.append(f"{t} {q} {e} profit")
            print(f"RESULT {m} (x{a.rf:g}):", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)
