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
//| InpMode 1 = ORB (docs/PREREG_CFDBEST_20261217.md Addendum A):    |
//|   range = 09:30 .. HH:MM-1 bars; enter at the close of the first |
//|   bar from HH:MM to 11:59 whose close is beyond the range.       |
//| InpLinkOn = shared positions folder with the other bots on this  |
//|   PC (docs/PREREG_HEDGE2_20261217.md rule C): never opposite     |
//|   another account's open position; bridge/poslink.py is the      |
//|   futures side.                                                  |
//| InpMinHoldSec (docs/PREREG_CFDIMPROVE_20261217.md Addendum A,    |
//|   "H2"): no stop/target in the first N seconds after the fill;   |
//|   at N s it closes if price is beyond the stop or target, else   |
//|   it places them. Optional wide broker stop (InpCatStopMult x S) |
//|   for crashes only (0 = none).                                   |
//| InpEvalRiskPct: risk while in the challenge (InpIsFunded=false); |
//|   InpRiskPct once funded (CFDIMPROVE part P).                    |
//| InpPassPct (docs/PREREG_CFDBIG_20261223.md): in the challenge the|
//|   trade is closed as soon as it brings the account to the pass   |
//|   target; no more trades after that until InpIsFunded=true.      |
//| InpPairOn (docs/PREREG_CFDALIVE_20261226.md): two accounts of the |
//|   same owner on one PC, same direction, at most one trades a day;|
//|   InpPairBoth (docs/PREREG_CFDORDER_20261226.md): once both are  |
//|   funded, both may trade.                                        |
//| InpPausePct (docs/PREREG_CFDCOAST_20261224.md): on the funded    |
//|   account no new trade while the closed profit is at least this  |
//|   % of the account; goes on by itself once the payout is taken.  |
//| InpNewsWait (docs/PREREG_CFDRULES2_20261225.md): on the funded    |
//|   account the target is not taken 09:39-09:50 and 09:54-10:05    |
//|   New York (news windows); the stop stays. Right after a window  |
//|   the trade closes if the target was reached inside it, otherwise|
//|   the target is put back.                                        |
//| InpMinClean (docs/PREREG_CFDAGREE_20261225.md): on the funded     |
//|   account no trade when the opening move is messy: the distance   |
//|   from the 09:30 open to the signal close, divided by the        |
//|   high-low range of those minutes, is below this number.         |
//| v1.34: InpClockLots also after every payout (each cycle can start |
//|   at its first trade; docs/PREREG_CFDDAYS_20261225.md).           |
//| InpClockLots (docs/PREREG_CFDCLEAN2_20261225.md): a messy morning |
//|   is traded once with this size when the funded account has no   |
//|   trade yet, because the payout clock starts at the first trade. |
//| InpChalClean / InpChalMessy (docs/PREREG_CFDSTATE_20261225.md):  |
//|   challenge risk by balance band, "a/b/c/d" in % of the account: |
//|   below -1/3 of InpChalLossPct, below the start, to half of      |
//|   InpPassPct, above. Clean (0.5 or more) and messy mornings; 0 = |
//|   no trade. Never larger in a lower band. Empty = InpEvalRiskPct.|
//| v1.38: writes balance bookings (deposit, payout, reset) to        |
//|   opening_drive_account.txt once a minute, so that the scripts on |
//|   this PC notice them, and sends opening_drive_say.txt to the     |
//|   owner's phone (MT5 notifications). No effect on trading.        |
//| v1.39: no trade when the balance is far from InpAccountSize (below|
//|   0.55x or above 1.9x): another account was logged in and START   |
//|   has not set the bot up for it yet. No firm lets a real account  |
//|   get there, so a normal day is not affected. And no trade when a |
//|   trade that isn't the bot's is open in the account or was opened |
//|   in the last half hour (placed by hand on the phone): two at once|
//|   could break the daily loss limit.                               |
//| Own code by Jx's team; written for one account per terminal.     |
//+------------------------------------------------------------------+
#property copyright "LONG-CONVEXITY"
#property version   "1.39"


#include <Trade/Trade.mqh>

input string InpProgram        = "FundingPips 1-Step Flex"; // label written to the journal
input int    InpMode           = 0;      // 0 = opening drive (OD), 1 = range breakout (ORB)
input int    InpEntryHHMM      = 950;    // OD: New York time of the signal bar (950 = 09:50 bar). ORB: range end (1015)
input int    InpOrbLastHHMM    = 1159;   // ORB: last bar that may trigger an entry
input double InpK              = 6.0;    // target = K x stop (4 for TFW)
input double InpF              = 0.125;  // stop = F x M x 20-day median range (frozen by CFDSCALE)
input double InpM              = 1.0;    // 1.0 for 20-pt programs, 1.5 for Goat Premium
input double InpRiskPct        = 1.0;    // FUNDED: % of InpAccountSize lost at the stop
input double InpEvalRiskPct    = 1.5;    // CHALLENGE: % lost at the stop while InpIsFunded=false (0 = same as InpRiskPct)
input bool   InpIsFunded       = false;  // set true on the funded account
input string InpChalClean      = "";     // v1.35 CHALLENGE: risk % on clean mornings in four balance bands, "a/b/c/d" (empty = InpEvalRiskPct always)
input string InpChalMessy      = "";     // v1.35 CHALLENGE: the same on messy mornings (0 = no trade)
input double InpChalLossPct    = 10;     // v1.35 CHALLENGE: the firm's maximum loss in %, for the lowest band
input double InpPassPct        = 0;      // v1.29 CHALLENGE: pass target in % of InpAccountSize; the trade closes when it is reached. 0 = off
input int    InpPassMinDays    = 0;      // v1.29 CHALLENGE: profitable days the firm needs before a pass (0 = none)
input double InpPassDayPct     = 0.5;    // v1.29 CHALLENGE: a profitable day = at least this % of InpAccountSize
input double InpPassCommLot    = 0;      // v1.29: commission charged per 1.0 lot, round trip (added to the distance)
input double InpPausePct       = 0;      // v1.30 FUNDED: no new trades while closed profit >= this % of InpAccountSize (wait for the payout). 0 = off
input bool   InpNewsWait       = false;  // v1.31 FUNDED: no target exit 09:39-09:50 and 09:54-10:05 New York (profits closed in a news window are deducted)
input double InpMinClean       = 0;      // v1.32 FUNDED: least share of the opening range the move must cover (0.5 = half). 0 = take every trade
input double InpClockLots      = 0;      // FUNDED: lots for a messy first morning (v1.34: and first after a payout), so that the payout clock starts (0 = skip it too)
input int    InpMinHoldSec     = 0;      // 60 = no stop/target exit in the first 60 s (WSFunded, Funded Squad); 0 = off
input double InpMaxLev         = 0;      // cap size: notional <= this x InpAccountSize (FunderPro funded: 6, or 2 with Swing). 0 = off
input int    InpLimitSec       = 0;      // v1.25: >0 = enter with a limit at the signal-time bid (buy) / ask (sell), market after this many seconds unfilled; 0 = market
input bool   InpLimitAtMid     = false;  // v1.25: limit at the mid instead of bid/ask
input bool   InpAnchorTrigger  = true;   // v1.24: stop/target measured from the quote that triggers them (bid for buys, ask for sells), as in the backtest
input double InpSoftStopH      = 0;      // v1.24: >0 = stop acted on at a 1-minute close beyond S (soft); broker stop at this x S (hard). 0 = off
input double InpCatStopMult    = 5.0;    // with the hold: broker stop at this x S during the hold (crash guard); 0 = none
input double InpAccountSize    = 100000; // the account's starting size
input int    InpFlatHHMM       = 1555;   // close after this New York bar closes
input int    InpRangeDays      = 20;     // days in the median range
input int    InpLateMinutes    = 3;      // no entry if the terminal reaches the signal later than this
input double InpMaxSpreadPts   = 6.0;    // skip the day if the spread (index points) is wider at entry
input double InpPriceToIndex   = 1.0;    // index points per 1.0 of the broker's price (1 for US100 quoted in points)
input bool   InpServerUsDst    = true;   // broker server clock shifts with US daylight saving (most GMT+2/+3 servers)
input bool   InpServerEuDst    = false;  // server clock shifts with EU summer time instead (last Sun Mar .. last Sun Oct)
input int    InpServerGmtOffsetMin = -1; // -1 = read it live. Strategy Tester: the server's WINTER offset (120 for GMT+2/+3)
input bool   InpTradeEnabled   = true;   // false = journal the signal only (paper mode)
input string InpNewsFile       = "";     // optional MQL5/Files csv: "YYYY.MM.DD HH:MM" New York time per line
input int    InpNewsMinutes    = 0;      // skip entry if a news time is within this many minutes of entry
input string InpEarlyCloseFile = "";     // optional MQL5/Files csv "YYYY.MM.DD HH:MM" New York: on that date flatten at
                                         //   that minute instead of InpFlatHHMM (US holiday sessions / half days)
