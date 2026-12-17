//+------------------------------------------------------------------+
//| OpeningDriveScaled.mq5                                           |
//| CFD book rule from docs/PREREG_CFDSCALE_20261217.md (PASS).      |
//| One trade a day on US100 (or US500/US30):                        |
//|   direction = sign(close of the HH:MM New York bar - open of the |
//|               09:30 bar), entered when that bar closes;          |
//|   stop  S = F x M x median(09:30-15:55 high-low) of the 20       |
//|             previous New York trading days;                      |
//|   target = K x S; flat after the 15:55 bar closes.               |
//|   size: RiskPct % of AccountSize lost at the stop.               |
//| It mirrors the backtest: no extra skip rules except the spread   |
//| guard and the optional news file (both logged).                  |
//| Own code by Jx's team; written for one account per terminal.     |
//+------------------------------------------------------------------+
#property copyright "LONG-CONVEXITY"
#property version   "1.00"


#include <Trade/Trade.mqh>

input string InpProgram        = "FundingPips 1-Step Flex"; // label written to the journal
input int    InpEntryHHMM      = 950;    // New York time of the signal bar (950 = 09:50 bar; 945 Goat; 935 TFW)
input double InpK              = 6.0;    // target = K x stop (4 for TFW)
input double InpF              = 0.125;  // stop = F x M x 20-day median range (frozen by CFDSCALE)
input double InpM              = 1.0;    // 1.0 for 20-pt programs, 1.5 for Goat Premium
input double InpRiskPct        = 1.0;    // % of InpAccountSize lost at the stop (0.75 for TFW)
input double InpAccountSize    = 100000; // the account's starting size
input int    InpFlatHHMM       = 1555;   // close after this New York bar closes
input int    InpRangeDays      = 20;     // days in the median range
input int    InpLateMinutes    = 3;      // no entry if the terminal reaches the signal later than this
input double InpMaxSpreadPts   = 6.0;    // skip the day if the spread (index points) is wider at entry
input double InpPriceToIndex   = 1.0;    // index points per 1.0 of the broker's price (1 for US100 quoted in points)
input bool   InpServerUsDst    = true;   // broker server clock shifts with US daylight saving (most GMT+2/+3 servers)
input bool   InpTradeEnabled   = true;   // false = journal the signal only (paper mode)
input string InpNewsFile       = "";     // optional MQL5/Files csv: "YYYY.MM.DD HH:MM" New York time per line
input int    InpNewsMinutes    = 0;      // skip entry if a news time is within this many minutes of entry
input long   InpMagic          = 6020950;
input string InpJournal        = "opening_drive_journal.csv";

CTrade trade;
string gvDay;           // last New York day traded (survives restarts)
datetime newsTimes[];

//---------------------------------------------------------------- time helpers (UTC <-> New York)
datetime NthSunday(int year, int mon, int n)
  {
   MqlDateTime t; ZeroMemory(t);
   t.year = year; t.mon = mon; t.day = 1;
   datetime d = StructToTime(t);
   MqlDateTime x; TimeToStruct(d, x);
   int add = (7 - x.day_of_week) % 7;
   return d + (datetime)((add + 7 * (n - 1)) * 86400);
  }

bool UsDst(datetime utc)
  {
   MqlDateTime u; TimeToStruct(utc, u);
   datetime s = NthSunday(u.year, 3, 2) + 7 * 3600;   // 02:00 EST
   datetime e = NthSunday(u.year, 11, 1) + 6 * 3600;  // 02:00 EDT
   return utc >= s && utc < e;
  }

datetime UtcToNy(datetime utc) { return utc - (UsDst(utc) ? 4 : 5) * 3600; }

int ServerOffsetNow()
  {
   long d = (long)(TimeTradeServer() - TimeGMT());
   return (int)(MathRound(d / 1800.0) * 1800);        // round to 30 minutes
  }

// server time of a bar -> UTC, assuming the server keeps today's offset, shifted by US DST if InpServerUsDst
datetime BarUtc(datetime server)
  {
   int off = ServerOffsetNow();
   datetime utc = server - off;
   if(InpServerUsDst)
     {
      bool nowDst = UsDst(TimeGMT());
      bool thenDst = UsDst(utc);
      if(nowDst && !thenDst) utc += 3600;
      if(!nowDst && thenDst) utc -= 3600;
     }
   return utc;
  }

