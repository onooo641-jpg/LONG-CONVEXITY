"""Batch NF58 #805 (reverse-split round-up) and #810 (going-private cash-outs): docs/PREREG_BATCH_NF58_20261201.md addenda.

    uv run python -m scripts.batch_nf58b_20261201 | tee docs/jx_runs/batch_nf58b_20261201.txt
"""
from __future__ import annotations

import gzip
import json
import re

import numpy as np
import pandas as pd

import scripts.batch_wk_20261128 as WK

NY = "America/New_York"
COMM = 2.0
NUM = r"\$\s?([\d,]+(?:\.\d+)?)"


def _px(name):
    px = pd.read_parquet(WK.PUB / name)
    px["day"] = pd.to_datetime(px["t"], unit="s", utc=True).dt.tz_convert(NY).dt.normalize().dt.tz_localize(None)
    return px


def peak_capital(starts, ends, amounts):
    ev = sorted([(a, c) for a, c in zip(starts, amounts)] + [(b, -c) for b, c in zip(ends, amounts)], key=lambda x: (x[0], x[1]))
    cur = peak = 0.0
    for _, c in ev:
        cur += c
        peak = max(peak, cur)
    return peak


def roi_line(g, start, end, cap, col, yrs):
    pk = peak_capital(g[start], g[end], g[cap])
    days = (g[end] - g[start]).dt.days.clip(lower=1)
    avg = float((g[cap] * days).sum() / (yrs * 365.25))
    roi = g[col].sum() / yrs / pk if pk > 0 else 0.0
    print(f"   capital: peak ${pk:,.2f}, average ${avg:,.2f}, median hold {days.median():.0f} days; ROI {roi:.0%}/yr on peak, "
          f"{g[col].sum() / yrs / max(avg, 1e-9):.0%}/yr on average")
    return roi


_TI = None


def tiingo_series(cik, ref_price):
    """Tiingo daily closes for a company (data addendum): among its candidate tickers, the one whose first close after the
    filing satisfies 0.5 <= ref_price / close <= 2 (ticker-reuse check). None if Tiingo data is absent or nothing matches."""
    global _TI
    if _TI is None:
        fp = WK.PUB / "nf58_tiingo_px.parquet"
        _TI = pd.read_parquet(fp) if fp.exists() else pd.DataFrame()
        if not _TI.empty:
            _TI["day"] = pd.to_datetime(_TI["day"])
            _TI["fd"] = pd.to_datetime(_TI["file_date"])
    if _TI.empty or ref_price is None:
        return None
    x = _TI[_TI["cik"] == int(cik)]
    for tk, g in x.groupby("ticker"):
        g = g.sort_values("day")
        after = g[g["day"] > g["fd"].iloc[0]]
        if len(after) and after["c"].iloc[0] and 0.5 <= ref_price / float(after["c"].iloc[0]) <= 2.0:
            return g[["day", "c", "v"]].assign(cik=int(cik)).reset_index(drop=True)
    return None


def tstat(x):
    return x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 1 else np.nan


def report(lab, g, col, lo, hi, bad_n):
    g = g[(g["file_date"] >= lo) & (g["file_date"] <= hi)]
    yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
    if g.empty:
        print(f"   {lab}: no events")
        return g, yrs
    x = g[col]
    top = x.max() / x.sum() if x.sum() > 0 else np.nan
    by = g.groupby(g["file_date"].dt.year)[col].agg(["sum", "size"])
    bad = [int(y) for y, r in by.iterrows() if r["size"] >= bad_n and r["sum"] < 0]
    print(f"   {lab}: events {len(g)} ({len(g) / yrs:.1f}/yr), mean ${x.mean():+,.2f} (t {tstat(x):.2f}), median ${x.median():+,.2f}, "
          f"win {(x > 0).mean():.0%}, ${x.sum() / yrs:,.0f}/yr, top {top:.0%}; bad years {bad or 'none'}")
    print("      by year: " + ", ".join(f"{y} ${r['sum']:+,.0f} ({int(r['size'])})" for y, r in by.iterrows()))
    return g, yrs


