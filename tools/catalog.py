"""Build data/catalog.json: make -> model -> generations, for the watchlist form (AutoTrader-style pickers).
Run from the repo root: python3 -I tools/catalog.py"""
import json, re
G = json.load(open('data/gens.json'))
OVR = {'lc100': 'Land Cruiser', 'gti-mk5': 'GTI', 'gti-mk7': 'GTI', 'chevy-obs': 'C/K Pickup', 'ram-cummins': 'Ram 2500/3500',
       'srt4': 'Neon SRT-4', 'g35': 'G35 / G37', 'w123': 'W123 (240D/300D)', 'grand-national': 'Regal / Grand National',
       '4r-1': '4Runner', '4r-2': '4Runner', '4r-3': '4Runner', '4r-4': '4Runner', 'delsol': 'Civic del Sol', 'crx': 'CR-X',
       'evo': 'Lancer Evolution', 'specv': 'Sentra SE-R Spec V', 'cobalt-ss': 'Cobalt SS', 'focus-st': 'Focus ST / RS', 'fiesta-st': 'Fiesta ST',
       'w124': 'E-Class', 'w210-wagon': 'E-Class', 'ms3': 'Mazdaspeed3', 'ms6': 'Mazdaspeed6', 'msp': 'Mazdaspeed Protegé', 'viggen': '9-3 Viggen',
       'wrx-gd': 'Impreza WRX / STI', 'wrx-va': 'WRX / STI', 'legacy-specb': 'Legacy GT / spec.B', 'forester-xt': 'Forester XT',
       'sd-73': 'F-250 / F-350', 'k5': 'K5 Blazer', 'mini-r53': 'Cooper S', 'corolla-xrs': 'Corolla', 'matrix-xrs': 'Matrix XRS',
       'chevy-ss': 'SS', 'bronco-ii': 'Bronco II', 'protege5': 'Protegé5', 'mazda3-bk': 'Mazda3', 'mazda6-wagon': 'Mazda6', 'mazda5': 'Mazda5', 'pt-gt': 'PT Cruiser',
       'crz': 'CR-Z', 'nx': 'NX1600 / NX2000', 'fx': 'FX35 / FX45', 'mark8': 'Mark VIII', 'cl-types': 'CL', 'hhr-ss': 'HHR', 'r170': 'SLK', 'w201': '190E / 190D',
       'volvo-940': '740 / 940', 'golf-mk4': 'GTI', 'impreza-rs': 'Impreza 2.5RS', 'outback-xt': 'Outback XT', 'forester-sf': 'Forester', 'syclone': 'Syclone / Typhoon',
       'eurovan': 'EuroVan', 'beetle-classic': 'Beetle (classic)', 'datsun-z': '240Z / 260Z / 280Z', 'prado': 'Land Cruiser', '3000gt': '3000GT', 'lancer-ra': 'Lancer Ralliart',
       'focus-svt': 'Focus SVT', 'contour-svt': 'Contour SVT', 'abarth500': '500 Abarth', 'mini-r56': 'Cooper S', 'jetta-wagon': 'Jetta wagon', 'a4-avant': 'A4', 'e46-wagon': '3 Series', 'e91': '3 Series', 'e34': '5 Series', 'e39-528': '5 Series',
       'tbird-sc': 'Thunderbird', 'tbird-11': 'Thunderbird', 'taurus-sho': 'Taurus SHO', 'impala-ss': 'Impala SS', 'monte-ss': 'Monte Carlo SS', 'ion-rl': 'Ion Red Line', 'dakota-rt': 'Dakota R/T', 'caliber-srt4': 'Caliber SRT-4', '300c': '300C',
       'accord-v6': 'Accord V6', 'civic-si9': 'Civic', 'civic-si10': 'Civic', 's60r': 'S60 R', 'v50-t5': 'V50 T5', 'saab93-2': '9-3', 'ls400': 'LS 400', 'swift-gt': 'Swift GT', 'lincoln-ls': 'LS', 'rr-classic': 'Range Rover Classic', 'hardbody': 'Hardbody (D21)', 'e39-540': '5 Series', 'kei': 'Kei truck / van', 'toyota-pickup': 'Pickup (Hilux)', 'lc70': 'Land Cruiser', 'lc80': 'Land Cruiser'}
UP = {'tl', 'tsx', 'rsx', 'csx', 'gs', 'gx', 'is', 'lx', 'sc', 'tt', 'ss', 'svx', 'fj', 'sl', 'cts-v', 'gto', 'r32', 'c30', 'g8', 'xj'}
def pretty(s):
    out = []
    for w in s.split(' '):
        if w in UP or re.search(r'\d', w): out.append(w.upper() if not re.match(r'^\d[a-z]{4,}', w) else w[0] + w[1:].title())
        else: out.append(w.title())
    return ' '.join(out).replace('Mx-5', 'MX-5')
cat = {}
for g in G:
    make = g['make'] if g['make'] != 'Any' else 'Kei (any make)'
    model = OVR.get(g['id']) or pretty((g.get('at') or [None, g['name']])[1])
    m = cat.setdefault(make, {}).setdefault(model, [])
    m.append({'id': g['id'], 'name': g['name'], 'code': g.get('code', ''), 'y': g['y'], 'body': g['body'], 'bodies': g['bodies']})
out = [{'make': mk, 'models': [{'model': md, 'gens': sorted(v, key=lambda x: x['y'][0])} for md, v in sorted(ms.items())]} for mk, ms in sorted(cat.items())]
json.dump(out, open('data/catalog.json', 'w'), ensure_ascii=False, separators=(',', ':'))
for m in out: print(m['make'], '|', ', '.join(f"{x['model']}({len(x['gens'])})" for x in m['models']))
