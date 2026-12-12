// Runs LtfSweepZ with the order emulation on (State.Realtime) over a CSV of 1-minute bars and prints its trades.
using System;
using System.Globalization;
using System.IO;
using NinjaTrader.NinjaScript.Strategies;

public static class HarnessRt
{
    public static int Main(string[] args)
    {
        var s = new LtfSweepZ();
        s.Init();
        s.Emulate = true;
        var ci = CultureInfo.InvariantCulture;
        string[] lines = File.ReadAllLines(args[0]);
        for (int i = 0; i < lines.Length; i++)
        {
            string[] f = lines[i].Split(',');
            DateTime open = DateTime.ParseExact(f[0], "yyyy-MM-dd HH:mm", ci, DateTimeStyles.AssumeUniversal | DateTimeStyles.AdjustToUniversal);
            s.NextOpen = i + 1 < lines.Length ? double.Parse(lines[i + 1].Split(',')[1], ci) : 0.0;
            s.Feed(DateTime.SpecifyKind(open.AddMinutes(1), DateTimeKind.Unspecified), double.Parse(f[1], ci),
                   double.Parse(f[2], ci), double.Parse(f[3], ci), double.Parse(f[4], ci));
        }
        foreach (string p in s.Trades) Console.WriteLine(p);
        foreach (string p in s.Printed) if (!p.StartsWith("Z SENT")) Console.WriteLine("LOG " + p);
        return 0;
    }
}
