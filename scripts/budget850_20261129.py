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
