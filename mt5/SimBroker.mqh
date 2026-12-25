//+------------------------------------------------------------------+
//| SimBroker.mqh: simulated broker for EaHarness (CFDFILLS Add. D)  |
//| Replaces the platform calls OpeningDriveScaled.mq5 makes, so its |
//| unchanged source runs inside a script with no broker login.      |
//| Clock = bar server time; quote (bid = ask) = previous bar close  |
//| at each minute start; $1 per point per lot; leverage 1:20.       |
//+------------------------------------------------------------------+
MqlRates H_bars[];
int      H_n = 0, H_i = 0;
datetime H_now = 0;
double   H_px = 0;
bool     H_pos = false;
int      H_dir = 0;
double   H_lots = 0, H_open = 0, H_sl = 0, H_tp = 0;
datetime H_openTime = 0;
ulong    H_ticket = 0;
long     H_magic = 0;
double   H_balance = 100000;
bool     H_dealPending = false;
double   H_dealPx = 0, H_dealProfit = 0;
long     H_dealReason = 0;
uint     H_retcode = 0;
double   H_resultPrice = 0;
int      H_opens = 0, H_closes = 0;
long     H_dT[];                                         // v1.29 test: closed deals of the current account
double   H_dP[];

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

int H_CopyRates(string sym, ENUM_TIMEFRAMES tf, datetime from, datetime to, MqlRates &r[])
  {
   int lo = H_Lower(from);
   int hi = H_i;                                         // the forming bar (time == now) is the last one
   while(hi >= 0 && H_bars[hi].time > to) hi--;
   int cnt = hi - lo + 1;
   if(cnt <= 0) return 0;
   ArrayResize(r, cnt);
   for(int k = 0; k < cnt; k++) r[k] = H_bars[lo + k];
   if(hi == H_i && H_bars[hi].time == H_now) { r[cnt - 1].open = H_px; r[cnt - 1].high = H_px; r[cnt - 1].low = H_px; r[cnt - 1].close = H_px; }
   return cnt;
  }

double H_SymbolInfoDouble(string sym, ENUM_SYMBOL_INFO_DOUBLE p)
  {
   if(p == SYMBOL_BID || p == SYMBOL_ASK) return H_px;
   if(p == SYMBOL_TRADE_TICK_VALUE || p == SYMBOL_TRADE_TICK_SIZE) return 0.01;
   if(p == SYMBOL_VOLUME_STEP || p == SYMBOL_VOLUME_MIN) return 0.01;
   if(p == SYMBOL_VOLUME_MAX) return 100000;
   return 0;
  }

double H_Equity() { return H_balance + (H_pos ? (H_px - H_open) * H_dir * H_lots : 0); }

bool H_OrderCalcMargin(ENUM_ORDER_TYPE t, string sym, double lots, double price, double &margin)
  { margin = lots * price / 20.0; return true; }

double H_AccountInfoDouble(ENUM_ACCOUNT_INFO_DOUBLE p)
  {
   if(p == ACCOUNT_BALANCE) return H_balance;
   if(p == ACCOUNT_EQUITY) return H_Equity();
   if(p == ACCOUNT_MARGIN_FREE) return H_Equity() - (H_pos ? H_lots * H_open / 20.0 : 0);
   return 0;
  }

int    H_PositionsTotal() { return H_pos ? 1 : 0; }
ulong  H_PositionGetTicket(int i) { return H_pos ? H_ticket : 0; }
bool   H_PositionSelectByTicket(ulong t) { return H_pos && t == H_ticket; }
long   H_PositionGetInteger(ENUM_POSITION_PROPERTY_INTEGER p)
  {
   if(p == POSITION_MAGIC) return H_magic;
   if(p == POSITION_TYPE) return H_dir > 0 ? POSITION_TYPE_BUY : POSITION_TYPE_SELL;
   if(p == POSITION_TIME_MSC) return (long)H_openTime * 1000;
   return 0;
  }
double H_PositionGetDouble(ENUM_POSITION_PROPERTY_DOUBLE p) { return p == POSITION_SL ? H_sl : p == POSITION_TP ? H_tp : p == POSITION_PRICE_OPEN ? H_open : 0; }
string H_PositionGetString(ENUM_POSITION_PROPERTY_STRING p) { return _Symbol; }