input bool   InpNewsHold       = false;  // true = skip the day if any news time falls between entry-2 min and the flat time+2 min
                                         //   (FunderPro funded without Swing: file with ISM 10:00 and FOMC 14:00 times)
input long   InpMagic          = 6020950;
input double InpMaxLotsPerOrder = 0;     // v1.28: firm per-order lot cap (e.g. Hola 5); 0 = broker maximum. Larger sizes are split
input string InpJournal        = "opening_drive_journal.csv";
input bool   InpLinkOn         = false;  // shared positions folder on (needed when Z or other CFD bots run on this PC)
input string InpLinkFolder     = "lc_positions";   // under the terminals' common Files folder (FILE_COMMON)
input string InpEngineId       = "cfd:account1";   // unique per account, e.g. cfd:fundingpips1
input int    InpClaimWaitSec   = 2;      // wait after the claim before re-reading (all bots)
input int    InpZWaitSec       = 10;     // wait instead when a futures order rests on the opposite side
input bool   InpPairOn         = false;  // v1.36: two accounts on this PC share the days, at most one of them trades a day
input int    InpPairRank       = 1;      // v1.36: 1 = the account bought first, 2 = the spare. The two bots need different numbers
input string InpPairFolder     = "lc_pair";  // v1.36: under the terminals' common Files folder; the same in both bots
input bool   InpPairBoth       = true;   // v1.37: once both accounts are funded, both may take the morning's trade (only with InpPairOn)
input int    InpPairQuietDays  = 14;     // v1.36: an account without a trade for this many days goes first (firms close accounts after 30)

CTrade trade;
// v1.26: a trade call counts as done only when the server says so (retcode), not on the bool alone
bool TradeDone(bool ok)
  {
   uint rc = trade.ResultRetcode();
   return ok && (rc == TRADE_RETCODE_DONE || rc == TRADE_RETCODE_PLACED || rc == TRADE_RETCODE_DONE_PARTIAL);
  }
string gvDay;           // last New York day traded (survives restarts)
string linkState = "";
datetime newsTimes[];
string   earlyDays[];
int      earlyMins[];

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

bool EuDst(datetime utc)
  {
   MqlDateTime u; TimeToStruct(utc, u);
   datetime s = NthSunday(u.year, 4, 1) - 7 * 86400 + 3600;    // last Sunday of March 01:00 UTC
   datetime e = NthSunday(u.year, 11, 1) - 7 * 86400 + 3600;   // last Sunday of October 01:00 UTC
   return utc >= s && utc < e;
  }

// does the broker server clock run on summer time at this UTC instant
bool SrvDst(datetime utc) { return InpServerEuDst ? EuDst(utc) : (InpServerUsDst && UsDst(utc)); }

datetime UtcToNy(datetime utc) { return utc - (UsDst(utc) ? 4 : 5) * 3600; }

// The tester has no real GMT clock (TimeGMT() there follows the server clock), so a fixed offset is used there.
bool FixedOffset() { return InpServerGmtOffsetMin >= 0 || MQLInfoInteger(MQL_TESTER) != 0; }

int FixedOffsetAt(datetime server)
  {
   int base = (InpServerGmtOffsetMin >= 0 ? InpServerGmtOffsetMin : 120) * 60;
   if(SrvDst(server - base)) base += 3600;
   return base;
  }

datetime NowUtc()
  {
   if(!FixedOffset()) return TimeGMT();
   datetime srv = TimeCurrent();
   return srv - FixedOffsetAt(srv);
  }

int ServerOffsetNow()
  {
   if(FixedOffset()) return FixedOffsetAt(TimeCurrent());
   long d = (long)(TimeTradeServer() - TimeGMT());
   return (int)(MathRound(d / 1800.0) * 1800);        // round to 30 minutes
  }

