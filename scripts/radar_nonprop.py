"""Radar non-prop sources N1-N9 (N6 dropped, addendum 1) (docs/PREREG_RADAR_NONPROP_20261124.md). Called from scripts/radar.py.

N4, N8 and N9 page-watch rows live in docs/radar/watchlist.csv (kinds contest, promo_my, regulator_my, bot_docs); this module turns their
page changes into leads. Thresholds are fixed in the pre-registration; do not tune after seeing leads.
"""
from __future__ import annotations

import html
import re
import time
import urllib.parse
from datetime import timedelta
from pathlib import Path

import pandas as pd

N1_MIN_CIRC, N1_LO, N1_HI = 10e6, 0.985, 1.015
N2_MIN_ANN, N2_MIN_OI = 1.00, 2e6
N3_MIN_USD, N3_DAYS = 1000.0, 21
N4_MIN_PRIZE = 50_000
N7_MIN_VOL, N7_MIN_CHG = 20e6, 100.0
N5_DAYS = 14
N5_RE = re.compile(r"incentiv|reward|liquidat|solver|keeper|relayer|filler|market[- ]?mak|liquidity provider program|\bLP program|"
                   r"grant|points|competition|subsid|rebate|bounty|airdrop|retro|prover|operator program|rebalancer|searcher|\bOEV\b",
                   re.I)
FORUMS = {"aave": "https://governance.aave.com/latest.rss", "compound": "https://www.comp.xyz/latest.rss",
          "morpho": "https://forum.morpho.org/latest.rss", "cow": "https://forum.cow.fi/latest.rss",
          "uniswap": "https://gov.uniswap.org/latest.rss", "arbitrum": "https://forum.arbitrum.foundation/latest.rss",
          "optimism": "https://gov.optimism.io/latest.rss", "lido": "https://research.lido.fi/latest.rss",
          "sky": "https://forum.sky.money/latest.rss", "balancer": "https://forum.balancer.fi/latest.rss",
          "gmx": "https://gov.gmx.io/latest.rss", "dydx": "https://dydx.forum/latest.rss",
          # addendum 2: more ecosystems
          "curve": "https://gov.curve.finance/latest.rss", "jupiter": "https://www.jupresear.ch/latest.rss",
          "gnosis": "https://forum.gnosis.io/latest.rss", "frax": "https://gov.frax.finance/latest.rss",
          "across": "https://forum.across.to/latest.rss", "ethena": "https://gov.ethenafoundation.com/latest.rss",
          "polygon": "https://forum.polygon.technology/latest.rss", "zksync": "https://forum.zknation.io/latest.rss",
          "scroll": "https://forum.scroll.io/latest.rss", "mantle": "https://forum.mantle.xyz/latest.rss",
          "celo": "https://forum.celo.org/latest.rss"}
COW_SAFE = "0xA03be496e67Ec29bC62F01a428683D7F9c204930"
COW_TOKEN = "0xDEf1CA1fb7FBcDC777520aa7f396b4E015F497aB"
PRIZE_RE = re.compile(r"(?:\$|USDC\s?|USD\s?)\s?([\d][\d,]{2,}(?:\.\d+)?)\s?([kKmM])?|([\d][\d,]{2,})\s?(?:USDC|USD)\b")
PROMO_RE = re.compile(r"(RM\s?\d|\$\s?\d|USD\s?\d)", re.I)
PROMO_WORD = re.compile(r"bonus|reward|cash|free|promo|campaign|voucher|rebate|giveaway", re.I)


def _lead(rows, today, src, item, venue, what, metric=None, url=""):
    rows.append({"lead_id": f"{src}:{item}", "source": src, "venue": venue, "what": str(what)[:240], "metric": metric, "url": url,
                 "date": today})


def n1_depegs(jget, today, rows, health):
    d = jget("https://stablecoins.llama.fi/stablecoins?includePrices=true") or {}
    assets = d.get("peggedAssets") or []
    health["N1 stablecoins"] = len(assets)
    for a in assets:
        if a.get("pegType") != "peggedUSD":
            continue
        circ = ((a.get("circulating") or {}).get("peggedUSD")) or 0
        px = a.get("price")
        try:
            px = float(px)
        except (TypeError, ValueError):
            continue
        if circ >= N1_MIN_CIRC and (px < N1_LO or px > N1_HI):
            _lead(rows, today, "N1", f"{a.get('symbol')}", a.get("symbol"), f"{a.get('name')} at ${px:.4f}, circulating ${circ:,.0f}",
                  px, f"https://defillama.com/stablecoin/{urllib.parse.quote(str(a.get('name', '')).lower())}")


def n2_funding(fetch, today, rows, health):
    import json
    s, t = fetch("https://api.hyperliquid.xyz/info", post={"type": "metaAndAssetCtxs"}, accept="application/json")
    try:
        meta, ctxs = json.loads(t)
    except Exception:  # noqa: BLE001
        health["N2 Hyperliquid perps"] = "failed"
        return
    uni = meta.get("universe") or []
    health["N2 Hyperliquid perps"] = len(uni)
    for u, c in zip(uni, ctxs):
        try:
            ann = float(c.get("funding")) * 24 * 365
            oi = float(c.get("openInterest")) * float(c.get("markPx"))
        except (TypeError, ValueError):
            continue
        if abs(ann) >= N2_MIN_ANN and oi >= N2_MIN_OI:
            _lead(rows, today, "N2", f"{u.get('name')}", u.get("name"), f"funding {ann:+.0%}/yr, open interest ${oi:,.0f}", ann,
                  f"https://app.hyperliquid.xyz/trade/{u.get('name')}")


def n3_cow(jget, today, rows, health, out: Path, root: Path):
    hist_f = out / "cow_recipients.parquet"
    if hist_f.exists():
        hist = pd.read_parquet(hist_f)
    else:
        seed = root / "data" / "public" / "solverrelay_cow.parquet"
        hist = pd.read_parquet(seed)[["to"]].drop_duplicates().assign(first_seen="2026-11-23") if seed.exists() else \
            pd.DataFrame(columns=["to", "first_seen"])
    px = ((jget("https://coins.llama.fi/prices/current/coingecko:cow-protocol") or {}).get("coins") or {}).get(
        "coingecko:cow-protocol", {}).get("price")
    cut = pd.Timestamp(today, tz="UTC") - timedelta(days=N3_DAYS)
    base = f"https://eth.blockscout.com/api/v2/addresses/{COW_SAFE}/token-transfers?type=ERC-20&filter=from&token={COW_TOKEN}"
    url, got, pages = base, [], 0
    while url and pages < 40:
        d = jget(url) or {}
        pages += 1
        items = d.get("items") or []
        stop = False
        for it in items:
            ts = pd.Timestamp(it.get("timestamp")) if it.get("timestamp") else None
            if ts is not None and ts < cut:
                stop = True
                continue
            tot = it.get("total") or {}
            got.append({"to": str((it.get("to") or {}).get("hash", "")).lower(),
                        "cow": int(tot.get("value") or 0) / 10 ** int(tot.get("decimals") or 18), "ts": ts})
        nxt = d.get("next_page_params")
        if stop or not nxt or not items:
            break
        url = base + "&" + urllib.parse.urlencode(nxt)
        time.sleep(0.25)
    g = pd.DataFrame(got)
    health["N3 CoW payouts (21d)"] = f"{len(g)} transfers, COW price {px}"
    if g.empty:
        return
    g["usd"] = g["cow"] * (px or 0)
    by = g.groupby("to")["usd"].sum().sort_values(ascending=False)
    health["N3 CoW payouts (21d)"] += f", ${by.sum():,.0f} to {len(by)} recipients"
    known = set(hist["to"])
    for addr, usd in by.items():
        if addr not in known and usd >= N3_MIN_USD:
            _lead(rows, today, "N3", addr, "CoW solver payouts", f"new recipient {addr} paid ${usd:,.0f} in the last {N3_DAYS} days", usd,
                  f"https://etherscan.io/address/{addr}")
    new = pd.DataFrame({"to": [a for a in by.index if a not in known], "first_seen": today})
    pd.concat([hist, new], ignore_index=True).drop_duplicates("to").to_parquet(hist_f, index=False)


def n5_forums(fetch, today, rows, health):
    cut = pd.Timestamp(today, tz="UTC") - timedelta(days=N5_DAYS)
    ok = 0
    for name, url in FORUMS.items():
        s, t = fetch(url, tries=2, timeout=30)
        if s != 200 or not t:
            continue
        ok += 1
        for item in re.findall(r"(?s)<item>(.*?)</item>", t):
            title = html.unescape(re.sub(r"<!\[CDATA\[|\]\]>", "", (re.search(r"(?s)<title>(.*?)</title>", item) or [None, ""])[1])).strip()
            link = (re.search(r"(?s)<link>(.*?)</link>", item) or [None, ""])[1].strip()
            pub = (re.search(r"(?s)<pubDate>(.*?)</pubDate>", item) or [None, ""])[1].strip()
            try:
                when = pd.Timestamp(pub).tz_convert("UTC") if pub else None
            except Exception:  # noqa: BLE001
                when = None
            if when is not None and when < cut:
                continue
            if N5_RE.search(title):
                _lead(rows, today, "N5", f"{name}:{link or title[:60]}", name, title, None, link)
    health["N5 forums answering"] = f"{ok}/{len(FORUMS)}"


