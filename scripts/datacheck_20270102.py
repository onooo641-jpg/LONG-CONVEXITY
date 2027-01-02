"""DATACHECK: is the NQ 1-minute price file complete and possible? uv run python scripts/datacheck_20270102.py"""
import pandas as pd
d = pd.read_parquet("data/processed/nq_1m.parquet")
print("rows", len(d), "| missing values", d[["open","high","low","close"]].isna().sum().to_dict(), "| high below open/close/low", int(((d.high < d.open) | (d.high < d.close) | (d.high < d.low)).sum()), "| low above open/close", int(((d.low > d.open) | (d.low > d.close)).sum()), "| double minutes", int(d.ts.duplicated().sum()))
