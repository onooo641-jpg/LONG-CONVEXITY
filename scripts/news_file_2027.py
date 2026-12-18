"""Write the FunderPro news-hold file for the MT5 EA (InpNewsFile, New York time, one "YYYY.MM.DD HH:MM" per line).

Events inside the hold window (entry 09:35 .. flat 15:55): ISM Manufacturing (1st business day, 10:00), ISM Services
(3rd business day, 10:00), FOMC decision (14:00). Business days skip NYSE holidays. FOMC dates come from the Fed's
calendar page (data/public/fomc_calendar.json, rendered 2026); Oct 26-27 is kept as a decision day (conservative).
"""
import datetime as dt
from pathlib import Path

HOL = {dt.date(2027, m, d) for m, d in [(1, 1), (1, 18), (2, 15), (3, 26), (5, 31), (6, 18), (7, 5), (9, 6), (11, 25), (12, 24)]}
FOMC = [(1, 27), (3, 17), (4, 28), (6, 9), (7, 28), (9, 15), (10, 27), (11, 17)]


def bdays(y, m):
    d = dt.date(y, m, 1)
    while d.month == m:
        if d.weekday() < 5 and d not in HOL:
            yield d
        d += dt.timedelta(days=1)


rows = []
for m in range(1, 13):
    b = list(bdays(2027, m))
    rows += [(b[0], "10:00", "ISM Manufacturing"), (b[2], "10:00", "ISM Services")]
rows += [(dt.date(2027, m, d), "14:00", "FOMC decision") for m, d in FOMC]
rows.sort()
Path("mt5/news_funderpro_2027.csv").write_text("".join(f"{d:%Y.%m.%d} {t}\n" for d, t, _ in rows))
for d, t, n in rows:
    print(f"{d:%Y.%m.%d} {t}  {n}")
print("lines", len(rows))
