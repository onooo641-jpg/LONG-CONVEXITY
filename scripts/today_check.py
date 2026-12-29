"""Where did today's opening-drive trade go? Same rule as the bot, on Yahoo minute bars (delayed). Prints a summary only, stores nothing.
python scripts/today_check.py <entry, 0 = unknown> <stop distance> <-1 sell / 1 buy / 0 = as the rule says>"""
import sys

import pandas as pd

import forward_cfd as F

if sys.argv[1] == "rows":                                                    # rows <first day> <price>: see newdays_20261229.py
    import runpy
    sys.argv = ["newdays_20261229.py", *sys.argv[2:]]
    runpy.run_path(__file__.replace("today_check", "newdays_20261229"), run_name="__main__")
    sys.exit()

E, S, D = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
D0 = D
for sym in ("^NDX", "NQ=F"):
    try:
        b = F.yahoo("1m", "1d" if sym == "^NDX" else "5d", sym)
    except Exception as e:
        print(sym, "no data:", type(e).__name__, e)
        continue
    c = {x.lower(): x for x in b.columns}
    if not isinstance(b.index, pd.DatetimeIndex):
        b = b.set_index(pd.to_datetime(b[c.get("ts") or c.get("timestamp") or c.get("time") or b.columns[0]], utc=True))
    b.index = (b.index if b.index.tz else b.index.tz_localize("UTC")).tz_convert("America/New_York")
    day = b[b.index.date == b.index[-1].date()]
    r = day.between_time("09:30", "15:59")
    o, h, lo, cl = (r[c[x]].astype(float) for x in ("open", "high", "low", "close"))
    k = r.index.strftime("%H:%M")
    if not (k >= "09:36").any() or not (k == "09:35").any():
        print(sym, "no 09:35 / 09:36 bar yet, last bar", b.index[-1])
        continue
    sig = r[k <= "09:35"]
    mv = cl[k == "09:35"].iloc[0] - o.iloc[0]
    rng = h[sig.index].max() - lo[sig.index].min()
    print(f"\n{sym} {r.index[0].date()} bars {k[0]} to {k[-1]} | 09:30-09:36 move {mv:+.1f} = {'buy' if mv > 0 else 'sell'}, clean {abs(mv) / rng:.2f}")
    D = D0 or (1 if mv > 0 else -1)
    a = r[k >= "09:36"]
    e = o[a.index[0]]
    print(f"  09:36 open {e:.2f} {f"(broker fill {E:.2f}, gap {e - E:+.2f})" if E else ""}; last bar {k[-1]} NY; distances below are from that open")
    adv, fav = (h[a.index] - e, e - lo[a.index]) if D < 0 else (e - lo[a.index], h[a.index] - e)
    for n, x, lim in (("stop", adv, S), ("target", fav, 8 * S)):
        t = x[x >= lim]
        print(f"  {n} {lim:.1f} points: " + (f"REACHED at {t.index[0]:%H:%M} NY" if len(t) else f"not reached, closest {x.max():.1f} at {x.idxmax():%H:%M} NY"))
    print(f"  now {D * (cl.iloc[-1] - e):+.1f} points for the trade")
