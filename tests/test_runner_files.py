"""Blueberry Flex $10K challenge: the settings file says InpK 50. That must trade like "no target before the pass price" in the simulator (docs/PREREG_RUNNER_20261230.md)."""
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "00_JX_START_HERE" / "presets"


def test_only_the_flex_challenge_runs_on():
    for f in P.glob("*.set"):
        k = re.search(r"^InpK=([\d.]+)", f.read_text("utf-16"), re.M)[1]
        assert float(k) == (50 if f.name == "blueberry_flex10k_challenge.set" else 8), f.name


@pytest.mark.skipif(not (ROOT / "data" / "processed").exists() or not list((ROOT / "data" / "raw").glob("NQ_v_0_1m_*.parquet")), reason="price data not here")
def test_target_50_is_no_target():
    r = subprocess.run([sys.executable, "-W", "ignore", "-m", "scripts.runner_20261230", "file"], cwd=ROOT, env=dict(os.environ, COSTLIM="1", OMP_NUM_THREADS="1"), capture_output=True, text=True, timeout=280)
    m = re.search(r"target 50 against none: (\d+) of (\d+) histories differ; target 8 against none: (\d+)", r.stdout)
    assert m and int(m[1]) == 0 and int(m[2]) >= 100 and int(m[3]) > 0, (r.stdout[-400:], r.stderr[-800:])      # the last one: the test can fail
