"""#889 own streams on 2010-15 + #890 selection haircut (docs/PREREG_889_890_OWN_ROBUST_20261208.md).

    uv run python -m scripts.own_robust_889_890_20261208 | tee docs/jx_runs/own_robust_889_890_20261208.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp
from pathlib import Path

import numpy as np
import pandas as pd

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
from backtest.engine import simulate
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import scaled
from strategies.gap_overnight import GapConfig, gap_orders
from strategies.session_orb import SessionORBConfig, generate_orders

P877, C850, C875, M, SP = P879.P877, P879.C850, P879.C875, P879.M, P879.SP
L.live_phase = P879._orig_live
EARLY = ("2010-06-07", "2016-01-01")
M.WIN["EARLY"] = EARLY
KEPT = [("NQ", "ASIA", 30), ("NQ", "LONDON", 30), ("NQ", "NY", 15), ("ES", "NY", 15), ("ES", "LONDON", 30)]
POOL = [(mk, s, n) for mk in ("NQ", "ES", "YM", "RTY") for s in ("ASIA", "LONDON", "NY") for n in (15, 30, 60)]
S50 = {"JUDGED": 16370.0, "HOLDOUT": 19123.0}
CACHE = Path(__file__).resolve().parent.parent / "data" / "cache" / "own890"
RULES, DLL = M.PRODUCTS["Lucid"]
_T: dict = {}


def spearmanr(x, y):
    """Spearman rho and a two-sided permutation p-value (10,000 shuffles, seed 1); scipy is not installed (addendum A)."""
    rx, ry = pd.Series(x).rank().to_numpy(), pd.Series(y).rank().to_numpy()
    rho = float(np.corrcoef(rx, ry)[0, 1])
    rng = np.random.default_rng(1)
    null = np.array([np.corrcoef(rx, rng.permutation(ry))[0, 1] for _ in range(10000)])
    return rho, float((np.abs(null) >= abs(rho)).mean())


def build_market(mk):
    """All 9 session/length streams of one market, through entries, every year 2010-06..2026-10 (cached)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    need = [(s, n) for s in ("ASIA", "LONDON", "NY") for n in (15, 30, 60) if not (CACHE / f"{mk}_{s}_{n}.parquet").exists()]
    if need:
        b = SP.bars(mk)
        lo, hi = SP.MARKETS[mk]
        cfg = dc.replace(SP.cfg_for(mk), entry_fill_mode="through")
        for s, n in need:
            o = generate_orders(b, SessionORBConfig(session=s, range_minutes=n, target_r=1.25, min_range=lo, max_range=hi))
            t = simulate(o, b, cfg)
            t = t[t["filled"]].sort_values("exit_ts").reset_index(drop=True)
            t.to_parquet(CACHE / f"{mk}_{s}_{n}.parquet", index=False)
        if mk == "NQ" and not (CACHE / "gap_nq_886.parquet").exists():
            t = simulate(gap_orders(b, GapConfig(0.25, 0.5, 0.5)), b, dc.replace(SP.cfg_for(mk), **C875.FILLS))
            t[t["filled"]].sort_values("exit_ts").reset_index(drop=True).to_parquet(CACHE / "gap_nq_886.parquet", index=False)
    out = {f"{mk}:{s}:{n}": pd.read_parquet(CACHE / f"{mk}_{s}_{n}.parquet") for s in ("ASIA", "LONDON", "NY")
           for n in (15, 30, 60)}
    if mk == "NQ":
        out["gap_nq_886"] = pd.read_parquet(CACHE / "gap_nq_886.parquet")
    return out


def lucid_t(t, w):
    return M.capped(M.window(C850.recost(scaled(t, 1300 / 900), "A"), w), 1200)


def one_acct(args):
    """One LucidFlex 50K account on one stream: $/yr after FX, before CrossTrade (charged once per plan)."""
    k, w = args
    t = lucid_t(_T[k], w)
    if len(t) < 2:
        return args, 0.0
    rows, _, _ = L.plan([t], False, True, True)
    return args, P877.fx(M.pstats(L.series(rows, w), w)[1])


def plan_yr(keys, w):
    filt, _ = no_cross_hedge({k: _T[k] for k in keys})
    rows, _, _ = L.plan([lucid_t(filt[k], w) for k in keys], False, True, True)
    _, yr, cash = M.pstats(L.series(rows, w), w)
    return P877.fx(yr) - P877.CROSSTRADE, cash


def early_row(k):
    t = M.window(C850.recost(scaled(_T[k], 1300 / 900), "A"), "EARLY")
    yrs = (pd.Timestamp(EARLY[1]) - pd.Timestamp(EARLY[0])).days / 365.25
    real, _, fmed, fpos = M.single(M.capped(t, 1200), RULES, DLL)
    return k, (len(t), float((t["net_pnl"] > 0).mean()) if len(t) else 0.0, t["net_pnl"].sum() / yrs, real / yrs,
               fmed / yrs, fpos)


