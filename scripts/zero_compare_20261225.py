"""CFDZERO check 1: the from-scratch trades (scripts/zero_20261225.py) against the old engine's list and the US100 tick list.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.zero_compare_20261225"""
import numpy as np
import pandas as pd

import scripts.cfdproof_20261224 as P0  # noqa: F401  (same environment as the published runs)
import scripts.cfdlast_20261224 as T

z = pd.read_csv("data/cache/zero_trades.csv")
z["day"] = z.day.astype(str)
o = T.K.trades()[0]
o = pd.DataFrame(dict(day=o.day.astype(str), px=o.px, S=o.S, pts=o.pts))
m = z.merge(o, on="day")
print(f"new list {len(z)}, old list {len(o)}, shared days {len(m)}; days only in the old list since 2016: {len(set(o.day[o.day >= '2016']) - set(z.day))}, only in the new one to 30 Oct 2026: {len(set(z.day[(z.day >= '2016') & (z.day <= '2026-10-30')]) - set(o.day))}")
for q, a, b in (("2016-23", "2016", "2024"), ("2024-26", "2024", "2026-11")):
    x = m[(m.day >= a) & (m.day < b)]
    r, s = np.where(x.how == "stop", x.points / 1.066, x.points) / x.stop, x.pts / x.S
    same = np.sign(r) == np.sign(s)
    print(f"  {q}: {len(x)} days; stop distance within 1%: {np.mean(np.abs(x.stop / x.S - 1) < .01):.1%}; same winner/loser {same.mean():.1%}; average per trade before costs {r.mean():+.3f} (new) {s.mean():+.3f} (old); correlation {np.corrcoef(r, s)[0, 1]:.3f}")
t = pd.read_csv("data/public/cfdlever_us100_eaquote_path.csv")
t = t[(t.rule == "OD575") & (t.h2 == 0)]
x = z.merge(t, left_on="day", right_on="date")
print(f"  against the real US100 ticks 2024-26 (another price source): {len(x)} days, same side {np.mean(x.side == x.d):.1%}")
import scripts.cfdimprove_20261217 as CI  # noqa: E402
import scripts.cfdboost_20261218 as BO  # noqa: E402
c = BO._G.get("NQ")
if c is None:
    BO.setup()
    c = BO._G["NQ"]
e = pd.DataFrame([dict(day=str(v["day"])[:10], d=v["drive"]) for v in c["st"][("OD", 575)]])
x = z.merge(e, on="day")
print(f"  against the engine's own sides: {len(x)} days, same side {np.mean(x.side == x.d):.2%}")
x = z.merge(o, on="day")
print(f"  entry price, new minus old: average {np.mean((x.entry - x.px) / x.stop):+.4f} stops, largest {np.max(np.abs((x.entry - x.px) / x.stop)):.2f}")