int NyMinutes(datetime ny) { MqlDateTime t; TimeToStruct(ny, t); return t.hour * 60 + t.min; }
string NyDay(datetime ny) { return TimeToString(ny, TIME_DATE); }
int HhmmToMin(int hhmm) { return (hhmm / 100) * 60 + hhmm % 100; }

//---------------------------------------------------------------- journal
void Journal(string what, string a = "", string b = "", string c = "", string d = "", string e = "", string f = "",
             string g = "", string h = "", string i = "", string j = "")
  {
   int fh = FileOpen(InpJournal, FILE_READ | FILE_WRITE | FILE_CSV | FILE_ANSI | FILE_SHARE_READ, ',');
   if(fh == INVALID_HANDLE) { Print("journal open failed ", GetLastError()); return; }
   if(FileSize(fh) == 0)
      FileWrite(fh, "utc", "ny", "program", "event", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j");
   FileSeek(fh, 0, SEEK_END);
   datetime utc = TimeGMT();
   FileWrite(fh, TimeToString(utc, TIME_DATE | TIME_SECONDS), TimeToString(UtcToNy(utc), TIME_DATE | TIME_SECONDS),
             InpProgram, what, a, b, c, d, e, f, g, h, i, j);
   FileClose(fh);
  }

//---------------------------------------------------------------- data
// Per New York day, 09:30-15:55 high/low from M1 bars; returns days found (oldest first).
int RthRanges(int lookbackDays, string &days[], double &ranges[], double &open930[], double &sigClose[], int sigMin)
  {
   MqlRates r[];
   datetime to = TimeTradeServer();
   datetime from = to - (datetime)(lookbackDays * 86400);
   int n = CopyRates(_Symbol, PERIOD_M1, from, to, r);
   if(n <= 0) return 0;
   ArrayResize(days, 0); ArrayResize(ranges, 0); ArrayResize(open930, 0); ArrayResize(sigClose, 0);
   string cur = ""; double hi = 0, lo = 0, op = 0, sc = 0; bool haveSig = false;
   int k = 0;
   for(int i = 0; i < n; i++)
     {
      datetime ny = UtcToNy(BarUtc(r[i].time));
      int m = NyMinutes(ny);
      if(m < 570 || m > 955) continue;
      MqlDateTime t; TimeToStruct(ny, t);
      if(t.day_of_week == 0 || t.day_of_week == 6) continue;
      string d = NyDay(ny);
      if(d != cur)
        {
         if(cur != "")
           { ArrayResize(days, k + 1); ArrayResize(ranges, k + 1); ArrayResize(open930, k + 1); ArrayResize(sigClose, k + 1);
             days[k] = cur; ranges[k] = (hi - lo) * InpPriceToIndex; open930[k] = op; sigClose[k] = haveSig ? sc : 0; k++; }
         cur = d; hi = r[i].high; lo = r[i].low; op = r[i].open; haveSig = false;
        }
      hi = MathMax(hi, r[i].high); lo = MathMin(lo, r[i].low);
      if(!haveSig && m >= sigMin) { sc = r[i].close; haveSig = true; }
     }
   if(cur != "")
     { ArrayResize(days, k + 1); ArrayResize(ranges, k + 1); ArrayResize(open930, k + 1); ArrayResize(sigClose, k + 1);
       days[k] = cur; ranges[k] = (hi - lo) * InpPriceToIndex; open930[k] = op; sigClose[k] = haveSig ? sc : 0; k++; }
   return k;
  }

double Median(double &v[])
  {
   int n = ArraySize(v);
   if(n == 0) return 0;
   double c[]; ArrayCopy(c, v); ArraySort(c);
   return (n % 2 == 1) ? c[n / 2] : 0.5 * (c[n / 2 - 1] + c[n / 2]);
  }

bool NewsNear(datetime nyEntry)
  {
   if(InpNewsMinutes <= 0) return false;
   for(int i = 0; i < ArraySize(newsTimes); i++)
      if(MathAbs((long)(newsTimes[i] - nyEntry)) <= InpNewsMinutes * 60) return true;
   return false;
  }

void LoadNews()
  {
   ArrayResize(newsTimes, 0);
   if(InpNewsFile == "") return;
   int fh = FileOpen(InpNewsFile, FILE_READ | FILE_TXT | FILE_ANSI);
   if(fh == INVALID_HANDLE) { Print("news file not found: ", InpNewsFile); return; }
   while(!FileIsEnding(fh))
     {
      string s = FileReadString(fh);
      if(StringLen(s) < 16) continue;
      int k = ArraySize(newsTimes); ArrayResize(newsTimes, k + 1);
      newsTimes[k] = StringToTime(s);
     }
   FileClose(fh);
  }

bool HavePosition()
  {
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong t = PositionGetTicket(i);
      if(PositionSelectByTicket(t) && PositionGetInteger(POSITION_MAGIC) == InpMagic && PositionGetString(POSITION_SYMBOL) == _Symbol)
         return true;
     }
   return false;
  }

