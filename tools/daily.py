"""Pick 5-10 cool cars listed in the last 24 hours for the daily email + the app's "Today's picks".
Run from the repo root after a refresh:  python3 -I tools/daily.py [email_out.html]
Writes data/daily.json, and (optionally) an email body (Outlook-safe HTML: no images) plus a subject line on stdout."""
import json, sys, re, datetime as dt, html
SITE = "https://benjaminbourassa72.github.io/rumbl./"
L = json.load(open("data/listings.json"))
G = {g["id"]: g for g in json.load(open("data/gens.json"))}
meta = json.load(open("data/meta.json"))
NOW = dt.datetime.now(dt.timezone.utc)

def age_h(l):
    try: return (NOW - dt.datetime.fromisoformat(l["posted"].replace("Z", "+00:00"))).total_seconds() / 3600
    except Exception: return None

def fam(l):
    g = G.get(l["gen"], {})
    return (g.get("at") or [g.get("make"), g.get("name")])[1] or l["gen"]

MAXKM = 900  # same as the app's "road trip (to Boston/NYC)" distance
ok = lambda l: (l.get("distKm") is None or l["distKm"] <= MAXKM) and l.get("price") and "Modified" not in l.get("flags", []) and not l.get("titleStatus") and len(l.get("imgs") or []) >= 3
def pool(hours):
    out = []
    for l in L:
        a = age_h(l)
        fresh = (a is not None and a <= hours) or (a is None and l.get("batch") == meta.get("batch") and hours <= 24)
        if fresh and ok(l): out.append(l)
    return out
P = pool(24)
if len(P) < 5: P = pool(48)
if len(P) < 5: P = pool(72)

TIER = {"gem": 3, "icon": 2, "fun": 1}
def cool(l):
    g = G.get(l["gen"], {})
    return l.get("score", 0) + TIER.get(g.get("tier"), 0) + (2 if "Stock / clean" in l.get("flags", []) else 0) + (1.5 if l.get("trans") == "Manual" else 0)

BUCKETS = [(0, 10000), (10000, 20000), (20000, 35000), (35000, 10**9)]
by = [sorted([l for l in P if lo <= l["price"] < hi], key=lambda l: -cool(l)) for lo, hi in BUCKETS]
picks, seen = [], set()
while len(picks) < 10 and any(by):
    for b in by:
        while b:
            l = b.pop(0)
            if fam(l) in seen: continue
            picks.append(l); seen.add(fam(l)); break
        if len(picks) >= 10: break
picks = picks[:10]

def blurb(l):
    g = G.get(l["gen"], {})
    first = re.split(r"(?<=[.!?])\s", g.get("why", "").strip())[0] if g.get("why") else ""
    bits = []
    if "Stock / clean" in l.get("flags", []): bits.append("clean and stock")
    if l.get("trans") == "Manual": bits.append("manual")
    if l.get("km") and l.get("year") and l["km"] < 150000 and l["km"] / max(1, NOW.year - l["year"] + 1) < 8000: bits.append("low km for its age")
    if l.get("vs") and l["vs"] < 0.85: bits.append("priced under similar cars")
    lead = (bits[0].capitalize() + (", " + ", ".join(bits[1:]) if len(bits) > 1 else "") + ". ") if bits else ""
    return (lead + first).strip()

date = NOW.astimezone(dt.timezone(dt.timedelta(hours=-5))).strftime("%a %b %-d")
json.dump({"date": date, "picks": [{"id": l["id"], "why": blurb(l)} for l in picks]}, open("data/daily.json", "w"), ensure_ascii=False, separators=(",", ":"))

if len(sys.argv) > 1:
    e = lambda s: html.escape(str(s))
    money = lambda p: f"${p:,.0f}"
    rows = []
    for l in picks:
        meta_bits = [f"{l['km']:,} km" if l.get("km") else None, l.get("trans"), ", ".join(x for x in [l.get("city"), l.get("prov")] if x) or None,
                     f"{round(l['distKm'])} km away" if l.get("distKm") is not None else None]
        rows.append(f"<h3>{e(l['title'])} &middot; {money(l['price'])}</h3>"
                    f"<p>{e(' · '.join(b for b in meta_bits if b))}</p>"
                    f"<p>{e(blurb(l))}</p>"
                    f"<p><a href=\"{SITE}#l={e(l['id'])}\">Open in rumbl</a> &nbsp;&middot;&nbsp; <a href=\"{e(l['url'])}\">Original listing</a></p>")
    body = (f"<h2>rumbl daily &middot; {e(date)}</h2>"
            f"<p>{len(picks)} cool cars listed in the last day, at a mix of prices. <a href=\"{SITE}#daily\"><b>See them with photos in rumbl</b></a></p>"
            + "".join(rows) +
            f"<p><a href=\"{SITE}\">Open rumbl</a></p>") if picks else (
            f"<h2>rumbl daily &middot; {e(date)}</h2><p>Quiet day: nothing new and cool in the last 24 hours. <a href=\"{SITE}\">Browse rumbl</a></p>")
    open(sys.argv[1], "w").write(body)
    top = picks[0]["title"] if picks else "nothing new today"
    print(f"SUBJECT: rumbl daily: {len(picks)} new picks, incl. {top}" if picks else "SUBJECT: rumbl daily: quiet day")
print("picks", len(picks), [(l["title"], l["price"]) for l in picks], file=sys.stderr)
