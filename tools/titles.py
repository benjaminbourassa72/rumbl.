"""Drop parts/non-car ads; build clean 'Year Make Model [cool trim]' titles + trim field."""
import json, re
L = json.load(open('data/listings.json')); G = {g['id']: g for g in json.load(open('data/gens.json'))}
DROP_T = r"for parts|parts only|\blights\b|rust repair|for trade|trade for|\bwanted\b|couple .{0,40}in stock|parting|engine only|motor only"
DROP_D = r"^\W*for parts|many parts sold|=+ ?sold ?=+|has been sold|couple .{0,40}in stock|in stock !!"
DISP = {"e90-330i":"","e82-128i":"128i","e46-m3":"M3","e39-540":"540i","f150-dentside":"F-150","f150-bullnose":"F-150","f150-87":"F-150","f150-92":"F-150",
 "bronco-1":"Bronco","bronco-2":"Bronco","bronco-3":"Bronco","bronco-4":"Bronco","bronco-5":"Bronco","lc70":"Land Cruiser 70","lc80":"Land Cruiser","lc100":"Land Cruiser",
 "lx450":"LX 450","4r-1":"4Runner","4r-2":"4Runner","4r-3":"4Runner","4r-4":"4Runner","gx470":"GX 470","fjc":"FJ Cruiser","miata-na":"MX-5 Miata","miata-nb":"MX-5 Miata",
 "miata-nc":"MX-5 Miata","s2000":"S2000","mr2-sw20":"MR2","boxster-986":"Boxster","boxster-987":"Boxster","350z":"350Z","rx7-fd":"RX-7","rx7-fc":"RX-7","rx8":"RX-8",
 "240sx":"240SX","ep3-sir":"Civic","csx-types":"CSX","fg2-si":"Civic","integra-dc2":"Integra","rsx-types":"RSX","tsx-cl9":"TSX","tl-types":"TL","prelude-5":"Prelude",
 "element":"Element","corolla-xrs":"Corolla","matrix-xrs":"Matrix","celica-7":"Celica","is300":"IS 300","sc300":"SC","supra-mk3":"Supra","supra-mk4":"Supra",
 "legacy-specb":"Legacy","forester-xt":"Forester","wrx-gd":"Impreza WRX","ms6":"Mazdaspeed6","ms3":"Mazdaspeed3","viggen":"9-3","saab900":"900","v70r":"V70",
 "volvo240":"240","w124":"E-Class","w210-wagon":"E-Class Wagon","allroad":"allroad","gti-mk5":"GTI","mini-r53":"Cooper S","fiero":"Fiero","chevy-ss":"SS","g8":"G8",
 "crownvic":"Crown Victoria","jeep-xj":"Cherokee","jeep-tj":"Wrangler","jeep-yj":"Wrangler","tacoma-1":"Tacoma","toyota-pickup":"Pickup","ranger-3":"Ranger",
 "xterra-1":"Xterra","defender":"Defender","westy":"Vanagon","delica":"Delica","kei":"","baja":"Baja","evo":"Lancer Evolution","skyline":"Skyline","e46-330":"","e36":"","e30":""}
# (regex, label, cool?) — first match wins within each group; cool ones go in the title
TRIMS = [(r"type ?-?r\b","Type R",1),(r"type ?-?s\b","Type-S",1),(r"type ?sh\b","Type SH",1),(r"gs-?r\b","GS-R",1),(r"\bsi-?r\b|\bsir\b","SiR",1),
 (r"spec ?\.?b\b","spec.B",1),(r"\bxrs\b","XRS",1),(r"viggen","Viggen",1),(r"sport ?cross","SportCross",1),(r"\bgt-?r\b","GT-R",1),(r"gts-?t\b","GTS-t",1),
 (r"\bsti\b","STI",1),(r"\bnismo\b","Nismo",1),(r"\brubicon\b","Rubicon",1),(r"pro-?4x","Pro-4X",1),(r"\bfx4\b","FX4",1),(r"lightning","Lightning",1),
 (r"eddie bauer","Eddie Bauer",1),(r"\bsvt\b","SVT",1),(r"\bzhp\b","ZHP",1),(r"mark levinson","Mark Levinson",1),(r"trail teams","Trail Teams",1),
 (r"westfalia|westy","Westfalia",1),(r"syncro","Syncro",1),(r"\bgxp\b","GXP",1),(r"police interceptor|\bp71\b","Police Interceptor",1),(r"\bjcw\b|john cooper works","JCW",1),
 (r"\btrd\b","TRD",1),(r"\bmr\b(?= edition| evo|$)","MR",1),(r"\bturbo\b(?! kit)","Turbo",1),(r"\bgt-?s\b","GT-S",1),(r"r32\b","R32",1),(r"\bclub\b","Club",1),
 (r"\bm[ -]?sport\b","M Sport",1),(r"\bevo(lution)? ?(ix|9)\b","IX",1),(r"\bevo(lution)? ?(viii|8)\b","VIII",1),(r"\bevo(lution)? ?(x|10)\b","X",1),
 (r"\b(90|110)\b","",0),(r"\blimited\b","Limited",0),(r"\bsr5\b","SR5",0),(r"\bxlt\b","XLT",0),(r"\blariat\b","Lariat",0),(r"\bsahara\b","Sahara",0),
 (r"\bsport\b","Sport",0),(r"\bgt\b","GT",0),(r"\bgs\b","GS",0),(r"\bgx\b","GX",0),(r"\bse\b","SE",0),(r"\bex\b","EX",0),(r"\blx\b","LX",0),(r"\btouring\b","Touring",0),
 (r"\bpremium\b","Premium",0),(r"\bbase\b","Base",0),(r"\bcustom\b","Custom",0),(r"\bxl\b","XL",0),(r"\bsx\b","SX",0)]
