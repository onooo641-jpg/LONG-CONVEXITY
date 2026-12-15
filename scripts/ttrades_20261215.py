"""TTRADES (docs/PREREG_TTRADES_20261215.md): the friend's TTrades Fractal A+ model, out of sample.

The rule is the pack's `run_backtest_for_pair` unchanged. Changes are mechanical only:
- data loaders: Dukascopy CFD gold/oil one-minute (BID signals, ASK-BID spread) and the repo's NQ one-minute;
- speed: FVG lookups by index range (bisect) and LTF slices by searchsorted instead of scanning every FVG / bar;
  same conditions, same order, same first match;
- realistic cost: spread paid (long: entry minute; short: exit minute) + commission, in R.

Run: uv run python -m scripts.ttrades_20261215
"""
from bisect import bisect_left
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

NY = ZoneInfo("America/New_York")
CACHE = Path("data/cache/duka1m")
COMM = {"GC": 0.07, "CL": 0.02, "MNQ": 0.5}  # price units per round trip (MNQ: $1 per micro = 0.5 pt)
TICK = {"GC": 0.10, "CL": 0.01, "MNQ": 0.25}
OUT0, OUT1 = pd.Timestamp("2016-01-01", tz="UTC"), pd.Timestamp("2024-12-01", tz="UTC")
IN1 = pd.Timestamp("2026-12-01", tz="UTC")
PROMOTED = [("GC", "1H/5m"), ("CL", "4H/15m")]


DB = False  # set by --db: Databento GC/CL futures (Addendum A) instead of Dukascopy CFDs


def load(sym):
    if DB and sym in ("GC", "CL"):
        df = pd.read_parquet(Path("data/cache/db1m") / f"{sym}_1m.parquet")
        df["ts"] = pd.to_datetime(df["ts"], utc=True)
        df = df.sort_values("ts").reset_index(drop=True)
        df["roll_flag"] = df["instrument_id"] != df["instrument_id"].shift(1)
        df.loc[0, "roll_flag"] = False
        df["spread"] = TICK[sym]  # futures: one tick of slippage in place of a quoted spread
        df["session_dt"] = (df["ts"].dt.tz_convert(NY) + pd.Timedelta(hours=6)).dt.tz_localize(None)
        return df.set_index("session_dt")
    if sym == "MNQ":
        fs = ["NQ_v_0_1m_2010_2017.parquet", "NQ_v_0_1m_2018_2022.parquet", "NQ_v_0_1m_2023_2026.parquet"]
        df = pd.concat([pd.read_parquet(Path("data/raw") / f) for f in fs], ignore_index=True)
        df = df[df["ts"] >= OUT0].drop_duplicates("ts")
        df["spread"] = 0.25  # one tick each way is in COMM-free futures terms; see cost below
    else:
        df = pd.read_parquet(CACHE / {"GC": "XAUUSD_1m.parquet", "CL": "LIGHTCMDUSD_1m.parquet"}[sym])
        df["volume"] = 1.0
    df = df.sort_values("ts").reset_index(drop=True)
    df["roll_flag"] = False
    df["session_dt"] = (df["ts"].dt.tz_convert(NY) + pd.Timedelta(hours=6)).dt.tz_localize(None)
    return df.set_index("session_dt")


def resample_ohlc(df, rule):
    agg = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum", "ts": "first",
           "roll_flag": "max"}
    res = df.resample(rule, label="left", closed="left").agg(agg).dropna(subset=["open"])
    res["ts_end"] = df["ts"].resample(rule, label="left", closed="left").last().dropna()
    return res


def detect_fvgs(bars):
    fvgs, h, l = [], bars["high"].values, bars["low"].values
    for i in range(2, len(bars)):
        if l[i] > h[i - 2]:
            fvgs.append({"idx": i, "dir": 1, "low": h[i - 2], "high": l[i]})
        if h[i] < l[i - 2]:
            fvgs.append({"idx": i, "dir": -1, "low": h[i], "high": l[i - 2]})
    return fvgs


