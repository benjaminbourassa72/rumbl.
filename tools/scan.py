"""Car Finder scanner v2. Usage: python3 -I scan.py <gens.json> <outdir> <batch> <found_iso>
Writes <outdir>/data/listings.json and photos to <outdir>/img (thumb) and <outdir>/gal (gallery strips)."""
import sys, re, json, math, io, html, subprocess, urllib.parse, concurrent.futures as cf, time
from PIL import Image

GENS, OUT, BATCH, FOUND = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
gens = json.load(open(GENS))
GUELPH = (43.5448, -80.2482)
CITY = {"toronto":(43.65,-79.38),"mississauga":(43.59,-79.64),"brampton":(43.73,-79.76),"hamilton":(43.26,-79.87),"ottawa":(45.42,-75.70),
        "london":(42.98,-81.25),"kitchener":(43.45,-80.49),"waterloo":(43.46,-80.52),"barrie":(44.39,-79.69),"oshawa":(43.90,-78.86),
        "markham":(43.86,-79.34),"vaughan":(43.84,-79.50),"oakville":(43.47,-79.69),"burlington":(43.33,-79.80),"st. catharines":(43.16,-79.24),
        "windsor":(42.31,-83.04),"sudbury":(46.49,-80.99),"kingston":(44.23,-76.49),"peterborough":(44.30,-78.32),"guelph":(43.55,-80.25),
        "cambridge":(43.36,-80.31),"brantford":(43.14,-80.26),"niagara falls":(43.09,-79.08),"sarnia":(42.97,-82.40),"belleville":(44.16,-77.38),
        "milton":(43.52,-79.88),"whitby":(43.88,-78.94),"ajax":(43.85,-79.02),"pickering":(43.84,-79.09),"newmarket":(44.06,-79.46),
        "richmond hill":(43.88,-79.44),"scarborough":(43.77,-79.26),"etobicoke":(43.62,-79.51),"woodstock":(43.13,-80.75),"stratford":(43.37,-80.98),
        "orangeville":(43.92,-80.10),"owen sound":(44.57,-80.94),"thunder bay":(48.38,-89.25),"north bay":(46.31,-79.46),"cornwall":(45.02,-74.73),
        "welland":(42.99,-79.25),"orillia":(44.61,-79.42),"collingwood":(44.50,-80.22),"bolton":(43.88,-79.73),"georgetown":(43.65,-79.92),
        "concord":(43.80,-79.48),"maple":(43.85,-79.51),"stoney creek":(43.22,-79.76),"grimsby":(43.20,-79.56),"tillsonburg":(42.86,-80.73),
        "simcoe":(42.84,-80.30),"chatham":(42.40,-82.18),"leamington":(42.05,-82.60),"st. thomas":(42.78,-81.18),"bowmanville":(43.91,-78.69)}

MOD_STRONG = r"\b(modified|modded|mods\b|lifted|lift kit|leveling kit|lowered|coilovers?|bagged|air ride|turbo kit|swapped|engine swap|swap\b|built motor|built engine|tuned|e85|stage ?[123]|straight ?pipe|catless|cat delete|wide ?body|stanced?|drift|track car|race car|\d{3,4} ?w?hp\b|big turbo|nitrous|cammed|roll cage|bbk)"
MOD_WEAK = r"\b(aftermarket|custom|cold air intake|intake|headers|cat-?back|exhaust upgrade|spacers|tint|led headlights|body kit|spoiler added)"
STOCK = [r"\bstock\b", r"unmodified|unmolested|never modified|no mods", r"all original|\boriginal (paint|owner|condition|interior)", r"\bsurvivor\b",
         r"one owner|1 owner|single owner", r"no accidents?|accident[- ]free|clean carfax|clean history", r"garage kept|garaged",
         r"never winter|no winters|summer (only|driven)|rust[- ]free|no rust", r"service records|maintenance records|documented|records available"]
PROJECT = r"non.?running|not running|doesn'?t run|project car|\bproject\b|parts car|for parts|as[- ]is|needs (engine|motor|transmission|work)|parting out"
WANTED = r"\bwanted\b|\bwtb\b|looking for|\bwant to buy\b|parts only|part(ing)? out"

