// LtfSweepZ: the friend's strategy Z (strategies/ltf_sweep.py, default settings) as a NinjaTrader 8 strategy, so the
// Lucid account can run without CrossTrade ($49/mo). Checked offline only (mono + stand-ins, scripts/zport_cs_check.py and
// scripts/zport_nt_emulate.py); never compiled or run inside NinjaTrader itself.
//
// The logic is a line-for-line translation of scripts/zport_parity.py `Stream`, which reproduces the research/live-bot
// order generator exactly (same time, side, entry, stop, target) on every order 2016-2026: docs/jx_runs/zport_parity.txt.
// What that check cannot cover is NinjaTrader itself (bar time stamps, order handling): run it on Sim next to the
// Python bot / forward_822 `ltf_sweep` rows for 2+ weeks before any money (ninjatrader/README.md).
//
// Rules (Z defaults): pool = high/low of the previous 4 completed 15-minute candles (24h data, empty candles skipped);
// sweep 09:30-15:00 ET = a 1m bar wicks > 0.25 pt through the pool and closes back inside; then the first 1m CHoCH the
// other way within 29 minutes (close through the last confirmed 2-bar swing, against the trend); limit at the midpoint
// of the last 1m fair value gap (>= 0.5 pt) between the sweep and the CHoCH; stop 1 pt beyond the leg's extreme;
// target 1R; risk 1-120 pts; order live from the CHoCH bar's close until 15:30 ET; flat 16:00 ET; one order per day.
// Size = floor(RiskUsd / (stop distance x point value)), clamped to the Lucid ceiling (eval 40; funded 20/30/40).
// Chart / data series: MNQ, 1 Minute, Trading Hours "CME US Index Futures ETH" (24h). Load at least 3 days.
#region Using declarations
using System;
using System.Collections.Generic;
using System.ComponentModel.DataAnnotations;
using NinjaTrader.Cbi;
using NinjaTrader.Data;
using NinjaTrader.NinjaScript;
#endregion

namespace NinjaTrader.NinjaScript.Strategies
{
    public class LtfSweepZ : Strategy
    {
        private static readonly TimeZoneInfo Eastern = FindEastern();
        private const string Sig = "Z";

        // 15-minute pool candles (all hours)
        private DateTime curKey = DateTime.MinValue;
        private double curHi, curLo;
        private readonly List<double[]> done15 = new List<double[]>();   // {high, low}, last LookbackCandles kept

        // the day's session bars (09:30-16:00 ET)
        private DateTime day = DateTime.MinValue;
        private readonly List<DateTime> t = new List<DateTime>();
        private readonly List<double> h = new List<double>(), lo = new List<double>(), cl = new List<double>();
        private double? pendHi, pendLo;
        private int trend;
        private readonly List<double[]> sweeps = new List<double[]>();   // {bar, dir, extreme}
        private readonly List<double[]> gaps = new List<double[]>();     // {bar, dir, top, bottom}
        private bool sent;
        private Order entryOrder;

        private static TimeZoneInfo FindEastern()
        {
            try { return TimeZoneInfo.FindSystemTimeZoneById("Eastern Standard Time"); }   // Windows (NinjaTrader)
            catch (TimeZoneNotFoundException) { return TimeZoneInfo.FindSystemTimeZoneById("America/New_York"); }
        }

        protected override void OnStateChange()
        {
            if (State == State.SetDefaults)
            {
                Name = "LtfSweepZ";
                Description = "Friend's strategy Z (ltf_sweep defaults): 15m pool sweep, 1m CHoCH, 1m FVG midpoint, 1R";
                Calculate = Calculate.OnBarClose;
                EntriesPerDirection = 1;
                EntryHandling = EntryHandling.AllEntries;
                IsExitOnSessionCloseStrategy = true;             // safety net only: flat at 16:00 ET is done below; this
                ExitOnSessionCloseSeconds = 30;                  // also flattens before a holiday early close (ETH template)
                TimeInForce = TimeInForce.Day;                   // as the Python bot: an entry never survives a session break
                BarsRequiredToTrade = 0;
                StartBehavior = StartBehavior.WaitUntilFlat;
                RealtimeErrorHandling = RealtimeErrorHandling.StopCancelClose;
                LookbackCandles = 4; SessionStart = 570; SessionEnd = 900; EntryDeadline = 930; ExitMinute = 960;
                MinPenetration = 0.25; MinFvgSize = 0.5; ConfirmWithinBars = 30; StopBuffer = 1.0; TargetR = 1.0;
                SwingN = 2; MinRiskPoints = 1.0; MaxRiskPoints = 120.0;
                RiskUsd = 1300.0; MaxContracts = 40; ScalingPlan = false; AccountStart = 50000.0;
            }
        }

