"""#886 new signal families (docs/PREREG_886_NEW_SIGNALS_20261208.md).

    uv run python -m scripts.new_signals_886_20261208 | tee docs/jx_runs/new_signals_886_20261208.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import scripts.lucid_levers_879_20261208 as P879  # noqa: I001  (sets the #877 model flags first)
import scripts.lucid_live_843_20261201 as L
import scripts.audit_w_20261207 as A
from backtest.engine import simulate
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import scaled
from strategies.gap_overnight import GapConfig, ONBConfig, gap_orders, onb_orders

P877, C850, C875, M, SP, T = P879.P877, P879.C850, P879.C875, P879.M, P879.SP, P879.T
L.live_phase = P879._orig_live
WINS = ("SEARCH", "VALIDATE", "HOLDOUT", "JUDGED")
CT_YR = 49.0 * 12
S50 = {"SEARCH": 4476, "VALIDATE": 13104, "HOLDOUT": 19123, "JUDGED": 16370}
TS_RULES, _ = A.FIRMS_COST["Topstep"]
_C: dict = {}
_OWN: dict = {}
_FRIEND = None


def gen(spec):
    fam, mk, args = spec
    b = SP.bars(mk)
    o = gap_orders(b, GapConfig(*args)) if fam == "GAP" else onb_orders(b, ONBConfig(*args))
    cfg = dc.replace(SP.cfg_for(mk), **C875.FILLS)
    key = f"{fam} {mk} " + " ".join(str(a) for a in args)
    return key, M._filled(simulate(o, b, cfg)).sort_values("exit_ts").reset_index(drop=True)


def lucid(t):
    return M.capped(C850.recost(scaled(t, 1300 / 900), "A"), 1200).sort_values("exit_ts").reset_index(drop=True)


def win_job(args):
    key, w = args
    t = M.window(lucid(_C[key]), w)
    if t.empty:
        return args, (0.0, 0.0)
    rows, _, _ = L.plan([t], False, True, True)
    _, yr, _ = M.pstats(L.series(rows, w), w)
    tt = M.window(scaled(_C[key], 1300 / 900), w)
    ts = M.pstats(M.series(tt, TS_RULES, None, w), w)[1] if not tt.empty else 0.0
    return args, (P877.fx(yr) - CT_YR, P877.fx(ts))


def plan_job(args):
    key, out, w = args
    book = {k: v for k, v in _OWN.items() if k != out}
    book["new"] = _C[key]
    filt, _ = no_cross_hedge({**book, "friend": _FRIEND})
    st = [M.capped(M.window(C850.recost(scaled(t, 1300 / 900), "A"), w), 1200) for k, t in filt.items() if k != "friend"]
    rows, _, _ = L.plan(st, False, True, True)
    _, yr, cash = M.pstats(L.series(rows, w), w)
    return args, (P877.fx(yr) - CT_YR, cash)


def main() -> int:
    global _FRIEND
    specs = [("GAP", mk, (g, f, k)) for mk in ("NQ", "ES") for g in (0.25, 0.5, 0.75) for f in (0.5, 1.0) for k in (0.5, 1.0)]
    specs += [("ONB", mk, (r, s)) for mk in ("NQ", "ES") for r in (1.0, 1.25, 1.5) for s in ("mid", "edge")]
    with mp.get_context("fork").Pool(2) as pool:
        _C.update(dict(pool.map(gen, specs, chunksize=1)))
    P877._BARS = C875._bars()
    _OWN.update(T.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}, "through"))
    _FRIEND = C875._book(P877._BARS, P877.STRATS["W"], 1300, False)
    print("#886 new signal families, one LucidFlex 50K at $1,300 (net $/yr after FX and CrossTrade); Topstep 50K one "
          "account for information\n")
    with mp.get_context("fork").Pool(3) as pool:
        R = dict(pool.map(win_job, [(k, w) for k in _C for w in WINS], chunksize=1))
        rank = sorted(_C, key=lambda k: -R[(k, "SEARCH")][0])
        print(f"{'candidate':<24}{'trades':>7}" + "".join(f"{w:>10}" for w in WINS) + " | Topstep JUDGED")
        for k in rank:
            print(f"{k:<24}{len(_C[k]):>7}" + "".join(f"{R[(k, w)][0]:>10,.0f}" for w in WINS) + f" | {R[(k, 'JUDGED')][1]:>8,.0f}")
        fwd = []
        for fam in ("GAP", "ONB"):
            best = next((k for k in rank if k.startswith(fam) and R[(k, "SEARCH")][0] > 0), None)
            if best is None:
                print(f"\n{fam}: no candidate positive in SEARCH -> family dropped")
                continue
            v, h = R[(best, "VALIDATE")][0], R[(best, "HOLDOUT")][0]
            alive = v >= 0 and h >= 0
            print(f"\n{fam}: forwarded {best} (SEARCH ${R[(best, 'SEARCH')][0]:,.0f}); VALIDATE ${v:,.0f}, HOLDOUT ${h:,.0f}"
                  f" -> {'alive' if alive else 'KILLED (kill-only check)'}")
            if alive:
                fwd.append(best)
        verdict = "FAIL"
        for best in fwd:
            P = dict(pool.map(plan_job, [(best, out, w) for out in _OWN for w in WINS], chunksize=1))
            print(f"\nPlan test for {best}: replace one #829 stream (S50: " + ", ".join(f"{w} ${S50[w]:,}" for w in WINS) + ")")
            for out in _OWN:
                print(f"  replace {out:<10}: " + " | ".join(f"{w} ${P[(best, out, w)][0]:>7,.0f}" for w in WINS)
                      + f" | max cash ${max(P[(best, out, w)][1] for w in WINS):,.0f}")
            out = max(_OWN, key=lambda o: P[(best, o, "SEARCH")][0])
            x = {w: P[(best, out, w)] for w in WINS}
            ok = (x["SEARCH"][0] >= S50["SEARCH"] and x["VALIDATE"][0] >= S50["VALIDATE"]
                  and x["HOLDOUT"][0] >= S50["HOLDOUT"] and max(v[1] for v in x.values()) <= 10000)
            print(f"  chosen on SEARCH: replace {out} -> {'PASS' if ok else 'FAIL'}")
            verdict = "PASS" if ok else verdict
    print(f"\n#886 VERDICT: {verdict}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