def get_daily_bias(d, idx):
    if idx < 2:
        return 0, None, None
    c1, c2, c3 = d.iloc[idx - 2], d.iloc[idx - 1], d.iloc[idx]
    bull_c2 = (c3["low"] < c2["low"]) and (c3["close"] > c2["low"])
    bear_c2 = (c3["high"] > c2["high"]) and (c3["close"] < c2["high"])
    bull_c3 = (c2["close"] < c1["low"]) and (c3["close"] > c2["open"]) and (c2["close"] < c2["open"])
    bear_c3 = (c2["close"] > c1["high"]) and (c3["close"] < c2["open"]) and (c2["close"] > c2["open"])
    eq = 0.5 * (c3["high"] + c3["low"])
    if bull_c2 and not bear_c2:
        return 1, "C2", eq
    if bear_c2 and not bull_c2:
        return -1, "C2", eq
    if bull_c3 and not bear_c3:
        return 1, "C3", eq
    if bear_c3 and not bull_c3:
        return -1, "C3", eq
    return 0, None, None


def find_cisd_level(s, direction):
    if len(s) < 2:
        return None, None, None
    o, c, h, l = s["open"].values, s["close"].values, s["high"].values, s["low"].values
    if direction == 1:
        p = int(np.argmin(l)); ext = l[p]; st = p
        if c[st] >= o[st] and st > 0 and c[st - 1] < o[st - 1]:
            st -= 1
        if c[st] >= o[st]:
            return p, ext, o[p]
        while st > 0 and c[st - 1] < o[st - 1]:
            st -= 1
        return p, ext, o[st]
    p = int(np.argmax(h)); ext = h[p]; st = p
    if c[st] <= o[st] and st > 0 and c[st - 1] > o[st - 1]:
        st -= 1
    if c[st] <= o[st]:
        return p, ext, o[p]
    while st > 0 and c[st - 1] > o[st - 1]:
        st -= 1
    return p, ext, o[st]


