//+------------------------------------------------------------------+
//| PastCheck.mq5 - reads this broker's past prices and replays the  |
//| opening-drive rule on them (docs/PREREG_PASTPRICES_20261227.md). |
//| Started once by CHECK.bat, writes past_prices.txt, closes MT5.   |
//| It never trades. No account number is written.                   |
//+------------------------------------------------------------------+
#property copyright "LONG-CONVEXITY"
#property version   "1.00"
input int    InpDays = 95;          // calendar days of 1-minute bars
input int    InpRangeDays = 20;
input double InpF = 0.125;
input double InpK = 8.0;

int waited = 0, shiftH = 7;
string dayName[]; double dOpen[], dSig[], dHi[], dLo[]; int dBars[];

int OnInit() { EventSetTimer(1); return INIT_SUCCEEDED; }
void OnDeinit(const int reason) { EventKillTimer(); }
int Mins(datetime t) { MqlDateTime x; TimeToStruct(t, x); return x.hour * 60 + x.min; }

int Bars1(MqlRates &all[])                                     // week by week: one big request is refused by some servers
  {
   ArrayResize(all, 0, 100000);
   datetime end = TimeCurrent() + 86400;
   if(end < D'2026.01.01') end = TimeLocal() + 86400;
   for(datetime a = end - InpDays * 86400; a < end; a += 7 * 86400)
     {
      MqlRates r[]; int n = 0, last = -1;
      for(int k = 0; k < 30; k++)
        {
         n = CopyRates(_Symbol, PERIOD_M1, a, a + 7 * 86400 - 1, r);
         if(n > 0 && n == last) break;
         last = n; Sleep(500);
        }
      if(n > 0) { int z = ArraySize(all); ArrayResize(all, z + n, 100000); for(int i = 0; i < n; i++) all[z + i] = r[i]; }
     }
   return ArraySize(all);
  }

int FindShift(const MqlRates &b[])
  {
   int best = 7; double top = -1;
   for(int h = 0; h < 24; h++)
     {
      double in = 0, before = 0; int ni = 0, nb = 0;
      for(int i = 0; i < ArraySize(b); i++)
        {
         int m = Mins(b[i].time - h * 3600);
         if(m >= 570 && m < 575) { in += b[i].high - b[i].low; ni++; }
         if(m >= 560 && m < 570) { before += b[i].high - b[i].low; nb++; }
        }
      if(ni < 20 || nb < 20 || before <= 0) continue;
      double x = (in / ni) / (before / nb);
      if(x > top) { top = x; best = h; }
     }
   return best;
  }

int Ticks(MqlTick &t[], datetime a, datetime b, int tries)
  {
   int n = 0;
   for(int k = 0; k < tries; k++)
     {
      ResetLastError();
      n = CopyTicksRange(_Symbol, t, COPY_TICKS_ALL, (ulong)a * 1000, (ulong)b * 1000 - 1);
      if(n > 0 && GetLastError() == 0) return n;
      Sleep(k == 0 ? 200 : 1000);
     }
   return MathMax(n, 0);
  }

string One(int d, double med)                                  // the replay of one morning
  {
   datetime day = StringToTime(dayName[d]) + shiftH * 3600;
   int dir = dSig[d] > dOpen[d] ? 1 : (dSig[d] < dOpen[d] ? -1 : 0);
   double S = InpF * med, px = 0, sl = 0, tp = 0, spr = 0, out = 0, lastB = 0, lastA = 0; string kind = "none";
   datetime tIn = 0, tOut = 0;
   int flat = (dayName[d] == "2026.11.27" || dayName[d] == "2026.12.24") ? 775 : 955;
   double sprMax = 0; int empty = 0;
   for(int m = 576; m < flat && kind == "none"; m += 20)
     {
      MqlTick t[];
      int n = Ticks(t, day + m * 60, day + MathMin(m + 20, flat) * 60, m == 576 ? 6 : 2);   // the first piece makes MT5 download the day
      if(n == 0) empty++;
      for(int i = 0; i < n; i++)
        {
         if(t[i].bid <= 0 || t[i].ask <= 0) continue;
         lastB = t[i].bid; lastA = t[i].ask;
         if(px == 0)
           {
            if(t[i].time < day + 576 * 60 + 1) continue;
            if(t[i].time > day + 579 * 60) return ",no ticks at 09:36";
            spr = lastA - lastB; tIn = t[i].time;
            if(dir == 0) return "," + DoubleToString(spr, 2) + ",flat";
            px = dir > 0 ? lastA : lastB;
            double anchor = dir > 0 ? lastB : lastA;
            sl = anchor - dir * S; tp = anchor + dir * InpK * S;
            continue;
           }
         if(t[i].time <= tIn + 60) sprMax = MathMax(sprMax, lastA - lastB);
         double q = dir > 0 ? lastB : lastA;
         if((q - sl) * dir <= 0) { kind = "stop"; out = q; tOut = t[i].time; break; }
         if((q - tp) * dir >= 0) { kind = "target"; out = tp; tOut = t[i].time; break; }
        }
      if(m == 576 && px == 0) return ",no ticks at 09:36";
     }
   if(kind == "none") { kind = "close"; out = dir > 0 ? lastB : lastA; }
   double jump = kind == "stop" ? (sl - out) * dir : 0;
   return "," + DoubleToString(spr, 2) + "," + DoubleToString(sprMax, 2) + "," + IntegerToString(dir) + "," + DoubleToString(S, 2) + "," + DoubleToString(px, 2)
          + "," + kind + "," + (tOut > 0 ? TimeToString(tOut - shiftH * 3600, TIME_SECONDS) : "") + "," + DoubleToString(jump, 2) + "," + DoubleToString((out - px) * dir / S, 3) + "," + IntegerToString(empty);
  }

