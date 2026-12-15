"""Free cost quote (no download) for TTRADES futures data: GC and CL one-minute bars, 2016-01..2026-11.

    DATABENTO_API_KEY=... uv run python scripts/databento_quote_ttrades.py
The key is read from the environment only. get_cost is free; nothing is bought.
"""
import os

import databento as db

client = db.Historical(os.environ["DATABENTO_API_KEY"])
total = 0.0
for sym in ("GC.v.0", "CL.v.0", "MGC.v.0", "MCL.v.0"):
    try:
        c = client.metadata.get_cost(dataset="GLBX.MDP3", symbols=[sym], stype_in="continuous", schema="ohlcv-1m",
                                     start="2016-01-01", end="2026-12-01")
        print(f"quote {sym} ohlcv-1m 2016-01..2026-11: ${c:.2f}", flush=True)
        if sym in ("GC.v.0", "CL.v.0"):
            total += c
    except Exception as e:  # noqa: BLE001
        print(f"quote {sym}: error {e}", flush=True)
print(f"TOTAL GC+CL: ${total:.2f}")
for name in ("get_balance", "get_billing"):
    print(f"{name} available: {hasattr(client.metadata, name)}")
