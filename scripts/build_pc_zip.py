"""One download for the PC: 00_JX_START_HERE/OpeningDriveBot.zip (START.bat and everything it needs). uv run python -m scripts.build_pc_zip"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JX, OUT = ROOT / "00_JX_START_HERE", ROOT / "00_JX_START_HERE" / "OpeningDriveBot.zip"
FILES = [JX / "auto_pc" / n for n in ("START.bat", "setup.ps1", "night.ps1", "install.ps1")] \
    + [ROOT / "mt5" / n for n in ("OpeningDriveScaled.mq5", "PcProbe.mq5", "early_close_2026_27.csv")] \
    + [JX / "presets" / f"fundingpips10k_{n}.set" for n in ("challenge_budget154", "funded", "funded_after_first_payout", "funded_once_300_ahead")]


def content(p):
    b = p.read_bytes()
    return b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n") if p.suffix in (".bat", ".ps1") else b


if __name__ == "__main__":
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for p in FILES:
            z.writestr(zipfile.ZipInfo(f"OpeningDriveBot/{p.name}", (2026, 12, 26, 0, 0, 0)), content(p), zipfile.ZIP_DEFLATED)
    print(OUT.name, OUT.stat().st_size)
