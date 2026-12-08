# ruff: noqa: I001  (P877 must be imported first: it sets the AUDITW/#875 model flags)
"""#888 strategies independent of the friend that pay at Topstep (docs/PREREG_888_TOPSTEP_INDEPENDENT_20261208.md).

    uv run python -m scripts.topstep_indep_888_20261208 | tee docs/jx_runs/topstep_indep_888_20261208.txt
"""
from __future__ import annotations

import dataclasses as dc
import itertools
import multiprocessing as mp
from pathlib import Path

import pandas as pd

import scripts.profit_levers_877_20261208 as P877
import scripts.friend_combo_875_20261203 as C875
import scripts.audit_w_20261207 as A
from backtest.engine import simulate
from ict import data as D
from scripts.marketmix_20261120 import no_cross_hedge
from scripts.radar_price import scaled
from strategies import or5_retest, registry
from strategies.gap_overnight import GapConfig, ONBConfig, gap_orders, onb_orders
from strategies.session_orb import SessionORBConfig, generate_orders

M, SP, T = P877.M, P877.SP, P877.T
WINS = ("SEARCH", "VALIDATE", "HOLDOUT", "JUDGED")
TS_RULES = M.R(A.FIRMS_COST["Topstep"][0], api_monthly=0.0)
API_YR = 14.50 * 12
ICT = ("po3_judas", "silver_bullet", "turtle_soup", "ob_retest", "breaker_retest", "sfp_reversal")
CACHE = Path(__file__).resolve().parent.parent / "data" / "cache" / "own888"
SEARCH_END = pd.Timestamp("2021-01-01", tz="UTC")
_ST: dict = {}


def specs_for(mk):
    s = []
    if mk in ("NQ", "ES"):
        s += [("ICT", mk, (n,)) for n in ICT] + [("OR5", mk, ())]
        s += [("GAP", mk, (g, f, k)) for g in (0.25, 0.5, 0.75) for f in (0.5, 1.0) for k in (0.5, 1.0)]
        s += [("ONB", mk, (r, st)) for r in (1.0, 1.25, 1.5) for st in ("mid", "edge")]
    s += [("ORB", mk, (L,)) for L in (15, 30, 60)]
    return s


def key(spec):
    fam, mk, args = spec
    return f"{fam} {mk} " + " ".join(str(a) for a in args)


def build_market(mk):
    CACHE.mkdir(parents=True, exist_ok=True)
    specs = specs_for(mk)
    need = [s for s in specs if not (CACHE / f"{key(s).replace(' ', '_')}.parquet").exists()]
    if need:
        b = SP.bars(mk)
        cfg = dc.replace(SP.cfg_for(mk), **C875.FILLS)
        b5 = None
        lo, hi = SP.MARKETS[mk]
        for s in need:
            fam, _, args = s
            if fam == "ICT":
                if b5 is None:
                    b5 = D.load("5m") if mk == "NQ" else D.add_time_columns(D.resample_1m_to_5m(b[["ts", "open", "high", "low", "close", "volume"]]))
                o = registry.generate(args[0], b5)
            elif fam == "OR5":
                o = or5_retest.generate_orders(b)
            elif fam == "GAP":
                o = gap_orders(b, GapConfig(*args))
            elif fam == "ONB":
                o = onb_orders(b, ONBConfig(*args))
            else:
                o = generate_orders(b, SessionORBConfig(session="NY", range_minutes=args[0], target_r=1.25, min_range=lo,
                                                        max_range=hi))
            t = M._filled(simulate(o, b, cfg)) if len(o) else pd.DataFrame()
            if t.empty:
                t = pd.DataFrame({"entry_ts": pd.Series(dtype="datetime64[ns, UTC]")})
            t.sort_values("exit_ts").reset_index(drop=True).to_parquet(CACHE / f"{key(s).replace(' ', '_')}.parquet") \
                if "exit_ts" in t else t.to_parquet(CACHE / f"{key(s).replace(' ', '_')}.parquet")
    return {key(s): pd.read_parquet(CACHE / f"{key(s).replace(' ', '_')}.parquet") for s in specs}


def overlap(t, fr):
    """Share of t's trades with a same-direction friend entry within 5 min, and with an opposite friend trade open."""
    if t.empty or "direction" not in t:
        return 0.0, 0.0
    od = fr.groupby("trading_date")
    same = opp = 0
    for r in t.itertuples():
        if r.trading_date not in od.groups:
            continue
        g = od.get_group(r.trading_date)
        same += bool(((g["direction"] == r.direction) & ((g["entry_ts"] - r.entry_ts).abs() <= pd.Timedelta(minutes=5))).any())
        opp += bool(((g["direction"] != r.direction) & (g["entry_ts"] < r.exit_ts) & (g["exit_ts"] > r.entry_ts)).any())
    return same / len(t), opp / len(t)


def shifted(fr):
    """The friend's trades moved to his next trading date at the same clock time (chance level)."""
    d = sorted(fr["trading_date"].unique())
    nxt = dict(itertools.pairwise(d))
    f = fr[fr["trading_date"].isin(nxt)].copy()
    delta = pd.to_timedelta([(pd.Timestamp(nxt[x]) - pd.Timestamp(x)).days for x in f["trading_date"]], unit="D")
    f["entry_ts"] = f["entry_ts"] + delta
    f["exit_ts"] = f["exit_ts"] + delta
    f["trading_date"] = [nxt[x] for x in f["trading_date"]]
    return f


