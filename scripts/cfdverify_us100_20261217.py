"""CFDVERIFY V4 / V3b (docs/PREREG_CFDVERIFY_20261217.md + Addendum A): the frozen CFD book on Dukascopy US100 CFD prices.

Runs in GitHub Actions (.github/workflows/cfdverify_us100.yml) after the fetch; needs
data/cache/duka1m/USATECHIDXUSD_1m.parquet (ts, open, high, low, close = BID, spread = ASK-BID close).

    VMODE=v4  : 2016-26 windows, cost 1.5 pts and cost max(1.5, median 09:30-10:00 spread + 0.5); agreement with NQ
    VMODE=v3b : 2012-01-01 .. 2016-01-01 on US100 (Addendum A), KILL if a book < 0
    VMODE=scale / scale_oos : CFDSCALE (docs/PREREG_CFDSCALE_20261217.md), if that prereg exists
"""
from __future__ import annotations

import os

import numpy as np
import pandas as pd

import scripts.cfdverify_replay_20261217 as R
from ict import data as D

PATH = os.environ.get("US100_PATH", "data/cache/duka1m/USATECHIDXUSD_1m.parquet")


def us100():
    b = pd.read_parquet(PATH)
    b = b.sort_values("ts").drop_duplicates("ts").reset_index(drop=True)
    yr = b.ts.dt.year
    med = b[yr == 2025].close.median() if (yr == 2025).any() else b.close.median()
    scale = 1.0
    while med * scale > 60_000:
        scale /= 10
    while med * scale < 6_000:
        scale *= 10
    for c in ("open", "high", "low", "close", "spread"):
        b[c] = b[c] * scale
    b = D.add_time_columns(b)
    print(f"US100 rows {len(b):,}, {b.ts.min()} .. {b.ts.max()}, price scale x{scale:g}")
    rth = b[(b.minutes_from_midnight >= 570) & (b.minutes_from_midnight <= 955)]
    g = rth.groupby(pd.to_datetime(rth.trading_date).dt.year)
    print("sanity (median close / days with 09:30-15:55 bars / median spread 09:30-10:00 in points):")
    op = b[(b.minutes_from_midnight >= 570) & (b.minutes_from_midnight < 600)]
    sp = op.groupby(pd.to_datetime(op.trading_date).dt.year).spread.median()
    for y, x in g:
        print(f"  {y}: {x.close.median():>9,.1f}  days {x.trading_date.nunique():>4d}  spread {sp.get(y, np.nan):5.2f}")
    return b[["ts", "open", "high", "low", "close", "spread", "trading_date", "minutes_from_midnight"]], sp


def run_book(b, wins, cost):
    R.COST_PTS = cost
    R.WINS_NOW = dict(wins)
    trs, cache = R.all_trades(b)
    res = {n: {w: R.run_program(trs[n], R.PROGRAMS[n][0], lo, hi) for w, (lo, hi) in wins.items()} for n in R.PROGRAMS}
    R.COST_PTS = 1.5
    return res, cache


def show(res, wins, title):
    print(f"\n{title}")
    for n in R.PROGRAMS:
        print(f"  {n:28s} " + " / ".join(f"{res[n][w][0]:>9,.0f}" for w in wins) + "  cash 24-26 "
              + (f"{res[n]['24-26'][1]:,.0f}" if "24-26" in wins else "-"))
    out = {}
    for bk in R.BOOKS:
        vals = [R.book_line(res, bk, w) for w in wins]
        out[bk] = vals
        print(f"  {bk:28s} " + " / ".join(f"{v[0]:>9,.0f}" for v in vals) + f"  cash {vals[-1][1]:,.0f}")
    return out


def outcome(t, S, k):
    if abs(t["pts"] + S) < 1e-9:
        return "stop"
    if abs(t["pts"] - k * S) < 1e-9:
        return "target"
    return "flat"


