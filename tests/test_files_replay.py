"""The bot's $10K settings files must trade exactly like the simulator behind the tables (docs/PREREG_SAMEFIRM_20261229.md, amendment 2)."""
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.skipif(not (ROOT / "data" / "processed").exists(), reason="price data not here")
def test_files_trade_like_the_simulator():
    r = subprocess.run([sys.executable, "-m", "scripts.files_replay_20261229", "3"], cwd=ROOT, env=dict(os.environ, COSTLIM="1", OMP_NUM_THREADS="1"), capture_output=True, text=True, timeout=280)
    got = {m[0].strip(): int(m[1]) for m in re.findall(r"^(.+?)\s+different in (\d+) of", r.stdout, re.M)}
    assert len(got) == 12 and not any(got.values()), (got, r.stderr[-800:])