// server time of a bar -> UTC, assuming the server keeps today's offset, shifted by the server's DST calendar
datetime BarUtc(datetime server)
  {
   if(FixedOffset()) return server - FixedOffsetAt(server);
   int off = ServerOffsetNow();
   datetime utc = server - off;
   if(InpServerUsDst || InpServerEuDst)
     {
      bool nowDst = SrvDst(NowUtc());
      bool thenDst = SrvDst(utc);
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
   datetime utc = NowUtc();
   FileWrite(fh, TimeToString(utc, TIME_DATE | TIME_SECONDS), TimeToString(UtcToNy(utc), TIME_DATE | TIME_SECONDS),
             InpProgram + (InpPairOn ? " #" + IntegerToString(InpPairRank) : ""), what, a, b, c, d, e, f, g, h, i, j);
   FileClose(fh);
  }

//---------------------------------------------------------------- data
// Per New York day, 09:30-15:55 high/low from M1 bars; returns days found (oldest first).
int RthRanges(int lookbackDays, string &days[], double &ranges[], double &open930[], double &sigClose[], int sigMin)
  {
   MqlRates r[];
   datetime to = FixedOffset() ? TimeCurrent() : TimeTradeServer();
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

// v1.32: |signal close - 09:30 open| / (high - low) of today's bars from 09:30 to the signal bar. -1 = bars missing.
double OpeningClean(double o930, double sClose, int sigMin)
  {
   MqlRates r[];
   datetime to = FixedOffset() ? TimeCurrent() : TimeTradeServer();
   int n = CopyRates(_Symbol, PERIOD_M1, to - (datetime)7200, to, r);
   string today = NyDay(UtcToNy(NowUtc()));
   double hi = 0, lo = 0; int k = 0;
   for(int i = 0; i < n; i++)
     {
      datetime ny = UtcToNy(BarUtc(r[i].time));
      int m = NyMinutes(ny);
      if(m < 570 || m > sigMin || NyDay(ny) != today) continue;      // the bar still forming is not used
      hi = (k == 0) ? r[i].high : MathMax(hi, r[i].high);
      lo = (k == 0) ? r[i].low : MathMin(lo, r[i].low);
      k++;
     }
   return (k == 0 || hi <= lo) ? -1 : MathAbs(sClose - o930) / (hi - lo);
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
   if(InpNewsHold)
     {
      datetime flat = StringToTime(NyDay(nyEntry)) + (datetime)(HhmmToMin(InpFlatHHMM) * 60 + 60);
      for(int i = 0; i < ArraySize(newsTimes); i++)
         if(newsTimes[i] >= nyEntry - 120 && newsTimes[i] <= flat + 120) return true;
     }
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

void LoadEarly()
  {
   ArrayResize(earlyDays, 0); ArrayResize(earlyMins, 0);
   if(InpEarlyCloseFile == "") return;
   int fh = FileOpen(InpEarlyCloseFile, FILE_READ | FILE_TXT | FILE_ANSI);
   if(fh == INVALID_HANDLE) { Print("early-close file not found: ", InpEarlyCloseFile); return; }
   while(!FileIsEnding(fh))
     {
      string s = FileReadString(fh);
      if(StringLen(s) < 16) continue;
      datetime t = StringToTime(s);
      int k = ArraySize(earlyDays); ArrayResize(earlyDays, k + 1); ArrayResize(earlyMins, k + 1);
      earlyDays[k] = TimeToString(t, TIME_DATE); earlyMins[k] = NyMinutes(t);
     }
   FileClose(fh);
  }

// New York minute from which the position is closed today (default: after the InpFlatHHMM bar closes)
int FlatAtMin(datetime ny)
  {
   string d = NyDay(ny);
   for(int i = 0; i < ArraySize(earlyDays); i++)
      if(earlyDays[i] == d) return MathMin(earlyMins[i], HhmmToMin(InpFlatHHMM) + 1);
   return HhmmToMin(InpFlatHHMM) + 1;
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
         bool ok = TradeDone(trade.PositionClose(t));
         Journal("flat", why, ok ? "ok" : "FAILED", IntegerToString(trade.ResultRetcode()));
        }
     }
  }

//---------------------------------------------------------------- shared positions folder (bridge/poslink.py format)
// One file per engine: engine,direction,state,since_epoch,until_epoch,updated_epoch (UTC). States: flat|resting|claim|open.
string LinkName(string engine)
  {
   string out = "";
   for(int i = 0; i < StringLen(engine); i++)
     {
      ushort ch = StringGetCharacter(engine, i);
      bool ok = (ch >= '0' && ch <= '9') || (ch >= 'a' && ch <= 'z') || (ch >= 'A' && ch <= 'Z') || ch == '-' || ch == '_' || ch == '.';
      out += ok ? ShortToString(ch) : "_";
     }
   return out;
  }

long NyTodayAtUtc(datetime nyNow, int hhmm)
  {
   datetime nyMid = StringToTime(NyDay(nyNow));
   datetime ny = nyMid + (datetime)(HhmmToMin(hhmm) * 60);
   return (long)(ny + (UsDst(NowUtc()) ? 4 : 5) * 3600);
  }

bool LinkPublish(int dir, string state, long since)
  {
   if(!InpLinkOn) return true;
   string base = InpLinkFolder + "\\" + LinkName(InpEngineId);
   string tmp = base + ".tmp", dst = base + ".csv";
   datetime ny = UtcToNy(NowUtc());
   string line = InpEngineId + "," + IntegerToString(state == "flat" ? 0 : dir) + "," + state + "," + IntegerToString(since) + ","
                 + IntegerToString(NyTodayAtUtc(ny, 1600)) + "," + IntegerToString((long)NowUtc()) + "\n";
   int fh = FileOpen(tmp, FILE_WRITE | FILE_TXT | FILE_ANSI | FILE_COMMON);
   if(fh == INVALID_HANDLE) { Journal("link", "write failed", IntegerToString(GetLastError())); return false; }
   FileWriteString(fh, line);
   FileClose(fh);
   if(!FileMove(tmp, FILE_COMMON, dst, FILE_REWRITE | FILE_COMMON))
     { Journal("link", "rename failed", IntegerToString(GetLastError())); return false; }
   if(state != linkState) { linkState = state; Journal("link", "state", state, IntegerToString(dir)); }
   return true;
  }

// Other engines' live rows opposite `dir` in one of `states` (e.g. "open,claim"). Returns -1 if a file is unreadable.
// whoOut: first such engine; sinceOut: its since.
int LinkOpposite(int dir, string states, string &whoOut, long &sinceOut)
  {
   whoOut = ""; sinceOut = 0;
   string name;
   long h = FileFindFirst(InpLinkFolder + "\\*.csv", name, FILE_COMMON);
   if(h == INVALID_HANDLE) return 0;                       // empty folder
   int found = 0;
   long now = (long)NowUtc();
   do
     {
      if(name == LinkName(InpEngineId) + ".csv") continue;
      string line = "";
      bool ok = false;
      for(int tries = 0; tries < 5 && !ok; tries++)
        {
         int fh = FileOpen(InpLinkFolder + "\\" + name, FILE_READ | FILE_TXT | FILE_ANSI | FILE_COMMON | FILE_SHARE_READ | FILE_SHARE_WRITE);
         if(fh != INVALID_HANDLE) { line = FileReadString(fh); FileClose(fh); ok = true; }
         else Sleep(100);
        }
      if(!ok) { FileFindClose(h); Journal("link", "unreadable", name); return -1; }
      string f[];
      if(StringLen(line) == 0) continue;
      if(StringSplit(line, ',', f) < 6) { FileFindClose(h); Journal("link", "bad line", name, line); return -1; }
      int d = (int)StringToInteger(f[1]);
      long until = StringToInteger(f[4]);
      if(f[0] == InpEngineId || until <= now) continue;
      if(d == -dir && StringFind("," + states + ",", "," + f[2] + ",") >= 0)
        {
         found++;
         long since = StringToInteger(f[3]);
         if(whoOut == "" || since < sinceOut || (since == sinceOut && f[0] < whoOut)) { whoOut = f[0]; sinceOut = since; }
        }
     }
   while(FileFindNext(h, name));
   FileFindClose(h);
   return found;
  }

// HEDGE2 rule C, CFD side. true = this bot may enter `dir` now (its claim is written).
bool LinkClear(int dir)
  {
   if(!InpLinkOn) return true;
   string who; long since;
   int n = LinkOpposite(dir, "open,claim", who, since);
   if(n < 0) { Journal("skip", "link: positions folder unreadable"); return false; }
   if(n > 0) { Journal("skip", "link: opposite side held", who); return false; }
   if(!InpTradeEnabled) return true;                       // paper mode reads but never claims
   string zWho; long zSince;
   int resting = LinkOpposite(dir, "resting", zWho, zSince);
   long mine = (long)NowUtc();
   if(!LinkPublish(dir, "claim", mine)) { Journal("skip", "link: claim not written"); return false; }
   int wait = (resting > 0) ? MathMax(InpZWaitSec, InpClaimWaitSec) : InpClaimWaitSec;
   Sleep(wait * 1000);
   if(LinkOpposite(dir, "open", who, since) != 0) { LinkPublish(0, "flat", mine); Journal("skip", "link: opposite opened during claim", who); return false; }
   n = LinkOpposite(dir, "claim", who, since);
   if(n < 0) { LinkPublish(0, "flat", mine); Journal("skip", "link: positions folder unreadable"); return false; }
   if(n > 0 && (since < mine || (since == mine && who < InpEngineId)))
     { LinkPublish(0, "flat", mine); Journal("skip", "link: earlier opposite claim", who); return false; }
   if(resting > 0) Journal("link", "futures order rested opposite; claimed first", zWho, IntegerToString(wait));
   return true;
  }

int PositionDir()
  {
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong t = PositionGetTicket(i);
      if(PositionSelectByTicket(t) && PositionGetInteger(POSITION_MAGIC) == InpMagic && PositionGetString(POSITION_SYMBOL) == _Symbol)
         return PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? 1 : -1;
     }
   return 0;
  }

// Today's New York bars from 09:30 (closed or forming), oldest first.
int TodayBars(datetime nyNow, MqlRates &out[], int &mins[])
  {
   MqlRates r[];
   datetime to = FixedOffset() ? TimeCurrent() : TimeTradeServer();
   int n = CopyRates(_Symbol, PERIOD_M1, to - 8 * 3600, to, r);
   ArrayResize(out, 0); ArrayResize(mins, 0);
   string today = NyDay(nyNow);
   int k = 0;
   for(int i = 0; i < n; i++)
     {
      datetime ny = UtcToNy(BarUtc(r[i].time));
      if(NyDay(ny) != today) continue;
      int m = NyMinutes(ny);
      if(m < 570 || m > 955) continue;
      ArrayResize(out, k + 1); ArrayResize(mins, k + 1);
      out[k] = r[i]; mins[k] = m; k++;
     }
   return k;
  }

// ORB: 0 = keep waiting, +1/-1 = breakout direction (barMin set), 9 = no breakout today.
int OrbSignal(datetime nyNow, int &barMin, double &rHi, double &rLo)
  {
   int T = HhmmToMin(InpEntryHHMM), last = HhmmToMin(InpOrbLastHHMM);
   int now = NyMinutes(nyNow);
   MqlRates b[]; int mins[];
   int n = TodayBars(nyNow, b, mins);
   if(n == 0 || mins[0] != 570) return now > last + 1 ? 9 : 0;
   bool have = false; rHi = 0; rLo = 0;
   for(int i = 0; i < n; i++)
      if(mins[i] < T) { if(!have) { rHi = b[i].high; rLo = b[i].low; have = true; } rHi = MathMax(rHi, b[i].high); rLo = MathMin(rLo, b[i].low); }
   if(!have) return 0;
   for(int i = 0; i < n; i++)
     {
      if(mins[i] < T || mins[i] > last || mins[i] >= now) continue;   // closed bars of the scan window only
      barMin = mins[i];
      if(b[i].close > rHi) return 1;
      if(b[i].close < rLo) return -1;
     }
   return now > last + 1 ? 9 : 0;
  }

// v1.33: has this bot traded on this account? v1.34: since the last balance booking (first deposit or payout).
// A failed look-up counts as yes (then nothing extra is traded).
bool HasTraded()
  {
   if(!HistorySelect(0, TimeCurrent() + 86400)) return true;
   for(int i = HistoryDealsTotal() - 1; i >= 0; i--)
     {
      ulong tk = HistoryDealGetTicket(i);
      if(tk != 0 && HistoryDealGetInteger(tk, DEAL_MAGIC) == InpMagic) return true;
      if(tk != 0 && HistoryDealGetInteger(tk, DEAL_TYPE) == DEAL_TYPE_BALANCE) return false;
     }
   return false;
  }

// v1.39: a trade in this account that isn't the bot's: still open, or opened in the last half hour
bool HandTrade()
  {
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong t = PositionGetTicket(i);
      if(PositionSelectByTicket(t) && PositionGetInteger(POSITION_MAGIC) != InpMagic) return true;
     }
   if(!HistorySelect(TimeCurrent() - 1800, TimeCurrent() + 86400)) return false;
   for(int i = HistoryDealsTotal() - 1; i >= 0; i--)
     {
      ulong tk = HistoryDealGetTicket(i);
      long ty = HistoryDealGetInteger(tk, DEAL_TYPE);
      if(tk != 0 && (ty == DEAL_TYPE_BUY || ty == DEAL_TYPE_SELL) && HistoryDealGetInteger(tk, DEAL_ENTRY) == DEAL_ENTRY_IN
         && HistoryDealGetInteger(tk, DEAL_MAGIC) != InpMagic) return true;
     }
   return false;
  }

