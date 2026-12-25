"""Jx's pages must show the same figures as the runs they come from (rebuild: uv run python -m scripts.jx_table_20261225)."""
from pathlib import Path

import scripts.jx_table_20261225 as T

J = Path(__file__).parent.parent / "00_JX_START_HERE"


def test_pages_match_run():
    t10, t100 = T.table(10), T.table(100)
    assert (len(t10), len(t100)) == (11, 13)
    assert T.md(t10) in (J / "1_DASHBOARD.md").read_text()
    p3 = (J / "3_ALL_FIRMS_ONE_ACCOUNT.md").read_text()
    assert T.md(t10) in p3 and T.md(t100) in p3
    csv = (J / "ALL_15_FIRMS.csv").read_text()
    for x in t10 + t100:
        assert x[0] in csv and x[3] in csv