def _num(v):
    try:
        return float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return None


def _prize(item):
    best = None
    for k, v in item.items():
        vals = v.items() if isinstance(v, dict) else [(k, v)]
        for kk, vv in vals:
            if re.search(r"prize|reward|pool|total", f"{k} {kk}", re.I):
                x = _num(vv)
                if x is not None and (best is None or x > best):
                    best = x
    return best


def n4_contests(jget, today, rows, health, out: Path):
    """Sherlock and Cantina contest APIs (addendum 1): new contest with prize >= $50K."""
    seen_f = out / "contests_seen.parquet"
    seen = set(pd.read_parquet(seen_f)["cid"]) if seen_f.exists() else set()
    items = []
    for page in (1, 2, 3):
        d = jget(f"https://audits.sherlock.xyz/api/contests?page={page}") or {}
        for it in d.get("items") or []:
            items.append(("sherlock", str(it.get("id")), it.get("title"), _num(it.get("prize_pool")) or _prize(it), it.get("status"),
                          f"https://audits.sherlock.xyz/contests/{it.get('id')}"))
        if not d.get("next_page"):
            break
    d = jget("https://cantina.xyz/api/v0/competitions") or []
    lst = d if isinstance(d, list) else (d.get("items") or d.get("data") or [])
    if lst:
        health["N4 Cantina item keys"] = ",".join(sorted(lst[0].keys()))[:200]
    for it in lst:
        items.append(("cantina", str(it.get("id")), it.get("name") or it.get("title"), _prize(it), it.get("status") or it.get("state"),
                      it.get("url") or ""))
    from collections import Counter
    health["N4 statuses"] = dict(Counter(f"{x[0]}:{x[4]}" for x in items).most_common(12))
    health["N4 contests listed"] = f"{sum(1 for x in items if x[0] == 'sherlock')} Sherlock, {sum(1 for x in items if x[0] == 'cantina')} Cantina"
    for src, cid, title, prize, status, url in items:
        key = f"{src}:{cid}"
        if key not in seen and prize is not None and prize >= N4_MIN_PRIZE and \
                not re.search(r"finish|complete|ended|closed|escalat|judg|review|result", str(status), re.I):
            _lead(rows, today, "N4", key, src, f"{title} — prize ${prize:,.0f} ({status})", prize, url)
    pd.DataFrame({"cid": sorted(seen | {f"{x[0]}:{x[1]}" for x in items})}).to_parquet(seen_f, index=False)


def n7_cg(jget, today, rows, health, out: Path):
    """Perp-venue volume surges from CoinGecko derivatives exchanges (addendum 1: DefiLlama overview is now HTTP 402)."""
    d = jget("https://api.coingecko.com/api/v3/derivatives/exchanges?per_page=100") or []
    btc = ((jget("https://coins.llama.fi/prices/current/coingecko:bitcoin") or {}).get("coins") or {}).get("coingecko:bitcoin", {}).get("price")
    health["N7 derivatives venues (CoinGecko)"] = f"{len(d)}; BTC ${btc}"
    if not d or not btc:
        return
    hist_f = out / "derivs_cg.parquet"
    hist = pd.read_parquet(hist_f) if hist_f.exists() else pd.DataFrame(columns=["date", "name", "vol_usd"])
    now = pd.DataFrame([{"date": today, "name": x.get("name"), "vol_usd": (_num(x.get("trade_volume_24h_btc")) or 0) * btc} for x in d])
    known = set(hist["name"])
    wk = (pd.Timestamp(today) - timedelta(days=7)).strftime("%Y-%m-%d")
    past = hist[hist["date"] <= wk].sort_values("date").groupby("name")["vol_usd"].last()
    for r in now.itertuples():
        if r.vol_usd < N7_MIN_VOL:
            continue
        p0 = past.get(r.name)
        if p0 and r.vol_usd >= 2 * p0:
            _lead(rows, today, "N7", r.name, r.name, f"24h volume ${r.vol_usd:,.0f}, {r.vol_usd / p0:.1f}x the level 7+ days ago", r.vol_usd)
        elif known and r.name not in known:
            _lead(rows, today, "N7", r.name, r.name, f"new derivatives venue in CoinGecko's list, 24h volume ${r.vol_usd:,.0f}", r.vol_usd)
    pd.concat([hist[hist["date"] != today], now], ignore_index=True).to_parquet(hist_f, index=False)

def page_leads(changes_today, today, rows):
    """N4 contest prizes, N8 Malaysia promos, N9 access/bot-docs changes, from today's page diffs."""
    if changes_today is None or changes_today.empty:
        return
    for x in changes_today.itertuples():
        add = x.added or ""
        if x.kind == "contest":
            amts = []
            for m in PRIZE_RE.finditer(add):
                num = m.group(1) or m.group(3)
                try:
                    v = float(num.replace(",", "")) * {"": 1, "k": 1e3, "m": 1e6}[(m.group(2) or "").lower()]
                except (ValueError, AttributeError):
                    continue
                amts.append(v)
            if amts and max(amts) >= N4_MIN_PRIZE:
                _lead(rows, today, "N4", f"{x.slug}:{today}", x.name, f"page changed; largest amount in added text ${max(amts):,.0f}",
                      max(amts), x.url)
        elif x.kind == "promo_my":
            hits = [ln for ln in add.splitlines() if PROMO_RE.search(ln) and PROMO_WORD.search(ln)]
            if hits:
                _lead(rows, today, "N8", f"{x.slug}:{today}", x.name, " / ".join(h[:120] for h in hits[:3]), None, x.url)
        elif x.kind in ("regulator_my", "bot_docs", "mm_program"):
            first = [ln for ln in add.splitlines() if len(ln) > 15][:2]
            _lead(rows, today, "N9", f"{x.slug}:{today}", x.name, "changed: " + " / ".join(f[:120] for f in first), None, x.url)


# ------------------------------------------------------------------ N10 / N11 (addendum 4): forward paper logs for #389 S2c and #385
HL_INFO = "https://api.hyperliquid.xyz/info"
WICK_X, WICK_THROUGH, WICK_CAP, WICK_VOL, WICK_START = 0.15, 0.005, 1500.0, 0.01, "2026-12-01"
WICK_MAKER, WICK_TAKER, WICK_POT = 0.00015, 0.00045, 15_000.0