// v1.35: challenge risk for this morning; -1 = the inputs are not four numbers
double ChalRisk(double clean)
  {
   string p[];
   if(StringSplit(clean >= 0.5 ? InpChalClean : InpChalMessy, '/', p) != 4 || InpPassPct <= 0 || InpChalLossPct <= 0) return -1;
   double b = AccountInfoDouble(ACCOUNT_BALANCE) / InpAccountSize * 100.0 - 100.0;
   int k = b <= -InpChalLossPct / 3.0 ? 0 : b < -0.0000001 ? 1 : b < InpPassPct / 2.0 - 0.0000001 ? 2 : 3;
   return StringToDouble(p[k]);
  }

double RiskPctNow() { return (InpIsFunded || InpEvalRiskPct <= 0) ? InpRiskPct : InpEvalRiskPct; }

bool LimitPending();

//---------------------------------------------------------------- v1.29: close at the challenge target
// Profitable days so far: net result of this bot's deals per server day (a US session never crosses server midnight).
int PassGoodDays()
  {
   if(InpPassMinDays <= 0 || !HistorySelect(0, TimeCurrent() + 86400)) return 0;
   int good = 0;
   long day = -1;
   double sum = 0, need = InpPassDayPct / 100.0 * InpAccountSize;
   int n = HistoryDealsTotal();
   for(int i = 0; i < n; i++)
     {
      ulong tk = HistoryDealGetTicket(i);
      if(tk == 0 || HistoryDealGetInteger(tk, DEAL_MAGIC) != InpMagic) continue;
      long d = HistoryDealGetInteger(tk, DEAL_TIME) / 86400;
      if(d != day) { if(day >= 0 && sum >= need) good++; day = d; sum = 0; }
      sum += HistoryDealGetDouble(tk, DEAL_PROFIT) + HistoryDealGetDouble(tk, DEAL_COMMISSION) + HistoryDealGetDouble(tk, DEAL_SWAP);
     }
   if(day >= 0 && sum >= need) good++;
   return good;
  }

// Money the next trade must make to finish the challenge (0.05% spare). -1 = lock off, 0 = already passed.
double PassNeed()
  {
   if(InpIsFunded || InpPassPct <= 0) return -1;
   double bal = AccountInfoDouble(ACCOUNT_BALANCE), target = InpAccountSize * (1.0 + InpPassPct / 100.0);
   int missing = InpPassMinDays > 0 ? InpPassMinDays - PassGoodDays() : 0;
   if(bal >= target - 0.005 && missing <= 0) return 0;
   double left = target + 0.0005 * InpAccountSize - bal, day = (InpPassDayPct + 0.05) / 100.0 * InpAccountSize;
   if(left <= 0 || missing > 0) return MathMax(left, day);     // days still missing: this trade must also be a profitable day
   return left;
  }

// The nearer of the normal target and the price where the trade has made PassNeed(). px = expected fill price.
double PassTp(int dir, double px, double lots, double tp)
  {
   double need = PassNeed();
   if(need <= 0 || lots <= 0) return tp;
   double perPrice = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE) / SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
   if(perPrice <= 0) return tp;
   double p = NormalizeDouble(px + dir * (need + InpPassCommLot * lots) / (perPrice * lots), _Digits);
   if(dir * (tp - p) <= 0) return tp;
   Journal("pass target", DoubleToString(need, 2), DoubleToString(p, _Digits), DoubleToString(tp, _Digits));
   return p;
  }

//---------------------------------------------------------------- first-minute hold (H2)
// Global variables (survive restarts): HOLD_SL / HOLD_TP = the real stop/target prices, HOLD_ON = 1 while pending.
string gvHoldOn, gvHoldSl, gvHoldTp, gvSoft, gvHard, gvWaitTp, gvWaitHit;
string gvLimT, gvLimUntil, gvLimDir, gvLimLots, gvLimDist, gvLimSoft;   // v1.25 limit entry (survive restarts)

void HoldCheck()
  {
   if(InpMinHoldSec <= 0 || !GlobalVariableCheck(gvHoldOn) || GlobalVariableGet(gvHoldOn) < 0.5) return;
   if(LimitPending()) return;                                 // v1.25: the hold starts at the limit fill
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong t = PositionGetTicket(i);
      if(!PositionSelectByTicket(t) || PositionGetInteger(POSITION_MAGIC) != InpMagic || PositionGetString(POSITION_SYMBOL) != _Symbol)
         continue;
      long openedMs = PositionGetInteger(POSITION_TIME_MSC);           // server time of the fill, ms
      datetime srv = FixedOffset() ? TimeCurrent() : TimeTradeServer();
      if((long)srv * 1000 < openedMs + (long)InpMinHoldSec * 1000) return;   // v1.27: a full N s (was up to 1 s short)
      int dir = PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? 1 : -1;
      double sl = GlobalVariableGet(gvHoldSl), tp = GlobalVariableGet(gvHoldTp);
      double px = dir > 0 ? SymbolInfoDouble(_Symbol, SYMBOL_BID) : SymbolInfoDouble(_Symbol, SYMBOL_ASK);
      GlobalVariableSet(gvHoldOn, 0);
      if(dir * (px - sl) <= 0 || dir * (px - tp) >= 0)
        {
         bool ok = TradeDone(trade.PositionClose(t));
         Journal("flat", dir * (px - sl) <= 0 ? "hold end: beyond stop" : "hold end: beyond target", ok ? "ok" : "FAILED",
                 IntegerToString(trade.ResultRetcode()), DoubleToString(px, _Digits));
         if(!ok) GlobalVariableSet(gvHoldOn, 1);                // v1.26: try again next second
         return;
        }
      double slPlace = (InpSoftStopH > 0 && GlobalVariableCheck(gvHard)) ? GlobalVariableGet(gvHard) : sl;
      bool ok = TradeDone(trade.PositionModify(t, NormalizeDouble(slPlace, _Digits), NormalizeDouble(tp, _Digits)));
      Journal("hold", "stop/target placed", ok ? "ok" : "FAILED", IntegerToString(trade.ResultRetcode()),
              DoubleToString(slPlace, _Digits), DoubleToString(tp, _Digits), IntegerToString((int)((long)srv - openedMs / 1000)));
      if(!ok) GlobalVariableSet(gvHoldOn, 1);                  // try again next second
      return;
     }
   GlobalVariableSet(gvHoldOn, 0);                            // no position (closed elsewhere)
  }

//---------------------------------------------------------------- news wait, v1.31
// gvWaitTp = the target taken off for the window (0 = none), gvWaitHit = 1 once the price reached it; both survive restarts.
// Checked every second, m = New York minutes.
bool InNewsWindow(int m) { return (m >= 579 && m <= 590) || (m >= 594 && m <= 605); }

void NewsWaitCheck(int m)
  {
   if(!InpNewsWait || !InpIsFunded) return;
   if(InpMinHoldSec > 0 && GlobalVariableCheck(gvHoldOn) && GlobalVariableGet(gvHoldOn) > 0.5) return;  // hold first
   bool in = InNewsWindow(m), left = false;
   double saved = GlobalVariableCheck(gvWaitTp) ? GlobalVariableGet(gvWaitTp) : 0;
   if(!in && saved <= 0) return;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong t = PositionGetTicket(i);
      if(!PositionSelectByTicket(t) || PositionGetInteger(POSITION_MAGIC) != InpMagic || PositionGetString(POSITION_SYMBOL) != _Symbol)
         continue;
      double sl = PositionGetDouble(POSITION_SL), tp = PositionGetDouble(POSITION_TP);
      int dir = PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? 1 : -1;
      double px = dir > 0 ? SymbolInfoDouble(_Symbol, SYMBOL_BID) : SymbolInfoDouble(_Symbol, SYMBOL_ASK);
      if(saved > 0 && dir * (px - saved) >= 0) GlobalVariableSet(gvWaitHit, 1);
      if(in)
        {
         left = true;
         if(tp <= 0) continue;
         GlobalVariableSet(gvWaitTp, tp); saved = tp;         // stored before it is removed
         bool ok = TradeDone(trade.PositionModify(t, sl, 0));
         Journal("newswait", "target off", ok ? "ok" : "FAILED", IntegerToString(trade.ResultRetcode()), DoubleToString(tp, _Digits));
         continue;
        }
      bool done;
      if(GlobalVariableCheck(gvWaitHit) && GlobalVariableGet(gvWaitHit) > 0.5)
        {
         done = TradeDone(trade.PositionClose(t));
         Journal("flat", "news window over: target was reached", done ? "ok" : "FAILED", IntegerToString(trade.ResultRetcode()), DoubleToString(px, _Digits));
        }
      else
        {
         done = tp > 0 || TradeDone(trade.PositionModify(t, sl, saved));
         Journal("newswait", "target back", done ? "ok" : "FAILED", IntegerToString(trade.ResultRetcode()), DoubleToString(saved, _Digits));
        }
      if(!done) left = true;                                   // try again next second
     }
   if(!left) { GlobalVariableSet(gvWaitTp, 0); GlobalVariableSet(gvWaitHit, 0); }
  }

