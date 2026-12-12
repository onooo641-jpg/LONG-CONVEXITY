// Minimal stand-ins for the NinjaTrader 8 types the two strategies use, so they compile and run outside NinjaTrader
// (mono mcs). Only for the offline logic check in scripts/zport_cs_check.py; NOT NinjaTrader's real behaviour.
using System;
using System.Collections.Generic;

namespace NinjaTrader.Core
{
    public class GeneralOptionsC { public TimeZoneInfo TimeZoneInfo = TimeZoneInfo.Utc; }
    public static class Globals { public static GeneralOptionsC GeneralOptions = new GeneralOptionsC(); }
}
namespace NinjaTrader.Data { }
namespace NinjaTrader.Cbi
{
    public enum OrderState { Accepted, Working, PartFilled, Filled, Cancelled, Rejected }
    public enum MarketPosition { Flat, Long, Short }
    public enum ErrorCode { NoError }
    public enum AccountItem { NetLiquidation }
    public enum Currency { UsDollar }
    public class Order { public string Name; public OrderState OrderState = OrderState.Working; public int Dir, Qty; public double Price; }
    public class Account { public double Value = 50000; public double Get(AccountItem i, Currency c) { return Value; } }
    public class MasterInstrument { public double PointValue = 2.0; public double TickSize = 0.25;
        public double RoundToTickSize(double p) { return Math.Round(p / TickSize) * TickSize; } }
    public class Instrument { public MasterInstrument MasterInstrument = new MasterInstrument(); }
    public class Position { public MarketPosition MarketPosition = MarketPosition.Flat; }
}
namespace NinjaTrader.NinjaScript
{
    using NinjaTrader.Cbi;
    public enum State { SetDefaults, Configure, Historical, Realtime, Terminated }
    public enum Calculate { OnBarClose, OnEachTick }
    public enum EntryHandling { AllEntries, UniqueEntries }
    public enum StartBehavior { WaitUntilFlat, ImmediatelySubmit }
    public enum RealtimeErrorHandling { StopCancelClose, IgnoreAllErrors }
    public enum CalculationMode { Price, Ticks, Currency }
    public enum TimeInForce { Day, Gtc }
    public class BarsC { public bool IsLastBarOfSession; }
    [AttributeUsage(AttributeTargets.Property)] public class NinjaScriptPropertyAttribute : Attribute { }
    public class Series<T> { public List<T> V = new List<T>(); public T this[int barsAgo] { get { return V[V.Count - 1 - barsAgo]; } } }
    public abstract class Strategy
    {
        public string Name, Description;
        public Calculate Calculate; public int EntriesPerDirection; public EntryHandling EntryHandling;
        public bool IsExitOnSessionCloseStrategy; public int ExitOnSessionCloseSeconds; public int BarsRequiredToTrade;
        public StartBehavior StartBehavior; public RealtimeErrorHandling RealtimeErrorHandling; public TimeInForce TimeInForce;
        public BarsC Bars = new BarsC();   // IsLastBarOfSession needs look-ahead: always false here (the gap rule above stands in)
        public State State = State.SetDefaults;
        public int BarsInProgress = 0, CurrentBar = -1;
        public Series<DateTime> Time = new Series<DateTime>();
        public Series<double> Open = new Series<double>(), High = new Series<double>(), Low = new Series<double>(), Close = new Series<double>();
        public Instrument Instrument = new Instrument();
        public Position Position = new Position();
        public Account Account = new Account();
        public double TickSize { get { return Instrument.MasterInstrument.TickSize; } }
        public List<string> Printed = new List<string>();
        public void Print(string s) { Printed.Add(s); }
        // ---- order emulation (scripts/zport_nt_emulate.py). Off: orders are only recorded, as before. ----
        // On: the strategy runs as State.Realtime and a simple fill model stands in for NinjaTrader's Sim, with the
        // research engine's conventions (entry limit filled when price trades one tick through it, or at the open when
        // the bar opens beyond it; stop on touch, 1 tick slippage, at the open if gapped; target one tick through, not
        // on the fill bar unless the bar opened at/through the entry; stop first when both are hit in one bar; a flatten
        // fills at the next bar's open). It tests the strategy's order handling, not NinjaTrader.
        public bool Emulate;
        public double NextOpen;      // harness: the next bar's open, standing in for bid/ask on the next bar's first tick
        public double GetCurrentAsk() { return NextOpen; }
        public double GetCurrentBid() { return NextOpen; }
        public List<string> Trades = new List<string>();
        Order working; bool workingFresh; double stopPx = double.NaN, tgtPx = double.NaN;
        int posDir, posQty; double posPx; DateTime posTime; bool pendingFlat;
        public void SetStopLoss(string n, CalculationMode m, double v, bool b) { stopPx = v; }
        public void SetProfitTarget(string n, CalculationMode m, double v) { tgtPx = v; }
        Order Enter(int d, int q, double p, string n)
        {
            var o = new Order { Name = n, Dir = d, Qty = q, Price = p, OrderState = OrderState.Working };
            if (Emulate) { if (working != null || posDir != 0) throw new Exception("second entry while one is live"); working = o; workingFresh = true; }
            return o;
        }
        public Order EnterLongLimit(int i, bool l, int q, double p, string n) { return Enter(1, q, p, n); }
        public Order EnterShortLimit(int i, bool l, int q, double p, string n) { return Enter(-1, q, p, n); }
        public void ExitLong(string a, string b) { if (posDir == 1) pendingFlat = true; }
        public void ExitShort(string a, string b) { if (posDir == -1) pendingFlat = true; }
        public void CancelOrder(Order o)
        {
            if (o != working) return;
            working = null; o.OrderState = OrderState.Cancelled;
            OnOrderUpdate(o, o.Price, 0, o.Qty, 0, 0, OrderState.Cancelled, DateTime.MinValue, ErrorCode.NoError, "");
        }
        void ClosePos(DateTime t, double px, string why)
        {
            Trades.Add(string.Format(System.Globalization.CultureInfo.InvariantCulture, "TRADE {0:yyyy-MM-dd HH:mm} {1} {2} {3} {4:yyyy-MM-dd HH:mm} {5} {6}",
                posTime, posDir, posQty, posPx, t, px, why));
            posDir = 0; posQty = 0; pendingFlat = false; Position.MarketPosition = MarketPosition.Flat;
        }
        void Step(DateTime t, double o, double h, double l, double c)
        {
            const double tk = 0.25;
            if (pendingFlat && posDir != 0) ClosePos(t, o - posDir * tk, "time_exit");
            bool fillBar = false, certain = true;
            if (working != null)
            {
                int d = working.Dir; double p = working.Price;
                bool marketable = workingFresh && (d == 1 ? o < p : o > p);       // arrives through the market
                bool reached = marketable || (d == 1 ? l <= p - tk : h >= p + tk);
                workingFresh = false;
                if (reached)
                {
                    posDir = d; posQty = working.Qty; posPx = marketable ? o : p; posTime = t; fillBar = true;
                    certain = d == 1 ? o <= p : o >= p;
                    Position.MarketPosition = d == 1 ? MarketPosition.Long : MarketPosition.Short;
                    Order f = working; working = null; f.OrderState = OrderState.Filled;
                    OnOrderUpdate(f, f.Price, 0, f.Qty, f.Qty, posPx, OrderState.Filled, t, ErrorCode.NoError, "");
                }
            }
            if (posDir != 0 && !pendingFlat)
            {
                int d = posDir;
                bool hs = d == 1 ? l <= stopPx : h >= stopPx;
                bool ht = d == 1 ? h >= tgtPx + tk : l <= tgtPx - tk;
                if (fillBar && !certain) ht = false;
                if (hs && ht) ClosePos(t, stopPx - d * tk, "stop_ambiguous");
                else if (hs) ClosePos(t, (d == 1 ? o < stopPx : o > stopPx) ? o : stopPx - d * tk, "stop");
                else if (ht) ClosePos(t, tgtPx, "target");
            }
        }
        protected abstract void OnStateChange();
        protected abstract void OnBarUpdate();
        protected virtual void OnOrderUpdate(Order order, double limitPrice, double stopPrice, int quantity, int filled,
            double averageFillPrice, OrderState orderState, DateTime time, ErrorCode error, string comment) { }
        public void Init() { State = State.SetDefaults; OnStateChange(); State = State.Historical; }
        public void Feed(DateTime closeUtc, double o, double h, double l, double c)
        {
            if (Emulate)
            {
                State = State.Realtime;
                // IsExitOnSessionCloseStrategy: NinjaTrader flattens 30 s before the session ends (holiday early closes
                // included). Here: a gap of more than an hour while a position is open = the session ended after the
                // previous bar, so the position came off at that bar's close (1 tick slippage).
                bool gap = Time.V.Count > 0 && (closeUtc - Time[0]).TotalMinutes > 60;
                if (gap && posDir != 0)
                    ClosePos(Time[0].AddMinutes(-1), Close[0] - posDir * 0.25, "session_close");
                if (gap && working != null)                      // TimeInForce.Day: the exchange expires it at the halt
                {
                    Order x = working; working = null; x.OrderState = OrderState.Cancelled;
                    OnOrderUpdate(x, x.Price, 0, x.Qty, 0, 0, OrderState.Cancelled, DateTime.MinValue, ErrorCode.NoError, "");
                }
                Step(closeUtc.AddMinutes(-1), o, h, l, c);
            }
            Time.V.Add(closeUtc); Open.V.Add(o); High.V.Add(h); Low.V.Add(l); Close.V.Add(c); CurrentBar++;
            OnBarUpdate();
        }
    }
}
namespace System.ComponentModel.DataAnnotations
{
    [AttributeUsage(AttributeTargets.Property)] public class RangeAttribute : Attribute { public RangeAttribute(double a, double b) { } public RangeAttribute(int a, int b) { } }
    [AttributeUsage(AttributeTargets.Property)] public class DisplayAttribute : Attribute { public string Name, GroupName; public int Order; }
}