def n10_n11_hyperliquid(fetch, today, rows, health, out: Path):
    """N10: paper fills of the #389 rule on every live Hyperliquid perp (completed UTC days from 2026-12-01).
    N11: perps first listed in the last 3 days (candidates for the #385 pre-launch forward log)."""
    import json as _j
    _, t = fetch(HL_INFO, post={"type": "meta"})
    uni = (_j.loads(t) if t else {}).get("universe", [])
    live = [u["name"] for u in uni if not u.get("isDelisted")]
    day0 = pd.Timestamp(today, tz="UTC").normalize()
    start = day0 - pd.Timedelta(days=45)
    recs, recs520 = [], []
    for c in live:
        _, t = fetch(HL_INFO, post={"type": "candleSnapshot", "req": {"coin": c, "interval": "1d", "startTime": int(start.timestamp() * 1000),
                                                                        "endTime": int(day0.timestamp() * 1000)}}, tries=2)
        k = _j.loads(t) if t else []
        time.sleep(0.25)
        if not k:
            continue
        d = pd.DataFrame(k)
        d["day"] = pd.to_datetime(d["t"], unit="ms", utc=True).dt.normalize()
        for col in ("o", "h", "l", "c", "v"):
            d[col] = d[col].astype(float)
        d = d.drop_duplicates("day").sort_values("day").reset_index(drop=True)
        first = d["day"].iloc[0]
        if first > start + pd.Timedelta(days=1) and first >= day0 - pd.Timedelta(days=3):
            _lead(rows, today, "N11", f"hl_new_{c}", "Hyperliquid", f"new perp {c} listed {first.date()} (check pre-launch: #385 forward log)",
                  None, "https://app.hyperliquid.xyz/trade/" + c)
        listed_long = first <= start + pd.Timedelta(days=1)
        # #520 (docs/PREREG_WICK_FAMILY_20261128.md): distance = 4 x sigma of the previous 30 daily returns, clipped 5%..30%
        sig30 = d["c"].pct_change().rolling(30).std().shift()
        for i in range(1, len(d)):
            r, p = d.iloc[i], d.iloc[i - 1]
            if r["day"] >= day0 or str(r["day"].date()) < WICK_START:
                continue
            if not listed_long and r["day"] < first + pd.Timedelta(days=30):
                continue
            x520 = sig30.iloc[i]
            if pd.notna(x520):
                lv2 = p["c"] * (1 - min(max(4 * x520, 0.05), 0.30))
                if r["l"] <= lv2 * (1 - WICK_THROUGH):
                    px2 = min(lv2, r["o"])
                    nxt = d["c"].iloc[i + 1] if i + 1 < len(d) and d["day"].iloc[i + 1] < day0 else None  # #522: next day's close
                    recs520.append({"coin": c, "day": str(r["day"].date()), "level": lv2, "fill": px2, "close": r["c"],
                                    "ret": r["c"] / px2 - 1 - WICK_MAKER - WICK_TAKER, "size": min(WICK_CAP, WICK_VOL * p["v"] * p["c"]),
                                    "ret522": (nxt / px2 - 1 - WICK_MAKER - WICK_TAKER) if nxt is not None else None})
            lvl = p["c"] * (1 - WICK_X)
            if r["l"] > lvl * (1 - WICK_THROUGH):
                continue
            px = min(lvl, r["o"])
            size = min(WICK_CAP, WICK_VOL * p["v"] * p["c"])
            recs.append({"coin": c, "day": str(r["day"].date()), "level": lvl, "fill": px, "close": r["c"],
                         "ret": r["c"] / px - 1 - WICK_MAKER - WICK_TAKER, "size": size})
    f = out / "wick_paper.parquet"
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame(columns=["coin", "day", "level", "fill", "close", "ret", "size"])
    new = pd.DataFrame(recs, columns=old.columns)
    allr = pd.concat([old, new[~(new["coin"] + new["day"]).isin(old["coin"] + old["day"])]], ignore_index=True)
    allr.to_parquet(f, index=False)
    if len(allr):
        day_sz = allr.groupby("day")["size"].transform("sum")
        pnl = (allr["size"] * (WICK_POT / day_sz).clip(upper=1.0) * allr["ret"]).sum()
        health["N10 wick paper (#389 S2c)"] = (f"{len(allr)} fills since {WICK_START}; mean net {allr['ret'].mean():.2%}; paper P&L ${pnl:,.0f}; "
                                              f"new today {len(allr) - len(old)}")
    else:
        health["N10 wick paper (#389 S2c)"] = f"0 fills since {WICK_START} ({len(live)} live perps checked)"
    f2 = out / "wick520_paper.parquet"
    cols2 = ["coin", "day", "level", "fill", "close", "ret", "size", "ret522"]
    old2 = pd.read_parquet(f2) if f2.exists() else pd.DataFrame(columns=cols2)
    old2 = old2.reindex(columns=cols2)
    new2 = pd.DataFrame(recs520, columns=cols2)
    # a fill's next-day close is known only a day later: refresh ret522 for fills already logged
    if len(old2) and len(new2):
        upd = new2.set_index(old2.columns[0:1].tolist() + ["day"])["ret522"]
        key = old2.set_index(["coin", "day"]).index
        old2["ret522"] = [upd.get(k, v) if pd.isna(v) else v for k, v in zip(key, old2["ret522"])]
    all2 = pd.concat([old2, new2[~(new2["coin"] + new2["day"]).isin(old2["coin"] + old2["day"])]], ignore_index=True)
    all2.to_parquet(f2, index=False)
    health["N10b wick paper (#520 S2c)"] = (f"{len(all2)} fills since {WICK_START}; mean net {all2['ret'].mean():.2%}" if len(all2)
                                           else f"0 fills since {WICK_START}")


# ------------------------------------------------------------------ N14: forward paper log for #569 (docs/PREREG_BATCH_NF9_20261128.md)
def n14_hourly_cascade(fetch, today, rows, health, out: Path):
    """N14: #569 paper trades: a completed HL hour with return <= -5 sigma (168 h) -> buy at its close, sell 4 hours later."""
    import json as _j
    _, t = fetch(HL_INFO, post={"type": "meta"})
    live = [u["name"] for u in (_j.loads(t) if t else {}).get("universe", []) if not u.get("isDelisted")]
    day0 = pd.Timestamp(today, tz="UTC").normalize()
    start = day0 - pd.Timedelta(days=10)
    recs = []
    for c in live:
        _, kt = fetch(HL_INFO, post={"type": "candleSnapshot", "req": {"coin": c, "interval": "1h", "startTime": int(start.timestamp() * 1000),
                                                                         "endTime": int(day0.timestamp() * 1000)}}, tries=2)
        k = _j.loads(kt) if kt else []
        time.sleep(0.2)
        if len(k) < 180:
            continue
        g = pd.DataFrame(k)
        g["ts"] = pd.to_datetime(g["t"], unit="ms", utc=True)
        for col in ("c", "v"):
            g[col] = g[col].astype(float)
        g = g.drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
        r = g["c"].pct_change()
        sig = r.rolling(168, min_periods=120).std().shift()
        busy = -1
        for i in range(170, len(g) - 4):
            if i <= busy or str(g["ts"].iloc[i].date()) < WICK_START or not (r.iloc[i] <= -5 * sig.iloc[i]):
                continue
            recs.append({"coin": c, "ts": g["ts"].iloc[i].isoformat(), "ret": g["c"].iloc[i + 4] / g["c"].iloc[i] - 1 - 0.0009,
                         "size": min(1500.0, 0.01 * g["v"].iloc[i] * g["c"].iloc[i])})
            busy = i + 4
    f = out / "hourly_cascade_paper.parquet"
    cols = ["coin", "ts", "ret", "size"]
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame(columns=cols)
    new = pd.DataFrame(recs, columns=cols)
    key = lambda d: d["coin"].astype(str) + "|" + d["ts"].astype(str)  # noqa: E731
    allr = pd.concat([old, new[~key(new).isin(key(old))]], ignore_index=True)
    allr.to_parquet(f, index=False)
    health["N14 hourly cascade paper (#569 S2c)"] = (f"{len(allr)} trades since {WICK_START}; mean net {allr['ret'].astype(float).mean():.2%}"
                                                      if len(allr) else f"0 trades since {WICK_START}")


# ------------------------------------------------------------------ N15: forward paper log for #636 (docs/PREREG_BATCH_NF23_20261128.md)
PARADEX = "https://api.prod.paradex.trade/v1"


def n15_paradex_wick(fetch, today, rows, health, out: Path):
    """N15: #520 wick-bid paper fills on Paradex perps (daily bars built from hourly klines, volume field = USD), from 2026-12-01.
    Fill size = min($1,500, 1% of the day's USD volume, USD volume of the hour that made the low) -- the NF23 executable cap."""
    import json as _j
    _, t = fetch(f"{PARADEX}/markets")
    syms = [m["symbol"] for m in (_j.loads(t) if t else {}).get("results", []) if str(m.get("asset_kind")) == "PERP"]
    day0 = pd.Timestamp(today, tz="UTC").normalize()
    start = day0 - pd.Timedelta(days=45)
    recs = []
    for s in syms:
        rows_h = []
        for a, b in ((start, start + pd.Timedelta(days=30)), (start + pd.Timedelta(days=30), day0)):
            _, kt = fetch(f"{PARADEX}/markets/klines?symbol={s}&resolution=60&start_at={int(a.timestamp() * 1000)}&end_at={int(b.timestamp() * 1000)}", tries=2)
            rows_h += (_j.loads(kt) if kt else {}).get("results", []) or []
            time.sleep(0.2)
        if len(rows_h) < 50:
            continue
        h = pd.DataFrame([x[:6] for x in rows_h if isinstance(x, list) and len(x) >= 6], columns=["t", "o", "h", "l", "c", "v"]).astype(float)
        h["ts"] = pd.to_datetime(h["t"], unit="ms", utc=True)
        h = h.drop_duplicates("ts").sort_values("ts")
        h["day"] = h["ts"].dt.normalize()
        d = h.groupby("day").agg(o=("o", "first"), hh=("h", "max"), l=("l", "min"), c=("c", "last"), v=("v", "sum")).reset_index()
        low_v = h.loc[h.groupby("day")["l"].idxmin()].set_index("day")["v"]
        sig30 = d["c"].pct_change().rolling(30, min_periods=20).std().shift()
        for i in range(1, len(d)):
            r, p = d.iloc[i], d.iloc[i - 1]
            if r["day"] >= day0 or str(r["day"].date()) < WICK_START or pd.isna(sig30.iloc[i]):
                continue
            lv = p["c"] * (1 - min(max(4 * sig30.iloc[i], 0.05), 0.30))
            if r["l"] <= lv * (1 - WICK_THROUGH):
                px = min(lv, r["o"])
                recs.append({"coin": s, "day": str(r["day"].date()), "fill": px, "close": r["c"], "ret": r["c"] / px - 1,
                             "ret_stress": r["c"] / px - 1 - 0.0007,
                             "size": min(1500.0, 0.01 * r["v"], float(low_v.get(r["day"], 0.0)))})
    f = out / "paradex_wick_paper.parquet"
    cols = ["coin", "day", "fill", "close", "ret", "ret_stress", "size"]
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame(columns=cols)
    new = pd.DataFrame(recs, columns=cols)
    key = lambda x: x["coin"].astype(str) + "|" + x["day"].astype(str)  # noqa: E731
    allr = pd.concat([old, new[~key(new).isin(key(old))]], ignore_index=True)
    allr.to_parquet(f, index=False)
    health["N15 Paradex wick paper (#636)"] = (f"{len(allr)} fills since {WICK_START}; mean net {allr['ret'].astype(float).mean():.2%}; "
                                               f"paper P&L ${(allr['size'].astype(float) * allr['ret'].astype(float)).sum():,.0f}"
                                               if len(allr) else f"0 fills since {WICK_START} ({len(syms)} Paradex perps)")


