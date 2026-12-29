"""Fed decision and Fed minutes days for the EA's InpNewsFile on a funded FTMO account of the Standard type (docs/PREREG_EXTRAS_20261229.md).

FTMO bans any order, also a stop or target, from 2 minutes before to 2 minutes after its restricted events; for US100 only these two fall while the trade is open
(14:00 New York; the rest is out at 8:30). Decisions from the Fed's calendar, minutes three weeks after each. uv run python -m scripts.news_fed_2027
"""
import datetime as dt
from pathlib import Path

from scripts.news_file_2027 import FOMC

LAST = dt.date(2026, 12, 9)                                  # the decision before the first one of 2027: its minutes come on 30 December
days = sorted({d for x in [LAST] + [dt.date(2027, m, d) for m, d in FOMC] for d in (x, x + dt.timedelta(days=21)) if d > dt.date(2026, 12, 24)})


def main():
    Path("mt5/news_fed_2027.csv").write_text("".join(f"{d:%Y.%m.%d} 14:00\n" for d in days))
    print(len(days), *days)


if __name__ == "__main__":
    main()
