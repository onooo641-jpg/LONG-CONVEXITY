"""Scan saved propfirmmap firm pages for plans whose loss limit is at least 0.8 x the total target (the shape that passes).

    python3 -I scripts/planscan_20261223.py
"""
import glob
import gzip
import json
import os
import re

P = {}
for f in sorted(glob.glob("data/public/*render_*.json.gz"), key=os.path.getmtime):
    try:
        d = json.load(gzip.open(f))
    except Exception:
        continue
    if isinstance(d, dict):
        for u, r in d.items():
            m = re.search(r"propfirmmap\.com/firms/([a-z0-9-]+)/?$", u)
            if m and isinstance(r, dict) and len(r.get("text", "")) > 1500:
                P[m.group(1)] = re.sub(r"\s+", " ", r["text"])
docs = " ".join(open(f, errors="ignore").read() for f in glob.glob("docs/*.md") + glob.glob("00_JX_START_HERE/*.md") + glob.glob("scripts/cfd*.py"))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
D = norm(docs)
row = re.compile(r"\$(\d+(?:\.\d+)?)K (\d) Steps? (.{3,60}?) P1: (\d+(?:\.\d+)?)%")
rows = []
for firm, t in P.items():
    ms = list(row.finditer(t))
    for i, m in enumerate(ms):
        seg = t[m.start(4) - 4:(ms[i + 1].start() if i + 1 < len(ms) else m.end() + 420)][:520]
        size, steps, name = float(m.group(1)), int(m.group(2)), m.group(3)
        pct = [(int(a), float(b)) for a, b in re.findall(r"P(\d): (?:\$[\d,]+ \()?(\d+(?:\.\d+)?)%", seg)]
        if len(pct) < 2 * steps:
            continue
        tgt = sum(b for _, b in pct[:steps])
        last = [b for _, b in pct[steps:3 * steps]]
        dd = max(last) if last else 0
        fee = re.findall(r"\$([\d,]+(?:\.\d+)?)", t[max(0, m.start() - 60):m.start()])
        rows.append((dd / tgt, firm, size, steps, name.strip(), tgt, last[0] if last else 0, dd, fee[-1] if fee else "?", bool(re.search("trail", seg, re.I)), norm(firm.replace("funded", "").replace("trading", "")) in D or norm(firm) in D, seg[:200]))
best = {}
for r in rows:
    k = (r[1], re.sub(r"\$?\d+K", "", r[4]).strip()[:25], r[5], r[7])
    if k not in best or r[2] > best[k][2]:
        best[k] = r
print(f"{len(P)} firm pages, {len(rows)} plan rows, {len(best)} distinct plans")
for r in sorted(best.values(), key=lambda r: (r[10], -r[0])):
    if r[0] >= .8 and r[2] >= 25:
        print(f"{'known' if r[10] else 'NEW  '} {r[1]:24s} {r[2]:>4g}K {r[3]}-step {r[4][:34]:34s} target {r[5]:>4g} daily {r[6]:>4g} max {r[7]:>4g} {'trail ' if r[9] else 'static'} fee {r[8]:>7s} | {r[0]:.2f}")
