"""Prop-firm promo watch (part of the daily radar).

Why: buying evaluations only at sale prices adds $2-6K per firm over 2016-26 (docs/PREREG_BATCH_D2_20261128.md), and some
products qualify only on sale (TTP Prime at >= 50% off; docs/radar/prop_breakeven.csv). Topstep's 25%-off "$2B Club"
code ran 25-30 Nov 2026 and its 50% referral promo ran through November with nothing here watching for them.

What: fetch the official pages below (plus promo terms pages linked from them), pull out each discount (percent, code,
valid dates) and write data/radar/prop_promos.md, newest first, with the first date each promo was seen. Public pages
only; a page that refuses the request is listed as unreachable, never worked around.

    uv run python scripts/radar_promos.py            # standalone; the radar also calls run()
"""
from __future__ import annotations

import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "data" / "radar" / "prop_promos.json"
REPORT = ROOT / "data" / "radar" / "prop_promos.md"

#: firm -> start pages (official). Promo terms pages linked from these are followed too.
PAGES = {
    "Topstep": ["https://www.topstep.com/", "https://help.topstep.com/en/articles/14289835-topstep-pricing-and-payment-questions"],
    "Lucid": ["https://lucidtrading.com/", "https://support.lucidtrading.com/en/collections/16781120-fees-payments-and-payouts"],
    "DayTraders": ["https://daytraders.com/"],
    "The Trading Pit": ["https://thetradingpit.com/", "https://thetradingpit.com/futures"],
    "Funded Futures Network": ["https://fundedfuturesnetwork.com/"],
}
#: What a discount must reach for a product to qualify (from docs/radar/prop_breakeven.csv and the D2 sale test).
WHY_IT_MATTERS = {
    "Topstep": "Topstep 50K already qualifies at full price for the friend's strategy; any % off adds to profit.",
    "Lucid": "LucidFlex 50K: Jx's own streams (#829) pass at the current price; any % off adds to profit.",
    "DayTraders": "Own streams fail there since #847 (minimum-activity rule); only the friend's strategy is unaffected.",
    "The Trading Pit": "Own streams pass on Futures Prime 50K at $99 (#837, $2,000 cap from 2 Dec). Futures Instant: max 2 accounts.",
    "Funded Futures Network": "Own streams need 70% off AND a no-activation-fee promo at the same time (#849 B: $5.3K/yr); otherwise closed.",
}
FOLLOW = re.compile(r"(promo|sale|offer|discount|black-?friday|cyber|holiday|terms-and-conditions|club|giveaway)", re.I)
SENT = re.compile(r"[^.!?\n]{0,160}?(\b\d{1,3}\s?%\s?off\b|\buse (?:promo )?code\b|\bpromo code\b|\bcoupon\b)[^.!?\n]{0,200}", re.I)
PCT = re.compile(r"\b(\d{1,3})\s?%\s?off\b", re.I)
CODE = re.compile(r"(?:code|coupon)\s*[:\"“”']*\s*[\"“”']?([A-Z0-9]{4,20})\b")
DATES = re.compile(r"valid\s+from\s+([\d/.-]+)\s+(?:through|to|until)\s+([\d/.-]+)|(?:through|until|ends?)\s+"
                   r"((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2}(?:,\s*\d{4})?"
                   r"|the end of (?:January|February|March|April|May|June|July|August|September|October|November|December))",
                   re.I)
GENERIC = re.compile(r"(cannot be combined|no cash value|not stack|do not have any monetary|abuse of promo|share any promo|"
                     r"selling promo|promo code rules|100% off demo|take 50% off at the first target)", re.I)


