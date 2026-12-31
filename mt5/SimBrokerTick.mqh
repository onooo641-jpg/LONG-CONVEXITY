//+------------------------------------------------------------------+
//| SimBrokerTick.mqh: tick-level simulated broker (TICKHARNESS,      |
//| docs/PREREG_TICKHARNESS_20261219.md). Real bid/ask ticks, market  |
//| and limit orders, stop/target on the triggering side. Replaces   |
//| the platform calls OpeningDriveScaled.mq5 makes via #define.     |
//| #define FAULTS: each day the first close fails (false, requote), |
//| the first modify and the first order delete come back true but  |
//| rejected by the server (retcode 10006) and change nothing.      |
//+------------------------------------------------------------------+
MqlRates H_bars[];
int      H_n = 0;
datetime H_now = 0;
double   H_bid = 0, H_ask = 0;
long     H_tickMs = 0;
// position
bool     H_pos = false;
int      H_dir = 0;
double   H_lots = 0, H_open = 0, H_sl = 0, H_tp = 0;
long     H_openMs = 0, H_posMagic = 0;
string   H_how = "";
ulong    H_ticket = 0;
long     H_magic = 0;                  // the trade object's current magic
double   H_balance = 100000;
// pending limit order
bool     H_ord = false;
ulong    H_ordTk = 0;
int      H_ordDir = 0;
double   H_ordLots = 0, H_ordPx = 0, H_ordSl = 0, H_ordTp = 0;
long     H_ordMs = 0, H_ordMagic = 0;
ulong    H_histTk = 0;
long     H_histState = -1;
ulong    H_nextTk = 1000;
// deals
bool     H_dealPending = false;
double   H_dealPx = 0, H_dealProfit = 0;
long     H_dealReason = 0, H_dealMagic = 0;
uint     H_retcode = 0;
double   H_resultPrice = 0;
ulong    H_resultOrder = 0;
int      H_opens = 0, H_closes = 0, H_limFills = 0;
// injected faults left today (FAULTS) and fired in total
int      H_fClose = 0, H_fMod = 0, H_fDel = 0, H_faults = 0;
// last ticks per minute, for the closed-bar query (soft stop)
long     H_mCur = -1, H_mPrev = -1;
double   H_mCurBid = 0, H_mCurAsk = 0, H_mPrevBid = 0, H_mPrevAsk = 0;
string   H_ledger = "";

datetime H_TimeCurrent() { return H_now; }
datetime H_TimeTradeServer() { return H_now; }
datetime H_TimeGMT() { return H_now - 7200; }
long H_MQLInfoInteger(ENUM_MQL_INFO_INTEGER p) { if(p == MQL_TESTER) return 1; return MQLInfoInteger(p); }

int H_Lower(datetime t)                                  // first bar index with time >= t
  {
   int lo = 0, hi = H_n;
   while(lo < hi) { int mid = (lo + hi) / 2; if(H_bars[mid].time < t) lo = mid + 1; else hi = mid; }
   return lo;
  }

// file bars up to `to`; the forming bar (this minute) is flat at the current bid
int H_CopyRates(string sym, ENUM_TIMEFRAMES tf, datetime from, datetime to, MqlRates &r[])
  {
   datetime curMin = H_now - H_now % 60;
   if(to > H_now) to = H_now;
   int lo = H_Lower(from);
   int hi = H_Lower(to + 1) - 1;
   int cnt = hi - lo + 1;
   if(cnt <= 0) return 0;
   ArrayResize(r, cnt);
   for(int k = 0; k < cnt; k++) r[k] = H_bars[lo + k];
   if(r[cnt - 1].time == curMin)
     { r[cnt - 1].open = H_bid; r[cnt - 1].high = H_bid; r[cnt - 1].low = H_bid; r[cnt - 1].close = H_bid; r[cnt - 1].spread = 0; }
   return cnt;
  }

// position form, for CopyRates(_Symbol, PERIOD_M1, 1, 1, r): the last closed minute, from the ticks
int H_CopyRatesPos(string sym, ENUM_TIMEFRAMES tf, int start, int count, MqlRates &r[])
  {
   if(start != 1 || count != 1) return 0;
   long m = (long)(H_now - H_now % 60) - 60;
   ArrayResize(r, 1); ZeroMemory(r[0]);
   r[0].time = (datetime)m;
   double b = 0, a = 0;
   if(H_mCur == m) { b = H_mCurBid; a = H_mCurAsk; }
   else if(H_mPrev == m) { b = H_mPrevBid; a = H_mPrevAsk; }
   else
     {
      int i = H_Lower((datetime)m);
      if(i >= H_n || H_bars[i].time != (datetime)m) return 0;
      r[0] = H_bars[i];
      return 1;
     }
   r[0].open = b; r[0].high = b; r[0].low = b; r[0].close = b;
   r[0].spread = (int)MathRound((a - b) / 0.001);
   return 1;
  }

