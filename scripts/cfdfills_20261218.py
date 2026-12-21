"""CFDFILLS (docs/PREREG_CFDFILLS_20261218.md): replay the CFD opening-drive trades on Dukascopy US100 ticks.

Modes (run on GitHub runners, Dukascopy rate-limits the sandbox):
  --trades OUT.csv              build the bar-model trades (OD575 plain, OD575 H2, OD590 H2) on US100 1m BID bars,
                                2024-01-02 .. 2026-10-30, with the forward-log code (same as the backtest legs)
  --ticks TRADES.csv I N OUT    slice I of N trade days: download the hourly tick files 09..16 NY, replay each trade the way
                                the EA trades it (quote at send = fill, SL/TP from that quote, BID triggers longs, ASK
                                triggers shorts, server-side stop fills at the triggering tick, flat at market), latency
                                L = 0 s and 1 s on market orders
  --summary OUT.csv PART...     merge the slices, print the fill statistics

Tick file: .../USATECHIDXUSD/{yyyy}/{mm-1:02d}/{dd:02d}/{HH}h_ticks.bi5 (UTC hour), LZMA, 20-byte records
(ms u32, ask u32, bid u32, askvol f32, bidvol f32), price / 1000.
"""
from __future__ import annotations

import lzma
import struct
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ict import data as D  # noqa: E402
import scripts.forward_cfd as FC  # noqa: E402

NY = "America/New_York"
US100 = "data/cache/duka1m/USATECHIDXUSD_1m.parquet"
TCACHE = Path("data/cache/dukatick")
URL = "https://datafeed.dukascopy.com/datafeed/USATECHIDXUSD/{y}/{m:02d}/{d:02d}/{h:02d}h_ticks.bi5"
START, END = os.environ.get("CFDFILLS_START", "2024-01-01"), os.environ.get("CFDFILLS_END", "2026-10-31")   # CFDOOS: env override
LATS = (0.0, 1.0)


def build_trades(out: str) -> None:
    b = pd.read_parquet(US100)
    b["ts"] = pd.to_datetime(b["ts"], utc=True)
    b = D.add_time_columns(b.sort_values("ts").reset_index(drop=True))
    M = FC.prior_median(FC.rth_ranges(b))
    st, arrs = FC.od_setups(b)
    rows = []
    for fam, T, h2 in FC.RULES:
        for s in st.get((fam, T), []):
            day = pd.Timestamp(s["day"])
            if not (pd.Timestamp(START) <= day <= pd.Timestamp(END)):
                continue
            m = M.get(day, np.nan)
            if not np.isfinite(m) or m <= 0:
                continue
            S = FC.F * m
            g = FC.leg(arrs, s["e"], s["last"], s["px"], s["drive"], S, FC.K, h2)
            ent = pd.Timestamp(arrs[3][s["e"]]).tz_localize("UTC") + pd.Timedelta(minutes=1)   # close of the entry bar
            flat = pd.Timestamp(arrs[3][s["last"]]).tz_localize("UTC") + pd.Timedelta(minutes=1)
            rows.append(dict(date=str(day.date()), rule=f"{fam}{T}", h2=int(h2), d=s["drive"], px=s["px"], S=S,
                             m_pts=g["pts"], m_kind=g["kind"], ent_utc=ent.isoformat(), flat_utc=flat.isoformat()))
    f = pd.DataFrame(rows).sort_values(["date", "rule", "h2"])
    f.to_csv(out, index=False)
    print(f"trades {len(f)} days {f.date.nunique()} {f.date.min()} .. {f.date.max()}")


def fetch_hour(t: pd.Timestamp) -> np.ndarray | None:
    """t = UTC hour start. Returns array (sec since epoch, ask, bid) or None when Dukascopy never answered."""
    TCACHE.mkdir(parents=True, exist_ok=True)
    f = TCACHE / f"US100_{t:%Y%m%d%H}.npy"
    if f.exists():
        return np.load(f)
    url = URL.format(y=t.year, m=t.month - 1, d=t.day, h=t.hour)
    raw, st = b"", None
    for k in range(12):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as r:
                raw, st = r.read(), r.status
                break
        except urllib.error.HTTPError as e:
            st = e.code
            if e.code == 404:
                break
            time.sleep(min(60, 5 * (k + 1)))
        except Exception:  # noqa: BLE001
            time.sleep(min(60, 5 * (k + 1)))
    if st not in (200, 404):
        return None
    a = np.zeros((0, 3))
    if raw:
        bb = lzma.decompress(raw)
        r = np.array([struct.unpack(">IIIff", bb[i:i + 20])[:3] for i in range(0, len(bb) - 19, 20)], dtype=float)
        a = np.c_[t.timestamp() + r[:, 0] / 1000.0, r[:, 1] / 1000.0, r[:, 2] / 1000.0]
    np.save(f, a)
    return a