//---------------------------------------------------------------- close-based (soft) stop, v1.24
// gvSoft = soft stop price (0 = none). Checked every second: the last CLOSED 1-minute bar that started at or after the
// entry minute; a buy exits when that bar's bid close is at/below the soft stop, a sell when its ask close (bid close +
// the bar's spread) is at/above it. The broker holds the hard stop (InpSoftStopH x S) and the target.
void SoftCheck()
  {
   if(InpSoftStopH <= 0 || !GlobalVariableCheck(gvSoft) || GlobalVariableGet(gvSoft) <= 0) return;
   if(InpMinHoldSec > 0 && GlobalVariableCheck(gvHoldOn) && GlobalVariableGet(gvHoldOn) > 0.5) return;  // hold first
   int dir = PositionDir();
   if(dir == 0) { GlobalVariableSet(gvSoft, 0); return; }
   long opened = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong t = PositionGetTicket(i);
      if(PositionSelectByTicket(t) && PositionGetInteger(POSITION_MAGIC) == InpMagic && PositionGetString(POSITION_SYMBOL) == _Symbol)
         opened = PositionGetInteger(POSITION_TIME_MSC) / 1000;
     }
   MqlRates r[];
   if(CopyRates(_Symbol, PERIOD_M1, 1, 1, r) != 1) return;
   if((long)r[0].time < (opened / 60) * 60) return;            // bar must start at or after the entry minute
   double soft = GlobalVariableGet(gvSoft);
   double cl = dir > 0 ? r[0].close : r[0].close + r[0].spread * _Point;
   if(dir * (cl - soft) <= 0)
     {
      CloseAll("soft stop: 1-minute close beyond the stop");
      if(!HavePosition()) GlobalVariableSet(gvSoft, 0);        // v1.26: still open -> try again next second
     }
  }

//---------------------------------------------------------------- limit entry, v1.25
// TryEntry places the limit (stop/target already set from the signal-time trigger quote, as the backtest). LimitCheck,
// every second: filled -> arm the soft stop; still pending after InpLimitSec -> delete it and send a market order,
// stop/target re-measured from the quote at that moment; cancelled/rejected by the broker -> market at once.
datetime SrvNow() { return FixedOffset() ? TimeCurrent() : TimeTradeServer(); }

bool LimitPending() { return GlobalVariableCheck(gvLimT) && GlobalVariableGet(gvLimT) > 0; }

double PerOrderMax()
  {
   double vmax = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   return (InpMaxLotsPerOrder > 0 && (vmax <= 0 || InpMaxLotsPerOrder < vmax)) ? InpMaxLotsPerOrder : vmax;
  }

// v1.28: one market order per chunk of at most PerOrderMax() lots, same stop/target on each (an outside audit found
// v1.27 cut the size to the per-order maximum instead). Every exit routine already loops over all positions with the
// magic number. True if any chunk filled; the journal shows chunks sent and filled.
bool SendSplit(int dir, double lots, double sl0, double tp0, string cm)
  {
   double per = PerOrderMax(), step = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP), vmin = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   if(per <= 0) per = lots;
   int sent = 0, filled = 0;
   double left = lots, done = 0;
   while(left >= vmin - 1e-9 && sent < 100)
     {
      double q = MathMin(left, per);
      q = MathFloor(q / step + 1e-9) * step;
      if(q < vmin) break;
      sent++;
      if(TradeDone(dir > 0 ? trade.Buy(q, _Symbol, 0, sl0, tp0, cm) : trade.Sell(q, _Symbol, 0, sl0, tp0, cm))) { filled++; done += q; }
      left -= q;
     }
   if(sent > 1) Journal("split", IntegerToString(sent), IntegerToString(filled), DoubleToString(done, 2), DoubleToString(lots, 2));
   return filled > 0;
  }

bool SendMarket(int dir, double lots, double pDist, string why)
  {
   double price = dir > 0 ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double anchor = InpAnchorTrigger ? (dir > 0 ? SymbolInfoDouble(_Symbol, SYMBOL_BID) : SymbolInfoDouble(_Symbol, SYMBOL_ASK)) : price;
   double sl = NormalizeDouble(anchor - dir * pDist, _Digits);
   double tp = NormalizeDouble(anchor + dir * InpK * pDist, _Digits);
   tp = PassTp(dir, price, lots, tp);                          // v1.29
   double hard = InpSoftStopH > 0 ? NormalizeDouble(anchor - dir * InpSoftStopH * pDist, _Digits) : sl;
   double sl0 = hard, tp0 = tp;
   if(InpMinHoldSec > 0)
     {
      sl0 = InpCatStopMult > 0 ? NormalizeDouble(price - dir * InpCatStopMult * pDist, _Digits) : 0;
      tp0 = 0;
      GlobalVariableSet(gvHoldSl, sl); GlobalVariableSet(gvHoldTp, tp); GlobalVariableSet(gvHoldOn, 1);
      GlobalVariableSet(gvHard, hard);
     }
   trade.SetExpertMagicNumber(InpMagic);                      // v1.26: also right after a restart
   trade.SetDeviationInPoints(50);
   bool ok = SendSplit(dir, lots, sl0, tp0, why);
   if(ok && InpSoftStopH > 0) GlobalVariableSet(gvSoft, sl);
   if(!ok && InpMinHoldSec > 0) GlobalVariableSet(gvHoldOn, 0);
   Journal("entry", ok ? "ok" : "FAILED", why, IntegerToString(trade.ResultRetcode()), DoubleToString(trade.ResultPrice(), _Digits),
           DoubleToString(sl, _Digits), DoubleToString(tp, _Digits), DoubleToString(lots, 2));
   return ok;
  }

void LimitCheck()
  {
   if(!GlobalVariableCheck(gvLimT) || GlobalVariableGet(gvLimT) <= 0) return;
   ulong tk = (ulong)GlobalVariableGet(gvLimT);
   int dir = (int)GlobalVariableGet(gvLimDir);
   double lots = GlobalVariableGet(gvLimLots), pDist = GlobalVariableGet(gvLimDist);
   if(OrderSelect(tk))                                        // still pending
     {
      if((long)SrvNow() < (long)GlobalVariableGet(gvLimUntil)) return;
      bool del = TradeDone(trade.OrderDelete(tk));
      if(OrderSelect(tk)) { Journal("limit", del ? "delete sent, order still resting" : "delete FAILED", IntegerToString(trade.ResultRetcode())); return; }   // v1.26: retry next second
      GlobalVariableSet(gvLimT, 0);
      if(HavePosition()) { Journal("limit", "filled while expiring"); if(InpSoftStopH > 0) GlobalVariableSet(gvSoft, GlobalVariableGet(gvLimSoft)); return; }
      SendMarket(dir, lots, pDist, "limit unfilled after " + IntegerToString(InpLimitSec) + " s: market");
      return;
     }
   GlobalVariableSet(gvLimT, 0);
   if(HavePosition())
     {
      Journal("limit", "filled");
      if(InpSoftStopH > 0) GlobalVariableSet(gvSoft, GlobalVariableGet(gvLimSoft));
      return;
     }
   long state = HistoryOrderSelect(tk) ? HistoryOrderGetInteger(tk, ORDER_STATE) : -1;
   if(state == ORDER_STATE_FILLED || state == ORDER_STATE_PARTIAL) { Journal("limit", "filled and already closed"); return; }
   SendMarket(dir, lots, pDist, "limit gone (state " + IntegerToString((int)state) + "): market");
  }

//---------------------------------------------------------------- v1.36: two accounts share the days (docs/PREREG_CFDALIVE_20261226.md)
// One file per account, <folder>/rank<n>.csv: day,rank,funded,last trade (New York day number),state. States: ready|claim|traded|out.
// Order for the day, from both files: an account quiet for InpPairQuietDays first (longest pause first), then funded before
// challenge, then rank 1. The first decides as always and writes "traded" or "out"; the other acts only on "out".
// v1.37 InpPairBoth: if both accounts are funded, neither waits for the other.
// No file of today from the other bot (it is not running) = go alone. A file of today without an answer = no trade.
string pairDay = "", pairState = "";
long   pairLast = 0;
bool   pairSent = false;                                    // an order was sent today (also when it failed: then the other stays out)