double H_SymbolInfoDouble(string sym, ENUM_SYMBOL_INFO_DOUBLE p)
  {
   if(p == SYMBOL_BID) return H_bid;
   if(p == SYMBOL_ASK) return H_ask;
   if(p == SYMBOL_TRADE_TICK_VALUE || p == SYMBOL_TRADE_TICK_SIZE) return 0.01;
   if(p == SYMBOL_VOLUME_STEP || p == SYMBOL_VOLUME_MIN) return 0.01;
   if(p == SYMBOL_VOLUME_MAX) return 100000;
   return 0;
  }

double H_Equity() { return H_balance + (H_pos ? ((H_dir > 0 ? H_bid : H_ask) - H_open) * H_dir * H_lots : 0); }

bool H_OrderCalcMargin(ENUM_ORDER_TYPE t, string sym, double lots, double price, double &margin)
  { margin = lots * price / 20.0; return true; }

double H_AccountInfoDouble(ENUM_ACCOUNT_INFO_DOUBLE p)
  {
   if(p == ACCOUNT_BALANCE) return H_balance;
   if(p == ACCOUNT_EQUITY) return H_Equity();
   if(p == ACCOUNT_MARGIN_FREE) return H_Equity() - (H_pos ? H_lots * H_open / 20.0 : 0) - (H_ord ? H_ordLots * H_ordPx / 20.0 : 0);
   return 0;
  }

// #define HAND_OPEN: a trade placed by hand (magic 0) is always open. #define HAND_CLOSED: one was opened and closed in the last half hour.
#ifdef HAND_OPEN
#define H_HAND 1
#else
#define H_HAND 0
#endif
ulong  H_sel = 0;
int    H_PositionsTotal() { return (H_pos ? 1 : 0) + H_HAND; }
ulong  H_PositionGetTicket(int i) { return i == 0 && H_HAND == 1 ? 7 : H_pos ? H_ticket : 0; }
bool   H_PositionSelectByTicket(ulong t) { H_sel = t; return (H_HAND == 1 && t == 7) || (H_pos && t == H_ticket); }
long   H_PositionGetInteger(ENUM_POSITION_PROPERTY_INTEGER p)
  {
   if(p == POSITION_MAGIC) return H_sel == 7 ? 0 : H_posMagic;
   if(p == POSITION_TYPE) return H_dir > 0 ? POSITION_TYPE_BUY : POSITION_TYPE_SELL;
   if(p == POSITION_TIME_MSC) return H_openMs;
   return 0;
  }
string H_PositionGetString(ENUM_POSITION_PROPERTY_STRING p) { return _Symbol; }

bool  H_OrderSelect(ulong t) { return H_ord && t == H_ordTk; }
bool  H_HistoryOrderSelect(ulong t) { return t == H_histTk && H_histState >= 0; }
long  H_HistoryOrderGetInteger(ulong t, ENUM_ORDER_PROPERTY_INTEGER p)
  {
   if(p == ORDER_STATE) return H_histState;
   return 0;
  }

void H_Ledger(long closeMs, double px, long reason)
  {
   int fh = FileOpen(H_ledger, FILE_READ | FILE_WRITE | FILE_TXT | FILE_ANSI | FILE_COMMON);
   if(fh == INVALID_HANDLE) return;
   if(FileSize(fh) == 0) FileWriteString(fh, "open_ms,close_ms,dir,how,open_px,close_px,reason,lots,magic\r\n");
   FileSeek(fh, 0, SEEK_END);
   FileWriteString(fh, StringFormat("%I64d,%I64d,%d,%s,%.3f,%.3f,%I64d,%.2f,%I64d\r\n", H_openMs, closeMs, H_dir, H_how,
                                    H_open, px, reason, H_lots, H_posMagic));
   FileClose(fh);
  }

void H_OpenPos(int dir, double lots, double px, double sl, double tp, long ms, string how, ulong tk, long magic)
  {
   H_pos = true; H_dir = dir; H_lots = lots; H_open = px; H_sl = sl; H_tp = tp; H_openMs = ms; H_how = how; H_ticket = tk;
   H_posMagic = magic; H_opens++;
  }

