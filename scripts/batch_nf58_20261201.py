"""Batch NF58 #804: US odd-lot tender offers (docs/PREREG_BATCH_NF58_20261201.md).

    uv run python -m scripts.batch_nf58_20261201 | tee docs/jx_runs/batch_nf58_20261201.txt

Executable rule: buy 99 shares at the close of the first trading day after the SC TO-I filing, skip if that close is at or
above the maximum offer price, tender, receive the final purchase price (odd lots are not prorated).
"""
from __future__ import annotations

import gzip
import json
import re

import numpy as np
import pandas as pd

import scripts.batch_wk_20261128 as WK

SHARES, COMM = 99, 2.0
FEES = (0.0, 50.0)
NUM = r"(?:U\.?S\.?\s?)?\$\s?([\d,]+(?:\.\d+)?)"   # "$", "US$", "U.S.$" (parser fix after Stage 1 parse rate 57%)

RANGE_PATS = [
    rf"not (?:greater|more) than {NUM}\s*(?:per share)?\s*(?:nor|or|and not) less than {NUM}",
    rf"not less than {NUM}\s*(?:per share)?\s*(?:nor|and|or) (?:not )?(?:greater|more) than {NUM}",
    rf"price range of {NUM}\s*(?:to|and) {NUM}",
    rf"between {NUM} and {NUM} per share",
]
SHARE = r"per (?:american depositary )?(?:share|ADS)"
FIXED_PATS = [rf"(?:at a|purchase) price of {NUM} {SHARE}", rf"for {NUM} {SHARE}, net to the seller"]
FINAL_PATS = [
    rf"accepted for purchase.{{0,250}}?(?:at a (?:final )?(?:purchase )?price of|at) {NUM} per share",
    rf"final (?:purchase )?price (?:of|was|is) {NUM} per share",
    rf"purchase(?:d)? .{{0,120}}? shares .{{0,80}}?at (?:a price of )?{NUM} per share",
]
#: lower priority, accepted only inside the offer's range (amendments also restate the range)
FINAL_LOOSE = [rf"at a (?:final )?(?:purchase )?price of {NUM} {SHARE}", rf"purchase price of {NUM} {SHARE}"]


def money(s: str) -> float:
    return float(s.replace(",", ""))


def offer_terms(snips: list[str]) -> tuple[float | None, float | None, str]:
    """(min, max, kind) of the offer price from the offer document's snippets."""
    txt = " ".join(snips)
    for p in RANGE_PATS:
        m = re.search(p, txt, flags=re.I)
        if m:
            a, b = money(m.group(1)), money(m.group(2))
            return min(a, b), max(a, b), "dutch"
    vals = [money(m.group(1)) for p in FIXED_PATS for m in re.finditer(p, txt, flags=re.I)]
    if vals:
        v = max(set(vals), key=vals.count)
        return v, v, "fixed"
    return None, None, "unparsed"


def final_price(snips: list[str], lo: float | None = None, hi: float | None = None) -> float | None:
    txt = " ".join(snips)
    for p in FINAL_PATS:
        m = re.search(p, txt, flags=re.I)
        if m:
            return money(m.group(1))
    if lo is not None and hi is not None and re.search(r"final results|accepted for purchase|expired", txt, flags=re.I):
        for p in FINAL_LOOSE:
            for m in re.finditer(p, txt, flags=re.I):
                v = money(m.group(1))
                if lo * 0.98 <= v <= hi * 1.25:
                    return v
    return None


def load():
    f = pd.read_parquet(WK.PUB / "nf58_tender_filings.parquet")
    sn = json.loads(gzip.decompress((WK.PUB / "nf58_tender_snips.json.gz").read_bytes()))
    px = pd.read_parquet(WK.PUB / "nf58_tender_px.parquet")
    px["day"] = pd.to_datetime(px["t"], unit="s", utc=True).dt.tz_convert("America/New_York").dt.normalize().dt.tz_localize(None)
    return f, sn, px