string PairFile(int rank) { return InpPairFolder + "\\rank" + IntegerToString(rank) + ".csv"; }

long PairDayNo(datetime server) { return (long)UtcToNy(BarUtc(server)) / 86400; }   // New York day number, the same on every broker's clock

long PairLastTrade()                                        // last deal of this bot; without one, the first booking of the account
  {
   if(!HistorySelect(0, TimeCurrent() + 86400)) return PairDayNo(TimeCurrent());
   int n = HistoryDealsTotal();
   for(int i = n - 1; i >= 0; i--)
     {
      ulong tk = HistoryDealGetTicket(i);
      if(tk != 0 && HistoryDealGetInteger(tk, DEAL_MAGIC) == InpMagic) return PairDayNo((datetime)HistoryDealGetInteger(tk, DEAL_TIME));
     }
   ulong t0 = n > 0 ? HistoryDealGetTicket(0) : 0;
   return PairDayNo(t0 != 0 ? (datetime)HistoryDealGetInteger(t0, DEAL_TIME) : TimeCurrent());
  }

// 1 = the row of today, 0 = none of today, -1 = there but unreadable
int PairRead(int rank, bool &funded, long &last, string &state)
  {
   if(!FileIsExist(PairFile(rank), FILE_COMMON)) return 0;
   for(int tries = 0; tries < 5; tries++)
     {
      int fh = FileOpen(PairFile(rank), FILE_READ | FILE_TXT | FILE_ANSI | FILE_COMMON | FILE_SHARE_READ | FILE_SHARE_WRITE);
      if(fh != INVALID_HANDLE)
        {
         string line = FileReadString(fh), f[];
         FileClose(fh);
         if(StringSplit(line, ',', f) == 5)
           {
            if(f[0] != pairDay) return 0;
            funded = f[2] == "1"; last = StringToInteger(f[3]); state = f[4];
            return 1;
           }
        }
      Sleep(100);
     }
   return -1;
  }

bool PairWrite(string state)
  {
   string tmp = InpPairFolder + "\\rank" + IntegerToString(InpPairRank) + ".tmp";
   int fh = FileOpen(tmp, FILE_WRITE | FILE_TXT | FILE_ANSI | FILE_COMMON);
   bool ok = fh != INVALID_HANDLE;
   if(ok)
     {
      ok = FileWriteString(fh, pairDay + "," + IntegerToString(InpPairRank) + "," + (InpIsFunded ? "1" : "0") + "," + IntegerToString(pairLast) + "," + state) > 0;
      FileClose(fh);
      ok = ok && FileMove(tmp, FILE_COMMON, PairFile(InpPairRank), FILE_REWRITE | FILE_COMMON);
     }
   Journal("pair", ok ? state : "write FAILED", state, IntegerToString(pairLast), ok ? "" : IntegerToString(GetLastError()));
   if(ok) pairState = state;
   return ok;
  }

void PairDaily(datetime nyNow)                              // once a day and after every start of the bot
  {
   string today = NyDay(nyNow);
   if(!InpPairOn || pairDay == today) return;
   pairDay = today;
   pairLast = PairLastTrade();
   bool fu; long la; string st = "";
   bool decided = GlobalVariableCheck(gvDay) && TimeToString((datetime)GlobalVariableGet(gvDay), TIME_DATE) == today;
   int got = PairRead(InpPairRank, fu, la, st);
   // restart during the day: keep an answer already given; if unsure whether an order went out, say "traded"
   if(got == 1 && (st == "traded" || st == "out")) { PairWrite(st); return; }
   PairWrite(decided || got < 0 || st == "claim" ? "traded" : "ready");
  }

// 1 = decide now, 0 = wait for the other account, -1 = no trade today
int PairGate()
  {
   if(pairState != "ready") return pairState == "claim" ? 1 : -1;
   bool fu = false; long la = 0; string st = "";
   int got = PairRead(3 - InpPairRank, fu, la, st);
   if(got < 0) return 0;                                    // looks again next second
   if(got == 1 && InpPairBoth && InpIsFunded && fu) return 1;
   if(got == 1)
     {
      if(st == "traded" || st == "claim") { Journal("skip", "pair: the other account has today's trade"); return -1; }
      if(st != "out")
        {
         long now = (long)StringToTime(pairDay) / 86400, q = InpPairQuietDays;
         bool qm = now - pairLast >= q, qo = now - la >= q, first = InpPairRank == 1;
         if(InpIsFunded != fu) first = InpIsFunded;
         if(qm && qo && pairLast != la) first = pairLast < la;
         else if(qm != qo) first = qm;
         if(!first) return 0;
        }
     }
   if(!PairWrite("claim")) { Journal("skip", "pair: own file not writable"); return -1; }
   if(got == 0) Sleep(1000);                                // the other bot may be starting this very second
   if(PairRead(3 - InpPairRank, fu, la, st) == 1 && (st == "traded" || (st == "claim" && InpPairRank == 2)))
     { Journal("skip", "pair: the other account was quicker"); return -1; }
   return 1;
  }

