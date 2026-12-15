"""Data for docs/PREREG_UNCHARTED_20261125.md (#383-#387). Runs on GitHub Actions through scripts/fetch_fallback.py:

    python scripts/fetch_fallback.py uprobe          # all five parts
    python scripts/fetch_fallback.py u383vaults u385hyperp   # or single parts

Writes data/public/uncharted_*.{json,parquet}. Every part catches its own errors so one blocked source does not stop the rest.
"""
from __future__ import annotations

import json
import re
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parent.parent / "data" / "public"
UA = {"User-Agent": "Mozilla/5.0 (compatible; long-convexity-research/1.0)", "Accept": "application/json"}
T0_2021 = int(pd.Timestamp("2021-01-01", tz="UTC").timestamp())
T0_2024 = int(pd.Timestamp("2024-01-01", tz="UTC").timestamp())


def req(url, body=None, timeout=60, headers=None):
    """(status, parsed JSON or text or None)."""
    try:
        data = json.dumps(body).encode() if body is not None else None
        h = {**UA, **(headers or {}), **({"Content-Type": "application/json"} if data else {})}
        with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h), timeout=timeout) as r:
            raw = r.read().decode("utf-8", "replace")
            try:
                return r.status, json.loads(raw)
            except ValueError:
                return r.status, raw
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:  # noqa: BLE001
        return type(e).__name__, None


def get(url, body=None, tries=3, timeout=60, pause=2.0, headers=None):
    st = None
    for k in range(tries):
        st, d = req(url, body, timeout, headers)
        if st == 200 and d is not None:
            return d
        if st in (400, 401, 403, 404, 451):
            break
        time.sleep((30 if st == 429 else pause) * (k + 1))
    print(f"  FAIL {st} {url[:120]}", flush=True)
    return None


def save(name, obj):
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / name
    if isinstance(obj, pd.DataFrame):
        obj.to_parquet(p, index=False)
        print(f"  wrote {name}: {len(obj)} rows", flush=True)
    else:
        p.write_text(json.dumps(obj))
        print(f"  wrote {name}: {p.stat().st_size} bytes", flush=True)


def llama_chart(key, start, end=None, span=300):
    """Daily DefiLlama prices in <= 300-day chunks."""
    out, t, end = [], int(start), int(end or time.time())
    while t < end:
        d = get(f"https://coins.llama.fi/chart/{key}?start={t}&span={span}&period=1d", tries=2)
        out += (((d or {}).get("coins") or {}).get(key) or {}).get("prices") or []
        t += span * 86400
        time.sleep(0.3)
    return out


_CG_LIST = None


def cg_list():
    global _CG_LIST
    if _CG_LIST is None:
        _CG_LIST = get("https://api.coingecko.com/api/v3/coins/list", tries=4, pause=20) or []
        print(f"  coingecko list: {len(_CG_LIST)} coins", flush=True)
    return _CG_LIST


def cg_markets(ids):
    """{id: (market_cap, volume)} via /coins/markets in chunks of 200."""
    out, ids = {}, sorted(set(ids))
    for i in range(0, len(ids), 200):
        d = get("https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&per_page=250&ids=" + ",".join(ids[i:i + 200]),
                tries=4, pause=20) or []
        for x in d:
            out[x["id"]] = (x.get("market_cap") or 0, x.get("total_volume") or 0)
        time.sleep(8)
    return out


GT = "https://api.geckoterminal.com/api/v2"
GT_H = {"Accept": "application/json;version=20230302"}


def gt(path):
    d = get(GT + path, tries=3, pause=5, headers=GT_H)
    time.sleep(2.2)  # free tier: 30 calls / minute
    return d


# ---------------------------------------------------------------- #383 launch-phase vaults
VAULT_SYMS = {"jlp", "glp", "alp", "olp", "llp", "mlp", "vlp", "flp", "hlp", "gdai", "gusdc", "geth", "slp", "klp", "blp", "xlp", "dlp",
              "plp", "elp", "zlp", "avusdc", "usdlp", "hmx", "jusdc", "lvl", "qlp", "ulp", "glpusdc", "kliquid"}


def job_u383vaults():
    """Perp-DEX liquidity vaults: DefiLlama Derivatives-category pools + their APY/TVL charts; vault-token price histories."""
    protos = get("https://api.llama.fi/protocols", tries=3) or []
    deriv = {p.get("slug"): {"name": p.get("name"), "category": p.get("category"), "listedAt": p.get("listedAt"), "parent": p.get("parentProtocol")}
             for p in protos if p.get("category") in ("Derivatives", "Options Vault", "Synthetics")}
    print(f"  derivatives-type protocols: {len(deriv)}", flush=True)
    pools = (get("https://yields.llama.fi/pools", tries=3) or {}).get("data") or []
    sel = [p for p in pools if p.get("project") in deriv]
    print(f"  yield pools of those protocols: {len(sel)} (of {len(pools)})", flush=True)
    save("uncharted_383_pools.json", {"protocols": deriv, "pools": sel})
    rows = []
    for i, p in enumerate(sel):
        c = get(f"https://yields.llama.fi/chart/{p['pool']}", tries=2)
        for x in (c or {}).get("data") or []:
            rows.append({"pool": p["pool"], "ts": x.get("timestamp"), "tvlUsd": x.get("tvlUsd"), "apy": x.get("apy"),
                         "apyBase": x.get("apyBase"), "apyReward": x.get("apyReward")})
        if i % 50 == 0:
            print(f"    charts {i}/{len(sel)}", flush=True)
        time.sleep(0.25)
    ch = pd.DataFrame(rows)
    for c in ("tvlUsd", "apy", "apyBase", "apyReward"):
        ch[c] = pd.to_numeric(ch[c], errors="coerce")
    save("uncharted_383_charts.parquet", ch)
    # vault-token price histories (share price for stable vaults, NAV for multi-asset ones)
    lst = cg_list()
    ids = [c["id"] for c in lst if c.get("symbol", "").lower() in VAULT_SYMS
           or re.search(r"liquidity provider|\blp token\b|perp.*vault|vault.*perp", c.get("name", ""), re.I)]
    print(f"  vault-like coingecko ids: {len(ids)}", flush=True)
    meta = {c["id"]: {"symbol": c.get("symbol"), "name": c.get("name")} for c in lst if c["id"] in set(ids)}
    prow = []
    for g in ids:
        pts = llama_chart(f"coingecko:{g}", T0_2021)
        prow += [{"id": g, "t": int(x["timestamp"]), "price": float(x["price"])} for x in pts]
    for g in ("ethereum", "bitcoin", "solana", "binancecoin", "hyperliquid"):
        prow += [{"id": g, "t": int(x["timestamp"]), "price": float(x["price"])} for x in llama_chart(f"coingecko:{g}", T0_2021)]
    save("uncharted_383_prices.parquet", pd.DataFrame(prow))
    save("uncharted_383_ids.json", meta)
    hlp = get("https://api.hyperliquid.xyz/info", {"type": "vaultDetails", "vaultAddress": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"})
    save("uncharted_383_hlp.json", hlp or {})


# ---------------------------------------------------------------- #384 withdrawal-queue discounts
LST = {"khype": "HYPE", "sthype": "HYPE", "behype": "HYPE", "ezeth": "ETH", "rseth": "ETH", "weeth": "ETH", "pufeth": "ETH", "susde": "USDE"}
UNDER_RE = {"HYPE": r"\bW?HYPE\b", "ETH": r"\bW?ETH\b", "USDE": r"\bUSDe\b|\bUSDC\b|\bUSDT\b"}


def job_u384lst():
    """kHYPE/stHYPE/beHYPE/ezETH/rsETH/weETH/pufETH/sUSDe: DEX pool OHLCV (GeckoTerminal) + DefiLlama daily prices."""
    if (OUT / "uncharted_384_llama.parquet").exists() and SKIP_DONE:
        print("  DefiLlama part already fetched; pools only", flush=True)
        return _u384_pools()
    lst = cg_list()
    cand = {s: [c["id"] for c in lst if c.get("symbol", "").lower() == s] for s in LST}
    mk = cg_markets([i for v in cand.values() for i in v])
    chosen = {s: sorted(v, key=lambda i: -mk.get(i, (0, 0))[0])[:2] for s, v in cand.items()}
    print(f"  chosen ids: {chosen}", flush=True)
    prow = []
    for s, ids in chosen.items():
        for g in ids:
            prow += [{"sym": s, "id": g, "t": int(x["timestamp"]), "price": float(x["price"])} for x in llama_chart(f"coingecko:{g}", T0_2024)]
    for s, g in (("hype", "hyperliquid"), ("eth", "ethereum"), ("usde", "ethena-usde")):
        prow += [{"sym": s, "id": g, "t": int(x["timestamp"]), "price": float(x["price"])} for x in llama_chart(f"coingecko:{g}", T0_2024)]
    save("uncharted_384_llama.parquet", pd.DataFrame(prow))
    _u384_pools()


SKIP_DONE = True


def _u384_pools():
    pools, orow = [], []
    for s, u in LST.items():
        d = gt(f"/search/pools?query={s}&page=1") or {}
        got = []
        for p in d.get("data") or []:
            a = p.get("attributes") or {}
            name = a.get("name") or ""
            if not re.search(s, name, re.I) or not re.search(UNDER_RE[u], name, re.I):
                continue
            rel = p.get("relationships") or {}
            got.append({"sym": s, "network": ((rel.get("network") or {}).get("data") or {}).get("id") or p["id"].split("_")[0],
                        "address": a.get("address"), "name": name,
                        "reserve_usd": float(a.get("reserve_in_usd") or 0), "created": a.get("pool_created_at"),
                        "base": ((rel.get("base_token") or {}).get("data") or {}).get("id"),
                        "quote": ((rel.get("quote_token") or {}).get("data") or {}).get("id")})
        got = sorted(got, key=lambda x: -x["reserve_usd"])[:4]
        pools += got
        print(f"  {s}: {len(got)} pools {[(g['network'], g['name'], round(g['reserve_usd'])) for g in got]}", flush=True)
        for g in got:
            before = None
            for _ in range(3):  # up to 3,000 days
                q = f"/networks/{g['network']}/pools/{g['address']}/ohlcv/day?aggregate=1&limit=1000&currency=token&token=base"
                o = gt(q + (f"&before_timestamp={before}" if before else ""))
                lst_ = (((o or {}).get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []
                orow += [{"sym": s, "network": g["network"], "address": g["address"], "t": int(x[0]), "o": x[1], "h": x[2], "l": x[3],
                          "c": x[4], "v_usd": x[5]} for x in lst_]
                if len(lst_) < 1000:
                    break
                before = min(int(x[0]) for x in lst_)
    save("uncharted_384_pools.json", pools)
    save("uncharted_384_ohlcv.parquet", pd.DataFrame(orow))


# ---------------------------------------------------------------- #385 Hyperliquid pre-launch perps
HL = "https://api.hyperliquid.xyz/info"


def job_u385hyperp():
    """Every Hyperliquid perp: daily candles since listing; CoinGecko id by symbol; first spot price (DefiLlama); funding for pre-launch ones."""
    meta = get(HL, {"type": "meta"}) or {}
    uni = meta.get("universe") or []
    print(f"  HL universe: {len(uni)} perps", flush=True)
    now = int(time.time() * 1000)
    crow = []
    for i, u in enumerate(uni):
        c = get(HL, {"type": "candleSnapshot", "req": {"coin": u["name"], "interval": "1d", "startTime": 1680307200000, "endTime": now}}) or []
        crow += [{"coin": u["name"], "t": int(x["t"]), "o": float(x["o"]), "h": float(x["h"]), "l": float(x["l"]), "c": float(x["c"]),
                  "v": float(x["v"])} for x in c]
        if i % 50 == 0:
            print(f"    candles {i}/{len(uni)}", flush=True)
        time.sleep(1.1)
    cd = pd.DataFrame(crow)
    save("uncharted_385_candles.parquet", cd)
    save("uncharted_385_meta.json", uni)
    first_hl = cd.groupby("coin")["t"].min().to_dict() if len(cd) else {}
    lst = cg_list()
    bysym = {}
    for c in lst:
        bysym.setdefault(c.get("symbol", "").lower(), []).append(c["id"])
    cand = {u["name"]: bysym.get(u["name"].lower(), []) for u in uni if not re.match(r"^k[A-Z]", u["name"])}
    mk = cg_markets([i for v in cand.values() for i in v])
    pick = {}
    for coin, ids in cand.items():
        if ids:
            best = sorted(ids, key=lambda i: (-(mk.get(i, (0, 0))[0] or 0), -(mk.get(i, (0, 0))[1] or 0)))[0]
            pick[coin] = {"id": best, "n_ids": len(ids), "mcap": mk.get(best, (0, 0))[0]}
    keys = [f"coingecko:{v['id']}" for v in pick.values()]
    first = {}
    for i in range(0, len(keys), 40):
        d = get("https://coins.llama.fi/prices/first/" + ",".join(keys[i:i + 40]), tries=2) or {}
        for k, v in (d.get("coins") or {}).items():
            first[k] = v.get("timestamp")
        time.sleep(0.5)
    for coin, v in pick.items():
        v["first_spot"] = first.get(f"coingecko:{v['id']}")
        v["first_hl_ms"] = first_hl.get(coin)
    save("uncharted_385_map.json", pick)
    pre = [c for c, v in pick.items() if v.get("first_spot") and v.get("first_hl_ms") and v["first_hl_ms"] / 1000 < v["first_spot"] - 2 * 86400]
    print(f"  pre-launch candidates (HL listing > 2 days before first spot price): {len(pre)} {pre}", flush=True)
    frow, srow = [], []
    for coin in pre:
        v = pick[coin]
        t, end = v["first_hl_ms"], int((v["first_spot"] + 40 * 86400) * 1000)
        while t < end:
            f = get(HL, {"type": "fundingHistory", "coin": coin, "startTime": t, "endTime": end}) or []
            frow += [{"coin": coin, "t": int(x["time"]), "rate": float(x["fundingRate"]), "premium": float(x.get("premium") or 0)} for x in f]
            if len(f) < 500:
                break
            t = int(f[-1]["time"]) + 1
            time.sleep(1.1)
        time.sleep(1.1)
        srow += [{"coin": coin, "id": v["id"], "t": int(x["timestamp"]), "price": float(x["price"])}
                 for x in llama_chart(f"coingecko:{v['id']}", v["first_spot"] - 86400, v["first_spot"] + 45 * 86400, span=50)]
    save("uncharted_385_funding.parquet", pd.DataFrame(frow))
    save("uncharted_385_spot.parquet", pd.DataFrame(srow))


# ---------------------------------------------------------------- #386 exchange risk tags / delistings
TAG_PROBES = [
    "https://api-manager.upbit.com/api/v1/announcements?os=web&page=1&per_page=20&category=all",
    "https://api-manager.upbit.com/api/v1/announcements?os=web&page=1&per_page=20&category=trade",
    "https://api-manager.upbit.com/api/v1/notices?page=1&per_page=20&thread_name=general",
    "https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&pageNo=1&pageSize=20&catalogId=161",
    "https://www.binance.com/bapi/composite/v1/public/cms/article/catalog/list/query?catalogId=161&pageNo=1&pageSize=20",
    "https://www.binance.com/bapi/apex/v1/public/apex/cms/article/list/query?type=1&pageNo=1&pageSize=20&catalogId=161",
]


def _items(dd):
    if isinstance(dd, list):
        return dd
    if not isinstance(dd, dict):
        return []
    for k in ("notices", "list", "articles"):
        if isinstance(dd.get(k), list):
            return dd[k]
    cats = dd.get("catalogs")
    if isinstance(cats, list) and cats and isinstance(cats[0], dict):
        return cats[0].get("articles") or []
    return []


def job_u386tags():
    """Upbit notices and Binance delisting-category announcements (titles + dates), 2023-06 onward, if the endpoints answer."""
    probe = {}
    for u in TAG_PROBES:
        st, d = req(u, timeout=40)
        probe[u] = {"status": st, "head": (json.dumps(d) if not isinstance(d, str) else d)[:800] if d is not None else None}
        print(f"  {st} {u}\n      {(probe[u]['head'] or '')[:250]}", flush=True)
        time.sleep(1)
    save("uncharted_386_probe.json", probe)
    stop = int(pd.Timestamp("2023-06-01", tz="UTC").timestamp())
    for key, tmpl in (("upbit", "https://api-manager.upbit.com/api/v1/announcements?os=web&page={p}&per_page=20&category=all"),
                      ("upbit_old", "https://api-manager.upbit.com/api/v1/notices?page={p}&per_page=20&thread_name=general"),
                      ("binance", "https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&pageNo={p}&pageSize=20&catalogId=161")):
        if probe.get(tmpl.format(p=1), {}).get("status") != 200:
            continue
        items = []
        for p in range(1, 400):
            st, d = req(tmpl.format(p=p), timeout=40)
            if st != 200 or not isinstance(d, dict):
                print(f"    {key} page {p}: {st}", flush=True)
                break
            lst = _items(d.get("data"))
            if not lst:
                break
            items += lst
            ts = [x.get("listed_at") or x.get("created_at") or x.get("releaseDate") for x in lst]
            ts_num = [pd.Timestamp(t, unit="ms", tz="UTC").timestamp() if isinstance(t, (int, float)) else pd.Timestamp(t).timestamp()
                      for t in ts if t]
            if ts_num and min(ts_num) < stop:
                break
            time.sleep(0.6)
        print(f"  {key}: {len(items)} items", flush=True)
        save(f"uncharted_386_{key}.json", items)


# ---------------------------------------------------------------- #387 Uniswap CCA auctions
def keccak256(data: bytes) -> str:
    """Pure-Python Keccak-256 (Ethereum variant); checked against keccak('') and the ERC-20 Transfer topic."""
    rc = [0x1, 0x8082, 0x800000000000808A, 0x8000000080008000, 0x808B, 0x80000001, 0x8000000080008081, 0x8000000000008009, 0x8A, 0x88,
          0x80008009, 0x8000000A, 0x8000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003, 0x8000000000008002,
          0x8000000000000080, 0x800A, 0x800000008000000A, 0x8000000080008081, 0x8000000000008080, 0x80000001, 0x8000000080008008]
    rot = [[0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61], [28, 55, 25, 21, 56], [27, 20, 39, 8, 14]]
    m = (1 << 64) - 1

    def rol(x, n):
        return ((x << n) | (x >> (64 - n))) & m if n else x
    p = bytearray(data) + b"\x01"
    while len(p) % 136:
        p += b"\x00"
    p[-1] |= 0x80
    s = [[0] * 5 for _ in range(5)]
    for off in range(0, len(p), 136):
        for i in range(17):
            s[i % 5][i // 5] ^= int.from_bytes(p[off + 8 * i: off + 8 * i + 8], "little")
        for r in rc:
            c = [s[x][0] ^ s[x][1] ^ s[x][2] ^ s[x][3] ^ s[x][4] for x in range(5)]
            d = [c[(x - 1) % 5] ^ rol(c[(x + 1) % 5], 1) for x in range(5)]
            s = [[s[x][y] ^ d[x] for y in range(5)] for x in range(5)]
            b = [[0] * 5 for _ in range(5)]
            for x in range(5):
                for y in range(5):
                    b[y][(2 * x + 3 * y) % 5] = rol(s[x][y], rot[x][y])
            s = [[b[x][y] ^ ((~b[(x + 1) % 5][y]) & b[(x + 2) % 5][y]) for y in range(5)] for x in range(5)]
            s[0][0] ^= r
    return b"".join(s[i % 5][i // 5].to_bytes(8, "little") for i in range(4)).hex()


assert keccak256(b"Transfer(address,address,uint256)").startswith("ddf252ad")
CCA_FACTORIES = ["0x000000001F26a0044BaA66024e7b6599c61963F8", "0x00cCa200BF124dBfA848937c553864f4B4CE0632",
                 "0xCCccCcCAE7503Cac057829BF2811De42E16e0bD5", "0x0000ccaDF55C911a2FbC0BB9d2942Aa77c6FAa1D"]
CCA_CHAINS = {"ethereum": ("https://eth.blockscout.com", ["https://ethereum-rpc.publicnode.com", "https://eth.drpc.org"], "eth"),
              "base": ("https://base.blockscout.com", ["https://base-rpc.publicnode.com", "https://mainnet.base.org"], "base"),
              "arbitrum": ("https://arbitrum.blockscout.com", ["https://arbitrum-one-rpc.publicnode.com", "https://arb1.arbitrum.io/rpc"], "arbitrum"),
              "unichain": ("https://unichain.blockscout.com", ["https://unichain-rpc.publicnode.com", "https://mainnet.unichain.org"], "unichain")}
SEL = {n: keccak256(n.encode())[:8] for n in ("clearingPrice()", "token()", "currency()", "endBlock()", "startBlock()", "isGraduated()",
                                               "totalSupply()", "currencyRaised()", "floorPrice()", "decimals()", "symbol()", "totalCleared()")}


RPC_DEADLINE = [float("inf")]


def rpc(urls, method, params):
    if time.time() > RPC_DEADLINE[0]:
        return None
    for u in urls:
        d = get(u, {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, tries=1, timeout=20)
        if d and "result" in d:
            return d["result"]
    return None


def call(urls, to, fn):
    r = rpc(urls, "eth_call", [{"to": to, "data": "0x" + SEL[fn]}, "latest"])
    return r if r and r != "0x" else None


def dec_str(h):
    try:
        b = bytes.fromhex(h[2:])
        if len(b) >= 64:
            n = int.from_bytes(b[32:64], "big")
            return b[64:64 + n].decode("utf-8", "replace")
        return b.rstrip(b"\x00").decode("utf-8", "replace")
    except Exception:  # noqa: BLE001
        return None


def job_u387cca():
    """Every CCA auction created by the canonical factories on Ethereum/Base/Arbitrum/Unichain + state + post-auction prices."""
    topic = "0x" + keccak256(b"AuctionCreated(address,address,uint256,bytes)")
    rows = []
    for chain, (bs, rpcs, gtnet) in CCA_CHAINS.items():
        latest = rpc(rpcs, "eth_blockNumber", [])
        latest = int(latest, 16) if latest else None
        for f in CCA_FACTORIES:
            frm = 0
            for _ in range(10):
                d = get(f"{bs}/api?module=logs&action=getLogs&fromBlock={frm}&toBlock=latest&address={f}&topic0={topic}", tries=3, timeout=90)
                logs = (d or {}).get("result") or []
                if not isinstance(logs, list):
                    break
                for lg in logs:
                    rows.append({"chain": chain, "factory": f, "auction": "0x" + lg["topics"][1][-40:], "token": "0x" + lg["topics"][2][-40:],
                                 "amount_raw": int(lg["data"][2:66], 16) if len(lg["data"]) >= 66 else None,
                                 "block": int(lg["blockNumber"], 16), "ts": int(lg["timeStamp"], 16), "tx": lg.get("transactionHash"),
                                 "latest_block": latest})
                if len(logs) < 1000:
                    break
                frm = int(logs[-1]["blockNumber"], 16) + 1
            time.sleep(0.5)
        print(f"  {chain}: {sum(1 for r in rows if r['chain'] == chain)} auctions (latest block {latest})", flush=True)
    rows = rows[:800]
    for i, r in enumerate(rows):
        _, rpcs, _ = CCA_CHAINS[r["chain"]]
        for fn in ("clearingPrice()", "currency()", "endBlock()", "startBlock()", "isGraduated()", "totalSupply()", "currencyRaised()",
                   "floorPrice()", "totalCleared()"):
            r[fn[:-2]] = call(rpcs, r["auction"], fn)
        r["token_decimals"] = call(rpcs, r["token"], "decimals()")
        r["token_symbol"] = dec_str(call(rpcs, r["token"], "symbol()") or "0x")
        cur = "0x" + r["currency"][-40:] if r.get("currency") else None
        r["currency_addr"] = cur
        if cur and int(cur, 16) != 0:
            r["currency_decimals"] = call(rpcs, cur, "decimals()")
            r["currency_symbol"] = dec_str(call(rpcs, cur, "symbol()") or "0x")
        else:
            r["currency_decimals"], r["currency_symbol"] = hex(18), "ETH"
        if r.get("endBlock"):
            eb = int(r["endBlock"], 16)
            blk = rpc(rpcs, "eth_getBlockByNumber", [hex(eb), False]) if r.get("latest_block") and eb <= r["latest_block"] else None
            r["end_ts"] = int(blk["timestamp"], 16) if blk else None
        if i % 25 == 0:
            print(f"    state {i}/{len(rows)}", flush=True)
    save("uncharted_387_auctions.json", rows)
    # post-auction prices for auctions that ended and graduated
    prow, gpools = [], []
    done = [r for r in rows if r.get("end_ts") and r.get("isGraduated") and int(r["isGraduated"], 16) == 1]
    print(f"  ended + graduated: {len(done)}", flush=True)
    for r in done:
        k = f"{r['chain']}:{r['token']}"
        prow += [{"key": k, "t": int(x["timestamp"]), "price": float(x["price"])}
                 for x in llama_chart(k, r["end_ts"] - 2 * 86400, r["end_ts"] + 40 * 86400, span=45)]
        cur = r.get("currency_addr")
        ck = "coingecko:ethereum" if not cur or int(cur, 16) == 0 else f"{r['chain']}:{cur}"
        prow += [{"key": ck, "t": int(x["timestamp"]), "price": float(x["price"])}
                 for x in llama_chart(ck, r["end_ts"] - 2 * 86400, r["end_ts"] + 40 * 86400, span=45)]
        gtnet = CCA_CHAINS[r["chain"]][2]
        p = gt(f"/networks/{gtnet}/tokens/{r['token']}/pools?page=1") or {}
        best = sorted(p.get("data") or [], key=lambda x: -float((x.get("attributes") or {}).get("reserve_in_usd") or 0))[:1]
        for b in best:
            a = b["attributes"]
            o = gt(f"/networks/{gtnet}/pools/{a['address']}/ohlcv/day?aggregate=1&limit=200&currency=usd&token={r['token']}") or {}
            for x in ((o.get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []:
                gpools.append({"auction": r["auction"], "pool": a["address"], "name": a.get("name"), "t": int(x[0]), "o": x[1], "h": x[2],
                               "l": x[3], "c": x[4], "v_usd": x[5]})
    save("uncharted_387_llama.parquet", pd.DataFrame(prow))
    save("uncharted_387_gt.parquet", pd.DataFrame(gpools))


REAL_CUR = {"ethereum": {"0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48", "0xdac17f958d2ee523a2206206994597c13d831ec7"},
            "base": {"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}, "arbitrum": {"0xaf88d065e77c8cc2239327c5edb3a432268e5831"},
            "unichain": {"0x078d782b760474a361dda0af3839290b0ef57ad6"}}


def _state(r, rpcs):
    r["isGraduated"] = call(rpcs, r["auction"], "isGraduated()")
    if r["isGraduated"] is not None and int(r["isGraduated"], 16) == 0:
        return  # not graduated: no sale happened, nothing else needed
    for fn in ("clearingPrice()", "currency()", "endBlock()", "startBlock()", "isGraduated()", "totalSupply()", "currencyRaised()",
               "floorPrice()", "totalCleared()"):
        r[fn[:-2]] = call(rpcs, r["auction"], fn)
    r["token_decimals"] = call(rpcs, r["token"], "decimals()")
    r["token_symbol"] = dec_str(call(rpcs, r["token"], "symbol()") or "0x")
    cur = "0x" + r["currency"][-40:] if r.get("currency") else None
    r["currency_addr"] = cur
    if cur and int(cur, 16) != 0:
        r["currency_decimals"] = call(rpcs, cur, "decimals()")
        r["currency_symbol"] = dec_str(call(rpcs, cur, "symbol()") or "0x")
    else:
        r["currency_decimals"], r["currency_symbol"] = hex(18), "ETH"
    if r.get("endBlock"):
        eb = int(r["endBlock"], 16)
        blk = rpc(rpcs, "eth_getBlockByNumber", [hex(eb), False]) if r.get("latest_block") and eb <= r["latest_block"] else None
        r["end_ts"] = int(blk["timestamp"], 16) if blk else None


def job_u387ccab():
    """#387 second pass: Ethereum auctions (chunked eth_getLogs) + post-auction prices only for graduated auctions in real USDC/USDT/ETH
    raising >= $10K (>= 4 ETH); tiny and fake-currency test auctions have no market to price."""
    topic = "0x" + keccak256(b"AuctionCreated(address,address,uint256,bytes)")
    rpcs = ["https://ethereum-rpc.publicnode.com", "https://eth.drpc.org", "https://rpc.ankr.com/eth"]
    if SKIP_DONE and (OUT / "uncharted_387_eth.json").exists():
        rows = json.loads((OUT / "uncharted_387_eth.json").read_text())
        print(f"  ethereum auctions from uncharted_387_eth.json (job u387eth): {len(rows)}", flush=True)
        return _u387_prices(rows)
    latest = int(rpc(rpcs, "eth_blockNumber", []), 16)
    rows, frm, step = [], 23_000_000, 50_000
    while frm <= latest:
        to = min(frm + step - 1, latest)
        lg = rpc(rpcs, "eth_getLogs", [{"fromBlock": hex(frm), "toBlock": hex(to), "address": CCA_FACTORIES, "topics": [topic]}])
        if lg is None and step > 5_000:
            step //= 2
            continue
        for x in lg or []:
            rows.append({"chain": "ethereum", "factory": x["address"], "auction": "0x" + x["topics"][1][-40:], "token": "0x" + x["topics"][2][-40:],
                         "block": int(x["blockNumber"], 16), "tx": x.get("transactionHash"), "latest_block": latest})
        frm = to + 1
    print(f"  ethereum: {len(rows)} auctions (blocks 23,000,000..{latest})", flush=True)
    for r in rows:
        _state(r, rpcs)
    save("uncharted_387_eth.json", rows)
    _u387_prices(rows)


def _u387_prices(rows):
    allr = json.loads((OUT / "uncharted_387_auctions.json").read_text()) + rows
    keep = []
    for r in allr:
        try:
            grad = r.get("isGraduated") and int(r["isGraduated"], 16) == 1
            raised = int(r["currencyRaised"], 16) / 10 ** int(r["currency_decimals"], 16) if r.get("currencyRaised") else 0
        except (TypeError, ValueError):
            continue
        cur = (r.get("currency_addr") or "").lower()
        eth = not cur or int(cur, 16) == 0
        real = eth or cur in REAL_CUR.get(r["chain"], set())
        if grad and r.get("end_ts") and real and raised >= (4 if eth else 10_000):
            r["raised"] = raised
            keep.append(r)
    print(f"  graduated, ended, real currency, >= $10K: {len(keep)}", flush=True)
    prow, gpools = [], []
    for r in keep:
        print(f"    {r['chain']} {r.get('token_symbol')} raised {r['raised']:,.1f} {r.get('currency_symbol')}", flush=True)
        k = f"{r['chain']}:{r['token']}"
        prow += [{"key": k, "t": int(x["timestamp"]), "price": float(x["price"])}
                 for x in llama_chart(k, r["end_ts"] - 2 * 86400, r["end_ts"] + 40 * 86400, span=45)]
        cur = r.get("currency_addr")
        ck = "coingecko:ethereum" if not cur or int(cur, 16) == 0 else f"{r['chain']}:{cur}"
        prow += [{"key": ck, "t": int(x["timestamp"]), "price": float(x["price"])}
                 for x in llama_chart(ck, r["end_ts"] - 2 * 86400, r["end_ts"] + 40 * 86400, span=45)]
        gtnet = CCA_CHAINS[r["chain"]][2]
        p = gt(f"/networks/{gtnet}/tokens/{r['token']}/pools?page=1") or {}
        best = sorted(p.get("data") or [], key=lambda x: -float((x.get("attributes") or {}).get("reserve_in_usd") or 0))[:1]
        for b in best:
            a = b["attributes"]
            o = gt(f"/networks/{gtnet}/pools/{a['address']}/ohlcv/day?aggregate=1&limit=200&currency=usd&token={r['token']}") or {}
            for x in ((o.get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []:
                gpools.append({"auction": r["auction"], "pool": a["address"], "name": a.get("name"), "t": int(x[0]), "o": x[1], "h": x[2],
                               "l": x[3], "c": x[4], "v_usd": x[5]})
    save("uncharted_387_keep.json", keep)
    save("uncharted_387_llama.parquet", pd.DataFrame(prow))
    save("uncharted_387_gt.parquet", pd.DataFrame(gpools))


# ---------------------------------------------------------------- #389 Stage 2a: Binance USD-M daily OHLC (every USDT perp ever listed)
def job_u389binance():
    import concurrent.futures as cf
    import io
    import xml.etree.ElementTree as ET
    import zipfile
    s3, ns = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision", "{http://s3.amazonaws.com/doc/2006-03-01/}"

    def s3_list(prefix, delimiter=True):
        keys, prefs, marker = [], [], ""
        for _ in range(60):
            u = f"{s3}?prefix={prefix}" + ("&delimiter=/" if delimiter else "") + (f"&marker={marker}" if marker else "")
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
                    root = ET.fromstring(r.read())
            except Exception as e:  # noqa: BLE001
                print(f"  list fail {prefix}: {e}", flush=True)
                break
            keys += [c.find(ns + "Key").text for c in root.findall(ns + "Contents")]
            prefs += [c.find(ns + "Prefix").text for c in root.findall(ns + "CommonPrefixes")]
            if (root.find(ns + "IsTruncated").text or "").lower() != "true":
                break
            marker = keys[-1] if keys else prefs[-1]
        return keys, prefs

    _, prefs = s3_list("data/futures/um/monthly/klines/")
    syms = sorted({p.rstrip("/").split("/")[-1] for p in prefs})
    syms = [x for x in syms if x.endswith("USDT") and "_" not in x]
    print(f"  USDT perp symbols ever listed: {len(syms)}", flush=True)

    def one(sym):
        keys, _ = s3_list(f"data/futures/um/monthly/klines/{sym}/1d/", delimiter=False)
        rows = []
        for k in sorted(k for k in keys if k.endswith(".zip")):
            mth = k.split("-1d-")[-1][:7]
            if mth > "2026-10":
                continue
            try:
                with urllib.request.urlopen(urllib.request.Request("https://data.binance.vision/" + k, headers=UA), timeout=60) as r:
                    z = zipfile.ZipFile(io.BytesIO(r.read()))
                    txt = z.read(z.namelist()[0]).decode()
            except Exception:  # noqa: BLE001
                continue
            for ln in txt.splitlines():
                f = ln.split(",")
                if not f or not f[0].strip().isdigit():
                    continue
                ts = int(f[0])
                ts = ts // 1000 if ts > 10**14 else ts
                rows.append((sym, ts // 1000, float(f[1]), float(f[2]), float(f[3]), float(f[4]), float(f[7])))
        return rows

    out, t0 = [], time.time()
    with cf.ThreadPoolExecutor(16) as ex:
        for i, r in enumerate(ex.map(one, syms)):
            out += r
            if i % 100 == 0:
                print(f"  {i}/{len(syms)} symbols, {len(out)} rows, {time.time() - t0:.0f}s", flush=True)
    d = pd.DataFrame(out, columns=["sym", "t", "o", "h", "l", "c", "qvol"])
    save("uncharted_389_binance_ohlc.parquet", d)


# ---------------------------------------------------------------- #387 Ethereum auctions via Blockscout v2 address logs
def job_u387eth():
    RPC_DEADLINE[0] = time.time() + 20 * 60  # hard cap: 20 minutes of RPC calls
    topic = "0x" + keccak256(b"AuctionCreated(address,address,uint256,bytes)")
    rpcs = ["https://eth.drpc.org", "https://rpc.flashbots.net", "https://ethereum.publicnode.com", "https://eth.llamarpc.com"]
    latest = rpc(rpcs, "eth_blockNumber", [])
    latest = int(latest, 16) if latest else None
    print(f"  ethereum latest block {latest}", flush=True)
    rows = []
    for f in CCA_FACTORIES:
        nxt = ""
        for _ in range(40):
            d = get(f"https://eth.blockscout.com/api/v2/addresses/{f}/logs" + nxt, tries=3, timeout=90)
            for it in (d or {}).get("items") or []:
                tp = [t for t in (it.get("topics") or []) if t]
                if not tp or tp[0].lower() != topic:
                    continue
                rows.append({"chain": "ethereum", "factory": f, "auction": "0x" + tp[1][-40:], "token": "0x" + tp[2][-40:],
                             "block": it.get("block_number"), "tx": it.get("transaction_hash"), "latest_block": latest})
            npp = (d or {}).get("next_page_params")
            if not npp:
                break
            nxt = "?" + urllib.parse.urlencode(npp)
            time.sleep(0.5)
    print(f"  ethereum: {len(rows)} auctions", flush=True)
    for i, r in enumerate(rows):
        _state(r, rpcs)
        if i % 10 == 0:
            print(f"    state {i}/{len(rows)}", flush=True)
    if time.time() > RPC_DEADLINE[0]:
        print("  RPC time cap reached: some auction states are missing", flush=True)
    save("uncharted_387_eth.json", rows)


# ---------------------------------------------------------------- #391 Hong Kong IPO one-lot applications
HK_TEMPLATES = {
    "aastocks": "http://www.aastocks.com/en/stocks/market/ipo/listedipo.aspx?s=3&o=0&page={p}",
    "aastocks_b": "https://www.aastocks.com/en/stocks/market/ipo/listedipo.aspx?page={p}",
    "etnet_info": "https://www.etnet.com.hk/www/eng/stocks/ci_ipo_info.php?page={p}",
}


def _html(url):
    try:
        r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
                                                 "Accept": "text/html,*/*", "Accept-Language": "en"})
        with urllib.request.urlopen(r, timeout=60) as resp:
            raw = resp.read().decode("utf-8", "replace")
            return resp.status, re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:  # noqa: BLE001
        return type(e).__name__, ""


def job_u391hkipo():
    """Hong Kong IPO result tables (raw HTML, scripts stripped), page by page until a page repeats or is empty."""
    out = {}
    for key, tmpl in HK_TEMPLATES.items():
        prev, pages = None, []
        for p in range(1, 60):
            st, h = _html(tmpl.format(p=p))
            sig = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))[:20000]
            print(f"  {key} page {p}: {st} {len(h)} bytes", flush=True)
            if st != 200 or len(h) < 2000 or sig == prev:
                break
            pages.append(h)
            prev = sig
            time.sleep(1.5)
        out[key] = pages
    save("uncharted_391_hkipo_html.json", out)


def job_u389docs():
    """#389 S2d: Hyperliquid docs pages on margining / open orders (text snippets around key words)."""
    import html as _h
    out = {}
    for u in ("https://hyperliquid.gitbook.io/hyperliquid-docs/trading/margining",
              "https://hyperliquid.gitbook.io/hyperliquid-docs/trading/order-types",
              "https://hyperliquid.gitbook.io/hyperliquid-docs/trading/contract-specifications",
              "https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/rate-limits-and-user-limits",
              "https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees"):
        st, raw = _html(u)
        txt = re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", " ", raw)))
        hits = {}
        for k in ("open order", "resting", "reserve", "initial margin", "minimum order", "order value", "1000", "insufficient"):
            hits[k] = [txt[max(0, m.start() - 300): m.start() + 300] for m in re.finditer(re.escape(k), txt, re.I)][:4]
        out[u] = {"status": st, "chars": len(txt), "hits": hits}
        print(f"  {st} {len(txt)} chars {u}", flush=True)
    save("uncharted_389_hldocs.json", out)


# ---------------------------------------------------------------- wave 3 (#392-#401), docs/PREREG_UNCHARTED_WAVE3_20261125.md
def _w3_binance():
    stop = int(pd.Timestamp("2023-01-01", tz="UTC").timestamp() * 1000)
    out = {}
    for cat in (48, 49, 161):
        items = []
        for p in range(1, 200):
            st, d = req(f"https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&pageNo={p}&pageSize=50&catalogId={cat}",
                        timeout=40)
            lst = _items((d or {}).get("data")) if isinstance(d, dict) else []
            if st != 200 or not lst:
                break
            items += [{"title": x.get("title"), "releaseDate": x.get("releaseDate"), "code": x.get("code")} for x in lst]
            if min(int(x.get("releaseDate") or 0) for x in lst) < stop:
                break
            time.sleep(0.6)
        print(f"  binance catalog {cat}: {len(items)} items", flush=True)
        out[str(cat)] = items
    save("uncharted_w3_binance_ann.json", out)


def _w3_korea(deadline, out_name="uncharted_w3_korea.parquet"):
    rows = []
    mk = get("https://api.upbit.com/v1/market/all?isDetails=false", tries=3) or []
    krw = [m["market"] for m in mk if str(m.get("market", "")).startswith("KRW-")]
    print(f"  upbit KRW markets: {len(krw)}", flush=True)
    for m in krw:
        if time.time() > deadline:
            print("  upbit: time cap reached", flush=True)
            break
        to, first = None, None
        for _ in range(15):
            u = f"https://api.upbit.com/v1/candles/days?market={m}&count=200" + (f"&to={urllib.parse.quote(to)}" if to else "")
            d = get(u, tries=2, pause=1) or []
            if not isinstance(d, list) or not d:
                break
            first = min(x["candle_date_time_utc"] for x in d)
            if len(d) < 200:
                break
            to = first.replace("T", " ")
            time.sleep(0.15)
        if first:
            rows.append({"venue": "upbit", "coin": m[4:], "first_day": first[:10]})
        time.sleep(0.12)
    tk = (get("https://api.bithumb.com/public/ticker/ALL_KRW", tries=3) or {}).get("data") or {}
    coins = [c for c in tk if c != "date"]
    print(f"  bithumb KRW coins: {len(coins)}", flush=True)
    for c in coins:
        if time.time() > deadline:
            print("  bithumb: time cap reached", flush=True)
            break
        d = (get(f"https://api.bithumb.com/public/candlestick/{c}_KRW/24h", tries=2, pause=1) or {}).get("data") or []
        if d:
            rows.append({"venue": "bithumb", "coin": c, "first_day": str(pd.Timestamp(int(min(int(x[0]) for x in d)), unit="ms").date())})
        time.sleep(0.12)
    save(out_name, pd.DataFrame(rows))


def _w3_treasury(deadline):
    tr = get("https://api.llama.fi/treasuries", tries=3) or []
    print(f"  defillama treasuries: {len(tr)}", flush=True)
    save("uncharted_w3_treasuries.json", tr)
    ids = sorted({t.get("gecko_id") for t in tr if t.get("gecko_id")})
    caps = []
    for g in ids:
        if time.time() > deadline:
            print("  coingecko market caps: time cap reached", flush=True)
            break
        d = get(f"https://api.coingecko.com/api/v3/coins/{g}/market_chart?vs_currency=usd&days=365&interval=daily", tries=3, pause=20) or {}
        caps += [{"id": g, "t": int(x[0]) // 1000, "mcap": x[1]} for x in d.get("market_caps") or []]
        time.sleep(7)
    save("uncharted_w3_mcaps.parquet", pd.DataFrame(caps))
    hist = {}
    for t in tr[:400]:
        if time.time() > deadline:
            break
        slug = t.get("slug") or t.get("name")
        if not slug or not t.get("gecko_id"):
            continue
        st, d = req(f"https://api.llama.fi/treasury/{urllib.parse.quote(str(slug))}", timeout=40)
        if st == 200 and isinstance(d, dict):
            hist[slug] = {"tokensInUsd": (d.get("tokensInUsd") or [])[-400:], "chainTvls_keys": list((d.get("chainTvls") or {}).keys())}
        elif not hist and st != 200:
            print(f"  treasury history endpoint: {st} (today's treasury only)", flush=True)
            break
        time.sleep(0.3)
    save("uncharted_w3_treasury_hist.json", hist)


def _w3_cowamm():
    pools = (get("https://yields.llama.fi/pools", tries=3) or {}).get("data") or []
    sel = [p for p in pools if re.search(r"cow", p.get("project") or "", re.I)]
    print(f"  CoW AMM pools: {len(sel)} ({sorted({p['project'] for p in sel})})", flush=True)
    rows, prow, keys = [], [], set()
    for p in sel:
        c = get(f"https://yields.llama.fi/chart/{p['pool']}", tries=2)
        rows += [{"pool": p["pool"], "ts": x.get("timestamp"), "tvlUsd": x.get("tvlUsd"), "apyBase": x.get("apyBase"), "apy": x.get("apy")}
                 for x in (c or {}).get("data") or []]
        for a in p.get("underlyingTokens") or []:
            keys.add(f"{(p.get('chain') or '').lower()}:{a.lower()}")
        time.sleep(0.25)
    for k in sorted(keys):
        prow += [{"key": k, "t": int(x["timestamp"]), "price": float(x["price"])} for x in llama_chart(k, T0_2024)]
    save("uncharted_w3_cowamm.json", sel)
    save("uncharted_w3_cowamm_charts.parquet", pd.DataFrame(rows))
    save("uncharted_w3_cowamm_prices.parquet", pd.DataFrame(prow))


LBP_FACTORIES = {"eth": ["0x751A0bC0e3f75b38e01Cf25bFCE7fF36DE1C87DE", "0x0F3e0c4218b7b0108a3643cFe9D3ec0d4F57c54e",
                         "0x4eff2d77D9fFbAeFB4b141A3e494c085b3FF4Cb5", "0x02916d8F0891309806FCb347Bf4191692cbDDcAF",
                         "0xD5584b37D1845fFeD958C2d94bC675603DdCce68", "0x6642863979e66d995717A2B836A121700595069A"],
                 "arbitrum": ["0x142B9666a0a3A30477b052962ddA81547E7029ab", "0x1802953277FD955f9a254B80Aa0582f193cF1d77",
                              "0x4BB42f71CAB7Bd13e9f958dA4351B9fa2d3A42FF", "0x8D217CB74f675B46cC2767C8cF0aAB53BE1c4818",
                              "0xF9309a99836b5F07a2440c177C049b0f0A9A2c33", "0x6b7DEd11F15D6AB9959c29cEd3Cd101D69A14c35"],
                 "base": ["0x0c6052254551EAe3ECac77B01DFcf1025418828f", "0x662112B8CB18889e81459b92CA0f894a2ef2c1B8",
                          "0x0b11209B8c5E821b18dED147583b8978c3E63911", "0x6eE18fbb1BBcC5CF700cD75ea1aef2bb21e3cB3F",
                          "0x6642863979e66d995717A2B836A121700595069A"]}
LBP_BS = {"eth": "https://eth.blockscout.com", "arbitrum": "https://arbitrum.blockscout.com", "base": "https://base.blockscout.com"}
LLAMA_CHAIN = {"eth": "ethereum", "arbitrum": "arbitrum", "base": "base"}


def _w3_lbp(deadline):
    topic = "0x" + keccak256(b"PoolCreated(address)")
    pools = []
    for net, facs in LBP_FACTORIES.items():
        for f in facs:
            nxt = ""
            for _ in range(30):
                d = get(f"{LBP_BS[net]}/api/v2/addresses/{f}/logs" + nxt, tries=3, timeout=90)
                for it in (d or {}).get("items") or []:
                    tp = [t for t in (it.get("topics") or []) if t]
                    if tp and tp[0].lower() == topic and len(tp) > 1:
                        pools.append({"net": net, "factory": f, "pool": "0x" + tp[1][-40:], "block": it.get("block_number")})
                npp = (d or {}).get("next_page_params")
                if not npp:
                    break
                nxt = "?" + urllib.parse.urlencode(npp)
                time.sleep(0.4)
    print(f"  LBP pools created: {len(pools)}", flush=True)
    pools = sorted(pools, key=lambda x: -(x["block"] or 0))
    info, ohlc, prow = [], [], []
    for p in pools:
        if time.time() > deadline:
            print("  LBP: time cap reached", flush=True)
            break
        d = gt(f"/networks/{p['net']}/pools/{p['pool']}") or {}
        a = (d.get("data") or {}).get("attributes") or {}
        rel = (d.get("data") or {}).get("relationships") or {}
        if not a:
            continue
        base = (((rel.get("base_token") or {}).get("data") or {}).get("id") or "").split("_")[-1]
        quote = (((rel.get("quote_token") or {}).get("data") or {}).get("id") or "").split("_")[-1]
        info.append({**p, "name": a.get("name"), "created": a.get("pool_created_at"), "base": base, "quote": quote,
                     "vol_24h": ((a.get("volume_usd") or {}).get("h24"))})
        o = gt(f"/networks/{p['net']}/pools/{p['pool']}/ohlcv/day?aggregate=1&limit=1000&currency=usd") or {}
        for x in ((o.get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []:
            ohlc.append({"pool": p["pool"], "t": int(x[0]), "c": x[4], "v_usd": x[5]})
    save("uncharted_w3_lbp_pools.json", info)
    save("uncharted_w3_lbp_ohlcv.parquet", pd.DataFrame(ohlc))
    od = pd.DataFrame(ohlc)
    if len(od):
        last = od[od["v_usd"] > 0].groupby("pool")["t"].max()
        for p in info:
            if p["pool"] in last.index and p.get("base"):
                t_end = int(last[p["pool"]])
                for tok in {p["base"], p["quote"]}:
                    k = f"{LLAMA_CHAIN[p['net']]}:{tok}"
                    prow += [{"pool": p["pool"], "key": k, "t": int(x["timestamp"]), "price": float(x["price"])}
                             for x in llama_chart(k, t_end - 3 * 86400, t_end + 12 * 86400, span=15)]
    save("uncharted_w3_lbp_prices.parquet", pd.DataFrame(prow))


def job_uwave3():
    t0 = time.time()
    for name, fn in (("binance", _w3_binance), ("korea", lambda: _w3_korea(time.time() + 15 * 60)),
                     ("cowamm", _w3_cowamm), ("lbp", lambda: _w3_lbp(time.time() + 35 * 60)),
                     ("treasury", lambda: _w3_treasury(time.time() + 30 * 60))):
        print(f"== wave3 {name} ({time.time() - t0:.0f}s)", flush=True)
        _safe(fn)()


# ---------------------------------------------------------------- #402-#404 (docs/PREREG_WICK_SCALE_20261125.md)
def _scale_binance_1h(deadline):
    """Hourly wick-bid fills on every Binance USDT perp, 2022-01..2026-10 (fills only are saved)."""
    import concurrent.futures as cf
    import io
    import xml.etree.ElementTree as ET
    import zipfile
    s3, ns = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision", "{http://s3.amazonaws.com/doc/2006-03-01/}"

    def s3_list(prefix, delimiter=True):
        keys, prefs, marker = [], [], ""
        for _ in range(60):
            u = f"{s3}?prefix={urllib.parse.quote(prefix)}" + ("&delimiter=/" if delimiter else "") + (f"&marker={urllib.parse.quote(marker)}" if marker else "")
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
                    root = ET.fromstring(r.read())
            except Exception:  # noqa: BLE001
                break
            keys += [c.find(ns + "Key").text for c in root.findall(ns + "Contents")]
            prefs += [c.find(ns + "Prefix").text for c in root.findall(ns + "CommonPrefixes")]
            if (root.find(ns + "IsTruncated").text or "").lower() != "true":
                break
            marker = keys[-1] if keys else prefs[-1]
        return keys, prefs

    _, prefs = s3_list("data/futures/um/monthly/klines/")
    syms = sorted({p.rstrip("/").split("/")[-1] for p in prefs})
    syms = [x for x in syms if x.endswith("USDT") and "_" not in x]
    print(f"  Binance USDT perps: {len(syms)}", flush=True)
    XS = (0.05, 0.08, 0.12)

    def one(sym):
        if time.time() > deadline:
            return [], None
        keys, _ = s3_list(f"data/futures/um/monthly/klines/{sym}/1h/", delimiter=False)
        months = sorted(k.split("-1h-")[-1][:7] for k in keys if k.endswith(".zip"))
        if not months:
            return [], None
        rows = []
        for k in sorted(k for k in keys if k.endswith(".zip")):
            mth = k.split("-1h-")[-1][:7]
            if mth < "2022-01" or mth > "2026-10":
                continue
            try:
                with urllib.request.urlopen(urllib.request.Request("https://data.binance.vision/" + urllib.parse.quote(k), headers=UA), timeout=60) as r:
                    z = zipfile.ZipFile(io.BytesIO(r.read()))
                    txt = z.read(z.namelist()[0]).decode()
            except Exception:  # noqa: BLE001
                continue
            for ln in txt.splitlines():
                f = ln.split(",")
                if f and f[0].strip().isdigit():
                    ts = int(f[0])
                    ts = ts // 1000 if ts > 10**14 else ts
                    rows.append((ts // 1000, float(f[1]), float(f[2]), float(f[3]), float(f[4]), float(f[7])))
        if not rows:
            return [], months[0]
        d = pd.DataFrame(rows, columns=["t", "o", "h", "l", "c", "qv"]).drop_duplicates("t").sort_values("t")
        d["day"] = d["t"] // 86400
        dv = d.groupby("day")["qv"].sum().shift().rename("pvol")  # previous day's USD volume
        d = d.join(dv, on="day")
        first = pd.Timestamp(months[0] + "-01", tz="UTC").timestamp()
        d = d[d["t"] >= first + 30 * 86400]
        prev = d["c"].shift()
        out = []
        for x in XS:
            lvl = prev * (1 - x)
            hit = (d["l"] <= lvl * 0.995) & prev.notna() & d["pvol"].notna()
            px = np.minimum(lvl[hit], d["o"][hit])
            ret = d["c"][hit] / px - 1 - 0.00015 - 0.00045
            size = np.minimum(1500.0, 0.01 * d["pvol"][hit])
            out += [(sym, int(t), x, float(r), float(sz)) for t, r, sz in zip(d["t"][hit], ret, size)]
        return out, months[0]

    def safe_one(sym):
        try:
            return one(sym)
        except Exception as e:  # noqa: BLE001
            print(f"  {sym}: {type(e).__name__} {str(e)[:80]}", flush=True)
            return [], None

    allf, firsts, t0 = [], {}, time.time()
    with cf.ThreadPoolExecutor(16) as ex:
        for i, (sym, (f, m0)) in enumerate(zip(syms, ex.map(safe_one, syms))):
            allf += f
            firsts[sym] = m0
            if i % 100 == 0:
                print(f"  {i}/{len(syms)} symbols, {len(allf)} fills, {time.time() - t0:.0f}s", flush=True)
    save("wickscale_binance_1h_fills.parquet", pd.DataFrame(allf, columns=["sym", "t", "x", "ret", "size"]))
    save("wickscale_binance_1h_first.json", firsts)


def _scale_hl_1h():
    meta = get(HL, {"type": "meta"}) or {}
    now = int(time.time() * 1000)
    rows = []
    for u in meta.get("universe") or []:
        c = get(HL, {"type": "candleSnapshot", "req": {"coin": u["name"], "interval": "1h", "startTime": now - 215 * 86400 * 1000, "endTime": now}}) or []
        rows += [(u["name"], int(x["t"]), float(x["o"]), float(x["h"]), float(x["l"]), float(x["c"]), float(x["v"])) for x in c]
        time.sleep(1.1)
    save("wickscale_hl_1h.parquet", pd.DataFrame(rows, columns=["coin", "t", "o", "h", "l", "c", "v"]))


def _venue_terms():
    out = {}
    for venue, urls in {"dydx": ["https://dydx.trade/terms", "https://dydx.exchange/terms"],
                        "aster": ["https://www.asterdex.com/en/terms-of-service", "https://docs.asterdex.com/about-us/terms-of-service"],
                        "lighter": ["https://lighter.xyz/terms", "https://docs.lighter.xyz/terms-of-use"],
                        "paradex": ["https://www.paradex.trade/terms-of-service", "https://docs.paradex.trade/legal/terms-of-service"],
                        "hyperliquid": ["https://app.hyperliquid.xyz/terms"]}.items():
        for u in urls:
            st, h = _html(u)
            txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))
            hits = {k: [txt[max(0, m.start() - 250): m.start() + 350] for m in re.finditer(k, txt, re.I)][:3]
                    for k in ("Malaysia", "restricted (jurisdiction|territor|countr)", "prohibited (jurisdiction|countr)", "sanction")}
            out[f"{venue}|{u}"] = {"status": st, "chars": len(txt), "hits": hits}
            print(f"  terms {venue} {st} {len(txt)} chars {u}", flush=True)
    save("wickscale_terms.json", out)


def _venue_dydx(deadline):
    mk = (get("https://indexer.dydx.trade/v4/perpetualMarkets", tries=3) or {}).get("markets") or {}
    rows = []
    for tk in mk:
        to = None
        for _ in range(30):
            if time.time() > deadline:
                break
            u = f"https://indexer.dydx.trade/v4/candles/perpetualMarkets/{tk}?resolution=1DAY&limit=100" + (f"&toISO={to}" if to else "")
            c = (get(u, tries=2) or {}).get("candles") or []
            rows += [(tk, x["startedAt"], float(x["open"]), float(x["high"]), float(x["low"]), float(x["close"]), float(x.get("usdVolume") or 0))
                     for x in c]
            if len(c) < 100:
                break
            to = min(x["startedAt"] for x in c)
            time.sleep(0.15)
    print(f"  dydx: {len(mk)} markets, {len(rows)} candles", flush=True)
    save("wickscale_dydx_1d.parquet", pd.DataFrame(rows, columns=["coin", "start", "o", "h", "l", "c", "usdvol"]))


def _venue_aster(deadline):
    info = get("https://fapi.asterdex.com/fapi/v1/exchangeInfo", tries=3) or {}
    syms = [x["symbol"] for x in info.get("symbols") or [] if x.get("contractType") == "PERPETUAL" and x["symbol"].endswith("USDT")]
    rows = []
    for sym in syms:
        if time.time() > deadline:
            break
        k = get(f"https://fapi.asterdex.com/fapi/v1/klines?symbol={sym}&interval=1d&limit=1500", tries=2) or []
        rows += [(sym, int(x[0]), float(x[1]), float(x[2]), float(x[3]), float(x[4]), float(x[7])) for x in k if isinstance(x, list)]
        time.sleep(0.2)
    print(f"  aster: {len(syms)} perps, {len(rows)} candles", flush=True)
    save("wickscale_aster_1d.parquet", pd.DataFrame(rows, columns=["coin", "t", "o", "h", "l", "c", "qvol"]))


def _venue_lighter(deadline):
    base = "https://mainnet.zklighter.elliot.ai/api/v1"
    ob = get(f"{base}/orderBooks", tries=3) or {}
    mk = [(m.get("market_id"), m.get("symbol")) for m in ob.get("order_books") or [] if m.get("market_id") is not None]
    now = int(time.time())
    rows, probe = [], {}
    for mid, sym in mk:
        if time.time() > deadline:
            break
        got = None
        for u in (f"{base}/candlesticks?market_id={mid}&resolution=1d&start_timestamp={now - 900 * 86400}&end_timestamp={now}&count_back=900",
                  f"{base}/candlesticks?market_id={mid}&resolution=1d&start_timestamp={(now - 900 * 86400) * 1000}&end_timestamp={now * 1000}&count_back=900"):
            st, d = req(u, timeout=40)
            probe.setdefault(u.split("?")[1][:40], st)
            cs = (d or {}).get("candlesticks") if isinstance(d, dict) else None
            if cs:
                got = cs
                break
        for x in got or []:
            rows.append((sym, int(x.get("timestamp") or x.get("t") or 0), float(x.get("open") or 0), float(x.get("high") or 0),
                         float(x.get("low") or 0), float(x.get("close") or 0), float(x.get("volume1") or x.get("quote_volume") or 0)))
        time.sleep(0.2)
    print(f"  lighter: {len(mk)} markets, {len(rows)} candles; probe {probe}", flush=True)
    save("wickscale_lighter_1d.parquet", pd.DataFrame(rows, columns=["coin", "t", "o", "h", "l", "c", "qvol"]))


def _venue_paradex(deadline):
    base = "https://api.prod.paradex.trade/v1"
    mk = [m["symbol"] for m in ((get(f"{base}/markets", tries=3) or {}).get("results") or []) if str(m.get("asset_kind")) == "PERP"]
    now = int(time.time() * 1000)
    rows, probe = [], {}
    for sym in mk:
        if time.time() > deadline:
            break
        st, d = req(f"{base}/markets/klines?symbol={sym}&resolution=1D&start_at={now - 1000 * 86400 * 1000}&end_at={now}", timeout=40)
        probe[st] = probe.get(st, 0) + 1
        for x in (d or {}).get("results") or [] if isinstance(d, dict) else []:
            if isinstance(x, list) and len(x) >= 6:
                rows.append((sym, int(x[0]), float(x[1]), float(x[2]), float(x[3]), float(x[4]), float(x[5])))
        time.sleep(0.25)
    print(f"  paradex: {len(mk)} perps, {len(rows)} candles; status counts {probe}", flush=True)
    save("wickscale_paradex_1d.parquet", pd.DataFrame(rows, columns=["coin", "t", "o", "h", "l", "c", "vol"]))


def job_uscale():
    import numpy as _np  # noqa: F401
    t0 = time.time()
    for name, fn in (("terms", _venue_terms), ("dydx", lambda: _venue_dydx(time.time() + 20 * 60)),
                     ("aster", lambda: _venue_aster(time.time() + 15 * 60)), ("lighter", lambda: _venue_lighter(time.time() + 10 * 60)),
                     ("paradex", lambda: _venue_paradex(time.time() + 10 * 60)), ("hl_1h", _scale_hl_1h),
                     ("binance_1h", lambda: _scale_binance_1h(time.time() + 80 * 60))):
        print(f"== uscale {name} ({time.time() - t0:.0f}s)", flush=True)
        _safe(fn)()


# ---------------------------------------------------------------- #405-#409 (docs/PREREG_FIVE_HIGH_20261125.md)
def _bn_archive_lister():
    import xml.etree.ElementTree as ET
    s3, ns = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision", "{http://s3.amazonaws.com/doc/2006-03-01/}"

    def s3_list(prefix, delimiter=True):
        keys, prefs, marker = [], [], ""
        for _ in range(60):
            u = f"{s3}?prefix={urllib.parse.quote(prefix)}" + ("&delimiter=/" if delimiter else "") + (f"&marker={urllib.parse.quote(marker)}" if marker else "")
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
                    root = ET.fromstring(r.read())
            except Exception:  # noqa: BLE001
                break
            keys += [c.find(ns + "Key").text for c in root.findall(ns + "Contents")]
            prefs += [c.find(ns + "Prefix").text for c in root.findall(ns + "CommonPrefixes")]
            if (root.find(ns + "IsTruncated").text or "").lower() != "true":
                break
            marker = keys[-1] if keys else prefs[-1]
        return keys, prefs
    return s3_list


def _bn_zip_rows(key):
    import io
    import zipfile
    try:
        with urllib.request.urlopen(urllib.request.Request("https://data.binance.vision/" + urllib.parse.quote(key), headers=UA), timeout=60) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
            txt = z.read(z.namelist()[0]).decode()
    except Exception:  # noqa: BLE001
        return []
    out = []
    for ln in txt.splitlines():
        f = ln.split(",")
        if f and f[0].strip().isdigit():
            ts = int(f[0])
            out.append([ts // 1000 if ts > 10**14 else ts] + f[1:])
    return out


def _five_bn_premium(deadline):
    import concurrent.futures as cf
    s3_list = _bn_archive_lister()
    _, prefs = s3_list("data/futures/um/monthly/premiumIndexKlines/")
    syms = sorted({p.rstrip("/").split("/")[-1] for p in prefs})
    syms = [x for x in syms if x.endswith("USDT") and "_" not in x]
    print(f"  premium-index symbols: {len(syms)}", flush=True)

    def one(sym):
        if time.time() > deadline:
            return []
        pk, _ = s3_list(f"data/futures/um/monthly/premiumIndexKlines/{sym}/1h/", delimiter=False)
        kk, _ = s3_list(f"data/futures/um/monthly/klines/{sym}/1h/", delimiter=False)
        mth = lambda k: k.split("-1h-")[-1][:7]  # noqa: E731
        pr, kr = [], []
        for k in pk:
            if k.endswith(".zip") and "2022-01" <= mth(k) <= "2026-10":
                pr += _bn_zip_rows(k)
        for k in kk:
            if k.endswith(".zip") and "2022-01" <= mth(k) <= "2026-10":
                kr += _bn_zip_rows(k)
        if not pr or not kr:
            return []
        P = pd.DataFrame([(r[0] // 1000, float(r[4])) for r in pr], columns=["t", "prem"]).drop_duplicates("t").set_index("t")
        K = pd.DataFrame([(r[0] // 1000, float(r[4]), float(r[7])) for r in kr], columns=["t", "c", "qv"]).drop_duplicates("t").set_index("t")
        d = K.join(P, how="inner").sort_index()
        d["day"] = d.index // 86400
        pvol = d.groupby("day")["qv"].sum().shift()
        d["pvol"] = d["day"].map(pvol)
        ts, c, pm, pv = d.index.to_numpy(), d["c"].to_numpy(), d["prem"].to_numpy(), d["pvol"].to_numpy()
        out = []
        for P_ in (0.005, 0.01, 0.02):
            i, n = 0, len(d)
            while i < n:
                if pm[i] <= -P_ and pv[i] == pv[i] and pv[i] > 0:
                    j = i + 1
                    while j < n and j - i < 24 and pm[j] < -0.001:
                        j += 1
                    j = min(j, n - 1)
                    if j > i:
                        out.append((sym, int(ts[i]), P_, float(c[j] / c[i] - 1 - 2 * 0.00045), float(min(1500.0, 0.01 * pv[i])), int(j - i)))
                    i = j + 1
                else:
                    i += 1
        return out

    def safe(sym):
        try:
            return one(sym)
        except Exception as e:  # noqa: BLE001
            print(f"  {sym}: {type(e).__name__} {str(e)[:60]}", flush=True)
            return []

    allt, t0 = [], time.time()
    with cf.ThreadPoolExecutor(16) as ex:
        for i, r in enumerate(ex.map(safe, syms)):
            allt += r
            if i % 100 == 0:
                print(f"  {i}/{len(syms)} symbols, {len(allt)} trades, {time.time() - t0:.0f}s", flush=True)
    save("fivehigh_bn_premium_trades.parquet", pd.DataFrame(allt, columns=["sym", "t", "P", "ret", "size", "hours"]))


def _five_hl_premium(deadline):
    meta = get(HL, {"type": "meta"}) or {}
    now = int(time.time() * 1000)
    rows = []
    for u in meta.get("universe") or []:
        if u.get("isDelisted"):
            continue
        t = now - 120 * 86400 * 1000
        while t < now and time.time() < deadline:
            f = get(HL, {"type": "fundingHistory", "coin": u["name"], "startTime": t, "endTime": now}) or []
            rows += [(u["name"], int(x["time"]), float(x["fundingRate"]), float(x.get("premium") or 0)) for x in f]
            if len(f) < 500:
                break
            t = int(f[-1]["time"]) + 1
            time.sleep(1.05)
        time.sleep(1.05)
    save("fivehigh_hl_premium.parquet", pd.DataFrame(rows, columns=["coin", "t", "rate", "premium"]))


def _five_hl_spot():
    sm = get(HL, {"type": "spotMeta"}) or {}
    toks = {t["index"]: t["name"] for t in sm.get("tokens") or []}
    pairs = [(p["name"], "/".join(toks.get(i, str(i)) for i in p.get("tokens", []))) for p in sm.get("universe") or []]
    now = int(time.time() * 1000)
    rows = []
    for name, label in pairs:
        c = get(HL, {"type": "candleSnapshot", "req": {"coin": name, "interval": "1d", "startTime": 1672531200000, "endTime": now}}) or []
        rows += [(name, label, int(x["t"]), float(x["o"]), float(x["h"]), float(x["l"]), float(x["c"]), float(x["v"])) for x in c]
        time.sleep(1.05)
    print(f"  HL spot pairs: {len(pairs)}, candles {len(rows)}", flush=True)
    save("fivehigh_hl_spot_1d.parquet", pd.DataFrame(rows, columns=["pair", "label", "t", "o", "h", "l", "c", "v"]))


def _five_venues_1h(deadline_each):
    hlm = {u["name"] for u in (get(HL, {"type": "meta"}) or {}).get("universe") or [] if not u.get("isDelisted")}
    now = int(time.time())
    rows = []
    # Aster (Binance-style): 1500 1h candles per call, two pages = ~120 days
    dl = time.time() + deadline_each
    info = get("https://fapi.asterdex.com/fapi/v1/exchangeInfo", tries=3) or {}
    for x in info.get("symbols") or []:
        sym = x["symbol"]
        coin = sym[:-4] if sym.endswith("USDT") else None
        if not coin or coin not in hlm or time.time() > dl:
            continue
        end = None
        for _ in range(2):
            k = get(f"https://fapi.asterdex.com/fapi/v1/klines?symbol={sym}&interval=1h&limit=1500" + (f"&endTime={end}" if end else ""), tries=2) or []
            rows += [("aster", coin, int(r[0]) // 1000, float(r[4])) for r in k if isinstance(r, list)]
            if len(k) < 1500:
                break
            end = int(k[0][0]) - 1
            time.sleep(0.2)
    # Lighter
    dl = time.time() + deadline_each
    base = "https://mainnet.zklighter.elliot.ai/api/v1"
    for m in (get(f"{base}/orderBooks", tries=3) or {}).get("order_books") or []:
        coin = m.get("symbol")
        if coin not in hlm or time.time() > dl:
            continue
        st, d = req(f"{base}/candlesticks?market_id={m['market_id']}&resolution=1h&start_timestamp={now - 120 * 86400}&end_timestamp={now}&count_back=2900", timeout=40)
        for x in ((d or {}).get("candlesticks") or []) if isinstance(d, dict) else []:
            t = int(x.get("timestamp") or 0)
            rows.append(("lighter", coin, t // 1000 if t > 1e12 else t, float(x.get("close") or 0)))
        time.sleep(0.2)
    # Paradex
    dl = time.time() + deadline_each
    pbase = "https://api.prod.paradex.trade/v1"
    for m in (get(f"{pbase}/markets", tries=3) or {}).get("results") or []:
        if str(m.get("asset_kind")) != "PERP":
            continue
        coin = m["symbol"].split("-")[0]
        if coin not in hlm or time.time() > dl:
            continue
        st, d = req(f"{pbase}/markets/klines?symbol={m['symbol']}&resolution=60&start_at={(now - 120 * 86400) * 1000}&end_at={now * 1000}", timeout=40)
        for x in ((d or {}).get("results") or []) if isinstance(d, dict) else []:
            if isinstance(x, list) and len(x) >= 5:
                rows.append(("paradex", coin, int(x[0]) // 1000, float(x[4])))
        time.sleep(0.25)
    # dYdX (100 candles per call): HL coins only, ~60 days
    dl = time.time() + deadline_each
    for tk in (get("https://indexer.dydx.trade/v4/perpetualMarkets", tries=3) or {}).get("markets") or {}:
        coin = tk.split("-")[0]
        if coin not in hlm or time.time() > dl:
            continue
        to = None
        for _ in range(15):
            c = (get(f"https://indexer.dydx.trade/v4/candles/perpetualMarkets/{tk}?resolution=1HOUR&limit=100" + (f"&toISO={to}" if to else ""), tries=2) or {}).get("candles") or []
            rows += [("dydx", coin, int(pd.Timestamp(x["startedAt"]).timestamp()), float(x["close"])) for x in c]
            if len(c) < 100:
                break
            to = min(x["startedAt"] for x in c)
            time.sleep(0.12)
    # Hyperliquid 1h closes for the same coins (last ~120 days)
    dl = time.time() + deadline_each
    for coin in sorted(hlm):
        if time.time() > dl:
            break
        c = get(HL, {"type": "candleSnapshot", "req": {"coin": coin, "interval": "1h", "startTime": (now - 120 * 86400) * 1000, "endTime": now * 1000}}) or []
        rows += [("hyperliquid", coin, int(x["t"]) // 1000, float(x["c"])) for x in c]
        time.sleep(1.05)
    d = pd.DataFrame(rows, columns=["venue", "coin", "t", "c"])
    print(f"  venue 1h closes: {d.groupby('venue').size().to_dict() if len(d) else {}}", flush=True)
    save("fivehigh_venues_1h.parquet", d)


def job_ufive():
    t0 = time.time()
    for name, fn in (("hl_spot", _five_hl_spot), ("venues_1h", lambda: _five_venues_1h(12 * 60)),
                     ("hl_premium", lambda: _five_hl_premium(time.time() + 30 * 60)),
                     ("bn_premium", lambda: _five_bn_premium(time.time() + 100 * 60))):
        print(f"== ufive {name} ({time.time() - t0:.0f}s)", flush=True)
        _safe(fn)()


def job_uhip3():
    """#411: daily candles for every market on every HIP-3 perp dex."""
    dexes = get(HL, {"type": "perpDexs"}) or []
    names = [d.get("name") for d in dexes if isinstance(d, dict) and d.get("name")]
    print(f"  HIP-3 dexes: {names}", flush=True)
    now = int(time.time() * 1000)
    rows = []
    for dx in names:
        m = get(HL, {"type": "meta", "dex": dx}) or {}
        for u in m.get("universe") or []:
            c = get(HL, {"type": "candleSnapshot", "req": {"coin": u["name"], "interval": "1d", "startTime": 1704067200000, "endTime": now}}) or []
            rows += [(dx, u["name"], int(x["t"]), float(x["o"]), float(x["h"]), float(x["l"]), float(x["c"]), float(x["v"])) for x in c]
            time.sleep(1.05)
    print(f"  HIP-3 candles: {len(rows)}", flush=True)
    save("fivehigh_hip3_1d.parquet", pd.DataFrame(rows, columns=["dex", "coin", "t", "o", "h", "l", "c", "v"]))


def job_uw3b():
    """Wave-3 Stage 2 data: Binance announcements (48) back to 2020; complete Upbit + Bithumb KRW first-candle dates."""
    stop = int(pd.Timestamp("2020-01-01", tz="UTC").timestamp() * 1000)
    items = []
    for p in range(1, 400):
        st, d = req(f"https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&pageNo={p}&pageSize=50&catalogId=48", timeout=40)
        lst = _items((d or {}).get("data")) if isinstance(d, dict) else []
        if st != 200 or not lst:
            break
        items += [{"title": x.get("title"), "releaseDate": x.get("releaseDate"), "code": x.get("code")} for x in lst]
        if min(int(x.get("releaseDate") or 0) for x in lst) < stop:
            break
        time.sleep(0.6)
    print(f"  binance catalog 48 back to 2020: {len(items)} items", flush=True)
    save("uncharted_w3b_binance48.json", items)
    _w3_korea(time.time() + 75 * 60, out_name="uncharted_w3b_korea.parquet")


def job_udistinct():
    """#412 Upbit daily candles (all KRW markets) and #413 DefiLlama hourly prices."""
    mk = get("https://api.upbit.com/v1/market/all?isDetails=false", tries=3) or []
    krw = [m["market"] for m in mk if str(m.get("market", "")).startswith("KRW-")]
    rows, dl = [], time.time() + 60 * 60
    for m in krw:
        if time.time() > dl:
            print("  upbit: time cap", flush=True)
            break
        to = None
        for _ in range(12):
            d = get(f"https://api.upbit.com/v1/candles/days?market={m}&count=200" + (f"&to={urllib.parse.quote(to)}" if to else ""), tries=2, pause=1) or []
            if not isinstance(d, list) or not d:
                break
            rows += [(m[4:], x["candle_date_time_utc"][:10], float(x["trade_price"]), float(x.get("candle_acc_trade_price") or 0)) for x in d]
            if len(d) < 200 or min(x["candle_date_time_utc"] for x in d) < "2019-12-01":
                break
            to = min(x["candle_date_time_utc"] for x in d).replace("T", " ")
            time.sleep(0.12)
        time.sleep(0.1)
    print(f"  upbit KRW markets {len(krw)}, candles {len(rows)}", flush=True)
    save("distinct_upbit_1d.parquet", pd.DataFrame(rows, columns=["coin", "day", "krw_close", "krw_value"]))
    ids = ["kinetic-staked-hype", "staked-hype", "hyperbeat-x-ether-fi-hype", "renzo-restaked-eth", "kelp-dao-restaked-eth", "wrapped-eeth",
           "pufeth", "ethena-staked-usde", "hyperliquid", "ethereum", "ethena-usde"]
    prow = []
    for g in ids:
        t = T0_2024
        while t < time.time():
            d = get(f"https://coins.llama.fi/chart/coingecko:{g}?start={t}&span=500&period=1h", tries=2)
            pts = (((d or {}).get("coins") or {}).get(f"coingecko:{g}") or {}).get("prices") or []
            prow += [(g, int(x["timestamp"]), float(x["price"])) for x in pts]
            t += 500 * 3600
            time.sleep(0.25)
        print(f"  llama hourly {g}: {sum(1 for r in prow if r[0] == g)} points", flush=True)
    save("distinct_llama_1h.parquet", pd.DataFrame(prow, columns=["id", "t", "price"]))


def job_unav():
    """#415: hourly DefiLlama prices for LST contract addresses (protocol-rate NAV) and their CoinGecko market prices."""
    keys = ["ethereum:0xcd5fe23c85820f7b72d0926fc9b05b43e359b7ee", "ethereum:0x9d39a5de30e57443bff2a8307a4256c8797a3497",
            "ethereum:0xd9a442856c234a39a81a089c06451ebaa4306a72", "ethereum:0xa1290d69c65a6fe4df752f95823fae25cb99e5a7",
            "coingecko:wrapped-eeth", "coingecko:ethena-staked-usde", "coingecko:pufeth", "coingecko:kelp-dao-restaked-eth",
            "coingecko:ethereum", "coingecko:ethena-usde"]
    rows = []
    for k in keys:
        t = T0_2024
        while t < time.time():
            d = get(f"https://coins.llama.fi/chart/{k}?start={t}&span=500&period=1h", tries=2)
            pts = (((d or {}).get("coins") or {}).get(k) or {}).get("prices") or []
            rows += [(k, int(x["timestamp"]), float(x["price"])) for x in pts]
            t += 500 * 3600
            time.sleep(0.25)
        print(f"  {k}: {sum(1 for r in rows if r[0] == k)} points", flush=True)
    save("distinct_nav_1h.parquet", pd.DataFrame(rows, columns=["key", "t", "price"]))


def job_udln():
    """#417: deBridge DLN fulfilled orders (public API), newest first, back to 2024-01 (time-capped)."""
    hosts = ["https://dln-api.debridge.finance", "https://stats-api.dln.trade"]
    body = {"skip": 0, "take": 100, "orderStates": ["Fulfilled", "SentUnlock", "ClaimedUnlock"], "externalCallStates": ["NoExtCall"]}
    host, probe = None, {}
    for h in hosts:
        st, d = req(h + "/api/Orders/filteredList", body, timeout=60)
        probe[h] = {"status": st, "head": (json.dumps(d)[:1500] if d is not None else None)}
        print(f"  probe {h}: {st} {(json.dumps(d)[:300] if d is not None else '')}", flush=True)
        if st == 200 and isinstance(d, dict) and (d.get("orders") or d.get("data")):
            host = h
            break
    save("solvers_dln_probe.json", probe)
    if not host:
        return
    stop = int(pd.Timestamp("2024-01-01", tz="UTC").timestamp())
    out, skip, dl = [], 0, time.time() + 150 * 60
    while time.time() < dl:
        b = dict(body, skip=skip)
        d = get(host + "/api/Orders/filteredList", b, tries=3, timeout=60) or {}
        lst = d.get("orders") or d.get("data") or []
        if not lst:
            break
        out += lst
        skip += len(lst)
        ts = [x.get("creationTimestamp") or (x.get("createdSrcEventMetadata") or {}).get("blockTimeStamp") for x in lst]
        ts = [int(t) for t in ts if isinstance(t, (int, float))]
        if ts and min(ts) < stop:
            break
        if skip % 20000 == 0:
            print(f"    {skip} orders, oldest {pd.Timestamp(min(ts), unit='s') if ts else None}", flush=True)
        time.sleep(0.3)
    print(f"  DLN orders fetched: {len(out)}", flush=True)
    import gzip
    OUT.mkdir(parents=True, exist_ok=True)
    with gzip.open(OUT / "solvers_dln_orders.json.gz", "wt") as f:
        json.dump(out, f)
    print(f"  wrote solvers_dln_orders.json.gz: {(OUT / 'solvers_dln_orders.json.gz').stat().st_size} bytes", flush=True)


def job_udln2():
    """#417 addendum: sampled blocks of DLN orders at evenly spaced offsets back to 2024 + daily prices of the major tokens."""
    import gzip
    host = "https://dln-api.debridge.finance"
    body = {"take": 100, "orderStates": ["Fulfilled", "SentUnlock", "ClaimedUnlock"], "externalCallStates": ["NoExtCall"]}
    stop = int(pd.Timestamp("2024-01-01", tz="UTC").timestamp())
    out, off, dl = [], 0, time.time() + 170 * 60
    while time.time() < dl:
        blk = []
        for k in range(20):
            d = get(host + "/api/Orders/filteredList", dict(body, skip=off + 100 * k), tries=3, timeout=90) or {}
            lst = d.get("orders") or []
            if not lst:
                break
            blk += lst
            time.sleep(0.25)
        if not blk:
            print(f"  offset {off}: empty -> end", flush=True)
            break
        for x in blk:
            x["_offset"] = off
        out += blk
        oldest = min(int(x.get("creationTimestamp") or 0) for x in blk)
        print(f"  offset {off}: {len(blk)} orders, oldest {pd.Timestamp(oldest, unit='s')}", flush=True)
        if oldest < stop:
            break
        off += 25000
    OUT.mkdir(parents=True, exist_ok=True)
    with gzip.open(OUT / "solvers_dln_sample.json.gz", "wt") as f:
        json.dump(out, f)
    print(f"  sampled orders: {len(out)}", flush=True)
    prow = []
    for g in ("ethereum", "binancecoin", "solana", "bitcoin", "matic-network", "polygon-ecosystem-token", "avalanche-2"):
        prow += [{"id": g, "t": int(x["timestamp"]), "price": float(x["price"])}
                 for x in llama_chart(f"coingecko:{g}", int(pd.Timestamp("2023-12-15", tz="UTC").timestamp()))]
    save("solvers_dln_prices.parquet", pd.DataFrame(prow))


def job_urates():
    """#421 re-fetch: daily on-chain LST rates only."""
    job_ubatcha(rates_only=True)


def job_ubatcha(rates_only=False):
    """Batch A data: #419 Deribit DVOL + Derive terms; #420 dYdX reward/fee probes; #421 on-chain LST rates (archive eth_call)."""
    out = {}
    if rates_only:
        return _ubatcha_rates()
    # 419
    for cur in ("BTC", "ETH"):
        rows, t = [], int(pd.Timestamp("2021-03-01", tz="UTC").timestamp() * 1000)
        end = int(time.time() * 1000)
        while t < end:
            d = get(f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency={cur}&start_timestamp={t}"
                    f"&end_timestamp={min(end, t + 900 * 86400000)}&resolution=1D", tries=3) or {}
            data = ((d.get("result") or {}).get("data")) or []
            rows += data
            t += 900 * 86400000
            time.sleep(0.5)
        out[f"dvol_{cur}"] = rows
        print(f"  DVOL {cur}: {len(rows)} days", flush=True)
    out["derive_terms"] = {}
    for u in ("https://www.derive.xyz/terms-of-use", "https://docs.derive.xyz/docs/terms-of-use", "https://www.derive.xyz/terms"):
        st, h = _html(u)
        txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))
        out["derive_terms"][u] = {"status": st, "chars": len(txt), "Malaysia": [txt[max(0, m.start() - 300): m.start() + 300] for m in re.finditer("Malaysia", txt)][:3],
                                  "restricted": [txt[max(0, m.start() - 200): m.start() + 500] for m in re.finditer(r"[Rr]estricted (Jurisdiction|Territor|Countr)", txt)][:3]}
        print(f"  derive terms {st} {len(txt)} chars {u}", flush=True)
    # 420 probes
    out["dydx_probe"] = {}
    for u in ("https://indexer.dydx.trade/v4/historicalTradingRewardAggregations/dydx1qqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqq?period=MONTHLY",
              "https://indexer.dydx.trade/v4/perpetualMarkets", "https://api.llama.fi/summary/fees/dydx-v4?dataType=dailyFees",
              "https://api.llama.fi/summary/derivatives/dydx-v4", "https://api.llama.fi/summary/fees/dydx?dataType=dailyFees"):
        st, d = req(u, timeout=40)
        out["dydx_probe"][u] = {"status": st, "head": (json.dumps(d)[:2000] if d is not None else None)}
        print(f"  dydx probe {st} {u[:90]}", flush=True)
    save("batcha_raw.json", out)
    _ubatcha_rates()


def _ubatcha_rates():
    # 421 on-chain rates
    calls = {"weETH": ("0xcd5fe23c85820f7b72d0926fc9b05b43e359b7ee", "0x679aefce"),
             "sUSDe": ("0x9d39a5de30e57443bff2a8307a4256c8797a3497", "0x07a2d13a" + hex(10**18)[2:].rjust(64, "0")),
             "pufETH": ("0xd9a442856c234a39a81a089c06451ebaa4306a72", "0x07a2d13a" + hex(10**18)[2:].rjust(64, "0")),
             "rsETH": ("0x349a73444b1a310bae67ef67973022020d70020d", "0xb4b46434")}
    rpcs = ["https://eth.blockscout.com/api/eth-rpc", "https://eth.drpc.org", "https://ethereum-rpc.publicnode.com", "https://eth.llamarpc.com",
            "https://rpc.mevblocker.io", "https://eth.merkle.io", "https://1rpc.io/eth"]
    rows, ok_rpc, dl = [], None, time.time() + 150 * 60
    day = pd.Timestamp("2024-01-01", tz="UTC")
    while day < pd.Timestamp.now(tz="UTC") and time.time() < dl:
        ts = int((day + pd.Timedelta(hours=23, minutes=59)).timestamp())
        # estimated block from a known anchor (block 18,915,996 = 2024-01-01 23:59 UTC; 12-second slots): no per-day lookup
        blk = 18915996 + int((ts - int(pd.Timestamp("2024-01-01 23:59", tz="UTC").timestamp())) / 12)
        if blk:
            for name, (to, data) in calls.items():
                val = None
                for u in ([ok_rpc] if ok_rpc else []) + [r for r in rpcs if r != ok_rpc]:
                    d = get(u, {"jsonrpc": "2.0", "id": 1, "method": "eth_call", "params": [{"to": to, "data": data}, hex(int(blk))]}, tries=1, timeout=30)
                    if d and isinstance(d.get("result"), str) and len(d["result"]) >= 66:
                        val, ok_rpc = int(d["result"][:66], 16) / 1e18, u
                        break
                rows.append({"day": str(day.date()), "token": name, "block": int(blk), "rate": val})
        if day.day == 1:
            print(f"  rates {day.date()}: rpc {ok_rpc}, last {rows[-4:] if rows else None}", flush=True)
        day += pd.Timedelta(days=1)
    save("batcha_rates.parquet", pd.DataFrame(rows))


def job_ubatchb():
    """Batch B data: DefiLlama yield pools/charts for perp-DEX vaults, Liquity v2, HyperLend/HypurrFi; Orderly daily klines."""
    pools = (get("https://yields.llama.fi/pools", tries=3) or {}).get("data") or []
    pat = re.compile(r"lighter|edgex|grvt|aster|paradex|dydx|ostium|avantis|drift|gmx|liquity-v2|hyperlend|hypurrfi", re.I)
    sel = [p for p in pools if pat.search(p.get("project") or "")]
    print(f"  matching yield pools: {len(sel)} ({sorted({p['project'] for p in sel})})", flush=True)
    rows = []
    for p in sel:
        c = get(f"https://yields.llama.fi/chart/{p['pool']}", tries=2)
        rows += [{"pool": p["pool"], "ts": x.get("timestamp"), "tvlUsd": x.get("tvlUsd"), "apy": x.get("apy"), "apyBase": x.get("apyBase")}
                 for x in (c or {}).get("data") or []]
        time.sleep(0.25)
    save("batchb_pools.json", sel)
    save("batchb_charts.parquet", pd.DataFrame(rows))
    base = "https://api-evm.orderly.org"
    info = get(f"{base}/v1/public/info", tries=3) or {}
    syms = [r["symbol"] for r in ((info.get("data") or {}).get("rows") or []) if str(r.get("symbol", "")).startswith("PERP_")]
    print(f"  Orderly perps: {len(syms)}", flush=True)
    krow, now = [], int(time.time())
    for sym in syms:
        d = get(f"{base}/v1/tv/history?symbol={sym}&resolution=1D&from={now - 1100 * 86400}&to={now}", tries=2) or {}
        for t, o, h, l, c, v in zip(d.get("t") or [], d.get("o") or [], d.get("h") or [], d.get("l") or [], d.get("c") or [], d.get("v") or []):
            krow.append((sym, int(t), float(o), float(h), float(l), float(c), float(v)))
        time.sleep(0.2)
    print(f"  Orderly daily candles: {len(krow)}", flush=True)
    save("batchb_orderly_1d.parquet", pd.DataFrame(krow, columns=["coin", "t", "o", "h", "l", "c", "v"]))


def job_ubatchc():
    """Batch C data: hourly stablecoin prices 2020-26 (DefiLlama), Binance maintenance announcements, BTC/ETH 1h klines."""
    ids = ["usd-coin", "tether", "first-digital-usd", "paypal-usd", "true-usd", "binance-usd", "paxos-standard", "dai", "ethena-usde", "frax",
           "crvusd", "gho", "liquity-usd", "usdd", "usual-usd", "usds"]
    rows = []
    for g in ids:
        t = int(pd.Timestamp("2020-01-01", tz="UTC").timestamp())
        while t < time.time():
            d = get(f"https://coins.llama.fi/chart/coingecko:{g}?start={t}&span=500&period=1h", tries=2)
            rows += [(g, int(x["timestamp"]), float(x["price"])) for x in (((d or {}).get("coins") or {}).get(f"coingecko:{g}") or {}).get("prices") or []]
            t += 500 * 3600
            time.sleep(0.2)
        print(f"  {g}: {sum(1 for r in rows if r[0] == g)} hourly points", flush=True)
    save("batchc_stables_1h.parquet", pd.DataFrame(rows, columns=["id", "t", "price"]))
    out = {}
    for cat in (157, 49):
        items = []
        for p in range(1, 120):
            st, d = req(f"https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&pageNo={p}&pageSize=50&catalogId={cat}", timeout=40)
            lst = _items((d or {}).get("data")) if isinstance(d, dict) else []
            if st != 200 or not lst:
                break
            items += [{"title": x.get("title"), "releaseDate": x.get("releaseDate"), "code": x.get("code")} for x in lst]
            if min(int(x.get("releaseDate") or 0) for x in lst) < int(pd.Timestamp("2023-01-01", tz="UTC").timestamp() * 1000):
                break
            time.sleep(0.5)
        out[str(cat)] = items
        print(f"  binance catalog {cat}: {len(items)}", flush=True)
    save("batchc_binance_ann.json", out)
    import io
    import zipfile
    k = []
    for sym in ("BTCUSDT", "ETHUSDT"):
        for y in range(2020, 2027):
            for m in range(1, 13):
                mth = f"{y}-{m:02d}"
                if mth > "2026-10":
                    continue
                try:
                    with urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/futures/um/monthly/klines/{sym}/1h/{sym}-1h-{mth}.zip", headers=UA), timeout=60) as r:
                        z = zipfile.ZipFile(io.BytesIO(r.read()))
                        for ln in z.read(z.namelist()[0]).decode().splitlines():
                            f = ln.split(",")
                            if f and f[0].isdigit():
                                ts = int(f[0])
                                k.append((sym, (ts // 1000 if ts > 10**14 else ts) // 1000, float(f[4])))
                except Exception:  # noqa: BLE001
                    pass
        print(f"  {sym} 1h rows: {sum(1 for x in k if x[0] == sym)}", flush=True)
    save("batchc_btceth_1h.parquet", pd.DataFrame(k, columns=["sym", "t", "c"]))


def job_ubatchc2():
    """Batch C extension: Binance 8-hourly funding BTCUSDT/ETHUSDT (archive) first, then Coinbase daily BTC/ETH.
    Re-written 2026-11-26 after the first run hung >2h: each part is saved on its own and has a hard wall-clock cap (SIGALRM)."""
    import io
    import signal
    import zipfile

    class Cap(Exception):
        pass

    def _alarm(*_):
        raise Cap()

    signal.signal(signal.SIGALRM, _alarm)
    fr = []
    for sym in ("BTCUSDT", "ETHUSDT"):
        for y in range(2020, 2027):
            for m in range(1, 13):
                mth = f"{y}-{m:02d}"
                if mth > "2026-10":
                    continue
                signal.alarm(90)
                try:
                    with urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/futures/um/monthly/fundingRate/{sym}/{sym}-fundingRate-{mth}.zip", headers=UA), timeout=30) as r:
                        z = zipfile.ZipFile(io.BytesIO(r.read()))
                        for ln in z.read(z.namelist()[0]).decode().splitlines():
                            f = ln.split(",")
                            if f and f[0].strip().isdigit():
                                ts = int(f[0])
                                fr.append((sym, (ts // 1000 if ts > 10**14 else ts) // 1000, float(f[-1])))
                except (Exception, Cap):  # noqa: BLE001
                    print(f"  miss {sym} {mth}", flush=True)
                finally:
                    signal.alarm(0)
        print(f"  funding events {sym}: {sum(1 for x in fr if x[0] == sym)}", flush=True)
    save("batchc_funding8h.parquet", pd.DataFrame(fr, columns=["sym", "t", "rate"]))
    rows = []
    for prod in ("BTC-USD", "ETH-USD"):
        t = pd.Timestamp("2020-01-01", tz="UTC")
        while t < pd.Timestamp.now(tz="UTC"):
            e = min(t + pd.Timedelta(days=290), pd.Timestamp.now(tz="UTC"))
            signal.alarm(60)
            try:
                d = get(f"https://api.exchange.coinbase.com/products/{prod}/candles?granularity=86400&start={t.isoformat()}&end={e.isoformat()}", tries=2, timeout=20) or []
            except Cap:
                print(f"  coinbase cap hit {prod} {t.date()}", flush=True)
                d = []
            finally:
                signal.alarm(0)
            rows += [(prod, int(x[0]), float(x[4])) for x in d if isinstance(x, list)]
            t = e
            time.sleep(0.4)
        print(f"  coinbase {prod}: {sum(1 for r in rows if r[0] == prod)} days", flush=True)
    save("batchc_coinbase_1d.parquet", pd.DataFrame(rows, columns=["prod", "t", "c"]))


ALTS_D = ["BTC", "ETH", "SOL", "XRP", "DOGE", "ADA", "AVAX", "LINK", "DOT", "LTC", "BCH", "TRX", "MATIC", "ATOM", "NEAR", "FIL", "ETC",
          "UNI", "AAVE", "XLM", "ALGO", "SAND", "MANA", "AXS", "GALA", "FTM", "CRV", "SUSHI", "1INCH", "COMP", "SNX", "MKR", "YFI", "RUNE",
          "EGLD", "THETA", "ICP", "KSM", "ZEC", "DASH"]
EPOCH_D = ["CRV", "CVX", "BAL", "PENDLE", "AERO", "VELODROME", "THE", "BTC"]


def _bn_month(kind, sym, mth):
    """One Binance USD-M archive month: kind 'k1h' -> [(t, close)], 'fund' -> [(t, rate)]. Hard 60 s wall cap via the socket timeout."""
    import io
    import zipfile
    url = (f"https://data.binance.vision/data/futures/um/monthly/klines/{sym}/1h/{sym}-1h-{mth}.zip" if kind == "k1h"
           else f"https://data.binance.vision/data/futures/um/monthly/fundingRate/{sym}/{sym}-fundingRate-{mth}.zip")
    out = []
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            z = zipfile.ZipFile(io.BytesIO(r.read()))
            for ln in z.read(z.namelist()[0]).decode().splitlines():
                f = ln.split(",")
                if f and f[0].strip().isdigit():
                    ts = int(f[0])
                    ts = (ts // 1000 if ts > 10**14 else ts) // 1000
                    out.append((ts, float(f[4]) if kind == "k1h" else float(f[-1])))
    except Exception:  # noqa: BLE001
        pass
    return out


def _bn_many(kind, syms, name):
    from concurrent.futures import ThreadPoolExecutor
    tasks = [(s, f"{y}-{m:02d}") for s in syms for y in range(2020, 2027) for m in range(1, 13) if f"{y}-{m:02d}" <= "2026-10"]
    rows = []
    with ThreadPoolExecutor(8) as ex:
        for (s, mth), res in zip(tasks, ex.map(lambda a: _bn_month(kind, a[0], a[1]), tasks)):
            rows += [(s, t, v) for t, v in res]
    df = pd.DataFrame(rows, columns=["sym", "t", "close" if kind == "k1h" else "rate"])
    print(f"  {name}: " + ", ".join(f"{s} {n}" for s, n in df.groupby("sym").size().items()), flush=True)
    save(name, df)


def job_ubatchd():
    """Batch D (docs/PREREG_BATCH_D_20261126.md): FRED CMT yields + Treasury auctions (#446); Binance 1h + funding for ve-epoch
    tokens (#445) and for 40 alts (#440 alt variant). Each part saved on its own."""
    import io
    fred = []
    for sid in ("DGS2", "DGS3", "DGS5", "DGS7", "DGS10", "DGS20", "DGS30"):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}", headers=UA), timeout=60) as r:
                d = pd.read_csv(io.StringIO(r.read().decode()))
            d.columns = ["date", "y"]
            d["y"] = pd.to_numeric(d["y"], errors="coerce")
            d["sid"] = sid
            fred.append(d.dropna())
            print(f"  fred {sid}: {len(d)}", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"  fred {sid} FAIL {e}", flush=True)
    if fred:
        save("batchd_fred_cmt.parquet", pd.concat(fred, ignore_index=True))
    auc, page = [], 1
    while page < 40:
        d = get("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query"
                f"?filter=auction_date:gte:2008-06-01&page[size]=1000&page[number]={page}", tries=3, timeout=60)
        lst = (d or {}).get("data") or []
        auc += lst
        if len(lst) < 1000:
            break
        page += 1
    print(f"  treasury auctions: {len(auc)}", flush=True)
    if auc:
        save("batchd_auctions.parquet", pd.DataFrame(auc).astype(str))
    _bn_many("k1h", [f"{s}USDT" for s in EPOCH_D], "batchd_epoch_1h.parquet")
    _bn_many("fund", [f"{s}USDT" for s in EPOCH_D], "batchd_epoch_funding.parquet")
    _bn_many("k1h", [f"{s}USDT" for s in ALTS_D], "batchd_alts_1h.parquet")
    _bn_many("fund", [f"{s}USDT" for s in ALTS_D], "batchd_alts_funding.parquet")


def job_ucb442():
    """#442 data only: Coinbase daily candles BTC-USD/ETH-USD with unix-second windows (the ISO '+00:00' form of ubatchc2 hung)."""
    rows = []
    for prod in ("BTC-USD", "ETH-USD"):
        t = int(pd.Timestamp("2020-01-01", tz="UTC").timestamp())
        while t < time.time():
            c = get(f"https://api.exchange.coinbase.com/products/{prod}/candles?granularity=86400&start={t}&end={t + 299 * 86400}", tries=2, timeout=20)
            rows += [(prod, int(x[0]), float(x[4])) for x in (c or []) if isinstance(x, list)]
            t += 299 * 86400
            time.sleep(0.4)
        print(f"  coinbase {prod}: {sum(1 for r in rows if r[0] == prod)} days", flush=True)
    save("batchc_coinbase_1d.parquet", pd.DataFrame(rows, columns=["prod", "t", "c"]))


def job_upendle():
    """#447 (docs/PREREG_BATCH_E_20261126.md): all Pendle markets expiring >= 2024-03-01, daily history; underlying daily USD prices."""
    chainmap = {1: "ethereum", 42161: "arbitrum", 8453: "base", 56: "bsc", 146: "sonic", 999: "hyperliquid", 9745: "plasma",
                5000: "mantle", 80094: "berachain", 10: "optimism"}
    chains = (get("https://api-v2.pendle.finance/core/v1/chains", timeout=30) or {}).get("chainIds", []) or list(chainmap)
    mk = []
    for cid in chains:
        for kind in ("active", "inactive"):
            for m in (get(f"https://api-v2.pendle.finance/core/v1/{cid}/markets/{kind}", timeout=30) or {}).get("markets", []):
                if pd.Timestamp(m["expiry"]) >= pd.Timestamp("2024-03-01", tz="UTC"):
                    mk.append({"chain": cid, "kind": kind, "name": m.get("name"), "address": m["address"], "expiry": m["expiry"],
                               "underlying": m.get("underlyingAsset"), "pt": m.get("pt")})
    print(f"  pendle markets expiring >= 2024-03: {len(mk)}", flush=True)
    save("batche_pendle_markets.parquet", pd.DataFrame(mk).astype(str))
    rows, t0 = [], time.time()
    for i, m in enumerate(mk):
        if time.time() - t0 > 3 * 3600:
            print("  history time cap hit", flush=True)
            break
        d = None
        for u in (f"https://api-v2.pendle.finance/core/v2/{m['chain']}/markets/{m['address']}/historical-data?time_frame=day",
                  f"https://api-v2.pendle.finance/core/v1/{m['chain']}/markets/{m['address']}/historical-data?time_frame=day"):
            d = get(u, tries=2, timeout=30)
            if d:
                break
        if not d:
            continue
        res = d.get("results") if isinstance(d, dict) else d
        keys = ("timestamp", "impliedApy", "underlyingApy", "tvl", "ptPrice", "liquidity")
        if isinstance(res, list):
            for r in res:
                rows.append({"address": m["address"], **{k: r.get(k) for k in keys}})
        elif isinstance(d, dict) and "timestamp" in d:
            n = len(d["timestamp"])
            for j in range(n):
                rows.append({"address": m["address"], **{k: (d[k][j] if isinstance(d.get(k), list) and len(d[k]) == n else None) for k in keys}})
        if i % 100 == 0:
            print(f"  history {i}/{len(mk)} rows {len(rows)}", flush=True)
        time.sleep(0.25)
    h = pd.DataFrame(rows)
    for c in ("impliedApy", "underlyingApy", "tvl", "ptPrice", "liquidity"):
        if c in h:
            h[c] = pd.to_numeric(h[c], errors="coerce")
    h["timestamp"] = h["timestamp"].astype(str)
    save("batche_pendle_history.parquet", h)
    px, seen = [], set()
    for m in mk:
        slug, ua = chainmap.get(int(m["chain"])), str(m.get("underlying") or "")
        addr = ua.split("-")[-1] if "-" in ua else ua
        if not slug or not addr.startswith("0x") or (slug, addr) in seen:
            continue
        seen.add((slug, addr))
        t = int(pd.Timestamp("2024-01-01", tz="UTC").timestamp())
        while t < time.time():
            d = get(f"https://coins.llama.fi/chart/{slug}:{addr}?start={t}&span=500&period=1d", tries=2, timeout=30)
            px += [(slug, addr, int(x["timestamp"]), float(x["price"])) for x in (((d or {}).get("coins") or {}).get(f"{slug}:{addr}") or {}).get("prices") or []]
            t += 500 * 86400
            time.sleep(0.15)
    print(f"  underlying price points: {len(px)} for {len(seen)} assets", flush=True)
    save("batche_underlying_1d.parquet", pd.DataFrame(px, columns=["chain_slug", "underlying", "t", "price"]))


BROWSER = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
           "Accept": "text/html,application/json,*/*"}


def _raw_get(url, timeout=40, headers=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={**BROWSER, **(headers or {})}), timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception:  # noqa: BLE001
        return None, b""


def job_ubatchf():
    """Batch F (#448, #449): DefiLlama total stablecoin supply; Farside BTC/ETH ETF flow tables (raw HTML)."""
    d = get("https://stablecoins.llama.fi/stablecoincharts/all", tries=3, timeout=60) or []
    rows = [(int(x["date"]), float(((x.get("totalCirculatingUSD") or {}).get("peggedUSD")) or 0)) for x in d if isinstance(x, dict)]
    print(f"  stablecoin supply days: {len(rows)}", flush=True)
    save("batchf_stable_supply.parquet", pd.DataFrame(rows, columns=["t", "supply"]))
    for name, url in (("btc", "https://farside.co.uk/bitcoin-etf-flow-all-data/"), ("eth", "https://farside.co.uk/ethereum-etf-flow-all-data/")):
        st, raw = _raw_get(url, timeout=60)
        print(f"  farside {name}: HTTP {st}, {len(raw)} bytes", flush=True)
        if raw:
            OUT.mkdir(parents=True, exist_ok=True)
            (OUT / f"batchf_farside_{name}.html").write_bytes(raw)


def job_ubatchf2():
    """Batch F #453: Dukascopy USDJPY ticks, hours 00 and 01 UTC, every weekday 2012-01..2026-10 -> per-day mids at 00:00, 00:55, 02:00."""
    import lzma
    import struct
    from concurrent.futures import ThreadPoolExecutor

    def hour(day, h):
        st, raw = _raw_get(f"https://datafeed.dukascopy.com/datafeed/USDJPY/{day.year}/{day.month - 1:02d}/{day.day:02d}/{h:02d}h_ticks.bi5", timeout=30)
        if st != 200 or not raw:
            return []
        try:
            b = lzma.decompress(raw)
        except Exception:  # noqa: BLE001
            return []
        out = []
        for i in range(0, len(b) - 19, 20):
            ms, ask, bid, _, _ = struct.unpack(">IIIff", b[i:i + 20])
            out.append((h * 3600 + ms / 1000.0, (ask + bid) / 2 / 1000.0))
        return out

    def one(day):
        ticks = hour(day, 0) + hour(day, 1)
        if not ticks:
            return None
        first = next((p for s, p in ticks if s >= 0), None)
        at55 = [p for s, p in ticks if s < 55 * 60]
        end = [p for s, p in ticks if s < 7200]
        return (day.strftime("%Y-%m-%d"), first, at55[-1] if at55 else None, end[-1] if end else None, len(ticks))

    days = [d for d in pd.date_range("2012-01-02", "2026-10-30", freq="D") if d.weekday() < 5]
    with ThreadPoolExecutor(8) as ex:
        res = [r for r in ex.map(one, days) if r]
    print(f"  dukascopy USDJPY days with ticks: {len(res)} of {len(days)}", flush=True)
    save("batchf_usdjpy_fix.parquet", pd.DataFrame(res, columns=["day", "p0000", "p0055", "p0200", "nticks"]))


def job_ubatchf3():
    """Batch F #454: Nasdaq IPO calendar (priced) 2015-09..2026-05 and Yahoo daily closes for each ticker and IWM."""
    ipos = []
    for m in pd.period_range("2015-09", "2026-05", freq="M"):
        st, raw = _raw_get(f"https://api.nasdaq.com/api/ipo/calendar?date={m}", timeout=40, headers={"Accept": "application/json"})
        try:
            d = json.loads(raw.decode()) if raw else {}
        except Exception:  # noqa: BLE001
            d = {}
        rows = ((((d or {}).get("data") or {}).get("priced") or {}).get("rows")) or []
        ipos += [{**r, "month": str(m)} for r in rows]
        time.sleep(0.4)
    print(f"  nasdaq priced IPO rows: {len(ipos)}", flush=True)
    if not ipos:
        return
    ip = pd.DataFrame(ipos).astype(str)
    save("batchf_ipos.parquet", ip)
    syms = sorted(set(ip.get("proposedTickerSymbol", pd.Series(dtype=str)).dropna()) | {"IWM"})
    px, t0 = [], time.time()
    for i, sym in enumerate(syms):
        if time.time() - t0 > 2.5 * 3600:
            print("  yahoo time cap hit", flush=True)
            break
        st, raw = _raw_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1=1441065600&period2=1793491200&interval=1d", timeout=30)
        try:
            r = json.loads(raw.decode())["chart"]["result"][0]
            ts, cl = r["timestamp"], r["indicators"]["quote"][0]["close"]
            px += [(sym, int(a), float(b)) for a, b in zip(ts, cl) if b is not None]
        except Exception:  # noqa: BLE001
            pass
        if i % 200 == 0:
            print(f"  yahoo {i}/{len(syms)} rows {len(px)} (last HTTP {st})", flush=True)
        time.sleep(0.35)
    save("batchf_ipo_px.parquet", pd.DataFrame(px, columns=["sym", "t", "c"]))


def job_ubatchg():
    """Batch G (docs/PREREG_BATCH_G_20261126.md): BTC daily (DefiLlama), difficulty, Yahoo SPY, FRED DEXJPUS, USDT supply by day,
    Dukascopy EURUSD ticks on month-end days (hours 12-16 UTC)."""
    import io
    import lzma
    import struct
    rows, t = [], int(pd.Timestamp("2013-06-01", tz="UTC").timestamp())
    while t < time.time():
        d = get(f"https://coins.llama.fi/chart/coingecko:bitcoin?start={t}&span=500&period=1d", tries=2, timeout=30)
        rows += [(int(x["timestamp"]), float(x["price"])) for x in (((d or {}).get("coins") or {}).get("coingecko:bitcoin") or {}).get("prices") or []]
        t += 500 * 86400
        time.sleep(0.2)
    print(f"  btc daily: {len(rows)}", flush=True)
    save("batchg_btc_1d.parquet", pd.DataFrame(rows, columns=["t", "c"]))
    st, raw = _raw_get("https://api.blockchain.info/charts/difficulty?timespan=all&format=json&sampled=false", timeout=60)
    try:
        v = json.loads(raw.decode()).get("values", [])
        save("batchg_difficulty.parquet", pd.DataFrame([(int(x["x"]), float(x["y"])) for x in v], columns=["t", "difficulty"]))
    except Exception as e:  # noqa: BLE001
        print(f"  difficulty FAIL HTTP {st} {e}", flush=True)
    px = []
    for sym in ("SPY", "QQQ", "IWM", "EFA"):
        st, raw = _raw_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1=946684800&period2=1793491200&interval=1d&events=div,split", timeout=40)
        try:
            r = json.loads(raw.decode())["chart"]["result"][0]
            adj = r["indicators"].get("adjclose", [{}])[0].get("adjclose") or r["indicators"]["quote"][0]["close"]
            px += [(sym, int(a), float(b)) for a, b in zip(r["timestamp"], adj) if b is not None]
        except Exception as e:  # noqa: BLE001
            print(f"  yahoo {sym} FAIL HTTP {st} {e}", flush=True)
        time.sleep(1)
    print(f"  yahoo rows {len(px)}", flush=True)
    save("batchg_etf_1d.parquet", pd.DataFrame(px, columns=["sym", "t", "adj"]))
    try:
        with urllib.request.urlopen(urllib.request.Request("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXJPUS", headers=UA), timeout=60) as r:
            f = pd.read_csv(io.StringIO(r.read().decode()))
        f.columns = ["date", "rate"]
        f["rate"] = pd.to_numeric(f["rate"], errors="coerce")
        save("batchg_dexjpus.parquet", f.dropna())
    except Exception as e:  # noqa: BLE001
        print(f"  fred DEXJPUS FAIL {e}", flush=True)
    d = get("https://stablecoins.llama.fi/stablecoin/1", tries=2, timeout=60) or {}
    tok = d.get("tokens") or []
    save("batchg_usdt_supply.parquet", pd.DataFrame([(int(x["date"]), float((x.get("circulating") or {}).get("peggedUSD") or 0)) for x in tok], columns=["t", "supply"]))
    print(f"  usdt supply days: {len(tok)}", flush=True)
    out = []
    days = []
    for m in pd.period_range("2012-01", "2026-10", freq="M"):
        dd = m.to_timestamp(how="end").normalize()
        while dd.weekday() >= 5:
            dd -= pd.Timedelta(days=1)
        days.append(dd)
    for dd in days:
        for h in (12, 13, 14, 15, 16):
            st, raw = _raw_get(f"https://datafeed.dukascopy.com/datafeed/EURUSD/{dd.year}/{dd.month - 1:02d}/{dd.day:02d}/{h:02d}h_ticks.bi5", timeout=30)
            if st != 200 or not raw:
                continue
            try:
                b = lzma.decompress(raw)
            except Exception:  # noqa: BLE001
                continue
            for i in range(0, len(b) - 19, 20 * 50):  # every 50th tick is enough for minute-level marks
                ms, ask, bid, _, _ = struct.unpack(">IIIff", b[i:i + 20])
                out.append((dd.strftime("%Y-%m-%d"), h * 3600 + ms / 1000.0, (ask + bid) / 2 / 100000.0))
    print(f"  dukascopy EURUSD month-end ticks kept: {len(out)}", flush=True)
    save("batchg_eurusd_monthend.parquet", pd.DataFrame(out, columns=["day", "sec", "mid"]))


def job_ubatchh():
    """Batch H (docs/PREREG_BATCH_H_20261126.md): Yahoo daily open/close/adjclose for TSLA NVDA MSTR COIN PLTR SMCI AMD MTUM SPY ^N225."""
    px = []
    for sym in ("TSLA", "NVDA", "MSTR", "COIN", "PLTR", "SMCI", "AMD", "MTUM", "SPY", "^N225"):
        q = urllib.parse.quote(sym)
        st, raw = _raw_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{q}?period1=946684800&period2=1793491200&interval=1d&events=div,split", timeout=40)
        try:
            r = json.loads(raw.decode())["chart"]["result"][0]
            qd = r["indicators"]["quote"][0]
            adj = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") or qd["close"]
            n0 = len(px)
            px += [(sym, int(t), o, c, a) for t, o, c, a in zip(r["timestamp"], qd["open"], qd["close"], adj) if c is not None and a is not None]
            print(f"  yahoo {sym}: {len(px) - n0} rows", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"  yahoo {sym} FAIL HTTP {st} {e}", flush=True)
        time.sleep(1)
    save("batchh_yahoo_1d.parquet", pd.DataFrame(px, columns=["sym", "t", "open", "close", "adj"]))


def job_ubatchh2():
    """#468 confirmation (docs/PREREG_468_CONFIRM_20261126.md): unseen Binance USDT perps (listed before 2023) 1h klines + funding
    2023-01..2026-10, and Hyperliquid 1h candleSnapshot for coins in either universe."""
    import re as _re
    from concurrent.futures import ThreadPoolExecutor
    t0 = time.time()
    syms, marker = [], ""
    while True:
        st, raw = _raw_get("https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?delimiter=/&prefix=data/futures/um/monthly/klines/"
                           + (f"&marker={urllib.parse.quote(marker)}" if marker else ""), timeout=60)
        txt = raw.decode(errors="ignore") if raw else ""
        got = _re.findall(r"<Prefix>data/futures/um/monthly/klines/([^/<]+)/</Prefix>", txt)
        syms += got
        if "<IsTruncated>true</IsTruncated>" not in txt or not got:
            break
        marker = f"data/futures/um/monthly/klines/{got[-1]}/"
    seen = {f"{a}USDT" for a in ALTS_D}
    bad = ("DOM", "DEFI", "BLUEBIRD", "FOOTBALL")
    stab = {"USDCUSDT", "BUSDUSDT", "TUSDUSDT", "FDUSDUSDT", "USDPUSDT"}
    cand = sorted({x for x in syms if x.endswith("USDT") and "_" not in x and x not in seen and x not in stab and not any(b in x for b in bad)})
    print(f"  archive symbols {len(syms)}, USDT candidates {len(cand)}", flush=True)
    with ThreadPoolExecutor(8) as ex:
        has = list(ex.map(lambda x: bool(_bn_month("k1h", x, "2022-12")), cand))
    uni = [x for x, h in zip(cand, has) if h]
    print(f"  listed before 2023 (2022-12 file present): {len(uni)}", flush=True)
    months = [f"{y}-{m:02d}" for y in range(2023, 2027) for m in range(1, 13) if f"{y}-{m:02d}" <= "2026-10"]
    for kind, name in (("k1h", "batchh2_unseen_1h.parquet"), ("fund", "batchh2_unseen_funding.parquet")):
        tasks = [(x, m) for x in uni for m in months]
        rows = []
        with ThreadPoolExecutor(8) as ex:
            for (x, m), res in zip(tasks, ex.map(lambda a: _bn_month(kind, a[0], a[1]) if time.time() - t0 < 2.5 * 3600 else [], tasks)):
                rows += [(x, t, v) for t, v in res]
        df = pd.DataFrame(rows, columns=["sym", "t", "close" if kind == "k1h" else "rate"])
        print(f"  {name}: {df['sym'].nunique()} symbols, {len(df)} rows ({time.time() - t0:.0f}s)", flush=True)
        save(name, df)
    meta = get("https://api.hyperliquid.xyz/info", body={"type": "meta"}, tries=3, timeout=60) or {}
    hl = {u.get("name") for u in meta.get("universe", [])}
    want = sorted({x[:-4] for x in uni} | set(ALTS_D))
    alias = {c: (c if c in hl else (f"k{c[4:]}" if c.startswith("1000") and f"k{c[4:]}" in hl else None)) for c in want}
    end = int(time.time() * 1000)
    rows = []
    for c, h in alias.items():
        if not h:
            continue
        d = get("https://api.hyperliquid.xyz/info", body={"type": "candleSnapshot", "req": {"coin": h, "interval": "1h", "startTime": end - 5000 * 3600 * 1000, "endTime": end}}, tries=2, timeout=30) or []
        rows += [(c, int(k["t"]) // 1000, float(k["c"])) for k in d if isinstance(k, dict)]
        time.sleep(0.2)
    df = pd.DataFrame(rows, columns=["coin", "t", "close"])
    print(f"  hyperliquid 1h: {df['coin'].nunique()} coins, {len(df)} rows", flush=True)
    save("batchh2_hl_1h.parquet", df)


DELIST_RE = re.compile(r"Binance Will Delist (.+?) on (\d{4}-\d{2}-\d{2})")


def delist_events():
    """(announcement ms, delist date, [tokens]) from uncharted_w3_binance_ann.json catalog 161 (spot delistings only)."""
    d = json.loads((OUT / "uncharted_w3_binance_ann.json").read_text())
    out = []
    for x in d.get("161", []):
        t = str(x.get("title") or "")
        m = DELIST_RE.search(t)
        if not m or any(w in t for w in ("Margin", "Futures", "Pair", "Perpetual")):
            continue
        toks = [z.strip() for z in re.split(r",| and ", m.group(1)) if z.strip()]
        toks = [z for z in toks if re.fullmatch(r"[A-Z0-9]{2,12}", z)]
        if toks:
            out.append((int(x["releaseDate"]), m.group(2), toks))
    return out


def job_ubatchi():
    """Batch I (docs/PREREG_BATCH_I_20261126.md): Dukascopy 1-min BID candles (5-min marks 09-22 UTC) for 6 instruments, FRED
    3-month interbank rates, Solana epoch start times, Binance spot 1h for delisted tokens, Yahoo USO USL UNG UNL EEM EFA IWM."""
    import io
    import lzma
    import struct
    import zipfile
    from concurrent.futures import ThreadPoolExecutor
    t0 = time.time()
    px = []
    for sym in ("USO", "USL", "UNG", "UNL", "EEM", "EFA", "IWM"):
        st, raw = _raw_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1=946684800&period2=1793491200&interval=1d&events=div,split", timeout=40)
        try:
            r = json.loads(raw.decode())["chart"]["result"][0]
            qd = r["indicators"]["quote"][0]
            adj = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") or qd["close"]
            px += [(sym, int(t), c, a) for t, c, a in zip(r["timestamp"], qd["close"], adj) if c is not None and a is not None]
        except Exception as e:  # noqa: BLE001
            print(f"  yahoo {sym} FAIL HTTP {st} {e}", flush=True)
        time.sleep(1)
    save("batchi_yahoo_1d.parquet", pd.DataFrame(px, columns=["sym", "t", "close", "adj"]))
    fr = []
    for cc in ("US", "EZ", "GB", "JP", "AU"):
        sid = f"IR3TIB01{cc}M156N"
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}", headers=UA), timeout=60) as r:
                f = pd.read_csv(io.StringIO(r.read().decode()))
            f.columns = ["date", "rate"]
            f["rate"] = pd.to_numeric(f["rate"], errors="coerce")
            f["cc"] = cc
            fr.append(f.dropna())
        except Exception as e:  # noqa: BLE001
            print(f"  fred {sid} FAIL {e}", flush=True)
    if fr:
        save("batchi_ir3m.parquet", pd.concat(fr, ignore_index=True))
    # Binance spot 1h for delisted tokens
    ev = delist_events()
    tasks = set()
    for ms, dd, toks in ev:
        a = pd.Timestamp(ms, unit="ms").to_period("M")
        b = pd.Timestamp(dd).to_period("M")
        for tok in toks:
            for m in pd.period_range(a - 1, b, freq="M"):
                tasks.add((f"{tok}USDT", str(m)))

    def spot_month(a):
        sym, mth = a
        out = []
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/spot/monthly/klines/{sym}/1h/{sym}-1h-{mth}.zip", headers=UA), timeout=30) as r:
                z = zipfile.ZipFile(io.BytesIO(r.read()))
                for ln in z.read(z.namelist()[0]).decode().splitlines():
                    f = ln.split(",")
                    if f and f[0].strip().isdigit():
                        ts = int(f[0])
                        out.append((sym, (ts // 1000 if ts > 10**14 else ts) // 1000, float(f[4])))
        except Exception:  # noqa: BLE001
            pass
        return out
    rows = []
    with ThreadPoolExecutor(8) as ex:
        for res in ex.map(spot_month, sorted(tasks)):
            rows += res
    print(f"  delist announcements {len(ev)}, token-months {len(tasks)}, rows {len(rows)}", flush=True)
    save("batchi_delist_spot_1h.parquet", pd.DataFrame(rows, columns=["sym", "t", "close"]))
    # Solana epoch start times
    info = get("https://api.mainnet-beta.solana.com", body={"jsonrpc": "2.0", "id": 1, "method": "getEpochInfo"}, tries=3, timeout=30) or {}
    cur = ((info or {}).get("result") or {}).get("epoch") or 0
    ep = []
    for e in range(150, int(cur) + 1):
        if time.time() - t0 > 1.0 * 3600:
            print("  solana time cap hit", flush=True)
            break
        for k in range(0, 40):
            d = get("https://api.mainnet-beta.solana.com", body={"jsonrpc": "2.0", "id": 1, "method": "getBlockTime", "params": [e * 432000 + k]}, tries=2, timeout=20, pause=1.0)
            bt = (d or {}).get("result")
            if bt:
                ep.append((e, e * 432000 + k, int(bt)))
                break
        time.sleep(0.12)
    print(f"  solana epochs {len(ep)} (current {cur})", flush=True)
    save("batchi_sol_epochs.parquet", pd.DataFrame(ep, columns=["epoch", "slot", "t"]))
    # Dukascopy 1-minute candles
    div = {"EURUSD": 1e5, "GBPUSD": 1e5, "AUDUSD": 1e5, "USDJPY": 1e3, "XAUUSD": 1e3, "XAGUSD": 1e3}

    def day(a):
        ins, dd = a
        if time.time() - t0 > 3.3 * 3600:
            return []
        st, raw = _raw_get(f"https://datafeed.dukascopy.com/datafeed/{ins}/{dd.year}/{dd.month - 1:02d}/{dd.day:02d}/BID_candles_min_1.bi5", timeout=30)
        if st != 200 or not raw:
            return []
        try:
            b = lzma.decompress(raw)
        except Exception:  # noqa: BLE001
            return []
        out = []
        for i in range(0, len(b) - 23, 24):
            sec, f1, f2, f3, f4, _ = struct.unpack(">IIIIIf", b[i:i + 24])
            mm = sec // 60
            if 9 * 60 <= mm < 22 * 60 and (mm + 1) % 5 == 0:
                out.append((ins, dd.strftime("%Y-%m-%d"), int(sec), f1 / div[ins], f2 / div[ins], f3 / div[ins], f4 / div[ins]))
        return out
    days = [d for d in pd.date_range("2012-01-02", "2026-10-31", freq="D") if d.weekday() < 5]
    for ins in div:
        rows = []
        with ThreadPoolExecutor(8) as ex:
            for res in ex.map(day, [(ins, d) for d in days]):
                rows += res
        df = pd.DataFrame(rows, columns=["ins", "day", "sec", "f1", "f2", "f3", "f4"])
        ok = ((df["f3"] <= df[["f1", "f2"]].min(axis=1)) & (df["f4"] >= df[["f1", "f2"]].max(axis=1))).mean() if len(df) else float("nan")
        print(f"  dukascopy {ins}: days {df['day'].nunique()}, rows {len(df)}, order check (f3 low, f4 high) {ok:.3f} ({time.time() - t0:.0f}s)", flush=True)
        save(f"batchi_duka_{ins.lower()}.parquet", df)


def job_uverify():
    """Verification V: Binance spot 1h klines for stablecoin/USDT pairs (archive), 2020-01..2026-10."""
    import io
    import zipfile
    rows = []
    for sym in ("FDUSDUSDT", "USDCUSDT", "TUSDUSDT", "BUSDUSDT", "USDPUSDT", "DAIUSDT", "PAXUSDT", "USDSUSDT"):
        n0 = len(rows)
        for y in range(2020, 2027):
            for m in range(1, 13):
                mth = f"{y}-{m:02d}"
                if mth > "2026-10":
                    continue
                try:
                    with urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/spot/monthly/klines/{sym}/1h/{sym}-1h-{mth}.zip", headers=UA), timeout=60) as r:
                        z = zipfile.ZipFile(io.BytesIO(r.read()))
                        for ln in z.read(z.namelist()[0]).decode().splitlines():
                            f = ln.split(",")
                            if f and f[0].isdigit():
                                ts = int(f[0])
                                rows.append((sym, (ts // 1000 if ts > 10**14 else ts) // 1000, float(f[2]), float(f[3]), float(f[4])))
                except Exception:  # noqa: BLE001
                    pass
        print(f"  {sym}: {len(rows) - n0} hours", flush=True)
    save("batchc_verify_spot_1h.parquet", pd.DataFrame(rows, columns=["sym", "t", "h", "l", "c"]))


def _safe(fn):
    def w():
        try:
            fn()
        except Exception:  # noqa: BLE001
            print(f"  ERROR in {fn.__name__}:\n{traceback.format_exc()}", flush=True)
    return w


def job_uprobe():
    for fn in (job_u387cca, job_u386tags, job_u384lst, job_u385hyperp, job_u383vaults):
        print(f"== {fn.__name__}", flush=True)
        _safe(fn)()


JOBS = {"uprobe": job_uprobe, "u383vaults": _safe(job_u383vaults), "u384lst": _safe(job_u384lst), "u385hyperp": _safe(job_u385hyperp),
        "u386tags": _safe(job_u386tags), "u387cca": _safe(job_u387cca), "u391hkipo": _safe(job_u391hkipo), "u387ccab": _safe(job_u387ccab), "u389binance": _safe(job_u389binance), "u387eth": _safe(job_u387eth), "u389docs": _safe(job_u389docs), "uwave3": job_uwave3, "uscale": job_uscale, "ufive": job_ufive, "uhip3": _safe(job_uhip3), "uw3b": _safe(job_uw3b), "udistinct": _safe(job_udistinct), "unav": _safe(job_unav), "udln": _safe(job_udln), "udln2": _safe(job_udln2), "ubatcha": _safe(job_ubatcha), "urates": _safe(job_urates), "ubatchb": _safe(job_ubatchb), "ubatchc": _safe(job_ubatchc), "ubatchc2": _safe(job_ubatchc2), "uverify": _safe(job_uverify), "ubatchd": _safe(job_ubatchd), "ucb442": _safe(job_ucb442), "upendle": _safe(job_upendle), "ubatchf": _safe(job_ubatchf), "ubatchf2": _safe(job_ubatchf2), "ubatchf3": _safe(job_ubatchf3), "ubatchg": _safe(job_ubatchg), "ubatchh": _safe(job_ubatchh), "ubatchh2": _safe(job_ubatchh2), "ubatchi": _safe(job_ubatchi)}


# ---------------------------------------------------------------- Batch L #501-#504 (docs/PREREG_BATCH_L_20261127.md)
BATCHL_PATTERNS = {501: r"Leverage (and|&) Margin Tiers", 502: r"Futures Will Delist", 503: r"Margin Will Delist",
                   504: r"Collateral Ratio"}


def _batchl_catalog():
    import json as _json
    import re as _re
    d = _json.loads((OUT / "uncharted_w3_binance_ann.json").read_text())
    rows = []

    def walk(x):
        if isinstance(x, dict):
            if "title" in x and "releaseDate" in x:
                rows.append(x)
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(d)
    seen, out = set(), []
    for r in sorted(rows, key=lambda r: r["releaseDate"]):
        for idea, pat in BATCHL_PATTERNS.items():
            if _re.search(pat, r["title"]) and (r["code"], idea) not in seen:
                seen.add((r["code"], idea))
                out.append({"idea": idea, "title": r["title"], "code": r["code"], "ms": int(r["releaseDate"])})
    return out


def _batchl_body(code):
    import json as _json
    u = f"https://www.binance.com/bapi/composite/v1/public/cms/article/detail/query?articleCode={code}"
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
            data = _json.loads(r.read().decode()).get("data") or {}
    except Exception as e:  # noqa: BLE001
        return f"__ERROR__ {type(e).__name__}: {e}"
    body = data.get("body") or ""
    texts = []

    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("text"), str):
                texts.append(x["text"])
            for k in ("child", "children", "content"):
                if k in x:
                    walk(x[k])
            if x.get("node") in ("element",) and x.get("tag") in ("p", "tr", "li", "h2", "h3", "br"):
                texts.append("\n")
        elif isinstance(x, list):
            for v in x:
                walk(v)
    try:
        walk(_json.loads(body))
        txt = " ".join(texts)
    except Exception:  # noqa: BLE001
        txt = re.sub(r"<[^>]+>", " ", body) if isinstance(body, str) else str(body)
    return re.sub(r"[ \t]+", " ", txt)


def collateral_cuts(text):
    """Coins whose collateral ratio is lowered: rows of (coin, before %, after %) with after < before. Reads both one-line rows and
    tables flattened one cell per line (Binance's layout: coin / before / after on consecutive lines)."""
    import re as _re
    out = set()
    lines = [ln.strip() for ln in text.split("\n") if ln.strip()]
    pct = _re.compile(r"^(\d+(?:\.\d+)?)\s*%$")
    for i, ln in enumerate(lines):
        p = [float(x) for x in _re.findall(r"(\d+(?:\.\d+)?)\s*%", ln)]
        coins = _re.findall(r"\b([A-Z][A-Z0-9]{1,11})\b", ln)
        if len(p) >= 2 and coins and p[1] < p[0]:
            out |= set(coins)
        if _re.fullmatch(r"[A-Z][A-Z0-9]{1,11}", ln) and i + 2 < len(lines):
            a, b = pct.match(lines[i + 1]), pct.match(lines[i + 2])
            if a and b and float(b.group(1)) < float(a.group(1)):
                out.add(ln)
    return out


def job_ubatchl():
    """Batch L: Binance risk-parameter announcements -> bodies, symbols, dates; USD-M 1h closes around each event + BTCUSDT."""
    import json as _json
    import time as _time
    cat = _batchl_catalog()
    counts = {i: sum(1 for e in cat if e["idea"] == i) for i in BATCHL_PATTERNS}
    print("  catalog events:", len(cat), counts, flush=True)
    # Reuse bodies already fetched; re-fetch only failures, slowly (the first run hit HTTP 429 on 163 of 292).
    prev = OUT / "batchl_bodies.json"
    bodies = {k: v for k, v in (_json.loads(prev.read_text()).items() if prev.exists() else []) if not v.startswith("__ERROR__")}
    for e in cat:
        if e["code"] in bodies:
            continue
        for attempt in range(6):
            b = _batchl_body(e["code"])
            if "429" not in b[:60]:
                break
            _time.sleep(20 * (attempt + 1))
        bodies[e["code"]] = b
        _time.sleep(1.5)
    errs = sum(b.startswith("__ERROR__") for b in bodies.values())
    print(f"  bodies: {len(bodies)} fetched, {errs} errors", flush=True)
    (OUT / "batchl_bodies.json").write_text(_json.dumps(bodies))
    s3_list = _bn_archive_lister()
    _, prefs = s3_list("data/futures/um/monthly/klines/")
    universe = {p.rstrip("/").split("/")[-1] for p in prefs}
    print(f"  USD-M archive symbols: {len(universe)}", flush=True)
    stable = {"USDCUSDT", "FDUSDUSDT", "TUSDUSDT", "BUSDUSDT", "USDPUSDT", "DAIUSDT", "BTCUSDT"}
    events, need = [], set()
    for e in cat:
        text = e["title"] + "\n" + bodies.get(e["code"], "")
        if e["idea"] == 503:
            m = re.search(r"Margin Will Delist ([A-Z0-9]+)", e["title"])
            cands = {m.group(1) + "USDT"} if m else set()
        elif e["idea"] == 504:
            cands = {c + "USDT" for c in collateral_cuts(text)}
        else:
            cands = set(re.findall(r"\b([A-Z0-9]{2,15}USDT)\b", text))
        syms = sorted((cands & universe) - stable)
        events.append({**e, "syms": syms})
        t0 = pd.Timestamp(e["ms"], unit="ms")
        for s in syms + ["BTCUSDT"]:
            for k in (0, 1):
                need.add((s, (t0 + pd.DateOffset(months=k)).strftime("%Y-%m")))
    (OUT / "batchl_events.json").write_text(_json.dumps(events))
    print(f"  events with symbols: {sum(bool(e['syms']) for e in events)} of {len(events)}; symbol-months: {len(need)}", flush=True)
    for y in range(2022, 2027):
        for m in range(1, 13):
            mth = f"{y}-{m:02d}"
            if "2022-10" <= mth <= "2026-11":
                need.add(("BTCUSDT", mth))
    from concurrent.futures import ThreadPoolExecutor
    tasks = sorted(need)
    rows = []
    with ThreadPoolExecutor(8) as ex:
        for (s, mth), res in zip(tasks, ex.map(lambda a: _bn_month("k1h", a[0], a[1]), tasks)):
            rows += [(s, t, v) for t, v in res]
    df = pd.DataFrame(rows, columns=["sym", "t", "close"]).drop_duplicates(["sym", "t"])
    print(f"  1h rows: {len(df):,} for {df.sym.nunique()} symbols", flush=True)
    save("batchl_1h", df)


# ---------------------------------------------------------------- Batch M #505-#508 (docs/PREREG_BATCH_M_20261127.md)
def _bn_spot_month(sym, mth):
    import io as _io
    import zipfile
    url = f"https://data.binance.vision/data/spot/monthly/klines/{sym}/1h/{sym}-1h-{mth}.zip"
    out = []
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            z = zipfile.ZipFile(_io.BytesIO(r.read()))
            for ln in z.read(z.namelist()[0]).decode().splitlines():
                f = ln.split(",")
                if f and f[0].strip().isdigit():
                    ts = int(f[0])
                    ts = (ts // 1000 if ts > 10**14 else ts) // 1000
                    out.append((ts, float(f[4])))
    except Exception:  # noqa: BLE001
        pass
    return out


def job_ubatchm():
    """Batch M: Yahoo GLD daily; Binance spot 1h for #505 (perp-delisting coins named in titles) and BTCUSDT."""
    import json as _json
    from concurrent.futures import ThreadPoolExecutor
    st, raw = _raw_get("https://query1.finance.yahoo.com/v8/finance/chart/GLD?period1=1072915200&period2=1795651200&interval=1d", timeout=40)
    try:
        r = json.loads(raw.decode())["chart"]["result"][0]
        q = r["indicators"]["quote"][0]
        save("batchm_gld_1d.parquet", pd.DataFrame([(int(t), c) for t, c in zip(r["timestamp"], q["close"]) if c is not None],
                                                    columns=["t", "close"]))
    except Exception as e:  # noqa: BLE001
        print(f"  yahoo GLD FAIL HTTP {st} {e}", flush=True)
    ev = _json.loads((OUT / "batchl_events.json").read_text())
    need = set()
    for e in ev:
        if e["idea"] != 502 or not re.search(r"[A-Z0-9]{2,15}USDT", e["title"]):
            continue
        t0 = pd.Timestamp(e["ms"], unit="ms")
        for s in e["syms"] + ["BTCUSDT"]:
            for k in (0, 1, 2):
                need.add((s, (t0 + pd.DateOffset(months=k)).strftime("%Y-%m")))
    tasks = sorted(need)
    rows = []
    with ThreadPoolExecutor(8) as ex:
        for (s, mth), res in zip(tasks, ex.map(lambda a: _bn_spot_month(a[0], a[1]), tasks)):
            rows += [(s, t, v) for t, v in res]
    df = pd.DataFrame(rows, columns=["sym", "t", "close"]).drop_duplicates(["sym", "t"])
    print(f"  spot 1h rows {len(df):,} for {df.sym.nunique()} symbols ({len(tasks)} symbol-months asked)", flush=True)
    save("batchm_spot_1h.parquet", df)


# ---------------------------------------------------------------- Batch O #512-#514 (docs/PREREG_BATCH_O_20261127.md)
def job_ubatcho():
    """Batch O: Yahoo CORN/SOYB/WEAT daily adjusted; FRED DEXHKUS and 3-month rates (US, HK)."""
    import io as _io
    px = []
    for sym in ("CORN", "SOYB", "WEAT"):
        st, raw = _raw_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1=1262304000&period2=1795651200&interval=1d&events=div,split", timeout=40)
        try:
            r = json.loads(raw.decode())["chart"]["result"][0]
            q = r["indicators"]["quote"][0]
            adj = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") or q["close"]
            px += [(sym, int(t), a) for t, a in zip(r["timestamp"], adj) if a is not None]
        except Exception as e:  # noqa: BLE001
            print(f"  yahoo {sym} FAIL HTTP {st} {e}", flush=True)
        time.sleep(1)
    save("batcho_etf_1d.parquet", pd.DataFrame(px, columns=["sym", "t", "adj"]))
    fr = []
    for sid in ("DEXHKUS", "IR3TIB01USM156N", "IR3TIB01HKM156N", "HKGIR3TIB01STM"):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}", headers=UA), timeout=60) as r:
                f = pd.read_csv(_io.StringIO(r.read().decode()))
            f.columns = ["date", "value"]
            f["value"] = pd.to_numeric(f["value"], errors="coerce")
            f["sid"] = sid
            fr.append(f.dropna())
            print(f"  FRED {sid}: {len(f)} rows {f['date'].min()}..{f['date'].max()}", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"  FRED {sid} FAIL {e}", flush=True)
    if fr:
        save("batcho_fred.parquet", pd.concat(fr, ignore_index=True))


# ---------------------------------------------------------------- Batch P probe (docs/PLAN_BATCHES_O_Z.md, sovereign auctions outside the US)
BATCHP_PROBE = {
    "mof_jgb_hist": "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv",
    "mof_jgb_cur": "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/jgbcme.csv",
    "mof_auction_index": "https://www.mof.go.jp/english/policy/jgbs/auction/past_auction_results/index.html",
    "mof_auction_calendar": "https://www.mof.go.jp/english/policy/jgbs/auction/calendar/index.html",
    "boe_10y": "https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/2010&Dateto=now&SeriesCodes=IUDMNZC&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N",
    "dmo_d21a": "https://www.dmo.gov.uk/data/ExportReport?reportCode=D2.1A",
    "dmo_d21c": "https://www.dmo.gov.uk/data/ExportReport?reportCode=D2.1C",
    "dmo_auctions_page": "https://www.dmo.gov.uk/data/gilt-market/gilt-auctions/",
    "bbk_10y": "https://api.statistiken.bundesbank.de/rest/data/BBSIS/D.I.ZAR.ZI.EUR.S1311.B.A604.R10XX.R.A.A._Z._Z.A?format=csv",
}


def job_ubatchp_probe():
    import json as _json
    out = {}
    for k, u in BATCHP_PROBE.items():
        st, raw = _raw_get(u, timeout=40)
        body = raw[:4000].decode("utf-8", "replace") if raw else ""
        out[k] = {"url": u, "status": st, "bytes": len(raw or b""), "head": body}
        print(f"  {k}: HTTP {st}, {len(raw or b'')} bytes", flush=True)
        time.sleep(1)
    (OUT / "batchp_probe.json").write_text(_json.dumps(out))


def job_ubatchp_probe2():
    """MOF past auction results: index page, then every linked results page (to read 10-year JGB auction dates)."""
    import json as _json
    base = "https://www.mof.go.jp"
    st, raw = _raw_get(base + "/english/policy/jgbs/auction/past_auction_results/index.html", timeout=40)
    html = raw.decode("utf-8", "replace")
    links = sorted(set(re.findall(r'href="([^"]*past_auction_results[^"]+)"', html)))
    print(f"  index HTTP {st}, {len(links)} links", flush=True)
    pages = {"__index__": html}
    for ln in links[:80]:
        u = ln if ln.startswith("http") else base + ln if ln.startswith("/") else base + "/english/policy/jgbs/auction/past_auction_results/" + ln
        s2, r2 = _raw_get(u, timeout=40)
        pages[u] = r2.decode("utf-8", "replace") if r2 else f"__HTTP {s2}__"
        time.sleep(0.5)
    print(f"  pages fetched: {len(pages) - 1}", flush=True)
    (OUT / "batchp_mof_pages.json").write_text(_json.dumps(pages))


def job_ubatchp():
    """Batch P: MOF JGB yields (history + current month), MOF auction results xls (raw), BoE 10y zero-coupon, Bundesbank 10y Bund."""
    srcs = {"batchp_mof_hist.csv": "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv",
            "batchp_mof_cur.csv": "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/jgbcme.csv",
            "batchp_mof_auctions.xls": "https://www.mof.go.jp/english/policy/jgbs/auction/past_auction_results/Auction_Results_for_JGBs.xls",
            "batchp_boe_10y.csv": "https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/1979&Dateto=now&SeriesCodes=IUDMNZC&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N",
            "batchp_bbk_10y.csv": "https://api.statistiken.bundesbank.de/rest/data/BBSIS/D.I.ZAR.ZI.EUR.S1311.B.A604.R10XX.R.A.A._Z._Z.A?format=csv"}
    for name, u in srcs.items():
        st, raw = _raw_get(u, timeout=60)
        print(f"  {name}: HTTP {st}, {len(raw or b'')} bytes", flush=True)
        if raw:
            (OUT / name).write_bytes(raw)
        time.sleep(1)


def job_ubatchw():
    """Batch W: Yahoo UGA, USO, UNG daily adjusted (docs/PREREG_BATCH_W_20261128.md)."""
    px = []
    for sym in ("UGA", "USO", "UNG"):
        st, raw = _raw_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1=1136073600&period2=1795651200&interval=1d&events=div,split", timeout=40)
        try:
            r = json.loads(raw.decode())["chart"]["result"][0]
            q = r["indicators"]["quote"][0]
            adj = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") or q["close"]
            px += [(sym, int(t), a) for t, a in zip(r["timestamp"], adj) if a is not None]
        except Exception as e:  # noqa: BLE001
            print(f"  yahoo {sym} FAIL HTTP {st} {e}", flush=True)
        time.sleep(1)
    save("batchw_etf_1d.parquet", pd.DataFrame(px, columns=["sym", "t", "adj"]))


BATCHX_ETF = "SPY QQQ IWM DIA XLE XLF XLK XLV XLY XLP XLI XLB XLU EEM EFA EWJ EWZ FXI GLD SLV USO UNG TLT HYG LQD VNQ SMH XBI KRE GDX ARKK TQQQ SOXL IBB".split()
BATCHX_FX = {"USDJPY": "JPY=X", "AUDJPY": "AUDJPY=X", "EURJPY": "EURJPY=X", "GBPJPY": "GBPJPY=X", "NZDJPY": "NZDJPY=X",
             "CADJPY": "CADJPY=X", "CHFJPY": "CHFJPY=X", "EURUSD": "EURUSD=X", "GBPUSD": "GBPUSD=X", "AUDUSD": "AUDUSD=X",
             "NZDUSD": "NZDUSD=X", "USDCAD": "CAD=X", "USDCHF": "CHF=X", "USDMXN": "MXN=X"}


def job_ubatchx():
    """Batch X: Yahoo daily OHLC for 34 ETFs (scaled to adjusted close) and 14 FX pairs, 2005-2026 (docs/PREREG_BATCH_X_20261128.md)."""
    rows = []
    for kind, items in (("etf", [(s, s) for s in BATCHX_ETF]), ("fx", list(BATCHX_FX.items()))):
        for name, ysym in items:
            st, raw = _raw_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(ysym)}?period1=1104537600&period2=1795651200&interval=1d&events=div,split", timeout=40)
            try:
                r = json.loads(raw.decode())["chart"]["result"][0]
                q = r["indicators"]["quote"][0]
                adj = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") if kind == "etf" else None
                for i, t in enumerate(r["timestamp"]):
                    o, h, l, c = q["open"][i], q["high"][i], q["low"][i], q["close"][i]
                    if None in (o, h, l, c) or not c:
                        continue
                    k = (adj[i] / c) if (adj and adj[i]) else 1.0
                    rows.append((kind, name, int(t), o * k, h * k, l * k, c * k))
            except Exception as e:  # noqa: BLE001
                print(f"  yahoo {ysym} FAIL HTTP {st} {e}", flush=True)
            time.sleep(1)
    df = pd.DataFrame(rows, columns=["kind", "sym", "t", "o", "h", "l", "c"])
    print("  " + ", ".join(f"{k} {g.sym.nunique()} symbols {len(g)} rows" for k, g in df.groupby("kind")), flush=True)
    save("batchx_ohlc_1d.parquet", df)


BATCHZ_COINS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "AVAX", "LINK", "SUI", "ARB", "OP", "LTC", "BNB"]


def job_ubatchz():
    """Batch Z (#534): Aster and Lighter funding history for #208's coins (docs/PREREG_BATCH_Z_20261128.md)."""
    rows, t0 = [], 1704067200000  # 2024-01-01
    for c in BATCHZ_COINS:
        start, n = t0, 0
        for _ in range(60):
            st, raw = _raw_get(f"https://fapi.asterdex.com/fapi/v1/fundingRate?symbol={c}USDT&startTime={start}&limit=1000", timeout=30)
            try:
                d = json.loads(raw.decode()) if raw else []
            except Exception:  # noqa: BLE001
                d = []
            if not isinstance(d, list) or not d:
                if n == 0:
                    print(f"  aster {c}: HTTP {st} {raw[:120] if raw else b''}", flush=True)
                break
            rows += [("aster", c, int(x["fundingTime"]) // 1000, float(x["fundingRate"])) for x in d]
            n += len(d)
            start = int(d[-1]["fundingTime"]) + 1
            if len(d) < 1000:
                break
            time.sleep(0.3)
        print(f"  aster {c}: {n} points", flush=True)
    base = "https://mainnet.zklighter.elliot.ai/api/v1"
    st, raw = _raw_get(base + "/orderBooks", timeout=30)
    ids = {}
    try:
        for ob in json.loads(raw.decode()).get("order_books", []):
            ids[str(ob.get("symbol", "")).upper()] = ob.get("market_id")
    except Exception as e:  # noqa: BLE001
        print(f"  lighter orderBooks HTTP {st} {e} {raw[:200] if raw else b''}", flush=True)
    end = 1793491200
    lrows = []
    for c in BATCHZ_COINS:
        mid = ids.get(c)
        if mid is None:
            print(f"  lighter {c}: no market id", flush=True)
            continue
        n, e = 0, end
        for _ in range(40):
            d, st, raw = [], None, b""
            for attempt in range(5):  # back off on HTTP 429 (three coins were refused on the first run)
                st, raw = _raw_get(f"{base}/fundings?market_id={mid}&resolution=1h&start_timestamp={e - 500 * 3600}&end_timestamp={e}&count_back=500", timeout=30)
                if st != 429:
                    break
                time.sleep(10 * (attempt + 1))
            try:
                d = json.loads(raw.decode()).get("fundings", []) if raw else []
            except Exception:  # noqa: BLE001
                d = []
            if not d:
                if n == 0:
                    print(f"  lighter {c}: HTTP {st} {raw[:160] if raw else b''}", flush=True)
                break
            for x in d:
                ts = int(x.get("timestamp", 0))
                ts = ts // 1000 if ts > 10**11 else ts
                lrows.append((c, ts, str(x.get("rate", x.get("value", ""))), str(x.get("direction", "")), json.dumps(x)[:300]))
            n += len(d)
            e -= 500 * 3600
            time.sleep(0.6)
        print(f"  lighter {c}: {n} points", flush=True)
    # raw values kept as text with the API's own direction field; units and sign are decided in the analysis (PREREG addendum 1)
    save("batchz_lighter_raw.parquet", pd.DataFrame(lrows, columns=["coin", "t", "rate_raw", "direction", "json"]).drop_duplicates(["coin", "t"]))
    rows = [r for r in rows if r[0] != "lighter"]
    df = pd.DataFrame(rows, columns=["venue", "coin", "t", "rate"]).drop_duplicates(["venue", "coin", "t"])
    save("batchz_funding.parquet", df)


def job_ubatchnf6():
    """Batch NF6: daily candles from BtcTurk (TRY pairs) and Indodax (IDR pairs) for coins listed on Hyperliquid."""
    import json as _json
    hl = set(pd.read_parquet(OUT / "uncharted_385_candles.parquet")["coin"].str.replace(r"^k", "", regex=True).str.upper())
    rows = []
    st, raw = _raw_get("https://api.btcturk.com/api/v2/server/exchangeinfo", timeout=30)
    try:
        syms = [s for s in _json.loads(raw.decode())["data"]["symbols"] if s.get("denominator") == "TRY" and s.get("numerator") in hl]
    except Exception as e:  # noqa: BLE001
        syms = []
        print(f"  btcturk exchangeinfo HTTP {st} {e} {raw[:150] if raw else b''}", flush=True)
    print(f"  btcturk TRY pairs on HL: {len(syms)}", flush=True)
    for s in syms:
        sym = s["name"]
        st, raw = _raw_get(f"https://graph-api.btcturk.com/v1/klines/history?symbol={sym}&resolution=1D&from=1546300800&to=1795651200", timeout=40)
        try:
            d = _json.loads(raw.decode())
            for t, o, h, l, c, v in zip(d["t"], d["o"], d["h"], d["l"], d["c"], d["v"]):
                rows.append(("btcturk", s["numerator"], int(t), float(o), float(h), float(l), float(c), float(v)))
        except Exception as e:  # noqa: BLE001
            print(f"  btcturk {sym} HTTP {st} {e} {raw[:120] if raw else b''}", flush=True)
        time.sleep(0.4)
    st, raw = _raw_get("https://indodax.com/api/pairs", timeout=30)
    try:
        pairs = [p for p in _json.loads(raw.decode()) if str(p.get("traded_currency", "")).upper() in hl and str(p.get("base_currency", "")).lower() == "idr"]
    except Exception as e:  # noqa: BLE001
        pairs = []
        print(f"  indodax pairs HTTP {st} {e} {raw[:150] if raw else b''}", flush=True)
    print(f"  indodax IDR pairs on HL: {len(pairs)}", flush=True)
    for p in pairs:
        sym = str(p.get("ticker_id") or p.get("id") or "").replace("_", "").upper()
        st, raw = _raw_get(f"https://indodax.com/tradingview/history_v2?symbol={sym}&tf=1D&from=1546300800&to=1795651200", timeout=40)
        try:
            d = _json.loads(raw.decode())
            items = d if isinstance(d, list) else d.get("data", [])
            for x in items:
                rows.append(("indodax", str(p["traded_currency"]).upper(), int(x["Time"]), float(x["Open"]), float(x["High"]), float(x["Low"]),
                             float(x["Close"]), float(x.get("Volume", 0))))
        except Exception as e:  # noqa: BLE001
            print(f"  indodax {sym} HTTP {st} {e} {raw[:120] if raw else b''}", flush=True)
        time.sleep(0.4)
    df = pd.DataFrame(rows, columns=["venue", "coin", "t", "o", "h", "l", "c", "v"])
    print("  " + ", ".join(f"{v} {g.coin.nunique()} coins {len(g)} rows" for v, g in df.groupby("venue")), flush=True)
    save("batchnf6_local_1d.parquet", df)


def job_ubatchnf11():
    """Batch NF11: Nasdaq Reg SHO threshold files 2018-2026 and Yahoo daily adjusted closes for every ticker that appears."""
    from concurrent.futures import ThreadPoolExecutor
    days = pd.bdate_range("2018-01-02", "2026-11-25")

    def one(d):
        st, raw = _raw_get(f"https://www.nasdaqtrader.com/dynamic/symdir/regsho/nasdaqth{d.strftime('%Y%m%d')}.txt", timeout=30)
        if st != 200 or not raw:
            return d, None
        syms = []
        for ln in raw.decode("utf-8", "replace").splitlines()[1:]:
            f = ln.split("|")
            if len(f) > 1 and f[0] and not f[0].startswith("File Creation"):
                syms.append(f[0].strip())
        return d, syms
    rows, ok = [], 0
    with ThreadPoolExecutor(6) as ex:
        for d, syms in ex.map(one, days):
            if syms is not None:
                ok += 1
                rows += [(d.strftime("%Y-%m-%d"), s) for s in syms]
    th = pd.DataFrame(rows, columns=["day", "sym"])
    print(f"  threshold files found: {ok} of {len(days)} business days; rows {len(th)}; tickers {th.sym.nunique()}", flush=True)
    save("batchnf11_threshold.parquet", th)
    px = []
    for sym in sorted(set(th["sym"]) | {"SPY"}):
        st, raw = _raw_get(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(sym)}?period1=1514764800&period2=1795651200&interval=1d&events=div,split", timeout=30)
        try:
            r = json.loads(raw.decode())["chart"]["result"][0]
            q = r["indicators"]["quote"][0]
            adj = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") or q["close"]
            px += [(sym, int(t), c, a) for t, c, a in zip(r["timestamp"], q["close"], adj) if c is not None and a is not None]
        except Exception:  # noqa: BLE001
            pass
        time.sleep(0.5)
    p = pd.DataFrame(px, columns=["sym", "t", "close", "adj"])
    print(f"  yahoo prices for {p.sym.nunique()} of {th.sym.nunique() + 1} tickers", flush=True)
    save("batchnf11_px.parquet", p)


def job_ubatchnf12():
    """Batch NF12: Yahoo daily OHLCV + split events for TSE codes 1300-9999 (.T, EQUITY only) and 1306.T, 2015-01..2026-11."""
    from concurrent.futures import ThreadPoolExecutor
    p1, p2 = int(pd.Timestamp("2015-01-01", tz="UTC").timestamp()), int(pd.Timestamp("2026-11-28", tz="UTC").timestamp())

    def one(code):
        sym = f"{code}.T"
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1={p1}&period2={p2}&interval=1d&events=split"
        for k in range(4):
            st, raw = _raw_get(url, timeout=30)
            if st == 429 or st is None:
                time.sleep(5 * (k + 1))
                continue
            break
        time.sleep(0.2)
        if st != 200 or not raw:
            return sym, st, None, None, None
        try:
            r = json.loads(raw.decode())["chart"]["result"][0]
            kind = (r.get("meta") or {}).get("instrumentType")
            if kind != "EQUITY" and code != 1306:
                return sym, st, kind, None, None
            q = r["indicators"]["quote"][0]
            rows = [(sym, int(t), o, h, l, c, v) for t, o, h, l, c, v in
                    zip(r["timestamp"], q["open"], q["high"], q["low"], q["close"], q["volume"]) if None not in (o, h, l, c, v)]
            sp = [(sym, int(e["date"]), float(e["numerator"]), float(e["denominator"]))
                  for e in ((r.get("events") or {}).get("splits") or {}).values()]
            return sym, st, kind, rows, sp
        except Exception:  # noqa: BLE001
            return sym, st, "parse_error", None, None
    rows, sps, stat = [], [], {}
    with ThreadPoolExecutor(6) as ex:
        for sym, st, kind, rr, sp in ex.map(one, range(1300, 10000)):
            stat[str(st)] = stat.get(str(st), 0) + 1
            if rr:
                rows += rr
                sps += sp
    print(f"  HTTP status counts: {stat}", flush=True)
    df = pd.DataFrame(rows, columns=["sym", "t", "o", "h", "l", "c", "v"])
    for c in ("o", "h", "l", "c", "v"):
        df[c] = df[c].astype("float32")
    df["t"] = df["t"].astype("int64")
    print(f"  equities with prices: {df.sym.nunique()}; rows {len(df)}; split events {len(sps)}", flush=True)
    first = df["sym"].str[0].astype(int)
    for name, lo, hi in (("a", 1, 3), ("b", 4, 5), ("c", 6, 7), ("d", 8, 9)):
        save(f"batchnf12_px_{name}.parquet", df[(first >= lo) & (first <= hi)].reset_index(drop=True))
    save("batchnf12_splits.parquet", pd.DataFrame(sps, columns=["sym", "t", "num", "den"]))


def job_ubatchnf13():
    """Batch NF13: Yahoo daily OHLCV + split/dividend events for HKEX codes 0001-9999 (.HK, EQUITY), 2800.HK, 000001.SS."""
    from concurrent.futures import ThreadPoolExecutor
    p1, p2 = int(pd.Timestamp("2015-01-01", tz="UTC").timestamp()), int(pd.Timestamp("2026-11-28", tz="UTC").timestamp())
    keep_any = {"2800.HK", "000001.SS"}

    def one(sym):
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1={p1}&period2={p2}&interval=1d&events=div,split"
        for k in range(4):
            st, raw = _raw_get(url, timeout=30)
            if st == 429 or st is None:
                time.sleep(5 * (k + 1))
                continue
            break
        time.sleep(0.2)
        if st != 200 or not raw:
            return sym, st, None, None
        try:
            r = json.loads(raw.decode())["chart"]["result"][0]
            if (r.get("meta") or {}).get("instrumentType") != "EQUITY" and sym not in keep_any:
                return sym, st, None, None
            q = r["indicators"]["quote"][0]
            rows = [(sym, int(t), o, h, l, c, v) for t, o, h, l, c, v in
                    zip(r["timestamp"], q["open"], q["high"], q["low"], q["close"], q["volume"]) if None not in (o, h, l, c, v)]
            ev = r.get("events") or {}
            e = [(sym, int(x["date"]), "split", float(x["numerator"]) / float(x["denominator"])) for x in (ev.get("splits") or {}).values()]
            e += [(sym, int(x["date"]), "div", float(x["amount"])) for x in (ev.get("dividends") or {}).values()]
            return sym, st, rows, e
        except Exception:  # noqa: BLE001
            return sym, "parse_error", None, None
    syms = [f"{i:04d}.HK" for i in range(1, 10000)] + ["000001.SS"]
    rows, evs, stat = [], [], {}
    with ThreadPoolExecutor(6) as ex:
        for sym, st, rr, e in ex.map(one, syms):
            stat[str(st)] = stat.get(str(st), 0) + 1
            if rr:
                rows += rr
                evs += e
    print(f"  HTTP status counts: {stat}", flush=True)
    df = pd.DataFrame(rows, columns=["sym", "t", "o", "h", "l", "c", "v"])
    for c in ("o", "h", "l", "c", "v"):
        df[c] = df[c].astype("float32")
    print(f"  instruments with prices: {df.sym.nunique()}; rows {len(df)}; events {len(evs)}", flush=True)
    first = df["sym"].str[0]
    for name, digs in (("a", "0"), ("b", "123"), ("c", "456789")):
        save(f"batchnf13_px_{name}.parquet", df[first.isin(list(digs))].reset_index(drop=True))
    save("batchnf13_events.parquet", pd.DataFrame(evs, columns=["sym", "t", "kind", "value"]))


def job_ubatchnf14():
    """Batch NF14: daily candles, every perp, full history, on Drift, Bluefin, Apex Omni, edgeX, Extended, Pacifica, Backpack.
    Endpoints are tried in order; the first raw reply of each is kept in batchnf14_probe.json so a parse miss can be fixed."""
    probe = {}
    T0, T1 = int(pd.Timestamp("2023-01-01", tz="UTC").timestamp()), int(pd.Timestamp("2026-11-27", tz="UTC").timestamp())

    def J(url, key=None):
        st, raw = None, b""
        for k in range(3):
            st, raw = _raw_get(url, timeout=40, headers={"Accept": "application/json"})
            if st == 429 or st is None:
                time.sleep(5 * (k + 1))
                continue
            break
        if key and key not in probe:
            probe[key] = {"url": url, "status": st, "head": raw[:1500].decode("utf-8", "replace")}
        try:
            return json.loads(raw.decode()) if st == 200 else None
        except Exception:  # noqa: BLE001
            return None

    def num(x):
        try:
            return float(x)
        except Exception:  # noqa: BLE001
            return None

    def rows_from(items, f):
        out = []
        for it in items or []:
            try:
                r = f(it)
            except Exception:  # noqa: BLE001
                r = None
            if r and None not in r:
                out.append(r)
        return out

    def pick_list(d, *keys):
        if isinstance(d, list):
            return d
        if isinstance(d, dict):
            for k in keys:
                v = d.get(k)
                if isinstance(v, list):
                    return v
                if isinstance(v, dict):
                    for kk in keys:
                        if isinstance(v.get(kk), list):
                            return v[kk]
        return []

    def ts_ms(x):
        x = float(x)
        return int(x * 1000) if x < 1e11 else int(x)

    def generic(it):  # dict or list candle -> (t, o, h, l, c, v_usd)
        if isinstance(it, (list, tuple)):
            t, o, h, l, c = ts_ms(it[0]), num(it[1]), num(it[2]), num(it[3]), num(it[4])
            v = num(it[7]) if len(it) > 7 and num(it[7]) else (num(it[5]) or 0) * (c or 0)
            return (t, o, h, l, c, v)
        g = lambda *ks: next((it[k] for k in ks if k in it and it[k] is not None), None)  # noqa: E731
        t = g("t", "ts", "time", "start", "startTime", "start_time", "openTime", "timestamp", "klineTime", "T")
        if isinstance(t, str) and not t.replace(".", "").isdigit():
            t = pd.Timestamp(t).timestamp()
        o, h, l, c = (num(g(*k)) for k in (("o", "open", "fillOpen", "oraclePriceOpen"), ("h", "high", "fillHigh", "oraclePriceHigh"),
                                           ("l", "low", "fillLow", "oraclePriceLow"), ("c", "close", "fillClose", "oraclePriceClose")))
        qv = num(g("quoteVolume", "quote_volume", "value", "turnover", "quoteAssetVolume", "volumeUsd", "quoteVolumeUsd", "q"))
        bv = num(g("v", "volume", "baseVolume", "size", "baseAssetVolume", "baseVolumeAmount"))
        v = qv if qv else (bv or 0) * (c or 0)
        return (ts_ms(t), o, h, l, c, v)

    def save_v(name, recs):
        df = pd.DataFrame(recs, columns=["coin", "t", "o", "h", "l", "c", "v_usd"]).drop_duplicates(["coin", "t"])
        print(f"  {name}: markets {df.coin.nunique() if len(df) else 0}, rows {len(df)}"
              f"{', ' + str(pd.to_datetime(df.t.min(), unit='ms').date()) + '..' + str(pd.to_datetime(df.t.max(), unit='ms').date()) if len(df) else ''}", flush=True)
        save(f"batchnf14_{name}_1d.parquet", df)

    def paged(make_url, key, step_days, parse, max_pages=12):
        out, end = [], T1
        for p in range(max_pages):
            d = J(make_url(max(T0, end - step_days * 86400), end), key if p == 0 else None)
            rs = rows_from(parse(d), generic)
            if not rs:
                break
            out += rs
            first = min(r[0] for r in rs) // 1000
            if first <= T0 or first >= end:
                break
            end = first - 1
            time.sleep(0.15)
        return out

    # Drift
    recs = []
    c = J("https://data.api.drift.trade/contracts", "drift_contracts")
    syms = sorted({x.get("ticker_id") for x in pick_list(c, "contracts", "data") if isinstance(x, dict)
                   and str(x.get("product_type", "")).upper() in ("PERP", "PERPETUAL") and x.get("ticker_id")})
    for s in syms:
        rs = paged(lambda a, b, s=s: f"https://data.api.drift.trade/market/{s}/candles/D?startTs={a}&endTs={b}&limit=1000",
                   "drift_candles", 999, lambda d: pick_list(d, "records", "data", "candles"))
        recs += [(s,) + r for r in rs]
    save_v("drift", recs)

    # Bluefin (Pro API first, then the older dapi)
    recs = []
    info = J("https://api.sui-prod.bluefin.io/v1/exchange/info", "bluefin_info")
    syms = [m.get("symbol") for m in pick_list(info, "markets", "data") if isinstance(m, dict) and m.get("symbol")]
    if not syms:
        md = J("https://dapi.api.sui-prod.bluefin.io/marketData", "bluefin_dapi_markets")
        syms = [m.get("symbol") for m in pick_list(md, "data") if isinstance(m, dict) and m.get("symbol")]
    for s in syms:
        rs = paged(lambda a, b, s=s: f"https://api.sui-prod.bluefin.io/v1/exchange/candlesticks?symbol={s}&interval=1d&type=Last"
                                    f"&startTimeAtMillis={a * 1000}&endTimeAtMillis={b * 1000}&limit=1000",
                   "bluefin_candles", 999, lambda d: pick_list(d, "data", "candles"))
        if not rs:
            rs = rows_from(pick_list(J(f"https://dapi.api.sui-prod.bluefin.io/candlestickData?symbol={s}&interval=1d&limit=1000",
                                       "bluefin_dapi_candles"), "data"), generic)
        recs += [(s,) + r for r in rs]
    save_v("bluefin", recs)

    # Apex Omni
    recs = []
    sy = J("https://omni.apex.exchange/api/v3/symbols", "apex_symbols")
    syms = []
    if isinstance(sy, dict):
        cc = ((sy.get("data") or {}).get("contractConfig") or {})
        for k in ("perpetualContract", "prelaunchContract"):
            syms += [x.get("crossSymbolName") or x.get("symbol") for x in (cc.get(k) or []) if isinstance(x, dict)]
    syms = sorted({s.replace("-", "") for s in syms if s})
    for s in syms:
        def parse_apex(d, s=s):
            if isinstance(d, dict) and isinstance(d.get("data"), dict):
                v = d["data"].get(s) or next(iter(d["data"].values()), [])
                return v if isinstance(v, list) else []
            return pick_list(d, "data")
        rs = paged(lambda a, b, s=s: f"https://omni.apex.exchange/api/v3/klines?symbol={s}&interval=D&start={a}&end={b}&limit=200",
                   "apex_klines", 199, parse_apex)
        recs += [(s,) + r for r in rs]
    save_v("apex", recs)

    # edgeX
    recs = []
    meta = J("https://pro.edgex.exchange/api/v1/public/meta/getMetaData", "edgex_meta")
    cl = pick_list((meta or {}).get("data") if isinstance(meta, dict) else None, "contractList")
    for x in cl:
        cid, name = x.get("contractId"), x.get("contractName")
        if not cid:
            continue
        d = J(f"https://pro.edgex.exchange/api/v1/public/quote/getKline?contractId={cid}&priceType=LAST_PRICE&klineType=DAY_1&size=1000",
              "edgex_kline")
        rs = rows_from(pick_list((d or {}).get("data") if isinstance(d, dict) else None, "dataList", "list"), generic)
        recs += [(name,) + r for r in rs]
        time.sleep(0.15)
    save_v("edgex", recs)

    # Extended
    recs = []
    mk = J("https://api.starknet.extended.exchange/api/v1/info/markets", "extended_markets")
    names = [m.get("name") for m in pick_list(mk, "data") if isinstance(m, dict) and m.get("name")]
    for s in names:
        rs = []
        for iv in ("P1D", "PT24H", "1d"):
            d = J(f"https://api.starknet.extended.exchange/api/v1/info/candles/{s}/trades?interval={iv}&limit=1000", f"extended_candles_{iv}")
            rs = rows_from(pick_list(d, "data"), generic)
            if rs:
                break
        recs += [(s,) + r for r in rs]
        time.sleep(0.15)
    save_v("extended", recs)

    # Pacifica
    recs = []
    inf = J("https://api.pacifica.fi/api/v1/info", "pacifica_info")
    syms = [m.get("symbol") for m in pick_list(inf, "data") if isinstance(m, dict) and m.get("symbol")]
    for s in syms:
        rs = paged(lambda a, b, s=s: f"https://api.pacifica.fi/api/v1/kline?symbol={s}&interval=1d&start_time={a * 1000}&end_time={b * 1000}",
                   "pacifica_kline", 999, lambda d: pick_list(d, "data"))
        recs += [(s,) + r for r in rs]
    save_v("pacifica", recs)

    # Backpack
    recs = []
    mk = J("https://api.backpack.exchange/api/v1/markets", "backpack_markets")
    syms = [m.get("symbol") for m in (mk if isinstance(mk, list) else []) if isinstance(m, dict)
            and str(m.get("marketType", "")).upper() == "PERP" and m.get("symbol")]
    for s in syms:
        rs = paged(lambda a, b, s=s: f"https://api.backpack.exchange/api/v1/klines?symbol={s}&interval=1d&startTime={a}&endTime={b}",
                   "backpack_klines", 999, lambda d: d if isinstance(d, list) else [])
        recs += [(s,) + r for r in rs]
    save_v("backpack", recs)

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf14_probe.json").write_text(json.dumps(probe, indent=1))
    print(f"  probe replies kept: {len(probe)}", flush=True)


def job_ubatchnf15():
    """Batch NF15: hourly candles 2026-03-01..2026-11-26 on Backpack, Extended, Pacifica and Apex (40 largest by NF14 volume)."""
    A, Z = int(pd.Timestamp("2026-03-01", tz="UTC").timestamp()), int(pd.Timestamp("2026-11-26", tz="UTC").timestamp())

    def J(url):
        for k in range(3):
            st, raw = _raw_get(url, timeout=40, headers={"Accept": "application/json"})
            if st == 429 or st is None:
                time.sleep(5 * (k + 1))
                continue
            try:
                return json.loads(raw.decode()) if st == 200 else None
            except Exception:  # noqa: BLE001
                return None
        return None

    f = lambda x: float(x) if x not in (None, "") else None  # noqa: E731

    def windows(span_h):
        a = A
        while a < Z:
            yield a, min(Z, a + span_h * 3600)
            a += span_h * 3600

    def save_v(name, recs):
        df = pd.DataFrame(recs, columns=["coin", "t", "o", "h", "l", "c", "v_usd"]).dropna().drop_duplicates(["coin", "t"])
        print(f"  {name}: markets {df.coin.nunique() if len(df) else 0}, rows {len(df)}", flush=True)
        save(f"batchnf15_{name}_1h.parquet", df)

    recs = []
    mk = J("https://api.backpack.exchange/api/v1/markets") or []
    for s in [m["symbol"] for m in mk if isinstance(m, dict) and str(m.get("marketType", "")).upper() == "PERP"]:
        for a, b in windows(900):
            d = J(f"https://api.backpack.exchange/api/v1/klines?symbol={s}&interval=1h&startTime={a}&endTime={b}") or []
            for x in d if isinstance(d, list) else []:
                try:
                    recs.append((s, int(pd.Timestamp(x["start"], tz="UTC").timestamp() * 1000), f(x["open"]), f(x["high"]), f(x["low"]),
                                 f(x["close"]), f(x.get("quoteVolume"))))
                except Exception:  # noqa: BLE001
                    pass
            time.sleep(0.1)
    save_v("backpack", recs)

    recs = []
    mk = J("https://api.starknet.extended.exchange/api/v1/info/markets") or {}
    names = [m["name"] for m in (mk.get("data") or []) if isinstance(m, dict) and m.get("name") and m.get("active", True)]
    for s in names:
        end = Z * 1000
        for _ in range(8):
            d = J(f"https://api.starknet.extended.exchange/api/v1/info/candles/{s}/trades?interval=PT1H&limit=1000&endTime={end}") or {}
            rows = d.get("data") or [] if isinstance(d, dict) else []
            got = []
            for x in rows:
                try:
                    c = f(x["c"])
                    got.append((s, int(x["T"]), f(x["o"]), f(x["h"]), f(x["l"]), c, (f(x.get("v")) or 0) * c))
                except Exception:  # noqa: BLE001
                    pass
            if not got:
                break
            recs += got
            first = min(g[1] for g in got)
            if first >= end or first <= A * 1000:
                break
            end = first - 1
            time.sleep(0.1)
    save_v("extended", recs)

    recs = []
    inf = J("https://api.pacifica.fi/api/v1/info") or {}
    for s in [m["symbol"] for m in (inf.get("data") or []) if isinstance(m, dict) and m.get("symbol")]:
        for a, b in windows(720):
            d = J(f"https://api.pacifica.fi/api/v1/kline?symbol={s}&interval=1h&start_time={a * 1000}&end_time={b * 1000}") or {}
            for x in (d.get("data") or []) if isinstance(d, dict) else []:
                try:
                    c = f(x["c"])
                    recs.append((s, int(x["t"]), f(x["o"]), f(x["h"]), f(x["l"]), c, (f(x.get("v")) or 0) * c))
                except Exception:  # noqa: BLE001
                    pass
            time.sleep(0.1)
    save_v("pacifica", recs)

    recs = []
    try:
        dd = pd.read_parquet(OUT / "batchnf14_apex_1d.parquet")
        top = dd.groupby("coin")["v_usd"].sum().sort_values(ascending=False).head(40).index.tolist()
    except Exception:  # noqa: BLE001
        top = []
    for s in top:
        for a, b in windows(199):
            d = J(f"https://omni.apex.exchange/api/v3/klines?symbol={s}&interval=60&start={a}&end={b}&limit=200") or {}
            v = (d.get("data") or {}) if isinstance(d, dict) else {}
            rows = v.get(s) or (next(iter(v.values()), []) if isinstance(v, dict) and v else [])
            for x in rows if isinstance(rows, list) else []:
                try:
                    recs.append((s, int(x["t"]), f(x["o"]), f(x["h"]), f(x["l"]), f(x["c"]), f(x.get("tr")) or (f(x["v"]) or 0) * f(x["c"])))
                except Exception:  # noqa: BLE001
                    pass
            time.sleep(0.1)
    save_v("apex", recs)


def job_ubatchnf16():
    """Batch NF16: HL spot duplicate and stablecoin books (hourly, last 5,000 hours); daily candles on GRVT, Nado, Ethereal, Hibachi.
    Venue endpoints are unverified guesses; the first raw reply of each attempt is kept in batchnf16_probe.json."""
    probe = {}

    def keep(key, url, st, d):
        if key not in probe:
            probe[key] = {"url": url, "status": st, "head": (json.dumps(d) if not isinstance(d, str) else d)[:1500] if d is not None else None}

    def P(url, body=None, key=None):
        st, d = None, None
        for k in range(3):
            st, d = req(url, body, 40, {"Accept": "application/json"})
            if st == 429 or not isinstance(st, int):
                time.sleep(5 * (k + 1))
                continue
            break
        if key:
            keep(key, url + (" " + json.dumps(body) if body else ""), st, d)
        return d if st == 200 else None

    def f(x):
        try:
            return float(x)
        except Exception:  # noqa: BLE001
            return None

    def ms(x):
        x = float(x)
        return int(x / 1e6) if x > 1e17 else int(x / 1e3) if x > 1e14 else int(x) if x > 1e11 else int(x * 1000)

    def save_v(name, recs):
        df = pd.DataFrame(recs, columns=["coin", "t", "o", "h", "l", "c", "v_usd"]).dropna().drop_duplicates(["coin", "t"])
        print(f"  {name}: markets {df.coin.nunique() if len(df) else 0}, rows {len(df)}"
              f"{', ' + str(pd.to_datetime(df.t.min(), unit='ms').date()) + '..' + str(pd.to_datetime(df.t.max(), unit='ms').date()) if len(df) else ''}", flush=True)
        save(f"batchnf16_{name}_1d.parquet", df)

    def lst(d, *keys):
        if isinstance(d, list):
            return d
        if isinstance(d, dict):
            for k in keys:
                v = d.get(k)
                if isinstance(v, list):
                    return v
                if isinstance(v, dict):
                    r = lst(v, *keys)
                    if r:
                        return r
        return []

    def row(it, o="open", h="high", l="low", c="close", t=("open_time", "timestamp", "t", "time", "startTime"),
            qv=("volume_q", "volumeNotional", "quoteVolume", "quote_volume", "turnover"), bv=("volume_b", "volume", "v"), scale=1.0):
        tt = next((it[k] for k in t if it.get(k) is not None), None)
        if isinstance(tt, str) and not tt.replace(".", "").isdigit():
            tt = pd.Timestamp(tt).timestamp()
        oo, hh, ll, cc = (f(it.get(k)) for k in (o, h, l, c))
        if None in (tt, oo, hh, ll, cc):
            return None
        oo, hh, ll, cc = oo / scale, hh / scale, ll / scale, cc / scale
        q = next((f(it[k]) for k in qv if f(it.get(k))), None)
        b = next((f(it[k]) for k in bv if f(it.get(k)) is not None), 0.0)
        return (ms(tt), oo, hh, ll, cc, q / scale if q and scale > 1 else q if q else (b / scale) * cc)

    now = int(time.time() * 1000)
    # --- Hyperliquid spot books
    sm = get(HL, {"type": "spotMeta"}) or {}
    toks = {t["index"]: t["name"] for t in sm.get("tokens") or []}
    books = [(p["name"], toks.get(p["tokens"][0], "?"), toks.get(p["tokens"][1], "?")) for p in sm.get("universe") or [] if len(p.get("tokens", [])) == 2]
    nb = pd.Series([b for _, b, _ in books]).value_counts()
    stable = lambda s: "USD" in s.upper() or s.upper() == "USDT0"  # noqa: E731
    want = [x for x in books if nb.get(x[1], 0) >= 2 or stable(x[1])]
    rows = []
    for name, base, quote in want:
        c = get(HL, {"type": "candleSnapshot", "req": {"coin": name, "interval": "1h", "startTime": now - 5000 * 3600 * 1000, "endTime": now}}) or []
        rows += [(name, base, quote, int(x["t"]), float(x["o"]), float(x["h"]), float(x["l"]), float(x["c"]), float(x["v"])) for x in c]
        time.sleep(1.05)
    print(f"  HL spot books {len(books)}, kept {len(want)}, hourly rows {len(rows)}", flush=True)
    save("batchnf16_hlspot_1h.parquet", pd.DataFrame(rows, columns=["pair", "base", "quote", "t", "o", "h", "l", "c", "v"]))

    T0n, T1n = int(pd.Timestamp("2024-06-01", tz="UTC").timestamp() * 1e9), now * 1_000_000
    # --- GRVT
    recs = []
    ins = P("https://market-data.grvt.io/full/v1/all_instruments", {"kind": ["PERPETUAL"], "is_active": True}, "grvt_instruments")
    syms = [x.get("instrument") for x in lst(ins, "result") if isinstance(x, dict) and x.get("instrument")]
    for s in syms:
        d = P("https://market-data.grvt.io/full/v1/kline", {"instrument": s, "interval": "CI_1_D", "type": "TRADE",
              "start_time": str(T0n), "end_time": str(T1n), "limit": 1000}, "grvt_kline")
        recs += [(s,) + r for r in (row(x) for x in lst(d, "result") if isinstance(x, dict)) if r]
        time.sleep(0.2)
    print(f"  GRVT instruments {len(syms)}", flush=True)
    save_v("grvt", recs)

    # --- Nado (Vertex-style gateway and archive, x18 fixed point)
    recs, pids = [], {}
    for u in ("https://gateway.prod.nado.xyz/v1/query?type=symbols", "https://gateway.prod.nado.xyz/v2/symbols"):
        d = P(u, None, "nado_symbols:" + u)
        src = (d or {}).get("data", d) if isinstance(d, dict) else d
        src = (src or {}).get("symbols", src) if isinstance(src, dict) else src
        items = src.values() if isinstance(src, dict) else src if isinstance(src, list) else []
        for x in items:
            if isinstance(x, dict) and x.get("product_id") is not None and str(x.get("type", "perp")).lower().startswith("perp"):
                pids[int(x["product_id"])] = x.get("symbol") or f"pid{x['product_id']}"
        if pids:
            break
    if not pids:
        pids = {i: f"pid{i}" for i in range(1, 101)}
    for pid, s in sorted(pids.items()):
        d = P("https://archive.prod.nado.xyz/v1", {"candlesticks": {"product_id": pid, "granularity": 86400, "limit": 1000}}, "nado_candles")
        recs += [(s,) + r for r in (row(x, "open_x18", "high_x18", "low_x18", "close_x18", qv=("quote_volume_x18",), bv=("volume",), scale=1e18)
                                    for x in lst(d, "candlesticks") if isinstance(x, dict)) if r]
        time.sleep(0.2)
    print(f"  Nado products tried {len(pids)}", flush=True)
    save_v("nado", recs)

    # --- Ethereal (candle path unknown: several guesses, first that returns rows wins)
    recs = []
    pr = P("https://api.ethereal.trade/v1/product", None, "ethereal_products")
    prods = [(x.get("id"), x.get("ticker") or x.get("displayTicker")) for x in lst(pr, "data") if isinstance(x, dict) and x.get("id")]
    paths = ["https://api.ethereal.trade/v1/product/{id}/candles?resolution=1D&limit=1000",
             "https://api.ethereal.trade/v1/candle?productId={id}&resolution=1D&limit=1000",
             "https://api.ethereal.trade/v1/price/candles?productId={id}&resolution=1d&limit=1000",
             "https://api.ethereal.trade/v1/market/candles?productId={id}&interval=1d&limit=1000"]
    good = None
    for pid, tk in prods:
        for p in ([good] if good else paths):
            d = P(p.format(id=pid), None, "ethereal_candles:" + p)
            rs = [r for r in (row(x) for x in lst(d, "data", "candles", "result") if isinstance(x, dict)) if r]
            if rs:
                good = p
                recs += [(tk or str(pid),) + r for r in rs]
                break
        time.sleep(0.2)
    print(f"  Ethereal products {len(prods)}, candle path {good}", flush=True)
    save_v("ethereal", recs)

    # --- Hibachi
    recs = []
    ex = P("https://data-api.hibachi.xyz/market/exchange-info", None, "hibachi_info")
    syms = [x.get("symbol") for x in lst(ex, "futureContracts", "contracts", "data") if isinstance(x, dict) and x.get("symbol")]
    for s in syms:
        q = urllib.parse.quote(s, safe="")
        d = P(f"https://data-api.hibachi.xyz/market/data/klines?symbol={q}&interval=1d&fromMs={T0n // 1_000_000}&toMs={now}", None, "hibachi_klines")
        recs += [(s,) + r for r in (row(x) for x in lst(d, "klines", "data") if isinstance(x, dict)) if r]
        time.sleep(0.2)
    print(f"  Hibachi contracts {len(syms)}", flush=True)
    save_v("hibachi", recs)

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf16_probe.json").write_text(json.dumps(probe, indent=1))
    print(f"  probe replies kept: {len(probe)}", flush=True)


def job_ubatchnf17():
    """Batch NF17: funding history 2026-03-01..2026-11-26 on Backpack, Extended, Pacifica (every perp) and HL fundingHistory for HL
    coins one of them lists. Raw rates are stored as returned (rate_raw, t ms); units are fixed in the analysis (addendum if needed).
    Endpoints are unverified guesses; first raw replies are kept in batchnf17_probe.json."""
    import re as _re
    A, Z = int(pd.Timestamp("2026-03-01", tz="UTC").timestamp() * 1000), int(pd.Timestamp("2026-11-26", tz="UTC").timestamp() * 1000)
    probe = {}

    def J(url, key=None, body=None):
        st, d = None, None
        for k in range(3):
            st, d = req(url, body, 40, {"Accept": "application/json"})
            if st == 429 or not isinstance(st, int):
                time.sleep(5 * (k + 1))
                continue
            break
        if key and key not in probe:
            probe[key] = {"url": url, "status": st, "head": json.dumps(d)[:1500] if d is not None and not isinstance(d, str) else str(d)[:1500]}
        return d if st == 200 else None

    def ms(x):
        if isinstance(x, str) and not x.replace(".", "").isdigit():
            return int(pd.Timestamp(x).timestamp() * 1000) if pd.Timestamp(x).tzinfo else int(pd.Timestamp(x, tz="UTC").timestamp() * 1000)
        x = float(x)
        return int(x / 1e6) if x > 1e17 else int(x / 1e3) if x > 1e14 else int(x) if x > 1e11 else int(x * 1000)

    def norm(s):
        s = str(s).upper()
        s = _re.sub(r"(_USDC_PERP|-PERP|PERP|-USDT|USDT|-USDC|USDC|-USD|USD)$", "", s)
        s = _re.sub(r"^(1000000|1000|K)(?=[A-Z])", "", s)
        return s.strip("-_")

    rows = []  # (venue, market, t_ms, rate_raw)
    # Backpack
    mk = J("https://api.backpack.exchange/api/v1/markets", "backpack_markets") or []
    bp = [m["symbol"] for m in mk if isinstance(m, dict) and str(m.get("marketType", "")).upper() == "PERP"]
    for s in bp:
        for off in range(0, 20000, 1000):
            d = J(f"https://api.backpack.exchange/api/v1/fundingRates?symbol={s}&limit=1000&offset={off}", "backpack_funding") or []
            got = [(  "backpack", s, ms(x.get("intervalEndTimestamp") or x.get("timestamp")), float(x["fundingRate"]))
                   for x in d if isinstance(x, dict) and x.get("fundingRate") is not None]
            rows += [g for g in got if A <= g[2] <= Z]
            if len(d) < 1000 or (got and min(g[2] for g in got) < A):
                break
            time.sleep(0.1)
    print(f"  backpack perps {len(bp)}, rows so far {len(rows)}", flush=True)
    # Extended
    mk = J("https://api.starknet.extended.exchange/api/v1/info/markets", "extended_markets") or {}
    ex = [m["name"] for m in (mk.get("data") or []) if isinstance(m, dict) and m.get("name") and m.get("active", True)]
    n0 = len(rows)
    for s in ex:
        end = Z
        for _ in range(12):
            d = J(f"https://api.starknet.extended.exchange/api/v1/info/{s}/funding?startTime={A}&endTime={end}", "extended_funding") or {}
            got = [("extended", s, ms(x.get("T") or x.get("t")), float(x["f"])) for x in (d.get("data") or [] if isinstance(d, dict) else [])
                   if isinstance(x, dict) and x.get("f") is not None]
            if not got:
                break
            rows += got
            first = min(g[2] for g in got)
            if first <= A or first >= end:
                break
            end = first - 1
            time.sleep(0.1)
    print(f"  extended markets {len(ex)}, rows {len(rows) - n0}", flush=True)
    # Pacifica
    inf = J("https://api.pacifica.fi/api/v1/info", "pacifica_info") or {}
    pc = [m["symbol"] for m in (inf.get("data") or []) if isinstance(m, dict) and m.get("symbol")]
    n0 = len(rows)
    for s in pc:
        cursor = None
        for _ in range(20):
            u = f"https://api.pacifica.fi/api/v1/funding_rate/history?symbol={s}&limit=4000" + (f"&cursor={cursor}" if cursor else "")
            d = J(u, "pacifica_funding") or {}
            items = d.get("data") or [] if isinstance(d, dict) else []
            got = [("pacifica", s, ms(x.get("created_at") or x.get("t")), float(x["funding_rate"])) for x in items
                   if isinstance(x, dict) and x.get("funding_rate") is not None]
            rows += [g for g in got if A <= g[2] <= Z]
            cursor = d.get("next_cursor") if isinstance(d, dict) else None
            if not got or not cursor or not d.get("has_more", True) or min(g[2] for g in got) < A:
                break
            time.sleep(0.1)
    print(f"  pacifica markets {len(pc)}, rows {len(rows) - n0}", flush=True)
    # Hyperliquid, coins some venue lists
    want = {norm(s) for s in bp + ex + pc}
    hl = [u["name"] for u in (get(HL, {"type": "meta"}) or {}).get("universe") or [] if norm(u["name"]) in want]
    n0 = len(rows)
    for c in hl:
        t = A
        while t < Z:
            f = get(HL, {"type": "fundingHistory", "coin": c, "startTime": t, "endTime": Z}) or []
            rows += [("hl", c, int(x["time"]), float(x["fundingRate"])) for x in f]
            if len(f) < 500:
                break
            t = int(f[-1]["time"]) + 1
            time.sleep(1.05)
        time.sleep(1.05)
    print(f"  hl coins {len(hl)}, rows {len(rows) - n0}", flush=True)
    save("batchnf17_funding.parquet", pd.DataFrame(rows, columns=["venue", "market", "t", "rate_raw"]).drop_duplicates(["venue", "market", "t"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf17_probe.json").write_text(json.dumps(probe, indent=1))
    print(f"  probe replies kept: {len(probe)}", flush=True)


NF18_ALIAS = {"ANTHROPIC": "ANTHROPIC", "ANTH": "ANTHROPIC", "ANT": "ANTHROPIC", "OPENAI": "OPENAI", "OAI": "OPENAI",
              "GOLD": "GOLD", "XAU": "GOLD", "XAUT": "GOLD", "SILVER": "SILVER", "XAG": "SILVER", "WTI": "WTI", "CL": "WTI",
              "OIL": "WTI", "USOIL": "WTI", "BRENTOIL": "BRENT", "BZ": "BRENT", "US500": "SP500", "USA500": "SP500",
              "USTECH": "NDX", "USA100": "NDX", "SMALL2000": "R2000", "GAS": "NATGAS", "NATGAS": "NATGAS", "PLATINUM": "PLATINUM",
              "XPT": "PLATINUM", "PALLADIUM": "PALLADIUM", "XPD": "PALLADIUM", "TENCENT": "TENCENT", "TCNT": "TENCENT",
              "SKHYNIX": "SKHYNIX", "SKHX": "SKHYNIX"}


def nf18_key(name):
    s = str(name).upper().split(":")[-1]
    s = s[:-len("_USDT_PERP")] if s.endswith("_USDT_PERP") else s
    return NF18_ALIAS.get(s, s)


def job_ubatchnf18():
    """Batch NF18: hourly candles (last 5,000 hours) for HIP-3 markets whose key appears on >= 2 venues (HIP-3 dexes + GRVT), and GRVT
    hourly klines for the matching GRVT perps."""
    now = int(time.time() * 1000)
    start = now - 5000 * 3600 * 1000
    main = {u["name"].upper() for u in (get(HL, {"type": "meta"}) or {}).get("universe") or []}
    dexes = [d.get("name") for d in (get(HL, {"type": "perpDexs"}) or []) if isinstance(d, dict) and d.get("name")]
    hip = []
    for dx in dexes:
        for u in (get(HL, {"type": "meta", "dex": dx}) or {}).get("universe") or []:
            if not u.get("isDelisted"):
                hip.append((dx, u["name"]))
        time.sleep(0.5)
    st, ins = req("https://market-data.grvt.io/full/v1/all_instruments", {"kind": ["PERPETUAL"], "is_active": True}, 40, {"Accept": "application/json"})
    grvt = [x["instrument"] for x in ((ins or {}).get("result") or []) if isinstance(x, dict) and x.get("instrument")] if st == 200 else []
    save("batchnf18_grvt_classes.json", {x["instrument"]: x.get("asset_class") for x in ((ins or {}).get("result") or [])
                                          if isinstance(x, dict) and x.get("instrument")} if st == 200 else {})
    save("batchnf18_main_perps.json", sorted(main))
    venues_by_key = {}
    for dx, n in hip:
        venues_by_key.setdefault(nf18_key(n), set()).add(dx)
    for s in grvt:
        venues_by_key.setdefault(nf18_key(s), set()).add("grvt")
    keys = {k for k, v in venues_by_key.items() if len(v) >= 2 and k not in main}
    print(f"  HIP-3 dexes {len(dexes)}, markets {len(hip)}; GRVT {len(grvt)}; shared non-crypto keys {len(keys)}", flush=True)
    rows = []
    for dx, n in hip:
        if nf18_key(n) not in keys:
            continue
        c = get(HL, {"type": "candleSnapshot", "req": {"coin": n, "interval": "1h", "startTime": start, "endTime": now}}) or []
        rows += [(dx, n, nf18_key(n), int(x["t"]), float(x["o"]), float(x["h"]), float(x["l"]), float(x["c"]), float(x["v"]) * float(x["c"])) for x in c]
        time.sleep(1.05)
    cols = ["venue", "market", "key", "t", "o", "h", "l", "c", "v_usd"]
    save("batchnf18_hip3_1h.parquet", pd.DataFrame(rows, columns=cols))
    rows = []
    for s in grvt:
        if nf18_key(s) not in keys:
            continue
        end = now * 1_000_000
        for _ in range(8):
            st, d = req("https://market-data.grvt.io/full/v1/kline", {"instrument": s, "interval": "CI_1_H", "type": "TRADE",
                        "start_time": str(start * 1_000_000), "end_time": str(end), "limit": 1000}, 40, {"Accept": "application/json"})
            got = []
            for x in ((d or {}).get("result") or []) if st == 200 else []:
                try:
                    got.append(("grvt", s, nf18_key(s), int(int(x["open_time"]) // 1_000_000), float(x["open"]), float(x["high"]),
                                float(x["low"]), float(x["close"]), float(x.get("volume_q") or 0)))
                except Exception:  # noqa: BLE001
                    pass
            if not got:
                break
            rows += got
            first = min(g[3] for g in got)
            if first <= start or first * 1_000_000 >= end:
                break
            end = first * 1_000_000 - 1
            time.sleep(0.2)
    save("batchnf18_grvt_1h.parquet", pd.DataFrame(rows, columns=cols).drop_duplicates(["market", "t"]))


def job_ubatchnf19():
    """Batch NF19: hourly candles (last 5,000 hours) for every hyna market, HL spot USDC books that map to a main perp, GRVT crypto perps
    whose base is a main perp, and the HL main perps of all those coins."""
    import re as _re

    def norm(s):
        s = str(s).upper().split(":")[-1]
        s = _re.sub(r"(_USDT_PERP|_USDC_PERP|-PERP|PERP|-USDT|USDT|-USDC|USDC|-USD|USD)$", "", s)
        s = _re.sub(r"^(1000000|1000|K)(?=[A-Z])", "", s)
        return s.strip("-_")

    now = int(time.time() * 1000)
    start = now - 5000 * 3600 * 1000
    cols = ["venue", "market", "key", "t", "o", "h", "l", "c", "v_usd"]
    meta = (get(HL, {"type": "meta"}) or {}).get("universe") or []
    main = {norm(u["name"]): u["name"] for u in meta if not u.get("isDelisted")}
    save("batchnf19_main_perps.json", sorted(main))

    def hl_candles(coin, venue, key):
        c = get(HL, {"type": "candleSnapshot", "req": {"coin": coin, "interval": "1h", "startTime": start, "endTime": now}}) or []
        time.sleep(1.05)
        return [(venue, coin, key, int(x["t"]), float(x["o"]), float(x["h"]), float(x["l"]), float(x["c"]), float(x["v"]) * float(x["c"])) for x in c]

    need = set()
    rows = []
    for u in (get(HL, {"type": "meta", "dex": "hyna"}) or {}).get("universe") or []:
        k = norm(u["name"])
        rows += hl_candles(u["name"], "hyna", k)
        need.add(k)
    save("batchnf19_hyna_1h.parquet", pd.DataFrame(rows, columns=cols))

    sm = get(HL, {"type": "spotMeta"}) or {}
    toks = {t["index"]: t["name"] for t in sm.get("tokens") or []}
    rows = []
    for p in sm.get("universe") or []:
        tk = p.get("tokens") or []
        if len(tk) != 2 or toks.get(tk[1]) != "USDC":
            continue
        nm = str(toks.get(tk[0], "")).upper()
        k = nm[1:] if nm.startswith("U") and nm[1:] in main else nm if nm in main else None
        if k:
            rows += hl_candles(p["name"], "hlspot", k)
            need.add(k)
    save("batchnf19_hlspot_1h.parquet", pd.DataFrame(rows, columns=cols))

    st, ins = req("https://market-data.grvt.io/full/v1/all_instruments", {"kind": ["PERPETUAL"], "is_active": True}, 40, {"Accept": "application/json"})
    gl = [(x["instrument"], norm(x.get("base") or x["instrument"])) for x in ((ins or {}).get("result") or []) if st == 200 and isinstance(x, dict)
          and x.get("instrument") and str(x.get("asset_class", "")).upper() == "CRYPTO"]
    rows = []
    for s, k in gl:
        if k not in main:
            continue
        need.add(k)
        end = now * 1_000_000
        for _ in range(8):
            st, d = req("https://market-data.grvt.io/full/v1/kline", {"instrument": s, "interval": "CI_1_H", "type": "TRADE",
                        "start_time": str(start * 1_000_000), "end_time": str(end), "limit": 1000}, 40, {"Accept": "application/json"})
            got = []
            for x in ((d or {}).get("result") or []) if st == 200 else []:
                try:
                    got.append(("grvt", s, k, int(int(x["open_time"]) // 1_000_000), float(x["open"]), float(x["high"]), float(x["low"]),
                                float(x["close"]), float(x.get("volume_q") or 0)))
                except Exception:  # noqa: BLE001
                    pass
            if not got:
                break
            rows += got
            first = min(g[3] for g in got)
            if first <= start or first * 1_000_000 >= end:
                break
            end = first * 1_000_000 - 1
            time.sleep(0.2)
    save("batchnf19_grvt_1h.parquet", pd.DataFrame(rows, columns=cols).drop_duplicates(["market", "t"]))

    rows = []
    for k in sorted(need):
        if k in main:
            rows += hl_candles(main[k], "hlmain", k)
    print(f"  main perps fetched {len({r[1] for r in rows})}", flush=True)
    save("batchnf19_hlmain_1h.parquet", pd.DataFrame(rows, columns=cols))


def job_ubatchnf20():
    """Batch NF20 Stage 0 + data: daily dTAO subnet state from the public Bittensor archive node (2025-03-01..2026-11-25).
    Installs the bittensor SDK at runtime (not a project dependency). Probe notes go to batchnf20_probe.json."""
    import subprocess
    import sys as _sys
    probe = {"steps": []}

    def note(**k):
        probe["steps"].append(k)
        print("  " + json.dumps(k)[:300], flush=True)

    def done():
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "batchnf20_probe.json").write_text(json.dumps(probe, indent=1, default=str))

    r = subprocess.run(["uv", "pip", "install", "--python", _sys.executable, "bittensor>=9,<11"], capture_output=True, text=True)
    note(step="install", rc=r.returncode, tail=(r.stdout + r.stderr)[-600:])
    try:
        import bittensor as bt  # noqa: PLC0415
    except Exception as e:  # noqa: BLE001
        note(step="import", error=repr(e))
        done()
        return
    st = None
    for net in ("archive", "wss://archive.chain.opentensor.ai:443"):
        try:
            st = bt.Subtensor(network=net)
            note(step="connect", network=net, head=st.get_current_block())
            break
        except Exception as e:  # noqa: BLE001
            note(step="connect", network=net, error=repr(e)[:300])
    if st is None:
        done()
        return
    head = st.get_current_block()

    def ts_of(b):
        try:
            h = st.substrate.get_block_hash(b)
            v = st.substrate.query("Timestamp", "Now", block_hash=h)
            return int(getattr(v, "value", v)) // 1000
        except Exception:  # noqa: BLE001
            return None

    t_head = ts_of(head) or int(time.time())

    def block_at(ts):
        b = head - (t_head - ts) // 12
        for _ in range(4):  # correct the 12 s estimate
            t = ts_of(b)
            if t is None:
                return b
            b -= (t - ts) // 12
            if abs(t - ts) < 120:
                break
        return int(b)

    f = lambda x: float(getattr(x, "tao", x)) if x is not None else None  # noqa: E731
    cols = ["day", "block", "netuid", "tao_in", "alpha_in", "alpha_out", "alpha_out_emission", "tao_in_emission", "price",
            "registered_at", "name"]
    # addendum 1: weekly snapshots, back-off on the archive node's rate limit, resume from rows already saved
    old = OUT / "batchnf20_subnets_1d.parquet"
    prev = pd.read_parquet(old) if old.exists() else pd.DataFrame(columns=cols)
    have = set(prev["day"].astype(str))
    rows, fails, t_end = [tuple(r) for r in prev[cols].itertuples(index=False)], 0, time.time() + 150 * 60
    days = list(pd.date_range("2025-03-01", "2026-11-25", freq="7D", tz="UTC"))
    for i, day in enumerate(days):
        if str(day.date()) in have:
            continue
        if time.time() > t_end:
            note(step="time_budget_reached", day=str(day.date()))
            break
        ts = int(day.timestamp())
        b = head - (t_head - ts) // 12
        subs, wait = None, 30
        for k in range(7):
            try:
                t = ts_of(b)
                if t is not None and abs(t - ts) > 300:
                    b -= (t - ts) // 12
                subs = st.all_subnets(block=b) or []
                break
            except Exception as e:  # noqa: BLE001
                if k == 0 and fails < 5:
                    note(step="all_subnets", day=str(day.date()), block=b, error=repr(e)[:200])
                time.sleep(wait)
                wait = min(wait * 2, 600)
        if not subs:
            fails += 1
            continue
        for s in subs:
            g = lambda k: getattr(s, k, None)  # noqa: E731
            rows.append((str(day.date()), b, int(g("netuid")), f(g("tao_in")), f(g("alpha_in")), f(g("alpha_out")),
                         f(g("alpha_out_emission")), f(g("tao_in_emission")), f(g("price")), g("network_registered_at"),
                         str(g("subnet_name") or "")))
        if i % 10 == 9:
            save("batchnf20_subnets_1d.parquet", pd.DataFrame(rows, columns=cols))
            done()
        time.sleep(20)
    note(step="summary", rows=len(rows), fails=fails)
    save("batchnf20_subnets_1d.parquet", pd.DataFrame(rows, columns=cols))
    done()


def job_ubatchnf23():
    """Batch NF23: Lighter and Paradex daily (full) and hourly (2026-03-01..) candles; several parameter variants, raw probes kept."""
    probe = {}
    A, Z = int(pd.Timestamp("2026-03-01", tz="UTC").timestamp()), int(pd.Timestamp("2026-11-26", tz="UTC").timestamp())
    D0 = int(pd.Timestamp("2024-01-01", tz="UTC").timestamp())

    def J(url, key=None):
        st, d = None, None
        for k in range(3):
            st, d = req(url, None, 40, {"Accept": "application/json"})
            if st == 429 or not isinstance(st, int):
                time.sleep(5 * (k + 1))
                continue
            break
        if key and key not in probe:
            probe[key] = {"url": url, "status": st, "head": json.dumps(d)[:1200] if d is not None and not isinstance(d, str) else str(d)[:1200]}
        return d if st == 200 else None

    def f(x):
        try:
            return float(x)
        except Exception:  # noqa: BLE001
            return None

    def ms(x):
        x = float(x)
        return int(x) if x > 1e11 else int(x * 1000)

    def save_v(name, recs):
        df = pd.DataFrame(recs, columns=["coin", "t", "o", "h", "l", "c", "v_usd"]).dropna().drop_duplicates(["coin", "t"])
        print(f"  {name}: markets {df.coin.nunique() if len(df) else 0}, rows {len(df)}", flush=True)
        save(f"batchnf23_{name}.parquet", df)

    def lrow(x):
        if isinstance(x, dict):
            t = x.get("timestamp") or x.get("t") or x.get("time")
            o, h, l, c = (f(x.get(k)) for k in ("open", "high", "low", "close"))
            q = f(x.get("volume1") or x.get("quote_volume") or x.get("volume_quote"))
            b = f(x.get("volume0") or x.get("volume") or x.get("base_volume")) or 0.0
            return (ms(t), o, h, l, c, q if q else b * (c or 0)) if t is not None and None not in (o, h, l, c) else None
        if isinstance(x, list) and len(x) >= 5:
            return (ms(x[0]), f(x[1]), f(x[2]), f(x[3]), f(x[4]), (f(x[5]) or 0) * (f(x[4]) or 0) if len(x) > 5 else 0.0)
        return None

    # --- Lighter
    base = "https://mainnet.zklighter.elliot.ai/api/v1"
    ob = J(f"{base}/orderBooks", "lighter_orderbooks") or {}
    mk = [(m.get("market_id"), m.get("symbol")) for m in (ob.get("order_books") or []) if isinstance(m, dict) and m.get("market_id") is not None]
    good = {}
    for name, res_variants, lo, step in (("lighter_1d", ["1d", "1440"], D0, 86400), ("lighter_1h", ["1h", "60"], A, 3600)):
        recs = []
        for mid, sym in mk:
            got_any = False
            for res, unit in ([good[name]] if name in good else [(r, u) for r in res_variants for u in (1, 1000)]):
                end = Z
                rows = []
                for _ in range(12):
                    st0 = max(lo, end - 2000 * step)
                    u = f"{base}/candlesticks?market_id={mid}&resolution={res}&start_timestamp={st0 * unit}&end_timestamp={end * unit}&count_back=2000"
                    d = J(u, f"{name}:{res}:{unit}")
                    items = (d or {}).get("candlesticks") or (d or {}).get("candles") or [] if isinstance(d, dict) else []
                    rs = [r for r in (lrow(x) for x in items) if r]
                    if not rs:
                        break
                    rows += rs
                    first = min(r[0] for r in rs) // 1000
                    if first <= lo or first >= end:
                        break
                    end = first - 1
                    time.sleep(0.15)
                if rows:
                    good[name] = (res, unit)
                    recs += [(sym,) + r for r in rows]
                    got_any = True
                    break
            if not got_any and name not in good and mk.index((mid, sym)) >= 3:
                break  # no variant works for the first markets: give up on this file
        save_v(name, recs)

    # --- Paradex
    pb = "https://api.prod.paradex.trade/v1"
    mm = J(f"{pb}/markets", "paradex_markets") or {}
    syms = [m["symbol"] for m in (mm.get("results") or []) if isinstance(m, dict) and str(m.get("asset_kind")) == "PERP"]
    for name, res, lo, step in (("paradex_1d", 1440, D0, 86400), ("paradex_1h", 60, A, 3600)):
        recs = []
        for s in syms:
            end = Z
            for _ in range(12):
                st0 = max(lo, end - 1000 * step)
                d = J(f"{pb}/markets/klines?symbol={s}&resolution={res}&start_at={st0 * 1000}&end_at={end * 1000}", f"{name}:klines")
                items = (d or {}).get("results") or [] if isinstance(d, dict) else []
                rs = [r for r in (lrow(x) for x in items) if r]
                if not rs:
                    break
                recs += [(s.split("-")[0],) + r for r in rs]
                first = min(r[0] for r in rs) // 1000
                if first <= lo or first >= end:
                    break
                end = first - 1
                time.sleep(0.15)
            if not recs and syms.index(s) >= 3:
                break
        save_v(name, recs)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf23_probe.json").write_text(json.dumps(probe, indent=1))
    print(f"  probe replies kept: {len(probe)}", flush=True)


def job_ubatchnf25():
    """Batch NF25: daily perp-DEX volume. DefiLlama overview answers 402 (paid), so per-slug summaries are tried directly,
    plus Hyperliquid's own public stats file."""
    rows, probe = [], {}
    for slug in ("hyperliquid", "hyperliquid-perps", "aster", "aster-perps", "lighter", "lighter-perps", "paradex", "aevo", "drift-trade",
                 "extended", "pacifica", "edgex", "backpack"):
        st, d = req(f"https://api.llama.fi/summary/derivatives/{slug}?dataType=dailyVolume", None, 60)
        probe[slug] = st
        if st == 200 and isinstance(d, dict):
            rows += [(slug, "llama", int(t), float(v)) for t, v in d.get("totalDataChart") or [] if v is not None]
        time.sleep(0.5)
    for u in ("https://stats-data.hyperliquid.xyz/Mainnet/daily_usd_volume", "https://stats-data.hyperliquid.xyz/Mainnet/total_volume"):
        st, d = req(u, None, 60)
        probe[u] = st
        items = d.get("chart_data") if isinstance(d, dict) else d if isinstance(d, list) else []
        for x in items or []:
            try:
                t = int(pd.Timestamp(x.get("time")).timestamp())
                v = float(x.get("daily_usd_volume") or x.get("total_volume") or 0)
                rows.append(("hyperliquid", "hlstats:" + u.rsplit("/", 1)[-1], t, v))
            except Exception:  # noqa: BLE001
                pass
    print(f"  status: {probe}", flush=True)
    save("batchnf25_dex_volume.parquet", pd.DataFrame(rows, columns=["slug", "name", "t", "volume"]))


def job_ubatchnf27():
    """Batch NF27: Aster funding history (all perps, 2025-01-01..) and 1-minute klines +-35 min around settlements with |rate| >= 0.10%."""
    base = "https://fapi.asterdex.com/fapi/v1"
    info = get(f"{base}/exchangeInfo", tries=3) or {}
    syms = [s["symbol"] for s in info.get("symbols") or [] if s.get("contractType") == "PERPETUAL"]
    t0 = int(pd.Timestamp("2025-01-01", tz="UTC").timestamp() * 1000)
    t1 = int(pd.Timestamp("2026-11-26", tz="UTC").timestamp() * 1000)
    fr = []
    for s in syms:
        st = t0
        for _ in range(40):
            d = get(f"{base}/fundingRate?symbol={s}&startTime={st}&endTime={t1}&limit=1000", tries=3) or []
            if not d:
                break
            fr += [(s, int(x["fundingTime"]), float(x["fundingRate"])) for x in d if x.get("fundingRate") not in (None, "")]
            if len(d) < 1000:
                break
            st = int(d[-1]["fundingTime"]) + 1
            time.sleep(0.12)
        time.sleep(0.12)
    f = pd.DataFrame(fr, columns=["symbol", "t", "rate"]).drop_duplicates(["symbol", "t"])
    print(f"  Aster perps {len(syms)}, funding rows {len(f)}", flush=True)
    save("batchnf27_funding.parquet", f)
    ev = f[f["rate"].abs() >= 0.001]
    print(f"  settlements with |rate| >= 0.10%: {len(ev)}", flush=True)
    rows, t_end = [], time.time() + 140 * 60
    for s, t, _ in ev.itertuples(index=False):
        if time.time() > t_end:
            print("  time budget reached", flush=True)
            break
        m = (t // 60000) * 60000
        k = get(f"{base}/klines?symbol={s}&interval=1m&startTime={m - 36 * 60000}&endTime={m + 36 * 60000}&limit=80", tries=2) or []
        rows += [(s, int(t), int(x[0]), float(x[1]), float(x[2]), float(x[3]), float(x[4]), float(x[7])) for x in k]
        time.sleep(0.08)
    save("batchnf27_minutes.parquet", pd.DataFrame(rows, columns=["symbol", "settle_t", "t", "o", "h", "l", "c", "qv"]))


def job_ubatchnf29():
    """Batch NF29: HyperEVM pool swaps (last 5,000 minutes) for pools whose base has an HL market, plus HL 1m candles."""
    RPC = "https://rpc.hyperliquid.xyz/evm"
    probe = {}
    V3 = "0xc42079f94a6350d7e6235f29174924f928cc2ac818eb64fed8004e115fbcca67"
    SYNC = "0x1c411e9a96e071241c2f21f7726b17ae89e3cab4c78be50e062b03a9fffbbad1"

    def rpc(method, params, key=None):
        st, d = None, None
        for k in range(4):
            st, d = req(RPC, {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, 60, {"Accept": "application/json"})
            if st == 200 and isinstance(d, dict) and "result" in d:
                break
            time.sleep(2 * (k + 1))
        if key and key not in probe:
            probe[key] = {"status": st, "head": json.dumps(d)[:800] if d is not None and not isinstance(d, str) else str(d)[:800]}
        return d.get("result") if isinstance(d, dict) else None

    meta = (get(HL, {"type": "meta"}) or {}).get("universe") or []
    hl = {u["name"].upper() for u in meta if not u.get("isDelisted")}
    alias = {"WHYPE": "HYPE", "UBTC": "BTC", "UETH": "ETH", "USOL": "SOL", "UFART": "FARTCOIN", "UPUMP": "PUMP", "UXPL": "XPL"}
    stables = {"USDT0", "USDC", "USDE", "USDH", "USD₮0", "FEUSD", "USDHL"}
    pools = json.loads((OUT / "batchnf29_pools.json").read_text()) if (OUT / "batchnf29_pools.json").exists() else []
    for page in (range(1, 6) if not pools else []):
        d = get(f"{GT}/networks/hyperevm/pools?page={page}&include=base_token,quote_token,dex", tries=3, headers=GT_H) or {}
        if page == 1:
            probe["gt_pools"] = json.dumps(d)[:800]
        inc = {x["id"]: x.get("attributes", {}) for x in d.get("included") or []}
        for p in d.get("data") or []:
            a, r = p.get("attributes", {}), p.get("relationships", {})
            bt = inc.get(((r.get("base_token") or {}).get("data") or {}).get("id"), {})
            qt = inc.get(((r.get("quote_token") or {}).get("data") or {}).get("id"), {})
            bsym, qsym = str(bt.get("symbol", "")).upper(), str(qt.get("symbol", "")).upper()
            base = alias.get(bsym, bsym)
            if base in hl and qsym in stables:
                pools.append({"address": a.get("address"), "name": a.get("name"), "reserve_usd": a.get("reserve_in_usd"),
                              "dex": ((r.get("dex") or {}).get("data") or {}).get("id"), "base": base, "base_addr": bt.get("address"),
                              "quote": qsym, "quote_addr": qt.get("address"), "base_dec": bt.get("decimals"), "quote_dec": qt.get("decimals")})
        time.sleep(2.5)
    for p in [q for q in pools if q.get("token0") is None]:  # on-chain token0 and fee tier
        t0 = rpc("eth_call", [{"to": p["address"], "data": "0x0dfe1681"}, "latest"], "token0")
        fee = rpc("eth_call", [{"to": p["address"], "data": "0xddca3f43"}, "latest"], "fee")
        p["token0"] = ("0x" + t0[-40:]).lower() if isinstance(t0, str) and len(t0) >= 42 else None
        p["fee"] = int(fee, 16) / 1e6 if isinstance(fee, str) and fee not in ("0x", "") else None
    print(f"  pools kept {len(pools)}", flush=True)
    save("batchnf29_pools.json", pools)
    head = rpc("eth_blockNumber", [], "blocknumber")
    head = int(head, 16) if isinstance(head, str) else None
    if not head or not pools:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "batchnf29_probe.json").write_text(json.dumps(probe, indent=1))
        return

    def ts(b):
        r = rpc("eth_getBlockByNumber", [hex(b), False], "block")
        return int(r["timestamp"], 16) if isinstance(r, dict) and r.get("timestamp") else None

    # addendum 1: the public RPC refuses wide eth_getLogs ranges; use 50-block chunks, a 2,000-minute window, pacing and checkpoints
    t_head = ts(head)
    lo_t = t_head - 2000 * 60
    b, step = head, 5000
    marks = [(head, t_head)]
    while marks[-1][1] and marks[-1][1] > lo_t and b > step:
        b -= step
        t = ts(b)
        if t is None:
            break
        marks.append((b, t))
    lo_b = marks[-1][0]
    save("batchnf29_blocks.json", marks)
    addrs = [p["address"] for p in pools]
    rows, chunk, b0, fails, t_end = [], 50, lo_b, 0, time.time() + 140 * 60
    cols = ["pool", "block", "log_index", "topic0", "topics", "data", "tx"]
    while b0 <= head and time.time() < t_end:
        b1 = min(head, b0 + chunk - 1)
        st, d = req(RPC, {"jsonrpc": "2.0", "id": 1, "method": "eth_getLogs",
                          "params": [{"fromBlock": hex(b0), "toBlock": hex(b1), "address": addrs, "topics": [[V3, SYNC]]}]}, 30,
                    {"Accept": "application/json"})
        if "getlogs50" not in probe:
            probe["getlogs50"] = {"status": st, "head": json.dumps(d)[:600] if d is not None and not isinstance(d, str) else str(d)[:600]}
        logs = d.get("result") if isinstance(d, dict) else None
        if logs is None:
            fails += 1
            time.sleep(min(30, 2 * fails))
            if fails > 200:
                break
            continue
        for x in logs:
            rows.append((x["address"].lower(), int(x["blockNumber"], 16), int(x["logIndex"], 16), x["topics"][0],
                         "|".join(x["topics"][1:]), x["data"], x["transactionHash"]))
        b0 = b1 + 1
        if (b0 - lo_b) // chunk % 400 == 0:
            save("batchnf29_swaps.parquet", pd.DataFrame(rows, columns=cols))
        time.sleep(0.62)  # about 100 requests per minute
    print(f"  blocks {lo_b}..{head}, reached {b0}, logs {len(rows)}, failed calls {fails}", flush=True)
    save("batchnf29_swaps.parquet", pd.DataFrame(rows, columns=cols))
    now = int(time.time() * 1000)
    hrows = []
    for base in sorted({p["base"] for p in pools}):
        c = get(HL, {"type": "candleSnapshot", "req": {"coin": base, "interval": "1m", "startTime": now - 2100 * 60_000, "endTime": now}}) or []
        hrows += [(base, int(x["t"]), float(x["c"]), float(x["v"])) for x in c]
        time.sleep(1.05)
    save("batchnf29_hl_1m.parquet", pd.DataFrame(hrows, columns=["base", "t", "c", "v"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf29_probe.json").write_text(json.dumps(probe, indent=1))


def job_ubatchnf29gt():
    """Batch NF29 addendum 2: GeckoTerminal latest trades per pool (replaces RPC logs) + HL 1m candles over the trades' span."""
    pools = json.loads((OUT / "batchnf29_pools.json").read_text())
    rows, probe = [], {}
    for p in pools:
        d = get(f"{GT}/networks/hyperevm/pools/{p['address']}/trades", tries=4, headers=GT_H) or {}
        if "trades" not in probe:
            probe["trades"] = json.dumps(d)[:1500]
        for x in d.get("data") or []:
            a = x.get("attributes", {})
            rows.append({"pool": p["address"].lower(), "block": a.get("block_number"), "ts": a.get("block_timestamp"),
                         "tx": a.get("tx_hash"), "from": a.get("tx_from_address"), "kind": a.get("kind"),
                         "from_token": a.get("from_token_address"), "to_token": a.get("to_token_address"),
                         "price_from_usd": a.get("price_from_in_usd"), "price_to_usd": a.get("price_to_in_usd"),
                         "from_amt": a.get("from_token_amount"), "to_amt": a.get("to_token_amount"), "vol_usd": a.get("volume_in_usd")})
        time.sleep(2.5)
    df = pd.DataFrame(rows)
    print(f"  trades {len(df)} from {df['pool'].nunique() if len(df) else 0} pools", flush=True)
    save("batchnf29_gt_trades.parquet", df)
    if len(df):
        t0 = int(pd.to_datetime(df["ts"], utc=True).min().timestamp() * 1000) - 5 * 60_000
        now = int(time.time() * 1000)
        hrows = []
        for base in sorted({p["base"] for p in pools}):
            s = t0
            while s < now:
                c = get(HL, {"type": "candleSnapshot", "req": {"coin": base, "interval": "1m", "startTime": s, "endTime": min(now, s + 4000 * 60_000)}}) or []
                hrows += [(base, int(x["t"]), float(x["c"]), float(x["v"])) for x in c]
                s += 4000 * 60_000
                time.sleep(1.05)
        save("batchnf29_gt_hl_1m.parquet", pd.DataFrame(hrows, columns=["base", "t", "c", "v"]).drop_duplicates(["base", "t"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf29gt_probe.json").write_text(json.dumps(probe, indent=1))


D8_TITLES = {
    "BTC": "Bitcoin", "ETH": "Ethereum", "XRP": "XRP Ledger", "LTC": "Litecoin", "BCH": "Bitcoin Cash", "ADA": "Cardano (blockchain platform)",
    "DOGE": "Dogecoin", "DOT": "Polkadot (blockchain platform)", "SOL": "Solana (blockchain platform)", "LINK": "Chainlink (blockchain)",
    "XLM": "Stellar (payment network)", "TRX": "Tron (cryptocurrency)", "EOS": "EOS.IO", "XMR": "Monero", "ZEC": "Zcash",
    "DASH": "Dash (cryptocurrency)", "ETC": "Ethereum Classic", "NEO": "NEO (blockchain)", "IOTA": "IOTA (technology)", "XTZ": "Tezos",
    "ATOM": "Cosmos (blockchain)", "AVAX": "Avalanche (blockchain platform)", "SHIB": "Shiba Inu (cryptocurrency)", "MATIC": "Polygon (blockchain)",
    "UNI": "Uniswap", "AAVE": "Aave", "FIL": "Filecoin", "ALGO": "Algorand", "VET": "VeChain", "ICP": "Internet Computer",
    "NEAR": "Near Protocol", "BNB": "BNB (cryptocurrency)", "HBAR": "Hedera (distributed ledger)", "LUNA": "Terra (blockchain)",
    "ENS": "Ethereum Name Service", "PEPE": "Pepe (cryptocurrency)", "TON": "TON (blockchain)", "SUI": "Sui (blockchain)",
    "APT": "Aptos (blockchain)", "ARB": "Arbitrum", "OP": "Optimism (blockchain)", "BAT": "Basic Attention Token", "MANA": "Decentraland",
    "SAND": "The Sandbox (video game)", "AXS": "Axie Infinity", "GRT": "The Graph (blockchain)", "MKR": "MakerDAO", "COMP": "Compound (finance)",
    "KSM": "Kusama (blockchain)", "WAVES": "Waves (blockchain)", "QTUM": "Qtum", "ICX": "ICON (blockchain)", "ONT": "Ontology (blockchain)",
    "HYPE": "Hyperliquid", "WLD": "World (blockchain)", "TRUMP": "$Trump", "BONK": "Bonk (cryptocurrency)", "FLOW": "Flow (blockchain)",
    "CHZ": "Chiliz", "EGLD": "MultiversX", "THETA": "Theta Network", "STX": "Stacks (blockchain)", "INJ": "Injective (blockchain)",
    "RNDR": "Render Network", "FET": "Fetch.ai", "XEM": "NEM (cryptocurrency)", "ZIL": "Zilliqa", "LDO": "Lido Finance",
    "CRV": "Curve Finance", "SNX": "Synthetix", "1INCH": "1inch", "GALA": "Gala Games", "IMX": "Immutable (company)", "FTM": "Fantom (blockchain)",
    "KAS": "Kaspa", "WIF": "Dogwifhat", "TAO": "Bittensor", "ONDO": "Ondo Finance", "ENA": "Ethena", "PENDLE": "Pendle Finance",
}


def job_ubatchd8():
    """Batch D8: Wikipedia daily pageviews (canonical + all redirects) for coin articles, 2015-07-01..2026-11-27."""
    W = "https://en.wikipedia.org/w/api.php"
    PV = "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{}/daily/20150701/20261127"
    H = {"User-Agent": "long-convexity-research/1.0 (public research script)", "Accept": "application/json"}
    import urllib.parse as up
    rows, titles = [], {}
    for tk, title in D8_TITLES.items():
        q = f"{W}?action=query&format=json&redirects=1&prop=redirects&rdlimit=max&titles={up.quote(title)}"
        d = get(q, tries=3, headers=H) or {}
        pages = list(((d.get("query") or {}).get("pages") or {}).values())
        if not pages or "missing" in pages[0]:
            titles[tk] = {"asked": title, "canonical": None}
            continue
        canon = pages[0]["title"]
        reds = [r["title"] for r in pages[0].get("redirects") or []]
        titles[tk] = {"asked": title, "canonical": canon, "redirects": len(reds)}
        tot = {}
        for t in [canon] + reds:
            j = get(PV.format(up.quote(t.replace(" ", "_"), safe="")), tries=2, headers=H, pause=1.0) or {}
            for it in j.get("items") or []:
                tot[it["timestamp"][:8]] = tot.get(it["timestamp"][:8], 0) + int(it["views"])
            time.sleep(0.05)
        rows += [(tk, k, v) for k, v in tot.items()]
        print(f"  {tk}: {canon} (+{len(reds)} redirects), days {len(tot)}", flush=True)
    df = pd.DataFrame(rows, columns=["ticker", "day", "views"])
    df["day"] = pd.to_datetime(df["day"], format="%Y%m%d")
    save("batchd8_pageviews.parquet", df)
    save("batchd8_titles.json", titles)


def job_ubatchnf40():
    """Batch NF40: public trade tapes on Paradex (72h history), Lighter, Extended, Pacifica and HL (40-minute polling), plus 24h volume."""
    probe, rows, vols = {}, [], []
    J = {"Accept": "application/json"}

    def keep(k, st, d):
        if k not in probe:
            probe[k] = {"status": st, "head": json.dumps(d)[:1500] if isinstance(d, (dict, list)) else str(d)[:400]}

    # --- market lists and 24h volumes ---
    mk = {}
    st, d = req("https://api.prod.paradex.trade/v1/markets/summary?market=ALL", None, 60, J); keep("paradex_summary", st, d)
    xs = [x for x in (d or {}).get("results", []) if str(x.get("symbol", "")).endswith("-PERP")] if isinstance(d, dict) else []
    xs.sort(key=lambda x: -float(x.get("volume_24h") or 0))
    mk["paradex"] = [x["symbol"] for x in xs[:10]]
    vols += [("paradex", x["symbol"], float(x.get("volume_24h") or 0)) for x in xs[:10]]
    st, d = req("https://mainnet.zklighter.elliot.ai/api/v1/orderBookDetails", None, 60, J); keep("lighter_books", st, d)
    xs = (d or {}).get("order_book_details", []) if isinstance(d, dict) else []
    xs.sort(key=lambda x: -float(x.get("daily_quote_token_volume") or 0))
    mk["lighter"] = [(x.get("market_id"), x.get("symbol")) for x in xs[:10]]
    vols += [("lighter", str(x.get("symbol")), float(x.get("daily_quote_token_volume") or 0)) for x in xs[:10]]
    st, d = req("https://api.starknet.extended.exchange/api/v1/info/markets", None, 60, J); keep("extended_markets", st, d)
    xs = (d or {}).get("data", []) if isinstance(d, dict) else []
    xs = [x for x in xs if isinstance(x, dict)]
    xs.sort(key=lambda x: -float(((x.get("marketStats") or {}).get("dailyVolume")) or 0))
    mk["extended"] = [x.get("name") for x in xs[:10]]
    vols += [("extended", str(x.get("name")), float(((x.get("marketStats") or {}).get("dailyVolume")) or 0)) for x in xs[:10]]
    st, d = req("https://api.pacifica.fi/api/v1/info/prices", None, 60, J); keep("pacifica_prices", st, d)
    xs = (d or {}).get("data", []) if isinstance(d, dict) else []
    xs = [x for x in xs if isinstance(x, dict)]
    xs.sort(key=lambda x: -float(x.get("volume_24h") or 0))
    mk["pacifica"] = [x.get("symbol") for x in xs[:10]]
    vols += [("pacifica", str(x.get("symbol")), float(x.get("volume_24h") or 0)) for x in xs[:10]]
    st, d = req(HL, {"type": "metaAndAssetCtxs"}, 60, J); keep("hl_ctx", st, d)
    try:
        uni, ctx = d[0]["universe"], d[1]
        hx = sorted([(u["name"], float(c.get("dayNtlVlm") or 0)) for u, c in zip(uni, ctx)], key=lambda z: -z[1])[:10]
    except Exception:  # noqa: BLE001
        hx = []
    mk["hl"] = [h[0] for h in hx]
    vols += [("hl", h[0], h[1]) for h in hx]
    print(f"  markets: { {k: len(v) for k, v in mk.items()} }", flush=True)

    # --- Paradex 72h history ---
    now = int(time.time() * 1000)
    for m in mk["paradex"]:
        cursor, n = None, 0
        while n < 60:
            url = f"https://api.prod.paradex.trade/v1/trades?market={m}&start_at={now - 72 * 3600_000}&end_at={now}&page_size=5000"
            if cursor:
                url += f"&cursor={cursor}"
            st, d = req(url, None, 60, J); keep("paradex_trades", st, d)
            res = (d or {}).get("results", []) if isinstance(d, dict) else []
            for x in res:
                rows.append(("paradex", m, str(x.get("id")), int(x.get("created_at") or 0), float(x.get("price") or 0),
                             float(x.get("size") or 0), str(x.get("side", "")).upper()))
            cursor = (d or {}).get("next") if isinstance(d, dict) else None
            n += 1
            if not cursor or not res:
                break
            time.sleep(0.3)

    # --- 40-minute polling for the others ---
    t_end = time.time() + 40 * 60
    while time.time() < t_end:
        for mid, sym in mk["lighter"]:
            st, d = req(f"https://mainnet.zklighter.elliot.ai/api/v1/recentTrades?market_id={mid}&limit=100", None, 30, J); keep("lighter_trades", st, d)
            for x in (d or {}).get("trades", []) if isinstance(d, dict) else []:
                side = "SELL" if x.get("is_maker_ask") else "BUY"  # maker ask filled -> taker bought
                rows.append(("lighter", str(sym), str(x.get("trade_id")), int(x.get("timestamp") or 0), float(x.get("price") or 0),
                             float(x.get("size") or 0), "BUY" if side == "SELL" else "SELL"))
        for m in mk["extended"]:
            st, d = req(f"https://api.starknet.extended.exchange/api/v1/info/{m}/trades", None, 30, J); keep("extended_trades", st, d)
            for x in (d or {}).get("data", []) if isinstance(d, dict) else []:
                rows.append(("extended", str(m), str(x.get("i")), int(x.get("T") or 0), float(x.get("p") or 0), float(x.get("q") or 0),
                             str(x.get("S", "")).upper()))
        for m in mk["pacifica"]:
            st, d = req(f"https://api.pacifica.fi/api/v1/trades?symbol={m}", None, 30, J); keep("pacifica_trades", st, d)
            for x in (d or {}).get("data", []) if isinstance(d, dict) else []:
                sd = str(x.get("side", "")).lower()
                rows.append(("pacifica", str(m), f"{x.get('created_at')}-{x.get('price')}-{x.get('amount')}-{sd}", int(x.get("created_at") or 0),
                             float(x.get("price") or 0), float(x.get("amount") or 0), "BUY" if ("long" in sd and "open" in sd) or ("short" in sd and "close" in sd) or sd == "bid" else "SELL"))
        for m in mk["hl"]:
            st, d = req(HL, {"type": "recentTrades", "coin": m}, 30, J); keep("hl_trades", st, d)
            for x in d if isinstance(d, list) else []:
                rows.append(("hl", m, str(x.get("tid")), int(x.get("time") or 0), float(x.get("px") or 0), float(x.get("sz") or 0),
                             "BUY" if x.get("side") == "B" else "SELL"))
        time.sleep(15)
    df = pd.DataFrame(rows, columns=["venue", "market", "id", "t", "price", "size", "taker_side"]).drop_duplicates(["venue", "market", "id"])
    print("  trades per venue:", df.groupby("venue").size().to_dict(), flush=True)
    save("batchnf40_trades.parquet", df)
    save("batchnf40_vol24h.parquet", pd.DataFrame(vols, columns=["venue", "market", "vol24h"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf40_probe.json").write_text(json.dumps(probe, indent=1))


def job_ubatchd9():
    """Batch D9: alternative.me Crypto Fear & Greed Index, full daily history."""
    d = get("https://api.alternative.me/fng/?limit=0&format=json", tries=4) or {}
    rows = [(int(x["timestamp"]), int(x["value"])) for x in d.get("data") or []]
    df = pd.DataFrame(rows, columns=["t", "value"])
    df["day"] = pd.to_datetime(df["t"], unit="s").dt.normalize()
    save("batchd9_fng.parquet", df.sort_values("day"))


def job_ubatchr3():
    """Batch R3: Binance USD-M 1h klines for perps first listed 2023-06..2026-10 (first two monthly files), from the S3 index."""
    import concurrent.futures as cf
    import zipfile
    import io as _io
    import xml.etree.ElementTree as ET
    s3, ns = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision", "{http://s3.amazonaws.com/doc/2006-03-01/}"

    def listing(prefix, delim=True):
        keys, marker = [], ""
        for _ in range(200):
            u = f"{s3}?prefix={prefix}" + ("&delimiter=/" if delim else "") + (f"&marker={marker}" if marker else "")
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
                    root = ET.fromstring(r.read())
            except Exception as e:  # noqa: BLE001
                print(f"  list fail {prefix}: {e}", flush=True)
                break
            got = [c.find(ns + "Prefix").text for c in root.findall(ns + "CommonPrefixes")] if delim else \
                  [c.find(ns + "Key").text for c in root.findall(ns + "Contents")]
            keys += got
            trunc = (root.find(ns + "IsTruncated").text or "").lower() == "true"
            if not trunc or not got:
                break
            marker = (root.find(ns + "NextMarker").text if root.find(ns + "NextMarker") is not None else got[-1])
        return keys

    syms = [p.rstrip("/").split("/")[-1] for p in listing("data/futures/um/monthly/klines/")]
    syms = [s for s in syms if s.endswith("USDT")]
    print(f"  USDT perps in index: {len(syms)}", flush=True)

    def first_files(sym):
        ks = sorted(k for k in listing(f"data/futures/um/monthly/klines/{sym}/1h/", delim=False) if k.endswith(".zip"))
        return sym, ks

    news = []
    with cf.ThreadPoolExecutor(16) as ex:
        for sym, ks in ex.map(first_files, syms):
            if ks and ks[0].split("-1h-")[-1][:7] >= "2023-06":
                news.append((sym, ks[:2]))
    print(f"  new listings since 2023-06: {len(news)}", flush=True)

    def one(item):
        sym, ks = item
        rows = []
        for k in ks:
            try:
                with urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/{k}", headers=UA), timeout=60) as r:
                    z = zipfile.ZipFile(_io.BytesIO(r.read()))
                    txt = z.read(z.namelist()[0]).decode()
            except Exception:  # noqa: BLE001
                continue
            for ln in txt.splitlines():
                f = ln.split(",")
                if not f or not f[0].strip().isdigit():
                    continue
                ts = int(f[0])
                ts = ts // 1000 if ts > 10**14 else ts
                rows.append((sym, ts, float(f[1]), float(f[2]), float(f[3]), float(f[4]), float(f[7])))
        return rows

    out = []
    with cf.ThreadPoolExecutor(16) as ex:
        for r in ex.map(one, news):
            out += r
    save("batchr3_binance_new_1h.parquet", pd.DataFrame(out, columns=["coin", "t", "o", "h", "l", "c", "v_usd"]))


def job_ubatchnf41():
    """Batch NF41: GPU-rental / DePIN snapshots (Vast.ai offers, Akash GPU prices + availability + dashboard, io.net explorer)."""
    import urllib.parse as up
    probe, out = {}, {}
    J = {"Accept": "application/json"}
    urls = {
        "vast_rentable": "https://console.vast.ai/api/v0/bundles/?q=" + up.quote(json.dumps({"rentable": {"eq": True}, "limit": 5000})),
        "vast_rented": "https://console.vast.ai/api/v0/bundles/?q=" + up.quote(json.dumps({"rented": {"eq": True}, "rentable": {"eq": False}, "limit": 5000})),
        "akash_gpu_prices": "https://console-api.akash.network/v1/gpu-prices",
        "akash_gpu": "https://console-api.akash.network/v1/gpu",
        "akash_dashboard": "https://console-api.akash.network/v1/dashboard-data",
        "akash_capacity": "https://console-api.akash.network/v1/network-capacity",
        "ionet_devices": "https://api.io.solutions/v1/io-explorer/network/devices-summary",
        "ionet_stats": "https://api.io.solutions/v1/io-explorer/network/info",
    }
    for k, u in urls.items():
        st, d = req(u, None, 90, J)
        probe[k] = {"status": st, "head": json.dumps(d)[:2000] if isinstance(d, (dict, list)) else str(d)[:400]}
        if st == 200 and isinstance(d, (dict, list)):
            out[k] = d
        time.sleep(2)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf41_snap.json").write_text(json.dumps({"fetched": int(time.time()), "data": out}))
    (OUT / "batchnf41_probe.json").write_text(json.dumps(probe, indent=1))
    print("  got:", {k: (len(v) if isinstance(v, list) else len(v.get("offers", v)) if isinstance(v, dict) else 0) for k, v in out.items()}, flush=True)


def job_ubatchd8w():
    """Batch D8 addendum 1: universe from Wikidata (P249 ticker + enwiki article, cryptocurrency/token), pageviews canonical+redirects."""
    import urllib.parse as up
    H = {"User-Agent": "long-convexity-research/1.0 (public research script)", "Accept": "application/sparql-results+json"}
    q = """SELECT ?item ?ticker ?article WHERE {
      ?item wdt:P249 ?ticker .
      ?item wdt:P31/wdt:P279* ?cls . VALUES ?cls { wd:Q13479982 wd:Q105604035 wd:Q115461224 }
      ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
    }"""
    d = get("https://query.wikidata.org/sparql?format=json&query=" + up.quote(q), tries=3, headers=H, timeout=120) or {}
    items = [(b["ticker"]["value"].upper().strip(), up.unquote(b["article"]["value"].rsplit("/", 1)[-1]).replace("_", " "))
             for b in (d.get("results") or {}).get("bindings", [])]
    print(f"  wikidata items {len(items)}", flush=True)
    cand = {}
    for tk, title in items:
        if tk.isascii() and 1 <= len(tk) <= 10:
            cand.setdefault(tk, set()).add(title)
    for tk, title in D8_TITLES.items():
        cand.setdefault(tk, set()).add(title)
    W = "https://en.wikipedia.org/w/api.php"
    PV = "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{}/daily/20150701/20261127"
    HJ = {"User-Agent": H["User-Agent"], "Accept": "application/json"}
    rows, titles = [], {}
    for tk, ts in sorted(cand.items()):
        best = None
        for title in sorted(ts):
            dd = get(f"{W}?action=query&format=json&redirects=1&prop=redirects&rdlimit=max&titles={up.quote(title)}", tries=2, headers=HJ) or {}
            pages = list(((dd.get("query") or {}).get("pages") or {}).values())
            if not pages or "missing" in pages[0]:
                continue
            canon = pages[0]["title"]
            reds = [r["title"] for r in pages[0].get("redirects") or []]
            tot = {}
            for t in [canon] + reds:
                j = get(PV.format(up.quote(t.replace(" ", "_"), safe="")), tries=2, headers=HJ, pause=1.0) or {}
                for it in j.get("items") or []:
                    tot[it["timestamp"][:8]] = tot.get(it["timestamp"][:8], 0) + int(it["views"])
                time.sleep(0.03)
            score = sum(v for k, v in tot.items() if k >= "20200101")
            if best is None or score > best[0]:
                best = (score, canon, len(reds), tot)
        if best:
            titles[tk] = {"canonical": best[1], "redirects": best[2], "views_2020_26": best[0]}
            rows += [(tk, k, v) for k, v in best[3].items()]
    df = pd.DataFrame(rows, columns=["ticker", "day", "views"])
    df["day"] = pd.to_datetime(df["day"], format="%Y%m%d")
    print(f"  tickers with pageviews {df['ticker'].nunique()}", flush=True)
    save("batchd8w_pageviews.parquet", df)
    save("batchd8w_titles.json", titles)


NF40_NONCRYPTO = {"NVDA", "SPY", "QQQ", "XAU", "XAG", "TSLA", "AAPL", "MSFT", "AMZN", "GOOGL", "META", "MU", "COIN", "HOOD", "MSTR",
                  "PAXG", "EURUSD", "GBPUSD", "USDJPY", "WTI", "BRENT", "CL", "GOLD", "SILVER", "NDX", "SPX", "CRCL", "AMD", "PLTR", "INTC",
                  "SPCX", "ANT", "SKHYNIX", "SAMSUNG", "OPENAI", "ANTHROPIC", "SPACEX", "NFLX", "BABA", "XAUT", "EWY", "EWJ", "KOSPI", "NIKKEI", "DXY"}


def job_ubatchnf40s2():
    """Batch NF40 Stage 2: 60-minute trade tapes, crypto markets only, fixed endpoints (Paradex, Lighter, Extended, Pacifica)."""
    probe, rows, vols = {}, [], []
    J = {"Accept": "application/json"}
    session = time.strftime("%Y-%m-%d", time.gmtime())

    def keep(k, st, d):
        if k not in probe:
            probe[k] = {"status": st, "head": json.dumps(d)[:1500] if isinstance(d, (dict, list)) else str(d)[:400]}

    def crypto(sym):
        b = str(sym).upper().split("-")[0].split("_")[0].split("/")[0]
        return b not in NF40_NONCRYPTO

    mk = {}
    st, d = req("https://api.prod.paradex.trade/v1/markets/summary?market=ALL", None, 60, J); keep("paradex_summary", st, d)
    xs = [x for x in (d or {}).get("results", []) if str(x.get("symbol", "")).endswith("-PERP") and crypto(x.get("symbol"))] if isinstance(d, dict) else []
    xs.sort(key=lambda x: -float(x.get("volume_24h") or 0))
    mk["paradex"] = [x["symbol"] for x in xs[:10]]
    vols += [("paradex", x["symbol"], float(x.get("volume_24h") or 0)) for x in xs[:10]]
    st, d = req("https://mainnet.zklighter.elliot.ai/api/v1/orderBookDetails", None, 60, J); keep("lighter_books", st, d)
    xs = [x for x in ((d or {}).get("order_book_details", []) if isinstance(d, dict) else []) if crypto(x.get("symbol"))]
    xs.sort(key=lambda x: -float(x.get("daily_quote_token_volume") or 0))
    mk["lighter"] = [(x.get("market_id"), x.get("symbol")) for x in xs[:10]]
    vols += [("lighter", str(x.get("symbol")), float(x.get("daily_quote_token_volume") or 0)) for x in xs[:10]]
    st, d = req("https://api.starknet.extended.exchange/api/v1/info/markets", None, 60, J); keep("extended_markets", st, d)
    xs = [x for x in ((d or {}).get("data", []) if isinstance(d, dict) else []) if isinstance(x, dict) and crypto(x.get("name"))
          and str(x.get("category", "Crypto")).lower() in ("crypto", "")]
    xs.sort(key=lambda x: -float(((x.get("marketStats") or {}).get("dailyVolume")) or 0))
    mk["extended"] = [x.get("name") for x in xs[:10]]
    vols += [("extended", str(x.get("name")), float(((x.get("marketStats") or {}).get("dailyVolume")) or 0)) for x in xs[:10]]
    st, d = req("https://api.pacifica.fi/api/v1/info/prices", None, 60, J); keep("pacifica_prices", st, d)
    xs = [x for x in ((d or {}).get("data", []) if isinstance(d, dict) else []) if isinstance(x, dict) and crypto(x.get("symbol"))]
    xs.sort(key=lambda x: -float(x.get("volume_24h") or 0))
    mk["pacifica"] = [x.get("symbol") for x in xs[:10]]
    vols += [("pacifica", str(x.get("symbol")), float(x.get("volume_24h") or 0) * float(x.get("mark") or 1)) for x in xs[:10]]
    print(f"  markets: {mk}", flush=True)
    t_end = time.time() + 60 * 60
    while time.time() < t_end:
        for m in mk["paradex"]:
            st, d = req(f"https://api.prod.paradex.trade/v1/trades?market={m}&page_size=100", None, 30, J); keep("paradex_trades", st, d)
            for x in (d or {}).get("results", []) if isinstance(d, dict) else []:
                rows.append(("paradex", m, str(x.get("id")), int(x.get("created_at") or 0), float(x.get("price") or 0),
                             float(x.get("size") or 0), str(x.get("side", "")).upper()))
        for mid, sym in mk["lighter"]:
            st, d = req(f"https://mainnet.zklighter.elliot.ai/api/v1/recentTrades?market_id={mid}&limit=100", None, 30, J); keep("lighter_trades", st, d)
            for x in (d or {}).get("trades", []) if isinstance(d, dict) else []:
                rows.append(("lighter", str(sym), str(x.get("trade_id")), int(x.get("timestamp") or 0), float(x.get("price") or 0),
                             float(x.get("size") or 0), "BUY" if x.get("is_maker_ask") else "SELL"))
        for m in mk["extended"]:
            st, d = req(f"https://api.starknet.extended.exchange/api/v1/info/markets/{m}/trades", None, 30, J); keep("extended_trades", st, d)
            for x in (d or {}).get("data", []) if isinstance(d, dict) else []:
                rows.append(("extended", str(m), str(x.get("i")), int(x.get("T") or 0), float(x.get("p") or 0), float(x.get("q") or 0),
                             str(x.get("S", "")).upper()))
        for m in mk["pacifica"]:
            st, d = req(f"https://api.pacifica.fi/api/v1/trades?symbol={m}", None, 30, J); keep("pacifica_trades", st, d)
            for x in (d or {}).get("data", []) if isinstance(d, dict) else []:
                if x.get("event_type") != "fulfill_taker":
                    continue
                sd = str(x.get("side", "")).lower()
                buy = sd in ("open_long", "close_short", "bid", "buy")
                rows.append(("pacifica", str(m), f"{x.get('created_at')}-{x.get('price')}-{x.get('amount')}-{sd}", int(x.get("created_at") or 0),
                             float(x.get("price") or 0), float(x.get("amount") or 0), "BUY" if buy else "SELL"))
        time.sleep(10)
    df = pd.DataFrame(rows, columns=["venue", "market", "id", "t", "price", "size", "taker_side"]).drop_duplicates(["venue", "market", "id"])
    df["session"] = session
    print("  trades per venue:", df.groupby("venue").size().to_dict(), flush=True)
    p = OUT / "batchnf40s2_trades.parquet"
    old = pd.read_parquet(p) if p.exists() else df.iloc[0:0]
    save("batchnf40s2_trades.parquet", pd.concat([old[old["session"] != session], df], ignore_index=True))
    vv = pd.DataFrame(vols, columns=["venue", "market", "vol24h"]).assign(session=session)
    pv = OUT / "batchnf40s2_vol24h.parquet"
    oldv = pd.read_parquet(pv) if pv.exists() else vv.iloc[0:0]
    save("batchnf40s2_vol24h.parquet", pd.concat([oldv[oldv["session"] != session], vv], ignore_index=True))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"batchnf40s2_probe_{session}.json").write_text(json.dumps(probe, indent=1))


def job_ubatchr5():
    """Batch R5: Paradex hourly klines 2024-01-01..2026-03-01 for every perp (backwards paging, empty windows skipped)."""
    pb = "https://api.prod.paradex.trade/v1"
    lo, Z, step = int(pd.Timestamp("2024-01-01", tz="UTC").timestamp()), int(pd.Timestamp("2026-03-01", tz="UTC").timestamp()), 3600
    st, mm = req(f"{pb}/markets", None, 60, {"Accept": "application/json"})
    syms = [m["symbol"] for m in ((mm or {}).get("results") or []) if isinstance(m, dict) and str(m.get("asset_kind")) == "PERP"]
    print(f"  paradex perps {len(syms)}", flush=True)
    recs, probe = [], {}
    for s in syms:
        end = Z
        for _ in range(25):
            st0 = max(lo, end - 1000 * step)
            st, d = req(f"{pb}/markets/klines?symbol={s}&resolution=60&start_at={st0 * 1000}&end_at={end * 1000}", None, 40,
                        {"Accept": "application/json"})
            if s == syms[0] and "first" not in probe:
                probe["first"] = {"status": st, "head": json.dumps(d)[:800] if isinstance(d, (dict, list)) else str(d)[:300]}
            if st == 429:
                time.sleep(10)
                continue
            items = (d or {}).get("results") or [] if isinstance(d, dict) else []
            for x in items:
                if isinstance(x, list) and len(x) >= 6:
                    recs.append((s.split("-")[0], int(x[0]), float(x[1]), float(x[2]), float(x[3]), float(x[4]), float(x[5]) * float(x[4])))
            if st0 <= lo:
                break
            end = st0 - 1
            time.sleep(0.15)
    df = pd.DataFrame(recs, columns=["coin", "t", "o", "h", "l", "c", "v_usd"]).drop_duplicates(["coin", "t"])
    print(f"  rows {len(df)}, markets {df['coin'].nunique() if len(df) else 0}", flush=True)
    save("batchr5_paradex_1h.parquet", df)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchr5_probe.json").write_text(json.dumps(probe, indent=1))


def job_us2dmargin():
    """S2d addendum: do resting orders reserve margin on Hyperliquid? Public openOrders + clearinghouseState for active addresses."""
    J = {"Accept": "application/json"}
    st, d = req(HL, {"type": "metaAndAssetCtxs"}, 60, J)
    uni = d[0]["universe"] if isinstance(d, list) else []
    lev = {u["name"]: u.get("maxLeverage") for u in uni}
    coins = [u["name"] for u in uni if not u.get("isDelisted")][:30]
    users = {}
    t_end = time.time() + 10 * 60
    while time.time() < t_end:
        for c in coins:
            st, tr = req(HL, {"type": "recentTrades", "coin": c}, 30, J)
            for x in tr if isinstance(tr, list) else []:
                for u in x.get("users") or []:
                    users[u] = users.get(u, 0) + 1
        time.sleep(5)
    top = [u for u, _ in sorted(users.items(), key=lambda z: -z[1])][:400]
    print(f"  addresses seen {len(users)}, querying {len(top)}", flush=True)
    rows = []
    for u in top:
        st1, oo = req(HL, {"type": "openOrders", "user": u}, 30, J)
        st2, cs = req(HL, {"type": "clearinghouseState", "user": u}, 30, J)
        if not isinstance(oo, list) or not isinstance(cs, dict):
            continue
        rest = sum(float(o.get("sz", 0)) * float(o.get("limitPx", 0)) for o in oo)
        rest_lev = sum(float(o.get("sz", 0)) * float(o.get("limitPx", 0)) / max(float(lev.get(o.get("coin"), 1) or 1), 1.0) for o in oo)
        ms = cs.get("marginSummary") or {}
        pos = cs.get("assetPositions") or []
        pos_mu = sum(float((p.get("position") or {}).get("marginUsed", 0)) for p in pos)
        rows.append({"user": u, "n_orders": len(oo), "resting_notional": rest, "resting_over_maxlev": rest_lev,
                     "account_value": float(ms.get("accountValue", 0)), "total_margin_used": float(ms.get("totalMarginUsed", 0)),
                     "pos_margin_used": pos_mu, "withdrawable": float(cs.get("withdrawable", 0) or 0), "n_pos": len(pos),
                     "cross_mu": float((cs.get("crossMarginSummary") or {}).get("totalMarginUsed", 0))})
        time.sleep(0.3)
    save("s2d_margin_accounts.parquet", pd.DataFrame(rows))


def job_ubatchnf44():
    """Batch NF44: raw pages with per-sale data (CryptoRank Next.js __NEXT_DATA__ and others) for 2025-26 public token sales."""
    import re as _re
    H = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
         "Accept": "text/html,application/xhtml+xml,application/json"}
    urls = {
        "cr_ico_past": "https://cryptorank.io/ico?status=past",
        "cr_sonar": "https://cryptorank.io/fundraising-platforms/sonar",
        "cr_echo": "https://cryptorank.io/fundraising-platforms/echo",
        "cr_legion": "https://cryptorank.io/fundraising-platforms/legion",
        "cr_buidlpad": "https://cryptorank.io/fundraising-platforms/buidlpad",
        "cr_metadao": "https://cryptorank.io/fundraising-platforms/metadao",
        "cr_kaito": "https://cryptorank.io/fundraising-platforms/kaito-launchpad",
        "cr_coinbase": "https://cryptorank.io/fundraising-platforms/coinbase-token-sales",
        "cr_api_crowdsales": "https://api.cryptorank.io/v0/crowdsales?status=past&limit=500",
        "dropstab_ico": "https://dropstab.com/fundraising/ico",
        "coinlaunch_metadao": "https://coinlaunch.space/launchpads/metadao/",
        "coinlaunch_sonar": "https://coinlaunch.space/launchpads/sonar/",
        "coinlaunch_legion": "https://coinlaunch.space/launchpads/legion/",
        "coinlaunch_buidlpad": "https://coinlaunch.space/launchpads/buidlpad/",
    }
    out, probe = {}, {}
    for k, u in urls.items():
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60) as r:
                raw = r.read().decode("utf-8", "replace")
                st = r.status
        except urllib.error.HTTPError as e:
            raw, st = "", e.code
        except Exception as e:  # noqa: BLE001
            raw, st = "", type(e).__name__
        m = _re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', raw, _re.S)
        probe[k] = {"status": st, "bytes": len(raw), "next_data": bool(m)}
        out[k] = m.group(1) if m else raw[:400000]
        time.sleep(3)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf44_pages.json").write_text(json.dumps(out))
    (OUT / "batchnf44_probe.json").write_text(json.dumps(probe, indent=1))
    print("  probe:", probe, flush=True)


def job_ubatchnf45():
    """Batch NF45: Bittensor miner economics snapshot (finney): per-UID emission/incentive/registration block, burn, alpha price."""
    import subprocess
    import sys as _sys
    probe = {"steps": []}
    r = subprocess.run(["uv", "pip", "install", "--python", _sys.executable, "bittensor>=9,<11"], capture_output=True, text=True)
    probe["steps"].append({"install": r.returncode, "tail": (r.stdout + r.stderr)[-400:]})
    try:
        import bittensor as bt  # noqa: PLC0415
        st = bt.Subtensor(network="finney")
        head = st.get_current_block()
    except Exception as e:  # noqa: BLE001
        probe["steps"].append({"connect_error": repr(e)[:400]})
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "batchnf45_probe.json").write_text(json.dumps(probe, indent=1, default=str))
        return
    J = {"Accept": "application/json"}
    stc, ctx = req(HL, {"type": "metaAndAssetCtxs"}, 60, J)
    tao = None
    try:
        for u, c in zip(ctx[0]["universe"], ctx[1]):
            if u["name"] == "TAO":
                tao = float(c.get("midPx") or c.get("markPx"))
    except Exception:  # noqa: BLE001
        pass
    nets = st.get_subnets() if hasattr(st, "get_subnets") else list(range(1, 129))
    rows, subs = [], []
    for n in nets:
        if n == 0:
            continue
        try:
            mg = st.metagraph(netuid=n, lite=True)
            dyn = st.subnet(n)
            price = float(getattr(dyn, "price", 0) or 0)
            burn = float(st.recycle(n)) if hasattr(st, "recycle") else float("nan")
            tempo = int(getattr(dyn, "tempo", 360) or 360)
            subs.append({"netuid": n, "alpha_price_tao": price, "burn_tao": burn, "tempo": tempo, "n_uids": int(mg.n), "block": head})
            em = [float(x) for x in mg.emission]
            inc = [float(x) for x in mg.incentive]
            vp = [bool(x) for x in mg.validator_permit]
            regb = [int(x) for x in getattr(mg, "block_at_registration", [0] * int(mg.n))]
            for i in range(int(mg.n)):
                rows.append({"netuid": n, "uid": i, "validator_permit": vp[i], "emission": em[i], "incentive": inc[i],
                             "reg_block": regb[i], "block": head})
        except Exception as e:  # noqa: BLE001
            probe["steps"].append({"netuid": n, "error": repr(e)[:200]})
        time.sleep(0.2)
    probe["tao_usd"] = tao
    save("batchnf45_miners.parquet", pd.DataFrame(rows))
    save("batchnf45_subnets.parquet", pd.DataFrame(subs).assign(tao_usd=tao))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf45_probe.json").write_text(json.dumps(probe, indent=1, default=str))


def job_ubatchr8():
    """Batch R8: minute-level check of 3,000 sampled #529 Binance fills (1m daily zips from data.binance.vision)."""
    import concurrent.futures as cf
    import zipfile
    import io as _io
    smp = pd.read_csv(OUT / "batchr8_sample.csv")

    def one(r):
        u = f"https://data.binance.vision/data/futures/um/daily/klines/{r.coin}/1m/{r.coin}-1m-{r.day}.zip"
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as resp:
                z = zipfile.ZipFile(_io.BytesIO(resp.read()))
                txt = z.read(z.namelist()[0]).decode()
        except Exception as e:  # noqa: BLE001
            return {"coin": r.coin, "day": r.day, "status": type(e).__name__}
        lv = float(r.lvl)
        mins, vol_below, thr, min_low, first = 0, 0.0, 0, float("inf"), ""
        for ln in txt.splitlines():
            f = ln.split(",")
            if not f or not f[0].strip().isdigit():
                continue
            lo, qv = float(f[3]), float(f[7])
            mins += 1
            min_low = min(min_low, lo)
            if lo <= lv:
                vol_below += qv
            if lo <= lv * (1 - 0.005):
                thr += 1
                if not first:
                    first = f[0]
        return {"coin": r.coin, "day": r.day, "status": "ok", "minutes": mins, "minutes_through": thr, "vol_below_usd": vol_below,
                "min_low": min_low, "lvl": lv, "first_touch_ms": first}

    out = []
    with cf.ThreadPoolExecutor(16) as ex:
        for i, x in enumerate(ex.map(one, smp.itertuples(index=False))):
            out.append(x)
            if i % 500 == 0:
                print(f"  {i}/{len(smp)}", flush=True)
    save("batchr8_minutes.parquet", pd.DataFrame(out))


NF46_NAMES = {
    "ENA": ["ethena usde", "ethena"], "USUAL": ["usual"], "RESOLV": ["resolv"], "FF": ["falcon finance", "falcon"], "SPK": ["spark"],
    "ELX": ["elixir"], "HUMA": ["huma"], "STABLE": ["stable"], "EIGEN": ["eigenlayer"], "ETHFI": ["ether.fi stake", "ether.fi"],
    "REZ": ["renzo"], "PUFFER": ["puffer"], "SWELL": ["swell liquid restaking", "swell"], "KERNEL": ["kelp"],
    "SOLV": ["solv protocol", "solv"], "BARD": ["lombard"], "BABY": ["babylon"], "BR": ["bedrock"],
}


def job_ubatchnf46():
    """Batch NF46: DefiLlama protocol TVL history + token price history for the registered points campaigns."""
    J = {"Accept": "application/json"}
    st, plist = req("https://api.llama.fi/protocols", None, 120, J)
    plist = plist if isinstance(plist, list) else []
    probe, tvl_rows, px_rows, matches = {"protocols": len(plist)}, [], [], {}
    for tk, names in NF46_NAMES.items():
        cands = [p for p in plist if any(n == str(p.get("name", "")).lower() or n in str(p.get("name", "")).lower() for n in names)]
        cands = [p for p in cands if str(p.get("symbol", "")).upper() in (tk, "-", "")] or cands
        cands.sort(key=lambda p: -(p.get("tvl") or 0))
        matches[tk] = [{"name": p.get("name"), "slug": p.get("slug"), "symbol": p.get("symbol"), "gecko_id": p.get("gecko_id"),
                        "tvl": p.get("tvl"), "category": p.get("category")} for p in cands[:6]]
        for p in cands[:3]:
            st, d = req(f"https://api.llama.fi/protocol/{p.get('slug')}", None, 120, J)
            for x in (d or {}).get("tvl", []) if isinstance(d, dict) else []:
                tvl_rows.append((tk, p.get("slug"), int(x.get("date", 0)), float(x.get("totalLiquidityUSD", 0) or 0)))
            time.sleep(1)
        gid = next((p.get("gecko_id") for p in cands if p.get("gecko_id")), None)
        if gid:
            st, d = req(f"https://coins.llama.fi/chart/coingecko:{gid}?start=1704067200&span=1100&period=1d", None, 120, J)
            for x in (((d or {}).get("coins") or {}).get(f"coingecko:{gid}") or {}).get("prices", []) if isinstance(d, dict) else []:
                px_rows.append((tk, gid, int(x.get("timestamp", 0)), float(x.get("price", 0) or 0)))
            time.sleep(1)
    save("batchnf46_tvl.parquet", pd.DataFrame(tvl_rows, columns=["ticker", "slug", "t", "tvl"]))
    save("batchnf46_px.parquet", pd.DataFrame(px_rows, columns=["ticker", "gecko_id", "t", "price"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf46_matches.json").write_text(json.dumps(matches, indent=1))


def job_ubatchnf46b():
    """NF46 second pass: CoinGecko search for each ticker's id (symbol match, largest market cap), price history via DefiLlama coins;
    EigenLayer TVL under its slugs."""
    J = {"Accept": "application/json"}
    names = {"ENA": "ethena", "USUAL": "usual", "RESOLV": "resolv", "SPK": "spark", "ELX": "elixir", "HUMA": "huma finance",
             "EIGEN": "eigenlayer", "ETHFI": "ether.fi", "REZ": "renzo", "PUFFER": "puffer", "SWELL": "swell", "SOLV": "solv protocol",
             "BARD": "lombard", "BABY": "babylon"}
    ids, px_rows, tvl_rows = {}, [], []
    for tk, q in names.items():
        st, d = req(f"https://api.coingecko.com/api/v3/search?query={urllib.parse.quote(q)}", None, 60, J)
        coins = (d or {}).get("coins", []) if isinstance(d, dict) else []
        cand = [c for c in coins if str(c.get("symbol", "")).upper() == tk]
        cand.sort(key=lambda c: c.get("market_cap_rank") or 10**9)
        ids[tk] = cand[0]["id"] if cand else None
        time.sleep(7)
        if ids[tk]:
            st, d = req(f"https://coins.llama.fi/chart/coingecko:{ids[tk]}?start=1704067200&span=1100&period=1d", None, 120, J)
            for x in (((d or {}).get("coins") or {}).get(f"coingecko:{ids[tk]}") or {}).get("prices", []) if isinstance(d, dict) else []:
                px_rows.append((tk, ids[tk], int(x.get("timestamp", 0)), float(x.get("price", 0) or 0)))
            time.sleep(1)
    for slug in ("eigenlayer", "eigencloud", "eigenlayer-restaking"):
        st, d = req(f"https://api.llama.fi/protocol/{slug}", None, 120, J)
        for x in (d or {}).get("tvl", []) if isinstance(d, dict) else []:
            tvl_rows.append(("EIGEN", slug, int(x.get("date", 0)), float(x.get("totalLiquidityUSD", 0) or 0)))
        time.sleep(1)
    save("batchnf46b_px.parquet", pd.DataFrame(px_rows, columns=["ticker", "gecko_id", "t", "price"]))
    save("batchnf46b_tvl.parquet", pd.DataFrame(tvl_rows, columns=["ticker", "slug", "t", "tvl"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf46b_ids.json").write_text(json.dumps(ids, indent=1))


NF46_TGE = {"ENA": ("ethena", "2024-04-02"), "USUAL": ("usual", "2024-11-27"), "RESOLV": ("resolv", "2025-06-10"),
            "SPK": ("spark-2", "2025-06-17"), "ELX": ("elixir-finance", "2025-03-06"), "HUMA": ("huma-finance", "2025-05-26"),
            "EIGEN": ("eigenlayer", "2024-10-01"), "ETHFI": ("ether-fi", "2024-03-18"), "REZ": ("renzo", "2024-04-30"),
            "PUFFER": ("puffer-finance", "2024-10-14"), "SWELL": ("swell-network", "2024-11-29"), "SOLV": ("solv-protocol", "2025-01-17"),
            "BARD": ("lombard-protocol", "2025-09-18"), "BABY": ("babylon", "2025-04-10")}


def job_ubatchnf46c():
    """NF46 third pass: token prices at TGE day and +1/+7/+30 days via DefiLlama historical prices (one call per date)."""
    J = {"Accept": "application/json"}
    rows, probe = [], {}
    for tk, (gid, day) in NF46_TGE.items():
        t0 = int(pd.Timestamp(day, tz="UTC").timestamp()) + 23 * 3600
        for off in (0, 1, 7, 30):
            ts = t0 + off * 86400
            st, d = req(f"https://coins.llama.fi/prices/historical/{ts}/coingecko:{gid}?searchWidth=12h", None, 60, J)
            if tk not in probe:
                probe[tk] = {"status": st, "head": json.dumps(d)[:300] if isinstance(d, (dict, list)) else str(d)[:200]}
            c = ((d or {}).get("coins") or {}).get(f"coingecko:{gid}") if isinstance(d, dict) else None
            rows.append((tk, gid, day, off, float(c["price"]) if c and c.get("price") else None, int(c["timestamp"]) if c else None))
            time.sleep(0.5)
    save("batchnf46c_px.parquet", pd.DataFrame(rows, columns=["ticker", "gecko_id", "tge", "offset_d", "price", "ts"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf46c_probe.json").write_text(json.dumps(probe, indent=1))


def job_ubatchnf41h():
    """NF41 addendum 2: Akash console API history (graph-data series) for spend and active GPUs."""
    J = {"Accept": "application/json"}
    base = "https://console-api.akash.network/v1"
    names = ["dailyUUsdSpent", "dailyUAktSpent", "dailyUUsdcSpent", "activeGPU", "activeCPU", "dailyLeaseCount", "activeLeaseCount",
             "gpuUtilization", "totalUUsdSpent"]
    out, probe = {}, {}
    for n in names:
        st, d = req(f"{base}/graph-data/{n}", None, 60, J)
        probe[n] = {"status": st, "head": json.dumps(d)[:300] if isinstance(d, (dict, list)) else str(d)[:200]}
        if st == 200:
            out[n] = d
        time.sleep(1)
    for path in ("gpu-prices-history", "gpu-prices?history=true", "network-capacity/history"):
        st, d = req(f"{base}/{path}", None, 60, J)
        probe[path] = {"status": st, "head": json.dumps(d)[:300] if isinstance(d, (dict, list)) else str(d)[:200]}
        if st == 200:
            out[path] = d
        time.sleep(1)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf41h.json").write_text(json.dumps(out))
    (OUT / "batchnf41h_probe.json").write_text(json.dumps(probe, indent=1))


def job_uscalert():
    """SC Malaysia Investor Alert List: OpenSanctions export + SC alert-update pages; searched for the venues the repo uses."""
    H = {"User-Agent": "Mozilla/5.0 (research script)", "Accept": "*/*"}
    out, probe = {}, {}
    urls = {
        "opensanctions_targets": "https://data.opensanctions.org/datasets/latest/my_investor_alert_list/targets.simple.csv",
        "opensanctions_index": "https://data.opensanctions.org/datasets/latest/my_investor_alert_list/index.json",
        "sc_updates": "https://www.sc.com.my/resources/media/investor-alert-updates",
        "sc_2026_11_03": "https://www.sc.com.my/resources/media/investor-alert-updates/investor-alert-list-as-at-3112026",
    }
    for k, u in urls.items():
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=120) as r:
                raw = r.read().decode("utf-8", "replace")
                st = r.status
        except urllib.error.HTTPError as e:
            raw, st = "", e.code
        except Exception as e:  # noqa: BLE001
            raw, st = "", type(e).__name__
        probe[k] = {"status": st, "bytes": len(raw)}
        out[k] = raw
        time.sleep(2)
    venues = ["hyperliquid", "paradex", "aster", "dydx", "extended", "lighter", "backpack", "pacifica", "grvt", "orderly", "apex",
              "bluefin", "hibachi", "ethereal", "nado", "vertex", "drift", "jupiter", "gmx", "uniswap", "kyberswap", "1inch", "cow swap",
              "sonar", "echo", "legion", "buidlpad", "pump.fun", "coinbase", "kraken", "bybit", "binance", "okx", "kucoin", "bitget",
              "mexc", "gate.io", "htx", "deribit", "derive", "aevo", "luno", "topstep", "lucid", "tradeday", "the trading pit",
              "daytraders", "crosstrade", "ninjatrader", "tradovate", "rithmic", "akash", "nexus mutual", "metamask", "phantom"]
    text = {k: v.lower() for k, v in out.items()}
    hits = {}
    for v in venues:
        hits[v] = {k: text[k].count(v) for k in text if text[k].count(v)}
    rows = []
    for line in out.get("opensanctions_targets", "").splitlines():
        low = line.lower()
        for v in venues:
            if v in low:
                rows.append({"venue": v, "row": line[:400]})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "scalert_hits.json").write_text(json.dumps({"probe": probe, "hits": hits, "rows": rows}, indent=1))
    (OUT / "scalert_sc_2026_11_03.html").write_text(out.get("sc_2026_11_03", "")[:300000])
    print("  probe", probe, flush=True)


def job_uterms():
    """Terms-of-use / restricted-jurisdiction pages for venues #529 could use (raw text saved; searched for country names)."""
    import re as _re
    H = {"User-Agent": "Mozilla/5.0 (research script)", "Accept": "text/html,*/*"}
    urls = {
        "hyperliquid_terms": "https://app.hyperliquid.xyz/terms",
        "hyperliquid_terms_gitbook": "https://hyperliquid.gitbook.io/hyperliquid-docs/legal/terms-of-use",
        "hyperfoundation_terms": "https://hyperfoundation.org/terms",
        "paradex_terms": "https://www.paradex.trade/terms-of-service",
        "paradex_docs_terms": "https://docs.paradex.trade/legal/terms-of-service",
        "dydx_terms": "https://dydx.trade/terms",
        "dydx_geo": "https://help.dydx.trade/en/articles/166970-geo-restrictions-site-access",
        "luno_fees": "https://www.luno.com/en/my/pricing",
        "luno_usdc": "https://www.luno.com/help/en/articles/usdc",
    }
    countries = ["malaysia", "united states", "ontario", "canada", "united kingdom", "china", "singapore", "restricted", "prohibited"]
    res = {}
    for k, u in urls.items():
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60) as r:
                raw = r.read().decode("utf-8", "replace")
                st = r.status
        except urllib.error.HTTPError as e:
            raw, st = "", e.code
        except Exception as e:  # noqa: BLE001
            raw, st = "", type(e).__name__
        txt = _re.sub(r"<[^>]+>", " ", raw)
        txt = _re.sub(r"\s+", " ", txt)
        low = txt.lower()
        ctx = {}
        for c in countries:
            i = low.find(c)
            ctx[c] = txt[max(0, i - 300): i + 300] if i >= 0 else None
        res[k] = {"status": st, "chars": len(txt), "mentions": {c: low.count(c) for c in countries}, "context": ctx}
        time.sleep(2)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "terms_check.json").write_text(json.dumps(res, indent=1))


def job_ubatchr10():
    """Batch R10: dYdX indexer 1-minute candles for 400 sampled #529 fill-days; per-fill minute metrics."""
    import concurrent.futures as cf
    smp = pd.read_csv(OUT / "batchr10_sample.csv")
    J = {"Accept": "application/json"}

    def one(r):
        t0 = pd.Timestamp(r.day, tz="UTC")
        bars = []
        for k in range(15):
            a, b = t0 + pd.Timedelta(minutes=100 * k), min(t0 + pd.Timedelta(minutes=100 * (k + 1)), t0 + pd.Timedelta(days=1))
            u = (f"https://indexer.dydx.trade/v4/candles/perpetualMarkets/{r.coin}?resolution=1MIN&limit=100"
                 f"&fromISO={a.strftime('%Y-%m-%dT%H:%M:%SZ')}&toISO={b.strftime('%Y-%m-%dT%H:%M:%SZ')}")
            st, d = None, None
            for k2 in range(5):
                st, d = req(u.replace(",", "%2C"), None, 30, J)
                if st == 200:
                    break
                time.sleep(3 * (k2 + 1))
            for c in (d or {}).get("candles", []) if isinstance(d, dict) else []:
                bars.append((c.get("startedAt"), float(c.get("low") or 0), float(c.get("usdVolume") or 0)))
            time.sleep(0.4)
        if not bars:
            return {"coin": r.coin, "day": r.day, "status": "no_data"}
        bars = list({b[0]: b for b in bars}.values())
        lv = float(r.lvl)
        lows = [b[1] for b in bars if b[1] > 0]
        return {"coin": r.coin, "day": r.day, "status": "ok" if len(bars) >= 1300 else "partial", "minutes": len(bars), "min_low": min(lows) if lows else None,
                "vol_below_usd": sum(b[2] for b in bars if 0 < b[1] <= lv),
                "minutes_through": sum(1 for b in bars if 0 < b[1] <= lv * (1 - 0.005))}

    out = []
    t_end = time.time() + 170 * 60
    for i, r in enumerate(smp.itertuples(index=False)):
        if time.time() > t_end:
            break
        out.append(one(r))
        if i % 50 == 0:
            print(f"  {i}/{len(smp)}", flush=True)
            save("batchr10_minutes.parquet", pd.DataFrame(out))
    save("batchr10_minutes.parquet", pd.DataFrame(out))


def job_ubatchnf30():
    """Batch NF30: Virtuals agent list (all statuses) and GeckoTerminal daily OHLCV for each agent's LP pool on Base."""
    probe, agents = {}, []
    bases = ["https://api.virtuals.io/api/virtuals", "https://api2.virtuals.io/api/virtuals"]
    good = None
    for b in bases:
        st, d = req(f"{b}?pagination[page]=1&pagination[pageSize]=100&sort[0]=createdAt:asc", None, 60, {"Accept": "application/json"})
        probe[b] = {"status": st, "head": json.dumps(d)[:1500] if isinstance(d, (dict, list)) else str(d)[:300]}
        if st == 200 and isinstance(d, dict) and d.get("data"):
            good = b
            break
    if good:
        for page in range(1, 400):
            st, d = req(f"{good}?pagination[page]={page}&pagination[pageSize]=100&sort[0]=createdAt:asc", None, 60, {"Accept": "application/json"})
            items = (d or {}).get("data") or [] if isinstance(d, dict) else []
            if not items:
                break
            for x in items:
                a = x.get("attributes", x) if isinstance(x, dict) else {}
                agents.append({"id": x.get("id"), "name": a.get("name"), "symbol": a.get("symbol"), "status": a.get("status"),
                               "token": a.get("tokenAddress"), "lp": a.get("lpAddress"), "created": a.get("createdAt"),
                               "chain": a.get("chain")})
            time.sleep(0.4)
    print(f"  Virtuals agents {len(agents)} (API {good})", flush=True)
    save("batchnf30_agents.json", agents)
    rows = []
    lps = [a for a in agents if a.get("lp") and str(a.get("chain") or "BASE").upper() == "BASE"]
    t_end = time.time() + 150 * 60
    for i, a in enumerate(lps):
        if time.time() > t_end:
            print(f"  time budget reached at {i} of {len(lps)} pools", flush=True)
            break
        d = get(f"{GT}/networks/base/pools/{a['lp']}/ohlcv/day?limit=1000&currency=token", tries=2, pause=5, headers=GT_H) or {}
        if i == 0:
            probe["gt_ohlcv"] = json.dumps(d)[:800]
        lst = (((d.get("data") or {}).get("attributes") or {}).get("ohlcv_list")) or [] if isinstance(d, dict) else []
        meta = (d.get("meta") or {}) if isinstance(d, dict) else {}
        quote = ((meta.get("quote") or {}).get("symbol")) if isinstance(meta, dict) else None
        rows += [(a["lp"], a.get("symbol"), quote, int(x[0]), float(x[1]), float(x[2]), float(x[3]), float(x[4]), float(x[5])) for x in lst]
        time.sleep(2.1)
    save("batchnf30_ohlcv.parquet", pd.DataFrame(rows, columns=["lp", "symbol", "quote", "t", "o", "h", "l", "c", "v_usd"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf30_probe.json").write_text(json.dumps(probe, indent=1))


def job_ubatchnf31():
    """Batch NF31: Clanker token list and GeckoTerminal daily OHLCV for each token's pool on Base (oldest first, time-budgeted)."""
    probe, toks = {}, []
    good = None
    for u in ("https://www.clanker.world/api/tokens", "https://clanker.world/api/tokens"):
        st, d = req(f"{u}?page=1&sort=asc", None, 60, {"Accept": "application/json"})
        probe[u] = {"status": st, "head": json.dumps(d)[:1500] if isinstance(d, (dict, list)) else str(d)[:300]}
        if st == 200 and isinstance(d, dict) and (d.get("data") or d.get("tokens")):
            good = u
            break
    if good:
        for page in range(1, 3000):
            st, d = req(f"{good}?page={page}&sort=asc", None, 60, {"Accept": "application/json"})
            items = ((d or {}).get("data") or (d or {}).get("tokens") or []) if isinstance(d, dict) else []
            if not items:
                break
            for x in items:
                toks.append({"symbol": x.get("symbol"), "token": x.get("contract_address") or x.get("address"),
                             "pool": x.get("pool_address") or x.get("pool"), "created": x.get("created_at") or x.get("deployed_at"),
                             "pair": x.get("pair") or x.get("paired_token"), "mcap": x.get("starting_market_cap") or x.get("market_cap")})
            time.sleep(0.3)
    print(f"  Clanker tokens {len(toks)} (API {good})", flush=True)
    save("batchnf31_tokens.json", toks)
    # addendum 1: rank by listed market cap as registered (the first run went oldest-first); resume from pools already fetched
    prev = pd.read_parquet(OUT / "batchnf31_ohlcv.parquet") if (OUT / "batchnf31_ohlcv.parquet").exists() else pd.DataFrame()
    done = set(prev["lp"]) if len(prev) else set()
    rows, t_end = [tuple(r) for r in prev.itertuples(index=False)] if len(prev) else [], time.time() + 150 * 60

    def mc(t):
        try:
            return float(t.get("mcap") or 0)
        except Exception:  # noqa: BLE001
            return 0.0
    pools = sorted([t for t in toks if t.get("pool") and t["pool"] not in done], key=mc, reverse=True)
    for i, t in enumerate(pools):
        if time.time() > t_end:
            print(f"  time budget reached at {i} of {len(pools)} pools", flush=True)
            break
        d = get(f"{GT}/networks/base/pools/{t['pool']}/ohlcv/day?limit=1000&currency=token", tries=3, pause=20, headers=GT_H) or {}
        if i == 0:
            probe["gt_ohlcv"] = json.dumps(d)[:800]
        lst = (((d.get("data") or {}).get("attributes") or {}).get("ohlcv_list")) or [] if isinstance(d, dict) else []
        quote = (((d.get("meta") or {}).get("quote") or {}).get("symbol")) if isinstance(d, dict) else None
        rows += [(t["pool"], t.get("symbol"), quote, int(x[0]), float(x[1]), float(x[2]), float(x[3]), float(x[4]), float(x[5])) for x in lst]
        if i % 100 == 99:
            save("batchnf31_ohlcv.parquet", pd.DataFrame(rows, columns=["lp", "symbol", "quote", "t", "o", "h", "l", "c", "v_usd"]))
        time.sleep(2.5)
    save("batchnf31_ohlcv.parquet", pd.DataFrame(rows, columns=["lp", "symbol", "quote", "t", "o", "h", "l", "c", "v_usd"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf31_probe.json").write_text(json.dumps(probe, indent=1))


def job_ubatchnf21y():
    """NF21 addendum 4: on-chain staker yield for 12 subnets (top-8 validators' AlphaDividendsPerSubnet / TotalHotkeyAlpha, tempo,
    take) at the current block and 4 historical blocks. Installs the bittensor SDK at runtime."""
    import subprocess
    import sys as _sys
    probe = {"steps": []}

    def note(**k):
        probe["steps"].append(k)
        print("  " + json.dumps(k, default=str)[:300], flush=True)

    subprocess.run(["uv", "pip", "install", "--python", _sys.executable, "bittensor>=9,<11"], capture_output=True, text=True)
    import bittensor as bt  # noqa: PLC0415
    nets = [1, 64, 110, 54, 28, 61, 24, 107, 118, 80, 53, 74]
    live = bt.Subtensor(network="finney")
    arch = bt.Subtensor(network="archive")
    head = live.get_current_block()
    t_head = int(time.time())
    blocks = {"now": head}
    for lab, day in (("2026-03-01", "2026-03-01"), ("2026-06-01", "2026-06-01"), ("2026-09-01", "2026-09-01"), ("2026-11-01", "2026-11-01")):
        blocks[lab] = int(head - (t_head - int(pd.Timestamp(day, tz="UTC").timestamp())) // 12)
    val = lambda x: float(getattr(x, "tao", getattr(x, "value", x)) or 0)  # noqa: E731

    def q(st, name, params, b):
        for k in range(5):
            try:
                h = st.substrate.get_block_hash(b)
                r = st.substrate.query("SubtensorModule", name, params, block_hash=h)
                return getattr(r, "value", r)
            except Exception as e:  # noqa: BLE001
                if "rate limit" in str(e).lower():
                    time.sleep(30 * (k + 1))
                    continue
                note(step="query_error", name=name, params=str(params)[:80], block=b, error=repr(e)[:200])
                return None
        return None

    rows = []
    for n in nets:
        try:
            mg = live.metagraph(n)
            stake = [float(x) for x in getattr(mg, "alpha_stake", getattr(mg, "S", []))]
            hk = list(mg.hotkeys)
            top = [hk[i] for i in sorted(range(len(hk)), key=lambda i: -stake[i])[:8]]
        except Exception as e:  # noqa: BLE001
            note(step="metagraph", netuid=n, error=repr(e)[:200])
            continue
        for lab, b in blocks.items():
            st = live if lab == "now" else arch
            tempo = q(st, "Tempo", [n], b)
            for h in top:
                div = q(st, "AlphaDividendsPerSubnet", [n, h], b)
                tot = q(st, "TotalHotkeyAlpha", [h, n], b)
                take = q(st, "Delegates", [h], b)
                rows.append({"netuid": n, "when": lab, "block": b, "hotkey": h, "tempo": tempo, "dividends_raw": div,
                             "stake_raw": tot, "take_raw": take})
                time.sleep(0.3 if lab == "now" else 2.0)
        note(step="subnet_done", netuid=n, rows=len(rows))
    df = pd.DataFrame(rows)
    for c in ("dividends_raw", "stake_raw", "take_raw", "tempo"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    save("batchnf21y_dividends.parquet", df)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf21y_probe.json").write_text(json.dumps(probe, indent=1, default=str))


def job_ubatchd3():
    """Batch D3: Binance USD-M 1h klines 2020-01..2023-05 (data.binance.vision monthly zips) for USDT perps with data in the window."""
    import concurrent.futures as cf
    import zipfile
    import io as _io
    daily = pd.read_parquet(OUT / "uncharted_389_binance_ohlc.parquet")
    lo, hi = int(pd.Timestamp("2020-01-01").timestamp()), int(pd.Timestamp("2023-06-01").timestamp())
    syms = sorted(daily.loc[(daily["t"] >= lo) & (daily["t"] < hi), "sym"].unique())
    months = [m.strftime("%Y-%m") for m in pd.date_range("2020-01-01", "2023-05-01", freq="MS")]
    print(f"  symbols with data in window: {len(syms)}; months {len(months)}", flush=True)

    def one(sym):
        rows = []
        for mth in months:
            u = f"https://data.binance.vision/data/futures/um/monthly/klines/{sym}/1h/{sym}-1h-{mth}.zip"
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
                    z = zipfile.ZipFile(_io.BytesIO(r.read()))
                    txt = z.read(z.namelist()[0]).decode()
            except Exception:  # noqa: BLE001
                continue
            for ln in txt.splitlines():
                f = ln.split(",")
                if not f or not f[0].strip().isdigit():
                    continue
                ts = int(f[0])
                ts = ts // 1000 if ts > 10**14 else ts
                rows.append((sym, ts, float(f[1]), float(f[2]), float(f[3]), float(f[4]), float(f[7])))
        return rows

    out, t0 = [], time.time()
    with cf.ThreadPoolExecutor(16) as ex:
        for i, r in enumerate(ex.map(one, syms)):
            out += r
            if i % 25 == 0:
                print(f"  {i}/{len(syms)} symbols, {len(out)} rows, {time.time() - t0:.0f}s", flush=True)
    save("batchd3_binance_1h.parquet", pd.DataFrame(out, columns=["coin", "t", "o", "h", "l", "c", "v_usd"]))


def job_ubatchd4():
    """Batch D4: Binance spot daily klines 2017-08..2019-12 (data.binance.vision monthly zips), USDT and BTC quote pairs."""
    import concurrent.futures as cf
    import zipfile
    import io as _io
    import xml.etree.ElementTree as ET
    s3, ns = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision", "{http://s3.amazonaws.com/doc/2006-03-01/}"
    prefs, marker = [], ""
    for _ in range(80):
        u = f"{s3}?prefix=data/spot/monthly/klines/&delimiter=/" + (f"&marker={marker}" if marker else "")
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r:
                root = ET.fromstring(r.read())
        except Exception as e:  # noqa: BLE001
            print(f"  list fail: {e}", flush=True)
            break
        prefs += [c.find(ns + "Prefix").text for c in root.findall(ns + "CommonPrefixes")]
        if (root.find(ns + "IsTruncated").text or "").lower() != "true":
            break
        marker = prefs[-1]
    syms = sorted({p.rstrip("/").split("/")[-1] for p in prefs})
    syms = [x for x in syms if (x.endswith("USDT") or x.endswith("BTC")) and "_" not in x]
    months = [m.strftime("%Y-%m") for m in pd.date_range("2017-08-01", "2019-12-01", freq="MS")]
    print(f"  spot symbols (USDT/BTC quote): {len(syms)}", flush=True)

    def one(sym):
        rows = []
        for mth in months:
            u = f"https://data.binance.vision/data/spot/monthly/klines/{sym}/1d/{sym}-1d-{mth}.zip"
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
                    z = zipfile.ZipFile(_io.BytesIO(r.read()))
                    txt = z.read(z.namelist()[0]).decode()
            except Exception:  # noqa: BLE001
                continue
            for ln in txt.splitlines():
                f = ln.split(",")
                if f and f[0].strip().isdigit():
                    ts = int(f[0])
                    ts = ts // 1000 if ts > 10**14 else ts
                    rows.append((sym, ts // 1000, float(f[1]), float(f[2]), float(f[3]), float(f[4]), float(f[7])))
        return rows

    out, t0 = [], time.time()
    with cf.ThreadPoolExecutor(24) as ex:
        for i, r in enumerate(ex.map(one, syms)):
            out += r
            if i % 200 == 0:
                print(f"  {i}/{len(syms)} symbols, {len(out)} rows, {time.time() - t0:.0f}s", flush=True)
    save("batchd4_binance_spot_1d.parquet", pd.DataFrame(out, columns=["sym", "t", "o", "h", "l", "c", "qvol"]))


def job_ubatchd5():
    """Batch D5: probe public daily-candle endpoints on Malaysian SC-registered exchanges (no keys, no logins) and save any history."""
    probe = {}

    def J(url, key):
        st, d = req(url, None, 40, {"Accept": "application/json"})
        if key not in probe:
            probe[key] = {"url": url, "status": st, "head": json.dumps(d)[:900] if isinstance(d, (dict, list)) else str(d)[:300]}
        return d if st == 200 else None

    def num(x):
        try:
            return float(x)
        except Exception:  # noqa: BLE001
            return None

    now_ms, t0_ms = int(time.time() * 1000), int(pd.Timestamp("2019-01-01").timestamp() * 1000)
    # Luno
    tk = J("https://api.luno.com/api/1/tickers", "luno_tickers") or {}
    save("batchd5_luno_tickers.json", tk)  # addendum 2: full tickers (current 24h volume = the only public volume figure)
    pairs = [x.get("pair") for x in (tk.get("tickers") or []) if isinstance(x, dict) and str(x.get("pair", "")).endswith("MYR")]
    rows = []
    for p in pairs:  # addendum 2: page forward from 2019 until the chart endpoint returns nothing new
        since, last = t0_ms // 1000, None
        for _ in range(12):
            d = J(f"https://ajax.luno.com/ajax/1/charts_candles?pair={p}&since={since}&duration=86400", "luno_candles_paged")
            items = (d or {}).get("candles") or [] if isinstance(d, dict) else []
            got = []
            for x in items:
                t = x.get("timestamp")
                o, h, l, c = (num(x.get(k)) for k in ("open", "high", "low", "close"))
                if t is not None and None not in (o, h, l, c):
                    got.append((p, int(t) * 1000, o, h, l, c, 0.0))
            if not got:
                break
            rows += got
            mx = max(g[1] for g in got) // 1000
            if last is not None and mx <= last:
                break
            last, since = mx, mx + 86400
            time.sleep(0.4)
    print(f"  luno MYR pairs {len(pairs)}, candle rows {len(rows)}", flush=True)
    rows = list({(r[0], r[1]): r for r in rows}.values())
    save("batchd5_luno_1d.parquet", pd.DataFrame(rows, columns=["coin", "t", "o", "h", "l", "c", "v_quote"]))
    # HATA, Tokenize, MX Global, Sinegy: tickers + common kline paths
    for ex, tick, kl in (("hata", "https://api.hata.io/orderbook/api/tickers",
                          ["https://api.hata.io/orderbook/api/kline?symbol={s}&interval=1d&limit=1000",
                           "https://api.hata.io/orderbook/api/klines?symbol={s}&interval=1d&limit=1000"]),
                         ("tokenize", "https://api.tokenize.exchange/public/v1/market/get-summaries",
                          ["https://api.tokenize.exchange/public/v1/market/get-candles?market={s}&interval=1d",
                           "https://api.tokenize.exchange/public/v1/market/candles?market={s}&interval=D"]),
                         ("mxglobal", "https://www.mxglobal.com/api/v1/tickers",
                          ["https://www.mxglobal.com/api/v1/klines?symbol={s}&interval=1d&limit=1000"]),
                         ("sinegy", "https://api.sinegy.com/api/v1/tickers",
                          ["https://api.sinegy.com/api/v1/klines?symbol={s}&interval=1d&limit=1000"])):
        t = J(tick, f"{ex}_tickers")
        items = t if isinstance(t, list) else (t or {}).get("data") or (t or {}).get("tickers") or (t or {}).get("result") or [] if isinstance(t, (dict, list)) else []
        if isinstance(items, dict):
            items = [{"symbol": k, **(v if isinstance(v, dict) else {})} for k, v in items.items()]
        syms = [str(x.get("symbol") or x.get("market") or x.get("pair") or x.get("ticker_id") or "") for x in items if isinstance(x, dict)]
        syms = [s for s in syms if "MYR" in s.upper()][:80]
        rows, good = [], None
        for s in syms:
            for u in ([good] if good else kl):
                d = J(u.format(s=s), f"{ex}_kline:" + u.split("?")[0])
                items = d if isinstance(d, list) else (d or {}).get("data") or (d or {}).get("result") or [] if isinstance(d, (dict, list)) else []
                got = []
                for x in items or []:
                    if isinstance(x, list) and len(x) >= 5:
                        tt, o, h, l, c = x[0], num(x[1]), num(x[2]), num(x[3]), num(x[4])
                        v = num(x[5]) if len(x) > 5 else 0
                    elif isinstance(x, dict):
                        tt = x.get("time") or x.get("t") or x.get("timestamp") or x.get("openTime")
                        o, h, l, c, v = (num(x.get(k)) for k in ("open", "high", "low", "close", "volume"))
                    else:
                        continue
                    if tt is not None and None not in (o, h, l, c):
                        tt = int(float(tt))
                        tt = tt if tt > 1e11 else tt * 1000
                        got.append((s, tt, o, h, l, c, (v or 0) * c))
                if got:
                    good = u
                    rows += got
                    break
            time.sleep(0.4)
        print(f"  {ex}: MYR symbols {len(syms)}, candle rows {len(rows)} (path {good})", flush=True)
        save(f"batchd5_{ex}_1d.parquet", pd.DataFrame(rows, columns=["coin", "t", "o", "h", "l", "c", "v_quote"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchd5_probe.json").write_text(json.dumps(probe, indent=1))


def job_ubatchnf37():
    """Batch NF37 Stage 0: can large Hyperliquid accounts and their liquidation prices be read for free?"""
    probe, addrs = {}, set()
    for u in ("https://stats-data.hyperliquid.xyz/Mainnet/leaderboard",):
        st, d = req(u, None, 60, {"Accept": "application/json"})
        probe[u] = {"status": st, "head": json.dumps(d)[:600] if isinstance(d, (dict, list)) else str(d)[:200]}
        rows = (d or {}).get("leaderboardRows") or [] if isinstance(d, dict) else []
        addrs |= {r.get("ethAddress") for r in rows[:600] if isinstance(r, dict) and r.get("ethAddress")}
    st, vs = req(HL, {"type": "vaultSummaries"}, 60)
    probe["vaultSummaries"] = {"status": st, "head": json.dumps(vs)[:600] if isinstance(vs, (dict, list)) else str(vs)[:200]}
    for v in (vs or [])[:300] if isinstance(vs, list) else []:
        if isinstance(v, dict):
            addrs |= {v.get("leader"), v.get("vaultAddress")} - {None}
    meta = (get(HL, {"type": "meta"}) or {}).get("universe") or []
    for u in meta[:40]:
        st, tr = req(HL, {"type": "recentTrades", "coin": u["name"]}, 30)
        for t in (tr or []) if isinstance(tr, list) else []:
            for x in (t.get("users") or []) if isinstance(t, dict) else []:
                addrs.add(x)
        time.sleep(0.3)
    addrs = sorted(a for a in addrs if isinstance(a, str) and a.startswith("0x"))
    print(f"  candidate addresses {len(addrs)}", flush=True)
    rows = []
    for i, a in enumerate(addrs[:500]):
        st, cs = req(HL, {"type": "clearinghouseState", "user": a}, 30)
        if i == 0:
            probe["clearinghouseState"] = {"status": st, "head": json.dumps(cs)[:600] if isinstance(cs, dict) else str(cs)[:200]}
        for p in (cs or {}).get("assetPositions") or [] if isinstance(cs, dict) else []:
            q = p.get("position") or {}
            try:
                rows.append((a, q.get("coin"), float(q.get("szi") or 0), float(q.get("entryPx") or 0),
                             float(q["liquidationPx"]) if q.get("liquidationPx") else None, float(q.get("positionValue") or 0)))
            except Exception:  # noqa: BLE001
                pass
        time.sleep(0.25)
    df = pd.DataFrame(rows, columns=["address", "coin", "szi", "entry", "liq_px", "value"])
    print(f"  positions read {len(df)} from {df['address'].nunique() if len(df) else 0} addresses", flush=True)
    save("batchnf37_positions.parquet", df)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "batchnf37_probe.json").write_text(json.dumps(probe, indent=1))


def job_ur12limits():
    """R12 facts: live dYdX mainnet equity-tier and block-rate limits (chain REST), plus the HL / dYdX / Paradex limit doc pages (text)."""
    import re
    out = {}
    for base in ("https://dydx-rest.publicnode.com", "https://dydx-ops-rest.kingnodes.com", "https://rest-dydx.ecostake.com",
                 "https://dydx-mainnet-lcd.autostake.com"):
        for path in ("/dydxprotocol/clob/equity_tier", "/dydxprotocol/clob/block_rate"):
            if (path in out) and isinstance(out[path], dict) and out[path].get("status") == 200:
                continue
            st, d = req(base + path, None, 30)
            out[path] = {"status": st, "base": base, "data": d}
    pages = {
        "hl_rate_limits": "https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/rate-limits-and-user-limits",
        "dydx_other_limits": "https://docs.dydx.xyz/concepts/trading/other-limits",
        "dydx_help_equity_tiers": "https://help.dydx.trade/en/articles/171918-equity-tiers-and-rate-limits",
        "paradex_open_orders": "https://docs.paradex.trade/api/general-information/rate-limits/open-orders-per-account",
        "paradex_common": "https://docs.paradex.trade/api/general-information/rate-limits/common-questions",
        "paradex_profiles": "https://docs.paradex.trade/trading/trader-profiles",
    }
    for k, u in pages.items():
        st, d = req(u, None, 30, {"Accept": "text/html"})
        txt = d if isinstance(d, str) else json.dumps(d)
        txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", txt or "", flags=re.S)
        txt = re.sub(r"<[^>]+>", " ", txt)
        out[k] = {"status": st, "url": u, "text": re.sub(r"\s+", " ", txt)[:60000]}
    save("batchr12_limits.json", out)


def job_utopsteplive():
    """Topstep Live Funded call-up / call-down / platform pages (text) for the call-up risk check (2026-11-29)."""
    import re
    pages = {
        "callup": "https://help.topstep.com/en/articles/13747178-live-funded-account-call-up-and-call-down-process",
        "faq": "https://help.topstep.com/en/articles/8284216-express-funded-account-live-funded-account-faq-s",
        "rules": "https://www.topstep.com/live-funded-account-rules",
        "params": "https://help.topstep.com/en/articles/10657969-live-funded-account-parameters",
        "multi_xfa": "https://help.topstep.com/en/articles/8284218-multiple-express-funded-accounts",
        "payout": "https://help.topstep.com/en/articles/8284233-topstep-payout-policy",
        "api": "https://help.topstep.com/en/articles/10657969-topstepx-api-access",
    }
    out = {}
    for k, u in pages.items():
        st, d = req(u, None, 30, {"Accept": "text/html"})
        txt = d if isinstance(d, str) else json.dumps(d)
        txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", txt or "", flags=re.S)
        out[k] = {"status": st, "url": u, "text": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt))[:60000]}
    save("topstep_live_pages.json", out)


def job_ur13funding():
    """R13 (b): HL hourly funding over each #529 fill day and the next day (sum of hourly rates per day)."""
    f = pd.read_csv(OUT / "batchr13_hl_fills.csv").drop_duplicates(["coin", "day"])
    out = []
    t_end = time.time() + 170 * 60
    for i, r in enumerate(f.itertuples(index=False)):
        if time.time() > t_end:
            break
        t0 = int(pd.Timestamp(r.day, tz="UTC").timestamp() * 1000)
        st, d = None, None
        for k in range(5):
            st, d = req("https://api.hyperliquid.xyz/info", {"type": "fundingHistory", "coin": r.coin, "startTime": t0,
                                                              "endTime": t0 + 2 * 86_400_000 - 1}, 30)
            if st == 200 and isinstance(d, list):
                break
            time.sleep(3 * (k + 1))
        rows = d if isinstance(d, list) else []
        r0 = [float(x["fundingRate"]) for x in rows if int(x["time"]) < t0 + 86_400_000]
        r1 = [float(x["fundingRate"]) for x in rows if int(x["time"]) >= t0 + 86_400_000]
        out.append({"coin": r.coin, "day": r.day, "rate_day0": sum(r0) if r0 else None, "rate_day1": sum(r1) if r1 else None,
                    "n0": len(r0), "n1": len(r1), "status": st})
        time.sleep(1.1)
        if i % 200 == 0:
            print(f"  {i}/{len(f)}", flush=True)
            save("batchr13_hl_funding.parquet", pd.DataFrame(out))
    save("batchr13_hl_funding.parquet", pd.DataFrame(out))


def job_ubatchnf47():
    """NF47: top GeckoTerminal pools on base/solana/arbitrum/bsc (pages 1-10) and their daily USD OHLCV (up to 1000 days)."""
    pools = []
    for net in ("base", "solana", "arbitrum", "bsc"):
        for page in range(1, 11):
            d = gt(f"/networks/{net}/pools?page={page}&include=base_token") or {}
            toks = {x["id"]: (x.get("attributes") or {}) for x in d.get("included") or []}
            for p in d.get("data") or []:
                a = p.get("attributes") or {}
                bt = (((p.get("relationships") or {}).get("base_token") or {}).get("data") or {}).get("id")
                pools.append({"net": net, "pool": a.get("address"), "name": a.get("name"), "base_id": bt,
                              "base_symbol": (toks.get(bt) or {}).get("symbol"), "vol_24h": float((a.get("volume_usd") or {}).get("h24") or 0),
                              "created": a.get("pool_created_at")})
    pf = pd.DataFrame(pools).dropna(subset=["pool"])
    pf = pf.sort_values("vol_24h", ascending=False).drop_duplicates("base_id")
    save("batchnf47_pools.parquet", pf)
    print(f"  pools after one-per-token: {len(pf)}", flush=True)
    rows = []
    deadline = time.time() + 170 * 60
    for p in pf.itertuples(index=False):
        if time.time() > deadline:
            break
        o = gt(f"/networks/{p.net}/pools/{p.pool}/ohlcv/day?aggregate=1&limit=1000&currency=usd") or {}
        for x in ((o.get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []:
            rows.append({"net": p.net, "pool": p.pool, "sym": p.base_symbol, "t": int(x[0]), "o": float(x[1]), "h": float(x[2]),
                         "l": float(x[3]), "c": float(x[4]), "v_usd": float(x[5])})
    save("batchnf47_ohlcv.parquet", pd.DataFrame(rows))


def job_ubatchnf48():
    """NF48: Yahoo daily OHLCV (split-adjusted) + dividend/split events for every Bursa code 0001-9999 (.KL), 2015-01-01 onward."""
    hdr = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Accept": "application/json"}
    p1, p2 = int(pd.Timestamp("2015-01-01", tz="UTC").timestamp()), int(time.time())
    rows, ev, found, miss = [], [], 0, 0
    deadline = time.time() + 175 * 60
    for code in range(1, 10000):
        if time.time() > deadline:
            print(f"  time cap at code {code}", flush=True)
            break
        sym = f"{code:04d}.KL"
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1={p1}&period2={p2}&interval=1d&events=div%2Csplit"
        st, d = None, None
        for k in range(4):
            st, d = req(url, None, 30, hdr)
            if st == 429 or not isinstance(st, int) or st >= 500:
                time.sleep(5 * (k + 1))
                continue
            break
        res = (((d or {}).get("chart") or {}).get("result") or [None])[0] if isinstance(d, dict) else None
        if not res or not res.get("timestamp"):
            miss += 1
            time.sleep(0.15)
            continue
        found += 1
        q = (res.get("indicators") or {}).get("quote", [{}])[0]
        for t, o, h, lo, c, v in zip(res["timestamp"], q.get("open", []), q.get("high", []), q.get("low", []), q.get("close", []), q.get("volume", [])):
            if None not in (o, h, lo, c):
                rows.append({"sym": sym, "t": int(t), "o": float(o), "h": float(h), "l": float(lo), "c": float(c), "v": float(v or 0)})
        for kind in ("dividends", "splits"):
            for x in ((res.get("events") or {}).get(kind) or {}).values():
                ev.append({"sym": sym, "kind": kind, "t": int(x.get("date"))})
        time.sleep(0.25)
        if found % 100 == 0:
            print(f"  code {code}: found {found}, missing {miss}, bars {len(rows)}", flush=True)
            save("batchnf48_bursa_1d.parquet", pd.DataFrame(rows))
            save("batchnf48_bursa_events.parquet", pd.DataFrame(ev))
    print(f"  done: found {found}, missing {miss}, bars {len(rows)}", flush=True)
    save("batchnf48_bursa_1d.parquet", pd.DataFrame(rows))
    save("batchnf48_bursa_events.parquet", pd.DataFrame(ev))


def job_unf49probe():
    """NF49 Stage 0: Drift and edgeX public market lists + one daily-candle request per endpoint variant; terms pages (text) for
    restricted countries. Saves raw snippets to batchnf49_probe.json."""
    import re
    out = {}

    def grab(k, u, body=None):
        st, d = req(u, body, 30, {"Accept": "application/json"})
        out[k] = {"url": u, "status": st, "snippet": (json.dumps(d) if not isinstance(d, str) else d)[:3000] if d is not None else None}
        return d

    grab("drift_markets", "https://data.api.drift.trade/stats/markets")
    grab("drift_contracts", "https://data.api.drift.trade/contracts")
    for v in ("https://data.api.drift.trade/market/SOL-PERP/candles/D?limit=500",
              "https://data.api.drift.trade/market/SOL-PERP/candles/1D?limit=500",
              "https://data.api.drift.trade/candles?marketName=SOL-PERP&resolution=D&limit=500"):
        grab("drift_candles " + v.split("drift.trade")[1][:60], v)
    meta = grab("edgex_meta", "https://pro.edgex.exchange/api/v1/public/meta/getMetaData")
    cid = None
    try:
        cl = ((meta or {}).get("data") or {}).get("contractList") or []
        cid = next((c.get("contractId") for c in cl if str(c.get("contractName", "")).upper().startswith("SOL")), cl[0].get("contractId") if cl else None)
        out["edgex_contract_count"] = len(cl)
    except Exception as e:  # noqa: BLE001
        out["edgex_meta_err"] = str(e)
    for v in (f"https://pro.edgex.exchange/api/v1/public/quote/getKline?contractId={cid}&priceType=LAST_PRICE&klineType=DAY_1&size=500",
              f"https://pro.edgex.exchange/api/v1/public/quote/getKline?contractId={cid}&klineType=DAY_1&size=500"):
        grab("edgex_kline " + v.split("?")[1][:50], v)
    for k, u in {"drift_terms": "https://docs.drift.trade/legal-and-regulations/terms-of-use",
                 "edgex_terms": "https://www.edgex.exchange/terms-of-use"}.items():
        st, d = req(u, None, 30, {"Accept": "text/html"})
        txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", d if isinstance(d, str) else ""))
        hits = [txt[max(0, m.start() - 300):m.start() + 500] for m in re.finditer(r"Malaysia|restricted (jurisdiction|territor|countr)|prohibited jurisdiction", txt, re.I)][:4]
        out[k] = {"url": u, "status": st, "len": len(txt), "hits": hits}
    save("batchnf49_probe.json", out)


def job_unf49edgex():
    """NF49: edgeX daily klines by numeric contractId (10000001.. upward), plus the terms-of-use text for the restricted-country list."""
    import re
    base = "https://pro.edgex.exchange/api/v1/public/quote/getKline"
    t0 = int(pd.Timestamp("2023-01-01", tz="UTC").timestamp() * 1000)
    t1 = int(time.time() * 1000)
    rows, misses = [], 0
    for cid in range(10000001, 10000400):
        got = 0
        end = t1
        for _ in range(6):  # page backwards
            u = (f"{base}?contractId={cid}&priceType=LAST_PRICE&klineType=DAY_1&size=200"
                 f"&filterBeginKlineTimeInclusive={t0}&filterEndKlineTimeExclusive={end}")
            st, d = req(u, None, 30, {"Accept": "application/json"})
            dl = (((d or {}).get("data") or {}).get("dataList") or []) if isinstance(d, dict) else []
            if not dl:
                break
            for x in dl:
                rows.append({"cid": cid, "coin": x.get("contractName"), "t": int(x.get("klineTime") or 0), "o": float(x.get("open") or 0),
                             "h": float(x.get("high") or 0), "l": float(x.get("low") or 0), "c": float(x.get("close") or 0),
                             "v_usd": float(x.get("value") or x.get("turnover") or 0), "raw_keys": ",".join(sorted(x.keys()))[:200]})
            got += len(dl)
            end = min(int(x.get("klineTime") or end) for x in dl)
            if len(dl) < 200:
                break
            time.sleep(0.3)
        misses = 0 if got else misses + 1
        if misses >= 60:
            break
        time.sleep(0.3)
    save("batchnf49_edgex_1d.parquet", pd.DataFrame(rows))
    st, d = req("https://www.edgex.exchange/terms-of-use", None, 30, {"Accept": "text/html"})
    txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", d if isinstance(d, str) else ""))
    hits = [txt[max(0, m.start() - 400):m.start() + 600] for m in re.finditer(r"restrict|prohibit|jurisdiction|sanction|Malaysia", txt, re.I)][:12]
    save("batchnf49_edgex_terms.json", {"status": st, "len": len(txt), "hits": hits, "head": txt[:3000]})


def job_unf50probe():
    """NF50 Stage 0: SC Malaysia investor-alert names (OpenSanctions mirror), terms pages, and public perp market lists + one daily
    candle request per venue (Kraken Futures, BitMEX, Bitfinex, WOO X)."""
    import re
    out = {}
    st, d = req("https://data.opensanctions.org/datasets/latest/my_investor_alert_list/targets.simple.csv", None, 60, {"Accept": "text/csv"})
    names = d if isinstance(d, str) else ""
    out["sc_csv"] = {"status": st, "rows": names.count("\n")}
    for v in ("kraken", "bitmex", "bitfinex", "woo", "deribit", "coinbase", "bybit", "okx", "binance", "kucoin", "bitget", "mexc", "gate.io",
              "phemex", "bingx", "hyperliquid", "dydx", "paradex", "luno"):
        hits = [ln[:200] for ln in names.splitlines() if re.search(rf"\b{re.escape(v)}\b", ln, re.I)]
        out[f"sc:{v}"] = hits[:5]
    for k, u in {"kraken_terms": "https://www.kraken.com/legal", "kraken_geo": "https://support.kraken.com/hc/en-us/articles/360001368823",
                 "bitmex_terms": "https://www.bitmex.com/terms", "bitfinex_terms": "https://www.bitfinex.com/legal/general/terms",
                 "woo_terms": "https://woox.io/terms"}.items():
        st, d = req(u, None, 30, {"Accept": "text/html"})
        txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", d if isinstance(d, str) else ""))
        out[k] = {"status": st, "len": len(txt), "malaysia": [txt[max(0, m.start() - 300):m.start() + 300] for m in re.finditer("Malaysia", txt)][:3]}
    probes = {
        "kraken_instruments": "https://futures.kraken.com/derivatives/api/v3/instruments",
        "kraken_chart": "https://futures.kraken.com/api/charts/v1/trade/PF_XBTUSD/1d?from=1672531200",
        "bitmex_instruments": "https://www.bitmex.com/api/v1/instrument/active",
        "bitmex_bucket": "https://www.bitmex.com/api/v1/trade/bucketed?binSize=1d&symbol=XBTUSD&count=5&reverse=true",
        "bitfinex_conf": "https://api-pub.bitfinex.com/v2/conf/pub:list:pair:futures",
        "bitfinex_candles": "https://api-pub.bitfinex.com/v2/candles/trade:1D:tBTCF0:USTF0/hist?limit=5",
        "woo_info": "https://api.woox.io/v1/public/info",
        "woo_kline": "https://api-pub.woo.org/v1/hist/kline?symbol=PERP_BTC_USDT&type=1d&start_time=1672531200000",
    }
    for k, u in probes.items():
        st, d = req(u, None, 30, {"Accept": "application/json"})
        out[k] = {"status": st, "snippet": (json.dumps(d) if not isinstance(d, str) else d)[:800] if d is not None else None}
    save("batchnf50_probe.json", out)


def job_unf50data():
    """NF50: daily candles for every USD perp on Kraken Futures (PF_*), Bitfinex (*F0:USTF0) and WOO X (PERP_*_USDT), plus alternate
    terms URLs and the SC 'Payward'/'iFinex' legal-entity search."""
    import re
    rows, info = [], {}
    st, d = req("https://data.opensanctions.org/datasets/latest/my_investor_alert_list/targets.simple.csv", None, 60, {"Accept": "text/csv"})
    names = d if isinstance(d, str) else ""
    info["sc_exact"] = {v: [ln[:160] for ln in names.splitlines() if re.search(rf'"{v}"', ln, re.I)][:3]
                        for v in ("Kraken", "Payward", "Bitfinex", "iFinex", "WOO X", "WOO", "BitMEX")}
    for k, u in {"bitfinex_terms": "https://www.bitfinex.com/legal/terms", "bitfinex_terms2": "https://www.bitfinex.com/terms",
                 "woo_terms2": "https://support.woox.io/hc/en-001/articles/4404611795353", "woo_terms3": "https://woox.io/en/terms-of-service"}.items():
        st, d = req(u, None, 30, {"Accept": "text/html"})
        txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", d if isinstance(d, str) else ""))
        info[k] = {"status": st, "len": len(txt), "malaysia": [txt[max(0, m.start() - 300):m.start() + 300] for m in re.finditer("Malaysia", txt)][:3],
                   "restricted": [txt[max(0, m.start() - 200):m.start() + 600] for m in re.finditer(r"restricted (jurisdiction|countr|territor)", txt, re.I)][:2]}
    _, ins = req("https://futures.kraken.com/derivatives/api/v3/instruments", None, 30)
    syms = [i["symbol"] for i in (ins or {}).get("instruments", []) if str(i.get("symbol", "")).startswith("PF_")]
    for s in syms:
        _, c = req(f"https://futures.kraken.com/api/charts/v1/trade/{s}/1d?from=1640995200", None, 30)
        for x in (c or {}).get("candles", []) if isinstance(c, dict) else []:
            rows.append({"venue": "kraken", "coin": s, "t": int(x["time"]) // 1000, "o": float(x["open"]), "h": float(x["high"]),
                         "l": float(x["low"]), "c": float(x["close"]), "v_base": float(x["volume"])})
        time.sleep(0.3)
    _, conf = req("https://api-pub.bitfinex.com/v2/conf/pub:list:pair:futures", None, 30)
    pairs = [p for p in ((conf or [[]])[0] if isinstance(conf, list) else []) if p.endswith("F0:USTF0")]
    for p in pairs:
        _, c = req(f"https://api-pub.bitfinex.com/v2/candles/trade:1D:t{p}/hist?limit=10000&sort=1", None, 30)
        for x in c if isinstance(c, list) else []:
            if isinstance(x, list) and len(x) >= 6:
                rows.append({"venue": "bitfinex", "coin": p, "t": int(x[0]) // 1000, "o": float(x[1]), "c": float(x[2]), "h": float(x[3]),
                             "l": float(x[4]), "v_base": float(x[5])})
        time.sleep(1.2)
    _, wi = req("https://api.woox.io/v1/public/info", None, 30)
    wsyms = [r["symbol"] for r in (wi or {}).get("rows", []) if str(r.get("symbol", "")).startswith("PERP_")]
    for s in wsyms:
        start = 1640995200000
        for _ in range(12):
            _, c = req(f"https://api-pub.woo.org/v1/hist/kline?symbol={s}&type=1d&start_time={start}", None, 30)
            rr = (((c or {}).get("data") or {}).get("rows") or []) if isinstance(c, dict) else []
            if not rr:
                break
            for x in rr:
                rows.append({"venue": "woo", "coin": s, "t": int(x["start_timestamp"]) // 1000, "o": float(x["open"]), "h": float(x["high"]),
                             "l": float(x["low"]), "c": float(x["close"]), "v_base": float(x["volume"]), "v_usd": float(x.get("amount") or 0)})
            nxt = max(int(x["start_timestamp"]) for x in rr) + 86_400_000
            if nxt <= start or len(rr) < 100:
                break
            start = nxt
            time.sleep(0.3)
        time.sleep(0.3)
    info["counts"] = {"kraken_syms": len(syms), "bitfinex_pairs": len(pairs), "woo_perps": len(wsyms)}
    save("batchnf50_1d.parquet", pd.DataFrame(rows))
    save("batchnf50_stage0b.json", info)


def job_ubatchr16():
    """R16: 1-minute candles over each sampled fill's UTC day (WOO X hist kline 1m; Bitfinex trade:1m), per-fill metrics."""
    smp = pd.read_csv(OUT / "batchr16_sample.csv")
    out = []
    t_end = time.time() + 170 * 60
    for i, r in enumerate(smp.itertuples(index=False)):
        if time.time() > t_end:
            break
        t0 = int(pd.Timestamp(r.day, tz="UTC").timestamp() * 1000)
        t1 = t0 + 86_400_000
        bars = {}
        if r.venue == "woo":
            start = t0
            for _ in range(4):
                st, d = None, None
                for k in range(4):
                    st, d = req(f"https://api-pub.woo.org/v1/hist/kline?symbol={r.coin}&type=1m&start_time={start}&end_time={t1}", None, 30)
                    if st == 200:
                        break
                    time.sleep(3 * (k + 1))
                rr = (((d or {}).get("data") or {}).get("rows") or []) if isinstance(d, dict) else []
                rr = [x for x in rr if t0 <= int(x["start_timestamp"]) < t1]
                for x in rr:
                    bars[int(x["start_timestamp"])] = (float(x["low"]), float(x.get("amount") or 0))
                if not rr:
                    break
                nxt = max(int(x["start_timestamp"]) for x in rr) + 60_000
                if nxt >= t1 or nxt <= start:
                    break
                start = nxt
                time.sleep(0.3)
        else:
            for k in range(4):
                st, d = req(f"https://api-pub.bitfinex.com/v2/candles/trade:1m:t{r.coin}/hist?start={t0}&end={t1 - 1}&limit=1440&sort=1", None, 30)
                if st == 200:
                    break
                time.sleep(5 * (k + 1))
            for x in d if isinstance(d, list) else []:
                if isinstance(x, list) and len(x) >= 6:
                    bars[int(x[0])] = (float(x[4]), float(x[5]) * float(x[2]))
            time.sleep(1.5)
        lows = [b[0] for b in bars.values() if b[0] > 0]
        out.append({"venue": r.venue, "coin": r.coin, "day": r.day, "minutes": len(bars), "min_low": min(lows) if lows else None,
                    "vol_below_usd": sum(b[1] for b in bars.values() if 0 < b[0] <= r.px),
                    "minutes_through": sum(1 for b in bars.values() if 0 < b[0] <= r.px * 0.995)})
        if i % 50 == 0:
            print(f"  {i}/{len(smp)}", flush=True)
            save("batchr16_minutes.parquet", pd.DataFrame(out))
    save("batchr16_minutes.parquet", pd.DataFrame(out))



def job_ubatchr16woo():
    """R16 addendum 1-2: WOO X 1-minute candles for each sampled fill's UTC day, using page/size pagination (size 1000)."""
    smp = pd.read_csv(OUT / "batchr16_sample.csv")
    smp = smp[smp["venue"] == "woo"]
    out = []
    for i, r in enumerate(smp.itertuples(index=False)):
        t0 = int(pd.Timestamp(r.day, tz="UTC").timestamp() * 1000)
        t1 = t0 + 86_400_000
        bars = {}
        for page in range(1, 5):
            st, d = None, None
            for k in range(4):
                st, d = req(f"https://api-pub.woo.org/v1/hist/kline?symbol={r.coin}&type=1m&start_time={t0}&end_time={t1}&page={page}&size=1000",
                            None, 30)
                if st == 200:
                    break
                time.sleep(3 * (k + 1))
            rr = (((d or {}).get("data") or {}).get("rows") or []) if isinstance(d, dict) else []
            new = 0
            for x in rr:
                ts = int(x["start_timestamp"])
                if t0 <= ts < t1 and ts not in bars:
                    bars[ts] = (float(x["low"]), float(x.get("amount") or 0))
                    new += 1
            if not rr or new == 0 or len(bars) >= 1440:
                break
            time.sleep(0.3)
        lows = [b[0] for b in bars.values() if b[0] > 0]
        out.append({"venue": "woo", "coin": r.coin, "day": r.day, "minutes": len(bars), "min_low": min(lows) if lows else None,
                    "vol_below_usd": sum(b[1] for b in bars.values() if 0 < b[0] <= r.px),
                    "minutes_through": sum(1 for b in bars.values() if 0 < b[0] <= r.px * 0.995)})
        if i % 50 == 0:
            print(f"  {i}/{len(smp)} minutes {len(bars)}", flush=True)
    save("batchr16_minutes_woo.parquet", pd.DataFrame(out))


def job_unf51probe():
    """NF51 Stage 0: Kalshi public market-data endpoints (settled markets, candlesticks live/historical, cutoff) and Polymarket read
    APIs (gamma markets, clob prices-history) from GitHub's servers; Kalshi eligibility text."""
    import re
    out = {}
    base = "https://api.elections.kalshi.com/trade-api/v2"
    for k, u in {"kalshi_markets_settled": f"{base}/markets?status=settled&limit=5",
                 "kalshi_cutoff": f"{base}/historical/cutoff",
                 "kalshi_series": f"{base}/series?limit=5",
                 "poly_gamma": "https://gamma-api.polymarket.com/markets?closed=true&limit=3",
                 "poly_clob_hist": "https://clob.polymarket.com/prices-history?market=0&interval=max"}.items():
        st, d = req(u, None, 30, {"Accept": "application/json"})
        out[k] = {"status": st, "snippet": (json.dumps(d) if not isinstance(d, str) else d)[:1500] if d is not None else None}
    try:
        st, d = req(f"{base}/markets?status=settled&limit=1", None, 30)
        m = (d or {}).get("markets", [{}])[0]
        tk, ser = m.get("ticker"), m.get("event_ticker", "").split("-")[0]
        ct = int(pd.Timestamp(m.get("close_time")).timestamp())
        for k, u in {"kalshi_candles_live": f"{base}/series/{ser}/markets/{tk}/candlesticks?start_ts={ct - 30 * 86400}&end_ts={ct}&period_interval=1440",
                     "kalshi_candles_hist": f"{base}/historical/markets/{tk}/candlesticks?start_ts={ct - 30 * 86400}&end_ts={ct}&period_interval=1440"}.items():
            st, d = req(u, None, 30)
            out[k] = {"status": st, "snippet": (json.dumps(d) if not isinstance(d, str) else d)[:1500] if d is not None else None}
    except Exception as e:  # noqa: BLE001
        out["candle_err"] = str(e)
    for k, u in {"kalshi_eligibility": "https://help.kalshi.com/en/articles/13823778-international-access",
                 "kalshi_terms": "https://kalshi.com/docs/kalshi-member-agreement.pdf"}.items():
        st, d = req(u, None, 30, {"Accept": "text/html"})
        txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", d if isinstance(d, str) else ""))
        out[k] = {"status": st, "len": len(txt), "malaysia": [txt[max(0, m.start() - 300):m.start() + 300] for m in re.finditer("Malaysia", txt)][:3]}
    save("batchnf51_probe.json", out)


def job_ubatchnf51():
    """NF51 (addendum 3): Polymarket closed binary markets with volume >= $100K, listed via weekly end-date windows (gamma caps rows at
    100 and offset at ~2,000), then daily prices-history of outcome 0, resumable across runs."""
    mp = OUT / "batchnf51_markets.parquet"
    hp = OUT / "batchnf51_hist.parquet"
    if mp.exists() and len(pd.read_parquet(mp)) > 1000:
        mk = pd.read_parquet(mp).to_dict("records")
    else:
        mk, seen = [], set()
        w = pd.Timestamp("2022-11-01", tz="UTC")
        while w < pd.Timestamp("2026-11-30", tz="UTC"):
            w2 = w + pd.Timedelta(days=7)
            for off in range(0, 2000, 100):
                q = (f"https://gamma-api.polymarket.com/markets?closed=true&limit=100&offset={off}&volume_num_min=100000"
                     f"&end_date_min={w.strftime('%Y-%m-%dT%H:%M:%SZ')}&end_date_max={w2.strftime('%Y-%m-%dT%H:%M:%SZ')}")
                st, d = None, None
                for k in range(4):
                    st, d = req(q, None, 60)
                    if st == 200:
                        break
                    time.sleep(3 * (k + 1))
                rows = d if isinstance(d, list) else []
                for m in rows:
                    if m.get("id") in seen:
                        continue
                    seen.add(m.get("id"))
                    try:
                        toks = json.loads(m.get("clobTokenIds") or "[]")
                        outs = json.loads(m.get("outcomes") or "[]")
                        px = json.loads(m.get("outcomePrices") or "[]")
                    except (TypeError, ValueError):
                        continue
                    if len(toks) != 2 or len(px) != 2:
                        continue
                    tags = m.get("tags") or []
                    mk.append({"id": m.get("id"), "q": (m.get("question") or "")[:200], "token0": toks[0], "out0": outs[0] if outs else None,
                               "final0": px[0], "final1": px[1], "vol": float(m.get("volumeNum") or 0), "end": m.get("endDate"),
                               "closed_time": m.get("closedTime"),
                               "category": m.get("category") or (tags[0].get("label") if tags and isinstance(tags[0], dict) else None)})
                if len(rows) < 100:
                    break
                time.sleep(0.2)
            w = w2
        save("batchnf51_markets.parquet", pd.DataFrame(mk))
    print(f"  markets with volume >= $100K: {len(mk)}", flush=True)
    hist = pd.read_parquet(hp).to_dict("records") if hp.exists() else []
    done = {h["id"] for h in hist} | set((json.loads((OUT / "batchnf51_nohist.json").read_text()) if (OUT / "batchnf51_nohist.json").exists() else []))
    nohist = list(done - {h["id"] for h in hist})
    t_end = time.time() + 150 * 60
    todo = [m for m in mk if m["id"] not in done]
    print(f"  histories to fetch this run: {len(todo)}", flush=True)
    for i, m in enumerate(todo):
        if time.time() > t_end:
            print(f"  time cap after {i}; re-trigger to resume", flush=True)
            break
        st, d = req(f"https://clob.polymarket.com/prices-history?market={m['token0']}&interval=max&fidelity=1440", None, 30)
        got = [{"id": m["id"], "t": int(x["t"]), "p": float(x["p"])} for x in ((d or {}).get("history", []) if isinstance(d, dict) else [])]
        if got:
            hist += got
        else:
            nohist.append(m["id"])
        time.sleep(0.2)
        if i % 1000 == 0:
            print(f"  {i}/{len(todo)}", flush=True)
            save("batchnf51_hist.parquet", pd.DataFrame(hist))
            (OUT / "batchnf51_nohist.json").write_text(json.dumps(nohist))
    save("batchnf51_hist.parquet", pd.DataFrame(hist))
    (OUT / "batchnf51_nohist.json").write_text(json.dumps(nohist))
    left = len([m for m in mk if m["id"] not in ({h["id"] for h in hist} | set(nohist))])
    print(f"  histories remaining after this run: {left}", flush=True)


def job_unf51gamma():
    """NF51 diagnostic: how gamma pagination and filters behave (status, count, volume range, date range per request)."""
    out = []
    g = "https://gamma-api.polymarket.com/markets"
    tests = [f"{g}?closed=true&limit=500&offset={o}&order=volumeNum&ascending=false" for o in (0, 500, 1000, 5000)]
    tests += [f"{g}?closed=true&limit=500&offset={o}" for o in (0, 500, 10000, 50000)]
    tests += [f"{g}?closed=true&limit=500&offset={o}&volume_num_min=100000" for o in (0, 500, 1000, 3000)]
    tests += [f"{g}?closed=true&limit=500&volume_num_min=100000&end_date_min=2025-01-01T00:00:00Z",
              f"{g}?closed=true&limit=500&volume_num_min=100000&end_date_max=2025-01-01T00:00:00Z"]
    for u in tests:
        st, d = req(u, None, 60)
        rows = d if isinstance(d, list) else []
        vols = [float(m.get("volumeNum") or 0) for m in rows]
        ends = sorted(str(m.get("endDate") or "") for m in rows)
        out.append({"url": u.split("markets?")[1], "status": st, "n": len(rows), "vol_min": min(vols) if vols else None,
                    "vol_max": max(vols) if vols else None, "end_min": ends[0] if ends else None, "end_max": ends[-1] if ends else None,
                    "type": type(d).__name__, "snippet": (json.dumps(d)[:200] if d is not None and not isinstance(d, list) else None)})
        time.sleep(1)
    save("batchnf51_gamma_diag.json", out)


def job_ubatchnf5x():
    """NF54/NF55 extra data: Polymarket gamma events (weekly end-date windows, closed, volume >= $100K) with member market ids and the
    negRisk flag; Deribit DVOL daily history for BTC and ETH."""
    ev, seen = [], set()
    w = pd.Timestamp("2022-11-01", tz="UTC")
    while w < pd.Timestamp("2026-11-30", tz="UTC"):
        w2 = w + pd.Timedelta(days=7)
        for off in range(0, 2000, 100):
            q = (f"https://gamma-api.polymarket.com/events?closed=true&limit=100&offset={off}&volume_min=100000"
                 f"&end_date_min={w.strftime('%Y-%m-%dT%H:%M:%SZ')}&end_date_max={w2.strftime('%Y-%m-%dT%H:%M:%SZ')}")
            st, d = None, None
            for k in range(4):
                st, d = req(q, None, 60)
                if st == 200:
                    break
                time.sleep(3 * (k + 1))
            rows = d if isinstance(d, list) else []
            for e in rows:
                if e.get("id") in seen:
                    continue
                seen.add(e.get("id"))
                ev.append({"event_id": e.get("id"), "title": (e.get("title") or "")[:200], "negRisk": bool(e.get("negRisk")),
                           "market_ids": json.dumps([m.get("id") for m in e.get("markets") or []])})
            if len(rows) < 100:
                break
            time.sleep(0.2)
        w = w2
    save("batchnf54_events.parquet", pd.DataFrame(ev))
    dv = []
    for cur in ("BTC", "ETH"):
        start = int(pd.Timestamp("2022-06-01", tz="UTC").timestamp() * 1000)
        end_all = int(time.time() * 1000)
        while start < end_all:
            end = min(start + 900 * 86_400_000, end_all)
            st, d = req(f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency={cur}&start_timestamp={start}"
                        f"&end_timestamp={end}&resolution=1D", None, 30)
            rows = (((d or {}).get("result") or {}).get("data") or []) if isinstance(d, dict) else []
            for x in rows:
                dv.append({"cur": cur, "t": int(x[0]), "o": x[1], "h": x[2], "l": x[3], "c": x[4]})
            start = end
            time.sleep(0.5)
    save("batchnf55_dvol.parquet", pd.DataFrame(dv))


def job_ud14kalshi():
    """D14: Kalshi settled markets (volume >= 10,000 contracts, monthly close windows 2021-07..2026-11) and daily candlesticks
    (live route after the historical cutoff, historical route before), resumable; Deribit terms text for NF56 Stage 0."""
    import re
    base = "https://api.elections.kalshi.com/trade-api/v2"
    mp, cp = OUT / "d14_kalshi_markets.parquet", OUT / "d14_kalshi_candles.parquet"
    if mp.exists() and len(pd.read_parquet(mp)) > 100:
        mk = pd.read_parquet(mp).to_dict("records")
    else:
        mk = []
        m0 = pd.Timestamp("2021-07-01", tz="UTC")
        while m0 < pd.Timestamp("2026-12-01", tz="UTC"):
            m1 = m0 + pd.DateOffset(months=1)
            cur = ""
            for _ in range(200):
                q = f"{base}/markets?status=settled&limit=1000&min_close_ts={int(m0.timestamp())}&max_close_ts={int(m1.timestamp())}" + (f"&cursor={cur}" if cur else "")
                st, d = None, None
                for k in range(4):
                    st, d = req(q, None, 60)
                    if st == 200:
                        break
                    time.sleep(5 * (k + 1))
                rows = (d or {}).get("markets", []) if isinstance(d, dict) else []
                for m in rows:
                    if float(m.get("volume") or 0) >= 10_000 and m.get("result") in ("yes", "no"):
                        mk.append({"ticker": m.get("ticker"), "event": m.get("event_ticker"), "series": str(m.get("event_ticker", "")).split("-")[0],
                                   "result": m.get("result"), "volume": float(m.get("volume") or 0), "close": m.get("close_time"),
                                   "title": (m.get("title") or "")[:200], "category": m.get("category")})
                cur = (d or {}).get("cursor") if isinstance(d, dict) else None
                if not cur or not rows:
                    break
                time.sleep(0.3)
            m0 = m1
        save("d14_kalshi_markets.parquet", pd.DataFrame(mk))
    print(f"  Kalshi settled markets with volume >= 10,000: {len(mk)}", flush=True)
    st, d = req(f"{base}/historical/cutoff", None, 30)
    cut = pd.Timestamp((d or {}).get("market_settled_ts", "2026-09-30T00:00:00Z")) if isinstance(d, dict) else pd.Timestamp("2026-09-30", tz="UTC")
    cand = pd.read_parquet(cp).to_dict("records") if cp.exists() else []
    done = {c["ticker"] for c in cand} | set(json.loads((OUT / "d14_nocandles.json").read_text()) if (OUT / "d14_nocandles.json").exists() else [])
    nocand = list(done - {c["ticker"] for c in cand})
    t_end = time.time() + 140 * 60
    todo = sorted([m for m in mk if m["ticker"] not in done], key=lambda m: -m["volume"])
    print(f"  candles to fetch this run: {len(todo)}", flush=True)
    for i, m in enumerate(todo):
        if time.time() > t_end:
            print(f"  time cap after {i}; re-trigger to resume", flush=True)
            break
        ct = int(pd.Timestamp(m["close"]).timestamp())
        s0 = ct - 120 * 86_400
        if pd.Timestamp(m["close"]) > cut:
            u = f"{base}/series/{m['series']}/markets/{m['ticker']}/candlesticks?start_ts={s0}&end_ts={ct}&period_interval=1440"
        else:
            u = f"{base}/historical/markets/{m['ticker']}/candlesticks?start_ts={s0}&end_ts={ct}&period_interval=1440"
        st, d = req(u, None, 30)
        cs = (d or {}).get("candlesticks", []) if isinstance(d, dict) else []
        got = 0
        for c in cs:
            pr = c.get("price") or {}
            yb, ya = c.get("yes_bid") or {}, c.get("yes_ask") or {}
            close = pr.get("close") if pr.get("close") is not None else None
            mid = (yb.get("close") + ya.get("close")) / 2 if yb.get("close") is not None and ya.get("close") is not None else None
            p = close if close is not None else mid
            if p is None:
                continue
            p = float(p) / (100 if float(p) > 1 else 1)
            cand.append({"ticker": m["ticker"], "t": int(c.get("end_period_ts") or 0), "p": p, "vol": float(c.get("volume") or 0)})
            got += 1
        if not got:
            nocand.append(m["ticker"])
        time.sleep(0.12)
        if i % 1000 == 0:
            print(f"  {i}/{len(todo)} candles {len(cand)}", flush=True)
            save("d14_kalshi_candles.parquet", pd.DataFrame(cand))
            (OUT / "d14_nocandles.json").write_text(json.dumps(nocand))
    save("d14_kalshi_candles.parquet", pd.DataFrame(cand))
    (OUT / "d14_nocandles.json").write_text(json.dumps(nocand))
    st, d = req("https://www.deribit.com/kb/terms-of-service", None, 30, {"Accept": "text/html"})
    txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", d if isinstance(d, str) else ""))
    save("nf56_deribit_terms.json", {"status": st, "len": len(txt), "malaysia": [txt[max(0, x.start() - 300):x.start() + 300] for x in re.finditer("Malaysia", txt)][:3],
                                     "restricted": [txt[max(0, x.start() - 200):x.start() + 800] for x in re.finditer(r"restricted (jurisdiction|countr|territor)", txt, re.I)][:3]})


def job_uprobe5():
    """Diagnostic: gamma /events filter names; Kalshi settled-market fields and filters; Deribit terms URLs."""
    out = {}
    g = "https://gamma-api.polymarket.com/events"
    for q in ("closed=true&limit=5", "closed=true&limit=5&volume_min=100000", "closed=true&limit=5&volume_num_min=100000",
              "closed=true&limit=5&end_date_min=2025-01-01T00:00:00Z&end_date_max=2025-01-08T00:00:00Z",
              "closed=true&limit=5&end_date_min=2025-01-01&end_date_max=2025-01-08"):
        st, d = req(f"{g}?{q}", None, 60)
        rows = d if isinstance(d, list) else []
        out["events " + q] = {"status": st, "n": len(rows), "keys": sorted(rows[0].keys())[:60] if rows else None,
                              "vol": [r.get("volume") for r in rows][:5], "negRisk": [r.get("negRisk") for r in rows][:5],
                              "n_markets": [len(r.get("markets") or []) for r in rows][:5]}
    k = "https://api.elections.kalshi.com/trade-api/v2/markets"
    for q in ("status=settled&limit=5", "status=settled&limit=5&min_close_ts=1735689600&max_close_ts=1738368000",
              "status=finalized&limit=5", "status=closed&limit=5&min_close_ts=1735689600&max_close_ts=1738368000"):
        st, d = req(f"{k}?{q}", None, 60)
        rows = (d or {}).get("markets", []) if isinstance(d, dict) else []
        out["kalshi " + q] = {"status": st, "n": len(rows), "keys": sorted(rows[0].keys()) if rows else None,
                              "sample": {kk: rows[0].get(kk) for kk in ("ticker", "volume", "volume_fp", "volume_24h", "result", "status",
                                                                        "close_time", "category") if rows and kk in rows[0]},
                              "snippet": None if rows else (json.dumps(d)[:300] if d is not None else None)}
    for u in ("https://www.deribit.com/kb/terms-of-service", "https://legal.deribit.com/terms-of-service",
              "https://www.deribit.com/pages/information/terms-of-service"):
        st, d = req(u, None, 30, {"Accept": "text/html"})
        out["deribit " + u] = {"status": st, "len": len(d) if isinstance(d, str) else 0, "has_malaysia": "Malaysia" in (d if isinstance(d, str) else "")}
    save("probe5.json", out)


def job_unf55hist():
    """NF55: price histories only for markets whose question parses as a BTC/ETH 'above $K' or 'reach/hit $K' threshold (the NF55
    registered regexes), appended to batchnf51_hist.parquet."""
    import re
    ra = re.compile(r"\b(bitcoin|btc|ethereum|eth)\b.*?\babove\s*\$?\s*([\d,]+(?:\.\d+)?)\s*(k)?", re.IGNORECASE)
    rt = re.compile(r"\b(bitcoin|btc|ethereum|eth)\b.*?\b(reach|hit)\s*\$?\s*([\d,]+(?:\.\d+)?)\s*(k)?", re.IGNORECASE)
    mk = pd.read_parquet(OUT / "batchnf51_markets.parquet")
    hist = pd.read_parquet(OUT / "batchnf51_hist.parquet")
    have = set(hist["id"])
    sel = mk[mk["q"].fillna("").map(lambda q: bool(ra.search(q) or rt.search(q))) & ~mk["id"].isin(have)]
    print(f"  threshold markets to fetch: {len(sel)}", flush=True)
    rows = []
    for i, m in enumerate(sel.itertuples(index=False)):
        st, d = req(f"https://clob.polymarket.com/prices-history?market={m.token0}&interval=max&fidelity=1440", None, 30)
        rows += [{"id": m.id, "t": int(x["t"]), "p": float(x["p"])} for x in ((d or {}).get("history", []) if isinstance(d, dict) else [])]
        time.sleep(0.2)
        if i % 500 == 0:
            print(f"  {i}/{len(sel)}", flush=True)
    save("batchnf51_hist.parquet", pd.concat([hist, pd.DataFrame(rows)], ignore_index=True))


def job_ulucidpay():
    """Lucid payout-method and payout-policy pages (text) for the pre-live checks."""
    import re
    pages = {"payout_methods": "https://support.lucidtrading.com/en/articles/12890325-payout-methods",
             "faq": "https://lucidtrading.com/faq/"}
    out = {}
    for k, u in pages.items():
        st, d = req(u, None, 30, {"Accept": "text/html"})
        txt = d if isinstance(d, str) else ""
        txt = re.sub(r"<script.*?</script>|<style.*?</style>", " ", txt, flags=re.S)
        out[k] = {"status": st, "url": u, "text": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt))[:20000]}
    save("lucid_payout_pages.json", out)


# ---- NF58 #804 odd-lot tender offers (docs/PREREG_BATCH_NF58_20261201.md) ------------------------------------------
SEC_UA = {"User-Agent": "LongConvexityResearch admin@example.org", "Accept": "application/json, text/html"}  # generic, no personal data


def _sec(url, timeout=60):
    time.sleep(0.15)  # SEC fair-access: <= 10 requests a second
    return req(url, None, timeout, SEC_UA)


def _text(html):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html or "", flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"&nbsp;|&#160;|&#xa0;", " ", t)
    t = re.sub(r"&#8217;|&rsquo;", "'", t)
    t = re.sub(r"&amp;", "&", t)
    return re.sub(r"\s+", " ", t)


def _snips(txt, keys, width=260, cap=40):
    out = []
    for m in re.finditer(keys, txt, flags=re.I):
        s = txt[max(0, m.start() - width): m.end() + width]
        if "$" in s:
            out.append(s)
        if len(out) >= cap:
            break
    return out


def _efts(q, forms, start, end):
    hits, frm = [], 0
    while True:
        u = ("https://efts.sec.gov/LATEST/search-index?" + urllib.parse.urlencode(
            {"q": q, "forms": forms, "dateRange": "custom", "startdt": start, "enddt": end, "from": frm}))
        st, d = _sec(u)
        if st != 200 or not isinstance(d, dict):
            print(f"  efts {forms} {start}..{end} from {frm}: status {st}", flush=True)
            break
        h = d.get("hits", {}).get("hits", [])
        hits += h
        tot = d.get("hits", {}).get("total", {}).get("value", 0)
        frm += len(h)
        if not h or frm >= tot or frm >= 9900:
            break
    return hits


def job_unf58tender():
    import gzip
    rows, diag = [], {}
    st, tick = _sec("https://www.sec.gov/files/company_tickers.json")
    diag["tickers_status"] = st
    cik2t = {}
    if isinstance(tick, dict):
        for v in tick.values():
            cik2t.setdefault(int(v["cik_str"]), v["ticker"])
    for form, q in (("SC TO-I", '"odd lot"'), ("SC TO-I/A", '"accepted for purchase"')):
        for y in range(2015, 2027):
            hits = _efts(q, form, f"{y}-01-01", f"{y}-12-31")
            diag[f"{form} {y}"] = len(hits)
            print(f"  {form} {y}: {len(hits)} hits", flush=True)
            for h in hits:
                s = h.get("_source", {})
                adsh = s.get("adsh") or h.get("_id", "").split(":")[0]
                fn = h.get("_id", "").split(":")[-1]
                for cik in s.get("ciks", [])[:1]:
                    rows.append({"form": form, "cik": int(cik), "name": (s.get("display_names") or [""])[0],
                                 "file_date": s.get("file_date"), "adsh": adsh, "file": fn,
                                 "file_type": s.get("file_type"), "ticker": cik2t.get(int(cik))})
    df = pd.DataFrame(rows).drop_duplicates(["form", "adsh", "file"])
    # documents: offer-to-purchase / results exhibits only (skip letters of transmittal), price snippets kept
    keep = df[df["file_type"].fillna("").str.contains(r"EX-99|SC TO-I", regex=True)
              & ~df["file"].str.contains(r"(?i)letter|transmittal|notice.of.guar", regex=True)]
    snips = {}
    for r in keep.itertuples():
        u = f"https://www.sec.gov/Archives/edgar/data/{r.cik}/{r.adsh.replace('-', '')}/{r.file}"
        st, d = _sec(u)
        txt = _text(d if isinstance(d, str) else "")
        key = r"per share|purchase price|odd lot|accepted for purchase|price range|not greater than|nor less than"
        snips[f"{r.form}|{r.adsh}|{r.file}"] = {"status": st, "len": len(txt), "s": _snips(txt, key)}
    diag["docs"] = len(snips)
    (OUT / "nf58_tender_snips.json.gz").write_bytes(gzip.compress(json.dumps(snips).encode()))
    print(f"  wrote nf58_tender_snips.json.gz: {len(snips)} docs", flush=True)
    save("nf58_tender_filings.parquet", df)
    # prices for every ticker with an initial filing: Yahoo daily chart from 10 days before to 200 days after
    px = []
    for (t, fd), _ in df[(df["form"] == "SC TO-I") & df["ticker"].notna()].groupby(["ticker", "file_date"]):
        p1 = int(pd.Timestamp(fd).timestamp()) - 10 * 86400
        p2 = p1 + 210 * 86400
        st, d = req(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(t)}?period1={p1}&period2={p2}&interval=1d",
                    None, 30, {"User-Agent": "Mozilla/5.0"})
        time.sleep(0.3)
        try:
            res = d["chart"]["result"][0]
            q = res["indicators"]["quote"][0]
            for ts, c in zip(res["timestamp"], q["close"]):
                if c is not None:
                    px.append({"ticker": t, "file_date": fd, "t": int(ts), "c": float(c)})
        except Exception:  # noqa: BLE001
            diag.setdefault("px_fail", []).append([t, fd, st])
    save("nf58_tender_px.parquet", pd.DataFrame(px))
    save("nf58_tender_diag.json", diag)


def job_unf58rsplit():
    """NF58 #805: reverse-split filings that round fractions up; ratio/effective-date snippets; Yahoo prices with split events."""
    import gzip
    rows, diag = [], {}
    st, tick = _sec("https://www.sec.gov/files/company_tickers.json")
    cik2t = {}
    if isinstance(tick, dict):
        for v in tick.values():
            cik2t.setdefault(int(v["cik_str"]), v["ticker"])
    q = '"reverse stock split" "rounded up"'
    for form in ("8-K", "DEF 14C", "PRE 14C", "DEF 14A"):
        for y in range(2019, 2027):
            for half in (("01-01", "06-30"), ("07-01", "12-31")):
                hits = _efts(q, form, f"{y}-{half[0]}", f"{y}-{half[1]}")
                diag[f"{form} {y} {half[0]}"] = len(hits)
                for h in hits:
                    s = h.get("_source", {})
                    adsh = s.get("adsh") or h.get("_id", "").split(":")[0]
                    for cik in s.get("ciks", [])[:1]:
                        rows.append({"form": form, "cik": int(cik), "name": (s.get("display_names") or [""])[0],
                                     "file_date": s.get("file_date"), "adsh": adsh, "file": h.get("_id", "").split(":")[-1],
                                     "file_type": s.get("file_type"), "ticker": cik2t.get(int(cik))})
            print(f"  {form} {y}: {sum(v for k, v in diag.items() if k.startswith(f'{form} {y}'))} hits", flush=True)
    df = pd.DataFrame(rows).drop_duplicates(["adsh", "file"])
    save("nf58_rsplit_filings.parquet", df)
    snips = {}
    for r in df[df["form"] == "8-K"].itertuples():
        u = f"https://www.sec.gov/Archives/edgar/data/{r.cik}/{r.adsh.replace('-', '')}/{r.file}"
        st, d = _sec(u)
        txt = _text(d if isinstance(d, str) else "")
        out = []
        for m in re.finditer(r"rounded up|reverse (stock )?split|effective|1-for-\d+|one-for-|ratio", txt, flags=re.I):
            out.append(txt[max(0, m.start() - 200): m.end() + 200])
            if len(out) >= 25:
                break
        snips[f"{r.adsh}|{r.file}"] = {"status": st, "s": out}
    (OUT / "nf58_rsplit_snips.json.gz").write_bytes(gzip.compress(json.dumps(snips).encode()))
    print(f"  wrote nf58_rsplit_snips.json.gz: {len(snips)} docs", flush=True)
    px, splits = [], []
    for (t, fd), _ in df[df["ticker"].notna()].groupby(["ticker", "file_date"]):
        p1 = int(pd.Timestamp(fd).timestamp()) - 10 * 86400
        p2 = p1 + 200 * 86400
        st, d = req(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(t)}?period1={p1}&period2={p2}"
                    "&interval=1d&events=splits", None, 30, {"User-Agent": "Mozilla/5.0"})
        time.sleep(0.3)
        try:
            res = d["chart"]["result"][0]
            q0 = res["indicators"]["quote"][0]
            for ts, c in zip(res["timestamp"], q0["close"]):
                if c is not None:
                    px.append({"ticker": t, "file_date": fd, "t": int(ts), "c": float(c)})
            for e in (res.get("events", {}).get("splits", {}) or {}).values():
                splits.append({"ticker": t, "file_date": fd, "t": int(e["date"]), "num": float(e["numerator"]),
                               "den": float(e["denominator"])})
        except Exception:  # noqa: BLE001
            diag.setdefault("px_fail", []).append([t, fd, st])
    save("nf58_rsplit_px.parquet", pd.DataFrame(px))
    save("nf58_rsplit_splits.parquet", pd.DataFrame(splits))
    save("nf58_rsplit_diag.json", diag)


def job_unf58cashout():
    """NF58 #810: going-private reverse/forward-split cash-outs; price/threshold snippets; Yahoo prices."""
    import gzip
    rows, diag = [], {}
    st, tick = _sec("https://www.sec.gov/files/company_tickers.json")
    cik2t = {}
    if isinstance(tick, dict):
        for v in tick.values():
            cik2t.setdefault(int(v["cik_str"]), v["ticker"])
    q = '"reverse stock split" "fractional" "in cash" "holders of record"'
    for form in ("SC 13E3", "SC 13E3/A", "DEF 14A", "DEF 14C", "PRE 14A", "PRE 14C"):
        for y in range(2015, 2027):
            hits = _efts(q, form, f"{y}-01-01", f"{y}-12-31")
            diag[f"{form} {y}"] = len(hits)
            for h in hits:
                s = h.get("_source", {})
                adsh = s.get("adsh") or h.get("_id", "").split(":")[0]
                for cik in s.get("ciks", [])[:1]:
                    rows.append({"form": form, "cik": int(cik), "name": (s.get("display_names") or [""])[0],
                                 "file_date": s.get("file_date"), "adsh": adsh, "file": h.get("_id", "").split(":")[-1],
                                 "file_type": s.get("file_type"), "ticker": cik2t.get(int(cik))})
        print(f"  {form}: {sum(v for k, v in diag.items() if k.startswith(form + ' '))} hits", flush=True)
    df = pd.DataFrame(rows).drop_duplicates(["adsh", "file"])
    save("nf58_cashout_filings.parquet", df)
    # documents only for companies that filed a 13E-3 (going-private), to keep the request count bounded
    gp = set(df.loc[df["form"].str.startswith("SC 13E3"), "cik"])
    snips = {}
    for r in df[df["cik"].isin(gp)].itertuples():
        u = f"https://www.sec.gov/Archives/edgar/data/{r.cik}/{r.adsh.replace('-', '')}/{r.file}"
        st, d = _sec(u)
        txt = _text(d if isinstance(d, str) else "")
        key = r"per (pre-split |pre-reverse split )?share|in cash|fewer than|reverse stock split|forward stock split|abandon|effective"
        snips[f"{r.form}|{r.adsh}|{r.file}"] = {"status": st, "s": _snips(txt, key, width=240, cap=40)}
    (OUT / "nf58_cashout_snips.json.gz").write_bytes(gzip.compress(json.dumps(snips).encode()))
    print(f"  wrote nf58_cashout_snips.json.gz: {len(snips)} docs", flush=True)
    px = []
    first = df[df["cik"].isin(gp)].sort_values("file_date").groupby("cik").first().reset_index()
    for r in first[first["ticker"].notna()].itertuples():
        p1 = int(pd.Timestamp(r.file_date).timestamp()) - 10 * 86400
        p2 = p1 + 400 * 86400
        st, d = req(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(r.ticker)}?period1={p1}&period2={p2}"
                    "&interval=1d&events=splits", None, 30, {"User-Agent": "Mozilla/5.0"})
        time.sleep(0.3)
        try:
            res = d["chart"]["result"][0]
            for ts, c in zip(res["timestamp"], res["indicators"]["quote"][0]["close"]):
                if c is not None:
                    px.append({"ticker": r.ticker, "cik": r.cik, "t": int(ts), "c": float(c)})
        except Exception:  # noqa: BLE001
            diag.setdefault("px_fail", []).append([r.ticker, r.file_date, st])
    diag["going_private_ciks"] = len(gp)
    save("nf58_cashout_px.parquet", pd.DataFrame(px))
    save("nf58_cashout_diag.json", diag)


def job_unf58roundup():
    """NF58 #811: mergers/spin-offs that round fractional shares up (reverse splits excluded later by the scorer)."""
    import gzip
    rows, diag = [], {}
    st, tick = _sec("https://www.sec.gov/files/company_tickers.json")
    cik2t = {}
    if isinstance(tick, dict):
        for v in tick.values():
            cik2t.setdefault(int(v["cik_str"]), v["ticker"])
    for q in ('"rounded up to the nearest whole share" "merger"', '"rounded up to the nearest whole share" "distribution"'):
        for form in ("8-K", "S-4", "424B3", "10-12B"):
            for y in range(2015, 2027):
                hits = _efts(q, form, f"{y}-01-01", f"{y}-12-31")
                diag[f"{q[:40]} {form} {y}"] = len(hits)
                for h in hits:
                    s = h.get("_source", {})
                    adsh = s.get("adsh") or h.get("_id", "").split(":")[0]
                    for cik in s.get("ciks", [])[:2]:   # S-4s list both parties
                        rows.append({"q": q, "form": form, "cik": int(cik), "name": (s.get("display_names") or [""])[0],
                                     "file_date": s.get("file_date"), "adsh": adsh, "file": h.get("_id", "").split(":")[-1],
                                     "ticker": cik2t.get(int(cik))})
            print(f"  {q[:50]} {form}: {sum(v for k, v in diag.items() if k.startswith(q[:40] + ' ' + form))} hits", flush=True)
    df = pd.DataFrame(rows).drop_duplicates(["adsh", "file", "cik"])
    save("nf58_roundup_filings.parquet", df)
    snips = {}
    for r in df.drop_duplicates(["adsh", "file"]).itertuples():
        u = f"https://www.sec.gov/Archives/edgar/data/{r.cik}/{r.adsh.replace('-', '')}/{r.file}"
        st, d = _sec(u)
        txt = _text(d if isinstance(d, str) else "")
        out = []
        for m in re.finditer(r"rounded up|exchange ratio|for each share|reverse (stock )?split|distribution ratio", txt, flags=re.I):
            out.append(txt[max(0, m.start() - 250): m.end() + 250])
            if len(out) >= 25:
                break
        snips[f"{r.adsh}|{r.file}"] = {"status": st, "s": out}
    (OUT / "nf58_roundup_snips.json.gz").write_bytes(gzip.compress(json.dumps(snips).encode()))
    print(f"  wrote nf58_roundup_snips.json.gz: {len(snips)} docs", flush=True)
    save("nf58_roundup_diag.json", diag)


def job_unf58gpmerge():
    """NF58 #814: 13E-3 going-private cash mergers; price/completion snippets; Yahoo prices with volume."""
    import gzip
    rows, diag = [], {}
    st, tick = _sec("https://www.sec.gov/files/company_tickers.json")
    cik2t = {}
    if isinstance(tick, dict):
        for v in tick.values():
            cik2t.setdefault(int(v["cik_str"]), v["ticker"])
    for form in ("SC 13E3", "SC 13E3/A"):
        for y in range(2015, 2027):
            hits = _efts('"merger" "per share in cash"', form, f"{y}-01-01", f"{y}-12-31")
            diag[f"{form} {y}"] = len(hits)
            for h in hits:
                s = h.get("_source", {})
                adsh = s.get("adsh") or h.get("_id", "").split(":")[0]
                for cik in s.get("ciks", [])[:1]:
                    rows.append({"form": form, "cik": int(cik), "name": (s.get("display_names") or [""])[0],
                                 "file_date": s.get("file_date"), "adsh": adsh, "file": h.get("_id", "").split(":")[-1],
                                 "ticker": cik2t.get(int(cik))})
        print(f"  {form}: {sum(v for k, v in diag.items() if k.startswith(form + ' '))} hits", flush=True)
    df = pd.DataFrame(rows).drop_duplicates(["adsh", "file"])
    save("nf58_gpmerge_filings.parquet", df)
    snips = {}
    for r in df.itertuples():
        u = f"https://www.sec.gov/Archives/edgar/data/{r.cik}/{r.adsh.replace('-', '')}/{r.file}"
        st, d = _sec(u)
        txt = _text(d if isinstance(d, str) else "")
        key = r"per share in cash|merger consideration|completed|consummat|terminat|effective time"
        snips[f"{r.form}|{r.adsh}|{r.file}"] = {"status": st, "s": _snips(txt, key, width=220, cap=30)}
    (OUT / "nf58_gpmerge_snips.json.gz").write_bytes(gzip.compress(json.dumps(snips).encode()))
    print(f"  wrote nf58_gpmerge_snips.json.gz: {len(snips)} docs", flush=True)
    px = []
    first = df[df["form"] == "SC 13E3"].sort_values("file_date").groupby("cik").first().reset_index()
    for r in first[first["ticker"].notna()].itertuples():
        p1 = int(pd.Timestamp(r.file_date).timestamp()) - 10 * 86400
        st, d = req(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(r.ticker)}?period1={p1}&period2={p1 + 420 * 86400}"
                    "&interval=1d", None, 30, {"User-Agent": "Mozilla/5.0"})
        time.sleep(0.3)
        try:
            res = d["chart"]["result"][0]
            q0 = res["indicators"]["quote"][0]
            for ts, c, v in zip(res["timestamp"], q0["close"], q0["volume"]):
                if c is not None:
                    px.append({"ticker": r.ticker, "cik": r.cik, "t": int(ts), "c": float(c), "v": float(v or 0)})
        except Exception:  # noqa: BLE001
            diag.setdefault("px_fail", []).append([r.ticker, r.file_date, st])
    save("nf58_gpmerge_px.parquet", pd.DataFrame(px))
    save("nf58_gpmerge_diag.json", diag)


def job_unf58fix():
    """NF58 mechanical data fixes: (a) #805 all split events from each filing to today (Yahoo adjusts history for every later
    split); (b) #810 13E-3 filings found with a simpler query ("reverse stock split" only), with snippets and prices."""
    import gzip
    f = pd.read_parquet(OUT / "nf58_rsplit_filings.parquet")
    sp = []
    for t in sorted(f["ticker"].dropna().unique()):
        st, d = req(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(t)}?period1=1546300800&period2={int(time.time())}"
                    "&interval=1mo&events=splits", None, 30, {"User-Agent": "Mozilla/5.0"})
        time.sleep(0.25)
        try:
            for e in (d["chart"]["result"][0].get("events", {}).get("splits", {}) or {}).values():
                sp.append({"ticker": t, "t": int(e["date"]), "num": float(e["numerator"]), "den": float(e["denominator"])})
        except Exception:  # noqa: BLE001
            pass
    save("nf58_rsplit_splits_all.parquet", pd.DataFrame(sp))
    rows, diag = [], {}
    st, tick = _sec("https://www.sec.gov/files/company_tickers.json")
    cik2t = {int(v["cik_str"]): v["ticker"] for v in tick.values()} if isinstance(tick, dict) else {}
    for form in ("SC 13E3", "SC 13E3/A"):
        for y in range(2015, 2027):
            hits = _efts('"reverse stock split"', form, f"{y}-01-01", f"{y}-12-31")
            diag[f"{form} {y}"] = len(hits)
            for h in hits:
                s = h.get("_source", {})
                for cik in s.get("ciks", [])[:1]:
                    rows.append({"form": form, "cik": int(cik), "name": (s.get("display_names") or [""])[0],
                                 "file_date": s.get("file_date"), "adsh": s.get("adsh") or h.get("_id", "").split(":")[0],
                                 "file": h.get("_id", "").split(":")[-1], "ticker": cik2t.get(int(cik))})
    df = pd.DataFrame(rows).drop_duplicates(["adsh", "file"])
    save("nf58_cashout2_filings.parquet", df)
    snips = {}
    for r in df.itertuples():
        st, d = _sec(f"https://www.sec.gov/Archives/edgar/data/{r.cik}/{r.adsh.replace('-', '')}/{r.file}")
        txt = _text(d if isinstance(d, str) else "")
        key = r"per (pre-split |pre-reverse split )?share|in cash|fewer than|reverse stock split|forward stock split|abandon|effective"
        snips[f"{r.form}|{r.adsh}|{r.file}"] = {"status": st, "s": _snips(txt, key, width=240, cap=40)}
    (OUT / "nf58_cashout2_snips.json.gz").write_bytes(gzip.compress(json.dumps(snips).encode()))
    px = []
    first = df.sort_values("file_date").groupby("cik").first().reset_index()
    for r in first[first["ticker"].notna()].itertuples():
        p1 = int(pd.Timestamp(r.file_date).timestamp()) - 10 * 86400
        st, d = req(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(r.ticker)}?period1={p1}&period2={p1 + 400 * 86400}"
                    "&interval=1d", None, 30, {"User-Agent": "Mozilla/5.0"})
        time.sleep(0.3)
        try:
            res = d["chart"]["result"][0]
            for ts, c in zip(res["timestamp"], res["indicators"]["quote"][0]["close"]):
                if c is not None:
                    px.append({"ticker": r.ticker, "cik": r.cik, "t": int(ts), "c": float(c)})
        except Exception:  # noqa: BLE001
            diag.setdefault("px_fail", []).append([r.ticker, r.file_date, st])
    save("nf58_cashout2_px.parquet", pd.DataFrame(px, columns=["ticker", "cik", "t", "c"]))
    save("nf58_cashout2_diag.json", diag)


def job_unf57probe():
    """NF57 #803 data probe: do CryptoRank launchpad pages embed past sales (price, dates, token) as JSON? Does GeckoTerminal
    give hourly OHLC for a token's main pool? Saves structure samples only."""
    out = {}
    pages = {"chaingpt": "https://cryptorank.io/fundraising-platforms/chain-gpt-pad",
             "kommunitas": "https://cryptorank.io/fundraising-platforms/kommunitas",
             "seedify": "https://cryptorank.io/fundraising-platforms/seedify",
             "past_ico": "https://cryptorank.io/past-ico",
             "api_v0": "https://api.cryptorank.io/v0/ico?limit=5"}
    for k, u in pages.items():
        st, d = req(u, None, 40, {"Accept": "text/html,application/json", "User-Agent": "Mozilla/5.0"})
        txt = d if isinstance(d, str) else json.dumps(d)[:200000] if d is not None else ""
        m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', txt or "", flags=re.S)
        info = {"status": st, "len": len(txt or ""), "next_data": bool(m)}
        if m:
            try:
                nd = json.loads(m.group(1))
                pp = nd.get("props", {}).get("pageProps", {})
                info["pageProps_keys"] = list(pp.keys())[:40]
                info["sample"] = json.dumps(pp)[:6000]
            except Exception as e:  # noqa: BLE001
                info["err"] = str(e)
        else:
            info["head"] = (txt or "")[:1500]
        out[k] = info
    st, d = req("https://api.geckoterminal.com/api/v2/networks/bsc/tokens/0x9840652DC04fb9db2C43853633f0F62BE6f00f98/pools?page=1",
                None, 30, {"Accept": "application/json"})
    out["geckoterminal_pools_status"] = st
    out["geckoterminal_sample"] = json.dumps(d)[:2000] if d else None
    save("nf57_probe.json", out)


def job_ugate814probe():
    """Search gate G6 probe for #814/#810/#811: does Stooq keep daily history for delisted US stocks? (known delisted tickers)"""
    tests = {"TWTR": "Twitter, taken private 2022-10", "ATVI": "Activision, acquired 2023-10", "SPLK": "Splunk, acquired 2024-03",
             "PULS": "Pulse Electronics, 13E-3 2015", "DVLY": "Deer Valley, 13E-3 2016", "AAPL": "control (listed)"}
    out = {}
    for t, note in tests.items():
        for host in ("https://stooq.com", "https://stooq.pl"):
            st, d = req(f"{host}/q/d/l/?s={t.lower()}.us&i=d", None, 30, {"User-Agent": "Mozilla/5.0", "Accept": "text/csv"})
            txt = d if isinstance(d, str) else ""
            lines = [x for x in txt.splitlines() if x.strip()]
            out[f"{t} {host}"] = {"note": note, "status": st, "rows": max(len(lines) - 1, 0), "first": lines[1][:60] if len(lines) > 1 else None,
                                 "last": lines[-1][:60] if len(lines) > 1 else None, "head": txt[:120]}
    save("gate814_probe.json", out)


def job_ugate814b():
    """Gate G6 probe for #814 from filings only: for 25 going-private companies (13E-3), list all filings via the submissions
    API and keep price-disclosure snippets (latest practicable date close, unaffected price, cash price, completion/termination)."""
    import gzip
    f = pd.read_parquet(OUT / "nf58_gpmerge_filings.parquet")
    ciks = sorted(f.loc[f["form"] == "SC 13E3", "cik"].unique())
    rng = np.random.default_rng(1)
    pick = [int(c) for c in rng.choice(ciks, size=min(25, len(ciks)), replace=False)]
    out = {}
    key = (r"closing (sale )?price|last reported sale|latest practicable|unaffected|per share in cash|merger consideration|"
           r"completed|consummat|terminat|ceased trading|delist")
    for cik in pick:
        st, sub = _sec(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
        if not isinstance(sub, dict):
            out[cik] = {"status": st}
            continue
        rec = sub.get("filings", {}).get("recent", {})
        rows = list(zip(rec.get("form", []), rec.get("filingDate", []), rec.get("accessionNumber", []), rec.get("primaryDocument", [])))
        want = [r for r in rows if r[0] in ("SC 13E3", "SC 13E3/A", "PREM14A", "DEFM14A", "PREM14C", "DEFM14C", "8-K", "15-12G",
                                            "25-NSE", "S-8 POS")]
        f13 = [r for r in rows if r[0] == "SC 13E3"]
        if f13:
            d0 = pd.Timestamp(min(r[1] for r in f13))
            want = [r for r in want if d0 - pd.Timedelta(days=60) <= pd.Timestamp(r[1]) <= d0 + pd.Timedelta(days=420)]
        docs = []
        for form, fd, acc, doc in want[:30]:
            if form in ("8-K",) and len(docs) > 20:
                continue
            st2, d = _sec(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{doc}")
            txt = _text(d if isinstance(d, str) else "")
            docs.append({"form": form, "date": fd, "s": _snips(txt, key, width=220, cap=25)})
        out[cik] = {"name": sub.get("name"), "tickers": sub.get("tickers"), "exchanges": sub.get("exchanges"), "docs": docs}
    (OUT / "gate814b_probe.json.gz").write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"  wrote gate814b_probe.json.gz: {len(out)} companies", flush=True)


def job_ugate815():
    """Gate probe #815: every HIP-3 dex market (incl. delisted) whose name looks like a pre-IPO company; daily candles 2025-01..now."""
    HL = "https://api.hyperliquid.xyz/info"
    st, dexs = req(HL, {"type": "perpDexs"}, 30)
    names = [d["name"] for d in (dexs or []) if isinstance(d, dict) and d.get("name")]
    pat = re.compile(r"SPACE|SPCX|CEREB|CBRS|OPENAI|OAI|ANTHROP|STRIPE|DATAB|KLAR|FIGMA|DISCORD|KRAKEN|CHIME|REVOLUT|XAI|CXMT|"
                     r"PERPLEX|SHEIN|CANVA|RIPPLE|PLAID|RAMP|SCALE|ANDURIL|NEURALINK|MISTRAL|MINIMAX|UNITREE|ZHIPU|BYTEDANCE|IPO|PRE",
                     re.I)
    found, candles = [], []
    for dx in names:
        st, meta = req(HL, {"type": "meta", "dex": dx}, 30)
        for u in (meta or {}).get("universe", []):
            nm = u.get("name", "")
            if pat.search(nm):
                found.append({"dex": dx, "name": nm, "delisted": bool(u.get("isDelisted"))})
        time.sleep(0.2)
    for r in found:
        st, k = req(HL, {"type": "candleSnapshot", "req": {"coin": r["name"], "interval": "1d", "startTime": 1735689600000,
                                                          "endTime": int(time.time() * 1000)}}, 30)
        for b in (k or []):
            candles.append({"dex": r["dex"], "name": r["name"], "t": int(b["t"]), "o": float(b["o"]), "h": float(b["h"]),
                            "l": float(b["l"]), "c": float(b["c"]), "v": float(b["v"])})
        time.sleep(0.2)
    save("gate815_markets.json", {"dexs": names, "found": found})
    save("gate815_candles.parquet", pd.DataFrame(candles, columns=["dex", "name", "t", "o", "h", "l", "c", "v"]))


def job_unf58tickers():
    """Historical tickers for #810/#814 companies from their own filings ('under the symbol XXXX'), for Tiingo lookups."""
    import gzip
    ciks = set(pd.read_parquet(OUT / "nf58_gpmerge_filings.parquet").query("form == 'SC 13E3'")["cik"])
    ciks |= set(pd.read_parquet(OUT / "nf58_cashout2_filings.parquet").query("form == 'SC 13E3'")["cik"])
    pat = re.compile(r"under the (?:trading |ticker )?symbols?\s*[\"“'‘]?([A-Z]{1,5}(?:\.[A-Z])?)[\"”'’]?"
                     r"|\((?:NASDAQ|Nasdaq|NYSE(?: American| MKT)?|AMEX|OTCQX|OTCQB|OTC(?: Pink| Markets)?|OTCBB|Pink Sheets)\s*[:]\s*([A-Z]{1,5})\)")
    out = {}
    for cik in sorted(int(c) for c in ciks):
        st, sub = _sec(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
        rec = (sub or {}).get("filings", {}).get("recent", {}) if isinstance(sub, dict) else {}
        rows = list(zip(rec.get("form", []), rec.get("filingDate", []), rec.get("accessionNumber", []), rec.get("primaryDocument", [])))
        docs = [r for r in rows if r[0] in ("SC 13E3", "PREM14A", "DEFM14A", "PREM14C", "DEFM14C", "DEF 14A", "DEF 14C", "10-K", "8-K")][:10]
        syms = {}
        for form, fd, acc, doc in docs:
            st2, d = _sec(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{doc}")
            for m in pat.finditer(_text(d if isinstance(d, str) else "")):
                s = (m.group(1) or m.group(2) or "").upper()
                if s not in ("THE", "OUR", "A", "AN", "OF"):
                    syms[s] = syms.get(s, 0) + 1
        out[cik] = {"name": (sub or {}).get("name") if isinstance(sub, dict) else None,
                    "current": (sub or {}).get("tickers") if isinstance(sub, dict) else None, "from_filings": syms}
    (OUT / "nf58_tickers.json.gz").write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"  wrote nf58_tickers.json.gz: {len(out)} companies, {sum(1 for v in out.values() if v['from_filings'])} with a symbol", flush=True)


def job_uprop4pages():
    """Prop search 4 + shared-strategy compliance: full text of official rule pages already found by the radar crawl."""
    import gzip
    p = pd.read_parquet(Path(__file__).resolve().parent.parent / "data" / "radar" / "pages.parquet")
    firms = ("topstep", "lucidtrading", "daytraders", "bulenox", "goatfundedfutures", "bluskytrading", "traderslaunch",
             "iqcapital", "thetradingpit")
    kw = re.compile(r"prohibit|rule|faq|automat|bot|copy|copier|terms|agreement|third|signal|account-shar|consist|payout|pricing|"
                    r"drawdown|loss|restricted|countr|plan|evaluation|funded", re.I)
    urls = []
    for u in p["url"].astype(str):
        if any(f in u.lower() for f in firms) and kw.search(u) and "'" not in u and "${" not in u:
            urls.append(u)
    urls = sorted(set(urls))[:400]
    out = {}
    for u in urls:
        st, d = req(u, None, 30, {"Accept": "text/html", "User-Agent": "Mozilla/5.0"})
        txt = _text(d if isinstance(d, str) else "")
        out[u] = {"status": st, "text": txt[:60000]}
        time.sleep(0.4)
    (OUT / "prop4_pages.json.gz").write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"  wrote prop4_pages.json.gz: {len(out)} pages, {sum(1 for v in out.values() if v['status'] == 200)} ok", flush=True)


def job_uprop6pages():
    """#860: official pages of Finotive Futures and IQ Capital Futures (Malaysia, bots, platforms, rules), 2-level crawl."""
    import gzip
    seeds = ["https://finotivefutures.com/", "https://www.finotivefutures.com/", "https://finotivefutures.com/faq",
             "https://finotivefutures.com/terms-and-conditions", "https://help.finotivefutures.com/",
             "https://iqcapital.io/", "https://www.iqcapital.io/", "https://iqcapital.io/futures", "https://iqcapital.io/faq",
             "https://iqcapital.io/terms-and-conditions", "https://help.iqcapital.io/", "https://iqcapitalfutures.com/",
             "https://www.iqcapitalfutures.com/", "https://help.iqcapitalfutures.com/"]
    dom = re.compile(r'href="((?:https?://(?:www\.|help\.|support\.|app\.)?(?:finotivefutures\.com|iqcapital\.io|iqcapitalfutures\.com))?/[^"#?]*)"')
    kw = re.compile(r"faq|rule|term|polic|prohib|automat|bot|algo|copy|countr|restrict|plan|pricing|challenge|evaluat|funded|"
                    r"payout|drawdown|news|consisten|platform|ninja|rithmic|tradovate|ip|vps|account|article|collection|help", re.I)
    out, queue, seen = {}, list(seeds), set()
    for depth in range(3):
        nxt = []
        for u in queue:
            if u in seen or len(out) >= 260:
                continue
            seen.add(u)
            st, d = req(u, None, 30, {"Accept": "text/html", "User-Agent": "Mozilla/5.0"})
            html = d if isinstance(d, str) else ""
            out[u] = {"status": st, "text": _text(html)[:60000]}
            base = re.match(r"https?://[^/]+", u).group(0)
            for m in dom.finditer(html):
                link = m.group(1)
                link = base + link if link.startswith("/") else link
                if kw.search(link) and link not in seen:
                    nxt.append(link)
            time.sleep(0.4)
        queue = sorted(set(nxt))[:150]
    (OUT / "prop6_pages.json.gz").write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"  wrote prop6_pages.json.gz: {len(out)} pages, {sum(1 for v in out.values() if v['status'] == 200)} ok", flush=True)


def job_ulucidterms():
    """Lucid Trading full terms / prohibited-conduct text (shared-strategy check, PREREG_PROPSEARCH4 addendum)."""
    import gzip
    urls = ["https://lucidtrading.com/terms", "https://lucidtrading.com/terms-of-service", "https://lucidtrading.com/terms-and-conditions",
            "https://www.lucidtrading.com/terms", "https://www.lucidtrading.com/terms-of-service",
            "https://www.lucidtrading.com/terms-and-conditions", "https://lucidtrading.com/legal",
            "https://support.lucidtrading.com/en/", "https://support.lucidtrading.com/en/collections",
            "https://lucidtrading.com/", "https://lucidtrading.com/faq", "https://www.lucidtrading.com/faq"]
    out = {}
    links = set()
    for u in urls:
        st, d = req(u, None, 30, {"Accept": "text/html", "User-Agent": "Mozilla/5.0"})
        s = d if isinstance(d, str) else ""
        out[u] = {"status": st, "text": _text(s)[:80000]}
        for m in re.finditer(r'href="(https://(?:www\.|support\.)?lucidtrading\.com/[^"#]+)"', s):
            links.add(m.group(1))
        time.sleep(0.4)
    pick = [x for x in sorted(links) if re.search(r"term|polic|prohib|rule|automat|copy|conduct|agreement|legal|collections", x, re.I)][:120]
    for u in pick:
        if u in out:
            continue
        st, d = req(u, None, 30, {"Accept": "text/html", "User-Agent": "Mozilla/5.0"})
        out[u] = {"status": st, "text": _text(d if isinstance(d, str) else "")[:80000]}
        time.sleep(0.4)
    (OUT / "lucid_terms.json.gz").write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"  wrote lucid_terms.json.gz: {len(out)} pages", flush=True)


def job_uapexrules():
    """Apex Trader Funding + Take Profit Trader official rule pages: automation/bots, copy trading, restricted countries,
    drawdown and payout rules (prop search 4 addendum: Apex allows up to 20 accounts)."""
    import gzip
    starts = ["https://apextraderfunding.com/", "https://support.apextraderfunding.com/", "https://support.apextraderfunding.com/hc/en-us",
              "https://apextraderfunding.com/faq", "https://apextraderfunding.com/rules", "https://apextraderfunding.com/terms-and-conditions",
              "https://takeprofittrader.com/", "https://takeprofittrader.com/faq", "https://takeprofittrader.com/rules",
              "https://takeprofittrader.com/terms-and-conditions", "https://help.takeprofittrader.com/"]
    kw = re.compile(r"automat|algo|bot|copier|copy|prohibit|rule|countr|restrict|drawdown|payout|consisten|account|faq|terms|eod|evaluation|pa-|performance", re.I)
    out, queue, seen = {}, list(starts), set()
    while queue and len(out) < 160:
        u = queue.pop(0)
        if u in seen:
            continue
        seen.add(u)
        st, d = req(u, None, 30, {"Accept": "text/html", "User-Agent": "Mozilla/5.0"})
        s = d if isinstance(d, str) else ""
        out[u] = {"status": st, "text": _text(s)[:60000]}
        dom = re.match(r"https?://[^/]+", u).group(0)
        for h in re.findall(r'href="([^"#]+)"', s):
            v = h if h.startswith("http") else (dom + h if h.startswith("/") else None)
            if v and ("apextraderfunding.com" in v or "takeprofittrader.com" in v) and kw.search(v) and v not in seen:
                queue.append(v.split("?")[0])
        time.sleep(0.4)
    (OUT / "apex_tpt_pages.json.gz").write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"  wrote apex_tpt_pages.json.gz: {len(out)} pages, {sum(1 for v in out.values() if v['status'] == 200)} ok", flush=True)


def job_uhelpsitemaps():
    """Every help-centre article of Lucid, DayTraders, Topstep and TTP via their sitemaps (support questions 1-11 from
    official pages where possible)."""
    import gzip
    sites = ["https://support.lucidtrading.com/sitemap.xml", "https://daytraders.com/help/sitemap.xml",
             "https://help.topstep.com/sitemap.xml", "https://support.thetradingpit.com/sitemap.xml"]
    urls = []
    for sm in sites:
        st, d = req(sm, None, 30, {"Accept": "application/xml,text/xml", "User-Agent": "Mozilla/5.0"})
        found = re.findall(r"<loc>([^<]+)</loc>", d if isinstance(d, str) else "")
        # DayTraders' articles have no "/en" in their path (daytraders.com/help/articles/...): keep them (fixed 2026-12-01).
        found = [u for u in found if "/en" in u or "lucidtrading" in u or "daytraders.com/help/" in u]
        print(f"  {sm}: status {st}, {len(found)} urls", flush=True)
        urls += found[:400]
    out = {}
    for u in urls:
        st, d = req(u, None, 30, {"Accept": "text/html", "User-Agent": "Mozilla/5.0"})
        out[u] = {"status": st, "text": _text(d if isinstance(d, str) else "")[:40000]}
        time.sleep(0.25)
    (OUT / "help_sitemaps.json.gz").write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"  wrote help_sitemaps.json.gz: {len(out)} pages, {sum(1 for v in out.values() if v['status'] == 200)} ok", flush=True)


def job_uhelpcrawl():
    """DayTraders and TTP help centres have no sitemap (404): crawl from each home page, following only article and
    collection links on the same site (public pages, plain GETs, 0.3 s apart, at most 250 pages per site)."""
    import gzip
    from urllib.parse import urljoin
    sites = {"daytraders": ("https://daytraders.com/help/", re.compile(r"^https://daytraders\.com/help/(articles|collections)/")),
             "tradingpit": ("https://support.thetradingpit.com/en/",
                            re.compile(r"^https://support\.thetradingpit\.com/en/(articles|collections)/"))}
    out = {}
    for name, (home, keep) in sites.items():
        queue, seen, n = [home], {home}, 0
        while queue and n < 250:
            u = queue.pop(0)
            st, d = req(u, None, 30, {"Accept": "text/html", "User-Agent": "Mozilla/5.0"})
            html = d if isinstance(d, str) else ""
            n += 1
            if "/articles/" in u:
                out[u] = {"status": st, "text": _text(html)[:40000]}
            for h in re.findall(r'href="([^"#?]+)', html):
                v = urljoin(u, h)
                if keep.match(v) and v not in seen:
                    seen.add(v)
                    queue.append(v)
            time.sleep(0.3)
        print(f"  {name}: fetched {n} pages, {sum(1 for k in out if name in k.replace('thetradingpit', 'tradingpit'))} articles",
              flush=True)
    (OUT / "help_crawl.json.gz").write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"  wrote help_crawl.json.gz: {len(out)} articles", flush=True)


def job_ulaunchpadprobe():
    """#803 Stage 1 data probe (search gate G6): can sale prices, sale dates and refund windows be read from the
    launchpads' own public pages (CryptoRank blocks GitHub's servers)? Plain GETs only; records status, text length,
    project-like links and a text sample per page. No login, no bot-check bypass."""
    import gzip
    from urllib.parse import urljoin
    pages = [
        "https://ordify.world/", "https://ordify.world/projects", "https://ordify.world/refund-policy",
        "https://chaingpt.org/pad", "https://pad.chaingpt.org/", "https://pad.chaingpt.org/projects",
        "https://kommunitas.net/", "https://launchpad.kommunitas.net/", "https://kommunitas.net/refund-policy",
        "https://satopad.io/", "https://razrfi.com/", "https://seedify.fund/", "https://launchpad.seedify.fund/",
        "https://www.polkastarter.com/projects", "https://daomaker.com/", "https://gamestarter.com/",
        "https://legion.cc/", "https://www.echo.xyz/", "https://buidlpad.com/",
    ]
    out = {}
    for u in pages:
        st, d = req(u, None, 30, {"Accept": "text/html", "User-Agent": "Mozilla/5.0"})
        html = d if isinstance(d, str) else ""
        links = sorted({urljoin(u, h) for h in re.findall(r'href="([^"#]+)', html)
                        if re.search(r"(project|ido|sale|pool|launch|refund)", h, re.I)})[:80]
        txt = _text(html)
        out[u] = {"status": st, "len": len(txt), "links": links, "text": txt[:20000],
                  "refund_words": len(re.findall(r"refund", txt, re.I)),
                  "malaysia": bool(re.search(r"malaysia", txt, re.I))}
        print(f"  {u}: {st}, text {len(txt)}, links {len(links)}, refund x{out[u]['refund_words']}", flush=True)
        time.sleep(0.5)
    (OUT / "launchpad_probe.json.gz").write_bytes(gzip.compress(json.dumps(out).encode()))
    print(f"  wrote launchpad_probe.json.gz: {len(out)} pages", flush=True)


def job_ufomc():
    """FOMC meeting calendar from the Federal Reserve's own page, for the bot's news blackout (Topstep: no full-size entry
    directly into a scheduled major news event). Writes data/public/fomc_calendar.json: the raw page text and parsed
    meetings (year, month, day range); the decision statement is at 14:00 ET on the meeting's last day."""
    url = "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"
    st, d = req(url, None, 60, {"Accept": "text/html", "User-Agent": "Mozilla/5.0"})
    txt = _text(d if isinstance(d, str) else "")
    months = "January|February|March|April|May|June|July|August|September|October|November|December"
    meetings = []
    for block in re.split(r"(\d{4}) FOMC Meetings", txt)[1:]:
        pass
    parts = re.split(r"(20\d\d) FOMC Meetings", txt)
    for i in range(1, len(parts) - 1, 2):
        year, body = int(parts[i]), parts[i + 1]
        for m in re.finditer(rf"({months})(?:/({months}))?\s+(\d{{1,2}})(?:-(\d{{1,2}}))?(\*?)", body):
            mon2 = m.group(2) or m.group(1)
            meetings.append({"year": year, "month_start": m.group(1), "month_end": mon2,
                             "day_start": int(m.group(3)), "day_end": int(m.group(4) or m.group(3)), "sep": m.group(5) == "*"})
    (OUT / "fomc_calendar.json").write_text(json.dumps({"url": url, "status": st, "meetings": meetings, "text": txt[:60000]}))
    print(f"  fomc: status {st}, {len(meetings)} meetings parsed", flush=True)


def job_ufomchist():
    """FOMC meetings 2016-2020 from the Federal Reserve's historical pages (ZIDEAS news filter; fomccalendars.htm only
    covers the last five years). Writes data/public/fomc_hist.json: [{year, month_end, day_end, unscheduled}]; the
    decision is on the meeting's last day."""
    months = "January|February|March|April|May|June|July|August|September|October|November|December"
    out = []
    for y in range(2016, 2021):
        url = f"https://www.federalreserve.gov/monetarypolicy/fomchistorical{y}.htm"
        st, d = req(url, None, 60, {"Accept": "text/html", "User-Agent": "Mozilla/5.0"})
        txt = _text(d if isinstance(d, str) else "")
        n0 = len(out)
        for m in re.finditer(rf"({months})(?:/({months}))?\s+(\d{{1,2}})(?:-(\d{{1,2}}))?\s*(\(unscheduled\))?\s*(?:Meeting|Conference Call)\s*-\s*(\d{{4}})", txt):
            if int(m.group(6)) != y:
                continue
            out.append({"year": y, "month_end": m.group(2) or m.group(1), "day_end": int(m.group(4) or m.group(3)),
                        "unscheduled": bool(m.group(5)) or "Conference Call" in m.group(0)})
        print(f"  {url}: status {st}, {len(out) - n0} meetings", flush=True)
        time.sleep(0.5)
    (OUT / "fomc_hist.json").write_text(json.dumps(out))
    print(f"  wrote fomc_hist.json: {len(out)} meetings", flush=True)


def job_unewscal():
    """High-impact USD economic releases for the bot's news blackout (Finotive funded: no orders 2 min either side of
    high-impact news; Topstep: no full-size entry into major news). Source: the public ForexFactory weekly calendar
    feed (the de-facto 'high impact' list prop firms refer to; third-party). Merges into data/public/news_calendar.json
    so past and future weeks accumulate: {"events": [{"time_utc", "title", "country", "impact"}]}."""
    path = OUT / "news_calendar.json"
    old = json.loads(path.read_text()) if path.exists() else {"events": []}
    seen = {(e["time_utc"], e["title"]) for e in old["events"]}
    added = 0
    for url in ("https://nfs.faireconomy.media/ff_calendar_thisweek.json",
                "https://nfs.faireconomy.media/ff_calendar_nextweek.json"):
        st, d = req(url, None, 60, {"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
        rows = d if isinstance(d, list) else []
        print(f"  {url}: status {st}, {len(rows)} rows", flush=True)
        for r in rows:
            try:
                t = pd.Timestamp(r["date"]).tz_convert("UTC")
            except Exception:  # noqa: BLE001  (all-day / tentative items have no clock time)
                continue
            e = {"time_utc": t.isoformat(), "title": r.get("title", ""), "country": r.get("country", ""),
                 "impact": r.get("impact", "")}
            if (e["time_utc"], e["title"]) not in seen:
                seen.add((e["time_utc"], e["title"]))
                old["events"].append(e)
                added += 1
        time.sleep(2)
    old["events"].sort(key=lambda e: e["time_utc"])
    old["source"] = "nfs.faireconomy.media (ForexFactory weekly feed, third-party)"
    path.write_text(json.dumps(old, indent=0))
    high = sum(1 for e in old["events"] if e["impact"] == "High" and e["country"] == "USD")
    print(f"  news_calendar.json: +{added} events, {len(old['events'])} total, {high} high-impact USD", flush=True)


def job_upumpprobe():
    """Pump.fun data probe (search gate G6 for the memecoin early-buyer measurement, Jx 2026-12-02): does the public
    frontend API serve (a) a deep enough list of new coins, both graduated and not, and (b) each coin's full trade list
    (wallet, time, SOL size, buy/sell)? Plain GETs, public endpoints, no key, no bot-check bypass."""
    import gzip
    out = {"coins": {}, "trades": {}}
    bases = ["https://frontend-api-v3.pump.fun", "https://frontend-api.pump.fun"]
    sample = []
    for base in bases:
        for complete in ("false", "true"):
            got, last = 0, None
            for off in (0, 50, 500, 1000, 2000, 5000):
                st, d = req(f"{base}/coins?offset={off}&limit=50&sort=created_timestamp&order=DESC&includeNsfw=false"
                            f"&complete={complete}", None, 30, {"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
                ok = isinstance(d, list) and len(d) > 0
                if ok:
                    got += len(d)
                    last = d[-1].get("created_timestamp")
                    if off == 0:
                        sample += [c.get("mint") for c in d[:10]]
                out["coins"][f"{base} complete={complete} off={off}"] = {"status": st, "n": len(d) if isinstance(d, list) else 0,
                                                                          "oldest_ts": last,
                                                                          "keys": sorted(d[0].keys()) if ok else []}
                time.sleep(0.4)
            print(f"  {base} complete={complete}: rows {got}, oldest created_timestamp {last}", flush=True)
    for mint in [m for m in sample if m][:6]:
        for path in (f"/trades/all/{mint}?limit=200&offset=0&minimumSize=0", f"/trades/{mint}?limit=200&offset=0"):
            for base in bases:
                st, d = req(base + path, None, 30, {"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
                rows = d if isinstance(d, list) else (d.get("trades") if isinstance(d, dict) else None)
                out["trades"][base + path] = {"status": st, "n": len(rows) if isinstance(rows, list) else 0,
                                              "sample": rows[:3] if isinstance(rows, list) else str(d)[:300]}
                print(f"  {base}{path[:40]}...: {st}, rows {len(rows) if isinstance(rows, list) else 0}", flush=True)
                time.sleep(0.4)
    (OUT / "pump_probe.json.gz").write_bytes(gzip.compress(json.dumps(out, default=str).encode()))
    print("  wrote pump_probe.json.gz", flush=True)


def job_upumpgt():
    """#859 probe 2: does GeckoTerminal serve trades for Pump.fun bonding-curve pools (one request per coin)? Takes coins
    about an hour old from Pump.fun's public list and asks GeckoTerminal for their pools and trades."""
    import gzip
    out = {}
    coins = []
    for off in (900, 950, 1000):
        st, d = req(f"https://frontend-api-v3.pump.fun/coins?offset={off}&limit=50&sort=created_timestamp&order=DESC"
                    f"&includeNsfw=true&complete=false", None, 30, {"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
        if isinstance(d, list):
            coins += d
        time.sleep(1.5)
    print(f"  coins ~1 h old: {len(coins)}", flush=True)
    for c in coins[:8]:
        mint, bc = c.get("mint"), c.get("bonding_curve")
        rec = {"created_ms": c.get("created_timestamp"), "bonding_curve": bc}
        for name, url in (("pools", f"https://api.geckoterminal.com/api/v2/networks/solana/tokens/{mint}/pools"),
                          ("trades_bc", f"https://api.geckoterminal.com/api/v2/networks/solana/pools/{bc}/trades")):
            st, d = req(url, None, 30, {"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
            data = d.get("data") if isinstance(d, dict) else None
            rec[name] = {"status": st, "n": len(data) if isinstance(data, list) else 0,
                         "sample": data[:2] if isinstance(data, list) else str(d)[:300]}
            time.sleep(2.2)
        out[mint] = rec
        print(f"  {mint[:10]}: pools {rec['pools']['status']}/{rec['pools']['n']}, trades {rec['trades_bc']['status']}/"
              f"{rec['trades_bc']['n']}", flush=True)
    (OUT / "pump_gt_probe.json.gz").write_bytes(gzip.compress(json.dumps(out, default=str).encode()))