def run_pair(df, d, htf, ltf, sym, pair):
    tick = TICK[sym]
    htf_fvgs = detect_fvgs(htf); hf_idx = [f["idx"] for f in htf_fvgs]
    ltf_fvgs = detect_fvgs(ltf)
    hidx, lidx = htf.index, ltf.index
    lf_t = np.array([lidx[f["idx"]] for f in ltf_fvgs], dtype="datetime64[ns]")
    lidx64 = lidx.values
    biases = {}
    for i in range(2, len(d) - 1):
        b, bt, eq = get_daily_bias(d, i)
        if b != 0:
            biases[d.index[i + 1].normalize()] = {"bias": b, "type": bt, "eq": eq}
    ts1 = df["ts"].values.astype("datetime64[ns]")
    H, L, C, SP = df["high"].values, df["low"].values, df["close"].values, df["spread"].values
    hO, hH, hL, hC = htf["open"].values, htf["high"].values, htf["low"].values, htf["close"].values
    hR, R1 = htf["roll_flag"].values.astype(bool), df["roll_flag"].values.astype(bool)
    trades, last_exit = [], np.datetime64("1970-01-01")
    for i in range(3, len(htf) - 1):
        if hR[i - 1] or hR[i] or hR[i + 1]:
            continue
        dk = hidx[i + 1].normalize()
        if dk not in biases:
            continue
        db = biases[dk]; bias = db["bias"]
        if bias == 1:
            is_c2 = (hL[i] < hL[i - 1]) and (hC[i] > hL[i - 1])
        else:
            is_c2 = (hH[i] > hH[i - 1]) and (hC[i] < hH[i - 1])
        if not is_c2:
            continue
        tapped = False
        for k in range(bisect_left(hf_idx, i - 30), bisect_left(hf_idx, i)):
            f = htf_fvgs[k]
            if f["dir"] == bias and hL[i] <= f["high"] and hH[i] >= f["low"]:
                tapped = True
                break
        if not tapped:
            continue
        c2s, c3s = hidx[i], hidx[i + 1]
        c3e = hidx[i + 2] if (i + 2) < len(htf) else (c3s + (c3s - c2s))
        a, b_ = np.searchsorted(lidx64, np.datetime64(c2s)), np.searchsorted(lidx64, np.datetime64(c3s))
        e_ = np.searchsorted(lidx64, np.datetime64(c3e))
        ltf_c2 = ltf.iloc[a:b_]
        if len(ltf_c2) < 3:
            continue
        ep, ext, lvl = find_cisd_level(ltf_c2, bias)
        if ep is None:
            continue
        both = ltf.iloc[a:e_]
        ext_t = ltf_c2.index[ep]
        after = both[both.index > ext_t]
        ac = after["close"].values
        hit = np.nonzero(ac > lvl)[0] if bias == 1 else np.nonzero(ac < lvl)[0]
        if len(hit) == 0:
            continue
        cisd_t = after.index[hit[0]]
        c3l = both[both.index >= max(c3s, cisd_t)]
        if len(c3l) < 3:
            continue
        o3, h3, l3, cl3, t3 = c3l["open"].values, c3l["high"].values, c3l["low"].values, c3l["close"].values, c3l.index
        j0, j1 = np.searchsorted(lf_t, np.datetime64(ext_t), "left"), np.searchsorted(lf_t, np.datetime64(c3e), "left")
        rec = [(lf_t[j], ltf_fvgs[j]["low"], ltf_fvgs[j]["high"]) for j in range(j0, j1) if ltf_fvgs[j]["dir"] == bias]
        entry_k = sl = None
        for k in range(1, len(c3l)):
            pe = k - 1
            if bias == 1:
                if cl3[k] > o3[k] and cl3[pe] < o3[pe]:
                    ps = pe
                    while ps > 0 and cl3[ps - 1] < o3[ps - 1]:
                        ps -= 1
                    pl = float(np.min(l3[ps:k + 1]))
                    if cl3[k] > o3[ps] and pl > ext:
                        tpe = np.datetime64(t3[pe])
                        if any(ft <= tpe and pl <= fh and h3[pe] >= fl for ft, fl, fh in rec):
                            entry_k, sl = k, pl
                            break
            else:
                if cl3[k] < o3[k] and cl3[pe] > o3[pe]:
                    ps = pe
                    while ps > 0 and cl3[ps - 1] > o3[ps - 1]:
                        ps -= 1
                    ph = float(np.max(h3[ps:k + 1]))
                    if cl3[k] < o3[ps] and ph < ext:
                        tpe = np.datetime64(t3[pe])
                        if any(ft <= tpe and ph >= fl and l3[pe] <= fh for ft, fl, fh in rec):
                            entry_k, sl = k, ph
                            break
        if entry_k is None:
            continue
        row = c3l.iloc[entry_k]
        entry_utc = np.datetime64(row["ts_end"].tz_convert("UTC").tz_localize(None))
        if entry_utc <= last_exit:
            continue
        ent = float(row["close"]); risk = abs(ent - sl)
        if risk <= tick * 2:
            continue
        tp = ent + 2 * risk if bias == 1 else ent - 2 * risk
        lb = htf.iloc[max(0, i - 20):i + 1]
        tgt = float(lb["high"].max()) if bias == 1 else float(lb["low"].min())
        if (bias == 1 and tp > tgt) or (bias == -1 and tp < tgt):
            continue
        sp = int(np.searchsorted(ts1, entry_utc, side="right"))
        if sp >= len(ts1):
            continue
        end = min(len(ts1), sp + 2880)
        r = None; xp = end - 1
        for p in range(sp, end):
            if R1[p]:  # exit at market before a contract roll (the pack's rule)
                r = (C[p - 1] - ent) / risk if bias == 1 else (ent - C[p - 1]) / risk
                xp = p - 1
                break
            if bias == 1:
                if L[p] <= sl:
                    r, xp = -1.0, p; break
                if H[p] >= tp:
                    r, xp = 2.0, p; break
            else:
                if H[p] >= sl:
                    r, xp = -1.0, p; break
                if L[p] <= tp:
                    r, xp = 2.0, p; break
        if r is None:
            r = (C[end - 1] - ent) / risk if bias == 1 else (ent - C[end - 1]) / risk
        last_exit = ts1[xp]
        spread_paid = SP[sp - 1] if bias == 1 else SP[xp]
        if sym == "MNQ":
            spread_paid = 0.25  # one tick slippage
        cost_r = (spread_paid + COMM[sym]) / risk
        trades.append({"symbol": sym, "pair": pair, "bias": bias, "entry_utc": pd.Timestamp(entry_utc, tz="UTC"),
                       "risk": risk, "r": r, "cost_r": cost_r, "r_net": r - cost_r, "r_flat": r - 0.1,
                       "eq_aligned": (ext >= db["eq"]) if bias == 1 else (ext <= db["eq"])})
    return trades


