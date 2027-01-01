"""A settings file named for an account size must carry that size (a $100K size on a $10K account trades 10 times too big)."""
import re

from scripts.cfd_presets import FIRMS, OUT


def test_size_and_magic():
    magic = {}
    for key in FIRMS:
        for f in OUT.glob(f"{key}_*.set"):
            rest = f.stem[len(key) + 1:]
            if rest not in ("challenge", "challenge_budget154", "challenge_until_first_payout", "challenge_phase2", "funded", "funded_after_first_payout", "funded_once_300_ahead", "funded_once_1264_ahead", "funded_once_392_ahead", "funded_once_632_ahead"):
                continue
            t = dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
            m = re.search(r"(\d+)k$", key)
            assert float(t["InpAccountSize"]) == (int(m[1]) * 1000 if m else 100_000), f.name
            assert magic.setdefault(t["InpMagic"], key) == key, f.name


def test_after_payout_files():
    """CFDTIER: the second funded file differs from the first only in name, risk and size cap, and stays inside the margin tiers."""
    from scripts.cfd_presets import RISK2, STAGE2
    read = lambda f: dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    for key, lev in STAGE2.items():
        a, b = read(OUT / f"{key}_funded.set"), read(OUT / f"{key}_funded_after_first_payout.set")
        assert {k for k in a if a[k] != b[k]} == {"InpProgram", "InpRiskPct"} | ({"InpMaxLev"} if a["InpMaxLev"] != b["InpMaxLev"] else set()), key
        assert float(b["InpRiskPct"]) == RISK2[key] and float(b["InpMaxLev"]) == lev
        size, lots, margin, lo = float(b["InpAccountSize"]), lev * float(b["InpAccountSize"]) / (20 * 29919), 0., 0.
        for hi, v in ((.05, 50), (.10, 30), (.15, 25), (.25, 20), (.50, 10), (1e9, 5)):
            margin += max(0., min(lots, hi) - lo) * 20 * 29919 / v
            lo = hi
        assert margin <= size * 2 / 3, (key, margin)


def test_no_comma_in_the_label():
    """The bot's journal is comma-separated and starts with this label: a comma shifts the columns, and the PC could sleep during a trade."""
    for f in OUT.glob("*.set"):
        t = dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
        assert "," not in t["InpProgram"], f.name


def test_budget_file():
    """CFD154: the $154-budget challenge file differs from the plan's only in name and risk (1.4%)."""
    read = lambda f: dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    a, b = read(OUT / "fundingpips10k_challenge.set"), read(OUT / "fundingpips10k_challenge_budget154.set")
    assert {k for k in a if a[k] != b[k]} == {"InpProgram", "InpEvalRiskPct"} and a.keys() == b.keys()
    assert (b["InpEvalRiskPct"], b["InpIsFunded"]) == ("1.4", "false")
    c = read(OUT / "fundingpips10k_challenge_until_first_payout.set")      # FPCHANCE: the same, on clean mornings only
    assert {k for k in b if b[k] != c[k]} == {"InpProgram", "InpChalClean", "InpChalMessy"} and b.keys() == c.keys()
    assert (c["InpChalClean"], c["InpChalMessy"]) == ("1.4/1.4/1.4/1.4", "0/0/0/0") and "," not in c["InpProgram"]


def test_ahead_file():
    """CFDFRISK: the $300-ahead file differs from the after-first-payout file only in name and risk."""
    from scripts.cfd_presets import AHEAD, AT
    read = lambda f: dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    for key, risk in AHEAD.items():
        a, b = read(OUT / f"{key}_funded_after_first_payout.set"), read(OUT / f"{key}_funded_once_{AT[key]}_ahead.set")
        assert {k for k in a if a[k] != b[k]} == {"InpProgram", "InpRiskPct"}, key
        assert float(b["InpRiskPct"]) == risk


