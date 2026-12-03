import pandas as pd
import pytest

from ict import data as D

if not (D.PROCESSED_DIR / "ideas_orders_NQ.parquet").exists():   # local-only file (gitignored); absent in CI
    pytest.skip("needs data/processed/ideas_orders_NQ.parquet", allow_module_level=True)

from scripts.stacking_830_20261201 import per_day, stop_after_loss


def frame(rows):
    t = pd.DataFrame(rows, columns=["trading_date", "entry_ts", "exit_ts", "net_pnl"])
    for c in ("entry_ts", "exit_ts"):
        t[c] = pd.to_datetime(t[c], utc=True)
    t["gross_pnl"], t["mae_usd"], t["mfe_usd"], t["contracts"], t["direction"] = t["net_pnl"], -100.0, 100.0, 5, 1
    return t


def test_trades_after_the_first_loser_of_a_day_are_dropped():
    t = frame([("2024-01-02", "2024-01-02 01:00", "2024-01-02 02:00", -900),
               ("2024-01-02", "2024-01-02 09:00", "2024-01-02 10:00", 1125),      # after a loss: dropped
               ("2024-01-03", "2024-01-03 01:00", "2024-01-03 02:00", 1125),
               ("2024-01-03", "2024-01-03 09:00", "2024-01-03 10:00", -900),      # first loser: kept
               ("2024-01-03", "2024-01-03 14:00", "2024-01-03 15:00", 1125)])     # dropped
    kept = stop_after_loss(t)
    assert list(kept["net_pnl"]) == [-900, 1125, -900]
    d = per_day(t)
    assert list(d["net_pnl"]) == [-900, 225]
