"""When may the FundingPips $10K use the 1.4% file? Reads the money log Claude keeps from what Jx reports (type = fee or payout).
Rule: docs/PREREG_CFDFRISK_20261225.md, Addendum B: payouts minus fees at least four challenge fees ($308 at $77).
uv run python -m scripts.fundingpips_money"""
import csv
from pathlib import Path

LOG = Path(__file__).parent.parent / "00_JX_START_HERE/fundingpips_money.csv"


def status(rows):
    fee = [float(r["usd"]) for r in rows if r["type"] == "fee"]
    pay = [float(r["usd"]) for r in rows if r["type"] == "payout"]
    assert len(fee) + len(pay) == len(rows), "type must be fee or payout"
    if not fee:
        return "NOT STARTED: no FundingPips fee logged"
    net, need = sum(pay) - sum(fee), 4 * max(fee)
    if not pay:
        return f"BEFORE FIRST PAYOUT: {len(fee)} fee(s), ${sum(fee):,.0f} paid. Files: challenge, then funded"
    if net < need:
        return f"AFTER FIRST PAYOUT: ${net:,.0f} ahead, ${need - net:,.0f} to go to ${need:,.0f}. File: funded_after_first_payout"
    return f"REMIND JX NOW: ${net:,.0f} ahead (needed ${need:,.0f}). Ask FundingPips about the 1% strike rule on Bi-Weekly; if no, load funded_once_300_ahead"


if __name__ == "__main__":
    print(status(list(csv.DictReader(LOG.open()))))