# ------------------------------------------------------------------ N16: forward log for #627 / #626 (docs/PREREG_BATCH_NF21_20261128.md addendum)
def n16_dtao_snapshot(fetch, today, rows, health, out: Path):
    """N16: daily snapshot of every Bittensor subnet's pool state (same fields as NF20), from 2026-12-01. The #627 momentum and #626
    largest-pool portfolios are rebuilt from these snapshots at review time with the registered NF20/NF21 rules."""
    if today < WICK_START:
        health["N16 dTAO snapshots (#627/#626)"] = f"starts {WICK_START}"
        return
    import subprocess
    import sys as _sys
    f = out / "dtao_snapshots.parquet"
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame()
    if len(old) and (old["day"].astype(str) == today).any():
        health["N16 dTAO snapshots (#627/#626)"] = f"{old['day'].nunique()} days logged (today already done)"
        return
    subprocess.run(["uv", "pip", "install", "--python", _sys.executable, "bittensor>=9,<11"], capture_output=True, text=True, timeout=600)
    import bittensor as bt  # noqa: PLC0415
    st = bt.Subtensor(network="finney")
    blk = st.get_current_block()
    val = lambda x: float(getattr(x, "tao", x)) if x is not None else None  # noqa: E731
    recs = []
    for sn in st.all_subnets() or []:
        g = lambda k, sn=sn: getattr(sn, k, None)  # noqa: E731
        recs.append({"day": today, "block": blk, "netuid": int(g("netuid")), "tao_in": val(g("tao_in")), "alpha_in": val(g("alpha_in")),
                     "alpha_out": val(g("alpha_out")), "alpha_out_emission": val(g("alpha_out_emission")),
                     "tao_in_emission": val(g("tao_in_emission")), "price": val(g("price")), "registered_at": g("network_registered_at"),
                     "name": str(g("subnet_name") or "")})
    allr = pd.concat([old, pd.DataFrame(recs)], ignore_index=True)
    allr.to_parquet(f, index=False)
    health["N16 dTAO snapshots (#627/#626)"] = f"{allr['day'].nunique()} days logged; {len(recs)} subnets today (block {blk})"


# ------------------------------------------------------------------ N17: forward log for #682/#683 (docs/PREREG_BATCH_NF34_20261128.md)
def n17_new_listing_hourly(fetch, today, rows, health, out: Path):
    """N17: new perp listings on Aster and Hyperliquid, first 72 hours, hourly: resting bid at previous hour's close x 0.92, filled if
    the low trades 0.2% through; #682 exit = close 4 hours later, #683 exit = the same hour's close. From 2026-12-01."""
    import json as _j
    now = pd.Timestamp.utcnow().floor("h")
    recs = []

    def scan(venue, coin, k, cost):
        if len(k) < 6:
            return
        first = k[0][0]
        for i in range(1, len(k)):
            ts, o, hgh, low, c, qv = k[i]
            if ts >= first + pd.Timedelta(hours=72) or str(ts.date()) < WICK_START or ts + pd.Timedelta(hours=5) > now:
                continue
            bid = k[i - 1][4] * 0.92
            if not (hgh > low and qv >= 20_000 and low <= bid * (1 - 0.002)):
                continue
            px = min(bid, o)
            x4 = next((k[j][4] for j in range(i + 4, min(i + 9, len(k))) if k[j][5] > 0), None)
            recs.append({"venue": venue, "coin": coin, "ts": ts.isoformat(), "ret683": c / px - 1 - cost,
                         "ret682": (x4 / px - 1 - cost) if x4 else None, "size": min(1500.0, 0.01 * qv)})

    _, t = fetch(f"{ASTER}/exchangeInfo")
    for sd in (_j.loads(t) if t else {}).get("symbols", []):
        if sd.get("contractType") != "PERPETUAL" or not sd.get("onboardDate"):
            continue
        first = pd.Timestamp(int(sd["onboardDate"]), unit="ms", tz="UTC")
        if first < now - pd.Timedelta(days=4) or str(first.date()) < WICK_START:
            continue
        _, kt = fetch(f"{ASTER}/klines?symbol={sd['symbol']}&interval=1h&limit=100", tries=2)
        k = [(pd.Timestamp(int(x[0]), unit="ms", tz="UTC"), float(x[1]), float(x[2]), float(x[3]), float(x[4]), float(x[7]))
             for x in (_j.loads(kt) if kt else [])]
        scan("aster", sd["symbol"], k, 0.0007)
        time.sleep(0.25)
    _, t = fetch(HL_INFO, post={"type": "meta"})
    for u in (_j.loads(t) if t else {}).get("universe", []):
        if u.get("isDelisted"):
            continue
        _, kt = fetch(HL_INFO, post={"type": "candleSnapshot", "req": {"coin": u["name"], "interval": "1h",
                                                                         "startTime": int((now - pd.Timedelta(days=5)).timestamp() * 1000),
                                                                         "endTime": int(now.timestamp() * 1000)}}, tries=2)
        c = _j.loads(kt) if kt else []
        time.sleep(0.2)
        if not c or len(c) >= 110:  # only coins whose history starts inside the last ~4.5 days are new
            continue
        k = [(pd.Timestamp(int(x["t"]), unit="ms", tz="UTC"), float(x["o"]), float(x["h"]), float(x["l"]), float(x["c"]),
              float(x["v"]) * float(x["c"])) for x in c]
        scan("hl", u["name"], k, 0.0006)
    f = out / "new_listing_hourly_paper.parquet"
    cols = ["venue", "coin", "ts", "ret683", "ret682", "size"]
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame(columns=cols)
    new = pd.DataFrame(recs, columns=cols)
    key = lambda x: x["venue"].astype(str) + "|" + x["coin"].astype(str) + "|" + x["ts"].astype(str)  # noqa: E731
    allr = pd.concat([old, new[~key(new).isin(key(old))]], ignore_index=True)
    allr.to_parquet(f, index=False)
    health["N17 new-listing hourly bids (#682/#683)"] = (f"{len(allr)} fills since {WICK_START}; #682 mean {pd.to_numeric(allr['ret682']).mean():.2%}"
                                                         if len(allr) else f"0 fills since {WICK_START}")


# ------------------------------------------------------------------ N18: forward log for NF35 (#529 on Aster/Extended/Backpack/Pacifica)
def _fills_529(bars, day0, maker, taker):
    """bars: list of (day, o, h, l, c, usdvol) sorted. #389 (prev close x 0.85, exit close) + #522 (4 sigma30 clipped 5-30%, exit next
    close); a coin-day where both fill counts as #522. Only completed days from WICK_START; #522 needs the next close."""
    import numpy as _np
    out = []
    if len(bars) < 32:
        return out
    c = _np.array([b[4] for b in bars], float)
    r = _np.diff(c) / c[:-1]
    for i in range(31, len(bars)):
        day, o, h, low, cl, vol = bars[i]
        if day >= day0 or str(day.date()) < WICK_START:
            continue
        prev = bars[i - 1][4]
        sig = _np.std(r[i - 31:i - 1], ddof=1) if i >= 31 else _np.nan
        x = min(max(4 * sig, 0.05), 0.30) if _np.isfinite(sig) else None
        lv522 = prev * (1 - x) if x else None
        size = min(1500.0, 0.01 * vol)
        if lv522 and low <= lv522 * (1 - WICK_THROUGH) and i + 1 < len(bars) and bars[i + 1][0] < day0:
            px = min(lv522, o)
            out.append({"day": str(day.date()), "rule": 522, "fill": px, "ret": bars[i + 1][4] / px - 1 - maker - taker, "size": size, "low": low})
        elif low <= prev * 0.85 * (1 - WICK_THROUGH):
            px = min(prev * 0.85, o)
            out.append({"day": str(day.date()), "rule": 389, "fill": px, "ret": cl / px - 1 - maker - taker, "size": size, "low": low})
    return out


