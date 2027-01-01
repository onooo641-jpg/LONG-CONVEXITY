"""Write MT5 .set presets for OpeningDriveScaled.mq5 v1.37 from the 2_BOT_SETUP table (CFDLEVER, 2026-12-19).

uv run python -m scripts.cfd_presets  -> 00_JX_START_HERE/presets/<firm>_<challenge|funded>.set (UTF-16LE, as MT5 saves them)
"""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "00_JX_START_HERE" / "presets"

COMMON = dict(InpMode=0, InpOrbLastHHMM=1159, InpK=8.0, InpF=0.125, InpM=1.0, InpAnchorTrigger="true",
              InpSoftStopH=0.0, InpLimitSec=0, InpLimitAtMid="false", InpMinHoldSec=0, InpMaxLev=0.0,
              InpPassPct=0.0, InpPassMinDays=0, InpPassDayPct=0.5, InpPassCommLot=0.0, InpPausePct=0.0, InpNewsWait="false", InpMinClean=0.0, InpClockLots=0.0, InpChalClean="", InpChalMessy="", InpChalLossPct=10.0,
              InpCatStopMult=5.0, InpAccountSize=100000.0, InpFlatHHMM=1555, InpRangeDays=20, InpLateMinutes=3,
              InpMaxSpreadPts=6.0, InpPriceToIndex=1.0, InpServerUsDst="true", InpServerEuDst="false",
              InpServerGmtOffsetMin=-1, InpTradeEnabled="true", InpNewsFile="", InpNewsMinutes=0,
              InpEarlyCloseFile="early_close_2026_27.csv", InpNewsHold="false",
              InpJournal="opening_drive_journal.csv", InpLinkOn="false", InpLinkFolder="lc_positions",
              InpClaimWaitSec=2, InpZWaitSec=10,
              InpPairOn="false", InpPairRank=1, InpPairFolder="lc_pair", InpPairBoth="true", InpPairQuietDays=14)

