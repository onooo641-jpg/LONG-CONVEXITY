"""A settings file named for an account size must carry that size (a $100K size on a $10K account trades 10 times too big)."""
import re

from scripts.cfd_presets import FIRMS, OUT


def test_size_and_magic():
    magic = {}
    for key in FIRMS:
        for f in OUT.glob(f"{key}_*.set"):
            rest = f.stem[len(key) + 1:]
            if rest not in ("challenge", "challenge_phase2", "funded"):
                continue
            t = dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
            m = re.search(r"(\d+)k$", key)
            assert float(t["InpAccountSize"]) == (int(m[1]) * 1000 if m else 100_000), f.name
            assert magic.setdefault(t["InpMagic"], key) == key, f.name