# ---- #805 reverse-split round-up ------------------------------------------------------------------------------------
def later_factor(spl, ticker, day):
    """Product of den/num over every split of `ticker` after `day`: adjusted(t) = unadjusted(t) x this factor."""
    x = spl[(spl["ticker"] == ticker) & (spl["day"] > day)]
    return float(np.prod(x["den"] / x["num"])) if len(x) else 1.0


def rsplit():
    f = pd.read_parquet(WK.PUB / "nf58_rsplit_filings.parquet")
    px = _px("nf58_rsplit_px.parquet")
    sp = pd.read_parquet(WK.PUB / "nf58_rsplit_splits.parquet")
    sp["day"] = pd.to_datetime(sp["t"], unit="s", utc=True).dt.tz_convert(NY).dt.normalize().dt.tz_localize(None)
    alls = WK.PUB / "nf58_rsplit_splits_all.parquet"
    spa = pd.read_parquet(alls) if alls.exists() else None
    if spa is not None:
        spa["day"] = pd.to_datetime(spa["t"], unit="s", utc=True).dt.tz_convert(NY).dt.normalize().dt.tz_localize(None)
    f["fd"] = pd.to_datetime(f["file_date"])
    first = f[f["ticker"].notna()].sort_values(["ticker", "fd"]).copy()
    first["gap"] = first.groupby("ticker")["fd"].diff().dt.days.fillna(999)
    first = first[first["gap"] > 120].reset_index(drop=True)   # first filing of each split episode (120-day gap)
    out, why = [], {}
    for r in first.itertuples():
        s = sp[(sp["ticker"] == r.ticker) & (sp["day"] > r.fd) & (sp["day"] <= r.fd + pd.Timedelta(days=150))]
        s = s[s["den"] > s["num"]]   # reverse split: denominator > numerator (1 new for den old)
        if s.empty:
            why["no reverse split within 150 days"] = why.get("no reverse split within 150 days", 0) + 1
            continue
        sd, ratio = s["day"].iloc[0], float(s["den"].iloc[0] / s["num"].iloc[0])
        p = px[(px["ticker"] == r.ticker) & (px["file_date"] == r.file_date)].sort_values("day")
        pre = p[(p["day"] > r.fd) & (p["day"] < sd)]
        post = p[p["day"] >= sd]
        if len(pre) < 2 or post.empty:   # need day-1 at least 2 trading days before the split
            why["no entry 2 days before / no post price"] = why.get("no entry 2 days before / no post price", 0) + 1
            continue
        d1, dp = pre["day"].iloc[0], post["day"].iloc[0]
        if spa is not None:   # undo every later split (data fix): unadjusted = adjusted / product of later den/num
            buy = float(pre["c"].iloc[0]) / later_factor(spa, r.ticker, d1)
            sell = float(post["c"].iloc[0]) / later_factor(spa, r.ticker, dp)
        else:
            buy, sell = float(pre["c"].iloc[0]) / ratio, float(post["c"].iloc[0])
        if not (0 < buy and sell / buy < 5 * ratio):   # guard: received value cannot exceed ~ratio x the buy price
            why["unadjusting inconsistent"] = why.get("unadjusting inconsistent", 0) + 1
            continue
        out.append({"file_date": r.fd, "ticker": r.ticker, "ratio": ratio, "buy": buy, "sell": sell, "d1": d1, "sd": sd,
                    "up": sell - buy - COMM, "cash": sell / ratio - buy - COMM})
    d = pd.DataFrame(out)
    print(f"#805 reverse-split round-up: {f['adsh'].nunique()} filings, {first['ticker'].nunique()} tickers with a first filing; "
          f"scored {len(d)}; dropped {why}; full split history {'used' if spa is not None else 'MISSING (figures unreliable)'}")
    if d.empty:
        print("VERDICT #805 inconclusive (no events)")
        return
    print(f"   median ratio 1-for-{d['ratio'].median():.0f}; median buy price ${d['buy'].median():.2f}; median value received ${d['sell'].median():.2f}")
    report("Stage 1 2024-01..2026-10, rounded up", d, "up", "2024-01-01", "2026-10-31", 10)
    report("Stage 1 if cash in lieu instead", d, "cash", "2024-01-01", "2026-10-31", 10)
    s1 = d[d["file_date"] >= "2024-01-01"]
    if s1.empty or s1["up"].median() <= 0:
        print("VERDICT #805 KILL (Stage 1: median round-up payoff <= $0)")
        return
    g, yrs = report("Stage 2 2019-2026, rounded up", d, "up", "2019-01-01", "2026-10-31", 10)
    x = g["up"]
    bad = [int(y) for y, rr in g.groupby(g["file_date"].dt.year)["up"].agg(["sum", "size"]).iterrows() if rr["size"] >= 10 and rr["sum"] < 0]
    top = x.max() / x.sum() if x.sum() > 0 else 1
    roi = roi_line(g, "d1", "sd", "buy", "up", yrs)
    ok = x.mean() > 0 and tstat(x) >= 2 and x.sum() / yrs >= 1500 and not bad and top < 0.30 and roi >= 0.50
    print(f"VERDICT #805 {'PASS (broker round-up test + forward log next)' if ok else 'FAIL'}")