# key: (label, entry, funded risk, challenge risk, hold s, limit s, soft H, InpF, extra on funded, magic)
FIRMS = {
    "finotive_pro": ("Finotive 1-Phase Pro", 935, 1.25, 2.0, 0, 0, 0.0, 0.125,
                     {"both": {"InpMaxLev": 10.0}}, 6020001),   # limit off (CFDOOS); cap 10x as tested (firm's notional limit 12.5x at 100K)
    "wsfunded": ("WSFunded Ultra 2-Phase", 935, 1.875, 2.4, 60, 0, 0.0, 0.125, {"both": {"InpMaxLev": 8.0, "InpCatStopMult": 0.0}}, 6020002),   # 27 Dec: no 5x crash stop, WSFunded reads the stop as the risk (max 2.5%); the real stop comes at 60 s, its rule allows 120 s; CFDRULES3: challenge 2.4% (firm: at most 2.5% a trade idea); limit off (CFDOOS); cap 8x as tested (indices 1:20)
    "finotive_1phase": ("Finotive 1-Phase", 935, 1.0, 2.0, 0, 0, 0.0, 0.125,
                        {"both": {"InpMaxLev": 10.0}}, 6020003),   # soft stop off (TICKHARNESS B3)
    "funderpro": ("FunderPro Classic", 935, 1.0, 1.5, 0, 0, 1.5, 0.125,   # limit off (TICKHARNESS B2)
                  {"InpMaxLev": 6.0, "InpNewsHold": "true", "InpNewsFile": "news_funderpro_2027.csv"}, 6020004),
    "hola": ("Hola Prime 1-Step Fly", 935, 1.5, 2.0, 0, 0, 0.0, 0.125, {}, 6020005),
    # funded 0.9% (was 1.0%, 23 Dec CFDPLUS E): stays under the 1%-per-idea strike line
    "fundingpips": ("FundingPips 1-Step Flex", 935, 0.9, 1.5, 0, 0, 0.0, 0.125,
                    {"both": {"InpMaxLev": 20.0}, "InpMaxLev": 5.0}, 6020006),          # official leverage: challenge 1:20, funded 1:5
    # first accounts of the buying plan (CFDBOOT Part 2, 23 Dec): smaller sizes, same risk
    "fundingpips50k": ("FundingPips 1-Step Flex 50K", 935, 0.9, 1.5, 0, 0, 0.0, 0.125,
                       {"both": {"InpAccountSize": 50000.0, "InpMaxLev": 20.0}, "InpMaxLev": 5.0}, 6020010),
    "fundingpips10k": ("FundingPips 1-Step Flex 10K", 935, 1.4, 1.7, 0, 0, 0.0, 0.125,      # CFDAGREE (25 Dec): funded 1.4% (was 0.9% at 5x), only on clean mornings
                       {"both": {"InpAccountSize": 10000.0, "InpMaxLev": 15.8}, "InpMaxLev": 15.0}, 6020030),
    # CFDMORE (25 Dec): challenge 2.4% (was 2.0), funded 2.4% (2.2), pause 12% (3); 2.5% and more could break the 3% daily limit on a bad stop. CFDONE (25 Dec): the 3% daily-limit version, only bought after a failure once payouts minus fees are $616; margin at most 2/3
    "fundingpips3pct10k": ("FundingPips 1-Step Flex 10K, 3% limit", 935, 2.4, 2.4, 0, 0, 0.0, 0.125,
                           {"both": {"InpAccountSize": 10000.0, "InpMaxLev": 13.3}, "InpMaxLev": 15.0}, 6020038),
    # NEXTBIG (31 Dec): the "small step", bought only from payouts after a failure in the first year; clean mornings only, also in the challenge
    "fundingpips3pct25k": ("FundingPips 1-Step Flex 25K, 3% limit", 935, 2.4, 2.4, 0, 0, 0.0, 0.125,
                           {"both": {"InpAccountSize": 25000.0, "InpMaxLev": 13.3}, "InpMaxLev": 10.0}, 6020051),
    "fundingpips25k": ("FundingPips 1-Step Flex 25K", 935, 0.9, 1.5, 0, 0, 0.0, 0.125,      # CFDLEAN D: leftover cash after a failed 50K
                       {"both": {"InpAccountSize": 25000.0, "InpMaxLev": 20.0}, "InpMaxLev": 5.0}, 6020031),
    "fxify50k": ("FXIFY Pay Later 50K", 935, 0.5, 1.5, 0, 0, 0.0, 0.125,
                 {"both": {"InpAccountSize": 50000.0, "InpMaxLev": 4.0, "InpFlatHHMM": 1543}}, 6020011),
    "fxify10k": ("FXIFY Pay Later 10K", 935, 0.5, 1.5, 0, 0, 0.0, 0.125,
                 {"both": {"InpAccountSize": 10000.0, "InpMaxLev": 4.0, "InpFlatHHMM": 1543}}, 6020032),
    "fxify25k": ("FXIFY Pay Later 25K", 935, 0.5, 1.5, 0, 0, 0.0, 0.125,
                 {"both": {"InpAccountSize": 25000.0, "InpMaxLev": 4.0, "InpFlatHHMM": 1543}}, 6020033),
    "venus": ("Venus Funded 1-Step", 935, 1.5, 1.0, 0, 0, 0.0, 0.125, {"both": {"InpMaxLev": 20.0}}, 6020012),
    # "both" = both phases. Blueberry: no trade on red USD news days (CFDNEWS2); FXIFY trades every day (CFDNEWS3) and needs positions closed before 15:45 on Fridays
    "fxify200k": ("FXIFY Pay Later 200K", 935, 0.5, 1.5, 0, 0, 0.0, 0.125,
                  {"both": {"InpAccountSize": 200000.0, "InpMaxLev": 4.0, "InpFlatHHMM": 1543}}, 6020008),
    "blueberry": ("Blueberry 1-Step Classic", 935, 0.75, 0.75, 0, 0, 0.0, 0.125,
                  {"both": {"InpMaxLev": 8.0, "InpNewsHold": "true", "InpNewsFile": "news_red_2027.csv"}}, 6020009),
    # CFDVERIFY (23 Dec): 12% target / 12% loss limit; three news strikes close the account, so no trade on red USD news days
    "blueberry_flex": ("Blueberry Flex 1-Step", 935, 0.75, 0.75, 0, 0, 0.0, 0.125,
                       {"both": {"InpMaxLev": 8.0, "InpNewsHold": "true", "InpNewsFile": "news_red_2027.csv"}}, 6020015),
    # CFDPLUS (23 Dec): 8% + 6%, 10% static, no per-trade limit; only OPENING near news is banned, so it trades every day
    "blueberry_prime": ("Blueberry Prime 2-Step", 935, 1.25, 2.0, 0, 0, 0.0, 0.125, {"both": {"InpMaxLev": 8.0}}, 6020016),
    "blueberry_prime50k": ("Blueberry Prime 2-Step 50K", 935, 1.25, 2.0, 0, 0, 0.0, 0.125,
                           {"both": {"InpAccountSize": 50000.0, "InpMaxLev": 8.0}}, 6020017),
    # CFDBIG2 (23 Dec): two-phase firms, a separate file for phase 2
    "ftmo10k": ("FTMO 2-Step Swing 10K", 935, 0.84375, 1.3, 0, 0, 0.0, 0.125, {"both": {"InpAccountSize": 10000.0, "InpMaxLev": 6.0}, "InpMaxLev": 10.0}, 6020034),      # CFDSPEED5: faster first payout
    "aifo10k": ("AIFO 2-Step 10K", 935, 1.125, 2.4, 0, 0, 0.0, 0.125, {"both": {"InpAccountSize": 10000.0, "InpMaxLev": 20.0}}, 6020041),    # CFDSTATE + CFDMAX (accepted by Jx 25 Dec); 20x = 40% margin at 1:50, AIFO's limit
    "ftmo_swing": ("FTMO 2-Step Swing", 935, 1.125, 0.75, 0, 0, 0.0, 0.125, {"both": {"InpMaxLev": 6.0}}, 6020013),
    "brightfunded": ("BrightFunded 2-Step Bright", 935, 1.40625, 1.95, 0, 0, 0.0, 0.125, {"both": {"InpMaxLev": 8.0}}, 6020014),
    # CFDSPECS (26 Dec): contract size 10, $10 a lot. $10K: CFDKEEP10 part S; $100K: the settings in the table
    "audacity10k": ("Audacity Ability One 10K", 935, 1.05, 1.5, 0, 0, 0.0, 0.125, {"both": {"InpAccountSize": 10000.0, "InpMaxLev": 20.0}}, 6020042),
    # SAMEFIRM (29 Dec): the 2-step programme beats Ability One at $10K (+40% profit, a third less own cash, first payout 8 weeks sooner)
    "audacity2step10k": ("Audacity Ability Challenge 2-Step 10K", 935, 1.8, 2.4, 0, 0, 0.0, 0.125, {"both": {"InpAccountSize": 10000.0, "InpMaxLev": 20.0}}, 6020048),
    # EXTRAS (29 Dec): the stronger version of the same account, bought only from payouts already received (FTMO from $882 ahead, Finotive from $1,870).
    # FTMO's Standard type bans orders around restricted news once funded: no trade on Fed decision and Fed minutes days
    "ftmo_standard10k": ("FTMO 2-Step Standard 10K", 935, 2.4, 2.4, 0, 0, 0.0, 0.125,
                         {"both": {"InpAccountSize": 10000.0, "InpMaxLev": 20.0}, "InpNewsHold": "true", "InpNewsFile": "news_fed_2027.csv"}, 6020049),
    "finotive20x10k": ("Finotive 1-Phase 10K at 20x", 935, 1.65, 2.4, 0, 0, 0.0, 0.125, {"both": {"InpAccountSize": 10000.0, "InpMaxLev": 20.0}}, 6020050),
    "audacity": ("Audacity Ability One", 935, 1.0, 1.0, 0, 0, 0.0, 0.125, {"both": {"InpMaxLev": 8.0}}, 6020043),
    "fundedsquad": ("Funded Squad 1-Step Lite", 950, 0.375, 2.5, 60, 0, 0.0, 0.15, {}, 6020007),   # funded 0.375%: $3K/day cap (CFDADDON A)
}
# v1.29 (CFDBIG, 23 Dec): the challenge closes at the target: (target %, profitable days needed). Not listed = off (not tested there)
PASS = {"finotive_pro": (10.0, 3), "finotive_1phase": (10.0, 3), "fundingpips": (12.0, 0), "fundingpips50k": (12.0, 0), "fundingpips10k": (12.0, 0), "fundingpips3pct10k": (12.0, 0), "fundingpips3pct25k": (12.0, 0), "fundingpips25k": (12.0, 0), "fxify50k": (5.0, 0), "fxify25k": (5.0, 0), "fxify10k": (5.0, 0),
        "fxify200k": (5.0, 0), "venus": (8.0, 0), "blueberry": (10.0, 3), "ftmo_swing": (10.0, 0), "aifo10k": (8.0, 0), "ftmo10k": (10.0, 0), "brightfunded": (8.0, 3),
        "ftmo_standard10k": (10.0, 0), "finotive20x10k": (10.0, 3),
        "blueberry_flex": (12.0, 0), "audacity10k": (10.0, 0), "audacity2step10k": (10.0, 0), "audacity": (10.0, 0), "wsfunded": (10.0, 0),
        "blueberry_prime": (8.0, 0), "blueberry_prime50k": (8.0, 0)}
