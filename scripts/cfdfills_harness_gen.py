"""CFDFILLS Addendum D: write EaHarness_<tag>.mq5 + EaUnderTest_<tag>.mqh (copy of the EA with test input defaults).

  python -m scripts.cfdfills_harness_gen OUTDIR

Only input default values change (each replacement asserted) and the `#include <Trade/Trade.mqh>` line is dropped
(SimBroker.mqh supplies the trade class). The repo's EA file is not modified.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

EA = Path(__file__).resolve().parent.parent / "mt5" / "OpeningDriveScaled.mq5"
COMMON = dict(InpProgram='"harness"', InpMode="0", InpEntryHHMM="935", InpK="8.0", InpF="0.125", InpM="1.0",
              InpRiskPct="1.0", InpEvalRiskPct="0", InpIsFunded="true", InpMinHoldSec="0", InpMaxLev="0",
              InpCatStopMult="5.0", InpAccountSize="100000", InpFlatHHMM="1555", InpRangeDays="20",
              InpLateMinutes="3", InpMaxSpreadPts="1000.0", InpPriceToIndex="1.0", InpServerGmtOffsetMin="120",
              InpTradeEnabled="true", InpNewsFile='""', InpLinkOn="false",
              InpEarlyCloseFile='"early_close_test.csv"')
RUNS = {"us": dict(InpServerUsDst="true", InpServerEuDst="false", InpJournal='"journal_us.csv"'),
        "eu": dict(InpServerUsDst="false", InpServerEuDst="true", InpJournal='"journal_eu.csv"'),
        # first-minute hold (WSFunded, Funded Squad): OD590 H2, US-DST bars
        "h2": dict(InpServerUsDst="true", InpServerEuDst="false", InpJournal='"journal_h2.csv"', InpEntryHHMM="950",
                   InpMinHoldSec="60"),
        # v1.29: challenge that closes at the target (Finotive: 10%, 3 profitable days, 2% risk, 10x)
        "pass": dict(InpServerUsDst="true", InpServerEuDst="false", InpJournal='"journal_pass.csv"', InpIsFunded="false",
                     InpEvalRiskPct="2.0", InpPassPct="10.0", InpPassMinDays="3", InpMaxLev="10"),
        # v1.30: funded account that pauses at +3% until the payout
        "pause": dict(InpServerUsDst="true", InpServerEuDst="false", InpJournal='"journal_pause.csv"', InpRiskPct="0.9", InpPausePct="3.0", InpMaxLev="5"),
        # v1.31: no target exit inside the two news windows
        "nwait": dict(InpServerUsDst="true", InpServerEuDst="false", InpJournal='"journal_nwait.csv"', InpNewsWait="true"),
        # v1.32: only clean opening moves
        "clean": dict(InpServerUsDst="true", InpServerEuDst="false", InpJournal='"journal_clean.csv"', InpMinClean="0.5"),
        # v1.33: nothing counts as clean, so only the first morning of a cycle is traded, with the smallest size (v1.34: a payout is booked every 21 days)
        "clock": dict(InpServerUsDst="true", InpServerEuDst="false", InpJournal='"journal_clock.csv"', InpMinClean="1.01", InpClockLots="0.01"),
        # v1.35: challenge risk by balance band and cleanness (test numbers, every band different)
        "bands": dict(InpServerUsDst="true", InpServerEuDst="false", InpJournal='"journal_bands.csv"', InpIsFunded="false", InpEvalRiskPct="3.0", InpPassPct="10.0",
                      InpChalClean='"0.6/0.8/1.0/1.2"', InpChalMessy='"0/0.3/0.5/0.7"'),
        # v1.36: two accounts share the days; the harness plays the other one
        "pair": dict(InpServerUsDst="true", InpServerEuDst="false", InpJournal='"journal_pair.csv"', InpPairOn="true", InpPairRank="2", InpPairBoth="false"),
        # v1.37: the same, but two funded accounts both trade
        "pairb": dict(InpServerUsDst="true", InpServerEuDst="false", InpJournal='"journal_pairb.csv"', InpPairOn="true", InpPairRank="2", InpPairBoth="true")}
BARS = {"us": "us", "eu": "eu", "h2": "us", "pass": "us", "pause": "us", "nwait": "us", "clean": "us", "clock": "us", "bands": "us", "pair": "us", "pairb": "us"}


def main(outdir: str) -> None:
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    src = EA.read_text(encoding="utf-8")
    inc = "#include <Trade/Trade.mqh>"
    assert src.count(inc) == 1
    src = src.replace(inc, "// (Trade.mqh dropped: SimBroker.mqh supplies the trade class)")
    for tag, extra in RUNS.items():
        s = src
        for name, val in {**COMMON, **extra}.items():
            pat = re.compile(rf"^(input\s+\w+\s+{name}\s*=\s*)[^;]+;", re.M)
            s, n = pat.subn(lambda m: m.group(1) + val + ";", s)
            assert n == 1, (name, n)
        (out / f"EaUnderTest_{tag}.mqh").write_text(s, encoding="utf-8")
        (out / f"EaHarness_{tag}.mq5").write_text(
            {"pass": "#define H_PASS 0.075\n", "bands": "#define H_PASS 0.10\n", "pause": "#define H_PAUSE\n", "clock": "#define H_CLOCK\n", "pair": "#define H_PAIR\n", "pairb": "#define H_PAIR\n"}.get(tag, "") + f'#define BARS_FILE "us100dk_{BARS[tag]}_m1.csv"\n'
            f'#include "SimBroker.mqh"\n#include "EaUnderTest_{tag}.mqh"\n#include "HarnessMain.mqh"\n',
            encoding="utf-8")
        print(f"wrote EaHarness_{tag}.mq5 + EaUnderTest_{tag}.mqh")


if __name__ == "__main__":
    main(sys.argv[1])
