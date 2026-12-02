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
import base64
import hashlib
import json
import struct
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data" / "pumpfun"
SAMPLE = ROOT / "sample.jsonl"
DONE = ROOT / "done.txt"
COINS = "https://frontend-api-v3.pump.fun/coins?offset={off}&limit=50&sort=created_timestamp&order=DESC&includeNsfw=true"
RPC = "https://api.mainnet-beta.solana.com"
GT = "https://api.geckoterminal.com/api/v2/networks/solana/pools/{pool}/trades"
GT_DIR = ROOT / "gt"
READ_AGE_S = 40 * 60     # read a coin's trades once it is 40 minutes old (30-min exits + 10-s entries fit inside)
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


def gt_get(url):
    """GeckoTerminal with slow pacing: 6 s between calls, 60 s pause on a 429."""
    for i in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                time.sleep(6)
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            time.sleep(60 if e.code == 429 else 10)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            time.sleep(10)
    return None


DONE10, DONE40 = ROOT / "done10.txt", ROOT / "done40.txt"
EARLY_AGE_S = 10 * 60


def gt_read(r, tag, out):
    d = gt_get(GT.format(pool=r["bonding_curve"]))
    data = (d or {}).get("data")
    rec = {"mint": r["mint"], "bonding_curve": r["bonding_curve"], "created_ms": r["created_ms"],
           "creator": r["creator"], "read": tag, "read_at": int(time.time()),
           "status": "ok" if isinstance(data, list) else "failed",
           "truncated": isinstance(data, list) and len(data) >= 300,
           "trades": [t["attributes"] for t in data] if isinstance(data, list) else []}
    with out.open("a") as fh:
        fh.write(json.dumps(rec) + "\n")
    return rec


def loop(hours, per_sample=30):
    """v2 (addendum E): sample the 30 newest coins every 10 minutes; read each coin from GeckoTerminal at 10 minutes
    old and, unless that read already hit 300 trades, again at 40 minutes old. The scorer merges the two reads."""
    ROOT.mkdir(parents=True, exist_ok=True)
    GT_DIR.mkdir(parents=True, exist_ok=True)
    end, last_sample, started = time.time() + hours * 3600, 0.0, None
    out = GT_DIR / f"gt_{time.strftime('%Y%m%dT%H%M%S', time.gmtime())}.jsonl"
    while time.time() < end:
        if time.time() - last_sample > 600:
            sample(pages=1, keep=per_sample)
            last_sample = time.time()
        d10 = set(DONE10.read_text().split()) if DONE10.exists() else set()
        d40 = set(DONE40.read_text().split()) if DONE40.exists() else set()
        rows = [json.loads(l) for l in SAMPLE.read_text().splitlines()] if SAMPLE.exists() else []
        rows = [r for r in rows if r.get("v") == 2 and r.get("bonding_curve") and r.get("created_ms")]
        now = time.time()
        age = lambda r: now - r["created_ms"] / 1000
        due10 = sorted((r for r in rows if r["mint"] not in d10 and age(r) >= EARLY_AGE_S), key=lambda r: r["created_ms"])
        due40 = sorted((r for r in rows if r["mint"] in d10 and r["mint"] not in d40 and age(r) >= READ_AGE_S),
                       key=lambda r: r["created_ms"])
        if due10:
            r = due10[0]
            rec = gt_read(r, "r10", out)
            with DONE10.open("a") as fh:
                fh.write(r["mint"] + "\n")
            if rec["truncated"]:                       # busy from the start: the chain read covers it
                with DONE40.open("a") as fh:
                    fh.write(r["mint"] + "\n")
        elif due40:
            r = due40[0]
            gt_read(r, "r40", out)
            with DONE40.open("a") as fh:
                fh.write(r["mint"] + "\n")
        else:
            time.sleep(20)
    print(f"loop done: {out}")


DISC = hashlib.sha256(b"event:TradeEvent").digest()[:8]
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58enc(b):
    n, s = int.from_bytes(b, "big"), ""
    while n:
        n, r = divmod(n, 58)
        s = B58[r] + s
    return "1" * (len(b) - len(b.lstrip(b"\0"))) + s