        protected override void OnBarUpdate()
        {
            if (BarsInProgress != 0 || CurrentBar < 1)
                return;
            // NinjaTrader stamps a bar at its CLOSE in the PC's time zone; the Python model uses the bar's OPEN in New York.
            // SpecifyKind: ConvertTime throws if a Local/Utc-kind time is converted from a different source zone.
            DateTime openEt = TimeZoneInfo.ConvertTime(DateTime.SpecifyKind(Time[0].AddMinutes(-1), DateTimeKind.Unspecified),
                                                       Core.Globals.GeneralOptions.TimeZoneInfo, Eastern);
            double o = Open[0], hi = High[0], low = Low[0], c = Close[0];

            // --- 15-minute pool: extreme of the previous LookbackCandles completed candles ---
            DateTime key = new DateTime(openEt.Year, openEt.Month, openEt.Day, openEt.Hour, openEt.Minute / 15 * 15, 0);
            if (key != curKey)
            {
                if (curKey != DateTime.MinValue)
                {
                    done15.Add(new[] { curHi, curLo });
                    while (done15.Count > LookbackCandles) done15.RemoveAt(0);
                }
                curKey = key; curHi = hi; curLo = low;
            }
            else { curHi = Math.Max(curHi, hi); curLo = Math.Min(curLo, low); }
            bool full = done15.Count >= LookbackCandles;
            double poolHi = double.NaN, poolLo = double.NaN;
            if (full)
            {
                poolHi = double.MinValue; poolLo = double.MaxValue;
                foreach (double[] x in done15) { poolHi = Math.Max(poolHi, x[0]); poolLo = Math.Min(poolLo, x[1]); }
            }

            int m = openEt.Hour * 60 + openEt.Minute;
            ManageOpen(m);
            if (m < SessionStart || m > ExitMinute)
                return;
            if (openEt.Date != day)
                NewDay(openEt.Date);
            int k = t.Count;
            t.Add(openEt); h.Add(hi); lo.Add(low); cl.Add(c);

            // 1. structure break on this bar's close (swings confirmed BY this bar are absorbed after)
            int choch = 0;
            if (pendHi.HasValue && c > pendHi.Value)
            {
                if (trend < 0) choch = 1;
                trend = 1; pendHi = null;
            }
            else if (pendLo.HasValue && c < pendLo.Value)
            {
                if (trend > 0) choch = -1;
                trend = -1; pendLo = null;
            }
            // 2. swing at bar k-n, confirmed now
            int n = SwingN, s = k - n;
            if (s >= n)
            {
                bool isHi = true, isLo = true;
                for (int j = 1; j <= n; j++)
                {
                    isHi &= h[s] > h[s - j] && h[s] > h[s + j];
                    isLo &= lo[s] < lo[s - j] && lo[s] < lo[s + j];
                }
                if (isHi) pendHi = h[s];
                if (isLo) pendLo = lo[s];
            }
            // 3. fair value gap confirmed by this bar
            if (k >= 2)
            {
                if (low - h[k - 2] > 0 && low - h[k - 2] >= MinFvgSize) gaps.Add(new double[] { k, 1, low, h[k - 2] });
                if (lo[k - 2] - hi > 0 && lo[k - 2] - hi >= MinFvgSize) gaps.Add(new double[] { k, -1, lo[k - 2], hi });
            }
            // 4. a CHoCH resolves every waiting sweep of its direction (its first CHoCH after the sweep)
            if (choch != 0)
            {
                var keep = new List<double[]>();
                foreach (double[] sw in sweeps)
                {
                    int i = (int)sw[0], d = (int)sw[1];
                    if (d != choch) { keep.Add(sw); continue; }
                    if ((t[k] - t[i]).TotalMinutes > ConfirmWithinBars - 1)
                        continue;
                    if (!sent)
                        TryOrder(i, d, sw[2], k);
                }
                sweeps.Clear(); sweeps.AddRange(keep);
            }
            // 5. sweep on this bar (waits for a later CHoCH)
            if (m <= SessionEnd)
            {
                if (!double.IsNaN(poolHi) && hi > poolHi + MinPenetration && c < poolHi)
                    sweeps.Add(new double[] { k, -1, hi });
                else if (!double.IsNaN(poolLo) && low < poolLo - MinPenetration && c > poolLo)
                    sweeps.Add(new double[] { k, 1, low });
            }
        }