def first_at(tk, t):
    i = int(np.searchsorted(tk[:, 0], t, side="left"))
    return i if i < len(tk) else None


def replay(tr: dict, tk: np.ndarray, lat: float) -> dict:
    """EA-style tick replay. tk rows: (t, ask, bid) sorted. Returns pts (per unit, signed), kind, spread at entry."""
    d, S, K = tr["d"], tr["S"], FC.K
    t0 = pd.Timestamp(tr["ent_utc"]).timestamp() + lat
    tf = pd.Timestamp(tr["flat_utc"]).timestamp() + lat
    i = first_at(tk, t0)
    if i is None or tk[i, 0] > t0 + 120:
        return dict(pts=np.nan, kind="no_ticks", spr=np.nan, eslip=np.nan, sslip=np.nan)
    ask, bid = tk[i, 1], tk[i, 2]
    px = ask if d > 0 else bid
    spr = ask - bid
    eslip = (px - tr["px"]) * d            # vs the bar model's entry (BID close of the entry bar)
    sl, tp = px - d * S, px + d * K * S
    j = i + 1
    if tr["h2"]:                          # first-minute hold: at +60 s exit at market if beyond stop/target
        th = tk[i, 0] + 60.0
        jh = first_at(tk, th)
        if jh is None or tk[jh, 0] >= tf:
            jf = first_at(tk, tf)
            k = jf if jf is not None else len(tk) - 1
            q = tk[k, 2] if d > 0 else tk[k, 1]
            return dict(pts=(q - px) * d, kind="close", spr=spr, eslip=eslip, sslip=np.nan)
        q = tk[jh, 2] if d > 0 else tk[jh, 1]
        if d * (q - sl) <= 0 or d * (q - tp) >= 0:
            return dict(pts=(q - px) * d, kind="min1", spr=spr, eslip=eslip, sslip=np.nan)
        j = jh + 1
    t, a, b = tk[j:, 0], tk[j:, 1], tk[j:, 2]
    trig = b if d > 0 else a
    live = t < tf
    hs = np.flatnonzero(live & ((trig <= sl) if d > 0 else (trig >= sl)))
    ht = np.flatnonzero(live & ((trig >= tp) if d > 0 else (trig <= tp)))
    s0 = hs[0] if len(hs) else None
    g0 = ht[0] if len(ht) else None
    if s0 is not None and (g0 is None or s0 <= g0):
        q = trig[s0]
        return dict(pts=(q - px) * d, kind="stop", spr=spr, eslip=eslip, sslip=(sl - q) * d)
    if g0 is not None:
        return dict(pts=K * S, kind="target", spr=spr, eslip=eslip, sslip=np.nan)
    jf = first_at(tk, tf)
    k = jf if jf is not None else len(tk) - 1
    q = tk[k, 2] if d > 0 else tk[k, 1]
    return dict(pts=(q - px) * d, kind="close", spr=spr, eslip=eslip, sslip=np.nan)


