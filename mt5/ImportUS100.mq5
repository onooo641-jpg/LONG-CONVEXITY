//+------------------------------------------------------------------+
//| ImportUS100.mq5 - CFDFILLS Part 2: build a custom symbol from a  |
//| CSV of 1-minute bars in server time (Common\Files) so the EA can |
//| run in the Strategy Tester without a broker login.               |
//| CSV lines: "YYYY.MM.DD HH:MM,open,high,low,close,spread_points"   |
//| Writes Common\Files\<symbol>_import.txt with the result.          |
//+------------------------------------------------------------------+
#property script_show_inputs
#property version "1.00"

// imports both server-clock versions: US-DST clock -> US100DK, EU-DST clock -> US100EU

void Log(int fh, string s) { Print(s); if(fh != INVALID_HANDLE) { FileWriteString(fh, s + "\r\n"); FileFlush(fh); } }

void OnStart()
  {
   ImportOne("us100dk_us_m1.csv", "US100DK");
   ImportOne("us100dk_eu_m1.csv", "US100EU");
  }

void ImportOne(string InpCsv, string InpSymbol)
  {
   int lg = FileOpen(InpSymbol + "_import.txt", FILE_WRITE | FILE_TXT | FILE_ANSI | FILE_COMMON);
   bool exists = false;
   if(SymbolExist(InpSymbol, exists) && exists)
     {
      SymbolSelect(InpSymbol, false);
      CustomRatesDelete(InpSymbol, 0, LONG_MAX);
      CustomSymbolDelete(InpSymbol);
     }
   if(!CustomSymbolCreate(InpSymbol, "Custom\\CFDFILLS"))
      Log(lg, "CustomSymbolCreate failed " + IntegerToString(GetLastError()));
   CustomSymbolSetInteger(InpSymbol, SYMBOL_DIGITS, 2);
   CustomSymbolSetDouble(InpSymbol, SYMBOL_POINT, 0.01);
   CustomSymbolSetDouble(InpSymbol, SYMBOL_TRADE_TICK_SIZE, 0.01);
   CustomSymbolSetDouble(InpSymbol, SYMBOL_TRADE_TICK_VALUE, 0.01);
   CustomSymbolSetDouble(InpSymbol, SYMBOL_TRADE_CONTRACT_SIZE, 1.0);
   CustomSymbolSetDouble(InpSymbol, SYMBOL_VOLUME_MIN, 0.01);
   CustomSymbolSetDouble(InpSymbol, SYMBOL_VOLUME_STEP, 0.01);
   CustomSymbolSetDouble(InpSymbol, SYMBOL_VOLUME_MAX, 10000.0);
   CustomSymbolSetInteger(InpSymbol, SYMBOL_TRADE_CALC_MODE, SYMBOL_CALC_MODE_CFD);
   CustomSymbolSetInteger(InpSymbol, SYMBOL_TRADE_MODE, SYMBOL_TRADE_MODE_FULL);
   CustomSymbolSetInteger(InpSymbol, SYMBOL_TRADE_EXEMODE, SYMBOL_TRADE_EXECUTION_MARKET);
   CustomSymbolSetInteger(InpSymbol, SYMBOL_FILLING_MODE, SYMBOL_FILLING_IOC);
   CustomSymbolSetInteger(InpSymbol, SYMBOL_SPREAD_FLOAT, 1);
   CustomSymbolSetInteger(InpSymbol, SYMBOL_TRADE_STOPS_LEVEL, 0);
   CustomSymbolSetString(InpSymbol, SYMBOL_CURRENCY_BASE, "USD");
   CustomSymbolSetString(InpSymbol, SYMBOL_CURRENCY_PROFIT, "USD");
   CustomSymbolSetString(InpSymbol, SYMBOL_CURRENCY_MARGIN, "USD");
   CustomSymbolSetDouble(InpSymbol, SYMBOL_MARGIN_INITIAL, 0.0);
   for(int d = 0; d < 7; d++)
     {
      CustomSymbolSetSessionQuote(InpSymbol, (ENUM_DAY_OF_WEEK)d, 0, 0, 86400);
      CustomSymbolSetSessionTrade(InpSymbol, (ENUM_DAY_OF_WEEK)d, 0, 0, 86400);
     }

   int fh = FileOpen(InpCsv, FILE_READ | FILE_TXT | FILE_ANSI | FILE_COMMON);
   if(fh == INVALID_HANDLE) { Log(lg, "csv not found " + InpCsv); FileClose(lg); return; }
   MqlRates buf[];
   ArrayResize(buf, 50000);
   int k = 0; long total = 0; datetime first = 0, last = 0;
   while(!FileIsEnding(fh))
     {
      string s = FileReadString(fh);
      string f[];
      if(StringSplit(s, ',', f) < 6) continue;
      MqlRates r; ZeroMemory(r);
      r.time = StringToTime(f[0]);
      r.open = StringToDouble(f[1]); r.high = StringToDouble(f[2]); r.low = StringToDouble(f[3]); r.close = StringToDouble(f[4]);
      r.spread = (int)StringToInteger(f[5]);
      r.tick_volume = 4;
      if(first == 0) first = r.time;
      last = r.time;
      buf[k++] = r;
      if(k == 50000)
        {
         int w = CustomRatesUpdate(InpSymbol, buf);
         if(w < 0) Log(lg, "CustomRatesUpdate failed " + IntegerToString(GetLastError()));
         total += k; k = 0;
        }
     }
   FileClose(fh);
   if(k > 0)
     {
      ArrayResize(buf, k);
      int w = CustomRatesUpdate(InpSymbol, buf);
      if(w < 0) Log(lg, "CustomRatesUpdate failed " + IntegerToString(GetLastError()));
      total += k;
     }
   SymbolSelect(InpSymbol, true);
   MqlRates chk[];
   int n = CopyRates(InpSymbol, PERIOD_M1, first, last, chk);
   Log(lg, StringFormat("imported %s: %I64d bars %s .. %s; CopyRates back %d", InpSymbol, total,
                        TimeToString(first), TimeToString(last), n));
   FileClose(lg);
  }
