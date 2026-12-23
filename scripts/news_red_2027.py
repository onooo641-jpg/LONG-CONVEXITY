"""Red USD news days for the EA's InpNewsFile (Blueberry, FXIFY): the CFDNEWS2 N2 list, 24 Dec 2026 to Dec 2027.

ISM Manufacturing/Services by business day; JOLTS, Conference Board and UMich are weekday estimates (the agencies move them);
FOMC decisions from the Fed's calendar plus minutes three weeks after each. uv run python -m scripts.news_red_2027
"""
import datetime as dt
from pathlib import Path

from scripts.cfdscale_20261217 import calendar_days
from scripts.news_file_2027 import FOMC, bdays

rows = {(d, "10:00") for d in calendar_days(2026, 2027) if d >= dt.date(2026, 12, 24)}
for m in range(1, 13):
    b = list(bdays(2027, m))
    rows |= {(b[0], "10:00"), (b[2], "10:00")}
for m, d in FOMC:
    x = dt.date(2027, m, d)
    rows |= {(x, "14:00"), (x + dt.timedelta(days=21), "14:00")}
rows = sorted(rows)
Path("mt5/news_red_2027.csv").write_text("".join(f"{d:%Y.%m.%d} {t}\n" for d, t in rows))
print(len(rows), rows[0], rows[-1])