PHASE2 = {"ftmo_standard10k": (5.0, 0), "audacity2step10k": (5.0, 0), "blueberry_prime": (6.0, 0), "blueberry_prime50k": (6.0, 0), "wsfunded": (5.0, 0), "ftmo_swing": (5.0, 0), "aifo10k": (5.0, 0), "ftmo10k": (5.0, 0), "brightfunded": (5.0, 3)}
# v1.30 (CFDCOAST, 24 Dec): a FundingPips funded account pauses once a payout is secured. 10K: 3% and challenge risk 1.7% since CFDRULES2 (25 Dec)
# CFDSTATE: challenge risk by balance band (clean, messy), phase 1 and phase 2; InpEvalRiskPct is then not used
BANDS = {"ftmo10k": (("2.4/2.4/2.4/2.4", "2.3/2.3/2.3/2.4"), ("2.3/2.3/2.4/2.4", "0/0/0/2.3")),
         "aifo10k": (("2.4/2.4/2.4/2.4", "0/0/1.25/1.25"), ("1.75/1.75/2.4/2.4", "0/0/1/1")),
         "fundingpips3pct25k": (("2.4/2.4/2.4/2.4", "0/0/0/0"),)}
RISKP2 = {"ftmo10k": 1.0}                                   # CFDDAYS: challenge risk in phase 2 where it differs from phase 1
COMM = {"audacity10k": 10.0, "audacity2step10k": 10.0, "audacity": 10.0}             # $ per lot, round trip: the pass target is then set after commission
# 29 Dec (SAMEFIRM amendment 1): no pause at Audacity, WSFunded and Finotive: with their day and best-day conditions a paused bot could wait forever
PAUSE = {"fundingpips10k": 3.0, "fundingpips3pct10k": 12.0, "fundingpips3pct25k": 3.0, "fundingpips25k": 3.0, "fundingpips50k": 3.0}
# CFDTIER B (24 Dec): after the first payout, 0.8% risk with the size FundingPips' lot tiers allow (contract 20; margin at most 2/3 of the account).
# The pause stays on (Addendum C). 50K: +8% / +21%, under the 10% bar, so it keeps its one funded file.
STAGE2 = {"fundingpips10k": 15.0, "fundingpips25k": 10.0}
RISK2 = {"fundingpips10k": 1.1, "fundingpips25k": 0.8}      # funded risk after the first payout (10K: CFDAGREE, was 0.8)
LOCK1 = {"ftmo10k": 2.95}                                   # SPAREDAYS (29 Dec): closes at 0.05% above it = +3.0%, only until the first payout
AHEAD = {"audacity10k": 2.25, "fundingpips10k": 1.55, "aifo10k": 2.25, "ftmo10k": 1.125}
AT = {"audacity10k": 632, "fundingpips10k": 300, "aifo10k": 1264, "ftmo10k": 392}               # dollars ahead for that file (FundingPips: $308; AIFO: 16 fees of $79)
# CFDFRISK 25 Dec: risk once payouts minus fees are $308 (four fees); FundingPips 1.55% since 1 Jan 2027 (AFTERPAY, was 1.4%)
AFTER = {"audacity10k": 1.5, "audacity2step10k": 2.4, "audacity": 1.25, "aifo10k": 1.5, "ftmo10k": 0.9, "brightfunded": 1.875, "finotive_1phase": 1.5, "finotive10k": 1.5, "finotive_pro": 1.25, "blueberry_prime": 1.875, "blueberry_prime50k": 1.875, "blueberry_prime10k": 2.34375, "fxify10k": 0.75, "fundingpips": 1.35}                              # CFDRULES3: funded risk after the first payout
BUDGET = {"fundingpips10k": (154, 1.4)}                   # CFD154 (26 Dec): challenge risk when own money stops at $154
NEWSWAIT = ("fundingpips", "wsfunded", "brightfunded")      # firms that deduct a profit closed in a news window (CFDRULES2/3)
# v1.32 (CFDAGREE, 25 Dec): funded trades only when the opening move covers at least half of its own range; the funded risks above were raised with it
CLEAN = ("ftmo_standard10k", "finotive20x10k", "audacity10k", "audacity2step10k", "fundingpips10k", "fundingpips3pct10k", "fundingpips3pct25k", "venus", "wsfunded", "wsfunded10k", "brightfunded", "ftmo_swing", "ftmo10k", "aifo10k", "finotive10k", "fxify10k")
ORDER = ["InpProgram", "InpMode", "InpEntryHHMM", "InpOrbLastHHMM", "InpK", "InpF", "InpM", "InpRiskPct",
         "InpEvalRiskPct", "InpChalClean", "InpChalMessy", "InpChalLossPct", "InpIsFunded", "InpPassPct", "InpPassMinDays", "InpPassDayPct", "InpPassCommLot", "InpPausePct", "InpNewsWait", "InpMinClean", "InpClockLots", "InpMinHoldSec", "InpMaxLev", "InpLimitSec", "InpLimitAtMid",
         "InpAnchorTrigger", "InpSoftStopH", "InpCatStopMult", "InpAccountSize", "InpFlatHHMM", "InpRangeDays",
         "InpLateMinutes", "InpMaxSpreadPts", "InpPriceToIndex", "InpServerUsDst", "InpServerEuDst",
         "InpServerGmtOffsetMin", "InpTradeEnabled", "InpNewsFile", "InpNewsMinutes", "InpEarlyCloseFile",
         "InpNewsHold", "InpMagic", "InpJournal", "InpLinkOn", "InpLinkFolder", "InpEngineId", "InpClaimWaitSec",
         "InpZWaitSec", "InpPairOn", "InpPairRank", "InpPairFolder", "InpPairBoth", "InpPairQuietDays"]