def deals(f, sn, px):
    f = f.copy()
    f["fd"] = pd.to_datetime(f["file_date"])
    ini = f[f["form"] == "SC TO-I"]
    amd = f[f["form"] == "SC TO-I/A"]
    out = []
    for (cik, adsh), g in ini.groupby(["cik", "adsh"]):
        fd, name, tick = g["fd"].iloc[0], g["name"].iloc[0], g["ticker"].iloc[0]
        lo = hi = None
        kind = "unparsed"
        for r in g.itertuples():
            s = sn.get(f"{r.form}|{r.adsh}|{r.file}", {}).get("s", [])
            lo, hi, kind = offer_terms(s)
            if kind != "unparsed":
                break
        a = amd[(amd["cik"] == cik) & (amd["fd"] > fd) & (amd["fd"] <= fd + pd.Timedelta(days=150))].sort_values("fd")
        fin, fin_day = None, None
        for r in a.itertuples():
            v = final_price(sn.get(f"{r.form}|{r.adsh}|{r.file}", {}).get("s", []), lo, hi)
            if v is not None:
                fin, fin_day = v, r.fd
        p = px[(px["ticker"] == tick) & (px["file_date"] == g["file_date"].iloc[0])].sort_values("day") if isinstance(tick, str) else px.iloc[0:0]
        after = p[p["day"] > fd]
        p1 = float(after["c"].iloc[0]) if len(after) else None
        d1 = after["day"].iloc[0] if len(after) else None
        out.append({"cik": cik, "adsh": adsh, "name": name, "ticker": tick, "file_date": fd, "kind": kind, "lo": lo, "hi": hi,
                    "final": fin, "final_day": fin_day, "p1": p1, "d1": d1})
    return pd.DataFrame(out)


def peak_capital(starts, ends, amounts):
    """Largest total of positions open at the same time (by day)."""
    ev = sorted([(a, c) for a, c in zip(starts, amounts)] + [(b, -c) for b, c in zip(ends, amounts)], key=lambda x: (x[0], x[1]))
    cur = peak = 0.0
    for _, c in ev:
        cur += c
        peak = max(peak, cur)
    return peak


