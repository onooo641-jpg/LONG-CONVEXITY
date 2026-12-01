"""Paced Tiingo daily-price fetch for NF58 #810/#814 companies (delisted included). Key from the TIINGO_KEY environment variable
only; never written anywhere. Resumable: results are appended to data/public/nf58_tiingo_px.parquet and a done-list.

    TIINGO_KEY=... uv run python -m scripts.tiingo_fetch_nf58 [--max N]
"""
from __future__ import annotations

import gzip
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import pandas as pd

PUB = Path(__file__).resolve().parent.parent / "data" / "public"
OUT, DONE = PUB / "nf58_tiingo_px.parquet", PUB / "nf58_tiingo_done.json"
PER_HOUR = 45


def get(url, key):
    req = urllib.request.Request(url, headers={"Authorization": f"Token {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:  # noqa: BLE001
        return type(e).__name__, None


def jobs():
    tick = json.loads(gzip.decompress((PUB / "nf58_tickers.json.gz").read_bytes()))
    f = pd.concat([pd.read_parquet(PUB / "nf58_gpmerge_filings.parquet").assign(src="814"),
                   pd.read_parquet(PUB / "nf58_cashout2_filings.parquet").assign(src="810")])
    first = f[f["form"] == "SC 13E3"].sort_values("file_date").groupby("cik").first().reset_index()
    out = []
    for r in first.itertuples():
        t = tick.get(str(int(r.cik)), {})
        cands = sorted(t.get("from_filings", {}), key=lambda s: -t["from_filings"][s])[:2] + (t.get("current") or [])[:1]
        seen = []
        for c in cands:
            if c and c not in seen:
                seen.append(c)
        for c in seen[:2]:
            out.append((int(r.cik), r.src, c, r.file_date))
    return out


def main():
    key = os.environ.get("TIINGO_KEY")
    if not key:
        raise SystemExit("set TIINGO_KEY in the environment")
    mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 10**9
    done = set(json.loads(DONE.read_text())) if DONE.exists() else set()
    rows = []
    n = 0
    t_hour, used = time.time(), 0
    for cik, src, tk, fd in jobs():
        k = f"{cik}|{tk}|{fd}"
        if k in done:
            continue
        if n >= mx:
            break
        if used >= PER_HOUR:
            wait = 3600 - (time.time() - t_hour) + 5
            if wait > 0:
                print(f"  pacing: sleeping {wait:.0f}s", flush=True)
                time.sleep(wait)
            t_hour, used = time.time(), 0
        start = (pd.Timestamp(fd) - pd.Timedelta(days=10)).strftime("%Y-%m-%d")
        end = (pd.Timestamp(fd) + pd.Timedelta(days=420)).strftime("%Y-%m-%d")
        url = f"https://api.tiingo.com/tiingo/daily/{tk.lower().replace('.', '-')}/prices?startDate={start}&endDate={end}"
        st, d = get(url, key)
        used += 1
        n += 1
        tries = 0
        while st == 429 and tries < 6:          # hourly limit: wait and retry the same job
            _save(rows, done)
            rows = []
            print("  rate limited: sleeping 3,600 s", flush=True)
            time.sleep(3600)
            t_hour, used, tries = time.time(), 0, tries + 1
            st, d = get(url, key)
            used += 1
        if st == 429:
            print("  still rate limited after retries: stopping; resume later", flush=True)
            break
        for b in d or []:
            rows.append({"cik": cik, "src": src, "ticker": tk, "file_date": fd, "day": b["date"][:10], "c": b.get("close"),
                         "v": b.get("volume"), "split": b.get("splitFactor")})
        done.add(k)
        print(f"  {cik} {tk} {fd}: status {st}, bars {len(d or [])}", flush=True)
        if n % 10 == 0:
            _save(rows, done)
            rows = []
    _save(rows, done)


def _save(rows, done):
    if rows:
        new = pd.DataFrame(rows)
        old = pd.read_parquet(OUT) if OUT.exists() else None
        (pd.concat([old, new]) if old is not None else new).drop_duplicates(["cik", "ticker", "file_date", "day"]).to_parquet(OUT, index=False)
    DONE.write_text(json.dumps(sorted(done)))


if __name__ == "__main__":
    main()
