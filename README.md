# rumbl

A personal used-car finder for enthusiast cars, built around watchlists of specific generations.

- **Following**: listings that match your watchlists.
- **Explore**: rare, undervalued and fun cars outside your watchlists, ranked with clean, stock cars first.
- **Watchlists**: one per person, each with its own filters. Tap a car to see what's for sale.
- **Generation guides**: why each car is cool, what to look for, specs, reliability and running costs, with links to reviews and auctions.

## How it works

- `index.html`: the whole app. It's static, so GitHub Pages hosts it for free.
- `data/listings.json`: listings from the latest scan. Photos load straight from the listing sites.
- `data/gens.json`: the generation knowledge base.
- `data/seed.json`: starting watchlists for a new device. After that, each device keeps its own (use *Copy my data* / *Paste data* to move them).
- `data/meta.json`: last refresh time.
- `tools/`: the scanner (Kijiji + AutoTrader.ca) and clean-up scripts.

## Refreshing

Ask Claude to "Refresh rumbl". It runs the scanner, updates `data/`, and pushes here. GitHub Pages redeploys in about a minute.

Specs and reliability notes are approximate and summarize owner/forum consensus. Always verify a specific car before buying.
