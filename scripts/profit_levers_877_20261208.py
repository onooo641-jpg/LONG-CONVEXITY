"""#877 profit levers at Lucid, Topstep and DayTraders under the corrected model (docs/PREREG_877_PROFIT_LEVERS_20261208.md).

    uv run python -m scripts.profit_levers_877_20261208 | tee docs/jx_runs/profit_levers_877_20261208.txt
"""
from __future__ import annotations

import multiprocessing as mp

import pandas as pd

import scripts.dt_activity_847_20261202 as DT
import scripts.friend_combo_875_20261203 as C875  # AUDITW model; sets --lucid-cons 0.40 --mae-dll
import scripts.lucid_comm_850_20261202 as C850
import scripts.lucid_live_843_20261201 as L
from bridge.signals import FRIEND_VARIANTS
from scripts.lucid_live_843_20261201 import DLL, SP, T
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import scaled

A, M = C875.A, C875.M
FX, CROSSTRADE = A.FX, 49.0 * 12
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
DT_RULES = DT.eod(99.0, True)
C875.FIRMS = {**A.FIRMS_COST, "DayTraders": (DT_RULES, None)}      # _ev reads this module global
STRATS = {"W": dict(FRIEND_VARIANTS["ltf_sweep#868W"]), "original": {}}
RISKS_A = (600, 900, 1100, 1300)
CURRENT_A = {"Lucid": 1300, "Topstep": 1300, "DayTraders": 900}
RISKS_B = (900, 1100, 1300)
NQ3 = ("NQ:ASIA", "NQ:LONDON", "NQ:NY")
_BARS = None


def fx(v):
    return v * (1 - FX) if v > 0 else v


def job_a(args):
    s, r = args
    ev, same, n = C875.run(_BARS, dict(STRATS[s], risk=r))
    return args, ev


def adopt(cands, cur, ok_cash=lambda k: True):
    """cands: {key: {window: $/yr}}; pick best VALIDATE (cash-ok); adopt only if SEARCH and HOLDOUT >= current."""
    ok = [k for k in cands if ok_cash(k)]
    if not ok:                                      # addendum B: nothing meets the cash bar -> keep the current choice
        return None, cur
    pick = max(ok, key=lambda k: cands[k]["VALIDATE"])
    keep = all(cands[pick][w] >= cands[cur][w] for w in ("SEARCH", "HOLDOUT"))
    return pick, (pick if keep else cur)


def lucid_own(book, r, w):
    st = [M.capped(M.window(C850.recost(scaled(t, r / 900), "A"), w), DLL) for t in book.values()]
    return M.pstats(L.series(L.plan(st, False, True, True)[0], w), w)


def dt_own(book, variant, w):
    if variant == "C1":
        return M.pstats(sum(M.series(t, DT_RULES, None, w) for t in book.values()), w)
    r = {"C2": 450, "C3": 600, "C4": 900}[variant]
    acct = pd.concat([scaled(book[k], r / 900) for k in NQ3]).sort_values("exit_ts").reset_index(drop=True)
    s = M.series(daily(acct), DT_RULES, None, w)
    return M.pstats(5 * s, w)


def daily(t):
    """Addendum A: one row per trading day (recycle walks end-of-day limits one trade a day). Exact for trades that never
    overlap: P&L adds up; the day's worst open loss is the worst of (closed P&L so far today - open trade's adverse move)."""
    rows = []
    for _, g in t.sort_values("entry_ts").groupby("trading_date", sort=True):
        before = g["net_pnl"].cumsum().shift(fill_value=0.0)
        worst = max(0.0, float((g["mae_usd"] - before).max()), float((-g["net_pnl"].cumsum()).max()))
        first = g.iloc[0].copy()
        first["exit_ts"] = g["exit_ts"].max()
        for c in ("net_pnl", "gross_pnl"):
            first[c] = float(g[c].sum())
        first["mae_usd"] = worst
        first["mfe_usd"] = float((before + g["mfe_usd"]).max())
        first["contracts"] = int(g["contracts"].max())
        rows.append(first)
    return pd.DataFrame(rows).sort_values("exit_ts").reset_index(drop=True)


def overlaps(t):
    t = t.sort_values("entry_ts")
    return int((t.entry_ts.to_numpy()[1:] < t.exit_ts.cummax().to_numpy()[:-1]).sum())