//---------------------------------------------------------------- the day's decision
void TryEntry(datetime nyNow)
  {
   string today = NyDay(nyNow);
   if(GlobalVariableCheck(gvDay) && TimeToString((datetime)GlobalVariableGet(gvDay), TIME_DATE) == today) return;
   int sigMin = HhmmToMin(InpEntryHHMM);
   int m = NyMinutes(nyNow);
   if(m < sigMin + 1) return;                                 // signal (OD) or first scan (ORB) bar not closed yet
   int orbDir = 0, orbBar = 0; double rHi = 0, rLo = 0;
   if(InpMode == 1)
     {
      orbDir = OrbSignal(nyNow, orbBar, rHi, rLo);
      if(orbDir == 0) return;                                 // no breakout yet: look again next second
      GlobalVariableSet(gvDay, (double)StringToTime(today));
      if(orbDir == 9) { Journal("skip", "no breakout by " + IntegerToString(InpOrbLastHHMM)); return; }
      if(m > orbBar + 1 + InpLateMinutes) { Journal("skip", "late", IntegerToString(m), "breakout bar " + IntegerToString(orbBar)); return; }
     }
   else
     {
      GlobalVariableSet(gvDay, (double)StringToTime(today));  // one decision per day, whatever happens below
      if(m > sigMin + 1 + InpLateMinutes) { Journal("skip", "late", IntegerToString(m)); return; }
     }

   double have = AccountInfoDouble(ACCOUNT_BALANCE);          // v1.39: these settings belong to an account of another size
   if(have < 0.55 * InpAccountSize || have > 1.9 * InpAccountSize)
     { Journal("skip", "account size does not fit the settings", DoubleToString(have, 2), DoubleToString(InpAccountSize, 2)); return; }
   if(InpMode == 0 && HandTrade()) { Journal("skip", "a trade placed by hand is in this account"); return; }

   string days[]; double rng[], op[], sc[];
   int n = RthRanges(InpRangeDays * 2 + 15, days, rng, op, sc, sigMin);
   if(n < 1 || days[n - 1] != today) { Journal("skip", "no 09:30 bar today"); return; }
   if(n - 1 < InpRangeDays) { Journal("skip", "fewer than 20 previous days", IntegerToString(n - 1)); return; }
   double prev[]; ArrayResize(prev, InpRangeDays);
   for(int i = 0; i < InpRangeDays; i++) prev[i] = rng[n - 1 - InpRangeDays + i];
   double med = Median(prev);
   double o930 = op[n - 1], sClose = sc[n - 1];
   if(InpMode == 0 && sClose == 0) { Journal("skip", "no signal bar"); return; }
   int dir = (sClose > o930) ? 1 : (sClose < o930 ? -1 : 0);
   if(InpMode == 1) { dir = orbDir; o930 = rHi; sClose = rLo; }  // journal shows the range for ORB
   double S = InpF * InpM * med;                              // index points
   if(dir == 0 || S <= 0) { Journal("skip", "flat drive or zero range"); return; }

   double spreadPts = (SymbolInfoDouble(_Symbol, SYMBOL_ASK) - SymbolInfoDouble(_Symbol, SYMBOL_BID)) * InpPriceToIndex;
   if(spreadPts > InpMaxSpreadPts) { Journal("skip", "spread", DoubleToString(spreadPts, 2)); return; }
   if(NewsNear(nyNow)) { Journal("skip", "news window"); return; }

   double tickVal = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE);
   double tickSize = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
   double perPointPerLot = tickVal / tickSize / InpPriceToIndex;     // account currency per index point per 1.0 lot
   double riskPct = RiskPctNow();
   if(!InpIsFunded && InpMode == 0 && InpChalClean != "")     // v1.35
     {
      double c = OpeningClean(o930, sClose, sigMin);          // a failed look-up (-1) counts as messy
      riskPct = ChalRisk(c);
      Journal("band", DoubleToString(c, 4), DoubleToString(riskPct, 4), DoubleToString(AccountInfoDouble(ACCOUNT_BALANCE), 2));
      if(riskPct < 0) { Journal("skip", "InpChalClean / InpChalMessy need four numbers"); return; }
      if(riskPct == 0) { Journal("skip", "messy opening move (challenge)", DoubleToString(c, 4)); return; }
     }
   double wantPerPoint = riskPct / 100.0 * InpAccountSize / S;
   double step = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   double vmin = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN), vmax = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   double lots = MathFloor(wantPerPoint / perPointPerLot / step) * step;
   double price = dir > 0 ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double margin = 0;
   bool marginOk = true;
   while(lots >= vmin)                                               // leverage cap
     {
      if(!OrderCalcMargin(dir > 0 ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, _Symbol, lots, price, margin)) { marginOk = false; break; }
      if(margin <= AccountInfoDouble(ACCOUNT_MARGIN_FREE) * 0.95) break;
      lots -= step;
     }
   if(!marginOk) { Journal("skip", "margin check failed", IntegerToString(GetLastError())); return; }   // v1.26: fail closed
   if(lots > vmax && vmax > 0) Journal("info", "size above one order: split", DoubleToString(lots, 2), DoubleToString(PerOrderMax(), 2));   // v1.28 (was a silent cut)
   if(InpMaxLev > 0)                                                 // firm margin cap (e.g. 20% of balance x leverage)
     {
      double notionalPerLot = price * tickVal / tickSize;
      if(notionalPerLot > 0)
         lots = MathMin(lots, MathFloor(InpMaxLev * InpAccountSize / notionalPerLot / step) * step);
     }
   Journal("signal", today, DoubleToString(o930, _Digits), DoubleToString(sClose, _Digits), IntegerToString(dir),
           DoubleToString(med, 2), DoubleToString(S, 2), DoubleToString(lots, 2), DoubleToString(spreadPts, 2),
           DoubleToString(perPointPerLot, 4));
   if(lots < vmin) { Journal("skip", "size below minimum lot"); return; }
   if(PassNeed() == 0) { Journal("skip", "challenge target reached: wait for the funded account"); return; }   // v1.29
   if(InpIsFunded && InpPausePct > 0 && AccountInfoDouble(ACCOUNT_BALANCE) >= InpAccountSize * (1.0 + InpPausePct / 100.0) - 0.005)   // v1.30
     { Journal("skip", "payout secured: paused until it is paid", DoubleToString(AccountInfoDouble(ACCOUNT_BALANCE), 2)); return; }
   if(InpMinClean > 0 && InpIsFunded && InpMode == 0)         // v1.32
     {
      double clean = OpeningClean(o930, sClose, sigMin);
      Journal("clean", DoubleToString(clean, 4), DoubleToString(InpMinClean, 2));
      if(clean < InpMinClean)
        {
         if(InpClockLots <= 0 || clean < 0 || HasTraded()) { Journal("skip", "messy opening move", DoubleToString(clean, 4)); return; }
         lots = MathMin(lots, MathMax(vmin, MathFloor(InpClockLots / step + 1e-9) * step));      // v1.33
         Journal("info", "messy first morning: smallest trade, starts the payout clock", DoubleToString(lots, 2));
        }
     }
   if(!LinkClear(dir)) return;
   if(!InpTradeEnabled) { Journal("paper", "trading disabled"); return; }

   if(InpLinkOn)                                              // the claim wait moved the market: re-quote
     {
      price = dir > 0 ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
      double spr2 = (SymbolInfoDouble(_Symbol, SYMBOL_ASK) - SymbolInfoDouble(_Symbol, SYMBOL_BID)) * InpPriceToIndex;
      if(spr2 > InpMaxSpreadPts) { LinkPublish(0, "flat", (long)NowUtc()); Journal("skip", "spread after link wait", DoubleToString(spr2, 2)); return; }   // v1.26
     }
   double pDist = S / InpPriceToIndex;
   double anchor = price;                                     // v1.24: the quote that will trigger the exits
   if(InpAnchorTrigger) anchor = dir > 0 ? SymbolInfoDouble(_Symbol, SYMBOL_BID) : SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   double sl = NormalizeDouble(anchor - dir * pDist, _Digits);
   double tp = NormalizeDouble(anchor + dir * InpK * pDist, _Digits);
   tp = PassTp(dir, price, lots, tp);                          // v1.29
   double hard = InpSoftStopH > 0 ? NormalizeDouble(anchor - dir * InpSoftStopH * pDist, _Digits) : sl;
   trade.SetExpertMagicNumber(InpMagic);
   trade.SetDeviationInPoints(50);
   double sl0 = hard, tp0 = tp;
   pairSent = true;                                           // v1.36
   double lim = 0;
   if(InpLimitSec > 0)                                        // v1.25: limit at the signal-time quote
     {
      double a0 = SymbolInfoDouble(_Symbol, SYMBOL_ASK), b0 = SymbolInfoDouble(_Symbol, SYMBOL_BID);
      lim = NormalizeDouble(InpLimitAtMid ? 0.5 * (a0 + b0) : (dir > 0 ? b0 : a0), _Digits);
     }
   if(InpMinHoldSec > 0)                                      // hold: no target, at most the crash stop, until N s
     {
      double ref = lim > 0 ? lim : price;
      sl0 = InpCatStopMult > 0 ? NormalizeDouble(ref - dir * InpCatStopMult * pDist, _Digits) : 0;
      tp0 = 0;
      GlobalVariableSet(gvHoldSl, sl); GlobalVariableSet(gvHoldTp, tp); GlobalVariableSet(gvHoldOn, 1);
      GlobalVariableSet(gvHard, hard);
     }
   if(lim > 0 && lots > PerOrderMax() && PerOrderMax() > 0) { Journal("info", "limit too large for one order: market"); lim = 0; }   // v1.28
   if(lim > 0)
     {
      string cm = (InpMode == 1 ? "ORB L " : "OD L ") + today;
      bool lok = TradeDone(dir > 0 ? trade.BuyLimit(lots, lim, _Symbol, sl0, tp0, ORDER_TIME_GTC, 0, cm)
                                   : trade.SellLimit(lots, lim, _Symbol, sl0, tp0, ORDER_TIME_GTC, 0, cm));
      ulong otk = trade.ResultOrder();
      Journal("limit", lok ? "placed" : "FAILED", IntegerToString(trade.ResultRetcode()), DoubleToString(lim, _Digits),
              DoubleToString(sl, _Digits), DoubleToString(tp, _Digits), DoubleToString(lots, 2));
      if(lok && otk > 0)
        {
         GlobalVariableSet(gvLimT, (double)otk);
         GlobalVariableSet(gvLimUntil, (double)((long)SrvNow() + InpLimitSec));
         GlobalVariableSet(gvLimDir, dir); GlobalVariableSet(gvLimLots, lots); GlobalVariableSet(gvLimDist, pDist);
         GlobalVariableSet(gvLimSoft, sl);
         if(InpLinkOn) LinkPublish(dir, "open", (long)NowUtc());
         return;
        }
      if(InpMinHoldSec > 0) GlobalVariableSet(gvHoldOn, 0);
      bool mok = SendMarket(dir, lots, pDist, "limit refused: market");
      if(InpLinkOn) LinkPublish(dir, mok ? "open" : "flat", (long)NowUtc());
      return;
     }
   bool ok = SendSplit(dir, lots, sl0, tp0, (InpMode == 1 ? "ORB " : "OD ") + today);   // v1.28: split above the per-order cap
   if(ok && InpSoftStopH > 0) GlobalVariableSet(gvSoft, sl);
   if(ok && InpMinHoldSec > 0 && !InpAnchorTrigger)           // keep the planned distances from the actual fill
     {
      double f = trade.ResultPrice() > 0 ? trade.ResultPrice() : price;
      GlobalVariableSet(gvHoldSl, NormalizeDouble(f - dir * pDist, _Digits));
      GlobalVariableSet(gvHoldTp, NormalizeDouble(f + dir * InpK * pDist, _Digits));
     }
   if(!ok && InpMinHoldSec > 0) GlobalVariableSet(gvHoldOn, 0);
   if(InpLinkOn) LinkPublish(dir, ok ? "open" : "flat", (long)NowUtc());
   Journal("entry", ok ? "ok" : "FAILED", IntegerToString(trade.ResultRetcode()), DoubleToString(trade.ResultPrice(), _Digits),
           DoubleToString(sl, _Digits), DoubleToString(tp, _Digits), DoubleToString(lots, 2));
  }