def v4():
    b, sp = us100()
    wins = R.WIN
    res, cache = run_book(b, wins, 1.5)
    base = show(res, wins, "US100 CFD prices, cost 1.5 pts ($/yr 2016-20 / 2021-23 / 2024-26, per account, list fee):")
    c2 = max(1.5, float(sp[sp.index >= 2016].median()) + 0.5)
    res2, _ = run_book(b, wins, c2)
    show(res2, wins, f"US100 CFD prices, cost {c2:.2f} pts (median measured spread 2016-26 + 0.5):")
    nq = R.nq_bars()
    nres, ncache = run_book(nq, wins, 1.5)
    nb = {bk: [R.book_line(nres, bk, w)[0] for w in wins] for bk in R.BOOKS}
    print("\nNQ futures (same code) for comparison: " + "; ".join(f"{bk} " + " / ".join(f"{x:,.0f}" for x in v) for bk, v in nb.items()))
    for rule in ("OD0950", "OD0945", "OD0935"):
        S, k = {"OD0950": (20, 6), "OD0945": (30, 6), "OD0935": (20, 4)}[rule]
        cu, cn = cache[rule], ncache[rule]
        tu = {s["day"]: t for s, t in zip(cu[0], R.trades_for(cu[0], cu[1], S, k))}
        tn = {s["day"]: t for s, t in zip(cn[0], R.trades_for(cn[0], cn[1], S, k))}
        du = {s["day"]: s["drive"] for s in cu[0]}
        dn = {s["day"]: s["drive"] for s in cn[0]}
        both = [d for d in du if d in dn and pd.Timestamp(d) >= pd.Timestamp("2016-01-01")]
        same_dir = np.mean([du[d] == dn[d] for d in both])
        same_out = np.mean([outcome(tu[d], S, k) == outcome(tn[d], S, k) for d in both])
        print(f"  {rule} S{S} k{k}: days in both {len(both)}, same direction {same_dir:.1%}, same exit type {same_out:.1%}")
    for bk in R.BOOKS:
        y24, y16 = base[bk][2][0], base[bk][0][0]
        kill = y24 < .5 * nb[bk][2] or y16 < 0
        print(f"\n{bk}: US100 2024-26 {y24:,.0f} vs NQ {nb[bk][2]:,.0f} ({y24 / nb[bk][2]:.0%}); 2016-20 {y16:,.0f} -> "
              f"{'KILL' if kill else 'survives V4'}")


def v3b():
    b, _ = us100()
    wins = {"12-15": ("2012-01-01", "2016-01-01")}
    res, cache = run_book(b, wins, 1.5)
    out = show(res, wins, "US100 CFD prices 2012-01-01 .. 2015-12-31 (Addendum A V3b), cost 1.5 pts:")
    for bk, v in out.items():
        print(f"  {bk}: {v[0][0]:,.0f} $/yr -> {'KILL (< 0)' if v[0][0] < 0 else 'survives (>= 0)'}")


