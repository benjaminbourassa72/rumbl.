# rumbl: notes for Claude

Site: https://benjaminbourassa72.github.io/rumbl./ (GitHub Pages, branch main). Ben is looking for his FIRST car: favour cheaper, interesting cars; >$60k should be rare.

## "Refresh rumbl" (also run daily by a scheduled task)
1. Read open GitHub issues (REST: `curl -s https://api.github.com/repos/benjaminbourassa72/rumbl./issues?state=open`):
   - `Add: ...` = generation requests from the app's "Missing a car?" form. Add each to `tools/gens.py` (why, rarity, specs, reliability, costs, search queries, BODIES), then `python3 -I tools/gens.py data/gens.json` and `python3 -I tools/catalog.py`.
   - `rumbl: followed cars` = the app's list of followed generations (scan.py reads it itself; followed = deep scan 25/5 pages, others 10/2 pages).
2. Scan in a temp dir: `SKIP_PHOTOS=1 python3 -I tools/scan.py data/gens.json /tmp/scanN N <ISO now>` (N = meta.batch + 1; needs `pip install pillow`).
3. Copy data/gens.json into /tmp/scanN/data, then from /tmp/scanN run `tools/post.py`, then `tools/titles.py`.
4. Merge into data/listings.json: drop img/gal/n; keep old `batch`/`found` for ids already present, new ids get batch N. Write data/meta.json {lastRefresh, batch:N, baseline:N-1, app:<APPV in index.html>, sources}.
5. From the repo root: `python3 -I tools/daily.py /tmp/email.html` (writes data/daily.json and prints SUBJECT:).
6. Notifications: `RUMBL_VAPID_PRIVATE=<key from the scheduled task> python3 -I tools/push.py` (needs `pip install pywebpush`). The private key is never committed.
7. Commit and push to main (`git -c push.negotiate=true push`).
8. After the refresh, list which requests were added in the reply.
9. Never scrape Facebook Marketplace, Bring a Trailer, Cars & Bids or Craigslist.

When changing index.html, bump `APPV` and set the same `app` value in data/meta.json so phones auto-reload.