bool H_Market(int dir, double lots, double sl, double tp)
  {
   if(H_pos || H_ord) { H_retcode = 10019; return false; }
   double px = dir > 0 ? H_ask : H_bid;
   H_nextTk++;
   H_OpenPos(dir, lots, px, sl, tp, (long)H_now * 1000, "market", H_nextTk, H_magic);
   H_retcode = TRADE_RETCODE_DONE; H_resultPrice = px; H_resultOrder = H_nextTk;
   return true;
  }

bool H_Limit(int dir, double lots, double px, double sl, double tp)
  {
   if(H_pos || H_ord) { H_retcode = 10019; H_resultOrder = 0; return false; }
   if(dir > 0 ? px > H_ask : px < H_bid) { H_retcode = 10015; H_resultOrder = 0; return false; }   // invalid price
   H_nextTk++;
   H_ord = true; H_ordTk = H_nextTk; H_ordDir = dir; H_ordLots = lots; H_ordPx = px; H_ordSl = sl; H_ordTp = tp;
   H_ordMs = (long)H_now * 1000; H_ordMagic = H_magic;
   H_retcode = TRADE_RETCODE_PLACED; H_resultOrder = H_nextTk; H_resultPrice = 0;
   return true;
  }

bool H_Close(long reason, double px, long ms)
  {
   if(!H_pos) { H_retcode = 10036; return false; }
   H_dealProfit = (px - H_open) * H_dir * H_lots;
   H_balance += H_dealProfit;
   H_dealPx = px; H_dealReason = reason; H_dealMagic = H_posMagic; H_dealPending = true;
   H_Ledger(ms, px, reason);
   H_pos = false; H_retcode = TRADE_RETCODE_DONE; H_resultPrice = px; H_closes++;
   return true;
  }

// one tick: exits of an open position first (positions opened before this tick), then a resting limit
void H_ApplyTick(long ms, double ask, double bid)
  {
   H_tickMs = ms; H_ask = ask; H_bid = bid;
   long m = (ms / 1000) - (ms / 1000) % 60;
   if(m != H_mCur) { H_mPrev = H_mCur; H_mPrevBid = H_mCurBid; H_mPrevAsk = H_mCurAsk; H_mCur = m; }
   H_mCurBid = bid; H_mCurAsk = ask;
   if(H_pos && ms > H_openMs)
     {
      double trig = H_dir > 0 ? bid : ask;
      bool stopHit = H_sl > 0 && (H_dir > 0 ? trig <= H_sl : trig >= H_sl);
      bool tgtHit = H_tp > 0 && (H_dir > 0 ? trig >= H_tp : trig <= H_tp);
      if(stopHit) H_Close(DEAL_REASON_SL, trig, ms);
      else if(tgtHit) H_Close(DEAL_REASON_TP, H_tp, ms);
     }
   if(H_ord && ms > H_ordMs && (H_ordDir > 0 ? ask <= H_ordPx : bid >= H_ordPx))
     {
      H_ord = false; H_histTk = H_ordTk; H_histState = ORDER_STATE_FILLED; H_limFills++;
      H_OpenPos(H_ordDir, H_ordLots, H_ordPx, H_ordSl, H_ordTp, ms, "limit", H_ordTk, H_ordMagic);
     }
  }

void H_NewDay()
  {
#ifdef FAULTS
   H_fClose = 1; H_fMod = 1; H_fDel = 1;
#endif
  }