def text_of(page: str) -> str:
    t = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", page)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def extract(text: str) -> list[dict]:
    """Promo offers in a page's text: one dict per distinct sentence that names a discount or a code."""
    out, seen = [], set()
    page_dates = re.search(r"valid\s+from\s+([\d/.-]+)\s+(?:through|to|until)\s+([\d/.-]+)", text, re.I)
    for m in SENT.finditer(text):
        s = m.group(0).strip()
        if GENERIC.search(s):
            continue
        pct = [int(x) for x in PCT.findall(s) if 0 < int(x) < 100]
        code = CODE.findall(s)
        if not pct and not code:
            continue
        d = DATES.search(s)
        dates = None
        if d:
            dates = f"{d.group(1)} to {d.group(2)}" if d.group(1) else f"until {d.group(3)}"
        elif page_dates:
            dates = f"{page_dates.group(1)} to {page_dates.group(2)} (page)"
        key = (tuple(pct), tuple(code), s[:80])
        if key in seen:
            continue
        seen.add(key)
        out.append({"pct": max(pct) if pct else None, "code": code[0] if code else None, "dates": dates, "text": s[:300]})
    return out


def links(page: str, base: str) -> list[str]:
    dom = re.match(r"https?://[^/]+", base).group(0)
    got = set()
    for h in re.findall(r'href="([^"#]+)"', page):
        u = h if h.startswith("http") else (dom + h if h.startswith("/") else None)
        if u and u.startswith(dom) and FOLLOW.search(u):
            got.add(u.split("?")[0])
    return sorted(got)[:15]


def run(fetch, today: str | None = None) -> list[str]:
    """Fetch, extract, update the state file and the report. Returns summary lines for the radar."""
    today = today or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    unreachable, live = [], []
    for firm, starts in PAGES.items():
        queue, done = list(starts), set()
        while queue and len(done) < 20:
            u = queue.pop(0)
            if u in done:
                continue
            done.add(u)
            st, page = fetch(u)
            if st != 200 or not page:
                unreachable.append(f"{firm}: {u} ({st})")
                continue
            if u in starts:
                queue += [x for x in links(page, u) if x not in done]
            for o in extract(text_of(page)):
                k = f"{firm}|{o['pct']}|{o['code']}|{o['text'][:80]}"
                rec = state.get(k) or {"firm": firm, "first_seen": today, **o, "url": u}
                rec["last_seen"] = today
                state[k] = rec
                live.append(k)
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=1, sort_keys=True))
    write_report(state, set(live), unreachable, today)
    new = [state[k] for k in set(live) if state[k]["first_seen"] == today]
    return ["", f"## Prop-firm promos (data/radar/prop_promos.md): {len(set(live))} on pages today, {len(new)} new"] + \
        [f"- NEW {r['firm']}: {r['pct'] or ''}% off {('code ' + r['code']) if r['code'] else ''} {r['dates'] or ''} {r['url']}"
         for r in new][:15]


def write_report(state: dict, live: set, unreachable: list, today: str) -> None:
    rows = sorted(state.items(), key=lambda kv: (kv[1]["last_seen"], kv[1]["first_seen"]), reverse=True)
    L = [f"# Prop-firm promo watch (updated {today})", "",
         "Written by `scripts/radar_promos.py` from official pages, daily with the radar. **On page today** = the offer text "
         "was on the firm's page in today's fetch. Check the dates and the exact product at checkout. Promo codes are for your "
         "own use only (each firm's terms).", "", "## Why a discount matters per firm", ""]
    L += [f"- **{f}:** {w}" for f, w in WHY_IT_MATTERS.items()]
    L += ["", "## Offers", "", "| On page today | Firm | % off | Code | Dates | First seen | Last seen | Text | Page |",
          "|---|---|---|---|---|---|---|---|---|"]
    for k, r in rows[:60]:
        txt = r["text"].replace("|", "/")[:160]
        L.append(f"| {'**yes**' if k in live else 'no'} | {r['firm']} | {r['pct'] or ''} | {r['code'] or ''} | {r['dates'] or ''} | "
                 f"{r['first_seen']} | {r['last_seen']} | {txt} | {r['url']} |")
    if unreachable:
        L += ["", "## Pages not reachable today (not worked around)", ""] + [f"- {u}" for u in unreachable]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).parent))
    from radar import fetch as _fetch
    print("\n".join(run(_fetch)))
