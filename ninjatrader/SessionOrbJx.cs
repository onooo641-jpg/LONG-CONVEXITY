// SessionOrbJx: Jx's #829 session opening-range retest as a NinjaTrader 8 strategy (no CrossTrade needed).
// Port of strategies/session_orb.py (1.25R, one trade per session per day). DRAFT: compiled and tested by nobody yet.
// Before any money: run it on a Sim account for 2+ weeks and compare every trade with the forward log (forward_822).
//
// Defaults = the ES NY 15m stream (#883 pick): MES, range 09:30-09:45 ET, range 8-60 pts, entry deadline 12:00 ET,
// flat 15:55 ET, target 1.25 x range, stop at the opposite edge, contracts = floor(risk / (range x point value)).
// LONDON: OpenMinute 180, RangeMinutes 30, DeadlineMinute 330, FlatMinute 510. ASIA (crosses midnight) is not supported.
// Chart / strategy data series: 1 Minute, Trading Hours "<Use instrument settings>" or a 24h template.
#region Using declarations
using System;
using System.ComponentModel;
using System.ComponentModel.DataAnnotations;
using NinjaTrader.Cbi;
using NinjaTrader.Data;
using NinjaTrader.NinjaScript;
#endregion

namespace NinjaTrader.NinjaScript.Strategies
{
    public class SessionOrbJx : Strategy
    {
        private static readonly TimeZoneInfo Eastern = TimeZoneInfo.FindSystemTimeZoneById("Eastern Standard Time");
        private DateTime day = DateTime.MinValue;
        private double hi, lo;
        private int rangeBars;
        private bool signalled, done;
        private Order entryOrder;

        protected override void OnStateChange()
        {
            if (State == State.SetDefaults)
            {
                Name = "SessionOrbJx";
                Description = "Jx #829 session opening-range retest (1.25R), one trade per day";
                Calculate = Calculate.OnBarClose;
                EntriesPerDirection = 1;
                EntryHandling = EntryHandling.AllEntries;
                IsExitOnSessionCloseStrategy = true;
                ExitOnSessionCloseSeconds = 60;
                BarsRequiredToTrade = 0;
                StartBehavior = StartBehavior.WaitUntilFlat;
                RealtimeErrorHandling = RealtimeErrorHandling.StopCancelClose;
                OpenMinute = 570; RangeMinutes = 15; DeadlineMinute = 720; FlatMinute = 955;
                TargetR = 1.25; MinRange = 8.0; MaxRange = 60.0; RiskUsd = 900.0; MaxContracts = 20;
            }
        }

        protected override void OnBarUpdate()
        {
            if (BarsInProgress != 0 || CurrentBar < 1)
                return;
            // NinjaTrader stamps a bar at its CLOSE in the PC's time zone; the Python model uses the bar's OPEN in New York.
            DateTime openEt = TimeZoneInfo.ConvertTime(Time[0].AddMinutes(-1), Core.Globals.GeneralOptions.TimeZoneInfo, Eastern);
            int m = openEt.Hour * 60 + openEt.Minute;
            if (openEt.Date != day)
            {
                day = openEt.Date; hi = double.MinValue; lo = double.MaxValue; rangeBars = 0;
                signalled = false; done = false; entryOrder = null;
            }
            if (m + 1 >= FlatMinute && Position.MarketPosition != MarketPosition.Flat)
            {
                ExitLong("Flat", "ORB"); ExitShort("Flat", "ORB");
            }
            if (done || m < OpenMinute)
                return;
            if (m < OpenMinute + RangeMinutes)                         // building the range
            {
                hi = Math.Max(hi, High[0]); lo = Math.Min(lo, Low[0]); rangeBars++;
                return;
            }
            if (signalled)                                             // order working: expire it at the deadline
            {
                if (m + 1 >= DeadlineMinute && Position.MarketPosition == MarketPosition.Flat && entryOrder != null)
                {
                    CancelOrder(entryOrder); done = true;
                }
                return;
            }
            if (m + 2 > DeadlineMinute || rangeBars < 0.8 * RangeMinutes) // order would start at/after the deadline
            {
                done = true; return;
            }
            double h = hi - lo;
            if (h < MinRange || h > MaxRange) { done = true; return; }
            int dir = Close[0] > hi ? 1 : (Close[0] < lo ? -1 : 0);
            if (dir == 0)
                return;
            int qty = Math.Min(MaxContracts, (int)Math.Floor(RiskUsd / (h * Instrument.MasterInstrument.PointValue)));
            if (qty < 1) { done = true; return; }
            double entry = dir == 1 ? hi : lo;
            double stop = dir == 1 ? lo : hi;
            double target = Instrument.MasterInstrument.RoundToTickSize(entry + dir * TargetR * h);
            SetStopLoss("ORB", CalculationMode.Price, stop, false);
            SetProfitTarget("ORB", CalculationMode.Price, target);
            entryOrder = dir == 1 ? EnterLongLimit(0, true, qty, entry, "ORB") : EnterShortLimit(0, true, qty, entry, "ORB");
            signalled = true;
            Print(string.Format("{0:yyyy-MM-dd HH:mm} ET {1} {2} @ {3} stop {4} target {5} range {6:F2}",
                                openEt, dir == 1 ? "BUY" : "SELL", qty, entry, stop, target, h));
        }

        protected override void OnOrderUpdate(Order order, double limitPrice, double stopPrice, int quantity, int filled,
                                              double averageFillPrice, OrderState orderState, DateTime time, ErrorCode error,
                                              string comment)
        {
            if (order.Name == "ORB" && (orderState == OrderState.Rejected || orderState == OrderState.Cancelled))
                entryOrder = null;
        }

        #region Properties
        [NinjaScriptProperty, Range(0, 1439), Display(Name = "Open minute (ET)", Order = 1, GroupName = "Session")]
        public int OpenMinute { get; set; }
        [NinjaScriptProperty, Range(1, 240), Display(Name = "Range minutes", Order = 2, GroupName = "Session")]
        public int RangeMinutes { get; set; }
        [NinjaScriptProperty, Range(0, 1439), Display(Name = "Entry deadline minute (ET)", Order = 3, GroupName = "Session")]
        public int DeadlineMinute { get; set; }
        [NinjaScriptProperty, Range(0, 1439), Display(Name = "Flat minute (ET)", Order = 4, GroupName = "Session")]
        public int FlatMinute { get; set; }
        [NinjaScriptProperty, Range(0.1, 10), Display(Name = "Target (x range)", Order = 5, GroupName = "Trade")]
        public double TargetR { get; set; }
        [NinjaScriptProperty, Range(0, 10000), Display(Name = "Min range (points)", Order = 6, GroupName = "Trade")]
        public double MinRange { get; set; }
        [NinjaScriptProperty, Range(0, 10000), Display(Name = "Max range (points)", Order = 7, GroupName = "Trade")]
        public double MaxRange { get; set; }
        [NinjaScriptProperty, Range(1, 100000), Display(Name = "Risk per trade (USD)", Order = 8, GroupName = "Trade")]
        public double RiskUsd { get; set; }
        [NinjaScriptProperty, Range(1, 200), Display(Name = "Max contracts (Lucid scaling)", Order = 9, GroupName = "Trade")]
        public int MaxContracts { get; set; }
        #endregion
    }
}