def main() -> int:
    with mp.get_context("fork").Pool(2) as pool:
        for d in pool.map(build_market, ("NQ", "ES", "YM", "RTY"), chunksize=1):
            _T.update(d)
    kept = [f"{mk}:{s}:{n}" for mk, s, n in KEPT]

    print("#889 own streams on 2010-06-07..2015-12 (never used to choose anything), $1,300, through entries\n")
    with mp.get_context("fork").Pool(3) as pool:
        E = dict(pool.map(one_acct, [(k, "EARLY") for k in [*kept, "gap_nq_886"]], chunksize=1))
        rows = dict(pool.map(early_row, [*kept, "gap_nq_886"], chunksize=1))
    print(f"{'stream':<16}{'trades':>7}{'win':>7}{'raw net/yr':>12}{'Lucid 1 acct/yr':>17}{'recycle real/yr':>17}"
          f"{'coin flip/yr':>14}{'flip>0':>8}  verdict")
    killed = []
    for k in [*kept, "gap_nq_886"]:
        n, wr, raw, real, fmed, fpos = rows[k]
        luc = E[(k, "EARLY")]
        kill = raw <= 0 and luc <= 0
        if kill and k in kept:
            killed.append(k)
        tag = "paper row" if k == "gap_nq_886" else ("KILL" if kill else "survives")
        print(f"{k:<16}{n:>7}{wr:>7.1%}{raw:>12,.0f}{luc:>17,.0f}{real:>17,.0f}{fmed:>14,.0f}{fpos:>8.0%}  {tag}")
    y, c = plan_yr(kept, "EARLY")
    print(f"\nPlan, 5 LucidFlex 50K, 2010-15: ${y:,.0f}/yr after FX and CrossTrade (max cash ${c:,.0f})")
    if killed:
        rest = [k for k in kept if k not in killed]
        for w in ("EARLY", "JUDGED", "HOLDOUT"):
            y2, c2 = plan_yr(rest, w)
            print(f"  without {', '.join(killed)}: {w} ${y2:,.0f}/yr (cash ${c2:,.0f})")
    print(f"#889 VERDICT: {'streams killed: ' + ', '.join(killed) if killed else 'no stream killed'}\n")

    print("#890 selection haircut: 36-stream pool (NQ/ES/YM/RTY x ASIA/LONDON/NY x 15/30/60), one LucidFlex 50K each, "
          "$/yr after FX before CrossTrade\n")
    pool_keys = [f"{mk}:{s}:{n}" for mk, s, n in POOL]
    with mp.get_context("fork").Pool(3) as pool:
        R = dict(pool.map(one_acct, [(k, w) for k in pool_keys for w in ("SEARCH", "JUDGED", "HOLDOUT")], chunksize=2))
    S = np.array([R[(k, "SEARCH")] for k in pool_keys])
    order = [pool_keys[i] for i in np.argsort(-S, kind="stable")]
    print(f"{'rank':>4} {'stream':<16}{'SEARCH':>10}{'JUDGED':>10}{'HOLDOUT':>10}  kept")
    for i, k in enumerate(order, 1):
        print(f"{i:>4} {k:<16}{R[(k, 'SEARCH')]:>10,.0f}{R[(k, 'JUDGED')]:>10,.0f}{R[(k, 'HOLDOUT')]:>10,.0f}  "
              f"{'*' if k in kept else ''}")
    out = {}
    for w in ("JUDGED", "HOLDOUT"):
        H = np.array([R[(k, w)] for k in pool_keys])
        rho, p = spearmanr(S, H)
        top2 = [R[(k, w)] for k in order[:2]]
        top5 = [R[(k, w)] for k in order[:5]]
        kh = float(np.mean([R[(k, w)] for k in kept]))
        hc2, hc5 = 1 - float(np.median(top2)) / kh, 1 - float(np.median(top5)) / kh
        out[w] = (hc2, hc5)
        print(f"\n{w}: Spearman(SEARCH, {w}) {rho:.2f} (p {p:.3f}); median all 36 ${np.median(H):,.0f}; "
              f"top 5% (2) ${np.median(top2):,.0f}; top 5 ${np.median(top5):,.0f}; kept 5 mean ${kh:,.0f}")
        print("  kept streams' percentile among all 36 by " + w + ": " + ", ".join(
            f"{k} {100 * (H < R[(k, w)]).mean():.0f}%" for k in kept))
        print(f"  haircut: {hc2:.0%} (top 5%), {hc5:.0%} (top 5, sensitivity)")
    j = S50["JUDGED"] * (1 - out["JUDGED"][0])
    h = S50["HOLDOUT"] * (1 - out["HOLDOUT"][0])
    print(f"\nPlan after haircut (top 5%): JUDGED ${S50['JUDGED']:,.0f} -> ${j:,.0f}/yr; HOLDOUT ${S50['HOLDOUT']:,.0f} -> "
          f"${h:,.0f}/yr")
    print(f"  (top-5 sensitivity: JUDGED ${S50['JUDGED'] * (1 - out['JUDGED'][1]):,.0f}, HOLDOUT "
          f"${S50['HOLDOUT'] * (1 - out['HOLDOUT'][1]):,.0f})")
    print(f"#890 VERDICT: {'FLAG: haircut plan below $10,000/yr' if j < 10000 else 'no flag (haircut plan >= $10,000/yr)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
