# PREREG CFDDEEP2 (2026-12-17): wider config search, one shared config, and firm combinations

Why (Jx, 2026-12-17): "find more firms with higher ROI ... don't use a specific size just because I gave an example;
find better configs and combinations too, 1000." CFDDEEP (`docs/PREREG_CFDDEEP_20261217.md`) searched 6 entry rules x
S x k x 2 flat times. This widens the rule set to ~7,000 configs per program, adds one shared config for all firms
(one bot), and prices combinations of firms (one account at each) on a common cash-flow line.

## Programs
The 13 programs that passed CFDDEEP Addendum C (risk ≤ 1%) plus the 10 that failed only there, same `FIRMS` table
(`scripts/cfddeep_firms_20261217.py`). Firms verified or added from the official renders (`cfd49`, `cfd50`) are
priced in an addendum before they are run.

## Grid (every input known at its decision time)
- Entry rules (one trade a day, RTH only):
  - OD(t): sign of close at t minus the 09:30 open, entry at t's close; t ∈ {09:35, 09:40, 09:45, 09:50, 10:00,
    10:15, 10:30, 11:00}.
  - ORB(n): opening range of the first n minutes (n ∈ {5, 15, 30}); first bar after the range whose high/low breaks it
    triggers a stop entry at the range edge (at the bar's open if it gapped through); both sides in one bar = no trade;
    no entry after 12:00.
  - PD: sign of the prior RTH close − open, entry 09:45. ODPD: OD(09:45) only when it agrees with PD.
  - GAPC / GAPF: continuation / fade of the overnight gap (09:30 open − prior RTH close, |gap| ≥ 5 pts), entry 09:35.
  - ODF: fade of OD(09:45) (control; never selected).
- Stop S ∈ {15, 20, 30, 45, 60, 90} pts; target k·S, k ∈ {1, 1.5, 2, 3, 4, 6}; flat at 11:00, 12:00, 13:30 or 15:55.
- Risk per trade ∈ {0.5, 0.75, 1.0}% of size (capped firms: {0.5, 0.75}%: the 0.9% cell failed slippage in CFDDEEP).
- Costs 1.5 pts per round trip; leverage cap per firm.
That is 16 rules x 6 x 6 x 4 = 2,304 trade sets x 3 risks ≈ 6,900 configs per program.

## Selection and gates (per program)
Chosen: highest mean of the 2016-20 and 2021-23 $/yr with both ≥ 0 (ODF never chosen). 2024-26 read once.
PASS: 2021-23 ≥ 0; 2024-26 ≥ $3,000/yr; ROI ≥ 49% (cash = worst dip); 2x cost 2024-26 > 0; +2 pts slippage on every
stop exit 2024-26 > 0; median 2024-26 of grid neighbours (±1 step in S, k, risk; same rule and flat) > 0.
Context: top-20-by-2016-23 median 2024-26 (selection haircut with ~6,900 configs), CFDDEEP's chosen cell for comparison.

## One shared config (one bot for every firm)
Chosen on the sum over all PASS programs of mean(2016-20, 2021-23) with every program ≥ 0 in both; 2024-26 read once
per program and in total. Same gates per program.

## Combinations (one account at each of N firms, run together)
For the shared config and for per-firm configs: every subset of the PASS programs up to 6 firms is scored on the summed
cash-flow line (fees, payouts and dates as simulated): 2024-26 $/yr, cash = worst dip of the summed line, ROI. Reported:
the best subset by 2024-26 $/yr for each cash budget ($5K, $10K, $15K, $20K, $30K), with the subset chosen on
2016-23 and read on 2024-26. Correlation is kept (same signal, same days). Firm clauses on trading the same strategy
elsewhere are flagged, not modelled.

Executable replay: every number comes from the day-by-day simulator (`scripts/cfddeep_firm_20261217.py`, self-tested
against the TFW and OFP simulators). Re-run identical for any PASS. Ledger, CANDIDATES (CFDDEEP2), NOTES_JX.

## Addendum A (2026-12-17, after the first run `docs/jx_runs/cfddeep2_20261217_v1.txt`, from the official renders `cfd49`/`cfd50`)
Official pages read after run 1 change three inputs; the run is repeated with them (grid, selection, gates unchanged):
1. **ThinkCapital Bolt OUT**: ToS (i): "Expert advisors are allowed in principle but cannot currently be deployed on any
   account, because the ThinkMarkets app does not support automated trading".
2. **Lark 1-Step Max OUT**: no MT4/MT5 and no public API (Stage 0 notes); an own bot cannot run.
3. **E8 Pro rules** (help article 15274219): only 2% of the initial balance per day counts toward the target and the
   profit (modelled: a day's counted profit = min(net, 2%)); the 8% static floor moves to the initial balance after the
   first payout (modelled); each payout pays 50% of the profit, 50% stays as buffer (already modelled); copy trading
   across one's own accounts is allowed; one strategy per user; EAs allowed.
Also confirmed (official): FTMO 1-Step 100K €499 list (€399 promo), 10% target, 3% daily, 10% max loss, best day 50%,
90%; FTMO "risk management rules" ask for consistent position sizes (constant-risk bot fits). The5ers T&C ban one-sided
bets and EAs whose source the trader does not own (own EA fits); one $100K High Stakes account per trader.

## Results (run 2 under Addendum A, 2026-12-17; re-run identical)
Output: `docs/jx_runs/cfddeep2_20261217.txt` (run 1, superseded: `docs/jx_runs/cfddeep2_20261217_v1.txt`).
Command: `uv run python -m scripts.cfddeep2_20261217`. 6,804 configs per program (TFW 4,536: risk capped at 0.75%).
Per account, $/yr 2016-20 / 2021-23 / 2024-26 (holdout), at list fee, after split and FX.

| Program (100K) | Chosen config | 2016-20 | 2021-23 | 2024-26 | Cash | ROI | Verdict |
|---|---|---|---|---|---|---|---|
| FundingPips 2-Step Std | OD 09:50 S20 k6, 1% | 7,705 | 28,534 | 32,198 | 2,116 | 1522% | PASS |
| Funded Squad 1-Step Lite | OD 09:50 S20 k6, 1% | 7,600 | 36,836 | 35,753 | 5,094 | 702% | PASS |
| Monevis 1-Step | OD 09:50 S20 k6, 1% | 8,778 | 29,164 | 29,064 | 3,850 | 755% | PASS |
| Goat 2-Step GOAT | OD 09:50 S20 k6, 1% | 5,555 | 28,775 | 28,351 | 1,920 | 1477% | PASS |
| CTI 2-Step | OD 09:50 S20 k6, 1% | 4,438 | 30,199 | 28,309 | 3,294 | 859% | PASS |
| Ment 1-Step Static | OD 09:35 S30 k6, 1% | 8,065 | 11,980 | 26,157 | 8,775 | 298% | PASS |
| TFW Rapid PRO | OD 09:35 S20 k4, 0.75% | 13,213 | 20,795 | 23,253 | 5,064 | 459% | PASS |
| FTMO 1-Step | OD 09:45 S30 k6, 1% | 1,727 | 25,895 | 21,695 | 7,137 | 304% | PASS |
| Goat 1-Step | OD 09:50 S20 k6, 1% | 8,652 | 22,086 | 21,434 | 6,780 | 316% | PASS |
| FXIFY 2-Phase Classic | OD 09:50 S20 k6, 1% | 2,671 | 31,477 | 21,356 | 2,995 | 713% | PASS |
| FunderPro Classic | OD 09:50 S20 k6, 1% | 6,609 | 28,106 | 19,242 | 4,851 | 397% | PASS |
| WSFunded Rapid | OD 09:45 S30 k6, 1% | 3,846 | 29,347 | 17,521 | 7,898 | 222% | PASS |
| CTI 1-Step | OD 10:30 S60 k4, 0.75% | 60 | 5,073 | 4,545 | 5,837 | 78% | PASS |
| E8 Pro (daily cap, floor move) | OD 09:45 S45 k3, 1% | 3,517 | 9,797 | 2,219 | 10,104 | 22% | fail |
| FTMO 2-Step, E8 One, BrightFunded, The5ers HS, PipFarm, Atlas, AquaFunded | | | | | | | fail |

**Control:** the fade of the opening drive (ODF, which loses on own capital) chosen the same way earns 2024-26
$8.7K-20.6K/yr at most passing firms (Goat 2-Step $20,569, Funded Squad $20,213, Monevis $17,101, FundingPips $14,256).
Most of the money is the firms' payout structure (static floor + frequent payouts), not the signal; the signal adds
roughly 30-130% on top. The risk is therefore firm behaviour (rule changes, payout denials, "gambling" reviews), which
is not modelled.

**One shared config:** OD 09:45 S45 k3, flat 13:30, risk 1% (TFW 0.75%): 12 of 13 PASS (CTI 1-Step fails);
2024-26 sum $153,800/yr for one account at each firm.

**Combinations (one account per firm, per-firm configs, subset chosen on 2016-23):**

| Cash budget | Firms | 2016-20 | 2021-23 | 2024-26 | Cash used | ROI |
|---|---|---|---|---|---|---|
| $5K | FundingPips | 7,705 | 28,534 | 32,198 | 2,116 | 1522% |
| $10K | WSFunded, CTI 1-Step, Goat 2-Step, TFW | 22,674 | 83,990 | 73,670 | 9,555 | 771% |
| $15K | FundingPips, FunderPro, WSFunded, CTI 2-Step, Monevis, TFW | 44,589 | 166,145 | 149,587 | 14,314 | 1045% |
| $20K | FundingPips, FunderPro, Funded Squad, CTI 2-Step, Monevis, TFW | 48,342 | 173,633 | 167,819 | 16,402 | 1023% |
| $30K | FundingPips, FunderPro, Funded Squad, CTI 2-Step, Goat 2-Step, Monevis | 40,684 | 181,614 | 172,917 | 15,524 | 1114% |

Flags: 2016-20 is 4-5x weaker than 2021-26 for every firm. Fees are at list price (promos are cheaper). FundingPips bans
VPN/VPS (bot must run on Jx's own PC/IP); Goat bans VPS from 6 Oct 2026; Ment bans EAs used to copy trades;
same-strategy-at-several-firms clauses are not modelled; all firm facts are official renders or third-party as noted
in Stage 0 notes.

## Addendum B (2026-12-17, before running; new programs from renders `cfd51`/`cfd52`)
Jx asked for more firms. Stage 0 on the firms not yet screened (sources: PropFirmMatch firm, rules and challenge
pages; official help pages where they rendered):
- **OUT:** RZR Funded / Hantec Trader (Malaysia restricted); Top One Trader (EAs only in the challenge, not funded;
  external API banned); Orion Funded (autonomous systems banned); Alpha Capital (autonomous EAs banned); BEM Funding
  (automated/non-discretionary execution banned); Instant Funding (PFM rules text says EAs/bots not permitted);
  QT Funded (delisted by PropFirmMatch for payout complaints, CFDDEEP Stage 0); Moneta, Monevis site and Evercrest
  (Cloudflare, not worked around; Monevis already priced).
- **IN (priced with the same grid, selection and gates; script `scripts/cfddeep3_20261217.py`):**
  - Tradeify FX (founded Sep 2026, Saint Lucia; official help "Trading rules overview" and "The Live Program"; Malaysia
    not restricted): own-coded EAs allowed (source may be requested); 2-Step Lite 100K $332 list (8%/5%, no daily
    limit, 4% static, 50% best day in evaluations; funded daily payouts, 3% buffer, max 3% per payout, +1% new profit);
    1-Step Daily 100K $429 (10%, 4% static, 4% buffer); Classic 100K $915 (5%/10% as listed, 3% daily, 10% static,
    biweekly modelled). **Live Program (all plans):** after 5 payouts the funded account becomes a Live account (5% static
    floor that moves to the start at the first Live payout, 3% daily, 1% buffer, 90%, daily payouts); no purchases while
    Live; a Live breach starts a 3-month cooldown. Modelled as written (simulator extended: `live`, `cap_keep`, evaluation
    consistency; existing programs unchanged, self-test OK). News window ±5 min (funded) is not modelled.
  - Atmos Funded (Cyprus, 2024; Malaysia accepted, MYR/FPX payments): own EAs allowed; 85% margin cap on one asset ->
    leverage 8x (indices 1:10). Standard 2-Step 100K $549 (10%/5%, 5% daily, 10% static, bi-weekly, 3 profitable days);
    Instant 100K $649 (3% daily, 5% trailing equity locking at start, 20% consistency, bi-weekly); Nova 1-Step 100K
    (5% target, 4% daily, 8% trailing locking at start; on-demand after 7 days of +0.5%; per-symbol 1% daily risk ->
    risk capped at 0.75%): PFM shows $5 (promo; real fee unknown), **priced at an assumed $549** and flagged.
  - Hola Prime (Hong Kong, 2024; Malaysia not restricted): EAs only with a paid MT5 add-on (price unknown, **assumed
    +20% of the fee**, flagged); 2% max risk per idea (our ≤1% fits). 1-Step Prime 100K $549 (10%, 3% daily, 6%
    static), 2-Step Prime 100K $519 (8%/5%, 5%, 10%), 2-Step Lite 100K $399 (8%/4%, 3%, 8%); bi-weekly, 3 profitable days.
Combinations are formed among these 9 only (the earlier 13 are not re-run).

## Results, Addendum B (2026-12-17)
Output `docs/jx_runs/cfddeep3_20261217.txt`; command `uv run python -m scripts.cfddeep3_20261217`.

| Program (100K) | Chosen config | 2016-20 | 2021-23 | 2024-26 | Cash | ROI | Fade control 2024-26 | Verdict |
|---|---|---|---|---|---|---|---|---|
| Atmos Instant ($649) | OD 09:35 S30 k4 flat 13:30, 1% | 9,978 | 31,011 | 36,307 | 9,086 | 400% | -5,262 | PASS |
| Hola Prime 2-Step Prime (fee +20% assumed) | OD 09:50 S20 k6, 1% | 7,409 | 27,867 | 35,858 | 4,982 | 720% | 25,690 | PASS |
| Hola Prime 2-Step Lite (fee +20% assumed) | OD 09:50 S20 k6, 1% | 6,844 | 29,025 | 32,762 | 2,873 | 1140% | 11,572 | PASS |
| Tradeify FX Classic ($915) | OD 09:50 S20 k6, 1% | 4,106 | 20,764 | 24,173 | 4,720 | 512% | 10,192 | PASS |
| Hola Prime 1-Step Prime (fee +20% assumed) | OD 09:50 S20 k6, 1% | 8,758 | 22,306 | 23,964 | 6,623 | 362% | 9,002 | PASS |
| Atmos Standard 2-Step ($549) | OD 09:50 S20 k6, 1% | 5,432 | 23,744 | 20,688 | 1,647 | 1256% | 12,157 | PASS |
| Atmos Nova (fee assumed $549) | OD 09:50 S20 k6 flat 12:00, 0.75% | 911 | 9,759 | 11,112 | 4,392 | 253% | 5,908 | PASS |
| Tradeify FX 2-Step Lite ($332) | OD 10:30 S60 k2, 1% | 764 | 5,692 | 2,631 | 2,324 | 113% | | fail (< $3K) |
| Tradeify FX 1-Step Daily ($429) | ORB30 S45 k6, 1% | 2,085 | 10,021 | -1,081 | 12,128 | | | fail |

The 4% static floor kills Tradeify's cheap plans. Atmos Instant is the only firm so far where the fade control loses
(trailing floor + 20% consistency punish a random signal), so there the signal itself matters. Shared config among
these (ORB30 S45 k6): 5 of 7 pass, $39,494/yr; the per-firm configs are much better. Combinations (per-firm
configs): $15K budget -> Atmos Instant + Hola 2-Step Prime $72,166/yr 2024-26 (cash $8,227); $30K -> 5 firms
$149,580/yr (cash $18,142). Flags: Hola add-on price and Atmos Nova fee are assumptions; Tradeify FX is 3 months old
and forces a move to Live after 5 payouts; news windows (±2-5 min) are not modelled.

## Combinations over all 20 PASS programs (run 2 + Addendum B; same pre-registered method; re-run identical)
`uv run python -m scripts.cfddeep2_union_20261217` -> `docs/jx_runs/cfddeep2_union_20261217.txt`.

| Cash budget | Firms (one 100K account each) | 2016-20 | 2021-23 | 2024-26 | Cash used | ROI |
|---|---|---|---|---|---|---|
| $5K | FundingPips | 7,705 | 28,534 | 32,198 | 2,116 | 1522% |
| $10K | WSFunded, CTI 1-Step, Goat 2-Step, TFW | 22,674 | 83,990 | 73,670 | 9,555 | 771% |
| $15K | FundingPips, FunderPro, WSFunded, Monevis, TFW, Hola 2-Step Prime* | 47,560 | 163,813 | 157,136 | 14,535 | 1081% |
| $20K | FundingPips, Funded Squad, Monevis, TFW, Hola 2-Step Prime*, Hola 2-Step Lite* | 51,548 | 172,220 | 188,889 | 18,502 | 1021% |
| $30K | FundingPips, Funded Squad, Monevis, Atmos Instant, Hola 2-Step Prime*, Hola 2-Step Lite* | 48,313 | 182,437 | 201,944 | 20,247 | 997% |

*Hola Prime EA add-on price assumed (+20%).
