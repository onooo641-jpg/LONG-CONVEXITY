import dataclasses as dc

import pandas as pd

from backtest.recycle import Policy, recycle
import scripts.cryptostock_price_20261216 as P


def _trades(pnls, start="2024-01-02"):
    ts = pd.date_range(start, periods=len(pnls), freq="D", tz="UTC")
    return pd.DataFrame({"entry_ts": ts, "exit_ts": ts + pd.Timedelta(hours=1), "net_pnl": pnls, "contracts": 1,
                         "mae_usd": 0.0, "mfe_usd": 0.0, "trading_date": ts.date})


def test_review_days_delay_first_payout():
    r = P.prod(100_000, 0, None, .06, 1000.0, .80, instant=True)
    t = _trades([500.0] * 40)
    base = recycle(t, r, policy=Policy.IMMEDIATE)
    rev = recycle(t, dc.replace(r, payout_review_days=28.0), policy=Policy.IMMEDIATE)
    assert base["payouts"] > rev["payouts"] >= 1
    first = [e for e in rev["timeline"] if e["event"] == "payout"][0]
    assert (first["ts"] - t.exit_ts.iloc[0]).days >= 28