        private void NewDay(DateTime d)
        {
            day = d; t.Clear(); h.Clear(); lo.Clear(); cl.Clear();
            pendHi = null; pendLo = null; trend = 0; sweeps.Clear(); gaps.Clear(); sent = false; entryOrder = null;
        }

        private void TryOrder(int i, int d, double ext, int k)
        {
            double[] g = null;
            foreach (double[] x in gaps)
                if ((int)x[1] == d && i < (int)x[0] && (int)x[0] <= k) g = x;
            if (g == null) return;
            double entry = (g[2] + g[3]) / 2.0, stop;
            if (d == 1)
            {
                double mn = ext;
                for (int j = i; j <= k; j++) mn = Math.Min(mn, lo[j]);
                stop = mn - StopBuffer;
                if (stop >= entry) return;
            }
            else
            {
                double mx = ext;
                for (int j = i; j <= k; j++) mx = Math.Max(mx, h[j]);
                stop = mx + StopBuffer;
                if (stop <= entry) return;
            }
            double risk = Math.Abs(entry - stop);
            if (risk < MinRiskPoints || risk > MaxRiskPoints) return;
            DateTime validFrom = t[k].AddMinutes(1);
            if (validFrom.Hour * 60 + validFrom.Minute > EntryDeadline) return;
            sent = true;                                         // one order per day, also while replaying history
            Send(d, entry, stop, entry + d * TargetR * risk, validFrom);
        }

        private void Send(int d, double entry, double stop, double target, DateTime validFromEt)
        {
            // As the Python bot: entry on the tick grid (buy rounds down, sell up), brackets a whole number of ticks away.
            double tick = TickSize, steps = entry / tick;
            double e = Math.Abs(steps - Math.Round(steps)) < 1e-9 ? Math.Round(steps) * tick
                     : (d == 1 ? Math.Floor(steps) : Math.Ceiling(steps)) * tick;
            int stopTicks = (int)Math.Round(Math.Abs(e - stop) / tick), tgtTicks = (int)Math.Round(Math.Abs(target - e) / tick);
            if (stopTicks < 1 || tgtTicks < 1) return;
            int qty = (int)(RiskUsd / (stopTicks * tick * Instrument.MasterInstrument.PointValue));
            qty = Math.Min(qty, Ceiling());
            string line = string.Format("{0:yyyy-MM-dd HH:mm} ET {1} {2} @ {3} stop {4} target {5} (model entry {6:F3})",
                                        validFromEt, d == 1 ? "BUY" : "SELL", qty, e, e - d * stopTicks * tick,
                                        e + d * tgtTicks * tick, entry);
            if (qty < 1) { Print("Z skipped (under one contract): " + line); return; }
            if (State != State.Realtime) { Print("Z (history, not sent): " + line); return; }
            // As the backtest (skip_marketable_entries): if the market is already through the limit when the order would
            // go in, the retracement it waits for never happened -- skip. With Calculate.OnBarClose this runs on the
            // first tick of the next bar, so bid/ask here stand for that bar's open. Those trades lost $30.5K over
            // 2016-23 at $1,300 (docs/jx_runs/zport_nt_emulate.txt).
            double px = d == 1 ? GetCurrentAsk() : GetCurrentBid();
            if (px > 0 && (d == 1 ? px < e : px > e)) { Print("Z skipped (market already through the entry): " + line); return; }
            SetStopLoss(Sig, CalculationMode.Price, e - d * stopTicks * tick, false);
            SetProfitTarget(Sig, CalculationMode.Price, e + d * tgtTicks * tick);
            entryOrder = d == 1 ? EnterLongLimit(0, true, qty, e, Sig) : EnterShortLimit(0, true, qty, e, Sig);
            Print("Z SENT: " + line);
        }

        private int Ceiling()
        {
            if (!ScalingPlan) return MaxContracts;
            double profit;
            try { profit = Account.Get(AccountItem.NetLiquidation, Currency.UsDollar) - AccountStart; }
            catch { Print("Z: could not read the account balance; using MaxContracts"); return MaxContracts; }
            int cap = profit < 1000 ? 20 : (profit < 2000 ? 30 : 40);   // LucidFlex 50K funded ladder (Lucid 12945808)
            return Math.Min(cap, MaxContracts);
        }

