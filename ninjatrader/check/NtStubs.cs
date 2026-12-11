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
    public enum OrderState { Accepted, Working, Filled, Cancelled, Rejected }
    public enum MarketPosition { Flat, Long, Short }
    public enum ErrorCode { NoError }
    public enum AccountItem { NetLiquidation }
    public enum Currency { UsDollar }
    public class Order { public string Name; public OrderState OrderState = OrderState.Working; }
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
    [AttributeUsage(AttributeTargets.Property)] public class NinjaScriptPropertyAttribute : Attribute { }
    public class Series<T> { public List<T> V = new List<T>(); public T this[int barsAgo] { get { return V[V.Count - 1 - barsAgo]; } } }
    public abstract class Strategy
    {
        public string Name, Description;
        public Calculate Calculate; public int EntriesPerDirection; public EntryHandling EntryHandling;
        public bool IsExitOnSessionCloseStrategy; public int ExitOnSessionCloseSeconds; public int BarsRequiredToTrade;
        public StartBehavior StartBehavior; public RealtimeErrorHandling RealtimeErrorHandling;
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
        public void SetStopLoss(string n, CalculationMode m, double v, bool b) { }
        public void SetProfitTarget(string n, CalculationMode m, double v) { }
        public Order EnterLongLimit(int i, bool l, int q, double p, string n) { return new Order { Name = n }; }
        public Order EnterShortLimit(int i, bool l, int q, double p, string n) { return new Order { Name = n }; }
        public void ExitLong(string a, string b) { }
        public void ExitShort(string a, string b) { }
        public void CancelOrder(Order o) { }
        protected abstract void OnStateChange();
        protected abstract void OnBarUpdate();
        protected virtual void OnOrderUpdate(Order order, double limitPrice, double stopPrice, int quantity, int filled,
            double averageFillPrice, OrderState orderState, DateTime time, ErrorCode error, string comment) { }
        public void Init() { State = State.SetDefaults; OnStateChange(); State = State.Historical; }
        public void Feed(DateTime closeUtc, double o, double h, double l, double c)
        {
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