def one(args):
    k, risk, w = args
    t = _ST[k]
    if t.empty or "exit_ts" not in t or len(M.window(t, w)) < 2:   # addendum B: <2 trades scores $0
        return args, 0.0
    try:
        return args, M.pstats(M.series(scaled(t, risk / 900), TS_RULES, None, w), w)[1]
    except AttributeError:   # addendum B: a near-empty stream gives recycle() an empty timeline (no 'ts'); scores $0
        return args, 0.0


def setstats(keys, risk, w):
    s = None
    for k in keys:
        if M.window(_ST[k], w).empty:
            continue
        x = M.series(scaled(_ST[k], risk / 900), TS_RULES, None, w)
        s = x if s is None else s.add(x, fill_value=0.0)
    _, yr, cash = M.pstats(s.ffill().fillna(0.0), w)
    return P877.fx(yr) - API_YR, cash


def main() -> int:
    with mp.get_context("fork").Pool(2) as pool:
        raw = {}
        for d in pool.map(build_market, ("NQ", "ES", "YM", "RTY"), chunksize=1):
            raw.update(d)
    _ST.update(raw)
    bars = C875._bars()
    fr = C875._book(bars, P877.STRATS["original"], 900, False)
    w_book = C875._book(bars, P877.STRATS["W"], 900, False)
    frs = shifted(fr)
    print("#888 strategies independent of the friend, one Topstep 50K Consistency account each (real-time floor), "
          "$900 risk, certain-only fills\n")
    ws, wo = overlap(w_book, fr)
    cs, co = overlap(w_book, frs)
    print(f"Context: W vs friend's original: same {ws:.1%} (chance {cs:.1%}), opposite {wo:.1%} (chance {co:.1%})\n")
    with mp.get_context("fork").Pool(3) as pool:
        S = dict(pool.map(one, [(k, 900, w) for k in raw for w in WINS], chunksize=4))
    ov = {}
    for k, t in raw.items():
        ts = t[t["entry_ts"] < SEARCH_END] if "entry_ts" in t else t
        ov[k] = overlap(ts, fr)
    rank = sorted(raw, key=lambda k: -S[(k, 900, "SEARCH")])
    print(f"{'stream':<26}{'trades/yr':>10}{'SEARCH':>10}{'VALIDATE':>10}{'HOLDOUT':>10}{'JUDGED':>10}"
          f"  same  opp (SEARCH overlap)  band")
    yrs = 10.83
    for k in rank:
        s, o = ov[k]
        band = "independent" if max(s, o) < 0.10 else ("grey" if max(s, o) <= 0.30 else "out")
        print(f"{k:<26}{len(raw[k]) / yrs:>10.0f}" + "".join(f"{S[(k, 900, w)]:>10,.0f}" for w in WINS)
              + f"  {s:>5.1%} {o:>5.1%}  {band}")
    pick, seen = [], set()
    for k in rank:
        fam, mk = k.split()[:2]
        if S[(k, 900, "SEARCH")] > 0 and max(ov[k]) < 0.10 and (fam, mk) not in seen:
            pick.append(k)
            seen.add((fam, mk))
        if len(pick) == 5:
            break
    print(f"\nSelected (SEARCH > 0, independent, top 5, one per family+market): {', '.join(pick) or 'none'}")
    grey = [k for k in rank if S[(k, 900, "SEARCH")] > 0 and 0.10 <= max(ov[k]) <= 0.30][:5]
    print(f"Grey zone (10-30%, SEARCH > 0, information only): {', '.join(grey) or 'none'}")
    if not pick:
        print("\nKILL: no independent stream is positive in SEARCH\n#888 VERDICT: FAIL")
        return 0
    own5 = T.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}, "through")
    filt, skipped = no_cross_hedge({**{f"L:{k}": v for k, v in own5.items()}, **{k: raw[k] for k in pick}})
    _ST.update({k: filt[k] for k in pick})
    print(f"anti-hedge vs Lucid #829 streams and each other: skipped {[(k, skipped[k]) for k in pick]}\n")
    res = {}
    for risk in (900, 1300):
        res[risk] = {w: setstats(pick, risk, w) for w in WINS}
        print(f"  Topstep set ({len(pick)} accounts), ${risk:,}: " + " | ".join(
            f"{w} ${res[risk][w][0]:>7,.0f} (cash ${res[risk][w][1]:>6,.0f})" for w in WINS))
    print("\nOverlap with the friend's original, 2016-26 (chance = his trades moved to his next trading day):")
    worst = 0.0
    for k in pick:
        s, o = overlap(_ST[k], fr)
        s0, o0 = overlap(_ST[k], frs)
        worst = max(worst, s, o)
        print(f"  {k:<26} same {s:.1%} (chance {s0:.1%}), opposite {o:.1%} (chance {o0:.1%})")
    lo = pd.Timestamp("2021-01-01", tz="UTC")
    print("\nLongest gap between trades 2021-26 (Topstep closes an XFA after 30 days without trading):")
    for k in pick:
        d = pd.to_datetime(pd.Series(sorted(set(_ST[k][_ST[k]["entry_ts"] >= lo]["trading_date"]))))
        print(f"  {k:<26} {int(d.diff().dt.days.max()) if len(d) > 1 else 'n/a'} days, {len(d)} trading days")
    b = res[900]
    ok = b["JUDGED"][0] >= 5000 and b["HOLDOUT"][0] >= 3000 and max(v[1] for v in b.values()) <= 10000 and worst < 0.10
    print(f"\nPASS bar ($900, list): JUDGED >= $5,000, HOLDOUT >= $3,000, cash <= $10,000, overlap < 10% -> "
          f"{'PASS (candidate; replay gate next)' if ok else 'FAIL'}")
    print(f"#888 VERDICT: {'PASS' if ok else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
