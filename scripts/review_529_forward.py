"""#529 forward paper test review (docs/PREREG_BATCH_WK2_20261128.md addendum 1), registered before 2026-12-01:
#522 = ret522 of data/radar/wick520_paper.parquet; #389 = data/radar/wick_paper.parquet minus coin-days in the #520 log.
PASS: 2026-12-01 -> 2027-01-26, >= 60 combined fills and mean >= 1.0%.

    uv run python -m scripts.review_529_forward | tee docs/jx_runs/review_529_forward_<YYYYMMDD>.txt
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
START, END = "2026-12-01", "2027-01-26"


def combined(w389: pd.DataFrame, w520: pd.DataFrame, start=START, end=END) -> pd.DataFrame:
    a = w520[(w520["day"] >= start) & (w520["day"] <= end)].copy()
    a = a[a["ret522"].notna()].assign(rule="522", r=lambda x: x["ret522"].astype(float))
    key520 = set(zip(w520["coin"], w520["day"]))
    b = w389[(w389["day"] >= start) & (w389["day"] <= end)].copy()
    b = b[[(c, d) not in key520 for c, d in zip(b["coin"], b["day"])]].assign(rule="389", r=lambda x: x["ret"].astype(float))
    return pd.concat([a[["coin", "day", "rule", "r", "size"]], b[["coin", "day", "rule", "r", "size"]]], ignore_index=True)


def main(radar=ROOT / "data" / "radar"):
    w389, w520 = pd.read_parquet(radar / "wick_paper.parquet"), pd.read_parquet(radar / "wick520_paper.parquet")
    f = combined(w389, w520)
    pending = int(((w520["day"] >= START) & (w520["day"] <= END) & w520["ret522"].isna()).sum())
    n, m = len(f), (f["r"].mean() if len(f) else float("nan"))
    print(f"#529 forward paper {START}..{END}: combined fills {n} (#522 {int((f['rule'] == '522').sum())}, #389 {int((f['rule'] == '389').sum())}); "
          f"#522 fills awaiting their next close {pending}")
    print(f"   mean net {m:+.2%}" if n else "   no fills yet")
    done = pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d") > END
    v = ("PASS" if n >= 60 and m >= 0.01 else "FAIL") if done else "not final (window still open)"
    print(f"VERDICT {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
