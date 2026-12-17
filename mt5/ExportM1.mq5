//+------------------------------------------------------------------+
//| ExportM1.mq5 (script)                                            |
//| Writes the chart symbol's one-minute bars, with the broker's own |
//| spread, to the terminals' common Files folder:                   |
//|   %APPDATA%\MetaQuotes\Terminal\Common\Files\<SYMBOL>_m1.csv      |
//| Columns: server_time,open,high,low,close,tick_volume,spread_pts, |
//|          point,server_gmt_offset_min_now                         |
//| Used by the CFDVERIFY US100 check: the CFD book re-run on the    |
//| firm's (or its broker's) own US100 prices instead of NQ futures. |
//| Run: drag onto a US100 chart (M1 not required). Reads in yearly  |
//| pieces so the terminal downloads history as it goes.             |
//+------------------------------------------------------------------+
#property script_show_inputs
#property copyright "LONG-CONVEXITY"
#property version   "1.00"

input datetime InpFrom = D'2012.01.01';   // earliest bar wanted (the broker may have less)
input datetime InpTo   = D'2030.01.01';   // latest (now if in the future)

void OnStart()
  {
   string name = _Symbol + "_m1.csv";
   int fh = FileOpen(name, FILE_WRITE | FILE_CSV | FILE_ANSI | FILE_COMMON, ',');
   if(fh == INVALID_HANDLE) { Print("cannot open ", name, " error ", GetLastError()); return; }
   int off = (int)(MathRound((double)(TimeTradeServer() - TimeGMT()) / 1800.0) * 1800) / 60;
   FileWrite(fh, "server_time", "open", "high", "low", "close", "tick_volume", "spread_pts", "point", "server_gmt_offset_min_now");
   double pt = SymbolInfoDouble(_Symbol, SYMBOL_POINT);
   datetime to = MathMin(InpTo, TimeTradeServer());
   long total = 0;
   datetime first = 0;
   for(datetime a = InpFrom; a < to; a += 365 * 86400)
     {
      datetime b = MathMin(a + 365 * 86400 - 60, to);
      MqlRates r[];
      int n = -1;
      for(int tries = 0; tries < 20 && n <= 0; tries++)   // history may still be downloading
        {
         n = CopyRates(_Symbol, PERIOD_M1, a, b, r);
         if(n <= 0) Sleep(500);
        }
      if(n <= 0) { PrintFormat("%s: no M1 bars %s .. %s", _Symbol, TimeToString(a), TimeToString(b)); continue; }
      for(int i = 0; i < n; i++)
         FileWrite(fh, TimeToString(r[i].time, TIME_DATE | TIME_MINUTES), DoubleToString(r[i].open, _Digits),
                   DoubleToString(r[i].high, _Digits), DoubleToString(r[i].low, _Digits), DoubleToString(r[i].close, _Digits),
                   IntegerToString(r[i].tick_volume), IntegerToString(r[i].spread), DoubleToString(pt, 8), IntegerToString(off));
      if(first == 0) first = r[0].time;
      total += n;
      PrintFormat("%s: %d bars %s .. %s", _Symbol, n, TimeToString(r[0].time), TimeToString(r[n - 1].time));
     }
   FileClose(fh);
   PrintFormat("wrote %s: %I64d bars from %s. File: Terminal\\Common\\Files\\%s", name, total, TimeToString(first), name);
   Alert("ExportM1 done: ", total, " bars. File: %APPDATA%\\MetaQuotes\\Terminal\\Common\\Files\\", name);
  }
//+------------------------------------------------------------------+