def steady():
    """Addendum C: the CFDBEST steady per-account book on US100 vs NQ (same code)."""
    import scripts.cfdbest_20261217 as B
    import scripts.cfdscale_20261217 as SC
    B.setup_rules()
    choice = {}
    for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
        n, fam, T, f, k = line.strip().split("|")
        choice[n] = ((fam, int(T)), float(f), int(k))
    b, sp = us100()
    lo_d, hi_d = b.ts.min(), b.ts.max()
    wins = {"12-15": ("2012-01-01", "2016-01-01"), **R.WIN}
    full = {w: lo_d <= pd.Timestamp(lo, tz="UTC") + pd.Timedelta(days=7) and hi_d >= pd.Timestamp(hi, tz="UTC") - pd.Timedelta(days=7)
            for w, (lo, hi) in wins.items()}
    have = {w: (lo, hi) for w, (lo, hi) in wins.items() if hi_d > pd.Timestamp(lo, tz="UTC") and lo_d < pd.Timestamp(hi, tz="UTC")}
    yrs = sp[sp.index >= max(2016, lo_d.year)]
    px = b[b.ts >= b.ts.max() - pd.Timedelta(days=730)].close.median()
    c2 = max(1.0, (float(yrs.median()) + 0.5) / (SC.COST_FRAC * px))
    c_us = B.mcache(b)
    out = {}
    for mult, lab in ((1.0, "CFDBEST cost (0.0075% of price)"), (c2, f"measured spread + 0.5 pts (x{c2:.2f} of the CFDBEST cost)")):
        r, _ = B.book(B.mixed(c_us, choice, mult), have)
        out[lab] = r
        print(f"US100 steady $15K book, {lab}: " + " / ".join(
            f"{w} {r[w][0]:,.0f}{'' if full[w] else ' (partial)'}" for w in have))
    nw = {w: v for w, v in R.WIN.items()}
    try:
        nq = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
        rn, _ = B.book(B.mixed(nq, choice, 1.0), nw)
        print("NQ steady $15K book (same code): " + " / ".join(f"{w} {rn[w][0]:,.0f}" for w in nw))
    except (FileNotFoundError, OSError, KeyError) as e:     # GitHub runner: no licensed NQ data; use the recorded same-code figures
        nq = None
        rn = {"16-20": (121141.0,), "21-23": (177863.0,), "24-26": (161503.0,)}
        print(f"NQ data not on this machine ({type(e).__name__}); NQ steady book from docs/jx_runs/cfdbest_steady_20261217.txt: "
              "16-20 121,141 / 21-23 177,863 / 24-26 161,503")
    # context: book on the confirmed rules (FundingPips 1:5, TFW out, FP x3 + Funded Squad x2 + Goat; NQ 99,174 / 179,318 / 129,105)
    p = R.PROGRAMS["FundingPips 1-Step Flex"]
    R.PROGRAMS["FundingPips 1-Step Flex"] = (p[0], 5, p[2], p[3])
    R.BOOKS["confirmed"] = {"FundingPips 1-Step Flex": 3, "Funded Squad 1-Step Lite": 2, "Goat Premium 2-Step": 1}
    rc, _ = B.book(B.mixed(c_us, choice, c2), have, "confirmed")
    R.PROGRAMS["FundingPips 1-Step Flex"] = p
    print("context, confirmed-rules book (FP 1:5, FP x3 + FS x2 + Goat) at measured-spread cost: " + " / ".join(
        f"{w} {rc[w][0]:,.0f}{'' if full[w] else ' (partial)'}" for w in have) + "   (NQ: 16-20 99,174 / 21-23 179,318 / 24-26 129,105)")
    du = {s["day"]: s["drive"] for st in c_us["st"].values() for s in st}
    for fam in (sorted({v[0] for v in choice.values()}) if nq is not None else []):
        a, n = {s["day"]: s["drive"] for s in c_us["st"].get(fam, [])}, {s["day"]: s["drive"] for s in nq["st"].get(fam, [])}
        both = [d for d in a if d in n]
        if both:
            print(f"  {fam[0]}{fam[1]}: days in both {len(both)}, same direction {np.mean([a[d] == n[d] for d in both]):.1%}, "
                  f"days only on US100 {len(set(a) - set(n))}, only on NQ (in US100 span) "
                  f"{len([d for d in n if d not in a and lo_d.tz_convert(None) <= pd.Timestamp(d) <= hi_d.tz_convert(None)])}")
    r = list(out.values())[1]
    why = []
    if "24-26" in have and full["24-26"] and r["24-26"][0] < .5 * rn["24-26"][0]:
        why.append(f"2024-26 {r['24-26'][0]:,.0f} < 50% of NQ {rn['24-26'][0]:,.0f}")
    for w in ("16-20", "12-15"):
        if w in have and full[w] and r[w][0] < 0:
            why.append(f"{w} {r[w][0]:,.0f} < 0")
    judged = [w for w in ("24-26", "16-20", "12-15") if w in have and full[w]]
    print(f"\nAddendum C at measured-spread cost, judged windows {judged}: " + ("KILL: " + "; ".join(why) if why else
          ("survives (no pass from this check alone; demo still required)" if judged else "nothing judged: no full window")))


if __name__ == "__main__":
    mode = os.environ.get("VMODE", "v4")
    if mode in ("v4", "v3b", "steady"):
        {"v4": v4, "v3b": v3b, "steady": steady}[mode]()
    else:
        import scripts.cfdscale_20261217 as SC
        SC.us100_mode(mode, us100)