def test_three_percent_files():
    """CFDONE, CFDMORE: the 3%-limit $10K files: tested risks, and one stop with bad slippage (1.2x) stays inside the 3% daily limit."""
    read = lambda f: dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    c, f = (read(OUT / f"fundingpips3pct10k_{x}.set") for x in ("challenge", "funded"))
    assert (c["InpEvalRiskPct"], c["InpMaxLev"], c["InpPassPct"], c["InpIsFunded"]) == ("2.4", "13.3", "12.0", "false")
    assert (f["InpRiskPct"], f["InpMaxLev"], f["InpPausePct"], f["InpIsFunded"]) == ("2.4", "15.0", "12.0", "true")
    assert 1.2 * float(f["InpRiskPct"]) < 3 and 1.2 * float(c["InpEvalRiskPct"]) < 3


def test_small_step_files():
    """NEXTBIG: the $25K bought from payouts: risks, clean mornings only and the pause as simulated; inside the 3% daily limit and the lot tiers."""
    read = lambda f: dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    c, f = (read(OUT / f"fundingpips3pct25k_{x}.set") for x in ("challenge", "funded"))
    assert (c["InpChalClean"], c["InpChalMessy"], c["InpEvalRiskPct"], c["InpMaxLev"], c["InpPassPct"], c["InpIsFunded"], c["InpAccountSize"]) == ("2.4/2.4/2.4/2.4", "0/0/0/0", "2.4", "13.3", "12.0", "false", "25000.0")
    assert (f["InpRiskPct"], f["InpMaxLev"], f["InpPausePct"], f["InpMinClean"], f["InpIsFunded"], f["InpAccountSize"]) == ("2.4", "10.0", "3.0", "0.5", "true", "25000.0")
    assert 1.2 * float(f["InpRiskPct"]) < 3
    from scripts.cfd_presets import STAGE2
    assert float(f["InpMaxLev"]) == STAGE2["fundingpips25k"]                 # the tier check of test_after_payout_files covers this size


def test_fundingpips_10k_speed_and_news_wait():
    """CFDRULES2: $10K challenge 1.7% inside the margin tiers, pause at 3%; the news wait only on funded files, and only where profit in a window is deducted."""
    read = lambda f: dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    c = read(OUT / "fundingpips10k_challenge.set")
    assert (c["InpEvalRiskPct"], c["InpMaxLev"], c["InpPassPct"]) == ("1.7", "15.8", "12.0")
    for f in OUT.glob("*.set"):
        t = read(f)
        assert (t["InpNewsWait"] == "true") == (f.name.startswith(("fundingpips", "wsfunded", "brightfunded")) and t["InpIsFunded"] == "true"), f.name
        if f.name.startswith("fundingpips10k_funded"):
            assert t["InpPausePct"] == "3.0", f.name