def _small(src, key, label, magic, size=10000.0):
    """The same settings on a smaller account."""
    x = FIRMS[src]
    FIRMS[key] = (label, *x[1:8], {**x[8], "both": {**x[8].get("both", {}), "InpAccountSize": size}}, magic)
    for d in (PASS, PHASE2, PAUSE):
        if src in d:
            d[key] = d[src]


_small("wsfunded", "wsfunded10k", "WSFunded Ultra 10K", 6020035)
_small("finotive_1phase", "finotive10k", "Finotive 1-Phase 10K", 6020039)
xf = FIRMS["finotive10k"]                                   # CFDEQUAL 25 Dec: size limit 12x (Finotive's own is 12.5x), challenge 2.4%
FIRMS["finotive10k"] = (*xf[:3], 2.4, *xf[4:8], {**xf[8], "both": {**xf[8]["both"], "InpMaxLev": 12.0}}, xf[9])
xx = FIRMS["fxify10k"]                                      # CFDEQUAL: size limit 6.67x (two-thirds of 1:10)
FIRMS["fxify10k"] = (*xx[:8], {**xx[8], "both": {**xx[8].get("both", {}), "InpMaxLev": 6.6667}}, xx[9])
_small("blueberry_prime", "blueberry_prime10k", "Blueberry Prime 2-Step 10K", 6020040)
xp = FIRMS["blueberry_prime10k"]
FIRMS["blueberry_prime10k"] = (*xp[:2], 0.9375, 2.4, *xp[4:])      # CFDFAIR 25 Dec: 2.4% challenge, 0.94% funded, 2.34% after the first payout
_small("fundingpips10k", "fundingpips5k", "FundingPips 1-Step Flex 5K", 6020037, 5000.0)      # CFDEVENLESS
x5 = FIRMS["fundingpips5k"]
FIRMS["fundingpips5k"] = (*x5[:2], 0.9, 1.5, *x5[4:8], {**x5[8], "InpMaxLev": 5.0}, x5[9])      # the 5K was tested with 1.5% / 0.9% at 5x and a pause at 5% only
PAUSE["fundingpips5k"] = 5.0
_small("blueberry_flex", "blueberry_flex10k", "Blueberry Flex 1-Step 10K", 6020036)
_small("brightfunded", "brightfunded10k", "BrightFunded 2-Step Bright 10K", 6020047)      # 29 Dec: only $100K files existed
AFTER["brightfunded10k"] = AFTER["brightfunded"]
CLEAN += ("brightfunded10k",)