// v1.36: TryEntry with the pair's order around it
void DayEntry(datetime nyNow)
  {
   if(!InpPairOn) { TryEntry(nyNow); return; }
   string today = NyDay(nyNow);
   if(GlobalVariableCheck(gvDay) && TimeToString((datetime)GlobalVariableGet(gvDay), TIME_DATE) == today) return;
   int sigMin = HhmmToMin(InpEntryHHMM), m = NyMinutes(nyNow);
   if(m < sigMin + 1) return;
   if(m <= sigMin + 1 + InpLateMinutes)                       // later than that TryEntry says "late" itself
     {
      int g = PairGate();
      if(g == 0) return;
      if(g < 0) { GlobalVariableSet(gvDay, (double)StringToTime(today)); if(pairState != "traded" && pairState != "out") PairWrite("out"); return; }
     }
   else if(pairState == "ready") Journal("pair", "no answer from the other account in time");
   pairSent = false;
   TryEntry(nyNow);
   PairWrite(pairSent ? "traded" : "out");
  }

//---------------------------------------------------------------- events
int OnInit()
  {
   if(InpPairOn && (InpMode != 0 || InpPairRank < 1 || InpPairRank > 2)) { Print("pair: needs InpMode 0 and InpPairRank 1 or 2"); return INIT_PARAMETERS_INCORRECT; }
   gvDay = "OD_" + IntegerToString(InpMagic) + "_" + _Symbol;
   gvHoldOn = gvDay + "_HOLD_ON"; gvHoldSl = gvDay + "_HOLD_SL"; gvHoldTp = gvDay + "_HOLD_TP";
   gvSoft = gvDay + "_SOFT"; gvHard = gvDay + "_HARD"; gvWaitTp = gvDay + "_WAIT_TP"; gvWaitHit = gvDay + "_WAIT_HIT";
   gvLimT = gvDay + "_LIM_T"; gvLimUntil = gvDay + "_LIM_UNTIL"; gvLimDir = gvDay + "_LIM_DIR";
   gvLimLots = gvDay + "_LIM_LOTS"; gvLimDist = gvDay + "_LIM_DIST"; gvLimSoft = gvDay + "_LIM_SOFT";
   trade.SetExpertMagicNumber(InpMagic);                      // v1.26: set before any order, also after a restart
   trade.SetDeviationInPoints(50);
   LoadNews();
   LoadEarly();
   if(InpLinkOn)
     {
      int pd = PositionDir();                                 // after a restart: say what this account holds
      if(pd == 0 && LimitPending()) pd = (int)GlobalVariableGet(gvLimDir);   // v1.26: a resting limit counts as open
      LinkPublish(pd, pd != 0 ? "open" : "flat", (long)NowUtc());
     }
   EventSetTimer(1);
   Journal("start", _Symbol, "server offset " + IntegerToString(ServerOffsetNow() / 60) + " min",
           "entry " + IntegerToString(InpEntryHHMM), "K " + DoubleToString(InpK, 2), "F " + DoubleToString(InpF, 3),
           "M " + DoubleToString(InpM, 2), "risk " + DoubleToString(RiskPctNow(), 2) + (InpIsFunded ? " funded" : " challenge") + (!InpIsFunded && InpPassPct > 0 ? " closes at +" + DoubleToString(InpPassPct, 2) + "%" : "") + " hold " + IntegerToString(InpMinHoldSec), "size " + DoubleToString(InpAccountSize, 0),
           "mode " + (InpMode == 1 ? "ORB" : "OD") + (InpAnchorTrigger ? " anchor trigger" : " anchor fill") + (InpSoftStopH > 0 ? " soft H " + DoubleToString(InpSoftStopH, 2) : "") + (InpLimitSec > 0 ? " limit " + IntegerToString(InpLimitSec) + " s" + (InpLimitAtMid ? " mid" : "") : ""), (InpNewsWait && InpIsFunded ? "news wait, " : "") + (InpLinkOn ? "link " + InpEngineId : "link off"));
   return INIT_SUCCEEDED;
  }

void OnDeinit(const int reason) { EventKillTimer(); }

// v1.38: what was booked on this account, for the scripts on this PC. Only a hash of the login is written. Not in the tester, never around the entry.
datetime acctNext = 0;
void AccountFile(int nyMin)
  {
   if(MQLInfoInteger(MQL_TESTER) || TimeLocal() < acctNext || (nyMin >= 574 && nyMin <= 578)) return;
   acctNext = TimeLocal() + 60;
   if(!TerminalInfoInteger(TERMINAL_CONNECTED) || AccountInfoInteger(ACCOUNT_LOGIN) <= 0 || !HistorySelect(0, TimeCurrent() + 86400)) return;
   string who = IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN)) + "@" + AccountInfoString(ACCOUNT_SERVER);
   uint hash = 2166136261;                                    // the same number as in PcProbe.mq5
   for(int i = 0; i < StringLen(who); i++) { hash ^= (uint)StringGetCharacter(who, i); hash *= 16777619; }
   double bal = AccountInfoDouble(ACCOUNT_BALANCE), sum = 0;
   string ops = "";
   for(int i = 0; i < HistoryDealsTotal(); i++)
     {
      ulong tk = HistoryDealGetTicket(i);
      if(tk == 0) continue;
      double x = HistoryDealGetDouble(tk, DEAL_PROFIT) + HistoryDealGetDouble(tk, DEAL_COMMISSION) + HistoryDealGetDouble(tk, DEAL_SWAP) + HistoryDealGetDouble(tk, DEAL_FEE);
      long ty = HistoryDealGetInteger(tk, DEAL_TYPE);
      if(ty == DEAL_TYPE_CREDIT) continue;                    // credit is not part of the balance
      sum += x;
      if(ty != DEAL_TYPE_BUY && ty != DEAL_TYPE_SELL)
         ops += "op=" + TimeToString((datetime)HistoryDealGetInteger(tk, DEAL_TIME), TIME_DATE | TIME_SECONDS) + "," + DoubleToString(x, 2) + "," + DoubleToString(sum, 2) + "\r\n";
     }
   int fh = FileOpen("opening_drive_account.tmp", FILE_WRITE | FILE_TXT | FILE_ANSI);
   if(fh == INVALID_HANDLE) return;
   FileWriteString(fh, "written=" + TimeToString(TimeGMT(), TIME_DATE | TIME_SECONDS) + "\r\naccount=" + IntegerToString(hash) + "\r\nbalance=" + DoubleToString(bal, 2)
                   + "\r\nopen_positions=" + IntegerToString(PositionsTotal()) + "\r\nphone=" + (TerminalInfoInteger(TERMINAL_NOTIFICATIONS_ENABLED) ? "1" : "0")
                   + "\r\ncomplete=" + (MathAbs(sum - bal) < 0.05 ? "1" : "0") + "\r\n" + ops + "end=1\r\n");
   FileClose(fh);
   FileMove("opening_drive_account.tmp", 0, "opening_drive_account.txt", FILE_REWRITE);
   if(!FileIsExist("opening_drive_say.txt")) return;          // a message for the owner's phone
   fh = FileOpen("opening_drive_say.txt", FILE_READ | FILE_TXT | FILE_ANSI);
   if(fh == INVALID_HANDLE) return;
   string say = FileReadString(fh);
   FileClose(fh); FileDelete("opening_drive_say.txt");
   if(say != "" && TerminalInfoInteger(TERMINAL_NOTIFICATIONS_ENABLED) && !SendNotification(StringSubstr("Bot: " + say, 0, 250))) Print("phone message not sent: ", GetLastError());
  }

void OnTimer()
  {
   datetime ny = UtcToNy(NowUtc());
   MqlDateTime t; TimeToStruct(ny, t);
   int m = NyMinutes(ny);
   AccountFile(m);
   if(t.day_of_week == 0 || t.day_of_week == 6) return;
   PairDaily(ny);
   LimitCheck();
   HoldCheck();
   NewsWaitCheck(m);
   SoftCheck();
   if(InpLinkOn && linkState == "open" && !HavePosition() && !LimitPending()) LinkPublish(0, "flat", (long)NowUtc());
   int flatAt = FlatAtMin(ny);
   if(HavePosition() && m >= flatAt) { CloseAll(flatAt <= HhmmToMin(InpFlatHHMM) ? "early-close flat" : "15:55 flat"); return; }
   if(m >= 570 && m < MathMin(HhmmToMin(InpFlatHHMM), flatAt)) DayEntry(ny);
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
