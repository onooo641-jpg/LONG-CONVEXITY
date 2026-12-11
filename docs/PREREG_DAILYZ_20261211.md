# PREREG DAILYZ (2026-12-11): Z on one LucidDaily 50K instead of one LucidFlex 50K — Stage 1 (kill-only)

**Why.** LucidDaily's funded account pays out everything above the $52,100 buffer on any day (no 50% share, no $2,000
cap, no 5 winning days, no 20/30/40 ladder, no forced move to live after 5 payouts). LucidFlex pays at most 50% / $2,000
per payout. LucidDaily was one of the three products that qualified on 2026-11-26 (`docs/AUDIT_PRE_LIVE_20261126.md`)
and was set aside only as an EXTRA set of accounts (#835: Lucid's 5-funded cap counts across products). As the product
for Jx's one account it has never been priced for Z on the current model.

**Rules gate.** `backtest/rules_register.py` "LucidDaily 50K (friend's strategy)": 0 unknown; risks: price, coordination
(as Flex), discretionary move to live (modelled: stays sim), funded news rule.

**Cells (one account, Z $1,300).**
- FLEX $80.50: the current plan (ZLEVERS R1300; must reproduce $1,325 / $2,981 / $5,794, cash $2,402, else void).
- DAILY-ID: DLL ON $1,200 (both phases), EOD evaluation (40% consistency), INTRADAY funded drawdown (`realtime_mll`
  on in funded only, floor trails the intra-trade high), payout = balance above $52,100, no cap, min $500, 90%, no
  winning days, no ladder, no forced move to live. Price $85.40 and $128 (+50%).
- DAILY-EOD: as DAILY-ID but DLL OFF and EOD funded drawdown (option 4). Price $165.20 and $248 (+50%).
Pipeline, costs, FX, CrossTrade, windows and worse of on-time / 1-minute-late entries as ZLEVERS.

**Known optimism (Stage 1).** The funded news rule (flat from 1 min before to 1 min after high-impact USD news) is NOT
modelled here. Most such news is at 08:30 ET, before Z's 09:30 start; the 10:00 ET and 14:00 ET releases overlap Z's
session. Stage 1 is therefore an upper bound and can only KILL.

**Decisions and when inputs are known.** Product and options are chosen before purchase. Payout requests use the
balance at each close (known). Everything else as ZLEVERS.

**Stage 1 kill rule (loose).** Kill DAILYZ if, for BOTH DAILY variants at their base price, either (a) HOLDOUT
< 1.10 × FLEX HOLDOUT, or (b) SEARCH and VALIDATE are both below FLEX. If not killed: Stage 2 (pre-registered
separately) models the news exits with a reconstructed 10:00/14:00 ET release calendar before any pass. Stage 1 never
passes. Re-run once; output must be identical.