# ---- #810 going-private cash-outs -----------------------------------------------------------------------------------
CASH_PATS = [rf"{NUM} (?:in cash )?(?:per|for each) (?:pre-(?:reverse )?split )?share",
             rf"cash (?:payment|amount|consideration) (?:equal to |of ){NUM}"]
THRESH_PAT = r"fewer than ([\d,]+) shares"


def cash_terms(snips):
    txt = " ".join(snips)
    th = [int(m.group(1).replace(",", "")) for m in re.finditer(THRESH_PAT, txt, flags=re.I)]
    cash = [float(m.group(1).replace(",", "")) for p in CASH_PATS for m in re.finditer(p, txt, flags=re.I)
            if not re.search(r"par value\s*(of\s*)?$", txt[max(0, m.start() - 20): m.start()], flags=re.I)]   # not the par value
    cash = [c for c in cash if 0 < c < 10_000]
    return (max(set(cash), key=cash.count) if cash else None), (max(set(th), key=th.count) if th else None)


def cashout():
    v = "cashout2" if (WK.PUB / "nf58_cashout2_filings.parquet").exists() else "cashout"   # data fix: simpler 13E-3 query
    f = pd.read_parquet(WK.PUB / f"nf58_{v}_filings.parquet")
    sn = json.loads(gzip.decompress((WK.PUB / f"nf58_{v}_snips.json.gz").read_bytes()))
    px = pd.read_parquet(WK.PUB / f"nf58_{v}_px.parquet")
    if (px.empty or "t" not in px) and not (WK.PUB / "nf58_tiingo_px.parquet").exists():
        print(f"\n#810 going-private cash-outs ({v}): no price data")
        print("VERDICT #810 inconclusive (no prices)")
        return
    if "t" in px:
        px["day"] = pd.to_datetime(px["t"], unit="s", utc=True).dt.tz_convert(NY).dt.normalize().dt.tz_localize(None)
    else:
        px = pd.DataFrame(columns=["cik", "day", "c"])
    f["fd"] = pd.to_datetime(f["file_date"])
    gp = f[f["form"].str.startswith("SC 13E3")]
    out, why = [], {}
    for cik, g in gp.sort_values("fd").groupby("cik"):
        fd = g["fd"].iloc[0]
        allg = f[(f["cik"] == cik) & (f["fd"] >= fd - pd.Timedelta(days=30)) & (f["fd"] <= fd + pd.Timedelta(days=400))].sort_values("fd")
        early = allg[allg["fd"] <= fd + pd.Timedelta(days=60)]   # parser fix: terms are often in exhibits filed in the first weeks
        cash = th = None
        for r in early.itertuples():
            c, t = cash_terms(sn.get(f"{r.form}|{r.adsh}|{r.file}", {}).get("s", []))
            cash, th = cash or c, th or t
        txt_all = " ".join(" ".join(sn.get(f"{r.form}|{r.adsh}|{r.file}", {}).get("s", [])) for r in allg.itertuples())
        abandoned = bool(re.search(r"abandon(ed|ment) the (reverse|transaction|going private)", txt_all, flags=re.I))
        tick = g["ticker"].iloc[0]
        p = px[px["cik"] == cik].sort_values("day")
        tp = tiingo_series(cik, cash)
        if tp is not None:   # data addendum: Tiingo (delisted included), ticker-reuse checked
            p, tick = tp, "tiingo"
        after = p[p["day"] > fd]
        if cash is None or th is None:
            why["terms not parsed"] = why.get("terms not parsed", 0) + 1
            continue
        if not isinstance(tick, str) or after.empty:
            why["no ticker/price"] = why.get("no ticker/price", 0) + 1
            continue
        p1 = float(after["c"].iloc[0])
        if p1 >= cash:
            why["skip: day-1 close >= cash price"] = why.get("skip: day-1 close >= cash price", 0) + 1
            continue
        n = min(th - 1, int(5000 // p1))
        done = allg[allg["fd"] > fd + pd.Timedelta(days=5)]
        end = done["fd"].iloc[-1] if len(done) else fd + pd.Timedelta(days=180)
        if abandoned:
            ab = allg[allg.apply(lambda r: bool(re.search(r"abandon", " ".join(sn.get(f"{r.form}|{r.adsh}|{r.file}", {}).get("s", [])), re.I)), axis=1)]
            ad = ab["fd"].iloc[0] if len(ab) else fd + pd.Timedelta(days=120)
            later = p[p["day"] >= ad]
            exit_px = float(later["c"].iloc[min(5, len(later) - 1)]) if len(later) else p1
        else:
            exit_px = cash
        out.append({"file_date": fd, "d1": after["day"].iloc[0], "end": end, "ticker": tick, "cik": cik, "cash": cash, "threshold": th, "p1": p1, "shares": n,
                    "capital": n * p1, "abandoned": abandoned, "pl": n * (exit_px - p1) - COMM})
    d = pd.DataFrame(out)
    print(f"\n#810 going-private cash-outs: {gp['cik'].nunique()} companies with a 13E-3; scored {len(d)}; dropped {why}")
    if d.empty:
        print("VERDICT #810 inconclusive (no scored deals)")
        return
    print(f"   abandoned {int(d['abandoned'].sum())} of {len(d)}; median capital ${d['capital'].median():,.0f}; "
          f"median premium {(d['cash'] / d['p1'] - 1).median():+.1%}")
    print("   all scored deals (for hand checking):")
    for r in d.sort_values("file_date").itertuples():
        print(f"      {r.file_date.date()} {r.ticker:7s} cash ${r.cash} (<{r.threshold} sh) day-1 ${r.p1:.2f} x{r.shares} "
              f"{'ABANDONED ' if r.abandoned else ''}P&L ${r.pl:+,.0f}")
    s1 = d[d["file_date"] >= "2022-01-01"]
    comp = 1 - s1["abandoned"].mean() if len(s1) else 0
    report("Stage 1 2022-01..2026-10", d, "pl", "2022-01-01", "2026-10-31", 3)
    if s1.empty or s1["pl"].median() <= 0 or comp < 0.70:
        print(f"VERDICT #810 KILL (Stage 1: median ${s1['pl'].median() if len(s1) else 0:+,.0f}, completion {comp:.0%})")
        return
    g, yrs = report("Stage 2 2015-2026", d, "pl", "2015-01-01", "2026-10-31", 3)
    x = g["pl"]
    bad = [int(y) for y, rr in g.groupby(g["file_date"].dt.year)["pl"].agg(["sum", "size"]).iterrows() if rr["size"] >= 3 and rr["sum"] < 0]
    top = x.max() / x.sum() if x.sum() > 0 else 1
    roi = roi_line(g, "d1", "end", "capital", "pl", yrs)
    ok = x.mean() > 0 and tstat(x) >= 2 and x.sum() / yrs >= 3000 and not bad and top < 0.30 and roi >= 0.50
    print(f"VERDICT #810 {'PASS (forward paper log + broker street-name check next)' if ok else 'FAIL'}")




# ---- #814 13E-3 going-private cash mergers --------------------------------------------------------------------------
MNUM = r"(?:U\.?S\.?\s?)?\$\s?([\d,]+(?:\s?\.\s?\d+)?)"   # parser fix: "US $ 120 . 00", "US$14.00"
MERGER_ADS = rf"{MNUM} per (?:ADS|American depositary share)"
MERGER_PAT = rf"(?:right to receive |consideration of |for |price of ){MNUM} per (?:ordinary )?share,? in cash"


def merger_price(snips):
    """Cash price per traded unit: per ADS when the deal quotes one (the ADS is what trades), else per share."""
    txt = " ".join(snips)
    for pat in (MERGER_ADS, MERGER_PAT):
        vals = [float(re.sub(r"[\s,]", "", m.group(1))) for m in re.finditer(pat, txt, flags=re.I)]
        vals = [v for v in vals if 0 < v < 10_000]
        if vals:
            return max(set(vals), key=vals.count)
    return None


def price_resolution(p, fd, price):
    """Resolution addendum #814: outcome from the (delisted-inclusive) price series. Returns (exit_px, end_day, status)."""
    data_end = min(fd + pd.Timedelta(days=420), _TI["day"].max())
    p = p[p["day"] > fd].sort_values("day")
    last_day, last_c = p["day"].iloc[-1], float(p["c"].iloc[-1])
    d400 = p[p["day"] >= fd + pd.Timedelta(days=400)]
    if len(d400):
        return float(d400["c"].iloc[0]), d400["day"].iloc[0], "terminated"
    if last_day <= data_end - pd.Timedelta(days=30):
        if last_c >= 0.95 * price:
            return price, last_day, "completed"
        return last_c, last_day, "terminated"
    return last_c, last_day, "unresolved"


def gpmerge():
    f = pd.read_parquet(WK.PUB / "nf58_gpmerge_filings.parquet")
    sn = json.loads(gzip.decompress((WK.PUB / "nf58_gpmerge_snips.json.gz").read_bytes()))
    px = _px("nf58_gpmerge_px.parquet")
    f["fd"] = pd.to_datetime(f["file_date"])
    out, why = [], {}
    snip = lambda r: sn.get(f"{r.form}|{r.adsh}|{r.file}", {}).get("s", [])  # noqa: E731
    for cik, g in f[f["form"] == "SC 13E3"].sort_values("fd").groupby("cik"):
        fd = g["fd"].iloc[0]
        price = None
        for r in g.itertuples():
            price = price or merger_price(snip(r))
        # resolution addendum: EDGAR FTS labels amendments with the root form, so any later filing counts as one
        later = f[(f["cik"] == cik) & (f["fd"] > fd) & (f["fd"] <= fd + pd.Timedelta(days=400))].sort_values("fd")
        done = term = None
        for r in later.itertuples():
            t = " ".join(snip(r))
            if done is None and re.search(r"(merger|transaction) (was|has been) (completed|consummated)|became effective", t, re.I):
                done = r.fd
            if term is None and re.search(r"(merger agreement|transaction) (was|has been) terminated", t, re.I):
                term = r.fd
        tick = g["ticker"].iloc[0]
        p = px[px["cik"] == cik].sort_values("day")
        tp = tiingo_series(cik, price)
        if tp is not None:   # data addendum: Tiingo (delisted included), ticker-reuse checked
            p, tick = tp, "tiingo"
        after = p[p["day"] > fd]
        if price is None:
            why["price not parsed"] = why.get("price not parsed", 0) + 1
            continue
        if not isinstance(tick, str) or after.empty:
            why["no ticker/price"] = why.get("no ticker/price", 0) + 1
            continue
        p1, v1 = float(after["c"].iloc[0]), float(after["v"].iloc[0])
        if p1 >= price:
            why["skip: day-1 close >= cash price"] = why.get("skip: day-1 close >= cash price", 0) + 1
            continue
        if not 0.5 <= price / p1 <= 2.0:
            why["price/day-1 outside 0.5..2 (parse error)"] = why.get("price/day-1 outside 0.5..2 (parse error)", 0) + 1
            continue
        usd = min(5000.0, 0.10 * p1 * v1)
        n = int(usd // p1)
        if n < 1:
            why["no liquidity (10% of day-1 volume < 1 share)"] = why.get("no liquidity (10% of day-1 volume < 1 share)", 0) + 1
            continue
        if term is not None and (done is None or term < done):
            lt = p[p["day"] >= term]
            exit_px, end, status = (float(lt["c"].iloc[min(5, len(lt) - 1)]) if len(lt) else p1), term, "terminated"
        elif done is not None:
            exit_px, end, status = price, done, "completed"
        elif tick == "tiingo":
            exit_px, end, status = price_resolution(p, fd, price)
        else:
            exit_px, end, status = price, fd + pd.Timedelta(days=180), "unresolved"
        out.append({"file_date": fd, "d1": after["day"].iloc[0], "end": end, "ticker": tick, "price": price, "p1": p1,
                    "shares": n, "capital": n * p1, "status": status, "pl": n * (exit_px - p1) - COMM})
    d = pd.DataFrame(out)
    print(f"\n#814 13E-3 going-private cash mergers: {f.loc[f['form'] == 'SC 13E3', 'cik'].nunique()} companies; scored {len(d)}; dropped {why}")
    if d.empty:
        print("VERDICT #814 inconclusive (no scored deals)")
        return
    st = d["status"].value_counts().to_dict()
    print(f"   status {st}; median capital ${d['capital'].median():,.0f}; median spread {(d['price'] / d['p1'] - 1).median():+.1%}")
    res = d[d["status"] != "unresolved"]
    print("   unresolved deals are scored at the cash price only in the 'all' line; the pass is judged on resolved deals")
    s1 = res[res["file_date"] >= "2022-01-01"]
    comp = (s1["status"] == "completed").mean() if len(s1) else 0
    report("Stage 1 2022-01..2026-10 (resolved)", res, "pl", "2022-01-01", "2026-10-31", 5)
    if len(s1) < 5:
        print(f"VERDICT #814 inconclusive (data): {len(s1)} resolved deals in Stage 1")
        return
    if s1["pl"].median() <= 0 or comp < 0.70:
        print(f"VERDICT #814 KILL (Stage 1: median ${s1['pl'].median() if len(s1) else 0:+,.0f}, completion {comp:.0%})")
        return
    g, yrs = report("Stage 2 2015-2026 (resolved)", res, "pl", "2015-01-01", "2026-10-31", 5)
    x = g["pl"]
    bad = [int(y) for y, rr in g.groupby(g["file_date"].dt.year)["pl"].agg(["sum", "size"]).iterrows() if rr["size"] >= 5 and rr["sum"] < 0]
    top = x.max() / x.sum() if x.sum() > 0 else 1
    roi = roi_line(g, "d1", "end", "capital", "pl", yrs)
    ok = x.mean() > 0 and tstat(x) >= 2 and x.sum() / yrs >= 1500 and not bad and top < 0.30 and roi >= 0.50
    print(f"VERDICT #814 {'PASS (forward paper log next)' if ok else 'FAIL'}")


if __name__ == "__main__":
    import sys
    if "--814" in sys.argv:
        gpmerge()
    else:
        if "--810" not in sys.argv:
            rsplit()
        if "--805" not in sys.argv:
            cashout()