# RUNNER (30 Dec): in this challenge the winner runs on to the pass price or the close (no 8-stop target). 50 stops = never reached before the pass price;
# not 100: a sell's target could then fall to zero on a very wide day. Funded files keep 8.
RUNON = {"blueberry_flex10k": 50.0}


def fmt(v):
    if isinstance(v, float):
        return f"{v:.1f}" if v == int(v) else f"{v:g}"
    return str(v)


def preset(key, funded, phase2=False, stage2=False, ahead=False, after=False):
    label, entry, rf, rc, hold, lim, soft, f, extra, magic = FIRMS[key]
    p = dict(COMMON)
    p.update(InpProgram=f"{label} {'funded' if funded else 'challenge'}", InpEntryHHMM=entry, InpF=f,
             InpRiskPct=rf, InpEvalRiskPct=rc, InpIsFunded="true" if funded else "false", InpMinHoldSec=hold,
             InpLimitSec=lim, InpSoftStopH=soft, InpMagic=magic, InpEngineId=f"cfd:{key}1")
    if key in PASS and not funded:
        p.update(InpPassPct=PASS[key][0], InpPassMinDays=PASS[key][1], InpPassCommLot=COMM.get(key, 0.0))
    if phase2:
        p.update(InpPassPct=PHASE2[key][0], InpPassMinDays=PHASE2[key][1], InpProgram=f"{label} challenge phase 2", InpEvalRiskPct=RISKP2.get(key, rc))
    if key in BANDS and not funded:
        a, b = BANDS[key][phase2]
        p.update(InpChalClean=a, InpChalMessy=b)
    p.update(extra.get("both", {}))
    if key in RUNON and not funded:
        assert p["InpPassPct"] > 0
        p.update(InpK=RUNON[key])
    if funded:
        p.update({k: v for k, v in extra.items() if k != "both"})
    if funded and key in PAUSE:
        p.update(InpPausePct=PAUSE[key])
    if funded and key.startswith(NEWSWAIT):
        p.update(InpNewsWait="true")
    if funded and key in CLEAN:
        p.update(InpMinClean=0.5, InpClockLots=0.01)
    if stage2:
        p.update(InpProgram=f"{label} funded after payout 1", InpRiskPct=RISK2[key], InpMaxLev=STAGE2[key])
    if after:                                                # CFDCLEAN2: at the firms not in CLEAN the filter starts only here
        p.update(InpMinClean=0.5, InpClockLots=0.01)
        p.update(InpProgram=f"{label} funded after payout 1", InpRiskPct=AFTER[key])
    if ahead:
        p.update(InpProgram=f"{label} funded, ${AT[key]} ahead", InpRiskPct=AHEAD[key])
    p["InpProgram"] = p["InpProgram"].replace(",", "")         # the journal is comma-separated: a comma here shifts every column (26 Dec)
    assert set(ORDER) == set(p), set(ORDER) ^ set(p)
    named = re.search(r"(\d+)k$", key)                       # a file named for a size must carry that size (24 Dec: ftmo10k first had $100K)
    assert p["InpAccountSize"] == (int(named[1]) * 1000 if named else 100_000), (key, p["InpAccountSize"])
    assert len({v[-1] for v in FIRMS.values()}) == len(FIRMS), "magic numbers must be unique"
    head = [f"; OpeningDriveScaled v1.37 preset: {label}, {'funded' if funded else 'challenge'} "
            "(00_JX_START_HERE/2_BOT_SETUP.md)",
            "; Set InpLinkOn=true (same InpLinkFolder on every chart) if Z or another CFD bot runs on this PC."]
    return "\r\n".join(head + [f"{k}={fmt(p[k])}" for k in ORDER]) + "\r\n"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for key in FIRMS:
        for funded in (False, True):
            path = OUT / f"{key}_{'funded' if funded else 'challenge'}.set"
            path.write_bytes(b"\xff\xfe" + preset(key, funded).encode("utf-16-le"))
            print(path.name)
        if key in PHASE2:
            path = OUT / f"{key}_challenge_phase2.set"
            path.write_bytes(b"\xff\xfe" + preset(key, False, True).encode("utf-16-le"))
            print(path.name)
        if key in BUDGET:
            usd, risk = BUDGET[key]
            path = OUT / f"{key}_challenge_budget{usd}.set"
            t = re.sub(r"InpEvalRiskPct=.*?\r", f"InpEvalRiskPct={fmt(risk)}\r", preset(key, False))
            path.write_bytes(b"\xff\xfe" + re.sub(r"(InpProgram=.*?)\r", rf"\1 ${usd} budget\r", t).encode("utf-16-le"))
            print(path.name)
            path = OUT / f"{key}_challenge_until_first_payout.set"      # FPCHANCE (28 Dec): bought challenges, clean mornings only, until the first payout
            t = t.replace("InpChalClean=\r", "InpChalClean=" + "/".join([fmt(risk)] * 4) + "\r").replace("InpChalMessy=\r", "InpChalMessy=0/0/0/0\r")
            path.write_bytes(b"\xff\xfe" + re.sub(r"(InpProgram=.*?)\r", r"\1 clean until first payout\r", t).encode("utf-16-le"))
            print(path.name)
        if key in STAGE2:
            path = OUT / f"{key}_funded_after_first_payout.set"
            path.write_bytes(b"\xff\xfe" + preset(key, True, stage2=True).encode("utf-16-le"))
            print(path.name)
        if key in LOCK1:                                                   # SPAREDAYS (29 Dec): the funded account until the first payout, run in challenge mode so that the trade closes at +3%
            t = preset(key, True)
            for k, v in {"InpIsFunded": "false", "InpEvalRiskPct": fmt(FIRMS[key][2]), "InpChalClean": "/".join([fmt(FIRMS[key][2])] * 4), "InpChalMessy": "0/0/0/0",
                         "InpPassPct": fmt(LOCK1[key]), "InpMinClean": "0.0", "InpClockLots": "0.0"}.items():
                t, n = re.subn(rf"(?m)^{k}=.*?\r$", f"{k}={v}\r", t)
                assert n == 1, k
            path = OUT / f"{key}_funded_until_first_payout.set"
            path.write_bytes(b"\xff\xfe" + re.sub(r"(InpProgram=.*?)\r", r"\1 until first payout\r", t).encode("utf-16-le"))
            print(path.name)
        if key in AFTER:
            path = OUT / f"{key}_funded_after_first_payout.set"
            path.write_bytes(b"\xff\xfe" + preset(key, True, after=True).encode("utf-16-le"))
            print(path.name)
        if key in AHEAD:
            path = OUT / f"{key}_funded_once_{AT[key]}_ahead.set"
            path.write_bytes(b"\xff\xfe" + preset(key, True, stage2=key in STAGE2, ahead=True).encode("utf-16-le"))
            print(path.name)


if __name__ == "__main__":
    main()