def n18_529_other_venues(fetch, today, rows, health, out: Path):
    """N18: #529 paper fills on Aster, Extended, Backpack and Pacifica (completed UTC days from 2026-12-01), each tagged with HL's low
    for the same coin and day (HL-confirmed vs venue-only), per docs/PREREG_BATCH_NF35_20261128.md."""
    import json as _j
    if today < WICK_START:
        health["N18 #529 other venues (NF35)"] = f"starts {WICK_START}"
        return
    day0 = pd.Timestamp(today, tz="UTC").normalize()
    st_s, st_ms = int((day0 - pd.Timedelta(days=45)).timestamp()), int((day0 - pd.Timedelta(days=45)).timestamp() * 1000)
    recs = []

    def add(venue, coin, bars, maker=0.0002, taker=0.0005):
        bars = sorted({b[0]: b for b in bars}.values())
        for f in _fills_529(bars, day0, maker, taker):
            recs.append({"venue": venue, "coin": coin, **f})

    _, t = fetch(f"{ASTER}/exchangeInfo")
    for sd in (_j.loads(t) if t else {}).get("symbols", []):
        if sd.get("contractType") != "PERPETUAL":
            continue
        _, kt = fetch(f"{ASTER}/klines?symbol={sd['symbol']}&interval=1d&limit=45", tries=2)
        add("aster", sd["symbol"], [(pd.Timestamp(int(x[0]), unit="ms", tz="UTC").normalize(), float(x[1]), float(x[2]), float(x[3]),
                                     float(x[4]), float(x[7])) for x in (_j.loads(kt) if kt else [])])
        time.sleep(0.15)
    _, t = fetch("https://api.backpack.exchange/api/v1/markets")
    for m in (_j.loads(t) if t else []) or []:
        if str(m.get("marketType", "")).upper() != "PERP":
            continue
        _, kt = fetch(f"https://api.backpack.exchange/api/v1/klines?symbol={m['symbol']}&interval=1d&startTime={st_s}", tries=2)
        add("backpack", m["symbol"], [(pd.Timestamp(x["start"], tz="UTC").normalize(), float(x["open"]), float(x["high"]), float(x["low"]),
                                       float(x["close"]), float(x.get("quoteVolume") or 0)) for x in (_j.loads(kt) if kt else []) or []])
        time.sleep(0.15)
    _, t = fetch("https://api.starknet.extended.exchange/api/v1/info/markets")
    for m in ((_j.loads(t) if t else {}) or {}).get("data") or []:
        if not m.get("active", True):
            continue
        _, kt = fetch(f"https://api.starknet.extended.exchange/api/v1/info/candles/{m['name']}/trades?interval=P1D&limit=45", tries=2)
        add("extended", m["name"], [(pd.Timestamp(int(x["T"]), unit="ms", tz="UTC").normalize(), float(x["o"]), float(x["h"]), float(x["l"]),
                                     float(x["c"]), float(x.get("v") or 0) * float(x["c"])) for x in ((_j.loads(kt) if kt else {}) or {}).get("data") or []])
        time.sleep(0.15)
    _, t = fetch("https://api.pacifica.fi/api/v1/info")
    for m in ((_j.loads(t) if t else {}) or {}).get("data") or []:
        _, kt = fetch(f"https://api.pacifica.fi/api/v1/kline?symbol={m['symbol']}&interval=1d&start_time={st_ms}&end_time={int(day0.timestamp() * 1000)}", tries=2)
        add("pacifica", m["symbol"], [(pd.Timestamp(int(x["t"]), unit="ms", tz="UTC").normalize(), float(x["o"]), float(x["h"]), float(x["l"]),
                                       float(x["c"]), float(x.get("v") or 0) * float(x["c"])) for x in ((_j.loads(kt) if kt else {}) or {}).get("data") or []])
        time.sleep(0.15)
    # dYdX (added 2026-11-29: R9 found #529 robust there; NF35 addendum 1)
    _, t = fetch("https://indexer.dydx.trade/v4/perpetualMarkets")
    dyo = []  # R12 (#773): per coin-day order count and priority, so the review can apply dYdX's 100 (or 300) order cap
    for tk in ((((_j.loads(t) if t else {}) or {}).get("markets")) or {}):
        _, kt = fetch(f"https://indexer.dydx.trade/v4/candles/perpetualMarkets/{urllib.parse.quote(tk, safe='-')}?resolution=1DAY&limit=45", tries=2)
        bars = [(pd.Timestamp(x["startedAt"]).tz_convert("UTC").normalize(), float(x["open"]), float(x["high"]), float(x["low"]),
                 float(x["close"]), float(x.get("usdVolume") or 0)) for x in ((_j.loads(kt) if kt else {}) or {}).get("candles") or []]
        add("dydx", tk, bars)
        b = pd.DataFrame(sorted({x[0]: x for x in bars}.values()), columns=["day", "o", "h", "l", "c", "usdvol"])
        if len(b) >= 32:
            sig = (4 * b["c"].pct_change().rolling(30).std().shift()).clip(0.05, 0.30)
            for i in range(31, len(b)):
                d = b["day"].iloc[i]
                if str(d.date()) >= WICK_START and d < day0 and pd.notna(sig.iloc[i]):
                    dyo.append({"coin": tk, "day": str(d.date()), "n": 1 if sig.iloc[i] <= 0.15 else 2, "prio": float(b["usdvol"].iloc[i - 1])})
        time.sleep(0.3)
    fo = out / "dydx_529_orders.parquet"
    oo = pd.read_parquet(fo) if fo.exists() else pd.DataFrame(columns=["coin", "day", "n", "prio"])
    no = pd.DataFrame(dyo, columns=["coin", "day", "n", "prio"])
    ko = lambda x: x["coin"].astype(str) + "|" + x["day"].astype(str)  # noqa: E731
    pd.concat([oo, no[~ko(no).isin(ko(oo))]], ignore_index=True).to_parquet(fo, index=False)
    f = out / "nf35_529_paper.parquet"
    cols = ["venue", "coin", "day", "rule", "fill", "ret", "size", "low"]
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame(columns=cols)
    new = pd.DataFrame(recs, columns=cols)
    key = lambda x: x["venue"].astype(str) + "|" + x["coin"].astype(str) + "|" + x["day"].astype(str)  # noqa: E731
    allr = pd.concat([old, new[~key(new).isin(key(old))]], ignore_index=True)
    allr.to_parquet(f, index=False)
    health["N18 #529 other venues (NF35)"] = (f"{len(allr)} fills since {WICK_START}; mean net {pd.to_numeric(allr['ret']).mean():.2%}; "
                                              f"by venue {allr['venue'].value_counts().to_dict()}" if len(allr) else f"0 fills since {WICK_START}")


# ------------------------------------------------------------------ N19: forward log for D5 (#529 on Luno MY, SC-registered)
def n19_luno_529(fetch, today, rows, health, out: Path):
    """N19: #529 paper fills on Luno MYR pairs (public chart candles), from 2026-12-01. Each fill records the pair's live 24h volume
    and HL's same-day low for the coin, so local-only prints can be told apart from market-wide wicks."""
    import json as _j
    if today < WICK_START:
        health["N19 #529 on Luno MY (D5)"] = f"starts {WICK_START}"
        return
    day0 = pd.Timestamp(today, tz="UTC").normalize()
    _, t = fetch("https://api.luno.com/api/1/tickers")
    tk = {x["pair"]: x for x in ((_j.loads(t) if t else {}) or {}).get("tickers", []) if str(x.get("pair", "")).endswith("MYR")}
    since = int((day0 - pd.Timedelta(days=45)).timestamp())
    recs = []
    for p, x in tk.items():
        _, ct = fetch(f"https://ajax.luno.com/ajax/1/charts_candles?pair={p}&since={since}&duration=86400", tries=2)
        cs = ((_j.loads(ct) if ct else {}) or {}).get("candles") or []
        vol_myr = float(x.get("rolling_24_hour_volume") or 0) * float(x.get("last_trade") or 0)
        bars = [(pd.Timestamp(int(c["timestamp"]), unit="s", tz="UTC").normalize(), float(c["open"]), float(c["high"]), float(c["low"]),
                 float(c["close"]), vol_myr / 4.4) for c in cs]
        for f in _fills_529(sorted(bars), day0, 0.005, 0.005):
            recs.append({"pair": p, **f, "vol24h_usd_at_log": vol_myr / 4.4})
        time.sleep(0.4)
    f = out / "luno_529_paper.parquet"
    cols = ["pair", "day", "rule", "fill", "ret", "size", "low", "vol24h_usd_at_log"]
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame(columns=cols)
    new = pd.DataFrame(recs, columns=cols)
    key = lambda x: x["pair"].astype(str) + "|" + x["day"].astype(str)  # noqa: E731
    allr = pd.concat([old, new[~key(new).isin(key(old))]], ignore_index=True)
    allr.to_parquet(f, index=False)
    health["N19 #529 on Luno MY (D5)"] = (f"{len(allr)} fills since {WICK_START}; mean net {pd.to_numeric(allr['ret']).mean():.2%}"
                                          if len(allr) else f"0 fills since {WICK_START} ({len(tk)} MYR pairs)")


# ------------------------------------------------------------------ N13: forward paper log for #536 (docs/PREREG_BATCH_NF_20261128.md)
ASTER = "https://fapi.asterdex.com/fapi/v1"


