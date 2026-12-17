//+------------------------------------------------------------------+
//| ProbeExport.mq5 (script) - run headless by .github/workflows/    |
//| mt5_export.yml. Reports the account/server the terminal is on,   |
//| lists index symbols, and exports 1-minute bars (with the broker's|
//| spread) of every Nasdaq-100 CFD it finds to the common Files     |
//| folder as <SYMBOL>_m1.csv (same format as ExportM1.mq5).         |
//+------------------------------------------------------------------+
#property copyright "LONG-CONVEXITY"
#property version   "1.10"

input datetime InpFrom = D'2012.01.01';
input int      InpMaxSymbols = 2;
input int      InpMaxMinutes = 45;   // stop cleanly before the workflow limit

uint t0 = 0;

int probe = INVALID_HANDLE;

void P(string s) { Print(s); if(probe != INVALID_HANDLE) { FileWriteString(probe, s + "\r\n"); FileFlush(probe); } }
bool TimeUp() { return GetTickCount() - t0 > (uint)InpMaxMinutes * 60000; }

int Rank(string name, string path)
  {
   string n = name, p = path;
   StringToUpper(n); StringToUpper(p);
   if(StringFind(p, "STOCK") >= 0 || StringFind(p, "ETF") >= 0 || StringFind(p, "SHARE") >= 0) return 0;
   string heads[] = {"ND100", "NAS100", "USTEC", "US100", "NDX100", "NDX", "USTECH", "NQ100", "NAS"};
   for(int i = 0; i < ArraySize(heads); i++)
      if(StringFind(n, heads[i]) == 0) return 100 - i;
   return 1;
  }

bool IsNasdaq(string name, string desc)
  {
   string u = name + " | " + desc;
   StringToUpper(u);
   string keys[] = {"NAS", "NDX", "USTEC", "US100", "US TECH", "NQ100", "TECH 100", "TECH100", "USATECH"};
   for(int i = 0; i < ArraySize(keys); i++)
      if(StringFind(u, keys[i]) >= 0) return true;
   return false;
  }

long Export(string sym)
  {
   SymbolSelect(sym, true);
   string name = sym + "_m1.csv";
   StringReplace(name, "/", "_"); StringReplace(name, "\\", "_"); StringReplace(name, ":", "_");
   int fh = FileOpen(name, FILE_WRITE | FILE_CSV | FILE_ANSI | FILE_COMMON, ',');
   if(fh == INVALID_HANDLE) { P("cannot open " + name); return 0; }
   int off = (int)(MathRound((double)(TimeTradeServer() - TimeGMT()) / 1800.0) * 1800) / 60;
   FileWrite(fh, "server_time", "open", "high", "low", "close", "tick_volume", "spread_pts", "point", "server_gmt_offset_min_now");
   double pt = SymbolInfoDouble(sym, SYMBOL_POINT);
   int dg = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   datetime to = TimeTradeServer();
   long total = 0;
   int empty = 0;
   for(datetime b = to; b > InpFrom && empty < 4 && !TimeUp(); b -= 91 * 86400)
     {
      datetime a = MathMax(b - 91 * 86400 + 60, InpFrom);
      MqlRates r[];
      int n = -1;
      int waits = total == 0 ? 120 : 20;
      for(int tries = 0; tries < waits && n <= 0 && !TimeUp(); tries++)
        {
         n = CopyRates(sym, PERIOD_M1, a, b, r);
         if(n <= 0) Sleep(1000);
        }
      if(n <= 0) { empty++; P(StringFormat("  %s: no M1 bars %s .. %s (error %d)", sym, TimeToString(a, TIME_DATE), TimeToString(b, TIME_DATE), GetLastError())); continue; }
      empty = 0;
      for(int i = 0; i < n; i++)
         FileWrite(fh, TimeToString(r[i].time, TIME_DATE | TIME_MINUTES), DoubleToString(r[i].open, dg),
                   DoubleToString(r[i].high, dg), DoubleToString(r[i].low, dg), DoubleToString(r[i].close, dg),
                   IntegerToString(r[i].tick_volume), IntegerToString(r[i].spread), DoubleToString(pt, 8), IntegerToString(off));
      FileFlush(fh);
      total += n;
      P(StringFormat("  %s: %d bars %s .. %s", sym, n, TimeToString(r[0].time), TimeToString(r[n - 1].time)));
     }
   if(TimeUp()) P("time limit reached");
   FileClose(fh);
   P(StringFormat("EXPORTED %s -> %s: %I64d bars, server offset now %d min", sym, name, total, off));
   return total;
  }

void OnStart()
  {
   t0 = GetTickCount();
   probe = FileOpen("mt5_probe.txt", FILE_WRITE | FILE_TXT | FILE_ANSI | FILE_COMMON);
   for(int i = 0; i < 120 && !TerminalInfoInteger(TERMINAL_CONNECTED); i++) Sleep(1000);
   P(StringFormat("connected %d, login %I64d, server %s, company %s, trade mode %d, build %d",
                  (int)TerminalInfoInteger(TERMINAL_CONNECTED), AccountInfoInteger(ACCOUNT_LOGIN),
                  AccountInfoString(ACCOUNT_SERVER), AccountInfoString(ACCOUNT_COMPANY),
                  (int)AccountInfoInteger(ACCOUNT_TRADE_MODE), (int)TerminalInfoInteger(TERMINAL_BUILD)));
   int n = SymbolsTotal(false);
   P(StringFormat("symbols on server: %d", n));
   string found[];
   int ranks[];
   for(int i = 0; i < n; i++)
     {
      string s = SymbolName(i, false);
      string d = SymbolInfoString(s, SYMBOL_DESCRIPTION), path = SymbolInfoString(s, SYMBOL_PATH);
      int rk = Rank(s, path);
      if(rk >= 50 || (rk > 0 && IsNasdaq(s, d)))
        {
         P(StringFormat("  candidate %s | %s | %s | rank %d", s, d, path, rk));
         int k = ArraySize(found); ArrayResize(found, k + 1); ArrayResize(ranks, k + 1); found[k] = s; ranks[k] = rk;
        }
     }
   for(int i = 0; i < ArraySize(found); i++)           // sort by rank, best first
      for(int j = i + 1; j < ArraySize(found); j++)
         if(ranks[j] > ranks[i]) { int tr = ranks[i]; ranks[i] = ranks[j]; ranks[j] = tr; string ts = found[i]; found[i] = found[j]; found[j] = ts; }
   if(ArraySize(found) > InpMaxSymbols) { ArrayResize(found, InpMaxSymbols); ArrayResize(ranks, InpMaxSymbols); }
   if(ArraySize(found) == 0) P("NO Nasdaq-100 symbol on this server");
   for(int i = 0; i < ArraySize(found) && !TimeUp(); i++) Export(found[i]);
   P("done");
   FileClose(probe);
  }
//+------------------------------------------------------------------+
