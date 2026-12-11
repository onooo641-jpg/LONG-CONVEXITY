// Feeds a CSV of 1-minute bars (open time UTC, o, h, l, c) to a strategy and prints what it logged.
using System;
using System.Globalization;
using System.IO;
using NinjaTrader.NinjaScript.Strategies;

public static class Harness
{
    public static int Main(string[] args)
    {
        var s = new LtfSweepZ();
        s.Init();
        var ci = CultureInfo.InvariantCulture;
        foreach (string line in File.ReadLines(args[0]))
        {
            string[] f = line.Split(',');
            DateTime open = DateTime.ParseExact(f[0], "yyyy-MM-dd HH:mm", ci, DateTimeStyles.AssumeUniversal | DateTimeStyles.AdjustToUniversal);
            s.Feed(DateTime.SpecifyKind(open.AddMinutes(1), DateTimeKind.Unspecified), double.Parse(f[1], ci),
                   double.Parse(f[2], ci), double.Parse(f[3], ci), double.Parse(f[4], ci));
        }
        foreach (string p in s.Printed) Console.WriteLine(p);
        return 0;
    }
}