def n13_aster_new(fetch, today, rows, health, out: Path):
    """N13: #536 paper fills on Aster perps in their first 30 days (bid at previous close x 0.85, exit at the close), from 2026-12-01."""
    import json as _j
    _, t = fetch(f"{ASTER}/exchangeInfo")
    syms = (_j.loads(t) if t else {}).get("symbols", [])
    day0 = pd.Timestamp(today, tz="UTC").normalize()
    recs = []
    for sd in syms:
        if sd.get("contractType") != "PERPETUAL" or not sd.get("onboardDate"):
            continue
        first = pd.Timestamp(int(sd["onboardDate"]), unit="ms", tz="UTC").normalize()
        if first < day0 - pd.Timedelta(days=31):
            continue
        _, kt = fetch(f"{ASTER}/klines?symbol={sd['symbol']}&interval=1d&limit=40", tries=2)
        k = _j.loads(kt) if kt else []
        time.sleep(0.25)
        for i in range(1, len(k)):
            day = pd.Timestamp(int(k[i][0]), unit="ms", tz="UTC").normalize()
            if day >= day0 or str(day.date()) < WICK_START or day >= first + pd.Timedelta(days=30):
                continue
            prev_c, o, low, c, qv = float(k[i - 1][4]), float(k[i][1]), float(k[i][3]), float(k[i][4]), float(k[i][7])
            lvl = prev_c * 0.85
            if low > lvl * (1 - WICK_THROUGH):
                continue
            px = min(lvl, o)
            recs.append({"coin": sd["symbol"], "day": str(day.date()), "fill": px, "close": c,
                         "ret": c / px - 1 - 0.0002 - 0.0005, "size": min(WICK_CAP, WICK_VOL * qv)})
    # #541/#542 forward-only (docs/PREREG_BATCH_NF2_20261128.md addendum 1): listing fade and dying-listing bleed on Aster listings
    # first traded on or after 2026-12-01; a trade is logged once its exit close is known.
    lrecs = []
    for sd in syms:
        if sd.get("contractType") != "PERPETUAL" or not sd.get("onboardDate"):
            continue
        first = pd.Timestamp(int(sd["onboardDate"]), unit="ms", tz="UTC").normalize()
        if str(first.date()) < WICK_START or first < day0 - pd.Timedelta(days=40):
            continue
        _, kt = fetch(f"{ASTER}/klines?symbol={sd['symbol']}&interval=1d&limit=40", tries=2)
        k = [x for x in (_j.loads(kt) if kt else []) if pd.Timestamp(int(x[0]), unit="ms", tz="UTC") < day0]
        time.sleep(0.25)
        if len(k) > 14:
            lrecs.append({"idea": 541, "coin": sd["symbol"], "entry": str(pd.Timestamp(int(k[0][0]), unit="ms").date()),
                          "ret": -(float(k[14][4]) / float(k[0][4]) - 1) - 0.001})
        if len(k) > 20 and float(k[0][7]) > 0 and float(k[6][7]) < 0.2 * float(k[0][7]):
            lrecs.append({"idea": 542, "coin": sd["symbol"], "entry": str(pd.Timestamp(int(k[6][0]), unit="ms").date()),
                          "ret": -(float(k[20][4]) / float(k[6][4]) - 1) - 0.001})
    fl = out / "aster_listing_paper.parquet"
    oldl = pd.read_parquet(fl) if fl.exists() else pd.DataFrame(columns=["idea", "coin", "entry", "ret"])
    newl = pd.DataFrame(lrecs, columns=["idea", "coin", "entry", "ret"])
    key = lambda d: d["idea"].astype(str) + "|" + d["coin"].astype(str)  # noqa: E731
    alll = pd.concat([oldl, newl[~key(newl).isin(key(oldl))]], ignore_index=True)
    alll.to_parquet(fl, index=False)
    for i in (541, 542):
        x = alll[alll["idea"] == i]["ret"]
        health[f"N13 Aster listing paper (#{i})"] = f"{len(x)} trades; mean net {x.mean():.2%}" if len(x) else "0 trades"
    f = out / "aster_new_paper.parquet"
    cols = ["coin", "day", "fill", "close", "ret", "size"]
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame(columns=cols)
    new = pd.DataFrame(recs, columns=cols)
    allr = pd.concat([old, new[~(new["coin"] + new["day"]).isin(old["coin"] + old["day"])]], ignore_index=True)
    allr.to_parquet(f, index=False)
    health["N13 Aster new-perp wick paper (#536 S2c)"] = (f"{len(allr)} fills since {WICK_START}; mean net {allr['ret'].mean():.2%}"
                                                          if len(allr) else f"0 fills since {WICK_START}")


def n12_korea(fetch, today, rows, health, out: Path):
    """N12: new Upbit/Bithumb KRW markets -> paper short on Hyperliquid (#395 forward log)."""
    import json as _j
    _, t = fetch("https://api.upbit.com/v1/market/all?isDetails=false")
    up = {m["market"][4:] for m in (_j.loads(t) if t else []) if str(m.get("market", "")).startswith("KRW-")}
    _, t = fetch("https://api.bithumb.com/public/ticker/ALL_KRW")
    bt = {c for c in ((_j.loads(t) if t else {}).get("data") or {}) if c != "date"}
    seen_f = out / "korea_markets.json"
    seen = set(_j.loads(seen_f.read_text())) if seen_f.exists() else None
    now = up | bt
    if not now:
        health["N12 Korea listings (#395)"] = "market lists unavailable"
        return
    seen_f.write_text(_j.dumps(sorted(now | (seen or set()))))
    if seen is None:
        health["N12 Korea listings (#395)"] = f"baseline saved ({len(now)} markets); new listings logged from the next run"
        return
    new = sorted(now - seen)
    _, t = fetch(HL_INFO, post={"type": "meta"})
    hl = {u["name"] for u in (_j.loads(t) if t else {}).get("universe", []) if not u.get("isDelisted")}
    f = out / "korea_paper.parquet"
    log = pd.read_parquet(f) if f.exists() else pd.DataFrame(columns=["coin", "listed", "venue", "on_hl"])
    add = [{"coin": c, "listed": today, "venue": "upbit" if c in up else "bithumb", "on_hl": c in hl} for c in new]
    for a in add:
        _lead(rows, today, "N12", f"kr_{a['coin']}_{today}", a["venue"], f"new KRW listing {a['coin']} (on Hyperliquid: {a['on_hl']}) — #395 paper short",
              None, "")
    if add:
        log = pd.concat([log, pd.DataFrame(add)], ignore_index=True)
        log.to_parquet(f, index=False)
    health["N12 Korea listings (#395)"] = f"{len(log)} logged since start, {int(log['on_hl'].sum()) if len(log) else 0} on Hyperliquid; new today {len(add)}"
    # #551 forward-only (docs/PREREG_BATCH_NF4_20261128.md addendum 1): log Upbit frenzy signals (KRW value >= 10x its 30-day median
    # and >= KRW 50bn) for coins on Hyperliquid; P&L vs the random-short baseline is computed at evaluation from HL candles.
    if str(today) >= WICK_START:
        sig = []
        for c in sorted(up & {h.lstrip("k") for h in hl} - {"BTC", "USDT", "USDC"}):
            _, ct = fetch(f"https://api.upbit.com/v1/candles/days?market=KRW-{c}&count=32", tries=2)
            k = _j.loads(ct) if ct else []
            time.sleep(0.12)
            if not isinstance(k, list) or len(k) < 22:
                continue
            k = sorted(k, key=lambda x: x["candle_date_time_utc"])[:-1]  # drop today's unfinished KST day
            vals = [float(x["candle_acc_trade_price"]) for x in k]
            v, med = vals[-1], float(pd.Series(vals[-31:-1]).median())
            chg = float(k[-1]["trade_price"]) / float(k[-2]["trade_price"]) - 1 if k[-2].get("trade_price") else float("nan")
            if v >= 10 * med and v >= 5e10:  # #551 frenzy; #555 = the subset with chg >= +30% (filtered at evaluation)
                sig.append({"coin": c, "day": k[-1]["candle_date_time_utc"][:10], "krw_value": v, "median30": med, "chg": chg})
        f2 = out / "upbit_frenzy_signals.parquet"
        old2 = pd.read_parquet(f2) if f2.exists() else pd.DataFrame(columns=["coin", "day", "krw_value", "median30", "chg"])
        new2 = pd.DataFrame(sig, columns=old2.columns)
        all2 = pd.concat([old2, new2[~(new2["coin"] + new2["day"]).isin(old2["coin"].astype(str) + old2["day"].astype(str))]], ignore_index=True)
        all2.to_parquet(f2, index=False)
        health["N12b Upbit frenzy signals (#551)"] = f"{len(all2)} signals since {WICK_START}; new today {len(all2) - len(old2)}"