BRAND = {"Type R":"Honda Acura","Type-S":"Acura","Type SH":"Honda","GS-R":"Acura","SiR":"Honda","spec.B":"Subaru","XRS":"Toyota Pontiac","Viggen":"Saab",
 "SportCross":"Lexus","GT-R":"Nissan","GTS-t":"Nissan","STI":"Subaru","Nismo":"Nissan","Rubicon":"Jeep","Pro-4X":"Nissan","FX4":"Ford","Lightning":"Ford",
 "Eddie Bauer":"Ford","SVT":"Ford","ZHP":"BMW","Mark Levinson":"Lexus","Trail Teams":"Toyota","Westfalia":"Volkswagen","Syncro":"Volkswagen","GXP":"Pontiac",
 "Police Interceptor":"Ford","JCW":"MINI","TRD":"Toyota","M Sport":"BMW","R32":"Volkswagen Nissan","Club":"Mazda","GT-S":"Toyota Nissan"}
TURBO_OK = {"supra-mk3","supra-mk4","rx7-fc","rx7-fd","saab900","mr2-sw20","skyline","baja","legacy-specb","forester-xt","viggen","w124","delica","defender","lc70","lc80"}
COOL_GT = {"fiero","g8","legacy-specb","matrix-xrs","supra-mk3"}  # gens where plain 'GT' is the performance trim
def bmw_model(t):
    m = re.search(r"\b(m3|m5|[1-7][1-5]\d(?:xi|ci|is|es|e|i|d)?|[1-7]\d{2}ci)\b", t)
    if not m: return "3 Series"
    v = m.group(1).lower()
    return v.upper() if v.startswith("m") else (v[:-2] + "Ci" if v.endswith("ci") else v)
