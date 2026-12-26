//+------------------------------------------------------------------+
//| PcProbe.mq5 - started once by START.bat before the bot. Writes   |
//| what the bot needs to know about this MT5 (Nasdaq symbol, its    |
//| specification, balance, whether robots may trade) and closes     |
//| MT5. It never trades. No account number is written.              |
//+------------------------------------------------------------------+
#property copyright "LONG-CONVEXITY"
#property version   "1.00"
input int InpWaitSec = 60;      // wait this long for the connection

int waited = 0;

int Rank(string name, string path)
  {
   string n = name, p = path;
   StringToUpper(n); StringToUpper(p);
   if(StringFind(p, "STOCK") >= 0 || StringFind(p, "ETF") >= 0 || StringFind(p, "SHARE") >= 0 || StringFind(p, "FUTURE") >= 0) return 0;
   string heads[] = {"US100", "NDX100", "NAS100", "USTEC", "USTECH", "NQ100", "ND100", "NDX"};
   for(int i = 0; i < ArraySize(heads); i++)
      if(StringFind(n, heads[i]) == 0) return 100 - i;
   return 0;
  }

int OnInit() { EventSetTimer(1); return INIT_SUCCEEDED; }
void OnDeinit(const int reason) { EventKillTimer(); }

void OnTimer()
  {
   waited++;
   bool up = TerminalInfoInteger(TERMINAL_CONNECTED) && AccountInfoInteger(ACCOUNT_LOGIN) > 0;
   if(waited < InpWaitSec && !(up && waited >= 8)) return;
   EventKillTimer();
   string best = ""; int top = 0;
   for(int i = 0; i < SymbolsTotal(false); i++)
     {
      string s = SymbolName(i, false);
      int r = Rank(s, SymbolInfoString(s, SYMBOL_PATH));
      if(r > top || (r == top && r > 0 && StringLen(s) < StringLen(best))) { top = r; best = s; }
     }
   if(best != "") { SymbolSelect(best, true); Sleep(3000); }
   int fh = FileOpen("pc_probe.tmp", FILE_WRITE | FILE_TXT | FILE_ANSI);
   if(fh == INVALID_HANDLE) { Print("pc_probe: cannot write ", GetLastError()); return; }
   FileWrite(fh, "connected=" + (up ? "1" : "0"));
   string who = IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN)) + "@" + AccountInfoString(ACCOUNT_SERVER);
   uint hash = 2166136261;                                     // only to notice a change of account; START.bat leaves it out of the report
   for(int i = 0; i < StringLen(who); i++) { hash ^= (uint)StringGetCharacter(who, i); hash *= 16777619; }
   FileWrite(fh, "account=" + IntegerToString(hash));
   FileWrite(fh, "company=" + AccountInfoString(ACCOUNT_COMPANY));
   FileWrite(fh, "balance=" + DoubleToString(AccountInfoDouble(ACCOUNT_BALANCE), 2));
   FileWrite(fh, "currency=" + AccountInfoString(ACCOUNT_CURRENCY));
   FileWrite(fh, "robots_terminal=" + IntegerToString(TerminalInfoInteger(TERMINAL_TRADE_ALLOWED)));
   FileWrite(fh, "robots_chart=" + IntegerToString(MQLInfoInteger(MQL_TRADE_ALLOWED)));
   FileWrite(fh, "robots_account=" + IntegerToString(AccountInfoInteger(ACCOUNT_TRADE_EXPERT)));
   FileWrite(fh, "account_trading=" + IntegerToString(AccountInfoInteger(ACCOUNT_TRADE_ALLOWED)));
   FileWrite(fh, "open_positions=" + IntegerToString(PositionsTotal()));
   FileWrite(fh, "symbol=" + best);
   if(best != "")
     {
      FileWrite(fh, "contract_size=" + DoubleToString(SymbolInfoDouble(best, SYMBOL_TRADE_CONTRACT_SIZE), 2));
      FileWrite(fh, "volume_min=" + DoubleToString(SymbolInfoDouble(best, SYMBOL_VOLUME_MIN), 2));
      FileWrite(fh, "volume_step=" + DoubleToString(SymbolInfoDouble(best, SYMBOL_VOLUME_STEP), 2));
      FileWrite(fh, "volume_max=" + DoubleToString(SymbolInfoDouble(best, SYMBOL_VOLUME_MAX), 2));
      FileWrite(fh, "digits=" + IntegerToString(SymbolInfoInteger(best, SYMBOL_DIGITS)));
      FileWrite(fh, "stops_level=" + IntegerToString(SymbolInfoInteger(best, SYMBOL_TRADE_STOPS_LEVEL)));
      FileWrite(fh, "trade_mode=" + IntegerToString(SymbolInfoInteger(best, SYMBOL_TRADE_MODE)));
      FileWrite(fh, "bid=" + DoubleToString(SymbolInfoDouble(best, SYMBOL_BID), 2));
      FileWrite(fh, "spread_now=" + DoubleToString(SymbolInfoDouble(best, SYMBOL_ASK) - SymbolInfoDouble(best, SYMBOL_BID), 2));
     }
   FileWrite(fh, "end=1");
   FileClose(fh);
   FileMove("pc_probe.tmp", 0, "pc_probe.txt", FILE_REWRITE);
   TerminalClose(0);
  }