def n20_hyperevm_gaps(fetch, today, rows, health, out: Path):
    """N20 (NF29 Stage 2, addendum 3): GeckoTerminal latest trades for the NF29 HyperEVM pools + HL 1m OHLC for their bases.
    Logged daily until 2026-12-20; scored by scripts/batch_nf29s2_20261128.py with the band gap (outside the HL minute's range)."""
    import json as _j
    if today > "2026-12-20":
        health["N20 HyperEVM gaps (NF29 S2)"] = "window ended 2026-12-20"
        return
    pools = _j.loads((Path(__file__).resolve().parent.parent / "data" / "public" / "batchnf29_pools.json").read_text())
    recs = []
    for p in pools:
        _, t = fetch(f"https://api.geckoterminal.com/api/v2/networks/hyperevm/pools/{p['address']}/trades", tries=3,
                     accept="application/json;version=20230302")
        for x in ((_j.loads(t) if t else {}) or {}).get("data") or []:
            a = x.get("attributes", {})
            recs.append({"pool": p["address"].lower(), "block": a.get("block_number"), "ts": a.get("block_timestamp"),
                         "tx": a.get("tx_hash"), "from": a.get("tx_from_address"), "from_token": a.get("from_token_address"),
                         "to_token": a.get("to_token_address"), "price_from_usd": a.get("price_from_in_usd"),
                         "price_to_usd": a.get("price_to_in_usd"), "vol_usd": a.get("volume_in_usd"), "logged": today})
        time.sleep(2.5)
    f = out / "nf29_gt_trades.parquet"
    new = pd.DataFrame(recs).astype(str) if recs else pd.DataFrame()
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame()
    allr = pd.concat([old, new], ignore_index=True).drop_duplicates(["pool", "tx", "block"]) if len(new) else old
    if len(allr):
        allr.to_parquet(f, index=False)
    end = int(pd.Timestamp.now(tz="UTC").timestamp() * 1000)
    hrows = []
    for base in sorted({p["base"] for p in pools}):
        _, t = fetch(HL_INFO, post={"type": "candleSnapshot", "req": {"coin": base, "interval": "1m", "startTime": end - 26 * 3600_000,
                                                                       "endTime": end}})
        for c in (_j.loads(t) if t else []) or []:
            hrows.append((base, int(c["t"]), float(c["o"]), float(c["h"]), float(c["l"]), float(c["c"])))
        time.sleep(1.0)
    fh = out / "nf29_hl_1m.parquet"
    hn = pd.DataFrame(hrows, columns=["base", "t", "o", "h", "l", "c"])
    ho = pd.read_parquet(fh) if fh.exists() else hn.iloc[0:0]
    pd.concat([ho, hn], ignore_index=True).drop_duplicates(["base", "t"], keep="last").to_parquet(fh, index=False)
    health["N20 HyperEVM gaps (NF29 S2)"] = f"trades logged {len(allr)}, HL minutes {len(hn)} today"


def n21_akash_gpu(fetch, today, rows, health, out: Path):
    """N21 (NF41 Stage 2, addendum 1): daily Akash GPU price + allocation snapshot, 2026-11-29..2027-01-24."""
    import json as _j
    if not ("2026-11-29" <= today <= "2027-01-24"):
        health["N21 Akash GPU (NF41 S2)"] = "outside window 2026-11-29..2027-01-24"
        return
    _, tp = fetch("https://console-api.akash.network/v1/gpu-prices", accept="application/json")
    _, ta = fetch("https://console-api.akash.network/v1/gpu", accept="application/json")
    jp, ja = (_j.loads(tp) if tp else {}) or {}, (_j.loads(ta) if ta else {}) or {}
    alloc = {}
    for vend in ((ja.get("gpus") or {}).get("details") or {}).values():
        for x in vend:
            k = (str(x.get("model")).lower(), str(x.get("ram")))
            a = alloc.setdefault(k, [0, 0])
            a[0] += x.get("allocatable", 0)
            a[1] += x.get("allocated", 0)
    recs = []
    for x in jp.get("models") or []:
        k = (str(x.get("model")).lower(), str(x.get("ram")))
        p = x.get("price") or {}
        recs.append({"day": today, "model": k[0], "ram": k[1], "units": (x.get("availability") or {}).get("total"),
                     "providers": (x.get("providerAvailability") or {}).get("total"), "price_med": p.get("med"),
                     "price_wavg": p.get("weightedAverage"), "allocatable": alloc.get(k, [None, None])[0],
                     "allocated": alloc.get(k, [None, None])[1]})
    f = out / "akash_gpu_daily.parquet"
    new = pd.DataFrame(recs)
    old = pd.read_parquet(f) if f.exists() else new.iloc[0:0]
    allr = pd.concat([old[old["day"] != today], new], ignore_index=True)
    allr.to_parquet(f, index=False)
    health["N21 Akash GPU (NF41 S2)"] = f"models {len(new)} today, rows {len(allr)}"


