"""CFDSPECS (docs/PREREG_CFDSPECS_20261226.md). Windows runner: python scripts/mt5_specs_20261226.py <firm> <terminal64.exe>"""
import datetime as dt
import html
import re
import sys
import time
import urllib.request

import MetaTrader5 as mt5
import numpy as np
import pandas as pd

PAGE = {"audacity": ("https://audacity.capital/knowledge-center/general/", r"Account Number:\s*(\d+).{0,20}?Password:\s*(\S+).{0,20}?Server:\s*([\w-]+)"),
        "wsfunded": ("https://wsfunded.com/", r"Login:\s*(\d+)\s*Password:\s*(\S+)\s*Server:\s*([\w-]+)"),
        "brightfunded": ("https://help.brightfunded.com/en/articles/10855521-what-trading-platform-does-brightfunded-offer", r"demo/spread credentials:\s*Login:\s*(\d+)\s*Password:\s*(\S+)\s*Server:\s*([\w-]+)"),
        "blueberry": ("https://help.blueberryfunded.com/en/articles/17059938-do-you-offer-trial-accounts", r"Account:\s*(\d+)\s*Password:\s*(\S+)\s*Server:\s*([\w-]+)")}
UTC = dt.timezone.utc


def creds(firm):
    u, p = PAGE[firm]
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read().decode("utf8", "replace")
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style).*?</\1>", " ", r))))
    m = re.search(p, t)
    print("published login found:", bool(m), "| server", m.group(3) if m else None)
    return int(m.group(1)), m.group(2), m.group(3)


def spread(name, x):
    x = np.asarray(x, float)
    if len(x):
        print(f"  spread {name:22s} {len(x):7d} quotes/days | median {np.median(x):.2f} mean {x.mean():.2f} 90% {np.quantile(x, .9):.2f} worst {x.max():.2f}")


