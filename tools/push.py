"""Send the daily-picks notification to every phone that turned it on in the app.
Run from the repo root after tools/daily.py:  RUMBL_VAPID_PRIVATE=<key> python3 -I tools/push.py
Needs: pip install pywebpush. Subscriptions live in the open GitHub issue "rumbl: push subscription" (written by the app).
The private key is NOT in this repo; it comes from the environment."""
import json, os, re, subprocess, sys
from pywebpush import webpush, WebPushException

SITE = "https://benjaminbourassa72.github.io/rumbl./"
key = os.environ.get("RUMBL_VAPID_PRIVATE", "").strip()
if not key: sys.exit("RUMBL_VAPID_PRIVATE is not set")

raw = subprocess.run(["curl", "-s", "https://api.github.com/repos/benjaminbourassa72/rumbl./issues?state=open&per_page=100"],
                     capture_output=True, text=True).stdout
subs = []
for i in json.loads(raw or "[]"):
    if i.get("title") == "rumbl: push subscription":
        m = re.search(r"```json\s*(\{.*?\})\s*```", i.get("body") or "", re.S)
        if m: subs += json.loads(m.group(1)).get("subs", [])
seen, uniq = set(), []
for s in subs:
    if s.get("endpoint") and s["endpoint"] not in seen: seen.add(s["endpoint"]); uniq.append(s)
if not uniq: sys.exit("no phones have notifications turned on yet")

daily = json.load(open("data/daily.json"))
L = {l["id"]: l for l in json.load(open("data/listings.json"))}
picks = [L[p["id"]] for p in daily.get("picks", []) if p["id"] in L]
if picks:
    money = lambda p: f"${p:,.0f}" if p else ""
    title = f"rumbl: {len(picks)} new picks"
    body = " · ".join(f"{l['title']} {money(l.get('price'))}".strip() for l in picks[:3]) + (f" + {len(picks) - 3} more" if len(picks) > 3 else "")
else:
    title, body = "rumbl: quiet day", "Nothing new and cool in the last 24 hours."
payload = json.dumps({"title": title, "body": body, "url": SITE + "#daily"})

ok = 0
for s in uniq:
    aud = re.match(r"https://[^/]+", s["endpoint"]).group(0)
    try:
        webpush(subscription_info=s, data=payload, vapid_private_key=key,
                vapid_claims={"sub": "mailto:bbourass@uoguelph.ca", "aud": aud}, ttl=12 * 3600)
        ok += 1
    except WebPushException as e:
        print("push failed:", getattr(e.response, "status_code", None), str(e)[:200])
print(f"sent {ok}/{len(uniq)}: {title}: {body}")