def n22_dex_newpool_bids(fetch, today, rows, health, out: Path):
    """N22 (NF42, forward-only): #683 hourly bid on new DEX pools (solana, base, bsc, hyperevm) via GeckoTerminal."""
    import json as _j
    GT = "https://api.geckoterminal.com/api/v2"
    A = "application/json;version=20230302"
    COST = {"solana": 0.006, "base": 0.007, "bsc": 0.006, "hyperevm": 0.007}
    now = pd.Timestamp.now(tz="UTC")
    fp, ff = out / "nf42_pools.parquet", out / "nf42_fills.parquet"
    pools = pd.read_parquet(fp) if fp.exists() else pd.DataFrame(columns=["net", "pool", "name", "created", "reserve", "vol24", "found", "scored"])
    new = []
    for net in COST:
        for page in range(1, 11):
            _, t = fetch(f"{GT}/networks/{net}/new_pools?page={page}", tries=2, accept=A)
            data = ((_j.loads(t) if t else {}) or {}).get("data") or []
            for x in data:
                a = x.get("attributes", {})
                new.append({"net": net, "pool": str(a.get("address")), "name": str(a.get("name")), "created": str(a.get("pool_created_at")),
                            "reserve": float(a.get("reserve_in_usd") or 0), "vol24": float(((a.get("volume_usd") or {}).get("h24")) or 0),
                            "found": today, "scored": ""})
            time.sleep(2.2)
            if not data:
                break
    nd = pd.DataFrame(new)
    if len(nd):
        pools = pd.concat([pools, nd[~(nd["net"] + nd["pool"]).isin(pools["net"] + pools["pool"])]], ignore_index=True)
    cr = pd.to_datetime(pools["created"], utc=True, errors="coerce")
    age_h = (now - cr).dt.total_seconds() / 3600
    due = pools[(age_h >= 72) & (age_h < 240) & (pools["scored"] == "") & (pools["reserve"] >= 20_000)]
    due = due.sort_values("vol24", ascending=False).groupby("net").head(25)
    fills = []
    for i, r in due.iterrows():
        _, t = fetch(f"{GT}/networks/{r['net']}/pools/{r['pool']}/ohlcv/hour?aggregate=1&limit=100&currency=usd", tries=2, accept=A)
        lst = ((((_j.loads(t) if t else {}) or {}).get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []
        bars = sorted((int(b[0]), float(b[1]), float(b[2]), float(b[3]), float(b[4]), float(b[5])) for b in lst)
        c0 = pd.Timestamp(r["created"]).tz_convert("UTC").timestamp() if pd.notna(pd.Timestamp(r["created"])) else None
        prev = None
        for ts, o, h, l, c, v in bars:
            if c0 is None or ts < c0 or ts >= c0 + 72 * 3600:
                prev = c
                continue
            if prev and h > l and v >= 20_000:
                bid = prev * 0.92
                if l <= bid * (1 - 0.002):
                    px = min(bid, o)
                    if px > 0:
                        fills.append({"net": r["net"], "pool": r["pool"], "ts": ts, "ret": c / px - 1 - COST[r["net"]],
                                      "size": min(1500.0, 0.01 * v), "logged": today})
            prev = c
        pools.loc[i, "scored"] = today
        time.sleep(2.2)
    pools.to_parquet(fp, index=False)
    fn_ = pd.DataFrame(fills, columns=["net", "pool", "ts", "ret", "size", "logged"])
    old = pd.read_parquet(ff) if ff.exists() else fn_.iloc[0:0]
    pd.concat([old, fn_], ignore_index=True).drop_duplicates(["net", "pool", "ts"]).to_parquet(ff, index=False)
    health["N22 DEX new-pool bids (NF42)"] = f"pools known {len(pools)}, scored today {len(due)}, fills today {len(fn_)}"


def n10c_minute_check(fetch, today, rows, health, out: Path):
    """N10c (S2c addendum 2026-11-29): minute-level realism for #529 paper fills of the last 3 days (HL 1m candles)."""
    import json as _j
    f389, f520 = out / "wick_paper.parquet", out / "wick520_paper.parquet"
    parts = []
    if f520.exists():
        a = pd.read_parquet(f520)
        parts.append(a.assign(rule="522"))
    if f389.exists():
        b = pd.read_parquet(f389)
        parts.append(b.assign(rule="389"))
    if not parts:
        health["N10c minute check"] = "no paper fills yet"
        return
    fills = pd.concat(parts, ignore_index=True)
    day0 = pd.Timestamp(today, tz="UTC").normalize()
    recent = fills[pd.to_datetime(fills["day"]).dt.tz_localize("UTC") >= day0 - pd.Timedelta(days=3)]
    fo = out / "wick_minute_check.parquet"
    old = pd.read_parquet(fo) if fo.exists() else pd.DataFrame(columns=["coin", "day", "rule"])
    done = set(old["coin"].astype(str) + "|" + old["day"].astype(str) + "|" + old["rule"].astype(str))
    recs = []
    for _, r in recent.iterrows():
        k = f"{r['coin']}|{r['day']}|{r['rule']}"
        if k in done:
            continue
        d0 = pd.Timestamp(r["day"], tz="UTC")
        _, t = fetch(HL_INFO, post={"type": "candleSnapshot", "req": {"coin": r["coin"], "interval": "1m",
                                                                       "startTime": int(d0.timestamp() * 1000),
                                                                       "endTime": int((d0 + pd.Timedelta(days=1)).timestamp() * 1000) - 1}}, tries=2)
        k1 = _j.loads(t) if t else []
        time.sleep(0.3)
        if not k1:
            continue
        lv = float(r["level"])
        lows = [float(x["l"]) for x in k1]
        vol_below = sum(float(x["v"]) * float(x["c"]) for x in k1 if float(x["l"]) <= lv)
        thr = [x for x in k1 if float(x["l"]) <= lv * (1 - WICK_THROUGH)]
        recs.append({"coin": r["coin"], "day": r["day"], "rule": r["rule"], "level": lv, "size": float(r["size"]),
                     "minutes_through": len(thr), "vol_below_usd": vol_below, "min_low": min(lows),
                     "confirmed": bool(min(lows) <= lv * (1 - WICK_THROUGH)),
                     "first_touch": str(pd.Timestamp(int(thr[0]["t"]), unit="ms", tz="UTC")) if thr else "",
                     "checked": today})
    new = pd.DataFrame(recs)
    allr = pd.concat([old, new], ignore_index=True) if len(new) else old
    if len(allr):
        allr.to_parquet(fo, index=False)
        ok = (allr["confirmed"].astype(bool) & (allr["vol_below_usd"].astype(float) >= 10 * allr["size"].astype(float))).mean()
        health["N10c minute check"] = f"{len(allr)} fills checked; minute-confirmed with >= 10x size below bid: {ok:.0%} (bar 75%)"
    else:
        health["N10c minute check"] = "no fills in the last 3 days"


SC_WATCH = ["hyperliquid", "paradex", "dydx", "aster dex", "asterdex", "extended exchange", "lighter", "backpack exchange", "pacifica",
            "grvt", "orderly", "bluefin", "hibachi", "ethereal", "nado", "drift protocol", "jupiter exchange", "gmx", "uniswap",
            "kyberswap", "1inch", "cow swap", "cow protocol", "sonar", "legion", "buidlpad", "pump.fun", "coinbase", "topstep",
            "lucid trading", "lucidflex", "daytraders", "tradeday", "crosstrade", "ninjatrader", "tradovate", "rithmic", "akash",
            "nexus mutual", "the trading pit"]


def n23_sc_alert_watch(fetch, today, rows, health, out: Path):
    """N23: weekly check of the SC Malaysia Investor Alert List (OpenSanctions export) for venues/firms the repo uses."""
    if pd.Timestamp(today).dayofweek != 0 and (out / "sc_alert_watch.parquet").exists():
        health["N23 SC alert watch"] = "weekly (Mondays)"
        return
    _, t = fetch("https://data.opensanctions.org/datasets/latest/my_investor_alert_list/targets.simple.csv", tries=2)
    if not t:
        health["N23 SC alert watch"] = "fetch failed"
        return
    recs = []
    for line in t.splitlines()[1:]:
        low = line.lower()
        for v in SC_WATCH:
            if v in low:
                parts = [x.strip('"') for x in line.split('","')]
                recs.append({"venue": v, "entity": parts[2] if len(parts) > 2 else "", "first_seen": parts[13] if len(parts) > 13 else "",
                             "checked": today})
    f = out / "sc_alert_watch.parquet"
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame(columns=["venue", "entity", "first_seen", "checked"])
    new = pd.DataFrame(recs, columns=old.columns)
    fresh = new[~(new["venue"] + "|" + new["entity"]).isin(old["venue"] + "|" + old["entity"])]
    for _, r in fresh.iterrows():
        _lead(rows, today, "N23", f"sc_alert_{r['venue']}_{r['entity']}"[:120], "SC Malaysia",
              f"SC Investor Alert List now includes '{r['entity']}' (watch term '{r['venue']}') - check docs/REGULATORY_CHECK_SC_20261129.md",
              None, "https://www.sc.com.my/resources/media/investor-alert-updates")
    pd.concat([old, fresh], ignore_index=True).to_parquet(f, index=False)
    health["N23 SC alert watch"] = f"{len(new)} watch-term matches; new this check {len(fresh)}"


def run(fetch, jget, today, out: Path, root: Path, changes_today):
    """Returns (leads_all, new_today, health)."""
    rows, health = [], {}
    for name, fn in (("N1", lambda: n1_depegs(jget, today, rows, health)), ("N2", lambda: n2_funding(fetch, today, rows, health)),
                     ("N3", lambda: n3_cow(jget, today, rows, health, out, root)), ("N5", lambda: n5_forums(fetch, today, rows, health)),
                     ("N4", lambda: n4_contests(jget, today, rows, health, out)), ("N7", lambda: n7_cg(jget, today, rows, health, out)),
                     ("N4/N8/N9", lambda: page_leads(changes_today, today, rows)),
                     ("N10/N11", lambda: n10_n11_hyperliquid(fetch, today, rows, health, out)),
                     ("N10c", lambda: n10c_minute_check(fetch, today, rows, health, out)),
                     ("N13", lambda: n13_aster_new(fetch, today, rows, health, out)),
                     ("N14", lambda: n14_hourly_cascade(fetch, today, rows, health, out)),
                     ("N15", lambda: n15_paradex_wick(fetch, today, rows, health, out)),
                     ("N16", lambda: n16_dtao_snapshot(fetch, today, rows, health, out)),
                     ("N17", lambda: n17_new_listing_hourly(fetch, today, rows, health, out)),
                     ("N18", lambda: n18_529_other_venues(fetch, today, rows, health, out)),
                     ("N19", lambda: n19_luno_529(fetch, today, rows, health, out)),
                     ("N20", lambda: n20_hyperevm_gaps(fetch, today, rows, health, out)),
                     ("N21", lambda: n21_akash_gpu(fetch, today, rows, health, out)),
                     ("N22", lambda: n22_dex_newpool_bids(fetch, today, rows, health, out)),
                     ("N23", lambda: n23_sc_alert_watch(fetch, today, rows, health, out)),
                     ("N12", lambda: n12_korea(fetch, today, rows, health, out))):
        try:
            fn()
        except Exception as e:  # noqa: BLE001
            health[f"{name} ERROR"] = f"{type(e).__name__}: {str(e)[:120]}"
            print(f"  radar_nonprop {name} failed: {e}", flush=True)
    new = pd.DataFrame(rows, columns=["lead_id", "source", "venue", "what", "metric", "url", "date"])
    f = out / "leads.parquet"
    old = pd.read_parquet(f) if f.exists() else pd.DataFrame(columns=list(new.columns) + ["first_seen", "last_seen"])
    new = new.drop_duplicates("lead_id", keep="first")
    first = dict(zip(old["lead_id"], old["first_seen"])) if len(old) else {}
    last = dict(zip(old["lead_id"], old["last_seen"])) if len(old) else {}
    gap = (pd.Timestamp(today) - timedelta(days=14)).strftime("%Y-%m-%d")
    # a lead is new the first time, or again after 14+ days without being seen (persistent conditions are not re-announced daily)
    renew = new["lead_id"].map(last).fillna("0000") < gap
    new["first_seen"] = new["lead_id"].map(first).where(~renew, today).fillna(today)
    new["last_seen"] = today
    allr = pd.concat([old[~old["lead_id"].isin(new["lead_id"])], new], ignore_index=True)
    allr["metric"] = pd.to_numeric(allr["metric"], errors="coerce")
    allr.to_parquet(f, index=False)
    fresh = new[new["first_seen"] == today]
    print(f"radar_nonprop: leads today {len(new)}, new {len(fresh)}; health {health}", flush=True)
    return allr, fresh, health


def summary_lines(fresh, health):
    L = ["", "## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today " + str(len(fresh)), ""]
    names = {"N1": "Stablecoin depegs", "N2": "Extreme funding", "N3": "New CoW solver recipients", "N4": "Audit contest prizes",
             "N5": "Governance: incentives / bot programmes", "N7": "Perp-venue volume surges",
             "N8": "Malaysia promotions", "N9": "Malaysia access / bot-role docs / market-maker programme changes",
             "N11": "New Hyperliquid perps (pre-launch candidates, #385)", "N12": "New Korean KRW listings (#395 forward log)"}
    for src, nm in names.items():
        x = fresh[fresh["source"] == src]
        if len(x):
            L.append(f"### {nm} ({len(x)})")
            L += [f"- {r.venue}: {r.what} {r.url}" for r in x.head(15).itertuples()]
            L.append("")
    L += ["### Source health"] + [f"- {k}: {v}" for k, v in health.items()]
    return L
