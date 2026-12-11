# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""PHASERISK: different risk per trade in the evaluation and the funded account (docs/PREREG_PHASERISK_20261211.md).

    uv run python -m scripts.phaserisk_20261211
"""
from __future__ import annotations

import multiprocessing as mp

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
import scripts.prop_config_863_robust as PC
from backtest.recycle import Policy

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CT = P877.CROSSTRADE
E_RISK = (900.0, 1100.0, 1300.0, 1600.0, 2000.0)
F_RISK = (900.0, 1100.0, 1300.0)
_B: dict = {}
_F: dict = {}
_fund, _live = L.funded_phase, P879._orig_live


def build(args):
    risk, late = args
    return args, C875._book(C875._bars(), {}, risk, late)


def _funded(t, start):
    return _fund(_F["t"], start)


def _livep(t, start):
    return _live(_F["t"], start)


def job(args):
    e, f, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    te = M.capped(M.window(C850.recost(_B[(e, late)], "A"), w), dll)
    _F["t"] = M.capped(M.window(C850.recost(_B[(f, late)], "A"), w), dll)
    L.funded_phase, L.live_phase = _funded, _livep
    try:
        rows, n, _ = L.plan([te] if len(te) else [], False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0)
    return args, (P877.fx(yr) - CT, cash)


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    keys = [(r, lt) for r in sorted(set(E_RISK) | set(F_RISK)) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        _B.update(pool.map(build, keys, chunksize=1))
    jobs = [(e, f, lt, w) for e in E_RISK for f in F_RISK for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=4))
    V = {(e, f, w): (min(R[(e, f, False, w)][0], R[(e, f, True, w)][0]), max(R[(e, f, False, w)][1], R[(e, f, True, w)][1]))
         for e in E_RISK for f in F_RISK for w in WINS}
    print("PHASERISK: Z, ONE LucidFlex 50K, evaluation risk E x funded risk F; $/yr after FX and CrossTrade "
          "(worse of on-time / 1 min late), (cash = worst need)\n")
    print(f"  {'E':>6} {'F':>6}" + "".join(f"{w:>22}" for w in WINS) + f"{'worst cash':>12}")
    for e in E_RISK:
        for f in F_RISK:
            print(f"  {e:>6,.0f} {f:>6,.0f}" + "".join(f"  ${V[(e, f, w)][0]:>8,.0f} (${V[(e, f, w)][1]:>6,.0f})" for w in WINS)
                  + f"{max(V[(e, f, w)][1] for w in WINS):>12,.0f}")
    base = {w: V[(1300.0, 1300.0, w)][0] for w in WINS}
    base_ok = [round(base[w]) for w in WINS] == [1325, 2981, 5794] and \
        round(max(V[(1300.0, 1300.0, w)][1] for w in WINS)) == 2402
    print(f"\n  (1,300, 1,300) reproduces ZLEVERS R1300: {'YES' if base_ok else 'NO (run void)'}")
    pick = max(((e, f) for e in E_RISK for f in F_RISK), key=lambda c: V[(c[0], c[1], "VALIDATE")][0])
    pv = {w: V[(pick[0], pick[1], w)][0] for w in WINS}
    print(f"  best VALIDATE: E ${pick[0]:,.0f} / F ${pick[1]:,.0f}: " + " / ".join(f"${pv[w]:,.0f}" for w in WINS))
    adopt = base_ok and pick != (1300.0, 1300.0) and pv["SEARCH"] >= base["SEARCH"] and pv["HOLDOUT"] >= 1.03 * base["HOLDOUT"]
    print(f"\nVERDICT PHASERISK: {'ADOPT E $%s / F $%s' % (f'{pick[0]:,.0f}', f'{pick[1]:,.0f}') if adopt else 'keep $1,300 in both phases'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
