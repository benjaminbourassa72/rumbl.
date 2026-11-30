"""Re-derive gen, flags, score, distance for listings.json (fixes without re-downloading)."""
import json, re, sys
gens = json.load(open('data/gens.json')); G = {g['id']: g for g in gens}
L = json.load(open('data/listings.json'))
NEG = r"\b(no|never|not|zero|without|nothing)\s+(been\s+)?(mod(ifi)?(cation)?s?|modded|modified|aftermarket)\b|un-?modified|non-?modified"
MOD_STRONG = r"\b(modified|modded|mods\b|lifted|lift kit|leveling kit|lowered|coilovers?|bagged|air ride|turbo kit|swapped|engine swap|swap\b|built motor|built engine|tuned|e85|stage ?[123]\b|straight ?pipe|catless|cat delete|wide ?body|stanced?|drift|track car|race car|\d{3,4} ?whp|big turbo|nitrous|cammed|roll cage|bbk)"
MOD_WEAK = r"\b(aftermarket|cold air intake|headers|cat-?back|spacers|body kit|spoiler added)"
STOCK = [r"\bstock\b", r"unmodified|unmolested|never (been )?modified|no mods|non-?modified", r"all original|\boriginal (paint|owner|condition|interior)", r"\bsurvivor\b",
         r"one owner|1 owner|single owner", r"no accidents?|accident[- ]free|clean carfax|clean history", r"garage kept|garaged",
         r"never winter|no winters|summer (only|driven)|rust[- ]free|no rust", r"service records|maintenance records|documented|records available"]
PROJECT = r"non.?running|not running|doesn'?t run|project car|\bproject\b|parts car|for parts|needs (engine|motor|transmission|work)"
PROV = {"QC":600,"BC":4300,"AB":3400,"MB":2100,"SK":2700,"NS":1800,"NB":1500,"NL":3000,"PE":1700}
def gen_for(make, model, title, year):
    hay = f"{make} {model} {title}".lower(); best = None
    for g in gens:
        if g["make"] != "Any" and g["make"].lower().split("-")[0] not in hay.replace("-", " ") and g["make"].lower() not in hay: continue
        if not (g["y"][0] <= year <= g["y"][1]) or not re.search(g["rx"], hay, re.I): continue
        if g.get("trim") and not re.search(g["trim"], title.lower(), re.I): continue
        if best is None or (g.get("trim") and not best.get("trim")): best = g
    return best
import datetime as dt
NOW = dt.datetime.now(dt.timezone.utc)
def kmy(l):
    if not l.get("km") or not l.get("year"): return None
    return l["km"] / max(1.0, 2026.9 - l["year"])
def value_adj(l):
    a = 0.0; k = kmy(l)
    if k is not None: a += 2.5 if k < 6000 else 1.5 if k < 10000 else -1.5 if k > 25000 else 0
    if l.get("vs"): a += 1.5 if l["vs"] < 0.85 else -1.0 if l["vs"] > 1.3 else 0
    p = l.get("price")
    if p: a += 1.5 if p < 12000 else 1.0 if p < 20000 else 0 if p < 30000 else -1.5 if p < 60000 else -6
    return a
def days_listed(l):
    try: return (NOW - dt.datetime.fromisoformat(l["posted"].replace("Z", "+00:00"))).days
    except Exception: return None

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
out = []
for l in L:
    g = gen_for(l["make"], l.get("model",""), l["title"] + " " + l.get("orig",""), l["year"])
    if not g: continue
    l["gen"] = g["id"]; l["make"] = g["make"] if g["make"] != "Any" else l["make"]
    t = re.sub(NEG, " ", (l["title"] + "\n" + l.get("desc","")).lower())
    full = (l["title"] + "\n" + l.get("desc","")).lower()
    mod = 3*len(re.findall(MOD_STRONG, t)) + len(re.findall(MOD_WEAK, t))
    if g["make"] == "MINI": mod = max(0, mod - 3*len(re.findall(r"supercharg", t)))
    stock = sum(1 for r in STOCK if re.search(r, full)); project = bool(re.search(PROJECT, full))
    l["flags"] = ["Modified"] if mod >= 3 else (["Stock / clean"] if stock >= 2 and mod <= 1 else [])
    if not l["flags"]: l.pop("flags")
    if project: l["titleStatus"] = "Project / non-running"
    else: l.pop("titleStatus", None)
    s = {"gem": 8, "icon": 5, "fun": 3}[g["tier"]] + min(stock,5)*1.2 - min(mod,12)*0.8 + (2 if l.get("trans")=="Manual" else 0) + (1 if l.get("n",1)>=6 else 0) - (4 if project else 0) - (1 if l.get("price") is None else 0)
    l["score"] = round(s + value_adj(l), 1)
    d = days_listed(l)
    if d is not None: l["days"] = d
    l["_g"] = (mod, stock, project)
    if l.get("distKm") is None and l.get("prov") in PROV: l["distKm"] = PROV[l["prov"]]
    a = l["source"].split(" + ")
    l["source"] = " + ".join(dict.fromkeys(a))
    l["body"] = pick_body(g, l.get("body"), l["title"] + " " + l.get("orig", ""))
    if g["body"] == "sports": l["sports"] = True
    else: l.pop("sports", None)
    out.append(l)
# Ripe: a clearly good example (clean signals + below-median km for its generation), listed 45+ days, priced 15%+ above similar cars
import statistics
KMED = {}
for gid in {l["gen"] for l in out}:
    ks = [l["km"] for l in out if l["gen"] == gid and l.get("km")]
    if len(ks) >= 4: KMED[gid] = statistics.median(ks)
for l in out:
    mod, stock, project = l.pop("_g"); d = l.get("days"); km = l.get("km")
    lowkm = km is not None and l["gen"] in KMED and km <= 0.8 * KMED[l["gen"]]
    good = mod == 0 and not project and stock >= 1 and (stock >= 3 or lowkm)
    if d is not None and d >= 45 and 1.15 <= (l.get("vs") or 0) <= 2.0 and good:
        l["flags"] = l.get("flags", []) + ["Ripe"]
json.dump(out, open('data/listings.json','w'), ensure_ascii=False, separators=(",", ":"))
from collections import Counter
print(len(out), Counter(f for l in out for f in l.get('flags',[])), Counter(l['gen'] for l in out)['lc70'], Counter(l['gen'] for l in out)['ep3-sir'])
for gid in ['tl-types','ep3-sir','lc70','e90-330i']:
    for l in [x for x in out if x['gen']==gid][:3]: print(gid,'|',l['title'][:50],'|',l.get('flags'),'|',l['score'])