class HTrade
  {
public:
   void   SetExpertMagicNumber(ulong m) { H_magic = (long)m; }
   void   SetDeviationInPoints(ulong d) {}
   bool   Buy(double v, string s, double p, double sl, double tp, string c) { return H_Market(1, v, sl, tp); }
   bool   Sell(double v, string s, double p, double sl, double tp, string c) { return H_Market(-1, v, sl, tp); }
   bool   BuyLimit(double v, double p, string s, double sl, double tp, ENUM_ORDER_TYPE_TIME tt, datetime ex, string c) { return H_Limit(1, v, p, sl, tp); }
   bool   SellLimit(double v, double p, string s, double sl, double tp, ENUM_ORDER_TYPE_TIME tt, datetime ex, string c) { return H_Limit(-1, v, p, sl, tp); }
   bool   OrderDelete(ulong t)
     {
      if(!H_ord || t != H_ordTk) { H_retcode = 10013; return false; }
      if(H_fDel > 0) { H_fDel--; H_faults++; H_retcode = 10006; return true; }      // "sent" but rejected
      H_ord = false; H_histTk = t; H_histState = ORDER_STATE_CANCELED; H_retcode = TRADE_RETCODE_DONE; return true;
     }
   bool   PositionClose(ulong t)
     {
      if(H_pos && H_fClose > 0) { H_fClose--; H_faults++; H_retcode = 10004; return false; }   // requote
      return H_Close(DEAL_REASON_EXPERT, H_dir > 0 ? H_bid : H_ask, (long)H_now * 1000);
     }
   bool   PositionModify(ulong t, double sl, double tp)
     {
      if(H_fMod > 0) { H_fMod--; H_faults++; H_retcode = 10006; return true; }      // "sent" but rejected
      H_sl = sl; H_tp = tp; H_retcode = TRADE_RETCODE_DONE; return true;
     }
   uint   ResultRetcode() { return H_retcode; }
   double ResultPrice() { return H_resultPrice; }
   ulong  ResultOrder() { return H_resultOrder; }
  };

bool   H_HistoryDealSelect(ulong t) { return true; }
#ifdef HAND_CLOSED
int    H_HistoryDealsTotal() { return 3; }                 // the first deposit, then the hand trade in and out
#else
int    H_HistoryDealsTotal() { return 1; }                 // the first deposit only
#endif
bool   H_HistorySelect(datetime a, datetime b) { return true; }
ulong  H_HistoryDealGetTicket(int i) { return 1 + i; }
long   H_HistoryDealGetInteger(ulong t, ENUM_DEAL_PROPERTY_INTEGER p)
  {
   if(t >= 1 && t <= 3)
     {
      if(p == DEAL_TYPE) return t == 1 ? DEAL_TYPE_BALANCE : t == 2 ? DEAL_TYPE_BUY : DEAL_TYPE_SELL;
      if(p == DEAL_ENTRY) return t == 3 ? DEAL_ENTRY_OUT : DEAL_ENTRY_IN;
      if(p == DEAL_MAGIC) return 0;
     }
   if(p == DEAL_MAGIC) return H_dealMagic;
   if(p == DEAL_ENTRY) return DEAL_ENTRY_OUT;
   if(p == DEAL_REASON) return H_dealReason;
   return 0;
  }
double H_HistoryDealGetDouble(ulong t, ENUM_DEAL_PROPERTY_DOUBLE p)
  {
   if(p == DEAL_PRICE) return H_dealPx;
   if(p == DEAL_PROFIT) return H_dealProfit;
   return 0;
  }
bool H_EventSetTimer(int s) { return true; }
void H_EventKillTimer() {}
void H_Sleep(int ms) {}

#define TimeCurrent            H_TimeCurrent
#define TimeTradeServer        H_TimeTradeServer
#define TimeGMT                H_TimeGMT
#define MQLInfoInteger         H_MQLInfoInteger
#define CopyRates              H_CopyRates
#define SymbolInfoDouble       H_SymbolInfoDouble
#define OrderCalcMargin        H_OrderCalcMargin
#define AccountInfoDouble      H_AccountInfoDouble
#define PositionsTotal         H_PositionsTotal
#define PositionGetTicket      H_PositionGetTicket
#define PositionSelectByTicket H_PositionSelectByTicket
#define PositionGetInteger     H_PositionGetInteger
#define PositionGetString      H_PositionGetString
#define OrderSelect            H_OrderSelect
#define HistoryOrderSelect     H_HistoryOrderSelect
#define HistoryOrderGetInteger H_HistoryOrderGetInteger
#define HistoryDealSelect      H_HistoryDealSelect
#define HistoryDealsTotal      H_HistoryDealsTotal
#define HistoryDealGetTicket   H_HistoryDealGetTicket
#define HistorySelect          H_HistorySelect
#define HistoryDealGetInteger  H_HistoryDealGetInteger
#define HistoryDealGetDouble   H_HistoryDealGetDouble
#define EventSetTimer          H_EventSetTimer
#define EventKillTimer         H_EventKillTimer
#define Sleep                  H_Sleep
#define CTrade                 HTrade
#define _Digits                3
#define _Point                 0.001
#define OnInit                 EA_OnInit
#define OnDeinit               EA_OnDeinit
#define OnTimer                EA_OnTimer
#define OnTradeTransaction     EA_OnTradeTransaction