out = []; dropped = []
for l in L:
    t0 = l.get('orig') or l['title']; tl = t0.lower(); d = (l.get('desc') or '').lower()[:400]
    if re.search(DROP_T, tl) or re.search(DROP_D, d): dropped.append(t0); continue
    g = G[l['gen']]
    disp = DISP[g['id']] if g['id'] in DISP else re.sub(r"\s*\(.*?\)", "", g['name']).replace(g['make'] + ' ', '').split(' / ')[0].strip()
    hay = f"{l.get('model','')} {tl} {d[:160]}".lower()
    if g['make'] == 'BMW' and not disp: disp = bmw_model(hay)
    if g['id'] == 'kei':
        m = re.search(r"(carry|acty|hijet|sambar|minicab|jimny|cappuccino|beat|az-?1)", hay); disp = (m.group(1).title() if m else "Kei truck")
    if g['id'] in ('lc100','lc70','lc80') and re.search(r"lexus|lx ?470", hay): make, disp = "Lexus", "LX 470"
    else: make = g['make'] if g['make'] != 'Any' else (l.get('make') or '')
    tok = lambda rx, d: (lambda m: m.group(1) if m else d)(re.search(rx, hay))
    if g['id'] == 'chevy-obs':
        m = re.search(r"(silverado|sierra|suburban|tahoe|yukon|k1500|c1500|k2500|c2500)", hay); disp = m.group(1).title().replace('K1500','K1500') if m else 'C/K 1500'
        if re.search(r"\bgmc\b|sierra|yukon", hay): make = 'GMC'
    if g['id'] == 'camaro4':
        m = re.search(r"(trans ?am|firebird|camaro)", hay); disp = {'camaro':'Camaro','firebird':'Firebird'}.get(m.group(1), 'Firebird Trans Am') if m else 'Camaro'
        if m and m.group(1) != 'camaro': make = 'Pontiac'
    if g['id'] == 'gt86':
        m = re.search(r"(fr-?s|brz|gt86|\b86\b)", hay); k = m.group(1) if m else '86'
        make, disp = ('Scion', 'FR-S') if 'fr' in k else (('Subaru', 'BRZ') if k == 'brz' else ('Toyota', '86'))
    if g['id'] == 'solstice' and 'sky' in hay: make, disp = 'Saturn', 'Sky'
    if g['id'] == 'solstice' and 'sky' not in hay: disp = 'Solstice'
    if g['id'] == 'k5': disp = 'K5 Blazer' if 'jimmy' not in hay else 'Jimmy'
    if g['id'] == 'sd-73':
        m = re.search(r"\bf-?(250|350)\b|excursion", hay); disp = (f"F-{m.group(1)}" if m and m.group(1) else 'Excursion') if m else 'F-250'
    if g['id'] == 'ram-cummins':
        m = re.search(r"\b(2500|3500)\b", hay); disp = f"Ram {m.group(1)}" if m else 'Ram 2500'
    if g['id'] == 'w123':
        m = re.search(r"\b(300d|240d|300td|300cd|280e|230)\b", hay); disp = m.group(1).upper() if m else 'W123'
    if g['id'] == 'r129':
        m = re.search(r"\b(sl ?\d{3}|\d{3} ?sl)\b", hay); disp = m.group(1).upper().replace(' ','') if m else 'SL'
    if g['id'] in ('p964','p993','p996','p997'): disp = '911 ' + tok(r"(carrera ?4s|carrera ?s|carrera ?4|turbo|targa|gt3)", 'Carrera').title().replace('4S','4S')
    if g['id'] == 'focus-st': disp = 'Focus RS' if re.search(r"\brs\b", hay_t if False else f"{l.get('model','')} {tl}".lower()) else 'Focus ST'
    if g['id'] == 'g35': disp = 'G37' if re.search(r"g37|3\.7", hay) else 'G35'
    if g['id'] == 'p944':
        m = re.search(r"\b(924|944|968)\b", hay); disp = m.group(1) if m else '944'
    if g['id'] == 'w124':
        m = re.search(r"\b(300e|300d|300te|300ce|e320|e300|e420|e500|400e|500e)\b", hay); disp = m.group(1).upper() if m else disp
    if g['id'] == 'f150-dentside':
        m = re.search(r"\bf-?(100|150|250|350)\b", hay); disp = f"F-{m.group(1)}" if m else "F-Series"
    if g['id'] == 'sc300':
        m = re.search(r"sc ?(300|400)", hay); disp = f"SC {m.group(1)}" if m else "SC"
    if g['id'] == 'matrix-xrs' and 'vibe' in hay: make, disp = "Pontiac", "Vibe"
    if g['id'] == 'defender':
        m = re.search(r"\b(90|110|130)\b", hay); disp = f"Defender {m.group(1)}" if m else "Defender"
    if g['id'] == 'wrx-gd' and re.search(r"\bsti\b", hay): disp = "Impreza WRX"
    if g['id'] == 'v70r' and re.search(r"\bv70 ?r\b|\br\b", hay): disp = "V70 R"
    if g['id'] == 'gti-mk5' and 'r32' in hay: disp = "R32"
    if g['id'] == 'boxster-986' or g['id'] == 'boxster-987':
        if re.search(r"boxster ?s\b|\bs\b", hay): disp = "Boxster S"
    trims, cool = [], []
    hay_t = f"{l.get('model','')} {tl}".lower()
    for rx, lab, c in TRIMS:
        src = hay if c else hay_t
        if lab and re.search(rx, src) and lab not in trims and lab.lower() not in disp.lower():
            trims.append(lab)
            if lab in BRAND and make not in BRAND[lab].split(): trims.pop(); continue
            if lab == "Turbo" and g['id'] not in TURBO_OK: trims.pop(); continue
            if c or (lab == "GT" and g['id'] in COOL_GT): cool.append(lab)
    if g['id'] == 'evo': disp = "Lancer Evolution" + (" " + next((x for x in cool if x in ("VIII","IX","X")), "") if any(x in ("VIII","IX","X") for x in cool) else "")
    ct = [c for c in cool if any(re.search(rx, hay_t) for rx, lab, cc in TRIMS if lab == c)]
    if ct: cool = ct
    cool = [c for c in cool if c not in ("VIII","IX","X")][:2]
    if g['id'] == 'mini-r53': cool = [c for c in cool if c != "Turbo"]
    title = " ".join(x for x in [str(l['year']), make, disp] + cool if x)
    l['orig'] = t0; l['title'] = re.sub(r"\s+", " ", title).strip(); l['make'] = make
    if trims: l['trim'] = ", ".join(trims)
    else: l.pop('trim', None)
    out.append(l)
json.dump(out, open('data/listings.json', 'w'), ensure_ascii=False, separators=(",", ":"))
print('kept', len(out), 'dropped', len(dropped)); print('\n'.join('  - '+x for x in dropped))
import random; random.seed(3)
for l in random.sample(out, 30): print(f"{l['title']:<45} | trim: {l.get('trim','-'):<28} | was: {l['orig'][:55]}")