def main() -> int:
    global _BARS
    _BARS = C875._bars()
    print("#877 profit levers (corrected model; SEARCH 2016-20 / VALIDATE 2021-23 / HOLDOUT 2024-26 kill-only), $/yr\n")

    # ---- Part A
    jobs = [(s, r) for s in STRATS for r in RISKS_A]
    with mp.get_context("fork").Pool(3) as pool:
        RA = dict(pool.map(job_a, jobs, chunksize=1))
    print("Part A: friend's risk per trade, one account per firm (worse of on-time and 1 min late)")
    best_a = {}
    for f in C875.FIRMS:
        print(f"  {f}")
        choice = {}
        for s in STRATS:
            cands = {r: RA[(s, r)][f] for r in RISKS_A}
            for r in RISKS_A:
                print(f"    {s:<9} ${r:>5,}: " + " / ".join(f"{cands[r][w]:>7,.0f}" for w in WINS))
            pick, adopted = adopt(cands, CURRENT_A[f])
            choice[s] = adopted
            print(f"    {s:<9} pick ${pick:,} on VALIDATE -> {'ADOPT' if adopted == pick and pick != CURRENT_A[f] else 'keep'} "
                  f"${adopted:,} (current ${CURRENT_A[f]:,})")
        bs = max(STRATS, key=lambda s: RA[(s, choice[s])][f]["VALIDATE"])
        best_a[f] = (bs, choice[bs])
        e = RA[(bs, choice[bs])][f]
        print(f"    -> better at {f}: {bs} at ${choice[bs]:,}: " + " / ".join(f"{e[w]:,.0f}" for w in WINS) + "\n")

    # ---- own book
    sp = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    own = T.book(sp, "through")
    print("Own streams (#829 book, through entries); NQ ASIA+LONDON+NY overlapping trades when packed: "
          f"{overlaps(pd.concat([own[k] for k in NQ3]))}\n")

    # ---- Part B
    print("Part B: own streams' risk per trade at Lucid, 5 accounts (#850 model; before CrossTrade and FX)")
    RB = {r: {w: lucid_own(own, r, w) for w in WINS} for r in RISKS_B}
    for r in RISKS_B:
        print(f"  ${r:>5,}: " + " | ".join(f"{w} ${RB[r][w][1]:>7,.0f} (cash ${RB[r][w][2]:>6,.0f})" for w in WINS), flush=True)
    pick_b, b = adopt({r: {w: RB[r][w][1] for w in WINS} for r in RISKS_B}, 900,
                      lambda r: max(RB[r][w][2] for w in WINS) <= 5000)
    print(f"  pick ${pick_b:,} -> {'ADOPT' if b != 900 else 'keep'} ${b:,}\n")

    # ---- Part C
    print("Part C: own streams at DayTraders EOD $99 (activity rule), 5 accounts")
    VC = ("C1", "C2", "C3", "C4")
    lab = {"C1": "one stream/account $900", "C2": "NQ x3 per account $450", "C3": "NQ x3 per account $600",
           "C4": "NQ x3 per account $900"}
    RC = {v: {w: dt_own(own, v, w) for w in WINS} for v in VC}
    for v in VC:
        print(f"  {v} {lab[v]:<24}: " + " | ".join(f"{w} ${RC[v][w][1]:>7,.0f} (cash ${RC[v][w][2]:>6,.0f})" for w in WINS),
              flush=True)
    pick_c, c = adopt({v: {w: RC[v][w][1] for w in WINS} for v in VC}, "C1", lambda v: max(RC[v][w][2] for w in WINS) <= 8000)
    print(f"  pick {pick_c} -> {'ADOPT' if c != 'C1' else 'keep'} {c}\n")

    # ---- Part D
    fs, fr = best_a["Topstep"]
    friend = C875._book(_BARS, STRATS[fs], fr, False)
    filt, sk = no_cross_hedge({**own, "friend": friend})
    own_f = {k: v for k, v in filt.items() if k != "friend"}
    print(f"Part D: combined plan (information). Topstep runs {fs} at ${fr:,}; anti-hedge skipped {sk}")
    for w in ("JUDGED", "HOLDOUT"):
        lu = lucid_own(own_f, b, w)
        dt = dt_own(own_f, c, w)
        tp = M.pstats(M.series(filt["friend"], *A.FIRMS_COST["Topstep"], w), w)
        for n in (0, 1, 3, 5):
            tot = fx(lu[1]) - CROSSTRADE + fx(dt[1]) + n * fx(tp[1])
            cash = lu[2] + dt[2] + n * tp[2]
            print(f"  {w:<8} Lucid 5 own (${b:,}) ${fx(lu[1]) - CROSSTRADE:>7,.0f} + DayTraders 5 ({c}) ${fx(dt[1]):>7,.0f} + "
                  f"Topstep {n} x ${fx(tp[1]):>6,.0f} = ${tot:>7,.0f}/yr, cash ${cash:>6,.0f}; with 22% luck haircut ${0.78 * tot:>7,.0f}",
                  flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
