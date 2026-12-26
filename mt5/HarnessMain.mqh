//+------------------------------------------------------------------+
//| HarnessMain.mqh: replays server-time M1 bars through the EA      |
//| (CFDFILLS Addendum D). Needs BARS_FILE defined (Common\Files).   |
//+------------------------------------------------------------------+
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

#ifdef H_PAUSE
int      H_wait = 0;
#endif
#ifdef H_CLOCK
long     H_next = 0;
#endif
#ifdef H_PASS
bool     H_sat = false;
datetime H_passT = 0;
#endif

#ifdef H_PAIR                                             // v1.36 test: the harness plays the other account (rank 1); the bot under test is rank 2, funded
string H_pday = "";
int    H_k = -1, H_sc = 0;
void H_Row(string state, bool funded, int quiet)
  {
   int fh = FileOpen(InpPairFolder + "\\rank1.csv", FILE_WRITE | FILE_TXT | FILE_ANSI | FILE_COMMON);
   if(fh == INVALID_HANDLE) { H_Log("partner file failed"); return; }
   FileWriteString(fh, H_pday + ",1," + (funded ? "1" : "0") + "," + IntegerToString((long)StringToTime(H_pday) / 86400 - quiet) + "," + state);
   FileClose(fh);
  }
// 0 not running today, 1 first / "out", 2 first / "traded", 3 first / never answers, 4 only a challenge, 5 quiet challenge / "traded",
// 6 quiet challenge / "out", 7 has claimed the day, 8 (16 days in a row) first / "traded"
void H_Partner()
  {
   datetime ny = UtcToNy(NowUtc());
   int m = NyMinutes(ny);
   MqlDateTime t; TimeToStruct(ny, t);
   if(t.day_of_week == 0 || t.day_of_week == 6) return;
   bool chal = H_sc == 4 || H_sc == 5 || H_sc == 6;
   int quiet = H_sc == 5 || H_sc == 6 ? 25 : 1;
   if(NyDay(ny) != H_pday && m >= 540 && m < 575)
     {
      H_pday = NyDay(ny); H_k++;
      int c = H_k % 40;
      H_sc = c < 24 ? c % 8 : 8;
      chal = H_sc == 4 || H_sc == 5 || H_sc == 6; quiet = H_sc == 5 || H_sc == 6 ? 25 : 1;
      Journal("scenario", IntegerToString(H_sc));
      if(H_sc != 0) H_Row(H_sc == 7 ? "claim" : "ready", !chal, quiet);      // 0: yesterday's file (or none) stays
     }
   if(m == 577 && NyDay(ny) == H_pday)
     {
      if(H_sc == 1 || H_sc == 6) H_Row("out", !chal, quiet);
      if(H_sc == 2 || H_sc == 5 || H_sc == 8) H_Row("traded", !chal, quiet);
     }
   if(m == 600) { pairDay = ""; pairState = ""; }          // as after a restart of the bot at 10:00
  }
#endif

void OnStart()
  {
#ifdef H_PAIR
   FileDelete(InpPairFolder + "\\rank1.csv", FILE_COMMON); FileDelete(InpPairFolder + "\\rank2.csv", FILE_COMMON);
#endif
   FileDelete(InpJournal + ".harness.txt", FILE_COMMON);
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
   if(H_n < 2) return;
   H_i = 0; H_now = H_bars[0].time; H_px = H_bars[0].open;
   EA_OnInit();
   for(int i = 1; i < H_n; i++)
     {
      if(H_bars[i].time - H_bars[i - 1].time > 60)          // gap: the live timer still fires once the last bar closed
        {
         H_i = i - 1; H_now = H_bars[i - 1].time + 60; H_px = H_bars[i - 1].close;
         EA_OnTimer();
         H_Flush();
#ifdef H_PAUSE                                            // v1.30 test: the payout comes 4 bar days after the profit is there; new account at -12%
         if(H_bars[i].time / 86400 != H_bars[i - 1].time / 86400)
           {
            if(H_balance <= InpAccountSize * 0.88) { H_balance = InpAccountSize; H_Log("lost " + TimeToString(H_bars[i - 1].time)); }
            else if(H_balance >= InpAccountSize * (1 + InpPausePct / 100.0) && ++H_wait >= 4) { H_balance = InpAccountSize; H_wait = 0; H_Log("paid " + TimeToString(H_bars[i - 1].time)); }
           }
#endif
#ifdef H_CLOCK                                            // v1.34 test: a payout is booked every 21 calendar days
         if(H_bars[i].time / 86400 != H_bars[i - 1].time / 86400 && H_bars[i].time / 86400 >= H_next)
           {
            if(H_next > 0) { int n = ArraySize(H_dT); ArrayResize(H_dT, n + 1, 4096); ArrayResize(H_dP, n + 1, 4096); H_dT[n] = -(long)H_bars[i - 1].time; H_dP[n] = 0; H_Log("booked " + TimeToString(H_bars[i].time)); }
            H_next = H_bars[i].time / 86400 + 21;
           }
#endif
#ifdef H_PASS                                             // v1.29 test: new account at a loss, or one day after the pass (the EA must sit that day out)
         if(H_bars[i].time / 86400 != H_bars[i - 1].time / 86400)
           {
            if(H_balance <= InpAccountSize * (1 - H_PASS)) { H_balance = InpAccountSize; ArrayResize(H_dT, 0); ArrayResize(H_dP, 0); H_Log("lost " + TimeToString(H_bars[i - 1].time)); }
            else if(PassNeed() == 0)
              {
               if(H_sat && H_bars[i - 1].time - H_passT > 43200) { H_balance = InpAccountSize; ArrayResize(H_dT, 0); ArrayResize(H_dP, 0); H_sat = false; }
               else if(!H_sat) { H_sat = true; H_passT = H_bars[i - 1].time; H_Log("passed " + TimeToString(H_bars[i - 1].time)); }
              }
           }
#endif
        }
      H_i = i; H_now = H_bars[i].time; H_px = H_bars[i - 1].close;
#ifdef H_PAIR
      H_Partner();
#endif
      EA_OnTimer();
      H_Flush();
      if(H_pos)
        {
         bool stopHit = H_sl > 0 && (H_dir > 0 ? H_bars[i].low <= H_sl : H_bars[i].high >= H_sl);
         bool tgtHit = H_tp > 0 && (H_dir > 0 ? H_bars[i].high >= H_tp : H_bars[i].low <= H_tp);
         if(stopHit) H_Close(DEAL_REASON_SL, H_sl);
         else if(tgtHit) H_Close(DEAL_REASON_TP, H_tp);
         H_Flush();
         if(H_pos && InpNewsWait && GlobalVariableCheck(gvWaitTp) && GlobalVariableGet(gvWaitTp) > 0)   // v1.31 test: the live bot also sees the prices inside the minute
           {
            H_px = H_dir > 0 ? H_bars[i].high : H_bars[i].low;
            EA_OnTimer();
            H_Flush();
           }
        }
     }
   EA_OnDeinit(0);
   H_Log("done: opens " + IntegerToString(H_opens) + ", closes " + IntegerToString(H_closes) + ", balance "
         + DoubleToString(H_balance, 2) + (H_pos ? ", still open" : ""));
  }