def main(firm, exe):
    lo, pw, srv = creds(firm)
    ok = mt5.initialize(exe, login=lo, password=pw, server=srv, timeout=180000)
    print("connected:", ok, mt5.last_error())
    if not ok:
        mt5.shutdown()
        time.sleep(5)
        print("second try:", mt5.initialize(exe, login=lo, password=pw, server=srv, timeout=90000), mt5.last_error())
    a = mt5.account_info()
    if a is None or a.login != lo:
        print("no account, stop")
        return
    print(f"account: currency {a.currency}, leverage 1:{a.leverage}, trading allowed {a.trade_allowed}, company {a.company}, server {a.server}")
    sy = [s for s in mt5.symbols_get() if re.search(r"(?i)nas|us100|ustec|tech100|ndx|us_?tech|nq", s.name + " " + s.description) and not re.search(r"(?i)equit|stock|share", s.path)]
    print(f"{len(mt5.symbols_get())} symbols; Nasdaq: {[s.name for s in sy]}")
    rows = []
    for s in sy:
        mt5.symbol_select(s.name, True)
        s = mt5.symbol_info(s.name)
        m = mt5.order_calc_margin(mt5.ORDER_TYPE_BUY, s.name, 1.0, s.ask or s.last or 1)
        print(f"  {s.name} | {s.description} | {s.path} | contract size {s.trade_contract_size} | lots {s.volume_min} step {s.volume_step} max {s.volume_max} limit {s.volume_limit} | tick {s.trade_tick_size} worth {s.trade_tick_value} | "
              f"stops level {s.trade_stops_level} freeze {s.trade_freeze_level} point {s.point} | bid {s.bid} ask {s.ask} | mode {s.trade_mode} exec {s.trade_exemode} calc {s.trade_calc_mode} | margin of 1 lot {m} "
              f"=> 1:{(s.ask * s.trade_contract_size / m) if m else float('nan'):.0f} | swap {s.swap_long}/{s.swap_short}")
        rows.append(s)
    h = mt5.history_deals_get(dt.datetime(2024, 1, 1, tzinfo=UTC), dt.datetime(2027, 1, 1, tzinfo=UTC)) or ()
    h = [d for d in h if d.symbol in {s.name for s in rows}]
    print("index trades in the test account's history:", len(h), [(d.symbol, d.volume, d.commission) for d in h[:6]])
    for s in rows:
        parts, err = [], None
        for w in range(13):                                             # week by week: one big request is refused
            z = dt.datetime(2026, 9, 28, tzinfo=UTC) + dt.timedelta(days=7 * w)
            for _ in range(8):
                x = mt5.copy_rates_range(s.name, mt5.TIMEFRAME_M1, z, z + dt.timedelta(days=7) - dt.timedelta(minutes=1))
                err = mt5.last_error()
                if x is not None and len(x) > 500:
                    parts.append(pd.DataFrame(x))
                    break
                time.sleep(4)
        if sum(map(len, parts)) < 5000:
            print(s.name, "bars:", [len(x) for x in parts], err, "ticks:", mt5.copy_ticks_from(s.name, dt.datetime(2026, 12, 23, tzinfo=UTC), 5, mt5.COPY_TICKS_ALL), mt5.last_error())
            continue
        b = pd.concat(parts, ignore_index=True)
        b["t"] = pd.to_datetime(b.time, unit="s")
        w = b[(b.t >= "2026-11-03") & (b.t.dt.weekday < 5)]
        v = (w.high - w.low).groupby(w.t.dt.hour * 60 + w.t.dt.minute).median().reindex(range(1440))
        jump = {h: v.reindex([(570 + 60 * h + k) % 1440 for k in range(5)]).mean() / v.reindex([(570 + 60 * h - k) % 1440 for k in range(1, 11)]).mean() for h in range(-12, 12)}
        top = sorted(jump, key=lambda h: -np.nan_to_num(jump[h]))[:3]                            # the New York open: 5-minute price range against the 10 minutes before
        off = top[0]
        print(f"{s.name}: bars {len(b)} from {b.t.iloc[0]} | server is New York {off:+d} h in winter; jump at the open x{jump[off]:.1f}, next best {[(h, round(float(jump[h]), 1)) for h in top[1:]]}")
        if jump[off] < 1.7:
            print("  no clear open, stop for this symbol")
            continue
        b["ny"] = b.t - pd.Timedelta(hours=round(off))
        late = b[(b.ny.dt.hour * 60 + b.ny.dt.minute).between(570, 955)]
        rng = late.groupby(late.ny.dt.date).agg(hi=("high", "max"), lo=("low", "min"), n=("high", "size"))
        rng = rng[rng.n > 200]
        med = (rng.hi - rng.lo).rolling(20, min_periods=20).median().shift(1)
        A, B, C, res = [], [], [], []
        for d in [x for x in rng.index if x >= dt.date(2026, 11, 3)]:
            z = dt.datetime.combine(d, dt.time(9, 30), UTC) + dt.timedelta(hours=round(off))
            k = mt5.copy_ticks_range(s.name, z, z + dt.timedelta(minutes=386), mt5.COPY_TICKS_ALL)
            if k is None or len(k) < 500:
                continue
            k = pd.DataFrame(k)[["time_msc", "bid", "ask"]]
            k = k[(k.bid > 0) & (k.ask > 0)]
            m = (k.time_msc - z.timestamp() * 1000) / 60000
            sp = k.ask - k.bid
            i = np.flatnonzero(m >= 6)
            if not len(i) or m.iloc[i[0]] > 6.5:
                continue
            A.append(sp.iloc[max(i[0] - 1, 0)])
            B += sp[(m >= 6) & (m < 11)].tolist()
            C += sp[(m >= 30) & (m < 385)].iloc[::20].tolist()
            e = k.iloc[:i[0]].bid
            mv, R0 = e.iloc[-1] - e.iloc[0], e.max() - e.min()
            if not np.isfinite(med.get(d, np.nan)) or mv == 0:
                continue
            sd, S = np.sign(mv), .125 * med[d]
            q = k.iloc[i[0]:]
            q = q[m.iloc[i[0]:] < 385]
            px = q.ask.iloc[0] if sd > 0 else q.bid.iloc[0]
            out = (q.bid - px if sd > 0 else px - q.ask).to_numpy()
            st, tg = np.flatnonzero(out <= -S), np.flatnonzero(out >= 8 * S)
            st, tg = st[0] if len(st) else 10 ** 9, tg[0] if len(tg) else 10 ** 9
            p = out[-1] if min(st, tg) == 10 ** 9 else out[st] if st < tg else 8 * S
            res.append((d, "buy" if sd > 0 else "sell", "clean" if abs(mv) >= .5 * R0 else "messy", px, S, p / S, (-S - out[st]) if st < tg else np.nan))
        spread("at 09:36:00", A)
        spread("09:36-09:41", B)
        spread("10:00-15:55", C)
        if res:
            t = pd.DataFrame(res, columns=["day", "side", "morning", "entry", "stop", "R", "slip"])
            print(f"  bot's trade on these ticks: {len(t)} days, sum {t.R.sum():+.1f}, average {t.R.mean():+.2f}, winners {np.mean(t.R > 0):.0%}; stops filled worse by, median {t.slip.median():.2f}, mean {t.slip.mean():.2f}, worst {t.slip.max():.2f} points; median stop {t.stop.median():.1f}")
            print(t.round(2).to_string(index=False))
    mt5.shutdown()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