void OnTimer()
  {
   waited++;
   bool own = SymbolInfoInteger(_Symbol, SYMBOL_CUSTOM) != 0;
   if(!own && !TerminalInfoInteger(TERMINAL_CONNECTED) && waited < 90) return;
   if(waited < 8) return;
   EventKillTimer();
   int fh = FileOpen("past_prices.tmp", FILE_WRITE | FILE_TXT | FILE_ANSI);
   if(fh == INVALID_HANDLE) { Print("PastCheck: cannot write ", GetLastError()); return; }
   MqlRates b[]; int n = Bars1(b);
   shiftH = FindShift(b);
   FileWrite(fh, "symbol=" + _Symbol + " connected=" + IntegerToString(TerminalInfoInteger(TERMINAL_CONNECTED)) + " company=" + AccountInfoString(ACCOUNT_COMPANY) + " bars=" + IntegerToString(n) + " clock=" + IntegerToString(shiftH));
   int k = 0;
   for(int i = 0; i < n; i++)
     {
      datetime ny = b[i].time - shiftH * 3600; int m = Mins(ny);
      if(m < 570 || m > 955) continue;
      MqlDateTime x; TimeToStruct(ny, x); if(x.day_of_week == 0 || x.day_of_week == 6) continue;
      string d = TimeToString(ny, TIME_DATE);
      if(k == 0 || dayName[k - 1] != d)
        {
         k++; ArrayResize(dayName, k); ArrayResize(dOpen, k); ArrayResize(dSig, k); ArrayResize(dHi, k); ArrayResize(dLo, k); ArrayResize(dBars, k);
         dayName[k - 1] = d; dOpen[k - 1] = m == 570 ? b[i].open : 0; dSig[k - 1] = 0; dHi[k - 1] = b[i].high; dLo[k - 1] = b[i].low; dBars[k - 1] = 0;
        }
      dHi[k - 1] = MathMax(dHi[k - 1], b[i].high); dLo[k - 1] = MathMin(dLo[k - 1], b[i].low); dBars[k - 1]++;
      if(m == 575) dSig[k - 1] = b[i].close;
     }
   FileWrite(fh, "day,open0930,close0935,high,low,bars,spread,spread_first_minute,dir,stop_pts,entry,exit,exit_ny,jump,R,empty");
   for(int d = k - 1; d >= 0; d--)                                // newest first
     {
      string s = "";
      if(dOpen[d] == 0 || dSig[d] == 0) s = ",no 09:30 bars";
      else if(d < InpRangeDays) s = ",range only";
      else
        {
         double v[]; ArrayResize(v, InpRangeDays);
         for(int j = 0; j < InpRangeDays; j++) v[j] = dHi[d - 1 - j] - dLo[d - 1 - j];
         ArraySort(v);
         double med = InpRangeDays % 2 == 1 ? v[InpRangeDays / 2] : 0.5 * (v[InpRangeDays / 2 - 1] + v[InpRangeDays / 2]);
         s = One(d, med);
         Comment("Reading past prices: ", dayName[d]);
        }
      FileWrite(fh, dayName[d] + "," + DoubleToString(dOpen[d], 2) + "," + DoubleToString(dSig[d], 2) + "," + DoubleToString(dHi[d], 2) + "," + DoubleToString(dLo[d], 2) + "," + IntegerToString(dBars[d]) + s);
      FileFlush(fh);
     }
   FileWrite(fh, "end=1");
   FileClose(fh);
   FileMove("past_prices.tmp", 0, "past_prices.txt", FILE_REWRITE);
   TerminalClose(0);
  }