def test_firms_changed_by_cfdrules3():
    """WSFunded stays under its 2.5% limit per trade idea; BrightFunded risks less until the first payout."""
    read = lambda f: dict(x.split("=", 1) for x in (OUT / f).read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    for k in ("wsfunded", "wsfunded10k"):
        assert read(f"{k}_challenge.set")["InpEvalRiskPct"] == read(f"{k}_challenge_phase2.set")["InpEvalRiskPct"] == "2.4"
        assert read(f"{k}_funded.set")["InpPausePct"] == "0.0"      # 29 Dec: 4 trading days a payout, a paused bot would never get them
    a, b = read("brightfunded_funded.set"), read("brightfunded_funded_after_first_payout.set")
    assert {x for x in a if a[x] != b[x]} == {"InpProgram", "InpRiskPct"}
    assert (a["InpRiskPct"], b["InpRiskPct"], read("brightfunded_challenge.set")["InpEvalRiskPct"]) == ("1.40625", "1.875", "1.95")
    c = read("fundingpips5k_challenge.set")
    assert (c["InpEvalRiskPct"], read("fundingpips5k_funded.set")["InpPausePct"]) == ("1.5", "5.0")


def test_ftmo10k_phase_sizes():
    """CFDDAYS: 1.3% in phase 1, 1.0% in phase 2; a 20% worse stop stays inside FTMO's 5% daily limit."""
    read = lambda f: dict(x.split("=", 1) for x in (OUT / f).read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    a, b = read("ftmo10k_challenge.set"), read("ftmo10k_challenge_phase2.set")
    assert (a["InpEvalRiskPct"], b["InpEvalRiskPct"], a["InpPassPct"], b["InpPassPct"]) == ("1.3", "1.0", "10.0", "5.0")


def test_challenge_risk_by_band():
    """CFDSTATE: on in the FTMO and AIFO $10K challenge files, as tested, and in FundingPips' file until the first payout (FPCHANCE); never more risk in a lower band; a 20% worse stop stays inside the 5% daily limit."""
    import json
    read = lambda f: dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    for f in OUT.glob("*.set"):
        t = read(f)
        assert (t["InpChalClean"] != "") == (t["InpChalMessy"] != "") == f.name.startswith(("ftmo10k_challenge", "aifo10k_challenge", "fundingpips10k_challenge_until", "fundingpips3pct25k_challenge", "ftmo10k_funded_until")), f.name
    lines = (OUT.parents[1] / "docs/jx_runs/cfdstate_s1_20261225.txt").read_text().splitlines()
    todo = [(tab, k + e, lev) for firm, k, lev in (("FTMO", "ftmo10k_challenge", "6.0"), ("AIFO", "aifo10k_challenge", "20.0"))
            for tab, e in zip(json.loads(next(x for x in lines if "PICK|" + firm in x).split("|")[2]), (".set", "_phase2.set"))]
    todo = [([min(x * 1.15, .024) for x in tab] if f.startswith("ftmo") else tab, f, lev) for tab, f, lev in todo]      # CFDEQUAL: FTMO x 1.15, at most 2.4%
    for tab, f, lev in todo:
        t = read(OUT / f)
        got = [float(x) for k in ("InpChalClean", "InpChalMessy") for x in t[k].split("/")]
        assert [round(x * 100, 6) for x in tab] == got, f
        assert got[:4] == sorted(got[:4]) and got[4:] == sorted(got[4:]) and 1.2 * max(got) < 5
        assert (t["InpChalLossPct"], t["InpMaxLev"]) == ("10.0", lev)


def test_clean_mornings_only():
    """CFDAGREE: the filter is on in the funded files that passed and nowhere else, with the funded risks tested; a 20% worse stop stays inside every daily limit."""
    from scripts.cfd_presets import AFTER, CLEAN
    read = lambda f: dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    want = {"fundingpips10k": ("1.4", 2), "fundingpips3pct10k": ("2.4", 3), "fundingpips3pct25k": ("2.4", 3), "venus": ("1.5", 6), "wsfunded": ("1.875", 5), "wsfunded10k": ("1.875", 5), "brightfunded": ("1.40625", 4), "brightfunded10k": ("1.40625", 4),
            "ftmo_swing": ("1.125", 5), "ftmo10k": ("0.84375", 5), "aifo10k": ("1.125", 5), "finotive10k": ("1.0", 2), "fxify10k": ("0.5", 1), "audacity10k": ("1.05", 3), "audacity2step10k": ("1.8", 5),
            "ftmo_standard10k": ("2.4", 5), "finotive20x10k": ("1.65", 2)}      # EXTRAS (29 Dec): later accounts only
    assert set(want) == set(CLEAN)
    # CFDCLEAN2: filter and size only once a payout was made; limits: Finotive's 2% strike, Blueberry 4%, FXIFY 4%, FundingPips 3%
    late = {"finotive_1phase": 2, "finotive_pro": 2, "blueberry_prime": 4, "blueberry_prime50k": 4, "blueberry_prime10k": 4, "fundingpips": 3, "audacity": 3}
    assert set(late) == set(AFTER) - set(CLEAN)
    for key in FIRMS:
        for f in OUT.glob(f"{key}_*.set"):
            if f.stem[len(key) + 1:] not in ("challenge", "challenge_phase2", "funded", "funded_after_first_payout", "funded_once_300_ahead", "funded_once_1264_ahead", "funded_once_392_ahead", "funded_once_632_ahead"):
                continue
            t = read(f)
            on = t["InpIsFunded"] == "true" and (key in CLEAN or key in AFTER and f.stem.endswith("_after_first_payout"))
            assert float(t["InpClockLots"]) == (.01 if on else 0), f.name
            assert float(t["InpMinClean"]) == (.5 if on else 0), f.name
            if on:
                assert 1.2 * float(t["InpRiskPct"]) < want.get(key, (0, late.get(key)))[1], f.name
                if f.stem.endswith("_funded"):
                    assert t["InpRiskPct"] == want[key][0], f.name
    a = [read(OUT / f"fundingpips10k_funded{x}.set") for x in ("", "_after_first_payout", "_once_300_ahead")]
    assert [x["InpRiskPct"] for x in a] == ["1.4", "1.1", "1.55"] and {x["InpMaxLev"] for x in a} == {"15.0"}
    c = [read(OUT / f"aifo10k_funded{x}.set") for x in ("", "_after_first_payout", "_once_1264_ahead")]
    assert [x["InpRiskPct"] for x in c] == ["1.125", "1.5", "2.25"] and {x["InpMaxLev"] for x in c} == {"20.0"} and {x["InpAccountSize"] for x in c} == {"10000.0"}
    q = {k: [read(OUT / f"{k}_{x}.set") for x in v] for k, v in {"finotive10k": ("challenge", "funded", "funded_after_first_payout"), "fxify10k": ("challenge", "funded", "funded_after_first_payout"),
                                                                  "ftmo10k": ("challenge", "funded", "funded_after_first_payout", "funded_once_392_ahead")}.items()}      # CFDEQUAL
    assert [x["InpMaxLev"] for x in q["finotive10k"]] == ["12.0"] * 3 and [x["InpMaxLev"] for x in q["fxify10k"]] == ["6.6667"] * 3 and [x["InpMaxLev"] for x in q["ftmo10k"]] == ["6.0"] + ["10.0"] * 3
    assert [x["InpRiskPct"] for x in q["finotive10k"][1:]] == ["1.0", "1.5"] and q["finotive10k"][0]["InpEvalRiskPct"] == "2.4" and {x["InpPausePct"] for x in q["finotive10k"]} == {"0.0"}
    assert [x["InpRiskPct"] for x in q["ftmo10k"][1:]] == ["0.84375", "0.9", "1.125"] and [x["InpRiskPct"] for x in q["fxify10k"][1:]] == ["0.5", "0.75"]
    f = {k: [read(OUT / f"{k}_{x}.set") for x in v] for k, v in {"ftmo_standard10k": ("challenge", "challenge_phase2", "funded"), "finotive20x10k": ("challenge", "funded")}.items()}      # EXTRAS
    assert all(x["InpMaxLev"] == "20.0" and x["InpEvalRiskPct"] == "2.4" and x["InpAccountSize"] == "10000.0" and not x["InpChalClean"] for v in f.values() for x in v)
    assert [(x["InpNewsHold"], x["InpNewsFile"]) for x in f["ftmo_standard10k"]] == [("false", "")] * 2 + [("true", "news_fed_2027.csv")]      # FTMO: free in both phases, no order near Fed news when funded
    fed = (OUT.parents[1] / "mt5" / "news_fed_2027.csv").read_text().split("\n")[:-1]
    red = set((OUT.parents[1] / "mt5" / "news_red_2027.csv").read_text().split("\n"))
    assert len(fed) == 16 and all(x.endswith(" 14:00") for x in fed) and {x for x in red if x.endswith("14:00")} <= set(fed)
    p = [read(OUT / f"blueberry_prime10k_{x}.set") for x in ("challenge", "challenge_phase2", "funded", "funded_after_first_payout")]      # CFDFAIR; Blueberry's daily limit is 4%
    assert [float(p[i][k]) for i, k in enumerate(("InpEvalRiskPct", "InpEvalRiskPct", "InpRiskPct", "InpRiskPct"))] == [2.4, 2.4, .9375, 2.34375] and {x["InpMaxLev"] for x in p} == {"8.0"}
    u = [read(OUT / f"audacity10k_{x}.set") for x in ("challenge", "funded", "funded_after_first_payout", "funded_once_632_ahead")]      # CFDKEEP10 part S, CFDSPECS
    assert [x["InpRiskPct"] for x in u[1:]] == ["1.05", "1.5", "2.25"] and u[0]["InpEvalRiskPct"] == "1.5" and {x["InpMaxLev"] for x in u} == {"20.0"} and {x["InpPausePct"] for x in u} == {"0.0"}
    b = read(OUT / "fundingpips5k_funded.set")
    assert (b["InpRiskPct"], b["InpMaxLev"], b["InpMinClean"]) == ("0.9", "5.0", "0.0")


def test_audacity_two_steps():
    """SAMEFIRM (29 Dec): 2.4% on every morning in both phases, 1.8% on clean mornings until the first payout, 2.4% after it, at most 20x, no pause."""
    read = lambda f: dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    a, b, c, d = [read(OUT / f"audacity2step10k_{x}.set") for x in ("challenge", "challenge_phase2", "funded", "funded_after_first_payout")]
    risk = lambda x: float(x["InpEvalRiskPct"]) if x["InpIsFunded"] == "false" and float(x["InpEvalRiskPct"]) > 0 else float(x["InpRiskPct"])
    assert [risk(x) for x in (a, b, c, d)] == [2.4, 2.4, 1.8, 2.4]
    assert [x["InpIsFunded"] for x in (a, b, c, d)] == ["false", "false", "true", "true"] and [float(x["InpMinClean"]) for x in (a, b, c, d)] == [0, 0, .5, .5]
    assert [float(x["InpPassPct"]) for x in (a, b)] == [10, 5] and not a.get("InpChalClean") and not b.get("InpChalClean")
    assert {(float(x["InpMaxLev"]), float(x["InpAccountSize"]), float(x["InpPausePct"])) for x in (a, b, c, d)} == {(20, 10_000, 0)}


def test_no_pause_where_the_simulator_has_none():
    """The bot stops at InpPausePct until a payout resets the balance. The firms' simulator never pauses, so only FundingPips' and Blueberry's old files may."""
    read = lambda f: dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    on = {f.stem.split("_funded")[0] for f in OUT.glob("*_funded*.set") if float(read(f).get("InpPausePct") or 0) > 0}
    assert not on & {k for k in FIRMS if k.endswith("10k") and k not in ("fundingpips10k", "fundingpips3pct10k")}, on


def test_pause_only_where_a_payout_needs_no_days():
    """29 Dec: a paused bot makes no trade, so a firm that wants trading days, profitable days or a best-day share before a payout must not have a pause."""
    for f in OUT.glob("*.set"):
        t = dict(x.split("=", 1) for x in f.read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
        assert t["InpPausePct"] == "0.0" or f.name.startswith("fundingpips"), f.name


def test_ftmo_close_until_first_payout():
    """SPAREDAYS: FTMO's funded file until the first payout = the funded file, but in challenge mode with a close at +3.0% and no trade on messy mornings."""
    read = lambda f: dict(x.split("=", 1) for x in (OUT / f).read_text("utf-16").splitlines() if "=" in x and not x.startswith(";"))
    a, b = read("ftmo10k_funded.set"), read("ftmo10k_funded_until_first_payout.set")
    diff = {k: b[k] for k in a if a[k] != b[k]}
    assert diff == {"InpProgram": "FTMO 2-Step Swing 10K funded until first payout", "InpIsFunded": "false", "InpEvalRiskPct": "0.84375", "InpChalClean": "/".join(["0.84375"] * 4),
                    "InpChalMessy": "0/0/0/0", "InpPassPct": "2.95", "InpMinClean": "0.0", "InpClockLots": "0.0"}
    assert b["InpMaxLev"] == "10.0" and b["InpMagic"] == a["InpMagic"] and b["InpPassMinDays"] == "0" and b["InpAccountSize"] == "10000.0"
