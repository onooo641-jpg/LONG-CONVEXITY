"""The PC downloads must hold exactly the current bot, scripts and settings."""
import zipfile

import pytest

from scripts.build_pc_zip import CMC, CMC_OUT, FILES, OUT, PAST, PAST_OUT, content


@pytest.mark.parametrize("out,files", [(OUT, FILES), (PAST_OUT, PAST), (CMC_OUT, CMC)])
def test_zip_is_current(out, files):
    with zipfile.ZipFile(out) as z:
        assert {n.split("/")[1] for n in z.namelist()} == {p.name for p in files}
        for p in files:
            assert z.read(f"{out.stem}/{p.name}") == content(p), f"{p.name}: run scripts.build_pc_zip"
            if p.suffix in (".bat", ".ps1"):
                content(p).decode("ascii")          # Windows PowerShell 5.1 misreads other characters
