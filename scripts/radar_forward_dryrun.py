"""Dry run of the forward paper-test radar jobs (N10/N10b, N10c, N13-N19) with an earlier start date, into a scratch folder.

Purpose (docs/REEVALUATION_20261129.md step 1): prove before 2026-12-01 that the jobs which decide #529's go-live produce fills and no
errors. Writes data/public/radar_dryrun_summary.json; never touches data/radar (the real forward logs).

    python scripts/radar_forward_dryrun.py --start 2026-11-15
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import radar as R  # noqa: E402
import radar_nonprop as rn  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2026-11-15")
    a = ap.parse_args()
    rn.WICK_START = a.start
    out = Path(tempfile.mkdtemp(prefix="radar_dry_"))
    rows, health = [], {}
    jobs = {"N10/N11": lambda: rn.n10_n11_hyperliquid(R.fetch, R.TODAY, rows, health, out),
            "N10c": lambda: rn.n10c_minute_check(R.fetch, R.TODAY, rows, health, out),
            "N13": lambda: rn.n13_aster_new(R.fetch, R.TODAY, rows, health, out),
            "N14": lambda: rn.n14_hourly_cascade(R.fetch, R.TODAY, rows, health, out),
            "N15": lambda: rn.n15_paradex_wick(R.fetch, R.TODAY, rows, health, out),
            "N17": lambda: rn.n17_new_listing_hourly(R.fetch, R.TODAY, rows, health, out),
            "N18": lambda: rn.n18_529_other_venues(R.fetch, R.TODAY, rows, health, out),
            "N19": lambda: rn.n19_luno_529(R.fetch, R.TODAY, rows, health, out)}
    errors = {}
    for name, fn in jobs.items():
        try:
            fn()
            print(f"{name}: ok", flush=True)
        except Exception as e:  # noqa: BLE001
            errors[name] = f"{type(e).__name__}: {str(e)[:200]}"
            print(f"{name}: ERROR {errors[name]}", flush=True)
    files = {}
    for f in sorted(out.glob("*.parquet")):
        d = pd.read_parquet(f)
        files[f.name] = {"rows": len(d), "columns": list(map(str, d.columns))[:12],
                         "venues": d["venue"].value_counts().to_dict() if "venue" in d else None}
    res = {"start": a.start, "today": R.TODAY, "health": {k: str(v) for k, v in health.items()}, "errors": errors, "files": files}
    p = R.ROOT / "data" / "public" / "radar_dryrun_summary.json"
    p.write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps(res, indent=1, default=str))


if __name__ == "__main__":
    main()
