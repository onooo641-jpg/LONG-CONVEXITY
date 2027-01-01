"""Jx's firm tables (page 1, page 3 and ALL_15_FIRMS.csv) from the official-rules runs. uv run python -m scripts.jx_table_20261225"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
J, RUN = ROOT / "00_JX_START_HERE", ROOT / "docs/jx_runs"
INFO = {"FundingPips Flex": ("FundingPips 1-Step Flex", "Ready", "$666", "$77"), "Venus 1-Step": ("Venus 1-Step", "⚠ not counted: no proof it pays", "$450", ""), "Finotive 1-Phase Pro": ("Finotive 1-Phase Pro", "Ready (some payouts cut to 10%)", "$914", ""),
        "Finotive 1-Phase": ("Finotive 1-Phase", "Ready (some payouts cut to 10%)", "$650", "$110"), "Blueberry Prime": ("Blueberry Prime 2-Step", "Ready", "$812", "$112"), "WSFunded Ultra": ("WSFunded Ultra", "Ready (some payouts refused)", "$529", "$79"),
        "FXIFY Pay Later 200K": ("FXIFY Pay Later", "Ready", "$5 + $1,029 at the pass", "$5 + $79 at the pass"), "BrightFunded": ("BrightFunded Bright", "Ready", "$525", "$96"), "Blueberry Flex": ("Blueberry Flex 1-Step", "Ready", "$835", "$155"),
        "FTMO Swing": ("FTMO 2-Step Swing", "Ready", "$594", "$98"), "CMC Direct": ("CMC Direct", "Passed (bot built, check it on a CMC login first)", "$549", "$149"), "AIFO 2-Step": ("AIFO 2-Step", "Waiting: commission", "$449", "$79"),
        "Audacity Ability One": ("Audacity Ability One", "Ready", "$549", ""), "Audacity 2-Step": ("Audacity Ability Challenge 2-Step", "Ready", "", "$79")}
SMALL = {"CMC Direct": ("CMC Direct, after the first payout Classic", "$149, later $99, then $134"),                                    # another plan at $10K than at $100K (SAMEFIRM and EXTRAS, 29 Dec)
         "FTMO Swing": ("FTMO 2-Step Swing in pounds (£10,000), later Standard", "$98 (€89)"), "Blueberry Flex": ("Blueberry Flex 1-Step, later Prime", "$155, later $112"), "Finotive 1-Phase": ("Finotive 1-Phase, later at 20x", "$110")}
FUT = [("Lucid Flex 50K", "$80 with code ($115 list)", "5,938", "1,513", "74 / 244", "1,615", "1,762 / 3,053", "2,522"), ("Elevate X Standard 50K", "$29 a month + $53 at the pass", "4,017", "1,032", "131 / 381", "1,746", "3,126 / 5,196", "3,182"),
       ("TTP Prime 50K", "$99", "3,886", "-165", "97 / 306", "1,164", "2,091 / 3,531", "2,099"), ("Topstep 50K (only if you joined Topstep before 15 Dec)", "$49 a month + $149 at the pass", "3,549", "-113", "111 / 341", "1,660", "3,058 / 4,775", "3,320")]
PAT = re.compile(r"([\d,-]+)/yr \| first money day\s+(\d+) \(10/25/75/90%: (\d+)/\d+/\d+/(\d+)\).*first payout\s+(\d+) \| own cash\s+(\d+) /\s+(\d+) \| year 1\s+([\d,-]+) /.*red\s+([\d.]+)% \| fees/yr\s+([\d,]+)")


def rows():
    o = {}
    for l in (RUN / "firms_table_20261225.txt").read_text().splitlines():
        x = [y.strip() for y in l.split("|", 4)]
        if len(x) == 5 and x[2] == "slow" and x[3] == "now":
            o[(x[0], x[1])] = PAT.search(x[4]).groups()
    for l in (RUN / "cfddays_strict_20261225.txt").read_text().splitlines():
        if l.startswith("FundingPips 10K slow"):
            o[("FundingPips Flex 10K", l.split()[3])] = PAT.search(l).groups()
    for l in (RUN / "firms10k_costlim_20261226.txt").read_text().splitlines():   # CFDHIDDEN: the trade's own cost counts toward the loss limits
        x = [y.strip() for y in l.split("|", 4)]
        assert (x[0], x[1]) in o, x[:2]
        o[(x[0], x[1])] = PAT.search(x[4]).groups()
    for l in (RUN / "firms_limits_20261226.txt").read_text().splitlines():      # CFDHIDDEN addendum 3: $100K with the same fix, and the 1% limits at FXIFY and Blueberry Flex
        x = [y.strip() for y in l.split("|", 4)]
        assert (x[0], x[1]) in o, x[:2]
        o[(x[0], x[1])] = PAT.search(x[4]).groups()
    for l in (RUN / "audacity_com_20261226.txt").read_text().splitlines():      # CFDSPECS: contract size 10, so $10 a lot = 1 point
        x = [y.strip() for y in l.split("|", 4)]
        if "no commission" not in x[0]:
            assert (x[0], x[1]) in o, x[:2]
            o[(x[0], x[1])] = PAT.search(x[4]).groups()
    for l in (RUN / "cmcfee_20261227.txt").read_text().splitlines():            # CMCBOT: CMC pays the fee back at the pass; smallest request $62.50 of profit
        x = [y.strip() for y in l.split("|", 4)]
        if x[2:4] == ["slow", "now"]:
            assert (x[0], x[1]) in o, x[:2]
            o[(x[0], x[1])] = PAT.search(x[4]).groups()
    for f in ("wsfunded100k_nopause_20261229.txt", "firms10k_20261229.txt", "extras_table_20261229.txt", "sparedays_table_20261229.txt", "ftmo100k_open_20261229.txt", "runner_table_20261230.txt", "plan_c_table_20270101.txt"):    # 1 Jan: FundingPips with 1.55% once $308 ahead; 29 Dec: no pause at WSFunded; every $10K account as in its settings files, free growth, Audacity 2-Step, CMC Direct then Classic, plan C; EXTRAS: stronger later accounts at FTMO, CMC, Finotive, Blueberry Flex, and FTMO's real opening time
        for l in (RUN / f).read_text().splitlines():
            x = [y.strip() for y in l.split("|", 4)]
            if x[2:4] == ["slow", "now"]:
                assert (x[0], x[1]) in o or "2-Step 10K" in x[0], x[:2]
                o[(x[0], x[1])] = PAT.search(x[4]).groups()
    return o


def table(size):
    r, out = rows(), []
    n = lambda s: float(s.replace(",", ""))
    for k, (name, st, big, small) in INFO.items():
        key, price = (k, big) if size == 100 else (k + " 10K", small)
        if not price:
            continue
        if size == 10 and k in SMALL:
            name, price = SMALL[k]
        a, b = r[(key, "16-23")], r[(key, "24-26")]
        if key == "AIFO 2-Step 10K":
            st = "⚠ check the commission first: up to $5 a lot is fine"      # AIFOCOST
        lab = f"{name} ${'200' if '200K' in k and size == 100 else size}K"
        two = lambda i: f"{n(a[i]):,.0f} / {n(b[i]):,.0f}"
        roi = lambda x: f"{100 * n(x[0]) / n(x[9]):,.0f}"
        out.append([lab, st, price, two(0), two(1), two(3), two(4), two(5), two(6), two(7), f"{a[8]} / {b[8]}", two(9), f"{roi(a)} / {roi(b)}"])
    return sorted(out, key=lambda x: (x[1].startswith("Waiting"), x[1] != "Ready", -sum(n(y) for y in x[3].split(" / "))))


HEAD = ["Account", "Status", "Price", "Profit a year", "Days to first money, typical", "Slow case (1 in 10)", "First payout", "Own cash, typical", "Own cash, bad case (1 in 20)", "First year, typical", "Down after year 1, %", "All fees a year", "Profit ÷ fees, %"]


def md(t):
    usd = lambda c: " / ".join(("-$" + y[1:]) if y.startswith("-") else "$" + y for y in c.split(" / "))
    f = lambda x: [x[0], x[1], x[2], "**" + usd(x[3]) + "**", *x[4:6], *map(usd, x[6:10]), x[10], usd(x[11]), x[12]]
    return "\n".join(["| " + " | ".join(HEAD) + " |", "|" + "---|" * len(HEAD)] + ["| " + " | ".join(f(x)) + " |" for x in t])


def put(page, tag, text):
    p = J / page
    s = p.read_text()
    a, b = f"<!-- {tag} -->\n", f"<!-- end {tag} -->"
    assert s.count(a) == 1 and s.count(b) == 1, (page, tag)
    p.write_text(s[:s.index(a) + len(a)] + text + "\n" + s[s.index(b):])


def main():
    t10, t100 = table(10), table(100)
    with open(J / "ALL_15_FIRMS.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Type"] + [h + (", 2016-23 / 2024-26" if i > 2 else "") for i, h in enumerate(HEAD)])
        w.writerows([["CFD"] + x for x in t10 + t100])
        w.writerows([["Futures (Z), full edge", n, "Only if you joined before 15 Dec 2026" if n.startswith("Topstep") else "Passes", pr, f"{b} / {a}", "- / " + d.split(" / ")[0], "- / " + d.split(" / ")[1], "- / " + fp, "- / " + c.split(" / ")[0], "- / " + c.split(" / ")[1], "-", "-", "- / " + fee, f"- / {100 * float(a.replace(',', '')) / float(fee.replace(',', '')):.0f}"]
                     for n, pr, a, b, d, fp, c, fee in FUT])
    put("1_DASHBOARD.md", "table 10K", md(t10))
    put("3_ALL_FIRMS_ONE_ACCOUNT.md", "table 10K", md(t10))
    put("3_ALL_FIRMS_ONE_ACCOUNT.md", "table 100K", md(t100))
    print(md(t10), "\n\n" + md(t100))


if __name__ == "__main__":
    main()
