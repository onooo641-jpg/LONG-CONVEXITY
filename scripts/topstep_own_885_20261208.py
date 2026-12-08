"""#885 Jx's own Asia/London session streams on Topstep 50K (docs/PREREG_885_TOPSTEP_OWN_ASIA_LONDON_20261208.md).

    uv run python -m scripts.topstep_own_885_20261208 | tee docs/jx_runs/topstep_own_885_20261208.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp

import pandas as pd

import scripts.profit_levers_877_20261208 as P877  # noqa: I001  (sets the AUDITW/#875 model flags first)
import scripts.friend_combo_875_20261203 as C875
import scripts.audit_w_20261207 as A
from backtest.engine import simulate
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import scaled
from strategies.session_orb import SessionORBConfig, generate_orders

M, SP, T = P877.M, P877.SP, P877.T
WINS = ("SEARCH", "VALIDATE", "HOLDOUT", "JUDGED")
TS_RULES = M.R(A.FIRMS_COST["Topstep"][0], api_monthly=0.0)
PROMO = M.R(TS_RULES, monthly=24.5, reset=24.5)
API_YR = 14.50 * 12
_ST: dict = {}


def build(mk_s_l):
    mk, s, L = mk_s_l
    lo, hi = SP.MARKETS[mk]
    b = SP.bars(mk)
    o = generate_orders(b, SessionORBConfig(session=s, range_minutes=L, target_r=1.25, min_range=lo, max_range=hi))
    cfg = dc.replace(SP.cfg_for(mk), entry_fill_mode="through")
    return f"{mk}:{s}:{L}", M._filled(simulate(o, b, cfg)) if len(o) else pd.DataFrame()


def one(args):
    key, rules, risk, w = args
    t = _ST[key]
    if t.empty or M.window(t, w).empty:
        return args, (0.0, 0.0)
    net, yr, cash = M.pstats(M.series(scaled(t, risk / 900), rules, None, w), w)
    return args, (yr, cash)


def setstats(keys, rules, risk, w, pool):
    R = dict(pool.map(one, [(k, rules, risk, w) for k in keys]))
    s = None
    for k in keys:
        t = _ST[k]
        if M.window(t, w).empty:
            continue
        x = M.series(scaled(t, risk / 900), rules, None, w)
        s = x if s is None else s.add(x, fill_value=0.0)
    net, yr, cash = M.pstats(s.ffill().fillna(0.0), w)
    return P877.fx(yr) - API_YR, cash, R


def main() -> int:
    combos = [(mk, s, L) for mk in ("NQ", "ES", "YM", "RTY") for s in ("ASIA", "LONDON") for L in (15, 30, 60)]
    with mp.get_context("fork").Pool(2) as pool:
        raw = dict(pool.map(build, combos, chunksize=1))
    own5 = T.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}, "through")
    _ST.update(raw)
    print("#885 own Asia/London session streams on Topstep 50K Consistency (real-time floor), through entries, $900 risk\n")
    with mp.get_context("fork").Pool(3) as pool:
        S = dict(pool.map(one, [(k, TS_RULES, 900, "SEARCH") for k in raw], chunksize=1))
        rank = sorted(raw, key=lambda k: -S[(k, TS_RULES, 900, "SEARCH")][0])
        print("SEARCH 2016-20, one account each ($/yr before FX/API): " + ", ".join(
            f"{k} ${S[(k, TS_RULES, 900, 'SEARCH')][0]:,.0f}" for k in rank))
        pick, seen = [], set()
        for k in rank:
            mk, s, _ = k.split(":")
            if S[(k, TS_RULES, 900, "SEARCH")][0] > 0 and (mk, s) not in seen:
                pick.append(k)
                seen.add((mk, s))
            if len(pick) == 5:
                break
        print(f"\nSelected (SEARCH > 0, top 5, one per market+session): {', '.join(pick) or 'none'}")
        if not pick:
            print("FAIL: no stream is positive in SEARCH")
            return 0
        filt, skipped = no_cross_hedge({**{f"L:{k}": v for k, v in own5.items()}, **{k: raw[k] for k in pick}})
        _ST.update({k: filt[k] for k in pick})
        print(f"anti-hedge vs Lucid #829 streams and each other: skipped {[(k, skipped[k]) for k in pick]}\n")
        res = {}
        for label, rules, risk in (("list, $900", TS_RULES, 900), ("list, $600", TS_RULES, 600),
                                   ("list, $1,300", TS_RULES, 1300), ("promo 50% off, $900", PROMO, 900)):
            out = {w: setstats(pick, rules, risk, w, pool) for w in WINS}
            res[label] = out
            print(f"  {label:<20} " + " | ".join(f"{w} ${out[w][0]:>7,.0f} (cash ${out[w][1]:>6,.0f})" for w in WINS))
        print("\nPer stream (list, $900, $/yr): ")
        for k in pick:
            print(f"  {k:<16} " + " | ".join(f"{w} ${res['list, $900'][w][2][(k, TS_RULES, 900, w)][0]:>7,.0f}" for w in WINS))
    lo = pd.Timestamp("2021-01-01", tz="UTC")
    print("\nLongest gap between trades 2021-26 (Topstep closes an XFA after 30 days without trading):")
    for k in pick:
        d = pd.to_datetime(pd.Series(sorted(set(_ST[k][_ST[k]["entry_ts"] >= lo]["trading_date"]))))
        print(f"  {k:<16} {int(d.diff().dt.days.max()) if len(d) > 1 else 'n/a'} days, {len(d)} trading days")
    fr = C875._book(C875._bars(), P877.STRATS["original"], 900, False)
    print("\nOverlap with the friend's original (share of each stream's trades):")
    worst = 0.0
    for k in pick:
        t = _ST[k]
        same = opp = 0
        for r in t.itertuples():
            g = fr[(fr["entry_ts"] < r.exit_ts) & (fr["exit_ts"] > r.entry_ts)]
            near = fr[(fr["entry_ts"] - r.entry_ts).abs() <= pd.Timedelta(minutes=5)]
            same += bool((near["direction"] == r.direction).any())
            opp += bool((g["direction"] != r.direction).any())
        n = max(len(t), 1)
        worst = max(worst, same / n, opp / n)
        print(f"  {k:<16} same within 5 min {same / n:.1%}, opposite while both open {opp / n:.1%}")
    b = res["list, $900"]
    ok = b["JUDGED"][0] >= 5000 and b["HOLDOUT"][0] >= 3000 and max(v[1] for v in b.values()) <= 10000 and worst < 0.01
    print(f"\nPASS bar (list, $900): JUDGED >= $5,000, HOLDOUT >= $3,000, cash <= $10,000, friend overlap < 1% -> "
          f"{'PASS' if ok else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