        private void ManageOpen(int m)
        {
            if (State != State.Realtime) return;
            // Holiday early close (13:00 ET halt): no bar arrives at 15:30, so cancel at the session's last bar instead of
            // letting the entry rest until the 18:00 reopen. (The position itself: IsExitOnSessionCloseStrategy.)
            if (Bars.IsLastBarOfSession && entryOrder != null
                && (entryOrder.OrderState == OrderState.Working || entryOrder.OrderState == OrderState.Accepted
                    || entryOrder.OrderState == OrderState.PartFilled))
            {
                CancelOrder(entryOrder); Print("Z: entry cancelled at the session's last bar (early close)");
            }
            // At the deadline cancel whatever of the entry is still working, also the unfilled rest of a part fill.
            if (m + 1 >= EntryDeadline && entryOrder != null
                && (entryOrder.OrderState == OrderState.Working || entryOrder.OrderState == OrderState.Accepted
                    || entryOrder.OrderState == OrderState.PartFilled))
            {
                CancelOrder(entryOrder); Print("Z: unfilled order cancelled at the entry deadline");
            }
            if (m + 1 >= ExitMinute && m < ExitMinute + 60 && Position.MarketPosition != MarketPosition.Flat)
            {
                ExitLong("Flat", Sig); ExitShort("Flat", Sig); Print("Z: flat at the close");
            }
        }

        protected override void OnOrderUpdate(Order order, double limitPrice, double stopPrice, int quantity, int filled,
                                              double averageFillPrice, OrderState orderState, DateTime time, ErrorCode error,
                                              string comment)
        {
            if (order.Name != Sig) return;
            if (orderState == OrderState.Rejected || orderState == OrderState.Cancelled || orderState == OrderState.Filled)
                entryOrder = null;
            else if (entryOrder == null)
                entryOrder = order;                              // NinjaTrader's advice: keep the reference from OnOrderUpdate
        }

        #region Properties
        [NinjaScriptProperty, Range(1, 20), Display(Name = "Pool candles (15m)", Order = 1, GroupName = "Z rules")]
        public int LookbackCandles { get; set; }
        [NinjaScriptProperty, Range(0, 1439), Display(Name = "Session start (ET minute)", Order = 2, GroupName = "Z rules")]
        public int SessionStart { get; set; }
        [NinjaScriptProperty, Range(0, 1439), Display(Name = "Last sweep (ET minute)", Order = 3, GroupName = "Z rules")]
        public int SessionEnd { get; set; }
        [NinjaScriptProperty, Range(0, 1439), Display(Name = "Entry deadline (ET minute)", Order = 4, GroupName = "Z rules")]
        public int EntryDeadline { get; set; }
        [NinjaScriptProperty, Range(0, 1439), Display(Name = "Flat (ET minute)", Order = 5, GroupName = "Z rules")]
        public int ExitMinute { get; set; }
        [NinjaScriptProperty, Range(0, 100), Display(Name = "Min penetration (pts)", Order = 6, GroupName = "Z rules")]
        public double MinPenetration { get; set; }
        [NinjaScriptProperty, Range(0, 100), Display(Name = "Min FVG size (pts)", Order = 7, GroupName = "Z rules")]
        public double MinFvgSize { get; set; }
        [NinjaScriptProperty, Range(1, 500), Display(Name = "CHoCH within (bars)", Order = 8, GroupName = "Z rules")]
        public int ConfirmWithinBars { get; set; }
        [NinjaScriptProperty, Range(0, 100), Display(Name = "Stop buffer (pts)", Order = 9, GroupName = "Z rules")]
        public double StopBuffer { get; set; }
        [NinjaScriptProperty, Range(0.1, 10), Display(Name = "Target (R)", Order = 10, GroupName = "Z rules")]
        public double TargetR { get; set; }
        [NinjaScriptProperty, Range(1, 10), Display(Name = "Swing bars each side", Order = 11, GroupName = "Z rules")]
        public int SwingN { get; set; }
        [NinjaScriptProperty, Range(0, 1000), Display(Name = "Min risk (pts)", Order = 12, GroupName = "Z rules")]
        public double MinRiskPoints { get; set; }
        [NinjaScriptProperty, Range(0, 1000), Display(Name = "Max risk (pts)", Order = 13, GroupName = "Z rules")]
        public double MaxRiskPoints { get; set; }
        [NinjaScriptProperty, Range(1, 100000), Display(Name = "Risk per trade (USD)", Order = 14, GroupName = "Size")]
        public double RiskUsd { get; set; }
        [NinjaScriptProperty, Range(1, 200), Display(Name = "Max contracts", Order = 15, GroupName = "Size")]
        public int MaxContracts { get; set; }
        [NinjaScriptProperty, Display(Name = "Lucid funded ladder (20/30/40)", Order = 16, GroupName = "Size")]
        public bool ScalingPlan { get; set; }
        [NinjaScriptProperty, Range(0, 10000000), Display(Name = "Account start balance", Order = 17, GroupName = "Size")]
        public double AccountStart { get; set; }
        #endregion
    }
}
