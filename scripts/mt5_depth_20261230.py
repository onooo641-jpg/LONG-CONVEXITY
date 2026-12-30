"""Data probe (no results, no trades): how far back do the 1-minute prices go on the read-only MT5 login a firm publishes?
Windows runner: python scripts/mt5_depth_20261230.py <firm> <terminal64.exe>   (login read from the firm's page, never printed)"""
import datetime as dt
import sys
import time

import MetaTrader5 as mt5

from mt5_specs_20261226 import creds

UTC = dt.timezone.utc
WEEKS = [dt.datetime(y, m, 8, tzinfo=UTC) for y in range(2026, 2014, -1) for m in ((11, 6, 2) if y > 2022 else (6,))]


def week(name, z, tries):
    for _ in range(tries):
        x = mt5.copy_rates_range(name, mt5.TIMEFRAME_M1, z, z + dt.timedelta(days=7) - dt.timedelta(minutes=1))
        if x is not None and len(x) > 500:
            return len(x)
        time.sleep(3)
    return 0 if x is None else len(x)


def main(firm, exe):
    lo, pw, srv = creds(firm)
    for t in (180000, 90000):
        ok = mt5.initialize(exe, login=lo, password=pw, server=srv, timeout=t)
        print("connected:", ok, mt5.last_error())
        if ok:
            break
        mt5.shutdown()
        time.sleep(5)
    a = mt5.account_info()
    if a is None or a.login != lo:
        print("no account, stop")
        return
    sy = mt5.symbols_get()
    print(f"{len(sy)} symbols: " + ", ".join(sorted(s.name for s in sy)))
    print("most bars in a chart:", mt5.terminal_info().maxbars)
    want = [s.name for s in sy if any(k in (s.name + " " + (s.description or "")).upper() for k in ("OIL", "WTI", "BRENT", "EURUSD", "GBPUSD", "USDJPY", "TECH100"))]
    for n in want:
        mt5.symbol_select(n, True)
        s = mt5.symbol_info(n)
        print(f"{n} | {s.description} | contract {s.trade_contract_size} point {s.point} spread now {s.spread} | bid {s.bid} ask {s.ask}")
        got, bad = [], 0
        for i, z in enumerate(WEEKS):
            k = week(n, z, 10 if i < 2 else 5)
            got.append(f"{z:%Y-%m}:{k}")
            bad = bad + 1 if k < 500 else 0
            if bad >= 3:
                break
        print("   bars in one week:", " ".join(got), flush=True)
    mt5.shutdown()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
