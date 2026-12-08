"""#891 different risk in Lucid's evaluation and funded phases (docs/PREREG_891_PHASE_RISK_20261208.md).

    uv run python -m scripts.phase_risk_891_20261208 | tee docs/jx_runs/phase_risk_891_20261208.txt
"""
from __future__ import annotations

import multiprocessing as mp

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
from backtest.recycle import Policy
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import scaled

P877, C850, C875, M, SP, T = P879.P877, P879.C850, P879.C875, P879.M, P879.SP, P879.T
WINS = ("SEARCH", "VALIDATE", "HOLDOUT", "JUDGED")
E_RISK, F_RISK = (900, 1300, 1800, 2400), (900, 1300, 1800)
_EVAL, _FUNDED, _LIVE = L.eval_phase, L.funded_phase, P879._orig_live
_MAP: dict = {}
_OWN: dict = {}


def _ev(t, start):
    return _EVAL(_MAP[id(t)][0], start)


def _fu(t, start):
    return _FUNDED(_MAP[id(t)][1], start)


def _li(t, start):
    return _LIVE(_MAP[id(t)][1], start)


L.eval_phase, L.funded_phase, L.live_phase = _ev, _fu, _li


def prep(t, risk, w):
    return M.capped(M.window(C850.recost(scaled(t, risk / 900), "A"), w), 1200)


def job(args):
    e, f, w = args
    P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    _MAP.clear()
    st = []
    for t in _OWN.values():
        te, tf = prep(t, e, w), prep(t, f, w)
        _MAP[id(tf)] = (te, tf)
        st.append(tf)
    rows, _, _ = L.plan(st, False, True, True)
    _, yr, cash = M.pstats(L.series(rows, w), w)
    return args, (P877.fx(yr) - P877.CROSSTRADE, cash)


def main() -> int:
    P877._BARS = C875._bars()
    own = T.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}, "through")
    friend = C875._book(P877._BARS, P877.STRATS["W"], 1300, False)
    filt, _ = no_cross_hedge({**own, "friend": friend})
    _OWN.update({k: v for k, v in filt.items() if k != "friend"})
    print("#891 evaluation risk E vs funded/live risk F, 5 LucidFlex 50K on the #829 streams (S50 pipeline), "
          "net $/yr after FX and CrossTrade\n")
    jobs = [(e, f, w) for e in E_RISK for f in F_RISK for w in WINS]
    with mp.get_context("fork").Pool(3) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    print(f"{'E (eval)':>9}{'F (funded)':>11}" + "".join(f"{w:>11}" for w in WINS) + f"{'max cash':>11}")
    for e in E_RISK:
        for f in F_RISK:
            print(f"{e:>9,}{f:>11,}" + "".join(f"{R[(e, f, w)][0]:>11,.0f}" for w in WINS)
                  + f"{max(R[(e, f, w)][1] for w in WINS):>11,.0f}" + ("   <- S50" if (e, f) == (1300, 1300) else ""))
    base = {w: R[(1300, 1300, w)][0] for w in WINS}
    best = max(((e, f) for e in E_RISK for f in F_RISK), key=lambda p: R[(*p, "SEARCH")][0])
    b = {w: R[(*best, w)] for w in WINS}
    ok = (best != (1300, 1300) and all(b[w][0] >= base[w] for w in ("SEARCH", "VALIDATE", "HOLDOUT"))
          and max(v[1] for v in b.values()) <= 10000)
    print(f"\nBest on SEARCH: E ${best[0]:,} / F ${best[1]:,} -> " + " | ".join(f"{w} ${b[w][0]:,.0f}" for w in WINS))
    print(f"#891 VERDICT: {'ADOPT E/F ' + str(best) if ok else 'keep S50 (1,300 / 1,300)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
