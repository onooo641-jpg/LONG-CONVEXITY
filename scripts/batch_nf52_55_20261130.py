"""Batches NF52-NF55 #787-#795: prediction-market structural ideas on Polymarket (docs/PREREG_BATCH_NF52_55_20261130.md).

    uv run python -m scripts.batch_nf52_55_20261130 | tee docs/jx_runs/batch_nf52_55_20261130.txt
"""
from __future__ import annotations

import json
import math
import re

import numpy as np
import pandas as pd

import scripts.batch_nf51_20261130 as N51
import scripts.batch_wk_20261128 as WK

DAY = 86_400
SPLIT = N51.SPLIT
HS = {"base": 0.01, "harsh": 0.02}


def series(hist):
    return {k: g.sort_values("t")[["t", "p"]].to_numpy() for k, g in hist.groupby("id")}


def price_at(arr, t):
    i = np.searchsorted(arr[:, 0], t, side="right") - 1
    return float(arr[i, 1]) if i >= 0 else None


def stats(t, tcrit=2.5):
    s1, s2 = t[t["end"] < SPLIT], t[t["end"] >= SPLIT]
    out = {}
    for lab, g in (("Stage 1", s1), ("Stage 2", s2)):
        r = g["ret"]
        n = len(r)
        out[lab] = {"n": n, "m": r.mean() if n else np.nan, "t": r.mean() / (r.std(ddof=1) / np.sqrt(n)) if n > 1 else np.nan}
    cats = s2.groupby("category")["ret"].agg(["size", "mean", "sum"])
    big = cats[cats["size"] >= 30]
    cat_ok = bool((big["mean"] > 0).all()) if len(big) else True
    top3 = cats.sort_values("sum", ascending=False).index[:3]
    tail_ok = bool(s2[~s2["category"].isin(top3)]["ret"].sum() > 0) if len(s2) else False
    return out, cat_ok, tail_ok, big


def fmt(o):
    return "; ".join(f"{k} n {v['n']}, mean {v['m']:+.2%} (t {v['t']:.2f})" for k, v in o.items())


# ---------------------------------------------------------------- NF52 certainty premium
def nf52(mk, hist):
    for k, days in ((787, 30), (788, 14), (789, 3)):
        t = N51.trades(mk, hist, days, 0.95, HS["harsh"])
        o, cat_ok, tail_ok, _ = stats(t)
        s2 = o["Stage 2"]
        ann = s2["m"] / days * 365 if s2["n"] else np.nan
        ok_s1 = not (o["Stage 1"]["n"] >= 30 and o["Stage 1"]["m"] <= 0)
        ok = ok_s1 and s2["n"] >= 100 and s2["m"] >= 0.005 and s2["t"] >= 2.5 and ann >= 0.10 and cat_ok and tail_ok
        print(f"#{k} certainty premium >= 0.95, {days} d (harsh): {fmt(o)}; Stage 2 annualised {ann:+.1%}; categories ok {cat_ok}; "
              f"without 3 best ok {tail_ok}\n   VERDICT {'PASS' if ok else ('KILL (Stage 1)' if not ok_s1 else 'FAIL')}")


# ---------------------------------------------------------------- NF53 daily repricing
def nf53_trades(mk, ser, hs):
    meta = {m.id: m for m in mk.itertuples(index=False)}
    mom, rev = [], []
    for mid, a in ser.items():
        m = meta.get(mid)
        if m is None or len(a) < 6:
            continue
        last = a[-1, 0]
        busy = -1
        for i in range(1, len(a)):
            t, p, pp = a[i, 0], a[i, 1], a[i - 1, 1]
            if t <= busy or t > last - 4 * DAY or a[i, 0] - a[i - 1, 0] > 1.5 * DAY:
                continue
            for side, now, prev in ((0, p, pp), (1, 1 - p, 1 - pp)):
                if 0.15 <= prev <= 0.85 and now - prev >= 0.15:
                    px3 = price_at(a, t + 3 * DAY)
                    x3 = px3 if side == 0 else 1 - px3
                    cost_m = now + hs + N51.SLIP * now
                    cost_r = (1 - now) + hs + N51.SLIP * (1 - now)
                    base = {"id": mid, "end": pd.Timestamp(int(last), unit="s", tz="UTC"), "category": N51.category(m.category, m.q)}
                    mom.append({**base, "ret": (x3 - hs - cost_m) / cost_m})
                    rev.append({**base, "ret": ((1 - x3) - hs - cost_r) / cost_r})
                    busy = t + 3 * DAY
                    break
    cols = ["id", "end", "category", "ret"]
    return pd.DataFrame(mom, columns=cols), pd.DataFrame(rev, columns=cols)