def curl(url, binary=False):
    for _ in range(2):
        r = subprocess.run(["curl", "-sSL", "-m", "30", "-A", "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Safari/605", url], capture_output=True)
        if r.returncode == 0 and r.stdout: return r.stdout if binary else r.stdout.decode("utf-8", "ignore")
        time.sleep(1)
    return b"" if binary else ""

def nextdata(s):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', s, re.S)
    return json.loads(m.group(1)) if m else None

def dist(lat, lon):
    p = math.pi / 180
    a = math.sin((lat-GUELPH[0])*p/2)**2 + math.cos(GUELPH[0]*p)*math.cos(lat*p)*math.sin((lon-GUELPH[1])*p/2)**2
    return round(2*6371*math.asin(math.sqrt(a))*1.25)

def strip_html(t):
    t = re.sub(r"<br\s*/?>|</p>|</li>", "\n", t or "", flags=re.I)
    t = re.sub(r"<li[^>]*>", "• ", t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    return re.sub(r"\n{3,}", "\n\n", t).strip()[:3500]

def gen_for(make, model, title, year):
    hay = f"{make} {model} {title}".lower()
    best = None
    for g in gens:
        if g["make"] != "Any" and g["make"].lower().split("-")[0] not in hay.replace("-", " ") and g["make"].lower() not in hay: continue
        if not (g["y"][0] <= year <= g["y"][1]): continue
        if not re.search(g["rx"], hay, re.I): continue
        if g.get("trim") and not re.search(g["trim"], title.lower(), re.I): continue
        # prefer trim-specific (more specific) gens
        if best is None or (g.get("trim") and not best.get("trim")): best = g
    return best

# ---------- search ----------
def kijiji_search(q, page=1):
    slug = urllib.parse.quote(q.replace(" ", "-"))
    url = f"https://www.kijiji.ca/b-cars-trucks/ontario/{slug}/" + (f"page-{page}/" if page > 1 else "") + "k0c174l9004"
    d = nextdata(curl(url))
    if not d: return []
    ap = d["props"]["pageProps"].get("__APOLLO_STATE__", {})
    out = []
    for k, v in ap.items():
        if not k.startswith("AutosListing"): continue
        at = {a["canonicalName"]: (a["canonicalValues"] or [None])[0] for a in (v.get("attributes") or {}).get("all", [])}
        pr = v.get("price") or {}
        loc = v.get("location") or {}; c = loc.get("coordinates") or {}
        try: yr = int(at.get("caryear") or 0)
        except: yr = 0
        km = at.get("carmileageinkms")
        out.append(dict(id="kj-"+v["id"], src="Kijiji", url=v["url"], title=v.get("title") or "", year=yr,
            make=(at.get("carmake") or "").replace("-", " ").title(), model=(at.get("carmodel") or "").replace("-", " "),
            price=round(pr["amount"]/100) if pr.get("amount") else None, km=int(km) if km and str(km).isdigit() else None,
            tr={"1":"Manual","2":"Automatic"}.get(at.get("cartransmission")), bodyraw=at.get("carbodytype"), doors=at.get("noofdoors"),
            dealer=(at.get("forsaleby") == "delr"), city=(loc.get("name") or "").replace("City of ", "").split(" / ")[0],
            distKm=dist(c["latitude"], c["longitude"]) if c.get("latitude") else None, posted=v.get("activationDate"),
            imgs=[u.replace("rule=kijijica-200-jpg", "rule=kijijica-640-jpg") for u in (v.get("imageUrls") or [])], desc=v.get("description") or ""))
    return out

def autotrader_search(make, model, y0, y1, page=1):
    url = f"https://www.autotrader.ca/cars/{urllib.parse.quote(make)}/{urllib.parse.quote(model)}/on/?rcp=100&srt=9&yRng={y0}%2C{y1}&prx=-1&prv=Ontario" + (f"&page={page}" if page > 1 else "")
    d = nextdata(curl(url))
    if not d: return [], 0
    pp = d["props"]["pageProps"]
    out = []
    for x in pp.get("listings") or []:
        v = x.get("vehicle") or {}; loc = x.get("location") or {}; sel = x.get("seller") or {}
        km = re.sub(r"[^\d]", "", v.get("mileageInKm") or "")
        city = (loc.get("city") or "")
        cc = CITY.get(city.lower())
        out.append(dict(id="at-"+x["id"][:8], src="AutoTrader", url=x.get("url") or "", title=x.get("title") or "", year=v.get("modelYear") or 0,
            make=v.get("make") or "", model=(v.get("model") or "") + " " + (v.get("motorTypeName") or ""), price=(x.get("price") or {}).get("priceRaw"),
            km=int(km) if km else None, tr=v.get("transmission"), bodyraw=(v.get("variant") or "").lower(), doors=None,
            dealer=(sel.get("type") != "PrivateSeller"), dealerName=((sel.get("dealer") or {}).get("companyName")),
            city=city, prov=loc.get("provinceCode") or "ON", distKm=dist(*cc) if cc else None, posted=None,
            imgs=[re.sub(r"/\d+x\d+\.webp$", "/720x540.webp", u) for u in (x.get("images") or [])], desc=x.get("description") or ""))
    return out, pp.get("numberOfPages") or 1

def details(it):
    """Fetch full description + full photo set."""
    try:
        d = nextdata(curl(it["url"]))
        if not d: return it
        pp = d["props"]["pageProps"]
        if it["src"] == "Kijiji":
            ap = pp.get("__APOLLO_STATE__", {})
            v = ap.get("AutosListing:" + it["id"][3:]) or next((v for k, v in ap.items() if k.startswith("AutosListing")), None)
            if v:
                it["desc"] = v.get("description") or it["desc"]
                it["imgs"] = [re.sub(r"rule=kijijica-\d+-jpg", "rule=kijijica-640-jpg", u) for u in (v.get("imageUrls") or it["imgs"])]
        else:
            ld = pp.get("listingDetails") or {}
            it["desc"] = ld.get("description") or it["desc"]
            ims = ld.get("images") or []
            urls = [i if isinstance(i, str) else (i.get("url") or i.get("src") or "") for i in ims]
            urls = [re.sub(r"/\d+x\d+\.(webp|jpg)$", "/720x540.webp", u) for u in urls if u]
            if urls: it["imgs"] = urls
            m = re.search(r'"createdTimestampWithOffset":\s*"([^"]+)"', json.dumps(pp))
            if m: it["posted"] = m.group(1)
            sel = ld.get("seller") or {}
            it["dealerName"] = (sel.get("dealer") or {}).get("companyName") or sel.get("companyName") or it.get("dealerName")
    except Exception:
        pass
    return it

BODY = {"conv":"convertible","htchbck":"hatch","sedan":"sedan","coupe":"coupe","wagon":"wagon","suvcrossover":"suv","pickuptruck":"truck","minivanvan":"van",
        "convertible":"convertible","hatchback":"hatch","station wagon":"wagon","suv":"suv","pickup truck":"truck","van":"van","minivan":"van","sedan ":"sedan"}

def score(it, g):
    t = (it["title"] + "\n" + strip_html(it["desc"])).lower()
    mod = 3*len(re.findall(MOD_STRONG, t)) + len(re.findall(MOD_WEAK, t))
    if g and g["make"] == "MINI": mod = max(0, mod - 3*len(re.findall(r"supercharg", t)))
    stock = sum(1 for r in STOCK if re.search(r, t))
    project = bool(re.search(PROJECT, t))
    manual = it.get("trans") == "Manual"
    s = {"gem": 8, "icon": 5, "fun": 3}.get(g["tier"] if g else "", 0)
    s += min(stock, 5) * 1.2 - min(mod, 12) * 0.8 + (2 if manual else 0) + (1 if len(it["imgs"]) >= 6 else 0) - (4 if project else 0) - (1 if it.get("price") is None else 0)
    return round(s, 1), mod, stock, project

def keep(it):
    if re.search(WANTED, it["title"].lower()): return False
    if it.get("price") is not None and it["price"] < 1000: return False
    if not it["imgs"]: return False
    return True


def body_kw(s):
    s = s.lower()
    for b, rx in (("convertible", r"convertible|cabrio|roadster|spyder|spider|soft ?top"), ("wagon", r"wagon|avant|touring|estate|sportcross|\bsw\b"),
                  ("hatch", r"hatch|liftback|\b[35] ?dr\b|\b[35]-door"), ("van", r"\bvan\b|westfalia|westy"), ("truck", r"pickup|\btruck\b|crew ?cab|regular ?cab|ext(ended)? ?cab|super ?cab|long ?box|short ?box"),
                  ("sedan", r"sedan|saloon|\b4 ?dr\b|4-door"), ("coupe", r"coup[eé]|\b2 ?dr\b|2-door")):
        if re.search(rx, s): return b
    return None
def pick_body(g, raw, text):
    bl = g.get("bodies") or [g["body"]]
    k = body_kw(text)
    if k == "coupe" and k not in bl and "hatch" in bl: k = "hatch"
    if k in bl: return k
    if raw in bl: return raw
    return bl[0]
# ---------- run ----------
import os, statistics
# Followed generations (from the app's "rumbl: followed cars" issue + seeded watchlists) get the deep scan; others a light one.
PAGES_F, PAGES_O = int(os.environ.get("PAGES_F", "5")), int(os.environ.get("PAGES_O", "2"))
CAP_F, CAP_O = int(os.environ.get("CAP_F", "25")), int(os.environ.get("CAP_O", "10"))
PRE_F, PRE_O = 45, 20
EXP = 60000            # first-car budget: listings above this are rare in rumbl
EXP_F, EXP_O = 5, 1    # max listings over EXP per generation (followed / not followed)
FOLLOW = set()
try:
    seed = json.load(open(os.path.join(os.path.dirname(os.path.abspath(GENS)), "seed.json")))
    FOLLOW |= {c["gen"] for l in seed for c in l.get("criteria", []) if c.get("gen")}
except Exception: pass
try:
    iss = json.loads(curl("https://api.github.com/repos/benjaminbourassa72/rumbl./issues?state=open&per_page=100"))
    for i in iss:
        if i.get("title") == "rumbl: followed cars":
            m = re.search(r"```json\s*(\{.*?\})\s*```", i.get("body") or "", re.S)
            if m: FOLLOW |= set(json.loads(m.group(1)).get("gens", []))
except Exception as e: print("follow issue unreadable", e)
print("followed gens", len(FOLLOW), flush=True)
fol = lambda gid: gid in FOLLOW
NOWY = 2026.9
def kmy(it):
    if not it.get("km") or not it.get("year"): return None
    return it["km"] / max(1.0, NOWY - it["year"])
def value_adj(it, med):
    a = 0.0; k = kmy(it)
    if k is not None:
        a += 2.5 if k < 6000 else 1.5 if k < 10000 else -1.5 if k > 25000 else 0
    if it.get("price") and med:
        r = it["price"] / med
        a += 1.5 if r < 0.85 else -1.0 if r > 1.3 else 0
    p = it.get("price")
    if p: a += 1.5 if p < 12000 else 1.0 if p < 20000 else 0 if p < 30000 else -1.5 if p < EXP else -6
    return a
jobs = []
for g in gens:
    for q in g.get("kq") or []:
        for pg in range(1, (PAGES_F if fol(g["id"]) else PAGES_O) + 1): jobs.append(("kj", g, q, pg))
    if g.get("at"):
        jobs.append(("at", g, None, 1))
def run(job):
    kind, g, q, page = job
    try:
        if kind == "kj": return g, kijiji_search(q, page)
        res, n = autotrader_search(g["at"][0], g["at"][1], g["y"][0], g["y"][1])
        for pg in range(2, min(n, PAGES_F if fol(g["id"]) else PAGES_O) + 1):
            r2, _ = autotrader_search(g["at"][0], g["at"][1], g["y"][0], g["y"][1], pg); res += r2
        return g, res
    except Exception as e:
        return g, []
cands = {}
with cf.ThreadPoolExecutor(10) as ex:
    for g, res in ex.map(run, jobs):
        for it in res:
            if not keep(it): continue
            gg = gen_for(it["make"], it["model"], it["title"], it["year"])
            if not gg: continue
            it["gen"] = gg["id"]
            cands.setdefault(it["id"], it)
print("candidates", len(cands), flush=True)

G = {g["id"]: g for g in gens}
MED = {}
for gid in {c["gen"] for c in cands.values()}:
    ps = [c["price"] for c in cands.values() if c["gen"] == gid and c.get("price") and c["price"] >= 1000]
    if len(ps) >= 4: MED[gid] = statistics.median(ps)
pre = {}
for c in sorted(cands.values(), key=lambda c: -(score(c, G[c["gen"]])[0] + value_adj(c, MED.get(c["gen"])))):
    pre.setdefault(c["gen"], [])
    if len(pre[c["gen"]]) < (PRE_F if fol(c["gen"]) else PRE_O): pre[c["gen"]].append(c)
print("detail fetches", sum(len(v) for v in pre.values()), flush=True)
with cf.ThreadPoolExecutor(12) as ex:
    items = list(ex.map(details, [c for v in pre.values() for c in v]))

for it in items:
    t = (it["title"] + " " + strip_html(it["desc"])).lower()
    tr = it.get("tr")
    if re.search(r"\bauto\b|automatic|tiptronic|steptronic|\bcvt\b|geartronic", it["title"].lower()): tr = "Automatic"
    if re.search(r"\bmanual\b|5 ?spd|6 ?spd|5-speed|6-speed|\bstick\b|6-sp\b|\b[56]mt\b", it["title"].lower()): tr = "Manual"
    it["trans"] = tr
    b = BODY.get(it.get("bodyraw") or "") or next((v for k, v in BODY.items() if k.strip() and k.strip() in (it.get("bodyraw") or "")), None)
    it["body"] = pick_body(G[it["gen"]], b, it["title"])
    it["score"], it["mod"], it["stock"], it["project"] = score(it, G[it["gen"]])
    it["score"] = round(it["score"] + value_adj(it, MED.get(it["gen"])), 1)
    if it.get("price") and MED.get(it["gen"]): it["vs"] = round(it["price"] / MED[it["gen"]], 2)

# dedupe cross-posted cars: same generation + year, and either km within 1,500 with price within 4%,
# or (no km on one side) the same price and city. Keep the Kijiji copy as primary and link the other.
def same_car(a, b):
    if a["gen"] != b["gen"] or a["year"] != b["year"] or a["src"] == b["src"]: return False
    pa, pb = a.get("price"), b.get("price")
    close_price = pa and pb and abs(pa - pb) <= max(500, 0.04 * max(pa, pb))
    if a.get("km") and b.get("km"):
        return abs(a["km"] - b["km"]) <= 1500 and bool(close_price)
    return bool(pa and pa == pb and (a.get("city") or "").lower()[:6] == (b.get("city") or "").lower()[:6])
kept = []
for it in sorted(items, key=lambda x: (x["src"] != "Kijiji", -(len(x.get("imgs") or [])))):
    dup = next((k for k in kept if same_car(k, it)), None)
    if dup:
        dup["src2"] = it["src"]; dup.setdefault("alt", it["url"])
        if len(it.get("imgs") or []) > len(dup.get("imgs") or []): dup["imgs"] = it["imgs"]
        if len(strip_html(it.get("desc") or "")) > len(strip_html(dup.get("desc") or "")): dup["desc"] = it["desc"]
        if it.get("posted") and (not dup.get("posted") or it["posted"] < dup["posted"]): dup["posted"] = it["posted"]
        continue
    kept.append(it)
print("cross-posts merged", len(items) - len(kept), flush=True)
items = kept

# cap per generation, best first
bygen = {}; nexp = {}
for it in sorted(items, key=lambda x: -x["score"]):
    gid = it["gen"]; bygen.setdefault(gid, [])
    if len(bygen[gid]) >= (CAP_F if fol(gid) else CAP_O): continue
    if (it.get("price") or 0) > EXP:
        if nexp.get(gid, 0) >= (EXP_F if fol(gid) else EXP_O): continue
        nexp[gid] = nexp.get(gid, 0) + 1
    bygen[gid].append(it)
items = [i for v in bygen.values() for i in v]
print("kept", len(items), flush=True)

# ---------- photos ----------
def photo(it):
    frames = []
    for u in it["imgs"][:8]:
        b = curl(u, True)
        try:
            im = Image.open(io.BytesIO(b)).convert("RGB")
        except Exception:
            continue
        W, H = 480, 360
        r = max(W / im.width, H / im.height)
        im = im.resize((max(W, round(im.width * r)), max(H, round(im.height * r))), Image.LANCZOS)
        l, t = (im.width - W) // 2, (im.height - H) // 2
        frames.append(im.crop((l, t, l + W, t + H)))
    if not frames: return it
    frames[0].save(f"{OUT}/img/{it['id']}.jpg", "JPEG", quality=70, optimize=True)
    it["img"] = f"img/{it['id']}.jpg"
    if len(frames) > 1:
        strip = Image.new("RGB", (480 * len(frames), 360))
        for i, f in enumerate(frames): strip.paste(f, (480 * i, 0))
        strip.save(f"{OUT}/gal/{it['id']}.jpg", "JPEG", quality=58, optimize=True, progressive=True)
        it["gal"] = f"gal/{it['id']}.jpg"
    it["n"] = len(frames)
    return it
import os
os.makedirs(f"{OUT}/img", exist_ok=True); os.makedirs(f"{OUT}/gal", exist_ok=True); os.makedirs(f"{OUT}/data", exist_ok=True)
if os.environ.get('SKIP_PHOTOS'):
    for it in items: it['img'] = 'x'; it['n'] = min(8, len(it['imgs']))
else:
    with cf.ThreadPoolExecutor(14) as ex:
        items = list(ex.map(photo, items))

out = []
for it in items:
    if "img" not in it: continue
    g = G[it["gen"]]
    title = it["title"] if str(it["year"]) in it["title"] else f"{it['year']} {it['title']}"
    flags = []
    if it["mod"] >= 3: flags.append("Modified")
    elif it["stock"] >= 2 and it["mod"] == 0: flags.append("Stock / clean")
    status = "Project / non-running" if it["project"] else None
    src = it["src"] + (" + " + it["src2"] if it.get("src2") else "")
    seller = ("Dealer" + (": " + it["dealerName"] if it.get("dealerName") else "")) if it.get("dealer") else "Private seller"
    make = g["make"] if g["make"] != "Any" else (it["make"] or "")
    d = dict(id=it["id"], year=it["year"], make=make, model=(it["model"] or "").strip().title() if it["src"] == "Kijiji" else (it["model"] or "").strip(),
             title=re.sub(r"\s+", " ", title)[:90], price=it["price"], currency="CAD", km=it["km"], trans=it["trans"], body=it["body"],
             city=it["city"], prov=it.get("prov") or "ON", distKm=it["distKm"], source=src, url=it["url"], alt=it.get("alt"), seller=seller,
             posted=it["posted"], desc=strip_html(it["desc"]), img=it["img"], gal=it.get("gal"), n=it.get("n", 1), gen=it["gen"],
             score=it["score"], vs=it.get("vs"), sports=(G[it["gen"]]["body"] == "sports") or None, flags=flags, titleStatus=status, found=FOUND, batch=BATCH, imgs=it["imgs"][:12])
    out.append({k: v for k, v in d.items() if v not in (None, [], "")})
json.dump(out, open(f"{OUT}/data/listings.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("written", len(out))
from collections import Counter
print(Counter(G[x["gen"]]["id"] for x in out).most_common(80))