def stats(t, col):
    if len(t) == 0:
        return "n 0"
    r = t[col].values
    yrs = (t["entry_utc"].max() - t["entry_utc"].min()).days / 365.25 or 1
    tt = r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 2 else float("nan")
    return (f"n {len(r):4d} ({len(r) / yrs:5.1f}/yr) win {np.mean(t['r'] > 0):5.1%} mean {r.mean():+.3f}R "
            f"t {tt:+.2f} sum {r.sum():+7.1f}R")


def main(syms=("GC", "CL", "MNQ")):
    allt = []
    for sym in syms:
        df = load(sym)
        d = resample_ohlc(df, "1D")
        bars = {k: resample_ohlc(df, v) for k, v in (("4H", "4h"), ("1H", "1h"), ("15m", "15min"), ("5m", "5min"))}
        for pair, (hk, lk) in (("4H/15m", ("4H", "15m")), ("1H/5m", ("1H", "5m"))):
            t = run_pair(df, d, bars[hk], bars[lk], sym, pair)
            allt += t
            print(f"  done {sym} {pair}: {len(t)} trades", flush=True)
    T = pd.DataFrame(allt)
    T["win"] = np.where(T["entry_utc"] < OUT1, "OUT", "IN")
    T = T[(T["entry_utc"] >= OUT0) & (T["entry_utc"] < IN1)]
    print("\n=== Per cell: IN window (2024-12..2026-11, the pack's) and OUT window (2016-01..2024-11, the test) ===")
    for (sym, pair), g in T.groupby(["symbol", "pair"]):
        mark = " <- promoted" if (sym, pair) in PROMOTED else ""
        for w in ("IN", "OUT"):
            x = g[g["win"] == w]
            print(f"{sym:4s} {pair:7s} {w:3s} gross: {stats(x, 'r')}{mark}")
            print(f"{'':17s} flat0.1R: {stats(x, 'r_flat')}")
            print(f"{'':17s} realistic: {stats(x, 'r_net')}  (median cost {x['cost_r'].median():.3f}R)")
    print("\n=== OUT window by year, realistic cost (promoted cells) ===")
    for sym, pair in [c for c in PROMOTED if c[0] in syms]:
        g = T[(T["symbol"] == sym) & (T["pair"] == pair)]
        by = g.groupby(g["entry_utc"].dt.year)["r_net"].agg(["count", "sum", "mean"]).round(2)
        print(f"{sym} {pair}\n{by.to_string()}")
    print("\n=== Stage 1 verdict (kill if OUT mean realistic R <= 0) ===")
    alive = []
    for sym, pair in [c for c in PROMOTED if c[0] in syms]:
        x = T[(T["symbol"] == sym) & (T["pair"] == pair) & (T["win"] == "OUT")]["r_net"]
        ok = len(x) > 0 and x.mean() > 0
        alive.append(ok)
        print(f"{sym} {pair}: OUT mean {x.mean():+.3f}R over {len(x)} trades -> {'survives to Stage 2' if ok else 'KILLED'}")
    if not alive:
        print("VERDICT: n/a (no promoted cell in this run)")
        return
    print("VERDICT:", "Stage 2 to be pre-registered" if any(alive) else "FAIL (both promoted cells killed)")


if __name__ == "__main__":
    import sys
    args = sys.argv[1:]
    if "--db" in args:
        DB = True
        args.remove("--db")
    main(tuple(args) or ("GC", "CL", "MNQ"))