def main():
    f, sn, px = load()
    d = deals(f, sn, px)
    n0 = len(d)
    print(f"NF58 #804: {n0} initial SC TO-I filings with an odd-lot clause 2015..2026")
    print(f"   parsed offer terms {int((d['kind'] != 'unparsed').sum())} ({(d['kind'] != 'unparsed').mean():.0%}); "
          f"final price found {int(d['final'].notna().sum())}; ticker+price {int(d['p1'].notna().sum())}")
    ok = d[(d["kind"] != "unparsed") & d["final"].notna() & d["p1"].notna()].copy()
    sane = ok[(ok["final"] / ok["p1"]).between(0.5, 2.0)]
    print(f"   complete {len(ok)}; final/day-1 price ratio outside 0.5..2 dropped as parse errors: {len(ok) - len(sane)}")
    ok = sane[sane["p1"] < sane["hi"]].copy()   # skip: no premium left at entry (known at day-1 close)
    print(f"   skipped at entry (day-1 close >= max offer price): {len(sane) - len(ok)}; deals traded {len(ok)}")
    if ok.empty:
        print("VERDICT inconclusive (no complete deals)")
        return
    ok["year"] = ok["file_date"].dt.year
    ok["gross"] = SHARES * (ok["final"] - ok["p1"]) - COMM
    ok["capital"] = SHARES * ok["p1"]
    parse_rate = (d["kind"] != "unparsed").mean()
    print("\nRandom 20 deals for hand checking (seed 1):")
    for r in ok.sample(min(20, len(ok)), random_state=1).sort_values("file_date").itertuples():
        print(f"   {r.file_date.date()} {r.ticker:6s} {r.name[:40]:40s} {r.kind:5s} offer ${r.lo}-{r.hi}  day-1 ${r.p1:.2f}  "
              f"final ${r.final}  P&L ${r.gross:+,.0f}  {r.adsh}")
    for lab, lo, hi in (("Stage 1 (2024-01..2026-10)", "2024-01-01", "2026-10-31"), ("Stage 2 (2015-2026)", "2015-01-01", "2026-10-31")):
        g = ok[(ok["file_date"] >= lo) & (ok["file_date"] <= hi)]
        yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
        print(f"\n{lab}: deals {len(g)} ({len(g) / yrs:.1f}/yr), median capital ${g['capital'].median():,.0f}")
        for fee in FEES:
            pl = g["gross"] - fee
            t = pl.mean() / (pl.std(ddof=1) / np.sqrt(len(pl))) if len(pl) > 1 else np.nan
            top = pl.max() / pl.sum() if pl.sum() > 0 else np.nan
            print(f"   fee ${fee:.0f}: mean ${pl.mean():+,.1f} (t {t:.2f}), median ${pl.median():+,.1f}, win {(pl > 0).mean():.0%}, "
                  f"${pl.sum() / yrs:,.0f}/yr, top deal {top:.0%} of profit")
        by = g.assign(pl=g["gross"] - 50).groupby("year")["pl"].agg(["sum", "size"])
        print("   by year at $50 fee: " + ", ".join(f"{y} ${r['sum']:+,.0f} ({int(r['size'])})" for y, r in by.iterrows()))
    s1 = ok[ok["file_date"] >= "2024-01-01"]
    if parse_rate < 0.6:
        print(f"\nVERDICT inconclusive: parse rate {parse_rate:.0%} < 60% (fix the parser, a mechanical step)")
        return
    if (s1["gross"] - 50).median() <= 0:
        print("\nVERDICT KILL (Stage 1: median deal at the $50 fee <= $0)")
        return
    ok["end"] = ok["final_day"] + pd.Timedelta(days=5)
    pk = peak_capital(ok["d1"], ok["end"], ok["capital"])
    days = (ok["end"] - ok["d1"]).dt.days.clip(lower=1)
    span = (pd.Timestamp("2026-10-31") - pd.Timestamp("2015-01-01")).days
    avg_cap = float((ok["capital"] * days).sum() / span)
    pl50, pl0 = ok["gross"] - 50, ok["gross"]
    print(f"   capital: peak ${pk:,.0f}; time-weighted average ${avg_cap:,.0f}; median hold {days.median():.0f} days")
    yrs = (pd.Timestamp("2026-10-31") - pd.Timestamp("2015-01-01")).days / 365.25
    t = pl50.mean() / (pl50.std(ddof=1) / np.sqrt(len(pl50)))
    bad = [int(y) for y, r in ok.assign(pl=pl50).groupby("year")["pl"].agg(["sum", "size"]).iterrows() if r["size"] >= 5 and r["sum"] < 0]
    top = pl50.max() / pl50.sum() if pl50.sum() > 0 else 1.0
    roi = pl50.sum() / yrs / pk if pk > 0 else 0.0
    print(f"   ROI at the $50 fee: {roi:.0%}/yr on peak capital; {pl50.sum() / yrs / max(avg_cap, 1):.0%}/yr on average capital")
    passed = (pl50.mean() > 0 and t >= 2 and pl50.sum() / yrs >= 1500 and pl0.sum() / yrs >= 3000 and not bad and top < 0.30
              and roi >= 0.50)
    print(f"\nVERDICT {'PASS (forward paper log of 5 deals + broker check next)' if passed else 'FAIL'}: mean ${pl50.mean():+,.1f} (t {t:.2f}), "
          f"${pl50.sum() / yrs:,.0f}/yr at $50 fee, ${pl0.sum() / yrs:,.0f}/yr at $0, bad years {bad or 'none'}, top {top:.0%}")


NAV_RE = r"net asset value|\bNAV\b"


def nav_final(snips, p1):
    """#813: dollar purchase price from results text, accepted only within 0.8..1.25 x the day-1 close (no range known)."""
    txt = " ".join(snips)
    for p in FINAL_PATS:
        for m in re.finditer(p, txt, flags=re.I):
            v = money(m.group(1))
            if 0.8 * p1 <= v <= 1.25 * p1:
                return v
    if re.search(r"final results|accepted for purchase|expired|purchased", txt, flags=re.I):
        for p in FINAL_LOOSE:
            for m in re.finditer(p, txt, flags=re.I):
                v = money(m.group(1))
                if 0.8 * p1 <= v <= 1.25 * p1:
                    return v
    return None


