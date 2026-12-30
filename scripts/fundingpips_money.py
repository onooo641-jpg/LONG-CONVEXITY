"""When may the FundingPips $10K use the 1.4% file? Reads the money log Claude keeps from what Jx reports (type = fee or payout).
Rule: docs/PREREG_CFDFRISK_20261225.md, Addendum B: payouts minus fees at least four challenge fees ($308 at $77).
Extra $10K accounts (docs/PREREG_CFDLADDER_20261225.md, Addendum B): buy one when eight fees stay in the pot after paying for it, up to four open.
Re-buys (docs/PREREG_CFDONE_20261225.md): the 3% version while at least eight $77 fees ($616) ahead.
Growing (docs/PREREG_GROWNEXT_20261230.md, before: PREREG_CFDSTEP3_20261227.md): a year after the first fee, a failed account is replaced by the largest Audacity 2-Step account that costs at most a ninth of the money ahead.
uv run python -m scripts.fundingpips_money"""
import csv
import datetime as dt
from pathlib import Path

LOG = Path(__file__).parent.parent / "00_JX_START_HERE/fundingpips_money.csv"


def grow(rows, net, today):
    """the bigger account to buy if the running one fails, or nothing"""
    first = min((r["date"] for r in rows if r["type"] == "fee" and r.get("date")), default="")
    if not first or (today - dt.date.fromisoformat(first)).days < 365:
        return ""
    size = [f"${k}K (${p})" for k, p in ((25, 195), (50, 329), (100, 549)) if net >= 9 * p]
    return f". GROW: if the account fails, buy Audacity's 2-Step {size[-1]} instead (check the price and rules first; Claude makes its files)" if size else ""


def status(rows, today=None):
    today = today or dt.date.today()
    fee = [float(r["usd"]) for r in rows if r["type"] == "fee"]
    pay = [float(r["usd"]) for r in rows if r["type"] == "payout"]
    assert len(fee) + len(pay) == len(rows), "type must be fee or payout"
    if not fee:
        return "NOT STARTED: no FundingPips fee logged"
    net, need = sum(pay) - sum(fee), 4 * max(fee)
    if not pay:
        return f"BEFORE FIRST PAYOUT: {len(fee)} fee(s), ${sum(fee):,.0f} paid. Files: challenge, then funded"+ (". If this try fails, STOP: that was the $154 budget" if sum(fee) + .88 * min(fee) > 154.5 else "")
    if net >= 9 * max(fee):
        return (f"REMIND JX NOW: ${net:,.0f} ahead. Buy one more $10K if fewer than four are open (rule: at least ${9 * max(fee):,.0f} before buying). "
                "Optional: Jx wants one account for now. Running account: funded_once_300_ahead. "
                + (grow(rows, net, today)[2:] or "If it fails, re-buy the 3% daily-limit version ($111) and use the fundingpips3pct10k files"))
    if net < need:
        return f"AFTER FIRST PAYOUT: ${net:,.0f} ahead, ${need - net:,.0f} to go to ${need:,.0f}. File: funded_after_first_payout"
    return (f"REMIND JX NOW: ${net:,.0f} ahead (needed ${need:,.0f}). Load funded_once_300_ahead (Bi-Weekly: no 1% strike rule, official page)"
            + (". If the account fails, re-buy the 3% daily-limit version ($111) and use the fundingpips3pct10k files" if net >= 8 * min(fee) else ""))


if __name__ == "__main__":
    print(status(list(csv.DictReader(LOG.open()))))