def b58dec(s):
    n = 0
    for c in s:
        n = n * 58 + B58.index(c)
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return b"\0" * (len(s) - len(s.lstrip("1"))) + raw


def trade_events(tx, mint):
    """Pump.fun TradeEvents for this mint: exact SOL (before fee) and token amounts, buyer/seller wallet.
    Read from 'Program data:' logs and from emit_cpi inner instructions."""
    blobs = []
    for l in tx["meta"].get("logMessages") or []:
        if l.startswith("Program data: "):
            try:
                blobs.append(base64.b64decode(l[14:]))
            except ValueError:
                pass
    for grp in tx["meta"].get("innerInstructions") or []:
        for ix in grp.get("instructions") or []:
            d = ix.get("data")
            if isinstance(d, str) and len(d) > 60:
                try:
                    raw = b58dec(d)
                except ValueError:
                    continue
                if raw[8:16] == DISC:
                    blobs.append(raw[8:])
    out, seen = [], set()
    for b in blobs:
        if b[:8] != DISC or len(b) < 8 + 32 + 16 + 1 + 32 or b58enc(b[8:40]) != mint:
            continue
        sol, tok = struct.unpack_from("<QQ", b, 40)
        key = (sol, tok, b[56])
        if key in seen:
            continue
        seen.add(key)
        out.append({"slot": tx["slot"], "t": tx.get("blockTime"), "w": b58enc(b[57:89]), "buy": bool(b[56]),
                    "sol": sol / 1e9, "tok": tok / 1e6})
    return out


def rpc_batch(sigs):
    body = [{"jsonrpc": "2.0", "id": i, "method": "getTransaction",
             "params": [s, {"encoding": "json", "maxSupportedTransactionVersion": 1}]} for i, s in enumerate(sigs)]
    for i in range(6):
        d = get_json(RPC, json.dumps(body).encode())
        time.sleep(1.05)
        if isinstance(d, list) and not any((x.get("error") or {}).get("code") == 429 for x in d):
            return [x.get("result") for x in sorted(d, key=lambda x: x["id"])]
        time.sleep(2 ** i)
    return [None] * len(sigs)


UNTIL_EXIT = False


def exits_decided(tr, t0):
    """Time after which no more trades are needed: for the creation-slot, 10 s and 60 s entries (bucket VWAP of buys),
    the first trade at >= 2x or <= 0.5x the entry, or past entry + 30 min, plus 60 s for the next-trade fill.
    None while any bucket is still open."""
    def px(x):
        return x["sol"] / x["tok"] if x["tok"] else None
    ends = []
    for horizon in (2, 10, 60):
        b = [x for x in tr if x["t"] <= t0 + horizon and x["buy"]]
        if not b or (tr[-1]["t"] or 0) <= t0 + horizon:
            return None
        entry = sum(x["sol"] for x in b) / sum(x["tok"] for x in b)
        hit = None
        for x in tr:
            if x["t"] <= t0 + horizon:
                continue
            p = px(x)
            if p and (p >= 2 * entry or p <= 0.5 * entry or x["t"] >= t0 + horizon + 1800):
                hit = x["t"]
                break
        if hit is None:
            return None
        ends.append(hit + 60)
    return max(ends)


