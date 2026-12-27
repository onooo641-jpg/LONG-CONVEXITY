"""PASTPRICES (docs/PREREG_PASTPRICES_20261227.md): judge PAST_PRICES.txt from Jx's PC. Only the summary is printed; the file is not committed.
    uv run python -m scripts.past_prices <file>"""
import sys

import numpy as np
import pandas as pd

ROOT = __import__("pathlib").Path(__file__).resolve().parents[1]


def read(path):
    text = open(path, encoding="utf-8-sig").read().splitlines()
    head = next(x for x in text if x.startswith("day,")).split(",")
    rows = [x.split(",") for x in text if x[:2] == "20" and x.count(",") == len(head) - 1]
    f = pd.DataFrame(rows, columns=head)
    for c in head:
        if c not in ("day", "exit", "exit_ny"):
            f[c] = pd.to_numeric(f[c])
    f["day"] = f.day.str.replace(".", "-")
    return text[0], f.sort_values("day").reset_index(drop=True), text[-1] == "end=1"


def ours(days):
    """day -> (direction, R) of the same rule on our Nasdaq futures bars, else from the daily paper log"""
    from ict import data as D
    from scripts import forward_cfd as F
    b = D.load("1m")
    b = D.add_time_columns(b[b.ts >= pd.Timestamp(min(days), tz="UTC") - pd.Timedelta(days=60)].reset_index(drop=True))
    out = {}
    log = pd.read_csv(F.LOG)
    rows = F.trades(b, F.prior_median(F.rth_ranges(b)), set(days)) + log.to_dict("records")
    for r in rows:
        if r["rule"] == "OD575" and r["hold"] == "plain":
            out.setdefault(r["date"], (1 if r["side"] == "buy" else -1, r["R"]))
    return out


def judge(f, o):
    m = f[f.day.isin(o)]
    same = np.mean([o[d][0] == s for d, s in zip(m.day, m.dir)]) if len(m) else np.nan
    st = f[f.exit == "stop"]
    jump = st.jump.mean() if len(st) else 0.0
    c = {"days >= 25": len(f) >= 25, "median spread <= 4": f.spread.median() <= 4, "spread <= 6 on 90%": (f.spread <= 6).mean() >= 0.9,
         "jump at stop <= 2": jump <= 2, "same direction >= 85%": same >= 0.85}
    return c, same, jump, m


if __name__ == "__main__":
    head, f, whole = read(sys.argv[1])
    o = ours(list(f.day))
    c, same, jump, m = judge(f, o)
    print(head, "| complete" if whole else "| NOT complete")
    print(f"days {len(f)} ({f.day.min()} to {f.day.max()}) spread at entry median {f.spread.median():.2f} 90% {f.spread.quantile(.9):.2f} worst {f.spread.max():.2f}")
    print(f"days with a stretch of 20 minutes without ticks before the exit: {(f["empty"] > 0).sum()}")
    print(f"jump beyond the stop: mean {jump:.2f} worst {f.jump.max():.2f} points ({(f.exit == 'stop').sum()} stops)")
    mine = np.array([o[d][1] for d in m.day])
    print(f"shared days {len(m)}, same direction {same:.0%}; R sum there: FundingPips prices after spread {m.R.sum():+.1f}, ours before costs {mine.sum():+.1f}; same exit within 0.5R on {np.mean(abs(m.R - mine) < .5):.0%}")
    for k, v in c.items():
        print(("ok   " if v else "FAIL ") + k)
    print("PASS: 3 clean live trades are enough" if all(c.values()) else "NOT PASSED: 5 to 10 live trades as before")