def main_nav():
    """#813 closed-end fund tender offers at % of NAV (docs/PREREG_BATCH_NF58_20261201.md addendum #813)."""
    f, sn, px = load()
    d = deals(f, sn, px)
    f = f.copy()
    f["fd"] = pd.to_datetime(f["file_date"])
    ini, amd = f[f["form"] == "SC TO-I"], f[f["form"] == "SC TO-I/A"]
    rows = []
    for r in d[d["kind"] == "unparsed"].itertuples():
        g = ini[(ini["cik"] == r.cik) & (ini["adsh"] == r.adsh)]
        txt = " ".join(" ".join(sn.get(f"{x.form}|{x.adsh}|{x.file}", {}).get("s", [])) for x in g.itertuples())
        if not re.search(NAV_RE, txt, flags=re.I) or r.p1 is None or pd.isna(r.p1):
            continue
        a = amd[(amd["cik"] == r.cik) & (amd["fd"] > r.file_date) & (amd["fd"] <= r.file_date + pd.Timedelta(days=150))].sort_values("fd")
        fin, fd2 = None, None
        for x in a.itertuples():
            v = nav_final(sn.get(f"{x.form}|{x.adsh}|{x.file}", {}).get("s", []), r.p1)
            if v is not None:
                fin, fd2 = v, x.fd
        rows.append({**r._asdict(), "final": fin, "final_day": fd2})
    n = pd.DataFrame(rows)
    print(f"NF58 #813: {int((d['kind'] == 'unparsed').sum())} unparsed #804 filings; NAV-priced with a day-1 price {len(n)}; "
          f"final dollar price found {int(n['final'].notna().sum()) if len(n) else 0}")
    ok = n[n["final"].notna()].copy() if len(n) else n
    if len(ok) < 10:
        print(f"VERDICT #813 inconclusive (data): {len(ok)} complete deal(s); most NAV-priced filers are non-traded funds with no "
              "market price (Yahoo 400), and few results notices state a dollar price")
        return
    ok["year"] = ok["file_date"].dt.year
    ok["gross"] = SHARES * (ok["final"] - ok["p1"]) - COMM
    ok["capital"] = SHARES * ok["p1"]
    ok["end"] = ok["final_day"] + pd.Timedelta(days=5)
    print("All deals (for hand checking):")
    for r in ok.sort_values("file_date").itertuples():
        print(f"   {r.file_date.date()} {str(r.ticker):6s} {r.name[:38]:38s} day-1 ${r.p1:.2f} final ${r.final} P&L ${r.gross:+,.0f}")
    span = (pd.Timestamp("2026-10-31") - pd.Timestamp("2015-01-01")).days
    yrs = span / 365.25
    s1 = ok[ok["file_date"] >= "2024-01-01"]
    for fee in FEES:
        pl = ok["gross"] - fee
        t = pl.mean() / (pl.std(ddof=1) / np.sqrt(len(pl))) if len(pl) > 1 else np.nan
        print(f"   fee ${fee:.0f}: deals {len(pl)}, mean ${pl.mean():+,.1f} (t {t:.2f}), median ${pl.median():+,.1f}, win {(pl > 0).mean():.0%}, "
              f"${pl.sum() / yrs:,.0f}/yr")
    pk = peak_capital(ok["d1"], ok["end"], ok["capital"])
    days = (ok["end"] - ok["d1"]).dt.days.clip(lower=1)
    avg = float((ok["capital"] * days).sum() / span)
    pl50, pl0 = ok["gross"] - 50, ok["gross"]
    roi = pl50.sum() / yrs / pk if pk else 0
    by = ok.assign(pl=pl50).groupby("year")["pl"].agg(["sum", "size"])
    print("   by year at $50 fee: " + ", ".join(f"{y} ${q['sum']:+,.0f} ({int(q['size'])})" for y, q in by.iterrows()))
    print(f"   capital: peak ${pk:,.0f}, average ${avg:,.0f}, median hold {days.median():.0f} days; ROI {roi:.0%}/yr on peak, "
          f"{pl50.sum() / yrs / max(avg, 1):.0%}/yr on average")
    if s1.empty or (s1["gross"] - 50).median() <= 0:
        print(f"VERDICT #813 KILL (Stage 1: {len(s1)} deals 2024-26, median at the $50 fee "
              f"${(s1['gross'] - 50).median() if len(s1) else float('nan'):+,.1f})")
        return
    t = pl50.mean() / (pl50.std(ddof=1) / np.sqrt(len(pl50)))
    bad = [int(y) for y, q in by.iterrows() if q["size"] >= 5 and q["sum"] < 0]
    top = pl50.max() / pl50.sum() if pl50.sum() > 0 else 1.0
    ok_ = (pl50.mean() > 0 and t >= 2 and pl50.sum() / yrs >= 1500 and pl0.sum() / yrs >= 3000 and not bad and top < 0.30
           and roi >= 0.50)
    print(f"VERDICT #813 {'PASS (forward paper log + broker check next)' if ok_ else 'FAIL'}")


if __name__ == "__main__":
    import sys
    main_nav() if "--nav" in sys.argv else main()
