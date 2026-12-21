//+------------------------------------------------------------------+
//| HarnessTickMain.mqh: replays real US100 ticks through the EA     |
//| (TICKHARNESS). Needs BARS_FILE and TICKS_FILE (Common\Files).    |
//| TICKS_FILE: int32 stream; per day -1, start, end (server sec), n,|
//| then n x (ms after start, ask x 1000, bid x 1000).               |
//| #define RESTART_SEC n: n s after the day's entry order, the EA   |
//| is restarted (OnDeinit, a fresh trade object, OnInit), as when  |
//| the terminal or PC restarts; global variables survive.          |
//| #define PHASE_MS n: the EA's 1-second timer fires n ms after the |
//| second starts (ticks up to s+n applied first; TimeCurrent = s). |
//+------------------------------------------------------------------+
#ifndef PHASE_MS
#define PHASE_MS 0
#endif
void H_Flush()
  {
   if(!H_dealPending) return;
   H_dealPending = false;
   MqlTradeTransaction tx; ZeroMemory(tx);
   tx.type = TRADE_TRANSACTION_DEAL_ADD; tx.deal = H_ticket;
   MqlTradeRequest rq; ZeroMemory(rq);
   MqlTradeResult rs; ZeroMemory(rs);
   EA_OnTradeTransaction(tx, rq, rs);
  }

void H_Log(string s)
  {
   int fh = FileOpen(InpJournal + ".harness.txt", FILE_READ | FILE_WRITE | FILE_TXT | FILE_ANSI | FILE_COMMON);
   if(fh == INVALID_HANDLE) return;
   FileSeek(fh, 0, SEEK_END); FileWriteString(fh, s + "\r\n"); FileClose(fh);
   Print(s);
  }

void OnStart()
  {
   H_ledger = InpJournal + ".trades.csv";
   FileDelete(InpJournal + ".harness.txt", FILE_COMMON);
   FileDelete(H_ledger, FILE_COMMON);
   FileDelete(InpJournal);
   GlobalVariablesDeleteAll("OD_");
   int fh = FileOpen(BARS_FILE, FILE_READ | FILE_TXT | FILE_ANSI | FILE_COMMON);
   if(fh == INVALID_HANDLE) { H_Log("bars file not found " + BARS_FILE); return; }
   ArrayResize(H_bars, 0, 1200000);
   while(!FileIsEnding(fh))
     {
      string s = FileReadString(fh);
      string f[];
      if(StringSplit(s, ',', f) < 5) continue;
      MqlRates r; ZeroMemory(r);
      r.time = StringToTime(f[0]); r.open = StringToDouble(f[1]); r.high = StringToDouble(f[2]);
      r.low = StringToDouble(f[3]); r.close = StringToDouble(f[4]);
      ArrayResize(H_bars, H_n + 1, 1200000); H_bars[H_n] = r; H_n++;
     }
   FileClose(fh);
   H_Log("bars " + IntegerToString(H_n) + " " + TimeToString(H_bars[0].time) + " .. " + TimeToString(H_bars[H_n - 1].time));
   int th = FileOpen(TICKS_FILE, FILE_READ | FILE_BIN | FILE_COMMON);
   if(th == INVALID_HANDLE) { H_Log("ticks file not found " + TICKS_FILE); return; }
   int hd[4], tk[];
   bool started = false;
   int days = 0, restarts = 0, leftOpen = 0; long nt = 0;
   uint t0 = GetTickCount();
   while(!FileIsEnding(th))
     {
      if(FileReadArray(th, hd, 0, 4) != 4 || hd[0] != -1) { H_Log("bad day header"); break; }
      int start = hd[1], end = hd[2], n = hd[3];
      ArrayResize(tk, 3 * n);
      if(FileReadArray(th, tk, 0, 3 * n) != 3 * n) { H_Log("short tick block"); break; }
      if(!started) { H_now = (datetime)start; H_bid = tk[2] / 1000.0; H_ask = tk[1] / 1000.0; EA_OnInit(); started = true; }
      H_NewDay();
      int ti = 0;
      long base = (long)start * 1000;
      long entryAt = 0; bool restarted = false;
      ulong tkBefore = H_nextTk;
      for(long s = start; s <= end; s++)
        {
         while(ti < n && base + tk[3 * ti] <= s * 1000 + PHASE_MS)
           {
            H_ApplyTick(base + tk[3 * ti], tk[3 * ti + 1] / 1000.0, tk[3 * ti + 2] / 1000.0);
            ti++;
            H_Flush();
           }
         H_now = (datetime)s;
         EA_OnTimer();
         H_Flush();
         if(entryAt == 0 && H_nextTk != tkBefore) entryAt = s;          // the day's first order went in
#ifdef RESTART_SEC
         if(!restarted && entryAt > 0 && s == entryAt + RESTART_SEC)
           {
            EA_OnDeinit(0);
            H_magic = 0;                                               // a restarted EA gets a fresh CTrade object
            EA_OnInit();
            restarted = true; restarts++;
           }
#endif
        }
      if(H_pos) { leftOpen++; H_Log("position still open at window end " + TimeToString((datetime)end)); }
      if(H_ord) H_Log("limit still resting at window end " + TimeToString((datetime)end));
      days++; nt += n;
     }
   FileClose(th);
   if(started) EA_OnDeinit(0);
   H_Log("done: days " + IntegerToString(days) + ", ticks " + IntegerToString(nt) + ", opens " + IntegerToString(H_opens)
         + " (limit fills " + IntegerToString(H_limFills) + "), closes " + IntegerToString(H_closes) + ", left open "
         + IntegerToString(leftOpen) + ", faults " + IntegerToString(H_faults) + ", restarts " + IntegerToString(restarts)
         + ", balance " + DoubleToString(H_balance, 2) + ", " + IntegerToString((GetTickCount() - t0) / 1000) + " s");
  }
