"""#859 Stage 1 collector (docs/PREREG_859_PUMPFUN_EARLY_BUYERS_20261202.md, addendum A).

  sample:  append the newest coins from Pump.fun's public coin list (mint, created time, creator) to data/pumpfun/sample.jsonl
  trades:  for sampled coins >= 24 h old and not yet read, read their transactions from Solana's public RPC and write
           parsed trades (slot, time, signer, SOL change, token change, fee, create flag) to data/pumpfun/trades_<stamp>.jsonl.gz

Public endpoints only, no keys, polite rate (about 6 requests/s with back-off on 429). Coins are sampled by creation time,
never by outcome.

    python tools/pumpfun/collect.py sample
    python tools/pumpfun/collect.py trades --minutes 45
"""
from __future__ import annotations

import argparse
import gzip
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data" / "pumpfun"
SAMPLE = ROOT / "sample.jsonl"
DONE = ROOT / "done.txt"
COINS = "https://frontend-api-v3.pump.fun/coins?offset={off}&limit=50&sort=created_timestamp&order=DESC&includeNsfw=true&complete=false"
RPC = "https://api.mainnet-beta.solana.com"
FULL_MAX = 1500          # read every transaction for coins with at most this many; else only the first 40 minutes
EARLY_S = 40 * 60
UA = {"User-Agent": "Mozilla/5.0 (research; public data)", "Accept": "application/json"}


def get_json(url, data=None, tries=5):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={**UA, "Content-Type": "application/json"} if data else UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(2 ** i)
                continue
            return None
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            time.sleep(2 ** i)
    return None


def rpc(method, params):
    d = get_json(RPC, json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode())
    time.sleep(0.17)
    return (d or {}).get("result")


def sample(pages=2):
    ROOT.mkdir(parents=True, exist_ok=True)
    seen = {json.loads(l)["mint"] for l in SAMPLE.read_text().splitlines()} if SAMPLE.exists() else set()
    new = 0
    with SAMPLE.open("a") as fh:
        for p in range(pages):
            d = get_json(COINS.format(off=50 * p))
            for c in d or []:
                if c.get("mint") and c["mint"] not in seen:
                    seen.add(c["mint"])
                    fh.write(json.dumps({"mint": c["mint"], "created_ms": c.get("created_timestamp"), "creator": c.get("creator"),
                                         "sampled_at": int(time.time())}) + "\n")
                    new += 1
            time.sleep(1.0)
    print(f"sample: +{new} coins, total {len(seen)}")


def parse(tx, mint):
    meta, msg = tx["meta"], tx["transaction"]["message"]
    if meta.get("err"):
        return None
    keys = [k["pubkey"] if isinstance(k, dict) else k for k in msg["accountKeys"]]
    signer = keys[0]
    tok = {}
    for side, arr in (("pre", meta.get("preTokenBalances") or []), ("post", meta.get("postTokenBalances") or [])):
        for b in arr:
            if b.get("mint") == mint and b.get("owner") == signer:
                tok[side] = float(b["uiTokenAmount"]["uiAmount"] or 0)
    logs = " ".join(meta.get("logMessages") or [])
    return {"slot": tx["slot"], "t": tx.get("blockTime"), "signer": signer,
            "sol": (meta["postBalances"][0] - meta["preBalances"][0]) / 1e9, "fee": meta.get("fee", 0) / 1e9,
            "tok": tok.get("post", 0.0) - tok.get("pre", 0.0),
            "create": ("Instruction: Create" in logs), "buy_ix": "Instruction: Buy" in logs, "sell_ix": "Instruction: Sell" in logs}


def coin_trades(mint):
    sigs, before = [], None
    for _ in range(40):
        params = {"limit": 1000}
        if before:
            params["before"] = before
        page = rpc("getSignaturesForAddress", [mint, params])
        if not page:
            break
        sigs += page
        before = page[-1]["signature"]
        if len(page) < 1000:
            break
    sigs = [s for s in sigs if not s.get("err")]
    if not sigs:
        return [], "no_signatures"
    sigs.sort(key=lambda s: (s.get("slot", 0)))
    t0 = sigs[0].get("blockTime") or 0
    full = len(sigs) <= FULL_MAX
    pick = sigs if full else [s for s in sigs if (s.get("blockTime") or 0) <= t0 + EARLY_S]
    out = []
    for s in pick:
        tx = rpc("getTransaction", [s["signature"], {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 0}])
        if tx:
            r = parse(tx, mint)
            if r:
                out.append(r)
    return out, ("full" if full else f"early_only_{len(sigs)}_sigs")


def trades(minutes):
    ROOT.mkdir(parents=True, exist_ok=True)
    done = set(DONE.read_text().split()) if DONE.exists() else set()
    rows = [json.loads(l) for l in SAMPLE.read_text().splitlines()] if SAMPLE.exists() else []
    now = time.time()
    todo = [r for r in rows if r["mint"] not in done and r.get("created_ms") and now - r["created_ms"] / 1000 >= 86400]
    stop = now + minutes * 60
    stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
    n = 0
    with gzip.open(ROOT / f"trades_{stamp}.jsonl.gz", "wt") as fh, DONE.open("a") as dh:
        for r in todo:
            if time.time() > stop:
                break
            tr, status = coin_trades(r["mint"])
            fh.write(json.dumps({"mint": r["mint"], "created_ms": r["created_ms"], "creator": r["creator"], "status": status,
                                 "trades": tr}) + "\n")
            dh.write(r["mint"] + "\n")
            n += 1
    print(f"trades: read {n} coins ({len(todo) - n} still waiting)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sample", "trades"])
    ap.add_argument("--minutes", type=float, default=45)
    a = ap.parse_args()
    sample() if a.cmd == "sample" else trades(a.minutes)


if __name__ == "__main__":
    main()