def nf53(mk, ser):
    mom, rev = nf53_trades(mk, ser, HS["harsh"])
    res = {}
    for k, lab, t in ((790, "momentum", mom), (791, "reversal", rev)):
        o, cat_ok, tail_ok, _ = stats(t)
        ok_s1 = not (o["Stage 1"]["n"] >= 30 and o["Stage 1"]["m"] <= 0)
        s2 = o["Stage 2"]
        res[k] = ok_s1 and s2["n"] >= 100 and s2["m"] >= 0.01 and s2["t"] >= 2.5 and cat_ok and tail_ok
        print(f"#{k} daily repricing, {lab} (harsh, 3-day hold): {fmt(o)}; categories ok {cat_ok}; without 3 best ok {tail_ok}")
        print(f"   VERDICT {'PASS' if res[k] else ('KILL (Stage 1)' if not ok_s1 else 'FAIL')}")


# ---------------------------------------------------------------- NF54 multi-outcome sums (descriptive)
def nf54(ser):
    p = WK.PUB / "batchnf54_events.parquet"
    if not p.exists():
        print("#792 multi-outcome sums: events not fetched")
        return
    ev = pd.read_parquet(p)
    if ev.empty or "negRisk" not in ev:
        print("#792 multi-outcome sums: events file empty (fetch returned no rows); not run")
        return
    ev = ev[ev["negRisk"]]
    days, over, excess = 0, 0, []
    used = 0
    for e in ev.itertuples(index=False):
        ids = json.loads(e.market_ids)
        if len(ids) < 3 or not all(i in ser for i in ids):
            continue
        used += 1
        frames = [pd.Series(ser[i][:, 1], index=(ser[i][:, 0] // DAY).astype(int)) for i in ids]
        df = pd.concat(frames, axis=1, join="inner")
        s = df.sum(axis=1)
        days += len(s)
        over += int((s > 1.03).sum())
        excess += list((s[s > 1.03] - 1).to_numpy())
    print(f"#792 negRisk events with every outcome in the data: {used}; event-days {days}; sum > 1.03 on {over} "
          f"({over / days:.1%} of event-days); median excess when > 1.03: {np.median(excess) if excess else float('nan'):.3f} "
          "(descriptive only: daily closes are not simultaneous)" if days else "#792 no complete negRisk events")


# ---------------------------------------------------------------- NF55 crypto thresholds vs DVOL
RX_ABOVE = re.compile(r"\b(bitcoin|btc|ethereum|eth)\b.*?\babove\s*\$?\s*([\d,]+(?:\.\d+)?)\s*(k)?", re.IGNORECASE)
RX_TOUCH = re.compile(r"\b(bitcoin|btc|ethereum|eth)\b.*?\b(reach|hit)\s*\$?\s*([\d,]+(?:\.\d+)?)\s*(k)?", re.IGNORECASE)


def parse(q):
    m = RX_ABOVE.search(q or "")
    if m:
        k = float(m.group(2).replace(",", "")) * (1000 if m.group(3) else 1)
        return ("BTC" if m.group(1).lower() in ("bitcoin", "btc") else "ETH", "above", k)
    m = RX_TOUCH.search(q or "")
    if m:
        k = float(m.group(3).replace(",", "")) * (1000 if m.group(4) else 1)
        return ("BTC" if m.group(1).lower() in ("bitcoin", "btc") else "ETH", "touch", k)
    return None


def ncdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def implied(kind, s, k, sigma, t_years):
    if t_years <= 0 or sigma <= 0 or s <= 0 or k <= 0:
        return None
    v = sigma * math.sqrt(t_years)
    if kind == "above":
        return ncdf((math.log(s / k) - 0.5 * v * v) / v)
    return min(1.0, 2 * (1 - ncdf(abs(math.log(k / s)) / v)))


def nf55(mk, ser):
    p = WK.PUB / "batchnf55_dvol.parquet"
    if not p.exists():
        print("#793-#795: DVOL not fetched")
        return
    dv = pd.read_parquet(p)
    dv["day"] = pd.to_datetime(dv["t"], unit="ms", utc=True).dt.normalize()
    dvol = {c: g.set_index("day")["c"].sort_index() for c, g in dv.groupby("cur")}
    bn = pd.read_parquet(WK.PUB / "uncharted_389_binance_ohlc.parquet", columns=["sym", "t", "c"])
    bn = bn[bn["sym"].isin(["BTCUSDT", "ETHUSDT"])]
    bn["day"] = pd.to_datetime(bn["t"], unit="s", utc=True).dt.normalize()
    hl = WK.load_hl("uncharted_385_candles", "coin")
    spot = {}
    for c in ("BTC", "ETH"):
        a = bn[bn["sym"] == f"{c}USDT"].set_index("day")["c"]
        b = hl[hl["coin"] == c].set_index("day")["c"]
        spot[c] = pd.concat([a, b[b.index > a.index.max()]]).sort_index()
    rows, n_parsed, n_crypto = [], 0, 0
    for m in mk.itertuples(index=False):
        if not re.search(r"\b(bitcoin|btc|ethereum|eth)\b", m.q or "", re.IGNORECASE):
            continue
        n_crypto += 1
        ps = parse(m.q)
        r0, r1 = N51.resolved(m.final0), N51.resolved(m.final1)
        if ps is None or m.id not in ser or r0 is None or r1 is None or r0 + r1 != 1 or str(m.out0).lower() != "yes":
            continue
        n_parsed += 1
        cur, kind, k = ps
        a = ser[m.id]
        last = a[-1, 0]
        te = last - 7 * DAY
        yes = price_at(a, te)
        try:
            end = pd.Timestamp(m.end)
        except (TypeError, ValueError):
            continue
        day = pd.Timestamp(int(te), unit="s", tz="UTC").normalize()
        s = spot[cur].asof(day) if len(spot[cur]) else None
        sg = dvol.get(cur, pd.Series(dtype=float)).asof(day)
        if yes is None or s is None or pd.isna(s) or pd.isna(sg):
            continue
        pi = implied(kind, float(s), k, float(sg) / 100, (end - day).days / 365.25)
        if pi is None:
            continue
        for idea, cond, side_price, win in ((793 if kind == "above" else 795, yes - pi >= 0.05, 1 - yes, r1),
                                             (794, kind == "above" and pi - yes >= 0.05, yes, r0)):
            if cond:
                cost = min(side_price + HS["harsh"] + N51.SLIP * side_price, 0.999)
                rows.append({"idea": idea, "cur": cur, "end": pd.Timestamp(int(last), unit="s", tz="UTC"), "ret": (win - cost) / cost,
                             "gap": yes - pi})
    t = pd.DataFrame(rows, columns=["idea", "cur", "end", "ret", "gap"])
    print(f"#793-#795: crypto-named markets {n_crypto}; parsed with a YES/NO resolution and data {n_parsed}; positions {len(t)}")
    for k, lab in ((793, "above: YES rich vs DVOL -> buy NO"), (794, "above: YES cheap vs DVOL -> buy YES"), (795, "touch: YES rich -> buy NO")):
        g = t[t["idea"] == k]
        s2 = g[g["end"] >= SPLIT]
        n = len(s2)
        m_ = s2["ret"].mean() if n else np.nan
        tt = m_ / (s2["ret"].std(ddof=1) / np.sqrt(n)) if n > 1 else np.nan
        by = s2.groupby("cur")["ret"].agg(["size", "mean"])
        cur_ok = all(r["mean"] > 0 for _, r in by.iterrows() if r["size"] >= 15)
        s1 = g[g["end"] < SPLIT]
        ok_s1 = not (len(s1) >= 30 and s1["ret"].mean() <= 0)
        ok = ok_s1 and n >= 50 and m_ >= 0.01 and tt >= 2.5 and cur_ok
        print(f"#{k} {lab}: Stage 1 n {len(s1)}, mean {s1['ret'].mean() if len(s1) else float('nan'):+.2%}; Stage 2 n {n}, mean {m_:+.2%} (t {tt:.2f}); "
              f"by coin {by.round(4).to_dict('index')}\n   VERDICT {'PASS' if ok else ('KILL (Stage 1)' if not ok_s1 else 'FAIL')}")


def main():
    mk = pd.read_parquet(WK.PUB / "batchnf51_markets.parquet")
    hist = pd.read_parquet(WK.PUB / "batchnf51_hist.parquet")
    ser = series(hist)
    print(f"Polymarket closed binary markets (volume >= $100K) {len(mk)}; with daily history {len(ser)}\n")
    nf52(mk, hist)
    print()
    nf53(mk, ser)
    print()
    nf54(ser)
    print()
    nf55(mk, ser)


if __name__ == "__main__":
    main()