def rpc_early(limit):
    """For coins GeckoTerminal truncated (300 trades), read the first 40 minutes from the chain (TradeEvents)."""
    recs = []
    for f in sorted(GT_DIR.glob("gt_*.jsonl")):
        recs += [json.loads(l) for l in f.read_text().splitlines()]
    have = set()
    for f in ROOT.glob("rpc_early_*.jsonl"):
        have |= {json.loads(l)["mint"] for l in f.read_text().splitlines()}
    by = {}
    for r in recs:
        by.setdefault(r["mint"], {})[r.get("read", "legacy")] = r
    def needs(g):
        if "legacy" in g:
            return g["legacy"]["truncated"]
        a, b = g.get("r10"), g.get("r40")
        if a is None or a["status"] != "ok":
            return False
        if a["truncated"]:
            return True
        if b is None or b["status"] != "ok" or not b["truncated"]:
            return False
        ta = max(x["block_timestamp"] for x in a["trades"]) if a["trades"] else ""
        tb = min(x["block_timestamp"] for x in b["trades"])
        return tb >= ta                                # a gap (or a shared second) between the two reads
    wsol = "So11111111111111111111111111111111111111112"
    def sol_quoted(g):                                 # addendum F: SOL-quoted coins only
        q = {a["to_token_address"] if a["kind"] == "sell" else a["from_token_address"]
             for r in g.values() for a in r.get("trades", [])}
        return q == {wsol}
    todo = [next(iter(g.values())) for m, g in by.items() if m not in have and needs(g) and sol_quoted(g)][:limit]
    out = ROOT / f"rpc_early_{time.strftime('%Y%m%d', time.gmtime())}.jsonl"
    done_recs = []
    for r in todo:
        sigs, before = [], None
        for _ in range(100):
            params = {"limit": 1000, **({"before": before} if before else {})}
            page = rpc("getSignaturesForAddress", [r["mint"], params])
            if not page:
                break
            sigs += page
            before = page[-1]["signature"]
            if len(page) < 1000:
                break
        print(f"  {r['mint'][:10]}: {len(sigs)} signatures listed", flush=True)
        t0 = (r["created_ms"] or 0) / 1000
        sigs = sorted([s for s in sigs if not s.get("err") and (s.get("blockTime") or 0) <= t0 + READ_AGE_S],
                      key=lambda s: s.get("slot", 0))
        tr, missing = [], 0
        stop_at = None                                 # --until-exit: stop once every entry bucket's exit is decided
        for k in range(0, len(sigs), 4):
            if UNTIL_EXIT and stop_at is None and tr:
                stop_at = exits_decided(tr, t0)
            if stop_at is not None and (sigs[k].get("blockTime") or 0) > stop_at:
                break
            if k % 200 == 0:
                print(f"  {k}/{len(sigs)} read, {len(tr)} trades", flush=True)
            for tx in rpc_batch([s["signature"] for s in sigs[k:k + 4]]):
                if tx is None:
                    missing += 1
                else:
                    tr += trade_events(tx, r["mint"])
        done_recs.append({"mint": r["mint"], "created_ms": r["created_ms"], "creator": r["creator"],
                          "n_sigs": len(sigs), "missing_tx": missing, "source": "events", "trades": tr})
        print(f"rpc_early {r['mint'][:10]}: {len(sigs)} sigs, {len(tr)} trades, {missing} missing", flush=True)
    if done_recs:                                      # written in one go at the end (the loop commits right after)
        with out.open("a") as fh:
            fh.write("".join(json.dumps(x) + "\n" for x in done_recs))


def sample(pages=2, keep=None):
    ROOT.mkdir(parents=True, exist_ok=True)
    seen = {json.loads(l)["mint"] for l in SAMPLE.read_text().splitlines()} if SAMPLE.exists() else set()
    new = 0
    with SAMPLE.open("a") as fh:
        for p in range(pages):
            d = get_json(COINS.format(off=50 * p))
            for c in (d or [])[: keep if keep else None]:
                if c.get("mint") and c["mint"] not in seen:
                    seen.add(c["mint"])
                    fh.write(json.dumps({"mint": c["mint"], "created_ms": c.get("created_timestamp"), "creator": c.get("creator"),
                                         "bonding_curve": c.get("bonding_curve"), "sampled_at": int(time.time()),
                                         **({"v": 2} if keep else {})}) + "\n")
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
    ap.add_argument("cmd", choices=["sample", "trades", "loop", "rpc_early"])
    ap.add_argument("--minutes", type=float, default=45)
    ap.add_argument("--hours", type=float, default=5.5)
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--until-exit", action="store_true")
    a = ap.parse_args()
    global UNTIL_EXIT
    UNTIL_EXIT = a.until_exit
    {"sample": lambda: sample(), "trades": lambda: trades(a.minutes), "loop": lambda: loop(a.hours),
     "rpc_early": lambda: rpc_early(a.limit)}[a.cmd]()


if __name__ == "__main__":
    main()
