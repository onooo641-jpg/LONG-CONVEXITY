"""Is a given starting budget enough for one Topstep 50K (Consistency path, real-time loss-limit model)?
Share of the 118 monthly starts 2016-01..2025-10 whose deepest cumulative loss stays within the budget (same engine as the pre-live audit).

    uv run python -m scripts.budget850_20261129 | tee docs/jx_runs/budget850_20261129.txt
"""
import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):
    import scripts.audit_pre_live_20261126 as A

rules, risk, dll = A.PRODUCTS["Topstep 50K Consistency path"]
d = A.starts(A.prep(A.T, dll), rules)
print("Topstep 50K Consistency path, 118 monthly starts 2016-01..2025-10 (real-time loss-limit model, $900 risk)")
for b in (850, 1000, 1500, 2000, 2800, 3900):
    ok = (d.worst >= -b)
    print(f"   budget ${b:>5,}: enough for {ok.mean():.0%} of starts")
rec = d.iloc[84:]  # starts from 2023-01
print(f"   starts 2023-01..2025-10 only ({len(rec)}): budget $850 enough for {(rec.worst >= -850).mean():.0%}; "
      f"deepest loss median ${rec.worst.median():,.0f}, worst ${rec.worst.min():,.0f}")

# How long $850 lasts (added 2026-11-29): per start, days until cumulative net first reaches -$850, and whether a payout came first.
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

t = A.prep(A.T, dll)
entry = pd.DatetimeIndex(t["entry_ts"])
hit_days, pay_first = [], []
s0 = pd.Timestamp("2016-01-01", tz=entry.tz)
while s0 <= pd.Timestamp("2025-10-01", tz=entry.tz):
    ch = t[entry >= s0].reset_index(drop=True)
    tl = pd.DataFrame(A.recycle(ch, rules, policy=A.pol(rules))["timeline"])
    t0 = ch["entry_ts"].iloc[0]
    hit = tl[tl["net"] <= -850]
    pay = tl[tl.event == "payout"]
    first_pay = pd.to_datetime(pay["ts"].iloc[0]) if len(pay) else None
    first_hit = pd.to_datetime(hit["ts"].iloc[0]) if len(hit) else None
    if first_hit is not None:
        hit_days.append((first_hit - t0).days)
    pay_first.append(first_pay is not None and (first_hit is None or first_pay < first_hit))
    s0 += pd.DateOffset(months=1)
h = np.array(hit_days)
print("\nHow long $850 lasts (same 118 starts)")
print(f"   payout before $850 is spent: {np.mean(pay_first):.0%} of starts")
print(f"   starts that reach -$850: {len(h)}; days until then: median {np.median(h):.0f}, 1 in 4 sooner than {np.percentile(h, 25):.0f}, "
      f"fastest {h.min()}")