bool H_Open(int dir, double lots, double sl, double tp)
  {
   if(H_pos) { H_retcode = 10019; return false; }
   H_pos = true; H_dir = dir; H_lots = lots; H_open = H_px; H_sl = sl; H_tp = tp; H_openTime = H_now; H_ticket++;
   H_retcode = TRADE_RETCODE_DONE; H_resultPrice = H_px; H_opens++;
   return true;
  }

bool H_Close(long reason, double px)
  {
   if(!H_pos) { H_retcode = 10036; return false; }
   H_dealProfit = (px - H_open) * H_dir * H_lots;
   H_balance += H_dealProfit;
   int n = ArraySize(H_dT); ArrayResize(H_dT, n + 1, 4096); ArrayResize(H_dP, n + 1, 4096); H_dT[n] = (long)H_now; H_dP[n] = H_dealProfit;
   H_dealPx = px; H_dealReason = reason; H_dealPending = true;
   H_pos = false; H_retcode = TRADE_RETCODE_DONE; H_resultPrice = px; H_closes++;
   return true;
  }

class HTrade
  {
public:
   void   SetExpertMagicNumber(ulong m) { H_magic = (long)m; }
   void   SetDeviationInPoints(ulong d) {}
   bool   Buy(double v, string s, double p, double sl, double tp, string c) { return H_Open(1, v, sl, tp); }
   bool   Sell(double v, string s, double p, double sl, double tp, string c) { return H_Open(-1, v, sl, tp); }
   bool   PositionClose(ulong t) { return H_Close(DEAL_REASON_EXPERT, H_px); }
   bool   PositionModify(ulong t, double sl, double tp) { H_sl = sl; H_tp = tp; H_retcode = TRADE_RETCODE_DONE; return true; }
   bool   BuyLimit(double v, double p, string s, double sl, double tp, ENUM_ORDER_TYPE_TIME tt, datetime e, string c) { H_retcode = 10030; return false; }   // not simulated here (InpLimitSec 0)
   bool   SellLimit(double v, double p, string s, double sl, double tp, ENUM_ORDER_TYPE_TIME tt, datetime e, string c) { H_retcode = 10030; return false; }
   bool   OrderDelete(ulong t) { H_retcode = 10030; return false; }
   ulong  ResultOrder() { return 0; }
   uint   ResultRetcode() { return H_retcode; }
   double ResultPrice() { return H_resultPrice; }
  };

bool   H_HistoryDealSelect(ulong t) { return true; }
bool   H_HistorySelect(datetime a, datetime b) { return true; }
int    H_HistoryDealsTotal() { return ArraySize(H_dT); }
ulong  H_HistoryDealGetTicket(int i) { return (ulong)(1000000000 + i); }   // tickets above 1e9 = the stored deals
long   H_HistoryDealGetInteger(ulong t, ENUM_DEAL_PROPERTY_INTEGER p)
  {
   bool book = t >= 1000000000 && H_dT[(int)(t - 1000000000)] < 0;                 // v1.34 test: a payout booking is stored with a negative time
   if(p == DEAL_TYPE) return book ? (long)DEAL_TYPE_BALANCE : (long)DEAL_TYPE_BUY;
   if(p == DEAL_MAGIC) return book ? 0 : H_magic;
   if(p == DEAL_TIME && t >= 1000000000) return MathAbs(H_dT[(int)(t - 1000000000)]);
   if(p == DEAL_ENTRY) return DEAL_ENTRY_OUT;
   if(p == DEAL_REASON) return H_dealReason;
   return 0;
  }
double H_HistoryDealGetDouble(ulong t, ENUM_DEAL_PROPERTY_DOUBLE p)
  {
   if(p == DEAL_PROFIT && t >= 1000000000) return H_dP[(int)(t - 1000000000)];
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
#define PositionGetDouble      H_PositionGetDouble
#define HistoryDealSelect      H_HistoryDealSelect
#define HistorySelect          H_HistorySelect
#define HistoryDealsTotal      H_HistoryDealsTotal
#define HistoryDealGetTicket   H_HistoryDealGetTicket
#define HistoryDealGetInteger  H_HistoryDealGetInteger
#define HistoryDealGetDouble   H_HistoryDealGetDouble
#define EventSetTimer          H_EventSetTimer
#define EventKillTimer         H_EventKillTimer
#define Sleep                  H_Sleep
#define CTrade                 HTrade
#define _Digits                2
#define OnInit                 EA_OnInit
#define OnDeinit               EA_OnDeinit
#define OnTimer                EA_OnTimer
#define OnTradeTransaction     EA_OnTradeTransaction
