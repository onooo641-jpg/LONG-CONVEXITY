"""Jx's pages must show the same 57%-edge figures as the run they come from."""
import csv
from pathlib import Path

ROOT = Path(__file__).parent.parent
J = ROOT / "00_JX_START_HERE"


def test_pages_match_run():
    run = [[x.strip() for x in l.split("|")] for l in (ROOT / "docs/jx_runs/cfdall66_20261224.txt").read_text().splitlines()]
    run = {r[0].replace(" (waiting)", ""): r[2] for r in run if len(r) == 7 and r[1][0].isdigit()}
    assert len(run) == 13
    table = list(csv.DictReader(open(J / "ALL_15_FIRMS.csv")))
    shown = {r["Account"].replace("$", ""): r["Profit per year at 57% of the edge (use this)"] for r in table}
    for name, v in run.items():
        assert shown[name] == v
        r = f"${round(float(v.replace(',', '')), -2):,.0f}"
        for page in ("1_DASHBOARD.md", "3_ALL_FIRMS_ONE_ACCOUNT.md"):
            assert f"| {name} | **{r}** |" in (J / page).read_text(), (page, name)