void CloseAll(string why)
  {
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong t = PositionGetTicket(i);
      if(PositionSelectByTicket(t) && PositionGetInteger(POSITION_MAGIC) == InpMagic && PositionGetString(POSITION_SYMBOL) == _Symbol)
        {
         bool ok = trade.PositionClose(t);
         Journal("flat", why, ok ? "ok" : "FAILED", IntegerToString(trade.ResultRetcode()));
        }
     }
  }

//---------------------------------------------------------------- the day's decision
void TryEntry(datetime nyNow)
  {
   string today = NyDay(nyNow);
   if(GlobalVariableCheck(gvDay) && TimeToString((datetime)GlobalVariableGet(gvDay), TIME_DATE) == today) return;
   int sigMin = HhmmToMin(InpEntryHHMM);
   int m = NyMinutes(nyNow);
   if(m < sigMin + 1) return;                                 // signal bar not closed yet
   GlobalVariableSet(gvDay, (double)StringToTime(today));     // one decision per day, whatever happens below
   if(m > sigMin + 1 + InpLateMinutes) { Journal("skip", "late", IntegerToString(m)); return; }

   string days[]; double rng[], op[], sc[];
   int n = RthRanges(InpRangeDays * 2 + 15, days, rng, op, sc, sigMin);
   if(n < 1 || days[n - 1] != today) { Journal("skip", "no 09:30 bar today"); return; }
   if(n - 1 < InpRangeDays) { Journal("skip", "fewer than 20 previous days", IntegerToString(n - 1)); return; }
   double prev[]; ArrayResize(prev, InpRangeDays);
   for(int i = 0; i < InpRangeDays; i++) prev[i] = rng[n - 1 - InpRangeDays + i];
   double med = Median(prev);
   double o930 = op[n - 1], sClose = sc[n - 1];
   if(sClose == 0) { Journal("skip", "no signal bar"); return; }
   int dir = (sClose > o930) ? 1 : (sClose < o930 ? -1 : 0);
   double S = InpF * InpM * med;                              // index points
   if(dir == 0 || S <= 0) { Journal("skip", "flat drive or zero range"); return; }

   double spreadPts = (SymbolInfoDouble(_Symbol, SYMBOL_ASK) - SymbolInfoDouble(_Symbol, SYMBOL_BID)) * InpPriceToIndex;
   if(spreadPts > InpMaxSpreadPts) { Journal("skip", "spread", DoubleToString(spreadPts, 2)); return; }
   if(NewsNear(nyNow)) { Journal("skip", "news window"); return; }

   double tickVal = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE);
   double tickSize = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
   double perPointPerLot = tickVal / tickSize / InpPriceToIndex;     // account currency per index point per 1.0 lot
   double wantPerPoint = InpRiskPct / 100.0 * InpAccountSize / S;
   double step = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   double vmin = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN), vmax = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   double lots = MathFloor(wantPerPoint / perPointPerLot / step) * step;
   double price = dir > 0 ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double margin = 0;
   while(lots >= vmin && OrderCalcMargin(dir > 0 ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, _Symbol, lots, price, margin)
         && margin > AccountInfoDouble(ACCOUNT_MARGIN_FREE) * 0.95)
      lots -= step;                                                  // leverage cap
   lots = MathMin(lots, vmax);
   Journal("signal", today, DoubleToString(o930, _Digits), DoubleToString(sClose, _Digits), IntegerToString(dir),
           DoubleToString(med, 2), DoubleToString(S, 2), DoubleToString(lots, 2), DoubleToString(spreadPts, 2),
           DoubleToString(perPointPerLot, 4));
   if(lots < vmin) { Journal("skip", "size below minimum lot"); return; }
   if(!InpTradeEnabled) { Journal("paper", "trading disabled"); return; }

   double pDist = S / InpPriceToIndex;
   double sl = NormalizeDouble(price - dir * pDist, _Digits);
   double tp = NormalizeDouble(price + dir * InpK * pDist, _Digits);
   trade.SetExpertMagicNumber(InpMagic);
   trade.SetDeviationInPoints(50);
   bool ok = dir > 0 ? trade.Buy(lots, _Symbol, 0, sl, tp, "OD " + today) : trade.Sell(lots, _Symbol, 0, sl, tp, "OD " + today);
   Journal("entry", ok ? "ok" : "FAILED", IntegerToString(trade.ResultRetcode()), DoubleToString(trade.ResultPrice(), _Digits),
           DoubleToString(sl, _Digits), DoubleToString(tp, _Digits), DoubleToString(lots, 2));
  }

