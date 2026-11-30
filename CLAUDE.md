# rumbl: notes for Claude

On every "Refresh rumbl":
1. Read open GitHub issues titled `Add: ...` (REST: `curl -s https://api.github.com/repos/benjaminbourassa72/rumbl./issues?state=open`). These are generation requests sent from the app's "Missing a car?" form.
2. For each, add a generation to `tools/gens.py` (why it's cool, rarity, specs, reliability, costs, media, search queries), rebuild `data/gens.json`, then scan.
3. After the refresh, list which requests were added in the reply (closing issues may not be possible from here).
4. Never scrape Facebook Marketplace, Bring a Trailer, Cars & Bids or Craigslist.