def ticks_slice(trades_csv: str, i: int, n: int, out: str) -> None:
    """Hours are fetched lazily per trade day: from the entry hour on, one more hour at a time, only until every trade
    of the day has exited on ticks (a trade still open at the end of the fetched ticks is never scored early)."""
    f = pd.read_csv(trades_csv)
    days = sorted(f.date.unique())
    mine = days[i * len(days) // n:(i + 1) * len(days) // n]
    f = f[f.date.isin(mine)]
    t0 = time.time()
    rows, nh, miss = [], 0, 0
    for day, g in f.groupby("date"):
        recs = g.to_dict("records")
        a = min(pd.Timestamp(r["ent_utc"]) for r in recs).floor("h")
        z = (max(pd.Timestamp(r["flat_utc"]) for r in recs) + pd.Timedelta(seconds=5)).floor("h")
        hs, ok, h = [], True, a
        res = {}
        while True:
            v = fetch_hour(h)
            nh += 1
            if v is None:
                ok = False
                miss += 1
                break
            hs.append(v)
            tk = np.vstack(hs)
            covered = (h + pd.Timedelta(hours=1)).timestamp()
            done = True
            for k, r in enumerate(recs):
                for lat in LATS:
                    rr = replay(r, tk, lat)
                    # an exit found before the end of the fetched hours is final; "close" needs the flat tick inside them
                    final = rr["kind"] in ("stop", "target", "min1", "no_ticks") or \
                        pd.Timestamp(r["flat_utc"]).timestamp() + lat < covered
                    if rr["kind"] == "close" and not final:
                        done = False
                    res[(k, lat)] = rr
            if done or h >= z:
                break
            h += pd.Timedelta(hours=1)
        for k, r in enumerate(recs):
            row = dict(r)
            for lat in LATS:
                rr = res.get((k, lat)) if ok else None
                rr = rr or dict(pts=np.nan, kind="no_ticks", spr=np.nan, eslip=np.nan, sslip=np.nan)
                for k2, v2 in rr.items():
                    row[f"{k2}_L{int(lat)}"] = v2
            rows.append(row)
        if len(rows) % 50 < len(recs):
            pd.DataFrame(rows).to_csv(out, index=False)     # progress kept if the job is stopped
    pd.DataFrame(rows).to_csv(out, index=False)
    print(f"slice {i}/{n}: days {len(mine)} hour files {nh} unanswered {miss} in {time.time() - t0:.0f}s; wrote {out} rows {len(rows)}")


def q(x, p):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return np.percentile(x, p) if len(x) else np.nan


def summary(out: str, parts: list[str]) -> None:
    f = pd.concat([pd.read_csv(p) for p in parts]).sort_values(["date", "rule", "h2"]).reset_index(drop=True)
    for lat in (0, 1):
        f[f"dR_L{lat}"] = (f[f"pts_L{lat}"] - f["m_pts"]) / f["S"]
    keep = ["date", "rule", "h2", "d", "S", "m_kind", "m_pts"] + [c for c in f.columns if c.endswith(("_L0", "_L1"))]
    f[keep].round(4).to_csv(out, index=False)
    print(f"CFDFILLS tick replay, Dukascopy US100, {f.date.min()} .. {f.date.max()}, trades {len(f)}")
    for (rule, h2), g in f.groupby(["rule", "h2"]):
        name = f"{rule} {'H2' if h2 else 'plain'}"
        for lat in (0, 1):
            ok = g[g[f"kind_L{lat}"] != "no_ticks"]
            same = (ok[f"kind_L{lat}"] == ok["m_kind"]).mean()
            st = ok[ok[f"kind_L{lat}"] == "stop"]
            print(f"\n{name}, latency {lat}s: replayed {len(ok)}/{len(g)}, exit kind same as bar model {same:.1%}")
            print(f"  mean R: bar model {(ok.m_pts / ok.S).mean():+.3f}  ticks {(ok[f'pts_L{lat}'] / ok.S).mean():+.3f}"
                  f"  mean dR {ok[f'dR_L{lat}'].mean():+.3f}  (median {ok[f'dR_L{lat}'].median():+.3f})")
            print(f"  entry spread pts: median {q(ok[f'spr_L{lat}'], 50):.2f} p90 {q(ok[f'spr_L{lat}'], 90):.2f}"
                  f" p99 {q(ok[f'spr_L{lat}'], 99):.2f}")
            print(f"  entry vs bar close, adverse pts (incl. spread for buys): median {q(ok[f'eslip_L{lat}'], 50):+.2f}"
                  f" p90 {q(ok[f'eslip_L{lat}'], 90):+.2f}; as R: mean {(ok[f'eslip_L{lat}'] / ok.S).mean():+.3f}")
            print(f"  stop fills beyond stop, pts: n {len(st)} median {q(st[f'sslip_L{lat}'], 50):.2f}"
                  f" p90 {q(st[f'sslip_L{lat}'], 90):.2f} p99 {q(st[f'sslip_L{lat}'], 99):.2f} max {q(st[f'sslip_L{lat}'], 100):.2f};"
                  f" mean as % of price {(st[f'sslip_L{lat}'] / st.px).mean() * 100:.4f}")
            ct = pd.crosstab(ok["m_kind"], ok[f"kind_L{lat}"])
            print("  bar-model kind (rows) vs tick kind (cols):")
            print("    " + ct.to_string().replace("\n", "\n    "))
            yr = pd.to_datetime(ok.date).dt.year
            print("  mean dR by year: " + "  ".join(f"{y} {v:+.3f}" for y, v in ok.groupby(yr)[f"dR_L{lat}"].mean().items()))
    print(f"\nwrote {out}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--trades":
        build_trades(a[1])
    elif a[0] == "--ticks":
        ticks_slice(a[1], int(a[2]), int(a[3]), a[4])
    elif a[0] == "--summary":
        summary(a[1], a[2:])
