"""#804b forward paper log: US odd-lot tender offers, $5,000 per-deal cap (docs/PREREG_BATCH_NF58_20261201.md, #804b).

Runs daily on GitHub Actions (SEC EDGAR and Yahoo are reachable there):
  1. new SC TO-I filings of the last 10 days containing "odd lot" -> offer terms (scripts.batch_nf58_20261201.offer_terms);
  2. entry = the first close after the filing day (99 shares; skipped if that costs > $5,000 or the close >= the max offer price);
  3. open deals: look for SC TO-I/A results and record the final price (final_price, inside the offer range);
  4. writes data/forward/nf58_804b_log.csv and prints the running tally (registered bar: mean > $0 at the $50 fee over 10 deals).

    python scripts/forward_804b.py
"""
from __future__ import annotations

import sys
import time
import urllib.parse
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import fetch_uncharted as FU  # noqa: E402
from scripts.batch_nf58_20261201 import final_price, offer_terms  # noqa: E402

LOG = ROOT / "data" / "forward" / "nf58_804b_log.csv"
CAP, SHARES, FEE, COMM = 5000.0, 99, 50.0, 2.0
COLS = ["adsh", "cik", "name", "ticker", "file_date", "kind", "lo", "hi", "entry_day", "entry_px", "status", "final_day", "final_px",
        "pl_fee50"]


def yahoo_closes(ticker, start_day):
    p1 = int(pd.Timestamp(start_day).timestamp())
    st, d = FU.req(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(ticker)}?period1={p1}&period2={int(time.time())}"
                   "&interval=1d", None, 30, {"User-Agent": "Mozilla/5.0"})
    try:
        res = d["chart"]["result"][0]
        s = pd.Series(res["indicators"]["quote"][0]["close"],
                      index=pd.to_datetime(res["timestamp"], unit="s", utc=True).tz_convert("America/New_York").normalize().tz_localize(None))
        return s.dropna()
    except Exception:  # noqa: BLE001
        return pd.Series(dtype=float)


def doc_snips(cik, adsh, fn):
    st, d = FU._sec(f"https://www.sec.gov/Archives/edgar/data/{cik}/{adsh.replace('-', '')}/{fn}")
    txt = FU._text(d if isinstance(d, str) else "")
    return FU._snips(txt, r"per share|purchase price|odd lot|accepted for purchase|price range|not greater than|nor less than")


def main():
    LOG.parent.mkdir(parents=True, exist_ok=True)
    log = pd.read_csv(LOG, dtype={"adsh": str}) if LOG.exists() else pd.DataFrame(columns=COLS)
    for c in ("name", "ticker", "file_date", "kind", "entry_day", "status", "final_day"):
        log[c] = log[c].astype(object)   # empty text columns load as float64; pandas 3 refuses to put a date string there
    st, tick = FU._sec("https://www.sec.gov/files/company_tickers.json")
    cik2t = {int(v["cik_str"]): v["ticker"] for v in tick.values()} if isinstance(tick, dict) else {}
    today = pd.Timestamp.now(tz="UTC").normalize().tz_localize(None)
    start = (today - pd.Timedelta(days=10)).strftime("%Y-%m-%d")
    # 1-2. new deals
    hits = FU._efts('"odd lot"', "SC TO-I", start, today.strftime("%Y-%m-%d"))
    by = {}
    for h in hits:
        s = h.get("_source", {})
        adsh = s.get("adsh") or h.get("_id", "").split(":")[0]
        by.setdefault(adsh, []).append((int((s.get("ciks") or [0])[0]), (s.get("display_names") or [""])[0], s.get("file_date"),
                                        h.get("_id", "").split(":")[-1]))
    new = 0
    for adsh, docs in by.items():
        if adsh in set(log["adsh"].astype(str)):
            continue
        cik, name, fd, _ = docs[0]
        lo = hi = None
        kind = "unparsed"
        for _, _, _, fn in docs:
            lo, hi, kind = offer_terms(doc_snips(cik, adsh, fn))
            if kind != "unparsed":
                break
        t = cik2t.get(cik)
        row = {"adsh": adsh, "cik": cik, "name": name, "ticker": t, "file_date": fd, "kind": kind, "lo": lo, "hi": hi, "status": "pending"}
        if kind == "unparsed" or not t:
            row["status"] = "skipped: unparsed or no ticker"
        log = pd.concat([log, pd.DataFrame([row])], ignore_index=True)
        new += 1
    # entries and results for pending deals
    for i, r in log.iterrows():
        if r["status"] not in ("pending", "open"):
            continue
        closes = yahoo_closes(r["ticker"], r["file_date"])
        after = closes[closes.index > pd.Timestamp(r["file_date"])]
        if r["status"] == "pending":
            if after.empty:
                continue
            px = float(after.iloc[0])
            log.at[i, "entry_day"], log.at[i, "entry_px"] = str(after.index[0].date()), px
            if px * SHARES > CAP:
                log.at[i, "status"] = "skipped: over $5,000"
            elif r["hi"] is not None and pd.notna(r["hi"]) and px >= float(r["hi"]):
                log.at[i, "status"] = "skipped: no premium at entry"
            else:
                log.at[i, "status"] = "open"
        if log.at[i, "status"] == "open":
            amd = FU._efts('"accepted for purchase"', "SC TO-I/A", str(r["file_date"]), today.strftime("%Y-%m-%d"))
            for h in amd:
                s = h.get("_source", {})
                if int((s.get("ciks") or [0])[0]) != int(r["cik"]):
                    continue
                adsh2 = s.get("adsh") or h.get("_id", "").split(":")[0]
                v = final_price(doc_snips(int(r["cik"]), adsh2, h.get("_id", "").split(":")[-1]), float(r["lo"]), float(r["hi"]))
                if v is not None:
                    log.at[i, "final_px"], log.at[i, "final_day"], log.at[i, "status"] = v, s.get("file_date"), "closed"
                    log.at[i, "pl_fee50"] = round(SHARES * (v - float(log.at[i, "entry_px"])) - COMM - FEE, 2)
                    break
    log[COLS].to_csv(LOG, index=False)
    closed = log[log["status"] == "closed"]
    print(f"#804b forward log {today.date()}: new filings {new}; open {int((log['status'] == 'open').sum())}; closed {len(closed)}; "
          f"skipped {int(log['status'].astype(str).str.startswith('skipped').sum())}")
    if len(closed):
        print(f"   closed deals: mean ${closed['pl_fee50'].astype(float).mean():+,.1f} at the $50 fee, total ${closed['pl_fee50'].astype(float).sum():+,.0f}"
              f" (registered bar after 10 deals: mean > $0)")


if __name__ == "__main__":
    main()
