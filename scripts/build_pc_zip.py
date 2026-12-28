"""Downloads for the PC: OpeningDriveBot.zip (START.bat and all it needs) CheckPastPrices.zip (CHECK.bat) and CmcBot.zip (CMC Funded). uv run python -m scripts.build_pc_zip"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JX, OUT = ROOT / "00_JX_START_HERE", ROOT / "00_JX_START_HERE" / "OpeningDriveBot.zip"
FILES = [JX / "auto_pc" / n for n in ("START.bat", "setup.ps1", "night.ps1", "install.ps1")] \
    + [ROOT / "mt5" / n for n in ("OpeningDriveScaled.mq5", "PcProbe.mq5", "early_close_2026_27.csv")] \
    + [JX / "presets" / f"fundingpips10k_{n}.set" for n in ("challenge_budget154", "challenge_until_first_payout", "funded", "funded_after_first_payout", "funded_once_300_ahead")]
PAST_OUT = JX / "CheckPastPrices.zip"
PAST = [JX / "auto_pc" / n for n in ("CHECK.bat", "check.ps1", "setup.ps1", "night.ps1")] + [ROOT / "mt5" / "PastCheck.mq5"]
CMC_OUT = JX / "CmcBot.zip"
CMC = [JX / "cmc_pc" / n for n in ("START.bat", "start_cmc.ps1", "run_cmc.ps1", "bot.py")] + [JX / "auto_pc" / "night.ps1", ROOT / "mt5" / "early_close_2026_27.csv"]


def content(p):
    b = p.read_bytes()
    return b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n") if p.suffix in (".bat", ".ps1") else b


if __name__ == "__main__":
    for out, files in ((OUT, FILES), (PAST_OUT, PAST), (CMC_OUT, CMC)):
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for p in files:
                z.writestr(zipfile.ZipInfo(f"{out.stem}/{p.name}", (2026, 12, 26, 0, 0, 0)), content(p), zipfile.ZIP_DEFLATED)
        print(out.name, out.stat().st_size)
