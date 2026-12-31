"""TENONLY amendment 1: the $9-12.5K accounts on the 190 propfirmmap.com firm pages that the first list lacked (read 31 Dec 2026).
uv run python -W ignore -m scripts.tenonly_pages_20261231            reads data/public/pfm_pages_20261231.json.gz, writes docs/jx_runs/tenonly_list2_20261231.json"""
import gzip
import json
import re

PAGES, OUT = "data/public/pfm_pages_20261231.json.gz", "docs/jx_runs/tenonly_list2_20261231.json"
HEAD = re.compile(r"\$(\d+(?:\.\d+)?)K account(?: · ([^$€]*?))? [$€]([\d,]+(?:\.\d+)?)(?: [$€]([\d,]+(?:\.\d+)?) with code (\S+))?")
END = "Minimum trading days|Profit split|Fee after passing"
num = lambda x: float(x.replace(",", "").rstrip("."))


def field(seg, name, nxt):
    m = re.search(name + r" (.*?)(?= (?:" + nxt + r"))", seg)
    return m.group(1) if m else ""


def one(x, size):
    """a limit as a share of the account: '5%', '$500', '8' (percent), '600' (dollars), 'None' (no limit)"""
    if p := re.search(r"(\d+(?:\.\d+)?)\s*%", x):
        return float(p.group(1)) / 100
    d = re.match(r"\$?\s*([\d,]+(?:\.\d+)?)(?!\s*Pips)", x.strip())
    if d and "Pips" not in x:
        v = num(d.group(1))
        return v / 100 if v <= 30 and "$" not in x else v / size
    return 1. if re.match(r"\s*(None|No limit|No daily|No )", x) else None


def vals(s, size):
    out = []
    for m in re.finditer(r"P\d: (.*?)(?= P\d: |$)", s):
        x = m.group(1)
        out += [one(y, size) for y in x.split(" / ")] if x.count("%") > 1 and " / " in x else [one(x, size)]
    return out


def cards(pages):
    rows, odd = [], []
    for firm, t in pages.items():
        ms = list(HEAD.finditer(t))
        for i, m in enumerate(ms):
            if not 9 <= float(m.group(1)) <= 12.5:
                continue
            size = float(m.group(1)) * 1000
            seg = t[m.end():(ms[i + 1].start() if i + 1 < len(ms) else m.end() + 1500)]
            title = re.split(r"Details of this plan ", t[max(0, m.start() - 90):m.start()])[-1].strip()
            n = int(k.group(1)) if (k := re.search(r"(\d) steps?", m.group(2) or "")) else 0
            loss = field(seg, r"Max drawdown \(total loss\)", END)
            tg, day, mx = vals(field(seg, "Profit target", "Max daily loss"), size), vals(field(seg, "Max daily loss", r"Max drawdown"), size), vals(loss, size)
            if n == 0 or not tg or tg[0] in (None, 1.) or "nstant" in title:
                n, tg = 0, []
            k = max(n, 1)
            mx, day = mx * k if len(mx) == 1 else mx, (day * k if len(day) == 1 else day) or [1.] * k
            funded = {**({"fday": day[k]} if len(day) > k and day[k] else {}), **({"fdd": mx[k]} if len(mx) > k and mx[k] else {})}
            tg, day, mx = tg[:n], [v or 1. for v in day[:k]], mx[:k]
            fee, act, late = num(m.group(3)), 0., field(seg, "Fee after passing", "Price |Real discount|Notes |Bought it|Full page")
            if a := re.search(r"all-in [$€]([\d,.]+) \+ [$€]([\d,.]+) activation", late):            # a small first payment, the rest once passed
                fee, act = num(a.group(1)), num(a.group(2))
            elif a := re.search(r"[$€]([\d,]+(?:\.\d+)?)", late):
                act = num(a.group(1))
            sp, md = re.search(r"Profit split (?:Up to )?(\d+)", seg), re.search(r"Minimum trading days (\d+)", seg)
            r = dict(src="page31dec", firm=firm, plan=title, fee=fee, code=[num(m.group(4)), m.group(5)] if m.group(4) else None, act=act, tg=tg, day=day, mx=mx, split=min(1., float(sp.group(1)) / 100) if sp else .8,
                     trail="Max loss is Trailing" in seg or "trailing" in loss.lower(), notes=field(seg, "Notes", "Bought it|Full page"), **funded, md0=int(md.group(1)) if md else 0)
            (rows if mx and all(mx) and (n == 0 or len(tg) == n and all(tg)) else odd).append(r)
    return rows, odd


if __name__ == "__main__":
    P = json.load(gzip.open(PAGES))
    a, odd = cards(P)
    json.dump(a, open(OUT, "w"), indent=0)
    print(len(P), "pages,", len(a), "accounts of $9-12.5K at", len({x["firm"] for x in a}), "firms,", sum(not x["tg"] for x in a), "instant,", sum(x["act"] > 0 for x in a), "with a fee after passing; not readable:", len(odd))
    for o in odd:
        print("  ", o["firm"], o["plan"][-50:], o["fee"])
