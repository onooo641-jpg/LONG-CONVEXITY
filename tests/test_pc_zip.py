"""The PC download must hold exactly the current bot, scripts and settings."""
import zipfile

from scripts.build_pc_zip import FILES, OUT, content


def test_zip_is_current():
    with zipfile.ZipFile(OUT) as z:
        assert {n.split("/")[1] for n in z.namelist()} == {p.name for p in FILES}
        for p in FILES:
            assert z.read(f"OpeningDriveBot/{p.name}") == content(p), f"{p.name}: run scripts.build_pc_zip"
            if p.suffix in (".bat", ".ps1"):
                content(p).decode("ascii")          # Windows PowerShell 5.1 misreads other characters