//---------------------------------------------------------------- events
int OnInit()
  {
   gvDay = "OD_" + IntegerToString(InpMagic) + "_" + _Symbol;
   LoadNews();
   EventSetTimer(1);
   Journal("start", _Symbol, "server offset " + IntegerToString(ServerOffsetNow() / 60) + " min",
           "entry " + IntegerToString(InpEntryHHMM), "K " + DoubleToString(InpK, 2), "F " + DoubleToString(InpF, 3),
           "M " + DoubleToString(InpM, 2), "risk " + DoubleToString(InpRiskPct, 2), "size " + DoubleToString(InpAccountSize, 0));
   return INIT_SUCCEEDED;
  }

void OnDeinit(const int reason) { EventKillTimer(); }

void OnTimer()
  {
   datetime ny = UtcToNy(TimeGMT());
   MqlDateTime t; TimeToStruct(ny, t);
   if(t.day_of_week == 0 || t.day_of_week == 6) return;
   int m = NyMinutes(ny);
   if(HavePosition() && m >= HhmmToMin(InpFlatHHMM) + 1) { CloseAll("15:55 flat"); return; }
   if(m >= 570 && m < HhmmToMin(InpFlatHHMM)) TryEntry(ny);
  }

void OnTradeTransaction(const MqlTradeTransaction &tx, const MqlTradeRequest &rq, const MqlTradeResult &rs)
  {
   if(tx.type != TRADE_TRANSACTION_DEAL_ADD || !HistoryDealSelect(tx.deal)) return;
   if(HistoryDealGetInteger(tx.deal, DEAL_MAGIC) != InpMagic) return;
   if(HistoryDealGetInteger(tx.deal, DEAL_ENTRY) != DEAL_ENTRY_OUT) return;
   long reason = HistoryDealGetInteger(tx.deal, DEAL_REASON);
   string why = reason == DEAL_REASON_SL ? "stop" : (reason == DEAL_REASON_TP ? "target" : "flat/other");
   Journal("exit", why, DoubleToString(HistoryDealGetDouble(tx.deal, DEAL_PRICE), _Digits),
           DoubleToString(HistoryDealGetDouble(tx.deal, DEAL_PROFIT) + HistoryDealGetDouble(tx.deal, DEAL_COMMISSION)
                          + HistoryDealGetDouble(tx.deal, DEAL_SWAP), 2),
           DoubleToString(AccountInfoDouble(ACCOUNT_BALANCE), 2), DoubleToString(AccountInfoDouble(ACCOUNT_EQUITY), 2));
  }
//+------------------------------------------------------------------+
