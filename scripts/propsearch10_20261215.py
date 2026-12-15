# ruff: noqa: I001  (firm scripts import P879 first: it sets the #877/AUDITW model flags)
"""PROPSEARCH10 Stage A: every already-modelled firm re-priced on Z only, Topstep's ROI as the bar
(docs/PREREG_PROPSEARCH10_20261215.md).

    uv run python -m scripts.propsearch10_20261215 | tee docs/jx_runs/propsearch10_20261215.txt
"""
from __future__ import annotations

import contextlib
import dataclasses as dc
import io
import multiprocessing as mp
import sys

with contextlib.redirect_stdout(io.StringIO()):
    import scripts.firmfit_20261208 as FF
    import scripts.ps9_elevate_20261209 as EL
    import scripts.ps9_ftmo_20261209 as FT
    import scripts.ps9_blusky_20261209 as BS
    import scripts.ps9_boxcar_20261209 as BC
    import scripts.finotive_20261209 as FN
    import scripts.ps9_tradeday_20261209 as TD
    import scripts.bulenox_eod_20261209 as BE
    import scripts.ffn_steady_20261209 as FS
    import scripts.nextprop_20261208 as NP
    import scripts.ttp_reopen_20261209 as TT
sys.argv = sys.argv[:1]

BX = BE.BX
WINS = ("VALIDATE", "HOLDOUT")
RISKS = (900, 1300)
_CUR: dict = {}
BX.books = lambda risk, late: _CUR["a"]     # Bulenox prices the books handed to it (Z here)


def _close(r):
    return dc.replace(r, realtime_mll=False, realtime_eval=False)


BULENOX = [p for p in BX.PRODUCTS if "Opt 2" in p]
# name -> (cap, pricer(accts, n, w, risk, late) -> ($/yr, cash), verdict?)
FIRMS = {
    "Topstep 50K (baseline)": (5, lambda a, n, w, r, lt: FF.price("Topstep", a[:n], w), False),
    "Lucid (reference)": (5, lambda a, n, w, r, lt: FF.price("Lucid", a[:n], w), False),
    "TTP Prime (reference)": (5, lambda a, n, w, r, lt: TT.price("Z", r, lt, w, n), False),
    "DayTraders EOD $99": (5, lambda a, n, w, r, lt: FF.price("DayTraders $99", a[:n], w), True),
    "Elevate X Standard": (5, lambda a, n, w, r, lt: EL.price(a, w, n, EL.STD), True),
    "FTMO Growth": (3, lambda a, n, w, r, lt: FT.price(a, w, n, FT.PLANS["Growth"], FT.DLL["Growth"]), True),
    "FTMO Pro": (3, lambda a, n, w, r, lt: FT.price(a, w, n, FT.PLANS["Pro"], FT.DLL["Pro"]), True),
    "FTMO Growth close-only (info)": (3, lambda a, n, w, r, lt: FT.price(a, w, n, _close(FT.PLANS["Growth"]),
                                                                         FT.DLL["Growth"]), False),
    "FTMO Pro close-only (info)": (3, lambda a, n, w, r, lt: FT.price(a, w, n, _close(FT.PLANS["Pro"]), FT.DLL["Pro"]),
                                   False),
    "BluSky Launch": (1, lambda a, n, w, r, lt: BS.price(a, w, n), True),
    "Boxcar Prime": (5, lambda a, n, w, r, lt: BC.price(a, w, n), True),
    "Finotive 1-Step": (5, lambda a, n, w, r, lt: FN.price(a[:n], w), True),
    "TradeDay EOD": (5, lambda a, n, w, r, lt: TD.price(a, w, n, TD.PLANS["EOD"]), True),
    "TradeDay Intraday": (5, lambda a, n, w, r, lt: TD.price(a, w, n, TD.PLANS["Intraday"]), True),
    "FFN STEADY": (5, lambda a, n, w, r, lt: FS.price(a[:n], w, FS.VERDICT), True),
    "NextPropTrader": (5, lambda a, n, w, r, lt: NP.price(a[:n], w), True),
    "IQ Capital": (5, lambda a, n, w, r, lt: FF.price("IQ", a[:n], w), True),
}
for _p in BULENOX:
    FIRMS[f"Bulenox {_p}"] = (5, (lambda p: lambda a, n, w, r, lt: (_CUR.__setitem__("a", a[:n]),
                                                                       BE.price(p, r, lt, w))[1])(_p), True)


def job(args):
    firm, risk, late, w, n = args
    cap, f, _ = FIRMS[firm]
    try:
        return args, f(FF.accounts("Z", risk, late), n, w, risk, late)
    except Exception as exc:  # noqa: BLE001
        return args, (float("nan"), float("nan"), f"{exc.__class__.__name__}: {exc}"[:120])


def main() -> int:
    specs = [("friend", "Z", (r, lt)) for r in RISKS for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        for (_, a, b), v in pool.map(FF.build, specs, chunksize=1):
            FF._B[(a, b[0], b[1])] = v
    caps = sorted({1} | {c for c, _, _ in FIRMS.values()})
    jobs = [(f, r, lt, w, n) for f, (cap, _, _) in FIRMS.items()
            for n in (caps if f.startswith("Topstep") else sorted({1, cap})) for r in RISKS
            for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    err = {k: v[2] for k, v in R.items() if len(v) > 2}
    for k, e in list(err.items())[:5]:
        print("ERROR", k, e)

    def cell(f, r, n):
        v = {w: min(R[(f, r, lt, w, n)][0] for lt in (False, True)) for w in WINS}
        cash = max(R[(f, r, lt, w, n)][1] for lt in (False, True) for w in WINS)
        roi = v["HOLDOUT"] / cash if cash > 0 else float("nan")
        return v, cash, roi

    print("PROPSEARCH10 Stage A: Z only, certain-only fills, worse of on-time and 1 min late; net $/yr after each firm's\n"
          "costs and FX; cash = max hole 2021-26; ROI = 2024-26 $/yr / cash. Each firm's own model and breach basis.\n")
    print(f"{'firm':<34}{'accts':>6}{'risk':>7}{'2021-23':>10}{'2024-26':>10}{'cash':>9}{'ROI':>8}")
    for f, (cap, _, _) in FIRMS.items():
        for n in (caps if f.startswith("Topstep") else sorted({1, cap})):
            for r in RISKS:
                v, cash, roi = cell(f, r, n)
                print(f"{f:<34}{n:>6}{r:>7,}{v['VALIDATE']:>10,.0f}{v['HOLDOUT']:>10,.0f}{cash:>9,.0f}{roi:>8.0%}")
    print("\nVerdict (cap count; risk chosen by 2021-23; bar: 2024-26 >= $3,000, 2021-23 >= 0, ROI >= Topstep's Z ROI at the"
          " same risk and account count)")
    for f, (cap, _, verdict) in FIRMS.items():
        r = max(RISKS, key=lambda x: cell(f, x, cap)[0]["VALIDATE"])
        v, cash, roi = cell(f, r, cap)
        _, _, ts_roi = cell("Topstep 50K (baseline)", r, cap)
        ok = v["HOLDOUT"] >= 3000 and v["VALIDATE"] >= 0 and roi >= ts_roi
        tag = ("PASS" if ok else "FAIL") if verdict else "info"
        print(f"  {f:<34} Z ${r:,} x{cap}: 2021-23 {v['VALIDATE']:>8,.0f}, 2024-26 {v['HOLDOUT']:>8,.0f}, cash "
              f"{cash:>7,.0f}, ROI {roi:>5.0%} vs Topstep {ts_roi:>5.0%} -> {tag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
