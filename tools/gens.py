"""Generation knowledge base for Car Finder. Writes data/gens.json.
Specs are approximate (marked ≈); reliability/cost notes are summaries of owner/forum consensus.
Fields: id, make, rx (model regex vs make+model+title), y (year range), trim (regex the title must match, optional),
tier: gem (niche/undervalued, prioritized) | icon | fun, name, code, why, rare, spot, eng, hp, z60, fuel (L/100km),
rel (1-5), relNote, run (Low/Medium/High), ins (Low/Medium/High), check, forum (domain), media [(title,url)],
kq (Kijiji search phrases), at (AutoTrader make, model path), body"""
import json, sys

G = []
def g(**k): G.append(k)

# ---------------- BMW ----------------
g(id="e90-330i", make="BMW", rx=r"3 ?series|330", y=(2006,2006), trim=r"330", tier="gem", body="sedan",
  name="BMW 330i (E90, 2006 only)", code="E90",
  why="For one year only, North America got the E90 330i with the high-output N52: 255 hp from a naturally aspirated straight-six, a three-stage intake, and a 6-speed manual. In 2007 it was replaced by the softer 328i (230 hp) and the turbo 335i.",
  rare="One model year. Manual cars with the Sport Package are the ones enthusiasts hunt for.",
  spot="Check the trunk badge and VIN decode for 330i (not 325i). A 6-speed manual plus Sport Package (bolstered seats, 17-18in wheels) is the spec to buy.",
  eng="3.0L N52 inline-6 (high-output)", hp="255 hp", z60="≈6.0 s (manual)", fuel="≈10.5 L/100 km combined",
  rel=3, relNote="N52 is one of BMW's more durable modern engines. Expect a water pump/thermostat (electric) around 100-150k km, valve cover and oil filter housing gasket leaks.",
  run="Medium", ins="Medium", check="Oil leaks (VCG, OFHG), cooling system history, run-flat tires (many swapped), rust in rocker seams, sport seat bolster wear.",
  forum="e90post.com",
  media=[("The Autopian: the one-year-only 2006 330i","https://www.theautopian.com/for-one-year-only-bmw-sold-americans-a-naturally-aspirated-3-series-with-255-horsepower-and-a-beefed-up-manual-gearbox/"),
         ("Consumer Guide: 2006-11 3 Series used guide","https://consumerguide.com/used/2006-11-bmw-3-series/"),
         ("Auto123: 2006 BMW 325i road test (period)","https://www.auto123.com/en/news/2006-bmw-325i-road-test/55746/?page=2")],
  kq=["bmw 330i 2006","2006 bmw 330xi"], at=("bmw","3 series"))
g(id="e82-128i", make="BMW", rx=r"1 ?series|128", y=(2008,2013), trim=r"128", tier="gem", body="coupe",
  name="BMW 128i (E82/E88)", code="E82 / E88",
  why="A small, light, rear-drive BMW with the naturally aspirated N52 straight-six and an available 6-speed manual. It's widely called BMW's last NA inline-six car for North America, and it's overshadowed by the 135i, which keeps prices sane.",
  rare="Manual coupes are scarce. Most 128is were automatics or convertibles.",
  spot="Look for 6-speed manual, Sport Package, coupe (E82). Convertibles (E88) are more common.",
  eng="3.0L N52/N51 inline-6", hp="230 hp", z60="≈6.1 s (manual)", fuel="≈10 L/100 km combined",
  rel=4, relNote="Simpler than the turbo 135i. Typical N52 leaks and the electric water pump are the main costs.",
  run="Medium", ins="Medium", check="Water pump/thermostat, oil filter housing gasket, valve cover, Bluetooth module quirks, convertible top function.",
  forum="1addicts.com",
  media=[("MotorBiscuit: E82/E88 1 Series buying guide","https://www.motorbiscuit.com/e82-e88-bmw-1-series-buying-guide-classic-bmw-modern-wrapper"),
         ("Bimmerlife: the unicorn 128i","https://bimmerlife.com/2020/11/28/the-unicorn-128i/"),
         ("1Addicts: ultimate 1 Series buyer's guide (forum)","https://www.1addicts.com/forums/showthread.php?p=20276857")],
  kq=["bmw 128i manual","bmw 128i"], at=("bmw","1 series"))
g(id="e46-330", make="BMW", rx=r"3 ?series|330", y=(2001,2006), trim=r"330", tier="gem", body="sedan",
  name="BMW 330i / 330Ci (E46)", code="E46",
  why="Many people think the E46 is the best-balanced modern 3 Series: hydraulic steering, the silky M54 3.0 straight-six, and a choice of sedan, coupe or wagon. The 2003-06 ZHP Performance Package is the collector spec in the US.",
  rare="Clean, rust-free, manual 330s are getting hard to find, and stock ones even more so.",
  spot="Look for the 330 badge, a 5- or 6-speed manual (6MT with ZHP), and Sport Package seats and wheels.",
  eng="3.0L M54 inline-6", hp="225 hp (235 hp ZHP)", z60="≈6.3 s (manual)", fuel="≈11 L/100 km combined",
  rel=3, relNote="The cooling system (plastic expansion tank, water pump) is the classic weak spot. Subframe cracks on coupes, VANOS seals and oil leaks are common but well documented.",
  run="Medium", ins="Medium", check="Cooling system refresh records, rear subframe mounts (esp. coupes), window regulators, rust on jacking points, CCV valve.",
  forum="e46fanatics.com", media=[], kq=["bmw 330i e46","bmw 330ci manual","e46 330"], at=("bmw","3 series"))
g(id="e46-m3", make="BMW", rx=r"m3", y=(2001,2006), trim=r"\bm3\b", tier="icon", body="coupe",
  name="BMW M3 (E46)", code="E46 M3",
  why="The S54 straight-six revs to 8,000 rpm and makes 333 hp. It's one of the best-sounding six-cylinders ever made, and it's quickly becoming a blue-chip modern classic.",
  rare="Stock, manual, documented examples now trade at collector money.",
  spot="Look for a 6-speed manual (not SMG), and records of rod bearing service and the rear subframe reinforcement.",
  eng="3.2L S54 inline-6", hp="333 hp", z60="≈4.8 s", fuel="≈13 L/100 km combined",
  rel=3, relNote="Rod bearings, VANOS, and rear subframe cracking are known issues. Budget for preventive maintenance.",
  run="High", ins="High", check="Rod bearing replacement receipts, subframe reinforcement, VANOS, SMG vs manual, accident history.",
  forum="m3forum.net", media=[], kq=["bmw m3 e46"], at=("bmw","m3"))
g(id="e39-540", make="BMW", rx=r"5 ?series|540", y=(1997,2003), trim=r"540", tier="gem", body="sedan",
  name="BMW 540i 6-speed (E39)", code="E39",
  why="It's the E39 M5's quieter sibling: a 4.4L V8, rear drive and, rarely, a 6-speed manual. Many reviewers call it the best sport sedan of its era.",
  rare="540i 6-speeds were a small fraction of production. Most were automatics.",
  spot="Look for the 540 badge, a 6-speed manual, and the M-Sport package (2001-03).",
  eng="4.4L M62 V8", hp="282-290 hp", z60="≈6.0 s (manual)", fuel="≈14 L/100 km combined",
  rel=3, relNote="Timing chain guides on early M62 engines, cooling system, and suspension bushings are known costs.",
  run="High", ins="Medium", check="Timing guide noise at startup, valve stem seals (smoke), cooling system, front control arm bushings.",
  forum="bimmerforums.com", media=[], kq=["bmw 540i manual","bmw 540i"], at=("bmw","5 series"))
g(id="e36", make="BMW", rx=r"3 ?series|318|323|325|328|m3|e36", y=(1992,1999), tier="icon", body="coupe",
  name="BMW 3 Series (E36)", code="E36",
  why="Affordable rear-drive straight-six BMW. The E36 328i and M3 are cheap ways into classic BMW driving, and clean stock cars are now rare.",
  rare="Most have been tracked, drifted or modified. Unmolested ones are increasingly prized.",
  spot="The 328i/325i six-cylinders are the ones to want over the 318i four. A manual Sport Package (Is) is the best spec.",
  eng="2.5-2.8L M50/M52 inline-6", hp="189-240 hp", z60="≈6.5-7.5 s", fuel="≈11 L/100 km combined",
  rel=3, relNote="Cooling system and suspension bushings need refreshing. Otherwise simple and DIY-friendly.",
  run="Low", ins="Medium", check="Cooling system, rear shock mounts, subframe, rust in rear wheel arches, prior modifications.",
  forum="bimmerforums.com", media=[], kq=["bmw e36","bmw 328i e36"], at=("bmw","3 series"))
g(id="e30", make="BMW", rx=r"3 ?series|318|325|e30|m3", y=(1984,1993), tier="icon", body="coupe",
  name="BMW 3 Series (E30)", code="E30",
  why="The 3 Series that made the legend. It's light, analog, and has a rev-happy straight-six in the 325i. Values have climbed steadily for a decade.",
  rare="Clean rust-free 325i/is manuals are now true collector cars.",
  spot="325i/325is with a 5-speed manual is the spec. Check for a rust-free shell first.",
  eng="2.5L M20 inline-6 (325i)", hp="168 hp", z60="≈8 s", fuel="≈10 L/100 km combined",
  rel=3, relNote="Simple, but old. Rust, the timing belt (M20 must be done on schedule) and cooling are the big items.",
  run="Medium", ins="Low", check="Rust (rockers, rear arches, floors), timing belt records, cooling, interior condition.",
  forum="r3vlimited.com", media=[], kq=["bmw e30","bmw 325i 1989"], at=("bmw","3 series"))

# ---------------- Ford trucks / Bronco ----------------
fordrel = "Simple, old-school body-on-frame. Rust is the enemy, and parts are cheap and everywhere."
g(id="f150-dentside", make="Ford", rx=r"f-?1[05]0|f-?250|f-?series|ford truck|dentside", y=(1973,1979), tier="icon", body="truck",
  name="Ford F-Series 'Dentside' (6th gen)", code="1973-79",
  why="The 'dentside' (named for the body-side crease) is a top-tier classic pickup. The F-150 was introduced in 1975 within this generation.",
  rare="Rust took most of them. Original, rust-free trucks are prized.",
  spot="Ranger/Lariat trims, 4x4 (Highboy 1973-77) and 'Custom' are all desirable. The 351M/400/460 V8s are common.",
  eng="300 I6, 302/351/400/460 V8", hp="≈115-220 hp", z60="≈11-14 s", fuel="≈18-22 L/100 km",
  rel=3, relNote=fordrel, run="Medium", ins="Low",
  check="Cab corners, floors, rocker panels, frame rust, original drivetrain vs swapped.", forum="fordificationclub.com",
  media=[], kq=["1977 ford f150","dentside ford","1979 ford f100","1978 ford f150"], at=("ford","f-150"))
g(id="f150-bullnose", make="Ford", rx=r"f-?1[05]0|f-?250|f-?series|bullnose", y=(1980,1986), tier="icon", body="truck",
  name="Ford F-150 'Bullnose' (7th gen)", code="1980-86",
  why="Boxy early-80s Ford with the chunky 'bullnose' grille emblem (1982-86). Honest and simple, and it's become a Radwood favourite.",
  rare="Far fewer survive than were built. Clean ones are uncommon in Ontario.",
  spot="The 300 straight-six with a manual is unkillable. XLT Lariat trims have nicer interiors.",
  eng="300 I6, 302/351 V8", hp="≈110-150 hp", z60="≈12-14 s", fuel="≈17-20 L/100 km",
  rel=3, relNote=fordrel, run="Low", ins="Low",
  check="Cab corners, rear wheel arches, frame, carburetor vs fuel-injected (1985+ 5.0 EFI).", forum="fordificationclub.com",
  media=[], kq=["1984 ford f150","1985 ford f150","bullnose ford"], at=("ford","f-150"))
g(id="f150-87", make="Ford", rx=r"f-?1[05]0|f-?250|f-?series|obs", y=(1987,1991), tier="icon", body="truck",
  name="Ford F-150 (8th gen, 'OBS')", code="1987-91",
  why="The first of the 'OBS' (old body style) era with fuel injection across the board. The 4.9L straight-six is one of the toughest engines Ford ever made.",
  rare="Stock, low-km examples are getting collectible.",
  spot="Look for the 4.9 I6 or 5.0/5.8 V8, an XLT Lariat, and 4x4.",
  eng="4.9L I6, 5.0/5.8L V8", hp="≈145-210 hp", z60="≈10-12 s", fuel="≈15-18 L/100 km",
  rel=4, relNote=fordrel, run="Low", ins="Low", check="Rust (cab corners, bed), E4OD transmission health if auto, frame.",
  forum="ford-trucks.com", media=[], kq=["1989 ford f150","1990 ford f150","obs ford"], at=("ford","f-150"))
g(id="f150-92", make="Ford", rx=r"f-?1[05]0|f-?250|f-?series|obs", y=(1992,1996), tier="icon", body="truck",
  name="Ford F-150 (9th gen, 'OBS')", code="1992-96",
  why="The classic 'OBS' F-150 with the aero front end. It's peak 90s Ford truck, and the SVT Lightning (1993-95) was built on it.",
  rare="Clean, unmodified OBS trucks have doubled in value in recent years.",
  spot="Eddie Bauer, XLT and Flareside trims, plus the Lightning. Manuals (M5OD) are a bonus.",
  eng="4.9L I6, 5.0/5.8L V8", hp="≈145-240 hp", z60="≈9-11 s", fuel="≈15-18 L/100 km",
  rel=4, relNote=fordrel, run="Low", ins="Low", check="Rust (cab corners, rockers, bed), transmission, 4x4 hubs.",
  forum="ford-trucks.com", media=[], kq=["1994 ford f150","1995 ford f150","1996 ford f150"], at=("ford","f-150"))
g(id="bronco-1", make="Ford", rx=r"bronco", y=(1966,1977), tier="icon", body="suv",
  name="Ford Bronco (1st gen, 'early Bronco')", code="1966-77",
  why="The original small Bronco. It's iconic and a true collector car, and it inspired the 2021 revival.",
  rare="Restored examples are pricey, and original ones are rare finds.", spot="Original 302 V8, 3-speed manual or C4 auto.",
  eng="170/200 I6, 289/302 V8", hp="≈105-205 hp", z60="≈12 s", fuel="≈18 L/100 km",
  rel=3, relNote=fordrel, run="Medium", ins="Medium", check="Rust everywhere, frame, originality vs restomod.",
  forum="classicbroncos.com", media=[], kq=["1975 ford bronco","early bronco","1977 ford bronco"], at=("ford","bronco"))
g(id="bronco-2", make="Ford", rx=r"bronco", y=(1978,1979), tier="gem", body="suv",
  name="Ford Bronco (2nd gen, 1978-79)", code="1978-79",
  why="A two-year-only full-size Bronco built on the F-150 dentside platform, with a removable top and big V8s. It's the rarest and most desirable of the 'big Broncos'.",
  rare="Only two model years. Prices are climbing fast.", spot="Look for the 400 V8 and Ranger XLT trim.",
  eng="351M/400 V8", hp="≈156-158 hp", z60="≈12 s", fuel="≈20+ L/100 km",
  rel=3, relNote=fordrel, run="Medium", ins="Medium", check="Rust (rear quarters, tailgate), top seals, originality.",
  forum="fullsizebronco.com", media=[], kq=["1978 ford bronco","1979 ford bronco"], at=("ford","bronco"))
g(id="bronco-3", make="Ford", rx=r"bronco(?! ?ii)", y=(1980,1986), tier="fun", body="suv",
  name="Ford Bronco (3rd gen)", code="1980-86",
  why="The bullnose-era Bronco: lighter, with a removable fibreglass top, and much cheaper than the 1978-79 trucks.",
  rare="Uncommon in clean condition.", spot="Look for the 300 I6 manual or 302/351 V8, and the Eddie Bauer trim.",
  eng="300 I6, 302/351 V8", hp="≈120-210 hp", z60="≈12 s", fuel="≈18 L/100 km",
  rel=3, relNote=fordrel, run="Low", ins="Low", check="Rust, top leaks, frame.", forum="fullsizebronco.com",
  media=[], kq=["1985 ford bronco","1984 ford bronco"], at=("ford","bronco"))
g(id="bronco-4", make="Ford", rx=r"bronco(?! ?ii)", y=(1987,1991), tier="fun", body="suv",
  name="Ford Bronco (4th gen)", code="1987-91",
  why="Fuel-injected, square-headlight Bronco with a removable top. A sweet spot of 80s style and usability.",
  rare="Clean examples are uncommon.", spot="Eddie Bauer, the 5.0/5.8 V8 and a manual are pluses.",
  eng="4.9 I6, 5.0/5.8 V8", hp="≈145-210 hp", z60="≈11 s", fuel="≈17 L/100 km",
  rel=3, relNote=fordrel, run="Low", ins="Low", check="Rust, top leaks, E4OD trans.", forum="fullsizebronco.com",
  media=[], kq=["1989 ford bronco","eddie bauer bronco"], at=("ford","bronco"))
g(id="bronco-5", make="Ford", rx=r"bronco(?! ?ii)", y=(1992,1996), tier="icon", body="suv",
  name="Ford Bronco (5th gen, 'OBS')", code="1992-96",
  why="The last full-size Bronco: OBS styling and a removable top, made famous in pop culture. Values have surged.",
  rare="Stock low-km ones fetch big money.", spot="Eddie Bauer and XLT Sport trims, 5.0/5.8 V8.",
  eng="4.9 I6, 5.0/5.8 V8", hp="≈145-210 hp", z60="≈10.5 s", fuel="≈17 L/100 km",
  rel=3, relNote=fordrel, run="Low", ins="Medium", check="Rust (rear quarters, tailgate), top, transmission.",
  forum="fullsizebronco.com", media=[], kq=["1994 ford bronco","1995 ford bronco","1996 ford bronco"], at=("ford","bronco"))

# ---------------- Toyota/Lexus 4x4 ----------------
yota = "Toyota's 4x4s from this era are famous for running forever with basic care."
g(id="lc70", make="Toyota", rx=r"land ?cruiser|lc70|bj7|hzj7|fj7", y=(1984,2007), trim=r"\b(bj|hzj|fzj|lj|hj|grj|vdj)7\d|70 ?series|troop", tier="icon", body="suv",
  name="Toyota Land Cruiser 70 Series (import)", code="70 Series",
  why="Toyota's go-anywhere work-truck Land Cruiser, never sold new in North America. It can be imported to Canada once it's 15 years old.",
  rare="Imported in small numbers. Diesel manuals are the dream spec.", spot="BJ/HZJ diesel, 5-speed manual, solid axles.",
  eng="3.4-4.2L diesel I4/I6", hp="≈90-130 hp", z60="Slow (≈18 s+)", fuel="≈11-13 L/100 km",
  rel=5, relNote=yota, run="Medium", ins="Medium", check="Import paperwork, frame rust, RHD/LHD, diesel smoke.",
  forum="ih8mud.com", media=[], kq=["land cruiser bj70","land cruiser 70","hzj70"], at=("toyota","land cruiser"))
g(id="lc80", make="Toyota", rx=r"land ?cruiser|fzj80|hdj81|80 series", y=(1990,1997), trim=r"8[01]|land ?cruiser", tier="icon", body="suv",
  name="Toyota Land Cruiser 80 Series", code="FZJ80 / HDJ81",
  why="Many people consider the 80 the best Land Cruiser ever, with solid axles, optional factory lockers and tank-like build. JDM diesel HDJ81s are imported to Canada.",
  rare="Locker-equipped and diesel imports are especially sought-after.", spot="Factory front/rear lockers, 1FZ-FE (1993-97), and HDJ81 diesel imports.",
  eng="4.5L 1FZ-FE I6 / 4.2L 1HD-T diesel", hp="≈212 hp (1FZ)", z60="≈12 s", fuel="≈16-18 L/100 km",
  rel=5, relNote="Head gasket on high-km 1FZ engines and birfield service are the main known items. Otherwise legendary.",
  run="Medium", ins="Medium", check="Frame rust, head gasket, lockers working, import history.", forum="ih8mud.com",
  media=[], kq=["land cruiser 80","fzj80","hdj81"], at=("toyota","land cruiser"))
g(id="lc100", make="Toyota", rx=r"land ?cruiser|lx ?470|100 series", y=(1998,2007), tier="icon", body="suv",
  name="Toyota Land Cruiser 100 / Lexus LX 470", code="J100",
  why="A smooth 2UZ V8 with 'drives to 500,000 km' reputation. The Lexus LX 470 is the same truck with nicer leather and AHC suspension, and it's often cheaper.",
  rare="Clean ones are getting snapped up by overlanders.", spot="LX 470 = Land Cruiser + AHC height control. The 2003+ 5-speed auto is better.",
  eng="4.7L 2UZ-FE V8", hp="≈230-275 hp", z60="≈9.5 s", fuel="≈17 L/100 km",
  rel=5, relNote="Timing belt (every ≈145k km), AHC suspension spheres and frame rust are the main items.",
  run="Medium", ins="Medium", check="Timing belt records, AHC function, frame rust, rear heater lines.", forum="ih8mud.com",
  media=[], kq=["lexus lx470","land cruiser 100"], at=("lexus","lx"))
g(id="lx450", make="Lexus", rx=r"lx ?450|lx", y=(1996,1997), tier="gem", body="suv",
  name="Lexus LX 450", code="FZJ80",
  why="A two-year-only Lexus version of the legendary 80-series Land Cruiser, often with factory lockers. It's one of the most undervalued 'secret Land Cruisers'.",
  rare="Two model years.", spot="Look for factory lockers.",
  eng="4.5L 1FZ-FE I6", hp="212 hp", z60="≈12 s", fuel="≈17 L/100 km",
  rel=5, relNote="Same as the 80 Series: head gasket at high km.", run="Medium", ins="Medium", check="Frame rust, head gasket.",
  forum="ih8mud.com", media=[], kq=["lexus lx450"], at=("lexus","lx"))
g(id="4r-1", make="Toyota", rx=r"4 ?runner", y=(1984,1989), tier="icon", body="suv",
  name="Toyota 4Runner (1st gen)", code="N60",
  why="Basically a Hilux pickup with a removable fibreglass top. It's simple, light and indestructible, and a true cult classic.",
  rare="Rust-free survivors are rare in Ontario.", spot="Look for the 22R-E 4-cylinder with a 5-speed manual.",
  eng="2.4L 22R/22R-E I4, 3.0 V6 (1988+)", hp="≈96-150 hp", z60="≈14 s", fuel="≈13 L/100 km",
  rel=5, relNote=yota, run="Low", ins="Low", check="Frame rust, rocker rust, 3.0 V6 head gaskets.", forum="yotatech.com",
  media=[], kq=["1987 toyota 4runner","1985 toyota 4runner"], at=("toyota","4runner"))
g(id="4r-2", make="Toyota", rx=r"4 ?runner", y=(1990,1995), tier="fun", body="suv",
  name="Toyota 4Runner (2nd gen)", code="N120/N130",
  why="Square, honest 90s Toyota 4x4 with a power-retracting rear window. Cheap and lovable.",
  rare="Most have rusted away in Canada.", spot="22R-E manual for reliability; the 3.0 V6 is weaker.",
  eng="2.4L I4 / 3.0L V6", hp="≈116-150 hp", z60="≈13 s", fuel="≈14 L/100 km",
  rel=4, relNote="The 3VZ-E V6 head gasket is the known issue.", run="Low", ins="Low", check="Frame rust, head gasket.",
  forum="yotatech.com", media=[], kq=["1993 toyota 4runner","1995 toyota 4runner"], at=("toyota","4runner"))
g(id="4r-3", make="Toyota", rx=r"4 ?runner", y=(1996,2002), tier="gem", body="suv",
  name="Toyota 4Runner (3rd gen)", code="N180",
  why="Often called the best 4Runner: Tacoma-based, with the bulletproof 5VZ-FE V6, and an available rear locker and manual in some markets. It's the overlander's favourite.",
  rare="Clean, stock, rust-free ones are getting harder to find each year.", spot="Limited / SR5, factory rear e-locker, 5VZ-FE V6.",
  eng="3.4L 5VZ-FE V6", hp="183 hp", z60="≈10 s", fuel="≈14 L/100 km",
  rel=5, relNote="Lower ball joints (replace preventively), frame rust and the 'pink milkshake' radiator issue on autos.",
  run="Low", ins="Low", check="Lower ball joints, frame rust, radiator/trans cooler, timing belt.", forum="t4rforum.com",
  media=[], kq=["toyota 4runner 1999","toyota 4runner 2001","4runner 3rd gen"], at=("toyota","4runner"))
g(id="4r-4", make="Toyota", rx=r"4 ?runner", y=(2003,2009), tier="fun", body="suv",
  name="Toyota 4Runner (4th gen)", code="N210",
  why="The only 4Runner offered with a V8 (2UZ-FE, 2003-09). It's comfortable, capable, and cheap for what it is.",
  rare="V8 Limiteds are the ones to find.", spot="Check the 4.7 V8 badge. Full-time 4WD on V8s.",
  eng="4.0L V6 / 4.7L V8", hp="≈245-270 hp", z60="≈8.5 s", fuel="≈15 L/100 km",
  rel=4, relNote="Frame rust, V6 head gaskets on early cars, and the dash cracks.", run="Medium", ins="Low",
  check="Frame rust, V8 timing belt, rear diff/axle seals.", forum="t4rforum.com", media=[], kq=["toyota 4runner v8","toyota 4runner 2006"], at=("toyota","4runner"))
g(id="gx470", make="Lexus", rx=r"gx", y=(2003,2009), tier="gem", body="suv",
  name="Lexus GX 470", code="J120",
  why="A Land Cruiser Prado in a Lexus suit: a full frame, the 2UZ V8 and low-range 4WD. It's one of the best used overland bargains, and prices are rising.",
  rare="Mark Levinson and KDSS-equipped trucks are the nicest.", spot="Mark Levinson audio, rear air suspension (often converted).",
  eng="4.7L 2UZ-FE V8", hp="235-263 hp", z60="≈8.5 s", fuel="≈16 L/100 km",
  rel=5, relNote="Timing belt every ≈145k km, rear air bags, cracked dash and exhaust manifold studs.",
  run="Medium", ins="Low", check="Timing belt, air suspension, frame rust, dash cracks.", forum="clublexus.com",
  media=[], kq=["lexus gx470","lexus gx 470"], at=("lexus","gx"))
g(id="fjc", make="Toyota", rx=r"fj ?cruiser", y=(2007,2014), tier="fun", body="suv",
  name="Toyota FJ Cruiser", code="GSJ15",
  why="A retro FJ40 tribute on Prado bones, with suicide doors. A 6-speed manual with full-time 4WD was offered in Canada.",
  rare="6-speed manuals and Trail Teams editions are the most collectible.", spot="6-speed manual, Trail Teams Special Edition.",
  eng="4.0L 1GR-FE V6", hp="239-260 hp", z60="≈8 s", fuel="≈14 L/100 km",
  rel=5, relNote="Inner fender buckling on hard-used trucks, rear door water leaks.", run="Low", ins="Low",
  check="Inner fender wrinkles, frame rust, off-road abuse.", forum="fjcruiserforums.com", media=[], kq=["toyota fj cruiser"], at=("toyota","fj cruiser"))

# ---------------- Small sports cars ----------------
g(id="miata-na", make="Mazda", rx=r"mx-?5|miata", y=(1990,1997), tier="icon", body="sports",
  name="Mazda MX-5 Miata (NA)", code="NA",
  why="The pop-up headlight original. Light, simple, and widely seen as the purest small roadster of the modern era.",
  rare="Stock, rust-free cars are getting scarce as many get modified.", spot="1994-97 1.8L is quicker. Look for the Limited/M editions and a factory hardtop.",
  eng="1.6 / 1.8L I4", hp="116-133 hp", z60="≈8.5-9 s", fuel="≈8.5 L/100 km",
  rel=5, relNote="Crank 'short nose' on early 1990-91 1.6s, rust at rocker sills, soft top wear.",
  run="Low", ins="Low", check="Rocker/sill rust, top condition, clutch, short-nose crank (early 1.6).", forum="miata.net",
  media=[], kq=["mazda miata 1990","mazda miata 1994","mazda miata na"], at=("mazda","mx-5"))
g(id="miata-nb", make="Mazda", rx=r"mx-?5|miata", y=(1999,2005), tier="fun", body="sports",
  name="Mazda MX-5 Miata (NB)", code="NB",
  why="Stiffer and quicker than the NA, still light and simple. The 2004-05 Mazdaspeed Miata was turbocharged from the factory.",
  rare="Mazdaspeed and 10th Anniversary editions are the rare ones.", spot="Mazdaspeed (2004-05), 6-speed, Sport package with Torsen LSD.",
  eng="1.8L I4", hp="140-142 hp (178 hp MSM)", z60="≈7.5-8 s", fuel="≈8.5 L/100 km",
  rel=5, relNote="Rear frame rail rust is the big NB killer. Otherwise very durable.", run="Low", ins="Low",
  check="Rear frame rails and rockers, top, clutch.", forum="miata.net", media=[], kq=["mazda miata 2001","mazda mx5 nb"], at=("mazda","mx-5"))
g(id="miata-nc", make="Mazda", rx=r"mx-?5|miata", y=(2006,2015), tier="fun", body="sports",
  name="Mazda MX-5 Miata (NC)", code="NC",
  why="The comfiest Miata: more power, and an available power-retractable hard top (PRHT). Currently the best-value Miata to buy.",
  rare="Club/PRHT 6-speeds with low km are nice finds.", spot="6-speed manual GS/GT/Club, PRHT.",
  eng="2.0L MZR I4", hp="158-167 hp", z60="≈7 s", fuel="≈8.8 L/100 km",
  rel=5, relNote="Coolant expansion tank cracks, otherwise very reliable.", run="Low", ins="Low",
  check="Coolant tank, rust at rear arches, PRHT function.", forum="miata.net", media=[], kq=["mazda mx5 nc","mazda miata 2008"], at=("mazda","mx-5"))
g(id="s2000", make="Honda", rx=r"s ?2000", y=(2000,2009), tier="icon", body="sports",
  name="Honda S2000", code="AP1 / AP2",
  why="A 9,000-rpm VTEC four-cylinder, perfect balance and a manual only. It's become a modern blue-chip collector car.",
  rare="Stock, low-km cars sell at collector prices.", spot="AP1 (2000-03) revs to 9k, AP2 (2004-09) has more torque. CR (2008-09) is the rarest.",
  eng="2.0 / 2.2L F20C/F22C I4", hp="237-240 hp", z60="≈5.5 s", fuel="≈10 L/100 km",
  rel=5, relNote="Very reliable. Check for over-revs (ECU log), soft top and cracked windows.", run="Medium", ins="High",
  check="Over-rev report, accident history, soft top, modifications.", forum="s2ki.com", media=[], kq=["honda s2000"], at=("honda","s2000"))
g(id="mr2-sw20", make="Toyota", rx=r"mr ?2", y=(1991,1995), tier="icon", body="sports",
  name="Toyota MR2 (SW20)", code="SW20",
  why="The 'baby Ferrari': mid-engined, with a T-top option, and a turbo (3S-GTE) in the GT.",
  rare="Stock turbo cars are rare. Most got modified.", spot="Turbo (GT), T-tops, later Rev 2+ suspension.",
  eng="2.2L I4 / 2.0L turbo I4", hp="135-200 hp", z60="≈6.1 s (turbo)", fuel="≈10 L/100 km",
  rel=4, relNote="Durable if maintained. Snap-oversteer reputation on early cars.", run="Medium", ins="Medium",
  check="Rust, T-top leaks, turbo health, mods.", forum="mr2oc.com", media=[], kq=["toyota mr2"], at=("toyota","mr2"))
g(id="boxster-986", make="Porsche", rx=r"boxster|boxter", y=(1997,2004), tier="gem", body="sports",
  name="Porsche Boxster (986)", code="986",
  why="A mid-engine Porsche with a flat-six for the price of a used Civic. A well-sorted example is one of the great driving bargains.",
  rare="Boxster S 6-speeds (2000+) with an IMS bearing upgrade are the ones to buy.", spot="Boxster S, 6-speed, IMS bearing retrofit receipts.",
  eng="2.5-3.2L flat-6", hp="201-258 hp", z60="≈5.5-6.5 s", fuel="≈10.5 L/100 km",
  rel=3, relNote="IMS bearing and rear main seal are the famous risks. Budget for coolant tank and AOS.",
  run="High", ins="Medium", check="IMS bearing upgrade, RMS leak, coolant tank, top, over-rev report.", forum="planet-9.com",
  media=[], kq=["porsche boxster 2003","porsche boxster s"], at=("porsche","boxster"))
g(id="boxster-987", make="Porsche", rx=r"boxster|boxter", y=(2005,2012), tier="fun", body="sports",
  name="Porsche Boxster (987)", code="987",
  why="A nicer interior and more power than the 986. The 2009+ 987.2 drops the IMS bearing issue entirely.",
  rare="987.2 S manuals are the sweet spot.", spot="2009+ (987.2) has the DFI engine with no IMS bearing.",
  eng="2.7-3.4L flat-6", hp="240-310 hp", z60="≈5-6 s", fuel="≈10 L/100 km",
  rel=4, relNote="987.1 still has the IMS bearing. 987.2 is much more robust.", run="High", ins="Medium",
  check="IMS (987.1), bore scoring (S), coolant lines.", forum="planet-9.com", media=[], kq=["porsche boxster 2009"], at=("porsche","boxster"))
g(id="350z", make="Nissan", rx=r"350 ?z", y=(2003,2009), tier="fun", body="coupe",
  name="Nissan 350Z", code="Z33",
  why="A cheap V6 rear-drive coupe with a 6-speed manual. A genuine sports car for little money.",
  rare="Stock manual cars are getting scarce. 35th Anniversary and Nismo are rare.", spot="6-speed manual, Track/Grand Touring, HR engine (2007-08).",
  eng="3.5L VQ35DE/HR V6", hp="287-306 hp", z60="≈5.4 s", fuel="≈12 L/100 km",
  rel=4, relNote="Early DE engines burn oil, window motors fail. Otherwise solid.", run="Medium", ins="High",
  check="Oil consumption, clutch/slave cylinder, drift/mod abuse.", forum="my350z.com", media=[], kq=["nissan 350z"], at=("nissan","350z"))
g(id="rx7-fd", make="Mazda", rx=r"rx-?7", y=(1993,2002), tier="icon", body="coupe",
  name="Mazda RX-7 (FD)", code="FD3S",
  why="A sequential twin-turbo rotary in one of the most beautiful Japanese shapes ever. It's a collector icon.",
  rare="Clean stock FDs are blue-chip.", spot="Stock twin-turbo system, R1/R2 editions.",
  eng="1.3L 13B-REW twin-turbo rotary", hp="255 hp", z60="≈5 s", fuel="≈14 L/100 km",
  rel=2, relNote="Rotary apex seals and the twin-turbo plumbing need specialist care.", run="High", ins="High",
  check="Compression test, cooling, turbo function.", forum="rx7club.com", media=[], kq=["mazda rx7 fd","rx-7 1993"], at=("mazda","rx-7"))
g(id="rx7-fc", make="Mazda", rx=r"rx-?7", y=(1986,1992), tier="gem", body="coupe",
  name="Mazda RX-7 (FC)", code="FC3S",
  why="The 80s rotary RX-7, offered as a turbo or a rare convertible. It's much cheaper than the FD.",
  rare="Turbo II and convertible models are uncommon.", spot="Turbo II, convertible (1988-91), GTUs.",
  eng="1.3L 13B rotary (turbo optional)", hp="146-200 hp", z60="≈6.7 s (turbo)", fuel="≈13 L/100 km",
  rel=3, relNote="A healthy rotary needs good compression. Ask for a test.", run="Medium", ins="Medium",
  check="Compression test, rust, oil metering pump.", forum="rx7club.com", media=[], kq=["mazda rx7 fc","rx7 1988"], at=("mazda","rx-7"))
g(id="rx8", make="Mazda", rx=r"rx-?8", y=(2004,2011), tier="fun", body="coupe",
  name="Mazda RX-8", code="SE3P",
  why="A rotary engine, rear-hinged back doors and a 9,000 rpm redline, all for cheap. It's peak quirk.",
  rare="2009+ Series 2 and R3 trims are best.", spot="6-speed manual (more power), Series 2 (2009+).",
  eng="1.3L Renesis rotary", hp="232 hp (manual)", z60="≈6.4 s", fuel="≈13 L/100 km",
  rel=2, relNote="Apex seal/compression issues and ignition coils. Many get engine rebuilds.", run="Medium", ins="Medium",
  check="Compression test, rebuild receipts, starting when hot.", forum="rx8club.com", media=[], kq=["mazda rx8"], at=("mazda","rx-8"))
g(id="240sx", make="Nissan", rx=r"240 ?sx|silvia|180 ?sx", y=(1989,1998), tier="icon", body="coupe",
  name="Nissan 240SX (S13/S14)", code="S13 / S14",
  why="An icon of the drift era: rear-drive and light. Stock examples are nearly extinct, which keeps the clean ones appreciating.",
  rare="Stock unmodified 240s are very rare.", spot="Look for the KA24DE engine, factory LSD, and an original interior.",
  eng="2.4L KA24E/DE I4", hp="140-155 hp", z60="≈8 s", fuel="≈10 L/100 km",
  rel=4, relNote="KA24 is tough. Rust and previous abuse are the real issues.", run="Low", ins="High",
  check="Drift abuse, rust, swapped engines, chassis damage.", forum="zilvia.net", media=[], kq=["nissan 240sx"], at=("nissan","240sx"))

# ---------------- Honda/Acura gems ----------------
g(id="ep3-sir", make="Honda", rx=r"civic", y=(2002,2005), trim=r"\bsi-?r\b|\bsir\b|ep3|si hatch|hatchback", tier="gem", body="hatch",
  name="Honda Civic SiR (EP3)", code="EP3",
  why="Built in Swindon, England alongside the Type R, it has a K20 i-VTEC and a dash-mounted shifter. In Canada it was badged SiR. Jalopnik calls it one of the most under-appreciated performance Hondas.",
  rare="Only made 2002-05, and many were modified or crashed.", spot="Three-door hatch, SiR badge, dash-mounted 5-speed shifter.",
  eng="2.0L K20A3 I4", hp="160 hp", z60="≈7.5 s", fuel="≈8.5 L/100 km",
  rel=4, relNote="3rd gear synchro grind is a known issue, as is rear rust. The K20 is robust.", run="Low", ins="Medium",
  check="2nd/3rd gear grind, rust at rear arches, mods.", forum="clubrsx.com",
  media=[("Jalopnik: the Civic SiR hatchback deserves to be saved","https://jalopnik.com/the-honda-civic-sir-hatchback-deserves-to-be-saved-1819262324"),
         ("Globe and Mail: used Civic SiR review","https://www.theglobeandmail.com/globe-drive/reviews/used-cars/stylish-sport-hatch-needed-a-bit-more-power/article792094/"),
         ("Auto123: 2003 Civic SiR road test (period)","https://www.auto123.com/en/car-reviews/2003-honda-civic-sir-road-test/43341/")],
  kq=["honda civic sir","civic si hatchback ep3"], at=("honda","civic"))
g(id="csx-types", make="Acura", rx=r"csx", y=(2007,2011), trim=r"type ?-?s|\bts\b", tier="gem", body="sedan",
  name="Acura CSX Type-S (Canada only)", code="FD2-based",
  why="A Canada-only Acura: a premium Civic sedan built in Alliston, Ontario, and in Type-S form it gets the Civic Si's 197 hp K20, a 6-speed and an LSD. Americans never got one.",
  rare="Low production, sold only in Canada.", spot="Type-S badge, 6-speed manual, 2010-11 facelift.",
  eng="2.0L K20Z3 I4", hp="197 hp", z60="≈7 s", fuel="≈9 L/100 km",
  rel=4, relNote="Generally very reliable. Watch for cracked engine mounts and rear rust.", run="Low", ins="Medium",
  check="Engine mounts, clutch, rust at rear wheel arches, mods.", forum="8thcivic.com",
  media=[("Jalopnik: the CSX Type-S was the weird Civic Si America never got","https://jalopnik.com/the-acura-csx-type-s-was-the-weird-civic-si-america-nev-1838952533"),
         ("Globe and Mail: entry-level Acura, a Civic in a tuxedo","https://www.theglobeandmail.com/amp/globe-drive/reviews/used-cars/entry-level-acura-a-civic-in-a-tuxedo/article792090/")],
  kq=["acura csx type s","acura csx type-s"], at=("acura","csx"))
g(id="fg2-si", make="Honda", rx=r"civic", y=(2006,2011), trim=r"\bsi\b", tier="fun", body="coupe",
  name="Honda Civic Si (8th gen)", code="FG2 / FA5",
  why="8,000-rpm K20, 6-speed, helical LSD. Many consider it the high point of the naturally aspirated Civic Si.",
  rare="Stock ones are getting hard to find.", spot="Coupe (FG2) or sedan (FA5), 6-speed.",
  eng="2.0L K20Z3 I4", hp="197 hp", z60="≈6.7 s", fuel="≈9 L/100 km",
  rel=4, relNote="Engine mounts, 3rd gear synchro on some.", run="Low", ins="High", check="Mods, accident history, rust.",
  forum="8thcivic.com", media=[], kq=["honda civic si 2008","civic si fg2"], at=("honda","civic"))
g(id="integra-dc2", make="Acura", rx=r"integra", y=(1994,2001), tier="icon", body="coupe",
  name="Acura Integra (DC2)", code="DC2",
  why="The GS-R's B18C VTEC and the legendary Type R. The DC2 is a front-drive icon, and theft-proof survivors are prized.",
  rare="Stock GS-R and Type R examples are rare (heavily stolen and modified).", spot="GS-R (B18C1), Type R (1997-01).",
  eng="1.8L B18B/B18C I4", hp="140-195 hp", z60="≈7 s (GS-R)", fuel="≈8.5 L/100 km",
  rel=4, relNote="Durable engines. Theft, rust and abuse are the problems.", run="Low", ins="High",
  check="Theft recovery history, VIN/engine match, rust.", forum="honda-tech.com", media=[], kq=["acura integra gsr","acura integra 1999"], at=("acura","integra"))
g(id="rsx-types", make="Acura", rx=r"rsx", y=(2002,2006), trim=r"type ?-?s", tier="fun", body="coupe",
  name="Acura RSX Type-S", code="DC5",
  why="A K20 i-VTEC with a 6-speed (2005-06 got 210 hp). Japan's Integra Type R in a milder suit.",
  rare="Stock Type-S cars are getting rare.", spot="Type-S badge, 6-speed, 2005-06 facelift.",
  eng="2.0L K20A2/Z1 I4", hp="200-210 hp", z60="≈6.8 s", fuel="≈9 L/100 km",
  rel=4, relNote="3rd gear synchro, timing chain tensioner (rattle on startup).", run="Low", ins="High",
  check="Synchros, chain tensioner, mods.", forum="clubrsx.com", media=[], kq=["acura rsx type s"], at=("acura","rsx"))
g(id="tsx-cl9", make="Acura", rx=r"tsx", y=(2004,2008), tier="gem", body="sedan",
  name="Acura TSX 6-speed (CL9)", code="CL9",
  why="Japan's 'Euro R' Accord with a high-revving K24 and a sublime 6-speed manual. An affordable, reliable, enthusiast sedan that's often overlooked.",
  rare="6-speed manuals are a small share.", spot="6-speed manual, 2006-08 facelift.",
  eng="2.4L K24A2 I4", hp="200-205 hp", z60="≈7.2 s", fuel="≈9.5 L/100 km",
  rel=5, relNote="Very reliable. VTC actuator rattle on startup, A/C compressor.", run="Low", ins="Low",
  check="VTC rattle, oil consumption at high km, rust.", forum="acurazine.com", media=[], kq=["acura tsx manual","acura tsx 6 speed"], at=("acura","tsx"))
g(id="tl-types", make="Acura", rx=r"\btl\b", y=(2007,2008), trim=r"type ?-?s", tier="gem", body="sedan",
  name="Acura TL Type-S (2007-08)", code="UA6",
  why="A two-year-only Type-S with a 286 hp 3.5 V6, Brembos and an optional 6-speed manual with LSD. It's a forgotten Japanese sport sedan.",
  rare="Two model years, and 6-speeds are rare.", spot="Type-S badge, quad exhaust, 6-speed manual.",
  eng="3.5L J35A8 V6", hp="286 hp", z60="≈6 s", fuel="≈10 L/100 km",
  rel=4, relNote="Automatic transmissions are the weak point. Manuals avoid it. Timing belt every ≈170k km.",
  run="Medium", ins="Medium", check="Timing belt, 3rd gear (6MT), auto trans health.", forum="acurazine.com",
  media=[("MotorWeek: 2007 Acura TL Type-S road test","https://www.motorweek.org/reviews/road_tests/2007_acura_tl_type-s"),
         ("Globe and Mail: 2008 Acura TL, tried, tested and true","https://www.theglobeandmail.com/amp/globe-drive/reviews/used-cars/2008-acura-tried-tested-and-true/article559550/")],
  kq=["acura tl type s","acura tl type-s 6 speed"], at=("acura","tl"))
g(id="prelude-5", make="Honda", rx=r"prelude", y=(1997,2001), tier="gem", body="coupe",
  name="Honda Prelude (5th gen)", code="BB6",
  why="The last Prelude, with an H22 VTEC and the clever ATTS torque-vectoring on the Type SH. An underrated 90s Honda.",
  rare="Type SH and stock manuals are rare.", spot="Type SH (ATTS), 5-speed manual.",
  eng="2.2L H22A4 I4", hp="195-200 hp", z60="≈7 s", fuel="≈9.5 L/100 km",
  rel=4, relNote="Oil consumption at high km, automatic transmission failures.", run="Low", ins="Medium",
  check="Oil burning, rust, ATTS function.", forum="preludepower.com", media=[], kq=["honda prelude"], at=("honda","prelude"))
g(id="element", make="Honda", rx=r"element", y=(2003,2011), tier="fun", body="suv",
  name="Honda Element", code="YH2",
  why="A washable, rubber-floored box with suicide doors. Honda's weirdest car, and it's become a cult camper.",
  rare="AWD manuals are the rare spec.", spot="EX/SC trims, AWD, 5-speed manual.",
  eng="2.4L K24 I4", hp="160-166 hp", z60="≈9.5 s", fuel="≈10.5 L/100 km",
  rel=5, relNote="Very reliable. Rear rust and VTC rattle.", run="Low", ins="Low", check="Rust, AWD rear diff fluid.",
  forum="elementownersclub.com", media=[], kq=["honda element"], at=("honda","element"))

# ---------------- Toyota gems ----------------
g(id="corolla-xrs", make="Toyota", rx=r"corolla", y=(2005,2006), trim=r"xrs", tier="gem", body="sedan",
  name="Toyota Corolla XRS (2005-06)", code="E120",
  why="A boy-racer Corolla with the Lotus Elise's 8,200-rpm 2ZZ-GE and a 6-speed manual only. It was sold for two years with low production.",
  rare="Roughly 7,000 sold in the US over two years. Even rarer in Canada.", spot="XRS badge, 6-speed, 4-wheel discs.",
  eng="1.8L 2ZZ-GE I4", hp="164-170 hp", z60="≈7.5 s", fuel="≈8 L/100 km",
  rel=5, relNote="2ZZ is reliable. Lift bolt and oil consumption on abused engines.", run="Low", ins="Low",
  check="Oil consumption, lift engagement at 6,200 rpm, rust.", forum="toyotanation.com",
  media=[("Curbside Classic: the 8,200 rpm Corolla XRS","https://www.curbsideclassic.com/blog/cc-outtake-2005-2006-corolla-xrs-8200-rpm-boy-racer-in-a-pink-tutu-who-says-all-corollas-are-boring"),
         ("The Auto Channel: 2005 Corolla XRS review (period)","https://www.theautochannel.com/news/2004/10/28/266529.html")],
  kq=["toyota corolla xrs"], at=("toyota","corolla"))
g(id="matrix-xrs", make="Toyota", rx=r"matrix|vibe", y=(2003,2006), trim=r"xrs|\bgt\b", tier="gem", body="hatch",
  name="Toyota Matrix XRS / Pontiac Vibe GT", code="E130",
  why="A practical hatch with the 2ZZ-GE high-rev engine and a 6-speed. It's a sleeper Toyota that nobody remembers.",
  rare="Low production of XRS/GT manuals.", spot="XRS or Vibe GT badge, 6-speed manual.",
  eng="1.8L 2ZZ-GE I4", hp="164-180 hp", z60="≈8 s", fuel="≈8.5 L/100 km",
  rel=5, relNote="Like the Corolla XRS.", run="Low", ins="Low", check="Oil consumption, rust.", forum="toyotanation.com",
  media=[("eBay Motors: the nicest Toyota Matrix XRS","https://www.ebay.com/motors/blog/nicest-toyota-matrix-xrs-in-the-country")],
  kq=["toyota matrix xrs","pontiac vibe gt"], at=("toyota","matrix"))
g(id="celica-7", make="Toyota", rx=r"celica", y=(2000,2005), tier="fun", body="coupe",
  name="Toyota Celica GT-S (7th gen)", code="T230",
  why="The 2ZZ-GE GT-S with a 6-speed and wild styling. It's cheap, fun and reliable.",
  rare="GT-S 6-speeds are the ones to want.", spot="GT-S badge, 6-speed manual.",
  eng="1.8L 2ZZ-GE I4", hp="180 hp", z60="≈7 s", fuel="≈8.5 L/100 km",
  rel=5, relNote="2ZZ lift bolt, oil consumption.", run="Low", ins="Medium", check="Lift engagement, rust.",
  forum="celicahobby.com", media=[], kq=["toyota celica gts"], at=("toyota","celica"))
g(id="is300", make="Lexus", rx=r"is ?300", y=(2001,2005), tier="gem", body="sedan",
  name="Lexus IS 300 (incl. SportCross wagon)", code="XE10",
  why="A rear-drive 2JZ-GE straight-six Lexus with chronograph gauges. The SportCross wagon is one of the rarest Lexus models, and 5-speed manual sedans are unicorns.",
  rare="The SportCross wagon is very rare (a few thousand), and manual sedans (2002-04) are uncommon.", spot="SportCross wagon, 5-speed manual sedan.",
  eng="3.0L 2JZ-GE inline-6", hp="215 hp", z60="≈7 s", fuel="≈11 L/100 km",
  rel=5, relNote="Bulletproof 2JZ-GE. Watch the lower control arm bushings and dash/door trim.", run="Low", ins="Medium",
  check="Drift abuse, rust, control arm bushings, manual swap vs factory.", forum="clublexus.com",
  media=[("AutoTrader.ca: Find of the Week, IS 300 SportCross","https://editorialsui.autotrader.ca/editorial/20191009/find-of-the-week-2002-lexus-is-300-sportcross"),
         ("autoevolution: the IS300 is 'Supra fun' on a budget","https://www.autoevolution.com/news/the-lexus-is300-is-supra-fun-and-supercar-rare-on-a-budget-214143.html"),
         ("ClubLexus: manual IS300 SportCross","https://clublexus.com/how-tos/slideshows/manual-lexus-is300-sportcross-is-one-sporty-wagon-604918")],
  kq=["lexus is300","lexus is300 sportcross"], at=("lexus","is"))
g(id="sc300", make="Lexus", rx=r"sc ?300|sc ?400", y=(1992,2000), tier="gem", body="coupe",
  name="Lexus SC 300 / SC 400", code="Z30",
  why="A beautiful 90s Lexus grand tourer. The SC 300 used the 2JZ-GE and was offered with a 5-speed manual (to 1997), so it's essentially a luxury Supra.",
  rare="Manual SC 300s are rare and appreciating.", spot="SC 300 with 5-speed manual (W58).",
  eng="3.0L 2JZ-GE I6 / 4.0L 1UZ V8", hp="225-250 hp", z60="≈7 s", fuel="≈12 L/100 km",
  rel=5, relNote="Timing belt, LCD dash pixel failure.", run="Medium", ins="Medium", check="Manual vs auto, timing belt, LCD.",
  forum="clublexus.com", media=[], kq=["lexus sc300","lexus sc400"], at=("lexus","sc"))
g(id="supra-mk3", make="Toyota", rx=r"supra", y=(1986,1992), tier="gem", body="coupe",
  name="Toyota Supra (Mk3)", code="MA70",
  why="Straight-six Toyota coupe with a targa roof option. It's much cheaper than the Mk4, but clean ones are appreciating.",
  rare="Turbo manual targas are the rare spec.", spot="Turbo (7M-GTE), 5-speed (R154), sport roof.",
  eng="3.0L 7M-GE / 7M-GTE I6", hp="200-232 hp", z60="≈6.5 s (turbo)", fuel="≈12 L/100 km",
  rel=3, relNote="7M-GTE head gasket (fixed with proper head studs).", run="Medium", ins="Medium",
  check="Head gasket/head studs, rust, mods.", forum="supramania.com", media=[], kq=["toyota supra mk3","toyota supra 1987"], at=("toyota","supra"))
g(id="supra-mk4", make="Toyota", rx=r"supra", y=(1993,1998), tier="icon", body="coupe",
  name="Toyota Supra (Mk4)", code="JZA80",
  why="The 2JZ-GTE twin-turbo legend. It's a blue-chip collector car now.",
  rare="Stock turbo 6-speeds fetch six figures.", spot="Turbo, 6-speed Getrag V160, targa.",
  eng="3.0L 2JZ-GTE twin-turbo I6", hp="320 hp", z60="≈4.6 s", fuel="≈13 L/100 km",
  rel=5, relNote="Bulletproof engine. Originality is everything.", run="High", ins="High", check="Originality, documentation, accident history.",
  forum="supramania.com", media=[], kq=["toyota supra 1994","toyota supra mk4"], at=("toyota","supra"))

# ---------------- Subaru / Mazda / Saab / Volvo gems ----------------
g(id="legacy-specb", make="Subaru", rx=r"legacy", y=(2005,2009), trim=r"spec ?\.?b|\bgt\b", tier="gem", body="sedan",
  name="Subaru Legacy GT / spec.B (4th gen)", code="BL / BP",
  why="Subaru's grown-up STI: a 2.5 turbo with AWD and, in spec.B form, Bilstein suspension and a 6-speed manual only. The GT wagon with a 5-speed is a wagon-nerd holy grail.",
  rare="Spec.B production was small, and manual GT wagons are rare too.", spot="spec.B badge (6MT only), or a GT wagon with 5MT.",
  eng="2.5L EJ255 turbo flat-4", hp="243-250 hp", z60="≈5.5 s", fuel="≈11 L/100 km",
  rel=3, relNote="EJ255 ringland/head gasket risk if tuned, and turbo oil feed screen. Stock and maintained cars are durable.",
  run="Medium", ins="Medium", check="Stock tune, turbo screen, rust at rear arches, clutch.", forum="legacygt.com",
  media=[("Auto123: 2008 Legacy 2.5GT spec.B road test (period)","https://www.auto123.com/en/car-reviews/2008-subaru-legacy-25gt-specb-road-test/31620/"),
         ("Auto123: 2007 spec.B first impressions","https://www.auto123.com/en/car-reviews/2007-subaru-legacy-25gt-specb-first-impressions/31530/"),
         ("Yahoo Autos: the spec.B was Subaru's grown-up STI","https://autos.yahoo.com/legacy-2-5gt-spec-b-162158682.html")],
  kq=["subaru legacy spec b","subaru legacy gt wagon manual","legacy gt"], at=("subaru","legacy"))
g(id="forester-xt", make="Subaru", rx=r"forester", y=(2004,2008), trim=r"\bxt\b", tier="gem", body="suv",
  name="Subaru Forester XT (manual)", code="SG",
  why="A boxy Forester with the WRX's turbo engine and an available 5-speed manual. It's a quick, practical sleeper.",
  rare="Stock manual XTs are rare finds.", spot="XT badge, hood scoop, 5-speed manual.",
  eng="2.5L EJ255 turbo flat-4", hp="210-230 hp", z60="≈6 s", fuel="≈11 L/100 km",
  rel=3, relNote="Turbo oil screen, head gaskets, rust.", run="Medium", ins="Medium", check="Stock tune, rust, head gaskets.",
  forum="subaruforester.org", media=[], kq=["subaru forester xt manual","forester xt"], at=("subaru","forester"))
g(id="wrx-gd", make="Subaru", rx=r"wrx|impreza|sti", y=(2002,2007), tier="fun", body="wagon",
  name="Subaru WRX / STI (GD/GG)", code="GD / GG",
  why="Rally-bred turbo AWD. The WRX wagon is the practical cult choice.",
  rare="Stock ones are very rare. Most are modified.", spot="Wagon (GG), STI (2004-07), stock exhaust and intake.",
  eng="2.0-2.5L turbo flat-4", hp="227-300 hp", z60="≈5-6 s", fuel="≈11 L/100 km",
  rel=3, relNote="Modded engines fail. Stock ones are solid.", run="Medium", ins="High", check="Mods, compression test, rust.",
  forum="nasioc.com", media=[], kq=["subaru wrx wagon","subaru wrx 2004"], at=("subaru","impreza"))
g(id="ms6", make="Mazda", rx=r"mazdaspeed ?6|speed ?6|ms6|mazda ?6", y=(2006,2007), trim=r"speed|ms6", tier="gem", body="sedan",
  name="Mazdaspeed6", code="GG",
  why="A two-year-only turbo AWD Mazda6 with a 6-speed manual only. A true sleeper, and Mazda's fastest sedan of its era.",
  rare="Low production over two years.", spot="Mazdaspeed badge, hood bulge, AWD, 6-speed.",
  eng="2.3L MZR DISI turbo I4", hp="274 hp", z60="≈5.4 s", fuel="≈11.5 L/100 km",
  rel=3, relNote="Turbo and cam follower (high-pressure fuel pump) wear, and the transfer case. Rust is common.", run="Medium", ins="Medium",
  check="Cam follower, turbo, rust, transfer case.", forum="mazdaspeedforums.org",
  media=[("MotorWeek: 2006 Mazdaspeed6 road test","https://www.motorweek.org/reviews/road_tests/2006_mazdaspeed6"),
         ("autos.ca: 2007 MazdaSpeed6 test drive","https://autos.ca/?p=17013")],
  kq=["mazdaspeed 6","mazdaspeed6"], at=("mazda","mazda6"))
g(id="ms3", make="Mazda", rx=r"mazdaspeed ?3|speed ?3|ms3", y=(2007,2013), tier="fun", body="hatch",
  name="Mazdaspeed3", code="BK / BL",
  why="263 hp turbo, front-drive, 6-speed only. A torque-steer monster hot hatch.",
  rare="Stock examples are getting scarce.", spot="Mazdaspeed badge, hood scoop.",
  eng="2.3L DISI turbo I4", hp="263 hp", z60="≈5.8 s", fuel="≈10.5 L/100 km",
  rel=3, relNote="Cam follower, turbo, motor mounts.", run="Medium", ins="High", check="Cam follower, mods, clutch.",
  forum="mazdaspeedforums.org", media=[], kq=["mazdaspeed3","mazdaspeed 3"], at=("mazda","mazda3"))
g(id="viggen", make="Saab", rx=r"9-?3|viggen", y=(1999,2002), trim=r"viggen", tier="gem", body="hatch",
  name="Saab 9-3 Viggen", code="OG 9-3",
  why="A TWR-developed hot Saab named after a fighter jet, with a 230 hp turbo, a manual only, and famous torque steer. Only about 4,600 were built.",
  rare="≈4,600 made over 1999-2002.", spot="Viggen badge, unique bumpers and spoiler, 5-speed manual.",
  eng="2.3L B235R turbo I4", hp="225-230 hp", z60="≈6.7 s", fuel="≈10.5 L/100 km",
  rel=3, relNote="Clutch slave, DI cassette, and oil sludge on poorly maintained B235 engines.", run="Medium", ins="Medium",
  check="Clutch, DI cassette, PCV update, rust.", forum="saabcentral.com",
  media=[("Yahoo Autos: Future Classic, Saab 9-3 Viggen","https://autos.yahoo.com/future-classic-1999-2002-saab-212700028.html"),
         ("Swadeology: Viggen production numbers","https://swadeology.com/2014/03/saab-9-3-viggen-production-numbers")],
  kq=["saab viggen","saab 9-3 viggen"], at=("saab","9-3"))
g(id="saab900", make="Saab", rx=r"\b900\b", y=(1979,1998), tier="fun", body="hatch",
  name="Saab 900", code="Classic / NG",
  why="Ignition between the seats, a wraparound windshield, turbo power. Peak quirks and features.",
  rare="Classic 900 Turbos (1979-93) are the collector ones.", spot="Classic 900 Turbo, SPG, convertible.",
  eng="2.0-2.3L turbo I4", hp="140-185 hp", z60="≈8 s", fuel="≈10 L/100 km",
  rel=3, relNote="Gearbox and rust on classics.", run="Medium", ins="Low", check="Rust, transmission.", forum="saabcentral.com",
  media=[], kq=["saab 900 turbo","saab 900"], at=("saab","900"))
g(id="v70r", make="Volvo", rx=r"v70", y=(2004,2007), trim=r"\bv70 ?r\b|\br\b", tier="gem", body="wagon",
  name="Volvo V70R (P2)", code="P2",
  why="A 300 hp turbo five-cylinder AWD wagon with active Four-C suspension and an optional 6-speed manual. One of the coolest sleeper wagons ever made.",
  rare="Low production, and manuals are a small fraction.", spot="R badge, blue gauges, 6-speed manual, Four-C.",
  eng="2.5L turbo I5", hp="300 hp", z60="≈5.6 s", fuel="≈12 L/100 km",
  rel=3, relNote="Angle gear (AWD), Four-C shocks and the auto transmission are the big costs.", run="High", ins="Medium",
  check="Angle gear, Four-C, turbo, auto trans (if auto).", forum="swedespeed.com",
  media=[("GoAuto: Volvo V70R review (2004)","https://w.goauto.com.au/car-reviews/volvo/v70/r-5-dr-wagon/2004-05-31/4735.html")],
  kq=["volvo v70r","volvo v70 r"], at=("volvo","v70"))
g(id="volvo240", make="Volvo", rx=r"\b24[05]\b|\b240\b", y=(1975,1993), tier="fun", body="wagon",
  name="Volvo 240 / 245", code="240",
  why="The 'brick'. It's unkillable, simple and endlessly charming, and the wagons are cult icons.",
  rare="Rust-free wagons are getting scarce.", spot="245 wagon, manual with overdrive.",
  eng="2.3L B230 I4", hp="114 hp", z60="≈11 s", fuel="≈10 L/100 km",
  rel=5, relNote="Famously durable. Rust and wiring are the issues.", run="Low", ins="Low", check="Rust, wiring harness.",
  forum="turbobricks.com", media=[], kq=["volvo 240","volvo 245 wagon"], at=("volvo","240"))

# ---------------- German / other gems ----------------
g(id="w124", make="Mercedes-Benz", rx=r"w124|300e|300d|e320|e300|300te|e-?class|300ce", y=(1986,1995), tier="gem", body="sedan",
  name="Mercedes-Benz W124 E-Class", code="W124",
  why="Often called the best-built Mercedes ever, with bank-vault doors and million-km engines. Wagons and coupes are the cool ones.",
  rare="Clean wagons (S124) and coupes (C124) are rare.", spot="E320 wagon, 300D/E300 diesel, 300CE coupe.",
  eng="2.5-3.2L I6 / diesel", hp="≈120-217 hp", z60="≈8-11 s", fuel="≈10-12 L/100 km",
  rel=4, relNote="Engine wiring harness (1993-95), head gaskets, and rust.", run="Medium", ins="Low",
  check="Wiring harness, rust, self-levelling suspension (wagons).", forum="mbworld.org", media=[], kq=["mercedes w124","mercedes e320 wagon"], at=("mercedes-benz","e-class"))
g(id="w210-wagon", make="Mercedes-Benz", rx=r"e320|e430|e55|w210|e-?class", y=(1998,2003), trim=r"wagon|estate|touring|4matic", tier="gem", body="wagon",
  name="Mercedes-Benz E-Class wagon (W210/S210)", code="S210",
  why="The quad-headlight E-Class wagon with a rear-facing third row. Go for the 2000-03 facelift cars: they're better built and had fewer rust and electrical gremlins.",
  rare="Clean, rust-free W210 wagons are uncommon.", spot="Facelift (2000-03) E320 wagon, 4MATIC, rear-facing seats.",
  eng="3.2L M112 V6 / 4.3L V8", hp="221-275 hp", z60="≈8 s", fuel="≈12 L/100 km",
  rel=3, relNote="Pre-facelift cars rust badly. Watch the transmission conductor plate and SAM modules.", run="Medium", ins="Low",
  check="Rust (fenders, trunk lid, spring perches), transmission, harmonic balancer.", forum="mbworld.org",
  media=[], kq=["mercedes e320 wagon","mercedes e-class wagon"], at=("mercedes-benz","e-class"))
g(id="allroad", make="Audi", rx=r"allroad", y=(2001,2005), tier="gem", body="wagon",
  name="Audi allroad 2.7T (6-speed)", code="C5",
  why="A twin-turbo V6 wagon with adjustable air suspension and an available 6-speed manual. An enthusiast cult classic.",
  rare="6-speed manuals are rare.", spot="2.7T, 6-speed manual, air suspension working.",
  eng="2.7L twin-turbo V6", hp="250 hp", z60="≈7 s", fuel="≈13 L/100 km",
  rel=2, relNote="Expensive: air suspension, turbos, timing belt (engine-out) and oil leaks.", run="High", ins="Medium",
  check="Air suspension, turbo health, timing belt records.", forum="audiworld.com", media=[], kq=["audi allroad manual","audi allroad"], at=("audi","allroad"))
g(id="gti-mk5", make="Volkswagen", rx=r"gti|golf", y=(2006,2009), trim=r"gti|r32", tier="fun", body="hatch",
  name="Volkswagen GTI (Mk5) / R32", code="Mk5",
  why="The hot hatch that saved the GTI name, with the 2.0T and plaid seats. The 2008 R32 adds a VR6 and AWD.",
  rare="Stock manual GTIs and R32s are getting rare.", spot="6-speed manual, plaid seats, R32 (2008).",
  eng="2.0L TFSI turbo I4 / 3.2 VR6", hp="200-250 hp", z60="≈6.5 s", fuel="≈9.5 L/100 km",
  rel=3, relNote="Cam follower, PCV, coil packs.", run="Medium", ins="Medium", check="Cam follower, mods.",
  forum="golfmk5.com", media=[], kq=["volkswagen gti mk5","vw gti manual 2007","vw r32"], at=("volkswagen","gti"))
g(id="mini-r53", make="MINI", rx=r"cooper", y=(2002,2006), trim=r"\bs\b|cooper s|jcw", tier="fun", body="hatch",
  name="MINI Cooper S (R53)", code="R53",
  why="The supercharged first-gen Cooper S whines like a race car, with go-kart handling. It's the purest new MINI.",
  rare="JCW-tuned factory cars are the rare ones.", spot="Supercharged (scoop on hood), 6-speed Getrag.",
  eng="1.6L supercharged I4", hp="163-207 hp", z60="≈6.8 s", fuel="≈9 L/100 km",
  rel=3, relNote="Supercharger, power steering pump and coolant leaks.", run="Medium", ins="Medium",
  check="Supercharger noise, PS pump, oil leaks.", forum="northamericanmotoring.com", media=[], kq=["mini cooper s 2005","mini cooper s r53"], at=("mini","cooper"))
g(id="fiero", make="Pontiac", rx=r"fiero", y=(1984,1988), tier="gem", body="coupe",
  name="Pontiac Fiero", code="P-car",
  why="GM's mid-engine oddball. The 1988 car got a proper suspension, and the GT V6 is the one to have. Deeply quirky and cheap.",
  rare="1988 Formula/GT cars are the rare desirable ones.", spot="GT (V6), 1988 model year (new suspension).",
  eng="2.5 I4 / 2.8L V6", hp="92-140 hp", z60="≈8 s (V6)", fuel="≈10 L/100 km",
  rel=3, relNote="Fire recall on early 4-cyls (check done). Simple GM parts.", run="Low", ins="Low", check="Recall, rust, coolant leaks.",
  forum="fiero.nl", media=[], kq=["pontiac fiero"], at=("pontiac","fiero"))
g(id="chevy-ss", make="Chevrolet", rx=r"\bss\b", y=(2014,2017), trim=r"\bss\b", tier="gem", body="sedan",
  name="Chevrolet SS", code="VF Commodore",
  why="An Australian-built Holden Commodore with a 415 hp LS3 V8 and rear drive, plus an available 6-speed manual from 2015. It looks like a rental Malibu, which is exactly why it's a future classic.",
  rare="Low sales, and manuals are a fraction of those. Sold in the US only, so rare in Canada.", spot="2015+ for the 6-speed manual and MRC suspension.",
  eng="6.2L LS3 V8", hp="415 hp", z60="≈4.7 s", fuel="≈14 L/100 km",
  rel=4, relNote="LS3 is very durable. Some transmission and electronics issues.", run="Medium", ins="High",
  check="Manual vs auto, US import paperwork.", forum="chevyss.com", media=[], kq=["chevrolet ss sedan"], at=("chevrolet","ss"))
g(id="g8", make="Pontiac", rx=r"g8", y=(2008,2009), trim=r"\bgt\b|gxp", tier="gem", body="sedan",
  name="Pontiac G8 GT / GXP", code="VE Commodore",
  why="Pontiac's last great car, a rebadged Holden. The 2009 GXP has a 415 hp LS3 and an available 6-speed manual, which is very rare.",
  rare="GXP: under 2,000 built. Manuals are the rarest.", spot="GT (6.0 L76) or GXP (LS3), 6-speed.",
  eng="6.0L L76 / 6.2L LS3 V8", hp="361-415 hp", z60="≈4.7-5.3 s", fuel="≈14 L/100 km",
  rel=4, relNote="AFM lifter issues on the L76. LS3 GXP is robust.", run="Medium", ins="High", check="AFM lifters (GT), transmission.",
  forum="g8board.com", media=[], kq=["pontiac g8 gt","pontiac g8"], at=("pontiac","g8"))
g(id="crownvic", make="Ford", rx=r"crown ?vic|interceptor|p71", y=(1998,2011), tier="gem", body="sedan",
  name="Ford Crown Victoria Police Interceptor (P71)", code="Panther",
  why="The ex-cop car: body-on-frame, rear-drive, V8, built to idle for 20,000 hours. Police and government auctions sell them cheap, and clean low-hour ones are cult cars.",
  rare="Common, but clean low-idle-hour 'slicktop' detective cars are uncommon.", spot="P71/P7B code, slicktop, check idle hours.",
  eng="4.6L Modular V8", hp="224-250 hp", z60="≈8 s", fuel="≈14 L/100 km",
  rel=4, relNote="Intake manifold coolant crossover, blend door actuator, and police wear.", run="Low", ins="Low",
  check="Idle hours, intake manifold, interior wear, holes from equipment.", forum="crownvic.net",
  media=[], kq=["crown victoria police interceptor","ford crown victoria p71"], at=("ford","crown victoria"))
g(id="jeep-xj", make="Jeep", rx=r"cherokee|xj", y=(1984,2001), trim=r"xj|cherokee(?! grand)|sport|classic|limited|country", tier="icon", body="suv",
  name="Jeep Cherokee (XJ)", code="XJ",
  why="A unibody 4x4 with the 4.0 straight-six. It's simple and capable, and arguably Jeep's finest design. Values are rising.",
  rare="Rust-free manuals (AX-15) are uncommon.", spot="4.0L I6, manual, Up Country package.",
  eng="4.0L AMC I6", hp="177-190 hp", z60="≈9 s", fuel="≈13 L/100 km",
  rel=4, relNote="4.0 is tough. Rust, cracked heads (2000-01 0331 head) and rear main seal leaks.", run="Low", ins="Low",
  check="Floor rust, rockers, 0331 head (2000-01), unibody cracks.", forum="cherokeeforum.com", media=[], kq=["jeep cherokee xj"], at=("jeep","cherokee"))
g(id="jeep-tj", make="Jeep", rx=r"wrangler|\btj\b", y=(1997,2006), tier="icon", body="suv",
  name="Jeep Wrangler (TJ)", code="TJ",
  why="Coil springs, the 4.0 straight-six, round headlights. Many think it's the best old-school Wrangler, and the Rubicon is the collector one.",
  rare="Stock Rubicons and LJ Unlimiteds are the prizes.", spot="4.0 I6, 6-speed NV3550/NSG370, Rubicon, LJ Unlimited.",
  eng="2.5 I4 / 4.0L I6", hp="120-190 hp", z60="≈10 s", fuel="≈14 L/100 km",
  rel=4, relNote="Frame rust (very common), the 4.0 is tough.", run="Low", ins="Low", check="Frame rust (rear control arm mounts), lifts/mods.",
  forum="wranglerforum.com", media=[], kq=["jeep wrangler tj","jeep tj rubicon"], at=("jeep","wrangler"))
g(id="jeep-yj", make="Jeep", rx=r"wrangler|\byj\b", y=(1987,1995), tier="fun", body="suv",
  name="Jeep Wrangler (YJ)", code="YJ",
  why="Square headlights, leaf springs and removable doors. The cheapest way into classic Jeep fun.",
  rare="Stock unmodified ones are uncommon.", spot="4.0 I6 (1991+), 5-speed.",
  eng="2.5 I4 / 4.2 / 4.0L I6", hp="117-180 hp", z60="≈11 s", fuel="≈15 L/100 km",
  rel=3, relNote="Rust and wiring, simple to fix.", run="Low", ins="Low", check="Frame and tub rust, mods.", forum="wranglerforum.com",
  media=[], kq=["jeep wrangler yj"], at=("jeep","wrangler"))
g(id="tacoma-1", make="Toyota", rx=r"tacoma|pickup|hilux", y=(1995,2004), tier="icon", body="truck",
  name="Toyota Tacoma (1st gen)", code="N140",
  why="A small truck that runs forever. The 5VZ V6 4x4 manual is the classic spec. Watch out for frame rust (Toyota ran a frame replacement program).",
  rare="Rust-free frames are rare in Ontario.", spot="3.4 V6 TRD, 5-speed manual, rear e-locker.",
  eng="2.4/2.7 I4 / 3.4 V6", hp="142-190 hp", z60="≈9-11 s", fuel="≈12 L/100 km",
  rel=5, relNote=yota, run="Low", ins="Low", check="Frame rust (critical), lower ball joints.", forum="tacomaworld.com",
  media=[], kq=["toyota tacoma manual","toyota tacoma 1999"], at=("toyota","tacoma"))
g(id="toyota-pickup", make="Toyota", rx=r"pickup|hilux|truck", y=(1984,1995), tier="icon", body="truck",
  name="Toyota Pickup / Hilux", code="N60-N90",
  why="The indestructible truck made famous by Top Gear. The 22R-E 4x4 with a 5-speed is unkillable.",
  rare="Rust took nearly all of them in Ontario.", spot="22R-E, 4x4, 5-speed manual, Xtracab.",
  eng="2.4L 22R-E I4 / 3.0 V6", hp="105-150 hp", z60="Slow", fuel="≈11 L/100 km",
  rel=5, relNote=yota, run="Low", ins="Low", check="Frame and bed rust, timing chain guides (22R).", forum="yotatech.com",
  media=[], kq=["toyota pickup 4x4","toyota hilux"], at=("toyota","pickup"))
g(id="ranger-3", make="Ford", rx=r"ranger", y=(1998,2011), trim=r"manual|5 ?spd|5-speed|4\.0|sport|fx4|xlt", tier="fun", body="truck",
  name="Ford Ranger (1998-2011)", code="3rd gen",
  why="A simple compact truck. Look for a 4.0 V6 and a manual 4x4 FX4 Level II. Cheap, fun, practical.",
  rare="FX4 Level II manuals are the enthusiast pick.", spot="FX4 Level II (Torsen rear), 4.0 SOHC V6, 5-speed.",
  eng="2.3/3.0/4.0L", hp="135-207 hp", z60="≈8-10 s", fuel="≈12 L/100 km",
  rel=4, relNote="4.0 SOHC timing chain cassettes (rattle), frame rust.", run="Low", ins="Low", check="Timing chain rattle, frame rust.",
  forum="ranger-forums.com", media=[], kq=["ford ranger manual","ford ranger fx4"], at=("ford","ranger"))
g(id="xterra-1", make="Nissan", rx=r"xterra", y=(2000,2015), tier="fun", body="suv",
  name="Nissan Xterra", code="WD22 / N50",
  why="A rugged, cheap, honest SUV with a manual available. The Pro-4X with a 6-speed is the pick.",
  rare="Manual Pro-4Xs are uncommon.", spot="Pro-4X, 6-speed manual, rear locker.",
  eng="3.3 / 4.0L V6", hp="170-261 hp", z60="≈8 s", fuel="≈14 L/100 km",
  rel=4, relNote="Radiator/transmission cooler failure on 2005-10 autos (SMOD), frame rust.", run="Low", ins="Low", check="SMOD (auto), frame.",
  forum="secondgenxterra.com", media=[], kq=["nissan xterra manual","nissan xterra pro-4x"], at=("nissan","xterra"))
g(id="defender", make="Land Rover", rx=r"defender|series", y=(1983,2016), tier="icon", body="suv",
  name="Land Rover Defender (classic)", code="90 / 110",
  why="The original boxy British off-roader. Imported to Canada under the 15-year rule, it's the ultimate overlander icon.",
  rare="Import-only in Canada, so few exist.", spot="TD5 / Puma TDCi diesel, 90 or 110.",
  eng="2.4-2.5L diesel", hp="≈110-122 hp", z60="Slow", fuel="≈11-13 L/100 km",
  rel=2, relNote="Rust (chassis, bulkhead), leaks, and British electrics. Specialist care needed.", run="High", ins="High",
  check="Chassis and bulkhead rust, import paperwork, leaks.", forum="defendersource.com", media=[], kq=["land rover defender"], at=("land rover","defender"))
g(id="westy", make="Volkswagen", rx=r"westfalia|vanagon|t3|syncro", y=(1980,1991), tier="icon", body="van",
  name="Volkswagen Vanagon / Westfalia", code="T3",
  why="A pop-top camper van: life on the road, slowly. The Syncro 4x4 is the holy grail.",
  rare="Syncros are very rare and expensive.", spot="Westfalia camper, Syncro 4WD.",
  eng="2.0-2.1L flat-4", hp="67-95 hp", z60="Very slow", fuel="≈13 L/100 km",
  rel=2, relNote="Water-cooled 'Waterboxer' head gaskets, coolant pipes and rust.", run="Medium", ins="Medium",
  check="Rust, head gaskets, coolant lines, pop-top canvas.", forum="thesamba.com", media=[], kq=["volkswagen westfalia","vw vanagon"], at=("volkswagen","vanagon"))
g(id="delica", make="Mitsubishi", rx=r"delica", y=(1986,2007), tier="icon", body="van",
  name="Mitsubishi Delica (import)", code="L300 / L400",
  why="A JDM 4x4 van with a turbo diesel. It's the quintessential Canadian 15-year-rule import, and very Speeed.",
  rare="Import-only.", spot="L400 Space Gear, 2.8 turbo diesel, Chamonix trim.",
  eng="2.5-2.8L turbo diesel", hp="≈100-140 hp", z60="Slow", fuel="≈12 L/100 km",
  rel=3, relNote="Rust (if from coastal Japan), parts availability.", run="Medium", ins="Medium", check="Rust, import docs, diesel health.",
  forum="delicaclub.com", media=[], kq=["mitsubishi delica"], at=("mitsubishi","delica"))
g(id="kei", make="Any", rx=r"acty|carry|hijet|sambar|minicab|kei|cappuccino|beat|az-?1", y=(1985,2011), tier="fun", body="truck",
  name="Kei cars & trucks (import)", code="660cc kei",
  why="Japan's tiny 660cc cars and trucks. They're light, slow, hilarious and practical, and an import favourite in Canada.",
  rare="Import-only.", spot="4x4 kei trucks, Suzuki Jimny, Cappuccino/Beat roadsters.",
  eng="660cc I3", hp="≈45-64 hp", z60="Slow", fuel="≈6-7 L/100 km",
  rel=4, relNote="Simple. Rust and parts sourcing are the issues.", run="Low", ins="Low", check="Rust, import docs, highway legality.",
  forum="reddit.com/r/keitruck", media=[], kq=["kei truck","suzuki jimny","honda acty","suzuki cappuccino"], at=None)
g(id="baja", make="Subaru", rx=r"baja", y=(2003,2006), tier="fun", body="truck",
  name="Subaru Baja", code="BT",
  why="Half wagon, half truck, fully weird. A cult Subaru, especially the Turbo with a manual.",
  rare="Turbo manuals are rare.", spot="Turbo, 5-speed manual.",
  eng="2.5L flat-4 (turbo opt.)", hp="165-210 hp", z60="≈7-9 s", fuel="≈11 L/100 km",
  rel=3, relNote="Head gaskets on the EJ25 NA, rust.", run="Low", ins="Low", check="Head gaskets, rust.", forum="subaruoutback.org",
  media=[], kq=["subaru baja"], at=("subaru","baja"))
g(id="evo", make="Mitsubishi", rx=r"evo|evolution|lancer", y=(2003,2015), trim=r"evo|evolution", tier="icon", body="sedan",
  name="Mitsubishi Lancer Evolution", code="CT9A / CZ4A",
  why="A rally-bred turbo AWD sedan with a huge cult following. Stock examples are appreciating quickly.",
  rare="Stock ones are rare. MR and wagon imports are rarer.", spot="Evo VIII/IX (CT9A), stock.",
  eng="2.0L 4G63/4B11 turbo I4", hp="271-291 hp", z60="≈5 s", fuel="≈12 L/100 km",
  rel=3, relNote="Abused examples are common. AYC pump, transfer case.", run="High", ins="High", check="Mods, abuse, rust.",
  forum="evolutionm.net", media=[], kq=["mitsubishi lancer evolution","mitsubishi evo"], at=("mitsubishi","lancer evolution"))
g(id="skyline", make="Nissan", rx=r"skyline|gt-?r|gts", y=(1989,2002), trim=r"skyline|r3[234]|gt-?r", tier="icon", body="coupe",
  name="Nissan Skyline (R32-R34, import)", code="R32 / R33 / R34",
  why="The car that made a generation fall in love with JDM imports, with RB-series straight-sixes. GT-Rs are legends, and GTS-t models are the affordable entry.",
  rare="Import-only. GT-Rs are expensive, and stock ones are rare.", spot="GTS-t (turbo RWD), GT-R (RB26 AWD).",
  eng="2.5-2.6L RB25/RB26 I6", hp="≈250-280 hp", z60="≈5-6 s", fuel="≈13 L/100 km",
  rel=3, relNote="Age, rust, and modification history matter more than anything.", run="High", ins="High", check="Import docs, rust, mods, odometer.",
  forum="gtr.co.uk", media=[], kq=["nissan skyline"], at=("nissan","skyline"))


# ================= Expansion pack (v2) =================
def q(id, make, rx, y, tier, body, name, code, why, rare, spot, eng, hp, z60, fuel, rel, relNote, run, ins, check, forum, kq, at, trim=None):
    d = dict(id=id, make=make, rx=rx, y=y, tier=tier, body=body, name=name, code=code, why=why, rare=rare, spot=spot, eng=eng, hp=hp, z60=z60, fuel=fuel,
             rel=rel, relNote=relNote, run=run, ins=ins, check=check, forum=forum, media=[], kq=kq, at=at)
    if trim: d["trim"] = trim
    G.append(d)
P = "Porsche"
q("p964", P, r"911|carrera|964", (1989,1994), "icon", "coupe", "Porsche 911 (964)", "964",
  "The 964 kept the classic air-cooled 911 shape but added coil springs, power steering and optional AWD (Carrera 4). It's a modern-feeling classic 911.",
  "Air-cooled 911 prices have climbed for years. Clean manual coupes are blue-chip.", "Carrera 2 manual coupe. Watch for Tiptronic (auto) cars.",
  "3.6L air-cooled flat-6", "247 hp", "≈5.5 s", "≈13 L/100 km", 3, "Oil leaks, dual-mass flywheel and distributor belt are known items. Specialist-only.", "High", "High",
  "Pre-purchase inspection by a Porsche specialist, leak-down test, rust.", "rennlist.com", ["porsche 911 964","porsche 911 1991"], ("porsche","911"))
q("p993", P, r"911|carrera|993", (1995,1998), "icon", "coupe", "Porsche 911 (993)", "993",
  "The last air-cooled 911, and many people's favourite shape. It's the end of an era and priced like it.",
  "Highly collectible. Manuals command big premiums.", "Carrera / Carrera S / 4S with a 6-speed manual.",
  "3.6L air-cooled flat-6", "270-282 hp", "≈5.2 s", "≈13 L/100 km", 3, "Secondary air injection, valve guides, oil leaks.", "High", "High",
  "Specialist inspection, service history, originality.", "rennlist.com", ["porsche 993"], ("porsche","911"))
q("p996", P, r"911|carrera|996", (1999,2005), "gem", "coupe", "Porsche 911 (996)", "996",
  "The first water-cooled 911, mocked for its 'fried egg' headlights, which is exactly why it's the cheapest way into a real 911. Values have bottomed out and are climbing.",
  "Clean manual Carrera coupes with IMS work done are the smart buy.", "Carrera / Carrera 4S with a 6-speed. IMS bearing upgrade receipts.",
  "3.4-3.6L flat-6", "296-315 hp", "≈5.0 s", "≈12 L/100 km", 3, "IMS bearing, rear main seal and bore scoring are the famous risks. Budget for preventive work.", "High", "High",
  "IMS upgrade, RMS leak, bore scope, coolant lines.", "rennlist.com", ["porsche 911 996","porsche 996 carrera"], ("porsche","911"))
q("p997", P, r"911|carrera|997", (2005,2012), "icon", "coupe", "Porsche 911 (997)", "997",
  "The round-headlight return. The 997.2 (2009+) drops the IMS bearing and gets DFI engines. It's arguably the sweet spot of modern 911s.",
  "Manual 997.2 Carrera S cars are especially sought-after.", "997.2 (2009+), Carrera S, 6-speed, sport chrono.",
  "3.6-3.8L flat-6", "325-385 hp", "≈4.5 s", "≈11.5 L/100 km", 4, "997.1: IMS and bore scoring. 997.2: much more robust.", "High", "High",
  "IMS (997.1), bore scope, PPI.", "rennlist.com", ["porsche 911 997","porsche 997"], ("porsche","911"))
q("cayman-987", P, r"cayman", (2006,2012), "gem", "coupe", "Porsche Cayman (987)", "987",
  "A mid-engine Porsche coupe that many reviewers said handled better than the 911. Cheaper than any 911, and the S manual is a gem.",
  "Manual Cayman S coupes are the pick.", "Cayman S, 6-speed manual, 987.2 (2009+).",
  "2.7-3.4L flat-6", "245-320 hp", "≈5 s", "≈10.5 L/100 km", 4, "987.1 has the IMS bearing; 987.2 doesn't.", "High", "Medium",
  "IMS (early), bore scoring (S), coolant lines.", "planet-9.com", ["porsche cayman"], ("porsche","cayman"))
q("p944", P, r"944|924|968", (1977,1995), "gem", "coupe", "Porsche 924 / 944 / 968", "Transaxle",
  "Front-engine, rear-transaxle Porsches with near-perfect balance and pop-up headlights. They're still affordable compared to 911s.",
  "Turbo and S2 cars, and the 968, are rising fastest.", "944 Turbo, 944 S2, 968 with a manual.",
  "2.5-3.0L I4", "143-247 hp", "≈6-8 s", "≈11 L/100 km", 3, "Timing belt/balance shaft belt service is critical. Rubber and electrics are aging.", "Medium", "Medium",
  "Belt service records, rust, clutch.", "rennlist.com", ["porsche 944","porsche 924","porsche 968"], ("porsche","944"))
C = "Chevrolet"
q("c4", C, r"corvette|vette", (1984,1996), "gem", "coupe", "Chevrolet Corvette (C4)", "C4",
  "The cheapest classic Corvette, and the 1992-96 LT1 cars are genuinely quick. The ZR-1 used a Lotus-designed engine.",
  "ZR-1 and 1996 Grand Sport are the collector ones.", "LT1 (1992+), 6-speed (1989+), Grand Sport, ZR-1.",
  "5.7L V8", "230-405 hp", "≈5-6.5 s", "≈13 L/100 km", 3, "Optispark distributor (LT1), electrical gremlins, hard entry over wide sills.", "Medium", "Medium",
  "Optispark, digital dash, weatherstripping, frame rails.", "corvetteforum.com", ["corvette c4","chevrolet corvette 1994"], ("chevrolet","corvette"))
q("c5", C, r"corvette|vette", (1997,2004), "gem", "coupe", "Chevrolet Corvette (C5)", "C5",
  "LS1 V8, rear transaxle, and a 6-speed. One of the best performance bargains on the used market. The Z06 is a track weapon.",
  "Clean manual Z06s and coupes are getting snapped up.", "6-speed manual, Z06 (2001-04), hardtop or coupe.",
  "5.7L LS1/LS6 V8", "345-405 hp", "≈4.5 s", "≈12 L/100 km", 4, "Steering column lock, harmonic balancer, and LS6 valve springs.", "Medium", "Medium",
  "Column lock recall, mods, accident history.", "corvetteforum.com", ["corvette c5","chevrolet corvette z06"], ("chevrolet","corvette"))
q("c6", C, r"corvette|vette", (2005,2013), "fun", "coupe", "Chevrolet Corvette (C6)", "C6",
  "An LS2/LS3 V8 with the exposed-headlight look. Grand Sport and Z06 are the enthusiast picks.",
  "Manual Grand Sports are a sweet spot.", "6-speed manual, Grand Sport, Z51.",
  "6.0-7.0L V8", "400-505 hp", "≈4.2 s", "≈12.5 L/100 km", 4, "LS7 valve guides (Z06), harmonic balancer.", "Medium", "High",
  "Valve guide check (Z06), mods.", "corvetteforum.com", ["corvette c6"], ("chevrolet","corvette"))
q("camaro4", C, r"camaro|firebird|trans ?am|formula", (1993,2002), "fun", "coupe", "Camaro / Firebird (4th gen)", "F-body",
  "LS1-powered 1998-2002 Camaro SS and Trans Am WS6 make big V8 power for cheap. It's peak late-90s muscle.",
  "Stock SS / WS6 6-speeds are getting scarce.", "1998-02 LS1, SS or WS6, 6-speed T56.",
  "3.8 V6 / 5.7L LT1/LS1 V8", "200-325 hp", "≈5.2 s (LS1)", "≈13 L/100 km", 3, "T-top leaks, rust on rear hatch area, cheap interiors.", "Low", "High",
  "Mods, T-top leaks, rust.", "ls1tech.com", ["camaro ss 1999","pontiac trans am ws6","camaro z28"], ("chevrolet","camaro"))
q("chevy-obs", C, r"c/?k|c1500|k1500|silverado|sierra|blazer|tahoe|yukon|suburban|gmc", (1988,1998), "icon", "truck", "Chevy/GMC C/K (OBS)", "GMT400",
  "The 'OBS' GM trucks are simple, tough and hugely popular in the classic truck scene. Square-body styling's modern successor.",
  "Clean, stock, rust-free OBS trucks are rising fast.", "K1500 4x4, 5.7 V8, regular cab short box.",
  "4.3 V6 / 5.0-7.4L V8", "160-290 hp", "≈9-10 s", "≈16 L/100 km", 4, "Rust (cab corners, rockers), 4L60E transmission.", "Low", "Low",
  "Rust, transmission, frame.", "gmt400.com", ["chevrolet k1500","obs chevy","gmc sierra 1995"], ("chevrolet","c/k pickup 1500"))
q("k5", C, r"blazer|k5|jimmy", (1973,1991), "icon", "suv", "Chevy K5 Blazer / GMC Jimmy", "Square-body",
  "Removable-top full-size 4x4 with square-body styling. A Bronco rival that's still a bit cheaper.",
  "Clean ones are now serious classics.", "350 V8, 4-speed, original paint.",
  "5.0-5.7L V8 / 6.2 diesel", "160-210 hp", "≈11 s", "≈20 L/100 km", 3, "Rust everywhere; simple to fix mechanically.", "Medium", "Medium",
  "Rust, top seals, frame.", "ck5.com", ["k5 blazer","chevrolet blazer 1985"], ("chevrolet","blazer"))
q("gto", "Pontiac", r"gto", (2004,2006), "gem", "coupe", "Pontiac GTO (2004-06)", "Holden Monaro",
  "An Australian Holden Monaro with an LS1/LS2 V8 and a 6-speed. Its plain styling made it a flop new, so it's a sleeper bargain now.",
  "Manual 2005-06 LS2 cars are the pick.", "2005-06 LS2, 6-speed manual.",
  "5.7-6.0L V8", "350-400 hp", "≈4.8 s", "≈13 L/100 km", 4, "Rear wheel hop, trunk space, minor electrics.", "Medium", "High",
  "Mods, clutch, rear subframe bushings.", "ls1gto.com", ["pontiac gto 2005","pontiac gto"], ("pontiac","gto"))
q("solstice", "Pontiac", r"solstice|sky", (2006,2010), "gem", "sports", "Pontiac Solstice GXP / Saturn Sky Red Line", "Kappa",
  "GM's gorgeous roadsters. The turbo GXP/Red Line makes 260 hp. The rare Solstice coupe is a collector piece.",
  "Turbo manual cars and coupes are the rare ones.", "GXP / Red Line turbo, 5-speed manual, coupe.",
  "2.0L turbo I4 / 2.4 I4", "177-260 hp", "≈5.5 s (turbo)", "≈10 L/100 km", 3, "Tiny trunk, top mechanism, parts availability.", "Medium", "Medium",
  "Top operation, leaks, turbo health.", "solsticeforum.com", ["pontiac solstice gxp","saturn sky red line"], ("pontiac","solstice"))
q("cobalt-ss", C, r"cobalt", (2008,2010), "gem", "coupe", "Chevrolet Cobalt SS (turbo)", "LNF",
  "A Cobalt with a 260 hp turbo, an LSD and a Nürburgring-tuned chassis. Nobody expects it.",
  "Stock ones are rare. Most got tuned.", "2008-10 turbo SS (LNF), coupe or sedan.",
  "2.0L LNF turbo I4", "260 hp", "≈5.5 s", "≈9.5 L/100 km", 3, "Timing chain and tuning abuse.", "Low", "High", "Mods, tune.", "cobaltss.net", ["cobalt ss turbo","chevrolet cobalt ss"], ("chevrolet","cobalt"), trim=r"\bss\b")
q("cts-v", "Cadillac", r"cts", (2004,2015), "gem", "sedan", "Cadillac CTS-V", "Gen 1 / Gen 2",
  "A Cadillac with Corvette V8s and a manual. The 2011-14 wagon is a cult icon.",
  "Manual wagons are holy-grail rare.", "Gen 2 (2009-15) supercharged LSA, manual, wagon.",
  "5.7-6.2L V8", "400-556 hp", "≈4 s (Gen 2)", "≈15 L/100 km", 3, "Supercharger isolator, diff (gen 1), brakes.", "High", "High",
  "Diff, mods, records.", "cadillacforums.com", ["cadillac cts-v","cts-v wagon"], ("cadillac","cts-v"), trim=r"cts-?v|\bv\b")
q("grand-national", "Buick", r"regal|grand national|gnx|t-?type", (1984,1987), "icon", "coupe", "Buick Grand National / T-Type", "G-body",
  "The all-black turbo V6 muscle car that embarrassed V8s in the 80s. Darth Vader's car.",
  "Very collectible.", "1986-87 intercooled, GNX.",
  "3.8L turbo V6", "235-276 hp", "≈5.5 s", "≈14 L/100 km", 3, "Turbo, fuel system and old-car items.", "Medium", "Medium",
  "Originality, mods.", "turbobuick.com", ["buick grand national"], ("buick","regal"), trim=r"grand national|gnx|t-?type")
F = "Ford"
q("fox", F, r"mustang", (1979,1993), "icon", "coupe", "Ford Mustang (Fox body)", "Fox",
  "A light 5.0 V8 Mustang. The 1987-93 5.0 LX notchback is a cult classic, and parts are everywhere.",
  "Stock, unmolested 5.0s are now rare and rising.", "5.0 LX or GT, 5-speed manual, notchback.",
  "2.3 I4 / 5.0L V8", "205-225 hp (5.0)", "≈6.5 s", "≈12 L/100 km", 4, "Simple, but old: rust and wear.", "Low", "Medium",
  "Mods, rust (torque boxes).", "stangnet.com", ["fox body mustang","mustang 5.0 1988","mustang lx 5.0"], ("ford","mustang"))
q("sn95", F, r"mustang", (1994,2004), "fun", "coupe", "Ford Mustang (SN95 / New Edge)", "SN95",
  "90s Mustang V8s. The Mach 1, Bullitt and SVT Cobra are the collector trims.",
  "Mach 1, Bullitt and Cobra (especially 2003-04 Terminator) are rare.", "GT 5-speed, Mach 1, Bullitt, Cobra.",
  "3.8 V6 / 4.6L V8", "190-390 hp", "≈5-6.5 s", "≈12 L/100 km", 3, "Rust in rear quarters, intake manifold.", "Low", "Medium",
  "Rust, mods.", "allfordmustangs.com", ["mustang gt 2001","mustang mach 1","svt cobra"], ("ford","mustang"))
q("s197", F, r"mustang", (2005,2014), "fun", "coupe", "Ford Mustang (S197)", "S197",
  "Retro-styled Mustang. The 2011-14 Coyote 5.0 GT with a 6-speed is the bargain to get.",
  "Boss 302 and Bullitt are the rare ones.", "2011+ 5.0 GT, 6-speed, Boss 302.",
  "4.0 V6 / 4.6-5.0L V8", "300-444 hp", "≈4.5-5.2 s", "≈12 L/100 km", 4, "MT82 gearbox notchiness (2011+).", "Medium", "High",
  "Mods, gearbox.", "mustang6g.com", ["mustang gt 5.0 manual","ford mustang boss 302"], ("ford","mustang"))
q("focus-st", F, r"focus", (2013,2018), "fun", "hatch", "Ford Focus ST / RS", "Mk3",
  "A 252 hp turbo hot hatch. The RS adds AWD with a drift mode. Manual only.",
  "RS is the collectible one.", "ST2/ST3 packages, RS.",
  "2.0/2.3L turbo I4", "252-350 hp", "≈4.7-6 s", "≈10 L/100 km", 3, "RS head gasket (2016-17), ST clutch.", "Medium", "High",
  "Head gasket recall (RS), mods.", "focusst.org", ["ford focus st","ford focus rs"], ("ford","focus"), trim=r"\bst\b|\brs\b")
q("fiesta-st", F, r"fiesta", (2014,2019), "gem", "hatch", "Ford Fiesta ST", "Mk7",
  "A tiny, playful 197 hp turbo hot hatch that reviewers loved. It's one of the most fun cars per dollar.",
  "Clean stock manuals are getting rarer.", "Recaro seats, 6-speed.",
  "1.6L turbo I4", "197 hp", "≈6.7 s", "≈8 L/100 km", 4, "Generally durable. Watch for mods.", "Low", "Medium",
  "Mods, accident history.", "fiestast.org", ["ford fiesta st"], ("ford","fiesta"), trim=r"\bst\b")
q("sd-73", F, r"f-?250|f-?350|super ?duty|excursion", (1994,2003), "icon", "truck", "Ford 7.3 Powerstroke (OBS / Super Duty)", "7.3L",
  "The 7.3L Powerstroke diesel is legendary for durability. These trucks run forever.",
  "Clean, rust-free 7.3s carry big premiums.", "7.3 Powerstroke, ZF6 manual.",
  "7.3L turbo diesel V8", "210-275 hp", "Slow", "≈16 L/100 km", 5, "Cam position sensor, injector harness, rust.", "Medium", "Medium",
  "Rust, blow-by, injectors.", "powerstroke.org", ["ford f250 7.3","7.3 powerstroke"], ("ford","f-250"), trim=r"7\.3|powerstroke|diesel")
q("ranger-1", F, r"ranger", (1983,1997), "fun", "truck", "Ford Ranger (1983-97)", "1st/2nd gen",
  "Simple old compact pickup. Light, cheap, easy to work on.",
  "Rust-free ones are rare in Ontario.", "4x4, manual, 4.0 V6.",
  "2.3 I4 / 2.9-4.0 V6", "86-160 hp", "≈10-13 s", "≈12 L/100 km", 4, "Rust, simple mechanicals.", "Low", "Low", "Rust, frame.", "ranger-forums.com",
  ["ford ranger 1995","ford ranger 1990"], ("ford","ranger"))
q("marauder", "Mercury", r"marauder", (2003,2004), "gem", "sedan", "Mercury Marauder", "Panther",
  "A blacked-out Grand Marquis with the Mustang Mach 1's DOHC V8. A two-year-only sleeper.",
  "Two years only, low production.", "Any. They're all the same spec.",
  "4.6L DOHC V8", "302 hp", "≈6.5 s", "≈14 L/100 km", 4, "Panther platform toughness; intake manifold.", "Low", "Low", "Rust, records.", "mercurymarauder.net",
  ["mercury marauder"], ("mercury","marauder"))
q("srt4", "Dodge", r"neon|srt-?4", (2003,2005), "gem", "sedan", "Dodge Neon SRT-4", "PL",
  "A Neon with a turbo making 230+ hp that ran with much pricier cars. It's a cult classic now.",
  "Stock examples are very rare.", "SRT-4 badge, 2004-05 ACR.",
  "2.4L turbo I4", "215-230 hp", "≈5.6 s", "≈10 L/100 km", 3, "Turbo, clutch, transmission abuse.", "Low", "High", "Mods, abuse.", "srtforums.com",
  ["dodge srt4","neon srt-4"], ("dodge","neon"), trim=r"srt")
q("ram-cummins", "Dodge", r"ram|2500|3500", (1994,2002), "icon", "truck", "Dodge Ram Cummins (2nd gen)", "12-valve / 24-valve",
  "The 5.9 Cummins inline-six diesel, especially the 1994-98 12-valve, is near-indestructible.",
  "12-valve manuals are the most prized.", "12-valve (1994-98), NV4500 5-speed manual.",
  "5.9L Cummins I6 diesel", "160-245 hp", "Slow", "≈13 L/100 km", 5, "Killer dowel pin (12V), rust, front end wear.", "Low", "Medium",
  "Dowel pin tab, rust, front end.", "cumminsforum.com", ["dodge ram cummins 12 valve","dodge ram 2500 cummins"], ("dodge","ram 2500"), trim=r"cummins|diesel|5\.9|12v|24v")
q("zj59", "Jeep", r"grand cherokee", (1998,1998), "gem", "suv", "Jeep Grand Cherokee 5.9 Limited", "ZJ",
  "A one-year-only (1998) ZJ with a 5.9L V8. It was the quickest SUV in the world when new.",
  "One model year.", "5.9 Limited badge, hood vents.",
  "5.9L V8", "245 hp", "≈7 s", "≈17 L/100 km", 3, "Rust and aging electronics.", "Medium", "Low", "Rust, transmission.", "jeepforum.com",
  ["grand cherokee 5.9","jeep 5.9 limited"], ("jeep","grand cherokee"), trim=r"5\.9")
H = "Honda"
q("crx", H, r"cr-?x", (1984,1991), "icon", "hatch", "Honda CR-X", "AF/AS · EF8",
  "A tiny, featherweight hatch. The Si version is a front-drive legend.",
  "Clean ones are very rare now.", "Si / SiR.",
  "1.5-1.6L I4", "62-108 hp", "≈8 s (Si)", "≈6 L/100 km", 4, "Rust is the enemy.", "Low", "Medium", "Rust, theft, swaps.", "honda-tech.com",
  ["honda crx"], ("honda","cr-x"))
q("civic-ek", H, r"civic", (1992,2000), "icon", "hatch", "Honda Civic (EG / EK)", "EG / EK",
  "90s Civic hatches and coupes: light, rev-happy, endlessly loved. In Canada the 1999-2000 Civic SiR coupe got the B16 VTEC.",
  "Stock SiR/Si cars are very rare (heavily stolen/modified).", "SiR (B16), Si, hatchback, manual.",
  "1.5-1.6L I4", "102-160 hp", "≈7-10 s", "≈7 L/100 km", 4, "Rust, theft, abuse.", "Low", "High",
  "Engine/VIN match, rust, theft history.", "honda-tech.com", ["honda civic sir","civic hatchback 1995","civic ek"], ("honda","civic"))
q("delsol", H, r"del ?sol", (1993,1997), "fun", "sports", "Honda Civic del Sol", "EG2",
  "A removable-roof targa Civic. Quirky, light, fun. The VTEC model is the one.",
  "VTEC (Si/VTEC) cars are uncommon.", "VTEC, manual.",
  "1.5-1.6L I4", "102-160 hp", "≈8 s", "≈7 L/100 km", 4, "Roof seals, rust.", "Low", "Medium", "Rust, leaks.", "delsolclub.com",
  ["honda del sol"], ("honda","civic del sol"))
q("ctr-fk8", H, r"civic", (2017,2021), "icon", "hatch", "Honda Civic Type R (FK8)", "FK8",
  "The first Type R sold in North America: 306 hp turbo, 6-speed, and a former Nürburgring FWD record holder.",
  "Clean ones hold value extremely well.", "Type R, Championship White, Limited Edition (2021).",
  "2.0L K20C1 turbo I4", "306 hp", "≈5 s", "≈10 L/100 km", 4, "Very reliable. Watch for track abuse.", "Medium", "High",
  "Track use, mods, accident history.", "civicx.com", ["honda civic type r"], ("honda","civic"), trim=r"type ?-?r")
T = "Toyota"
q("gt86", T, r"\b86\b|gt86|fr-?s|brz", (2013,2020), "fun", "coupe", "Toyota 86 / Scion FR-S / Subaru BRZ", "ZN6",
  "A light, rear-drive, manual coupe built purely for fun. It's the modern AE86 spirit.",
  "Stock manuals are the ones to have.", "6-speed manual, TRD/Hakone editions.",
  "2.0L flat-4", "200-205 hp", "≈6.5 s", "≈9 L/100 km", 4, "Valve spring recall (early), otherwise solid.", "Low", "Medium",
  "Recall done, mods.", "ft86club.com", ["scion frs","toyota 86","subaru brz"], ("toyota","86"))
q("ae86", T, r"corolla|ae86|levin|trueno", (1984,1987), "icon", "coupe", "Toyota Corolla GT-S (AE86)", "AE86",
  "The rear-drive 'Hachi-Roku', a drifting icon made famous by Initial D. Prices have gone wild.",
  "Very rare in clean condition.", "GT-S with the 4A-GE, hatch or coupe.",
  "1.6L 4A-GE I4", "112 hp", "≈8.5 s", "≈8 L/100 km", 4, "Rust and old age. Simple mechanically.", "Medium", "Medium", "Rust, originality.", "club4ag.com",
  ["toyota ae86","corolla gts 1986"], ("toyota","corolla"), trim=r"gt-?s|ae86|levin|trueno")
q("mr2-spyder", T, r"mr ?2|spyder", (2000,2005), "gem", "sports", "Toyota MR2 Spyder", "ZZW30",
  "A tiny mid-engine roadster that weighs about as much as an NA Miata. Underrated and cheap.",
  "Clean manuals are uncommon.", "5-speed manual (or SMT auto-clutch), 2003+ facelift.",
  "1.8L 1ZZ I4", "138 hp", "≈6.8 s", "≈7.5 L/100 km", 4, "Pre-cat failure on early engines (oil burning).", "Low", "Medium",
  "Pre-cats, oil burning, SMT.", "mr2oc.com", ["toyota mr2 spyder"], ("toyota","mr2"))
q("gs300", "Lexus", r"gs ?300|gs ?400|gs ?430", (1998,2005), "gem", "sedan", "Lexus GS 300 (S160)", "S160",
  "A rear-drive Lexus sport sedan with the 2JZ-GE straight-six. It's a comfortable, bulletproof sleeper.",
  "Clean, stock ones are getting rare.", "GS 300 (2JZ), GS 400/430 (V8).",
  "3.0L 2JZ-GE I6 / 4.0-4.3 V8", "220-300 hp", "≈6-7.5 s", "≈12 L/100 km", 5, "Very reliable. Timing belt, VVT-i.", "Low", "Low",
  "Timing belt, drift abuse.", "clublexus.com", ["lexus gs300"], ("lexus","gs"))
q("tundra-1", T, r"tundra", (2000,2006), "fun", "truck", "Toyota Tundra (1st gen)", "XK30",
  "A slightly-smaller-than-full-size Toyota truck with the 4.7 V8. Very durable.",
  "Rust-free frames are rare.", "4.7 V8 4x4, TRD Off-Road.",
  "3.4 V6 / 4.7L V8", "190-282 hp", "≈8.5 s", "≈15 L/100 km", 5, "Frame rust (recall), lower ball joints.", "Low", "Low", "Frame rust, ball joints.", "tundras.com",
  ["toyota tundra 2004"], ("toyota","tundra"))
N = "Nissan"
q("300zx", N, r"300 ?zx", (1990,1996), "icon", "coupe", "Nissan 300ZX (Z32)", "Z32",
  "A 90s supercar-fighter. The twin-turbo version made 300 hp, with T-tops and four-wheel steering.",
  "Clean twin-turbos are rising fast.", "Twin Turbo, 5-speed, T-tops.",
  "3.0L VG30DE(TT) V6", "222-300 hp", "≈5.5 s (TT)", "≈12 L/100 km", 3, "Cramped engine bay makes service costly. Timing belt.", "High", "Medium",
  "Turbos, records, mods.", "twinturbo.net", ["nissan 300zx"], ("nissan","300zx"))
q("370z", N, r"370 ?z", (2009,2020), "fun", "coupe", "Nissan 370Z", "Z34",
  "A 332 hp V6 rear-drive coupe with a 6-speed and SynchroRev Match. A cheap, honest sports car.",
  "Nismo manuals are the special ones.", "6-speed manual, Sport package, Nismo.",
  "3.7L VQ37 V6", "332-350 hp", "≈5 s", "≈11.5 L/100 km", 4, "Oil gallery gasket (early), clutch slave.", "Medium", "High",
  "Mods, gallery gasket.", "my350z.com", ["nissan 370z"], ("nissan","370z"))
q("g35", "Infiniti", r"g35|g37", (2003,2013), "fun", "coupe", "Infiniti G35 / G37 coupe", "V35 / V36",
  "Luxury rear-drive V6 coupes on the 350Z platform. Manual coupes are a bargain.",
  "Manual coupes are getting harder to find.", "Coupe, 6-speed manual, Sport.",
  "3.5-3.7L V6", "280-330 hp", "≈5.5 s", "≈11.5 L/100 km", 4, "Oil consumption (early 35DE), gallery gasket (37).", "Medium", "Medium",
  "Mods, oil use.", "g35driver.com", ["infiniti g35 coupe","infiniti g37 coupe"], ("infiniti","g35"))
q("specv", N, r"sentra", (2002,2006), "gem", "sedan", "Nissan Sentra SE-R Spec V", "B15",
  "A plain Sentra with a 175 hp 2.5, a 6-speed and a helical LSD. A forgotten giant-killer.",
  "Stock ones are rare.", "Spec V badge, 6-speed.",
  "2.5L QR25DE I4", "175 hp", "≈6.7 s", "≈9 L/100 km", 3, "Pre-cat failure on early cars, oil consumption.", "Low", "Medium",
  "Oil consumption, pre-cats.", "b15sentra.net", ["sentra spec v","nissan sentra se-r"], ("nissan","sentra"), trim=r"spec ?v|se-?r")
q("miata-nd", "Mazda", r"mx-?5|miata", (2016,2026), "fun", "sports", "Mazda MX-5 Miata (ND)", "ND",
  "The lightest modern Miata, and many reviewers think it's the purest roadster you can buy new. The 2019+ engine revs to 7,500 rpm.",
  "Club manuals and RF hardtops are popular.", "2019+ (181 hp), Club with Brembos.",
  "2.0L Skyactiv-G I4", "155-181 hp", "≈5.7 s", "≈7.5 L/100 km", 5, "Very reliable.", "Medium", "Medium", "Clutch, mods.", "miata.net",
  ["mazda mx5 nd","mazda miata 2019"], ("mazda","mx-5"))
q("msp", "Mazda", r"protege|protegé", (2003,2003), "gem", "sedan", "Mazdaspeed Protegé", "BJ",
  "A one-year-only (2003) factory-turbo Protegé built in small numbers. An early Mazdaspeed collector car.",
  "One model year, low production.", "Mazdaspeed badge, turbo.",
  "2.0L turbo I4", "170 hp", "≈7.5 s", "≈9 L/100 km", 3, "Rust, turbo, transmission.", "Low", "Medium", "Rust, turbo.", "mazdas247.com",
  ["mazdaspeed protege"], ("mazda","protege"), trim=r"speed|msp")
S = "Subaru"
q("wrx-va", S, r"wrx|sti", (2015,2021), "fun", "sedan", "Subaru WRX / STI (VA)", "VA",
  "Modern AWD turbo sedans. The STI keeps the EJ257 and a 6-speed.",
  "Stock STIs, especially Type RA and S209, are the special ones.", "STI, 6-speed, Sport-tech.",
  "2.0 FA20DIT / 2.5 EJ257 turbo", "268-310 hp", "≈5 s", "≈11 L/100 km", 3, "EJ257 ringland issues if tuned.", "Medium", "High",
  "Mods, tune, compression.", "nasioc.com", ["subaru wrx sti 2018","subaru wrx 2016"], ("subaru","wrx"))
q("svx", S, r"svx", (1992,1997), "gem", "coupe", "Subaru SVX", "CX",
  "A Giugiaro-designed GT coupe with a flat-six, AWD and its famous window-within-a-window. Deeply weird and underrated.",
  "Rare, and especially clean ones.", "Any clean example. All are automatic.",
  "3.3L EG33 flat-6", "230 hp", "≈7.3 s", "≈12 L/100 km", 2, "Automatic transmission is the weak point.", "Medium", "Low",
  "Transmission health, rust.", "subaru-svx.net", ["subaru svx"], ("subaru","svx"))
V = "Volkswagen"
q("golf-r7", V, r"golf ?r|\bgolf\b", (2015,2019), "fun", "hatch", "Volkswagen Golf R (Mk7)", "Mk7",
  "AWD, 292 hp and understated, an all-weather hot hatch. Manuals are rare.",
  "Manual Golf Rs are the pick.", "6-speed manual, DCC.",
  "2.0L EA888 turbo I4", "292 hp", "≈4.9 s", "≈9.5 L/100 km", 4, "Water pump, carbon buildup.", "Medium", "High", "Mods, water pump.", "golfmk7.com",
  ["volkswagen golf r"], ("volkswagen","golf r"), trim=r"golf ?r|\br\b")
q("gti-mk7", V, r"gti", (2015,2021), "fun", "hatch", "Volkswagen GTI (Mk7)", "Mk7",
  "Possibly the best all-round hot hatch: quick, comfortable, practical. Plaid seats and a 6-speed.",
  "Manual Autobahn and Rabbit editions are nice.", "6-speed manual, Performance Pack.",
  "2.0L turbo I4", "210-228 hp", "≈6 s", "≈8.5 L/100 km", 4, "Water pump/thermostat.", "Low", "Medium", "Mods.", "golfmk7.com",
  ["volkswagen gti 2017 manual"], ("volkswagen","golf gti"))
q("r32-mk4", V, r"r32", (2004,2004), "gem", "hatch", "Volkswagen R32 (Mk4, 2004 only)", "Mk4",
  "A one-year-only (2004 in North America) VR6, 6-speed, AWD Golf, with a soundtrack people still rave about.",
  "One model year, about 5,000 for North America.", "R32 badge, 6-speed manual only.",
  "3.2L VR6", "240 hp", "≈6.4 s", "≈12 L/100 km", 3, "Timing chain guides, Haldex service, coil packs.", "Medium", "Medium",
  "Haldex service, chain noise.", "vwvortex.com", ["vw r32 2004"], ("volkswagen","r32"))
q("corrado", V, r"corrado", (1990,1994), "gem", "coupe", "Volkswagen Corrado", "Corrado",
  "A wedge-shaped VR6 coupe with a pop-up speed spoiler. It's a rare and underrated 90s VW.",
  "Clean VR6 cars are very rare.", "VR6 (1992+), 5-speed.",
  "1.8 supercharged / 2.8 VR6", "158-178 hp", "≈7 s", "≈11 L/100 km", 3, "Electrics, spoiler motor, timing chain.", "Medium", "Low", "Rust, electrics.", "vwvortex.com",
  ["volkswagen corrado"], ("volkswagen","corrado"))
A = "Audi"
q("s4-b5", A, r"\bs4\b|b5", (2000,2002), "gem", "sedan", "Audi S4 (B5)", "B5",
  "A 2.7L twin-turbo V6, quattro and a 6-speed. It's a tuner legend, and clean stock ones are rare.",
  "Stock, documented cars are rare.", "6-speed manual, Avant wagon.",
  "2.7L twin-turbo V6", "250 hp", "≈5.7 s", "≈12.5 L/100 km", 2, "Turbos, timing belt (engine-out-ish), oil leaks.", "High", "Medium",
  "Turbo health, records.", "audizine.com", ["audi s4 b5"], ("audi","s4"), trim=r"\bs4\b")
q("s4-b6", A, r"\bs4\b", (2004,2008), "gem", "sedan", "Audi S4 (B6/B7, V8)", "B6 / B7",
  "A 4.2L V8 in a compact sedan or wagon, with a 6-speed manual. It's wonderfully overkill.",
  "Manual Avants are hard to find.", "6-speed manual, Avant.",
  "4.2L V8", "340 hp", "≈5.1 s", "≈14 L/100 km", 2, "Timing chain guides (engine-out job). Budget accordingly.", "High", "Medium",
  "Timing chain records, PPI.", "audizine.com", ["audi s4 2005","audi s4 avant"], ("audi","s4"), trim=r"\bs4\b")
q("tt-mk1", A, r"\btt\b", (2000,2006), "fun", "coupe", "Audi TT (Mk1)", "8N",
  "A Bauhaus design icon. The 225 quattro with a 6-speed is the one to get.",
  "Clean 225 quattro and 3.2 cars.", "225 hp quattro, 6-speed, or 3.2 VR6.",
  "1.8T I4 / 3.2 VR6", "180-250 hp", "≈6.4 s", "≈10 L/100 km", 3, "Instrument cluster pixels, coolant, timing belt.", "Medium", "Medium", "Cluster, records.", "ttforum.co.uk",
  ["audi tt quattro"], ("audi","tt"))
B = "BMW"
q("z3", B, r"\bz3\b|m roadster|m coupe", (1996,2002), "gem", "sports", "BMW Z3 / M Roadster / M Coupe", "E36/7",
  "BMW's 90s roadster. The 2.8/3.0 sixes are great, and the 'clown shoe' M Coupe is a cult collector car.",
  "M Coupe and M Roadster are collectible.", "2.8 or 3.0 six-cylinder, manual, M models.",
  "1.9 I4 / 2.5-3.2L I6", "138-315 hp", "≈5-8 s", "≈10 L/100 km", 3, "Rear subframe mounts, cooling, top.", "Medium", "Medium",
  "Subframe, top, cooling.", "zpost.com", ["bmw z3","bmw m roadster"], ("bmw","z3"))
q("z4-e85", B, r"\bz4\b", (2003,2008), "fun", "sports", "BMW Z4 (E85/E86)", "E85",
  "A rear-drive roadster with straight-sixes. The 3.0si and Z4 M are the picks.",
  "Z4 M Coupe is the rare one.", "3.0si, manual, Z4 M.",
  "2.5-3.2L I6", "184-330 hp", "≈5-6.5 s", "≈10 L/100 km", 3, "Electric power steering, top motor, cooling.", "Medium", "Medium",
  "Top, EPS, cooling.", "zpost.com", ["bmw z4"], ("bmw","z4"))
q("e39-m5", B, r"\bm5\b", (2000,2003), "icon", "sedan", "BMW M5 (E39)", "E39",
  "A 400 hp V8, 6-speed manual sedan. Often called the best M5 ever.",
  "Prices have risen steadily.", "Any. All are manual.",
  "4.9L S62 V8", "394 hp", "≈4.8 s", "≈15 L/100 km", 3, "VANOS, timing chain guides, cooling.", "High", "High",
  "Records, VANOS, PPI.", "m5board.com", ["bmw m5 e39"], ("bmw","m5"))
q("e9x-335", B, r"335|3 ?series", (2007,2013), "fun", "coupe", "BMW 335i (E90/E92)", "E9x",
  "The twin-turbo N54 335i is torquey, tunable and quick, with an available 6-speed manual.",
  "Manual coupes are the pick.", "6-speed manual, coupe, 2011+ N55.",
  "3.0L N54/N55 turbo I6", "300 hp", "≈5 s", "≈11 L/100 km", 2, "HPFP, injectors, wastegates, water pump (N54).", "High", "Medium",
  "HPFP, injectors, records.", "e90post.com", ["bmw 335i manual"], ("bmw","3 series"), trim=r"335")
q("e92-m3", B, r"\bm3\b", (2008,2013), "icon", "coupe", "BMW M3 (E90/E92)", "E92",
  "The only V8 M3: an 8,400-rpm 4.0L that sounds incredible.",
  "Manual coupes are getting collectible.", "6-speed manual, Competition Package.",
  "4.0L S65 V8", "414 hp", "≈4.5 s", "≈14 L/100 km", 3, "Rod bearings, throttle actuators.", "High", "High", "Rod bearing records.", "m3post.com",
  ["bmw m3 e92"], ("bmw","m3"))
M = "Mercedes-Benz"
q("w123", M, r"w123|300d|240d|300td|300cd|280e|230|300 ?d", (1977,1985), "icon", "sedan", "Mercedes-Benz W123", "W123",
  "The diesel Benz that taxis ran for a million kilometres. Bank-vault build and timeless design.",
  "Rust-free wagons and coupes are rare.", "300D / 300TD wagon, 240D manual.",
  "2.4-3.0L diesel I4/I5", "65-120 hp", "Slow", "≈9-10 L/100 km", 5, "Rust and vacuum lines. Mechanically very tough.", "Low", "Low",
  "Rust, vacuum system.", "peachparts.com", ["mercedes 300d","mercedes w123"], ("mercedes-benz","300"))
q("r129", M, r"\bsl\b|sl ?(320|500|600|55)|500 ?sl|r129", (1990,2002), "gem", "convertible", "Mercedes-Benz SL (R129)", "R129",
  "A beautifully engineered 90s roadster with an automatic roll bar. It's a lot of car for the money now.",
  "SL 600 V12 and late SL 500s.", "SL 500 with records.",
  "3.2 I6 / 5.0 V8 / 6.0 V12", "228-389 hp", "≈6-7 s", "≈14 L/100 km", 3, "Hydraulic top, wiring harness (early), suspension.", "High", "Medium",
  "Top hydraulics, harness, records.", "mbworld.org", ["mercedes sl500","mercedes sl r129"], ("mercedes-benz","sl"))
q("c30", "Volvo", r"c30", (2008,2013), "gem", "hatch", "Volvo C30 T5", "C30",
  "A glass-hatch Volvo with a 227 hp turbo five-cylinder and an available 6-speed. Quirky and stylish.",
  "Manual T5 R-Design cars are uncommon.", "T5, 6-speed, R-Design, Polestar.",
  "2.5L turbo I5", "227 hp", "≈6.2 s", "≈10 L/100 km", 3, "PCV, timing belt.", "Medium", "Medium", "Records, PCV.", "swedespeed.com",
  ["volvo c30"], ("volvo","c30"))
q("850r", "Volvo", r"\b850\b|t-?5r", (1994,1997), "gem", "wagon", "Volvo 850 T-5R / R", "850",
  "The turbo brick that Volvo raced as a wagon in touring cars. The T-5R and R are boxy, fast and charming.",
  "T-5R and 850R are rare.", "T-5R or R, manual.",
  "2.3L turbo I5", "222-250 hp", "≈6.5 s", "≈11 L/100 km", 3, "Auto transmission (R), PCV.", "Medium", "Low", "Records, transmission.", "swedespeed.com",
  ["volvo 850 r","volvo 850 t5"], ("volvo","850"))
q("saab95", "Saab", r"9-?5", (2002,2009), "gem", "wagon", "Saab 9-5 Aero", "OG 9-5",
  "A turbo Saab wagon with 250 hp. A comfortable, quirky sleeper.",
  "Manual Aero wagons are rare.", "Aero, manual, wagon.",
  "2.3L turbo I4", "250-260 hp", "≈6.9 s", "≈11 L/100 km", 3, "Oil sludge (pre-2004 PCV), DI cassette.", "Medium", "Low", "PCV update, records.", "saabcentral.com",
  ["saab 9-5 aero"], ("saab","9-5"), trim=r"aero")
q("elise", "Lotus", r"elise|exige", (2005,2011), "icon", "sports", "Lotus Elise / Exige", "S2",
  "A featherweight Lotus with a Toyota 2ZZ engine. One of the purest driving machines ever sold here.",
  "Rare in Canada.", "Sport/Touring packs, Exige S.",
  "1.8L Toyota 2ZZ I4 (supercharged on some)", "190-257 hp", "≈4.5 s", "≈8.5 L/100 km", 4, "Reliable Toyota engine; clamshell damage is costly.", "Medium", "High",
  "Accident damage, clamshell.", "lotustalk.com", ["lotus elise"], ("lotus","elise"))
q("fiat124", "Fiat", r"124|abarth", (2017,2020), "fun", "sports", "Fiat 124 Spider (Abarth)", "348",
  "An Italian-styled, turbocharged sibling of the ND Miata. The Abarth with a manual sounds great.",
  "Abarth manuals are the pick.", "Abarth, 6-speed manual.",
  "1.4L turbo I4", "160-164 hp", "≈6.8 s", "≈8 L/100 km", 4, "Miata chassis, and the Fiat engine is OK.", "Medium", "Medium", "Top, mods.", "fiatspider.com",
  ["fiat 124 spider abarth"], ("fiat","124 spider"))
q("disco", "Land Rover", r"discovery", (1994,2004), "fun", "suv", "Land Rover Discovery I / II", "LJ / L318",
  "Boxy British overlander with stepped roof and alpine windows. Charming and very capable.",
  "Clean rust-free ones are rare.", "Discovery I, manual, or II with SLS.",
  "3.9-4.6L V8 / 2.5 TDI", "180-217 hp", "≈11 s", "≈18 L/100 km", 2, "Head gaskets (Rover V8), rust, leaks.", "High", "Medium",
  "Head gaskets, rust, frame.", "discoweb.org", ["land rover discovery"], ("land rover","discovery"))
q("montero", "Mitsubishi", r"montero|pajero", (1992,2006), "gem", "suv", "Mitsubishi Montero / Pajero", "V20 / V60",
  "Dakar-winning 4x4 with Super Select 4WD. An underrated 4Runner and Land Cruiser alternative.",
  "Clean imports and Limiteds.", "Super Select 4WD, Limited, diesel imports.",
  "3.0-3.8L V6 / 2.8-3.2 diesel", "150-215 hp", "≈10 s", "≈15 L/100 km", 3, "Rust, timing belt.", "Medium", "Low", "Rust, timing belt.", "montero-forum.com",
  ["mitsubishi montero","mitsubishi pajero"], ("mitsubishi","montero"))
q("samurai", "Suzuki", r"samurai|sj4|sidekick|vitara", (1986,1998), "fun", "suv", "Suzuki Samurai / Sidekick", "SJ / ET",
  "A tiny, light, unstoppable 4x4. Go-kart off-roading.",
  "Rust-free Samurais are rare.", "Samurai, Sidekick Sport.",
  "1.3-1.6L I4", "63-120 hp", "Slow", "≈9 L/100 km", 4, "Rust; simple mechanicals.", "Low", "Low", "Rust, frame.", "zuksonly.com",
  ["suzuki samurai","suzuki sidekick"], ("suzuki","samurai"))
q("jimny", "Suzuki", r"jimny|jb23|jb43|ja11|ja12|ja22", (1990,2011), "gem", "suv", "Suzuki Jimny (JDM import)", "JA / JB23 / JB43",
  "A tiny, body-on-frame 4x4 with a real transfer case and solid axles. It's a mountain goat off-road, cheap to run, and nothing else in Canada looks like it. Never sold here new, so every one is an import.",
  "Rare. Only imports under Canada's 15-year rule, so expect a handful in Ontario at a time, usually from import dealers.",
  "JB23 (kei turbo) or JB43 (1.3L, more usable on highways). Check whether it's right-hand drive and if the importer did the Canadian inspection.",
  "658cc turbo 3-cyl (JB23) or 1.3L 4-cyl (JB43)", "≈63–85 hp", "≈15+ s", "≈7–8 L/100 km", 4,
  "Simple and tough. Rust (frame, floors, body mounts) is the big killer. Parts come from import specialists or Japan, so expect waits.",
  "Low", "Varies. Some insurers charge more for (or won't cover) right-hand-drive imports, so get a quote first.",
  "Frame and floor rust, import paperwork (RIV/inspection), RHD, turbo health on JB23, highway comfort.", "jimnyforum.com", ["suzuki jimny"], ("suzuki","jimny"))
q("genesis-coupe", "Hyundai", r"genesis ?coupe|genesis", (2010,2016), "fun", "coupe", "Hyundai Genesis Coupe 3.8", "BK",
  "A rear-drive V6 coupe with a 6-speed. A lot of performance for little money.",
  "Clean 3.8 Track manuals.", "3.8 Track, 6-speed manual.",
  "2.0T I4 / 3.8L V6", "210-348 hp", "≈5.5 s", "≈11 L/100 km", 3, "Clutch, 6-speed synchros (early).", "Low", "High", "Mods, abuse.", "genesiscoupeforums.com",
  ["hyundai genesis coupe 3.8"], ("hyundai","genesis coupe"), trim=r"coupe")
q("veloster-n", "Hyundai", r"veloster", (2019,2022), "fun", "hatch", "Hyundai Veloster N", "JS",
  "Hyundai's first N car: a pops-and-bangs turbo hot hatch with a 6-speed and a three-door body.",
  "Performance Pack manuals.", "Performance Pack, manual.",
  "2.0L turbo I4", "250-275 hp", "≈5.5 s", "≈9.5 L/100 km", 4, "Generally good.", "Medium", "High", "Mods.", "velostern.com",
  ["hyundai veloster n"], ("hyundai","veloster n"), trim=r"\bn\b")


# ---- variety pack: cheaper, interesting cars across many more makes/models (first-car friendly) ----
BODIES2 = {}
def n(id, make, rx, y, tier, body, name, code, why, rare, spot, eng, hp, z60, fuel, rel, relNote, run, ins, check, forum, kq, at, bodies, trim=None):
    q(id, make, rx, y, tier, body, name, code, why, rare, spot, eng, hp, z60, fuel, rel, relNote, run, ins, check, forum, kq, at, trim=trim)
    BODIES2[id] = bodies
n("fit-ge","Honda",r"\bfit\b",(2009,2014),"fun","hatch","Honda Fit (2nd gen)","GE8","A tiny hatch with a huge, flexible cabin (Magic Seats) and a slick 5-speed. Cheap, nearly unkillable and more fun than it has any right to be.","Very common. The Sport manual is the one to find.","Sport with the 5-speed manual.","1.5L i4","117 hp","≈9 s","≈6.5 L/100 km",5,"Honda-simple. Ignition coils and AC compressors are the usual items.","Low","Low","Rear-arch rust, AC, clutch on manuals.","fitfreak.net",["honda fit"],("honda","fit"),"hatch")
n("insight-1","Honda",r"insight",(2000,2006),"gem","hatch","Honda Insight (1st gen)","ZE1","An aluminum two-seat hybrid teardrop with a 5-speed. Looks like a spaceship, sips fuel, and has a real cult following.","Rare and getting collectible.","5-speed manual with a healthy (or replaced) hybrid battery.","1.0L 3-cyl + IMA hybrid","73 hp","≈11 s","≈4 L/100 km",3,"Engine is tough. The hybrid battery is the known weak point; new packs exist.","Low","Low","IMA warning lights, battery age, corrosion on the aluminum body. Avoid the CVT.","insightcentral.net",["honda insight 2001","honda insight 2004"],("honda","insight"),"hatch")
n("crz","Honda",r"cr-?z\b",(2011,2016),"fun","hatch","Honda CR-Z","ZF1","A modern CR-X tribute: two seats, a hybrid assist motor, and a 6-speed manual.","Uncommon, manuals more so.","6-speed manual.","1.5L i4 hybrid","122–130 hp","≈8.5 s","≈6 L/100 km",4,"Solid. The hybrid battery ages like any other.","Low","Low","Hybrid battery health, clutch.","crzforum.com",["honda cr-z"],("honda","cr-z"),"hatch")
n("accord-v6","Honda",r"accord",(2008,2012),"fun","coupe","Honda Accord V6 (8th gen)","CS2","A comfy, roomy Honda with a 271 hp V6, and the coupe could be had with a 6-speed manual. A sleeper.","Common; the V6 6-speed coupe is rare.","EX-L V6 coupe with the 6-speed.","3.5L V6","271 hp","≈5.9 s","≈10 L/100 km",4,"Reliable. Watch for VCM-related oil burning on automatics.","Med","Med","Oil consumption, motor mounts, timing belt (due ~170,000 km).","driveaccord.net",["honda accord coupe v6"],("honda","accord"),"coupe sedan",trim=r"v6")
n("integra-da","Acura",r"integra",(1990,1993),"fun","hatch","Acura Integra (2nd gen)","DA9 / DB1","The early-90s Integra: a revvy DOHC engine in a light, simple chassis. A cheap way into classic Honda.","Getting hard to find clean.","GS-R (1992-93) with the 5-speed.","1.8L DOHC i4","130–160 hp","≈8 s","≈8 L/100 km",4,"Tough engines. Rust and theft are the bigger threats.","Low","Med","Rust (rear arches, rockers), theft history, timing belt.","integra.net",["acura integra 1991","acura integra 1993"],("acura","integra"),"hatch sedan")
n("tl-3g","Acura",r"\btl\b",(2004,2008),"fun","sedan","Acura TL (3rd gen)","UA6","A well-built sport sedan with a 258 hp V6, offered with a 6-speed manual. Great value used.","Common; 6-speeds are the gem.","6-speed manual with Brembo brakes.","3.2L V6","258 hp","≈6.5 s","≈10.5 L/100 km",4,"Strong. Automatic transmissions are the weak point; manuals are bulletproof.","Med","Med","Auto trans health, timing belt, nav screen pixels.","acurazine.com",["acura tl 2005","acura tl 6 speed"],("acura","tl"),"sedan")
n("cl-types","Acura",r"\bcl\b",(2001,2003),"gem","coupe","Acura CL Type-S","YA4","A sleek V6 coupe; the 2003 Type-S came with a 6-speed manual that few people know about.","Rare, especially the 6-speed.","2003 Type-S 6-speed.","3.2L V6","260 hp","≈6.5 s","≈10.5 L/100 km",3,"Engine is great. Automatics fail often, so prefer a manual or a replaced trans.","Med","Med","Transmission, timing belt.","acurazine.com",["acura cl type s"],("acura","cl"),"coupe",trim=r"type ?-?s")
n("legend-2","Acura",r"legend",(1991,1995),"gem","coupe","Acura Legend (2nd gen)","KA7 / KA8","Honda's 90s flagship. The coupe with a 6-speed is a forgotten luxury sports car.","Rare clean.","LS or GS coupe with the 6-speed.","3.2L V6","200–230 hp","≈7.5 s","≈11 L/100 km",4,"Durable. Parts are getting scarcer.","Med","Low","Rust, timing belt, climate control.","acuralegend.org",["acura legend"],("acura","legend"),"coupe sedan")
n("prelude-4","Honda",r"prelude",(1992,1996),"fun","coupe","Honda Prelude (4th gen)","BB1 / BB4","Wide, low and futuristic for '92, with a dash like a cockpit and available four-wheel steering.","Uncommon now.","VTEC (H22) with the 5-speed.","2.2L i4 (VTEC)","160–190 hp","≈7 s","≈9 L/100 km",4,"Tough. H22s can burn some oil.","Low","Med","Rust, oil use, 4WS function.","preludeonline.com",["honda prelude 1994"],("honda","prelude"),"coupe")
n("civic-si9","Honda",r"civic",(2012,2015),"fun","coupe","Honda Civic Si (9th gen)","FB6 / FG4","Manual-only Si with a torquey 2.4L and a helical limited-slip diff. A great cheap daily.","Common.","Coupe or sedan, both manual.","2.4L i4","201–205 hp","≈6.5 s","≈8 L/100 km",5,"Very reliable.","Low","Med","Clutch, modifications.","9thgencivic.com",["honda civic si 2013"],("honda","civic"),"coupe sedan",trim=r"\bsi\b")
n("civic-si10","Honda",r"civic",(2017,2020),"fun","coupe","Honda Civic Si (10th gen)","FC3 / FC1","Turbo, manual-only and sharp-handling, with a limited-slip diff. A modern hot compact at a used price.","Common.","Coupe or sedan, both manual.","1.5L turbo i4","205 hp","≈6.5 s","≈7.5 L/100 km",4,"Reliable. Early 1.5T oil-dilution issue in cold climates.","Low","Med","Oil level/fuel smell (oil dilution), clutch, modifications.","civicx.com",["honda civic si 2018"],("honda","civic"),"coupe sedan",trim=r"\bsi\b")
n("ridgeline-1","Honda",r"ridgeline",(2006,2014),"fun","truck","Honda Ridgeline (1st gen)","YK1","A unibody pickup with a lockable in-bed trunk and a dual-action tailgate. Weird, clever and very reliable.","Common.","RTL with the in-bed trunk dry and working.","3.5L V6","250 hp","≈8 s","≈13 L/100 km",4,"Solid. Timing belt and rear diff fluid are the services to check.","Med","Med","Timing belt, rear diff service, frame rust (minor).","ridgelineownersclub.com",["honda ridgeline 2008"],("honda","ridgeline"),"truck")
n("previa","Toyota",r"previa",(1991,1997),"gem","van","Toyota Previa","XR10 / XR20","A mid-engined egg of a minivan, engine under the front seats. Supercharged from '94, and All-Trac AWD was optional. Peak 90s weird.","Uncommon now.","S/C All-Trac.","2.4L i4 (supercharged 1994-97)","138–158 hp","≈11–13 s","≈12 L/100 km",4,"Legendary durability. The supercharger and tight engine access are the pain points.","Med","Low","Rust, supercharger noise, AWD viscous coupling.","previaclub.com",["toyota previa"],("toyota","previa"),"van")
n("celica-6","Toyota",r"celica",(1994,1999),"fun","coupe","Toyota Celica (6th gen)","ST20x","The rounded, quad-headlight 90s Celica. Light, reliable and cheap; a GT with the 5-speed is the pick.","Uncommon clean.","GT 5-speed, or a convertible.","2.2L i4","135 hp","≈8.5 s","≈8.5 L/100 km",5,"Very reliable.","Low","Low","Rust (rear arches), oil leaks.","celicahobby.com",["toyota celica 1997"],("toyota","celica"),"coupe hatch convertible")
n("mr2-aw11","Toyota",r"mr ?2",(1985,1989),"gem","coupe","Toyota MR2 (1st gen)","AW11","Toyota's first mid-engine car: a tiny wedge with the AE86's 4A-GE engine and go-kart handling.","Rare clean; rust took most of them.","Supercharged (1988-89) or a clean 5-speed.","1.6L 4A-GE i4 (supercharged available)","112–145 hp","≈8 s","≈8 L/100 km",4,"Tough engine. Rust and age are the issues.","Low","Med","Rust (rockers, trunk), T-top leaks, cooling.","mr2oc.com",["toyota mr2 1987","toyota mr2 aw11"],("toyota","mr2"),"coupe")
n("t100","Toyota",r"t100",(1993,1998),"fun","truck","Toyota T100","XCK1","Toyota's first bigger pickup: Tacoma toughness with a bigger box and a V6 that runs forever.","Uncommon now.","SR5 V6 4x4.","3.4L V6","190 hp","≈10 s","≈14 L/100 km",5,"Bulletproof. Frame rust is the enemy.","Low","Low","Frame rust, ball joints.","tacomaworld.com",["toyota t100"],("toyota","t100"),"truck")
n("prado","Toyota",r"prado|land ?cruiser",(1996,2009),"gem","suv","Toyota Land Cruiser Prado (import)","J90 / J120","The 'light' Land Cruiser sold everywhere except here: 4Runner-tough with Land Cruiser badges. Every one is an import.","Rare in Ontario.","Diesel 3.0 or the V6, with records from the importer.","3.0L turbo-diesel or 3.4/4.0L V6","≈160–250 hp","≈11 s","≈11 L/100 km",5,"Extremely durable. Parts can take time.","Med","Varies; get a quote (often RHD)","Rust, import paperwork, RHD.","ih8mud.com",["land cruiser prado"],None,"suv",trim=r"prado")
n("cressida","Toyota",r"cressida",(1989,1992),"gem","sedan","Toyota Cressida (MX83)","MX83","A rear-drive Toyota sedan with the Supra's 7M-GE inline-six. A quiet sleeper and drift-scene favourite.","Rare.","Clean, rust-free and stock.","3.0L 7M-GE i6","190 hp","≈8.5 s","≈12 L/100 km",4,"Strong if the head gasket has been done.","Low","Low","Head gasket, rust, interior wear.","cressida.org",["toyota cressida"],("toyota","cressida"),"sedan")
n("200sx-ser","Nissan",r"200 ?sx",(1995,1998),"fun","coupe","Nissan 200SX SE-R (B14)","B14","A cheap, light coupe with the SR20DE and a 5-speed. A classic budget track car.","Uncommon.","SE-R with the SR20DE.","2.0L SR20DE i4","140 hp","≈7.5 s","≈8 L/100 km",4,"SR20s are tough.","Low","Med","Rust, oil leaks.","sr20forum.com",["nissan 200sx"],("nissan","200sx"),"coupe",trim=r"se-?r")
n("sentra-b13","Nissan",r"sentra",(1991,1994),"gem","sedan","Nissan Sentra SE-R (B13)","B13","A legendary 90s giant-killer: an SR20DE, a limited-slip diff and a light body.","Rare.","Stock SE-R.","2.0L SR20DE i4","140 hp","≈7.5 s","≈8 L/100 km",4,"Tough if maintained.","Low","Med","Rust, LSD, clutch.","sr20forum.com",["nissan sentra se-r"],("nissan","sentra"),"sedan coupe",trim=r"se-?r")
n("nx","Nissan",r"\bnx\b|nx ?2000|nx ?1600",(1991,1993),"gem","coupe","Nissan NX1600 / NX2000","B13","A quirky T-top coupe; the NX2000 shares the SE-R's SR20DE. Very rare now.","Very rare.","NX2000 5-speed.","1.6–2.0L i4","110–140 hp","≈8 s","≈8 L/100 km",4,"Simple and tough.","Low","Low","Rust, T-top seals.","sr20forum.com",["nissan nx"],("nissan","nx"),"coupe")
n("maxima-5","Nissan",r"maxima",(2000,2003),"fun","sedan","Nissan Maxima (5th gen)","A33","The 'four-door sports car' with the VQ V6, and a 6-speed manual on the SE.","Common; manuals rare.","SE 6-speed.","3.0–3.5L V6","222–255 hp","≈6.5 s","≈11 L/100 km",4,"VQ engines are tough.","Low","Med","Rust, coil packs, motor mounts.","maxima.org",["nissan maxima 2002"],("nissan","maxima"),"sedan")
n("pathfinder-r50","Nissan",r"pathfinder",(1996,2004),"fun","suv","Nissan Pathfinder (R50)","R50","A cheap, capable 4x4 with a durable V6, a cheaper alternative to a 4Runner.","Common.","LE 4x4.","3.3–3.5L V6","168–250 hp","≈10 s","≈14 L/100 km",4,"Durable. Frame rust is the big check.","Low","Low","Frame rust, timing belt (3.3), 4x4 function.","nissanforums.com",["nissan pathfinder 2002"],("nissan","pathfinder"),"suv")
n("hardbody","Nissan",r"hardbody|\bpick ?up\b|\btruck\b|d21",(1986,1997),"fun","truck","Nissan Hardbody (D21)","D21","A tiny, simple, tough pickup. Cheap fun and endless off-road builds.","Uncommon clean.","V6 4x4 king cab.","2.4L i4 / 3.0L V6","106–153 hp","≈11 s","≈12 L/100 km",4,"Tough. Rust everywhere is the risk.","Low","Low","Frame and bed rust.","nissanforums.com",["nissan hardbody","nissan pickup 1995"],("nissan","pickup"),"truck")
n("frontier-1","Nissan",r"frontier",(1998,2004),"fun","truck","Nissan Frontier (1st gen)","D22","Small pickup with a cult following; the supercharged V6 Desert Runner is a hoot.","Common.","Supercharged V6 or a clean 4x4.","2.4L i4 / 3.3L V6 (supercharged available)","143–210 hp","≈9 s","≈13 L/100 km",4,"Tough. Frame rust on some.","Low","Low","Frame rust, timing belt (V6).","nissanfrontier.com",["nissan frontier 2003"],("nissan","frontier"),"truck")
n("cube","Nissan",r"\bcube\b",(2009,2014),"fun","wagon","Nissan Cube","Z12","An asymmetric box with a hot-tub-style interior. Charming, practical and cheap.","Common.","S or SL; manuals exist.","1.8L i4","122 hp","≈10 s","≈7.5 L/100 km",4,"Reliable; CVT is the weak point.","Low","Low","CVT health.","cubeforum.com",["nissan cube"],("nissan","cube"),"wagon")
n("figaro","Nissan",r"figaro",(1991,1991),"gem","convertible","Nissan Figaro (import)","FK10","A retro little canvas-top from Nissan's Pike factory: pure 1950s style on a Micra base. A head-turner everywhere.","Rare; imports only.","Clean, rust-free, with a good roof.","1.0L turbo i4","76 hp","≈14 s","≈7 L/100 km",3,"Simple, but parts come from Japan.","Low","Varies (RHD)","Rust, roof condition, import paperwork.","figaroclub.co.uk",["nissan figaro"],("nissan","figaro"),"convertible")
n("mx6","Mazda",r"mx-?6",(1993,1997),"fun","coupe","Mazda MX-6 (2nd gen)","GE","A sleek coupe with a tiny 2.5L V6 that sounds wonderful. Sister car of the Probe GT.","Uncommon.","LS V6 5-speed.","2.0L i4 / 2.5L V6","114–164 hp","≈7.5 s","≈9.5 L/100 km",3,"Engine OK; rust and auto trans are the issues.","Low","Low","Rust, auto transmission.","mx6.com",["mazda mx-6"],("mazda","mx-6"),"coupe")
n("probe-2","Ford",r"probe",(1993,1997),"fun","hatch","Ford Probe (2nd gen)","GE","A Mazda under the skin. The GT gets the sweet 2.5L V6 and a sharp chassis.","Uncommon.","GT 5-speed.","2.0L i4 / 2.5L V6","118–164 hp","≈7.5 s","≈9.5 L/100 km",3,"Mazda mechanicals; rust is the enemy.","Low","Low","Rust, auto trans.","probetalk.com",["ford probe"],("ford","probe"),"hatch")
n("protege5","Mazda",r"protege ?5|protegé ?5|protege5",(2002,2003),"fun","wagon","Mazda Protegé5","BJ","A small, sharp-handling hatch-wagon, the spiritual ancestor of the Mazda3 hatch.","Uncommon now.","5-speed manual.","2.0L i4","130 hp","≈9 s","≈8 L/100 km",4,"Reliable. Rust is the issue.","Low","Low","Rust (rear arches), rear wheel bearings.","mazda3forums.com",["mazda protege5"],("mazda","protege5"),"wagon")
n("mazda3-bk","Mazda",r"mazda ?3\b",(2004,2009),"fun","hatch","Mazda3 (1st gen)","BK","The car that made cheap compacts fun again. Light, eager and great with a manual.","Very common.","Sport hatch with the 2.3L and a manual.","2.0–2.3L i4","148–156 hp","≈8 s","≈8 L/100 km",4,"Reliable engines; rust is the enemy.","Low","Low","Rust (rear arches, subframe), motor mounts.","mazda3forums.com",["mazda 3 hatchback 2007"],("mazda","mazda3"),"hatch sedan")
n("mazda6-wagon","Mazda",r"mazda ?6\b",(2004,2007),"gem","wagon","Mazda6 wagon (1st gen)","GG / GY","A sporty mid-size wagon, available with a V6 and even a 5-speed manual. Rare and underrated.","Rare.","V6 wagon, manual if you can find one.","2.3L i4 / 3.0L V6","160–220 hp","≈7.5 s","≈10 L/100 km",3,"OK; rust and V6 water pump are the issues.","Low","Low","Rust, water pump (V6), auto trans.","mazda6club.com",["mazda 6 wagon"],("mazda","mazda6"),"wagon",trim=r"wagon|sport ?wagon")
n("mazda5","Mazda",r"mazda ?5\b",(2006,2015),"fun","van","Mazda5","CR / CW","A small minivan with sliding doors that handles like a Mazda, and it came with a manual. Peak practical-enthusiast.","Common; manuals rarer.","GS with the manual.","2.3–2.5L i4","153–157 hp","≈9.5 s","≈9 L/100 km",3,"Mechanically fine; rust is common.","Low","Low","Rust (rear arches, rockers), rear brakes.","mazda5forums.com",["mazda 5"],("mazda","mazda5"),"van")
n("impreza-rs","Subaru",r"impreza",(1998,2001),"fun","coupe","Subaru Impreza 2.5RS (GC8)","GC8","The rally-era Impreza look without WRX prices: AWD, a boxer engine and a light body.","Uncommon clean.","2-door 2.5RS 5-speed.","2.5L flat-4","165 hp","≈7.5 s","≈9.5 L/100 km",3,"Head gaskets on the 2.5L are the known issue.","Low","Med","Head gaskets, rust (rear arches), modifications.","nasioc.com",["subaru impreza rs"],("subaru","impreza"),"coupe sedan",trim=r"2\.5 ?rs|\brs\b")
n("outback-xt","Subaru",r"outback",(2005,2009),"fun","wagon","Subaru Outback XT","BP","A lifted wagon with the WRX-family turbo engine, available with a manual. Sleeper of the year.","Uncommon.","XT 5-speed.","2.5L turbo flat-4","243–250 hp","≈6 s","≈11 L/100 km",3,"Turbo needs care; oil feed lines and banjo bolts.","Med","Med","Turbo health, oil leaks, head gaskets.","subaruoutback.org",["subaru outback xt"],("subaru","outback"),"wagon",trim=r"\bxt\b|turbo")
n("forester-sf","Subaru",r"forester",(1998,2002),"fun","suv","Subaru Forester (1st gen)","SF","A boxy, honest AWD wagon. Cheap, capable in snow, and very 90s Subaru.","Common.","5-speed with records.","2.5L flat-4","165 hp","≈9 s","≈10 L/100 km",3,"Head gaskets are the known weak point.","Low","Low","Head gaskets, rust.","subaruforester.org",["subaru forester 2001"],("subaru","forester"),"suv wagon")
n("eclipse-2g","Mitsubishi",r"eclipse",(1995,1999),"fun","coupe","Mitsubishi Eclipse (2nd gen)","D3x","The 90s tuner icon: the GSX packs a 4G63 turbo and AWD.","Uncommon clean.","GSX (turbo AWD) 5-speed.","2.0L i4 / 2.0L turbo i4","140–210 hp","≈6.5 s","≈9.5 L/100 km",3,"4G63 is strong; many have been abused.","Low","High (turbo)","Crank walk (late 2G), modifications, rust.","dsmtuners.com",["mitsubishi eclipse gsx","mitsubishi eclipse 1997"],("mitsubishi","eclipse"),"coupe convertible")
n("3000gt","Mitsubishi",r"3000 ?gt",(1991,1999),"gem","coupe","Mitsubishi 3000GT","Z16A","Active aero, AWD, twin turbos and four-wheel steering on the VR-4: a 90s tech showcase.","Uncommon.","VR-4 or a clean SL.","3.0L V6 (twin-turbo on VR-4)","222–320 hp","≈5 s (VR-4)","≈13 L/100 km",3,"Complex; timing belts and electronics need a specialist.","High","High","Timing belt, ECS/active aero function, rust.","3si.org",["mitsubishi 3000gt"],("mitsubishi","3000gt"),"coupe")
n("lancer-ra","Mitsubishi",r"lancer",(2009,2015),"fun","sedan","Mitsubishi Lancer Ralliart","CY4A","A detuned Evo X: the turbo engine and AWD at a much lower price.","Uncommon.","Sedan or Sportback with records.","2.0L turbo i4","237 hp","≈5.5 s","≈11 L/100 km",3,"Dual-clutch trans needs fluid changes.","Med","High","TC-SST transmission service, modifications.","evolutionm.net",["mitsubishi lancer ralliart"],("mitsubishi","lancer"),"sedan hatch",trim=r"ralliart")
n("focus-svt","Ford",r"focus",(2002,2004),"gem","hatch","Ford Focus SVT","DAW","A Cosworth-tuned engine and a 6-speed in a cheap hatch. A forgotten hot hatch.","Rare.","Stock SVT with the 6-speed.","2.0L Zetec i4","170 hp","≈7.5 s","≈9 L/100 km",3,"Engine OK; the Getrag 6-speed and rust are the checks.","Low","Med","Transmission, rust.","focussvt.com",["ford focus svt"],("ford","focus"),"hatch",trim=r"svt")
n("contour-svt","Ford",r"contour",(1998,2000),"gem","sedan","Ford Contour SVT","CD4","A V6 sport sedan with a manual and a European chassis. A true sleeper.","Rare.","Stock with the 5-speed.","2.5L V6","195–200 hp","≈7.5 s","≈10.5 L/100 km",3,"Engine is sweet; rust kills most.","Low","Low","Rust, cooling system.","svtperformance.com",["ford contour svt"],("ford","contour"),"sedan",trim=r"svt")
n("tbird-sc","Ford",r"thunderbird",(1989,1995),"gem","coupe","Ford Thunderbird Super Coupe","MN12","A supercharged V6, independent rear suspension and a manual option. A big comfy sport coupe.","Rare.","SC with the 5-speed.","3.8L supercharged V6","210–230 hp","≈7 s","≈13 L/100 km",3,"Head gaskets and supercharger need checking.","Med","Low","Head gaskets, supercharger, rust.","tccoa.com",["ford thunderbird super coupe"],("ford","thunderbird"),"coupe",trim=r"super ?coupe|\bsc\b")
n("tbird-11","Ford",r"thunderbird",(2002,2005),"fun","convertible","Ford Thunderbird (retro)","SN95 T-bird","A retro two-seat convertible with a Jaguar-derived V8. A cruiser, not a racer.","Uncommon.","Low-km car with the hardtop.","3.9L V8","252–280 hp","≈7 s","≈13 L/100 km",4,"Reliable.","Med","Low","Hardtop included, top condition.","tbirdnest.org",["ford thunderbird 2002"],("ford","thunderbird"),"convertible")
n("flex","Ford",r"\bflex\b",(2009,2019),"fun","wagon","Ford Flex","D4","A giant, flat-roofed box that looks like nothing else. The EcoBoost AWD is a 355 hp sleeper.","Common.","EcoBoost Limited AWD.","3.5L V6 / 3.5L EcoBoost V6","262–365 hp","≈6.5 s (EcoBoost)","≈13 L/100 km",3,"Water pump on the V6 is internal and pricey.","Med","Low","Water pump, PTU (AWD), rust.","fordflex.net",["ford flex"],("ford","flex"),"wagon suv")
n("taurus-sho","Ford",r"taurus",(1989,1995),"gem","sedan","Ford Taurus SHO (1st gen)","SHO","A family sedan with a Yamaha-built, 8,000-rpm V6 and a manual. One of the great sleepers.","Rare.","5-speed SHO.","3.0L Yamaha V6","220 hp","≈6.8 s","≈12 L/100 km",3,"Engine is special and needs valve adjustments.","Med","Low","Valve adjustment, rust, clutch.","shoforum.com",["ford taurus sho"],("ford","taurus"),"sedan",trim=r"sho")
n("bronco-ii","Ford",r"bronco",(1984,1990),"fun","suv","Ford Bronco II","U14","The smaller, cheaper Bronco. Simple, short and fun off-road.","Uncommon clean.","4x4 with the 2.9L V6.","2.8–2.9L V6","115–140 hp","≈12 s","≈14 L/100 km",3,"Simple; rust is the issue.","Low","Low","Rust, 4x4 function.","broncozone.com",["ford bronco ii"],("ford","bronco ii"),"suv",trim=r"bronco ?ii|bronco 2\b")
n("hhr-ss","Chevrolet",r"hhr",(2008,2010),"fun","wagon","Chevrolet HHR SS","HHR SS","A retro panel-wagon with the Cobalt SS turbo engine. Weird, fast and cheap.","Rare.","SS with the 5-speed.","2.0L turbo i4","260 hp","≈6.3 s","≈10 L/100 km",3,"Ecotec is tough; check for modifications.","Low","Med","Rust, timing chain, modifications.","hhrforum.com",["chevrolet hhr ss"],("chevrolet","hhr"),"wagon",trim=r"\bss\b")
n("impala-ss","Chevrolet",r"impala",(1994,1996),"gem","sedan","Chevrolet Impala SS (1994-96)","B-body","A blacked-out, LT1-powered full-size sedan. The 90s muscle sedan.","Uncommon.","Stock, black or dark cherry.","5.7L LT1 V8","260 hp","≈7 s","≈14 L/100 km",4,"LT1 is tough; Optispark is the weak point.","Med","Med","Optispark, rust (rear wheel wells).","impalassforum.com",["chevrolet impala ss 1995"],("chevrolet","impala"),"sedan",trim=r"\bss\b")
n("caprice","Chevrolet",r"caprice",(1991,1996),"fun","sedan","Chevrolet Caprice (1991-96)","B-body","The bathtub Caprice: huge, comfy, and with an LT1 in the later cars, including the 9C1 police car and a wagon.","Uncommon.","9C1 or an LT1 wagon.","5.0–5.7L V8","170–260 hp","≈8 s","≈15 L/100 km",4,"Tough.","Med","Low","Rust, Optispark (LT1).","impalassforum.com",["chevrolet caprice"],("chevrolet","caprice"),"sedan wagon")
n("s10","Chevrolet",r"s-?10",(1994,2004),"fun","truck","Chevrolet S-10 (2nd gen)","GMT325","A cheap small truck with endless parts; the ZR2 package is a factory off-roader.","Common.","ZR2 or a 4.3L V6.","2.2L i4 / 4.3L V6","118–190 hp","≈9 s","≈12 L/100 km",3,"Simple; rust is the issue.","Low","Low","Frame and brake-line rust.","s10forum.com",["chevrolet s10"],("chevrolet","s-10"),"truck")
n("el-camino","Chevrolet",r"el ?camino",(1978,1987),"gem","truck","Chevrolet El Camino (5th gen)","G-body","Half car, half truck, all 80s. Easy to work on and endlessly cool.","Uncommon.","SS or a clean V8.","3.8L V6 / 5.0–5.7L V8","110–180 hp","≈10 s","≈15 L/100 km",3,"Simple; rust is everything.","Med","Low","Frame and bed rust.","elcaminocentral.com",["chevrolet el camino"],("chevrolet","el camino"),"truck")
n("monte-ss","Chevrolet",r"monte ?carlo",(1983,1988),"gem","coupe","Chevrolet Monte Carlo SS (1983-88)","G-body","The 80s NASCAR-tribute coupe with a small-block V8.","Uncommon clean.","Stock SS, aero-coupe if possible.","5.0L V8","150–180 hp","≈8.5 s","≈15 L/100 km",3,"Simple, cheap parts.","Low","Med","Rust (frame, rear window), modifications.","gbodyforum.com",["chevrolet monte carlo ss"],("chevrolet","monte carlo"),"coupe",trim=r"\bss\b")
n("astro","Chevrolet",r"astro",(1985,2005),"fun","van","Chevrolet Astro (AWD available)","M-van","A rear-drive, body-on-frame minivan, with AWD available. The ultimate cheap camper or shop van.","Common.","AWD with the 4.3L.","4.3L V6","165–190 hp","≈11 s","≈15 L/100 km",3,"Tough drivetrain; rust is the issue.","Low","Low","Rust, AWD transfer case.","astrosafari.com",["chevrolet astro"],("chevrolet","astro"),"van")
n("ion-rl","Saturn",r"\bion\b",(2004,2007),"fun","coupe","Saturn Ion Red Line","Ion Red Line","A supercharged hot compact with quirky rear-hinged doors. Cheap fun.","Rare.","Stock Red Line.","2.0L supercharged i4","205 hp","≈6 s","≈10 L/100 km",3,"Engine is strong; interiors are cheap.","Low","Med","Supercharger, rust.","saturnionredline.com",["saturn ion red line"],("saturn","ion"),"coupe",trim=r"red ?line")
n("dakota-rt","Dodge",r"dakota",(1998,2003),"gem","truck","Dodge Dakota R/T","AN","A small pickup with a 5.9L V8 and a lowered stance. A muscle truck.","Rare.","Stock R/T.","5.9L V8","250 hp","≈7 s","≈16 L/100 km",3,"Tough V8; rust is the issue.","Med","Med","Rust, rear diff, ball joints.","dakota-rt.com",["dodge dakota r/t"],("dodge","dakota"),"truck",trim=r"r/?t\b")
n("magnum","Dodge",r"magnum",(2005,2008),"fun","wagon","Dodge Magnum","LX","A chopped-roof wagon, with a Hemi V8 in the R/T and SRT8. Gangster style meets cargo space.","Uncommon.","R/T Hemi.","2.7–6.1L V6/V8","190–425 hp","≈6 s (R/T)","≈13 L/100 km",3,"Hemi tick and front-end parts are the checks.","Med","Med","Front suspension, Hemi tick, rust.","lxforums.com",["dodge magnum"],("dodge","magnum"),"wagon")
n("300c","Chrysler",r"\b300c?\b",(2005,2010),"fun","sedan","Chrysler 300C (1st gen)","LX","A big rear-drive Hemi sedan with gangster looks. Cheap V8 power.","Common.","300C Hemi, or SRT8.","5.7L Hemi V8","340 hp","≈6 s","≈13 L/100 km",3,"OK; front suspension wears.","Med","Med","Front suspension, electronics.","300cforums.com",["chrysler 300c"],("chrysler","300"),"sedan wagon",trim=r"300c|srt|hemi|5\.7")
n("caliber-srt4","Dodge",r"caliber",(2008,2009),"fun","hatch","Dodge Caliber SRT-4","PM","A 285 hp turbo hatch with a 6-speed. Cheap speed in an odd package.","Rare.","Stock SRT-4.","2.4L turbo i4","285 hp","≈6 s","≈11 L/100 km",3,"Engine strong; interiors cheap.","Low","High","Modifications, turbo, clutch.","srtforums.com",["dodge caliber srt4"],("dodge","caliber"),"hatch",trim=r"srt")
n("pt-gt","Chrysler",r"pt ?cruiser",(2003,2007),"fun","hatch","Chrysler PT Cruiser GT","PT","Retro hot-rod looks with a 215–230 hp turbo, and even a convertible. Divisive and fun.","Uncommon.","GT with the 5-speed.","2.4L turbo i4","215–230 hp","≈7 s","≈11 L/100 km",3,"Turbo needs care.","Low","Low","Turbo, rust, suspension.","ptcruiserlinks.com",["chrysler pt cruiser gt"],("chrysler","pt cruiser"),"hatch convertible",trim=r"\bgt\b|turbo")
n("comanche","Jeep",r"comanche",(1986,1992),"gem","truck","Jeep Comanche (MJ)","MJ","A Cherokee XJ turned into a pickup, with the same 4.0L six. Rare and loved.","Rare.","4.0L 4x4.","4.0L i6","177–190 hp","≈10 s","≈14 L/100 km",4,"4.0L is legendary; rust is the issue.","Low","Low","Frame and floor rust.","comancheclub.com",["jeep comanche"],("jeep","comanche"),"truck")
n("golf-mk4","Volkswagen",r"gti|golf",(1999,2005),"fun","hatch","Volkswagen GTI / Golf (Mk4)","1J","Cheap, tunable German hatch with the 1.8T or the VR6. Solid feel for the money.","Common.","GTI 1.8T or VR6, manual.","1.8L turbo i4 / 2.8L VR6","150–200 hp","≈7 s","≈9.5 L/100 km",3,"Coil packs, window regulators and electrics are typical VW.","Med","Med","Coil packs, timing belt, window regulators, rust.","vwvortex.com",["volkswagen gti 2003","volkswagen golf 2004"],("volkswagen","golf"),"hatch")
n("jetta-wagon","Volkswagen",r"jetta",(2001,2014),"gem","wagon","Volkswagen Jetta wagon / SportWagen","Mk4 / Mk5 / Mk6","A practical wagon, often with the frugal TDI diesel and a manual. Rare in a world of SUVs.","Uncommon.","TDI with the manual and buyback paperwork if applicable.","1.9–2.0L TDI / 2.0T / 2.5L","115–200 hp","≈9 s","≈5.5 L/100 km (TDI)",3,"TDIs are tough but complex (emissions, DSG).","Med","Low","Emissions fixes, DSG service, rust.","tdiclub.com",["jetta wagon","jetta sportwagen"],("volkswagen","jetta"),"wagon",trim=r"wagon|sport ?wagen|variant")
n("scirocco-2","Volkswagen",r"scirocco",(1982,1988),"gem","hatch","Volkswagen Scirocco (Mk2)","53B","A light, wedgy 80s hatch from VW's GTI era.","Rare.","16V with the 5-speed.","1.7–1.8L i4","74–123 hp","≈9 s","≈8 L/100 km",3,"Simple; rust and parts are the challenges.","Low","Low","Rust, fuel injection (CIS).","vwvortex.com",["volkswagen scirocco"],("volkswagen","scirocco"),"hatch")
n("eurovan","Volkswagen",r"euro ?van",(1993,2003),"fun","van","Volkswagen EuroVan","T4","Front-drive VW van, including the Winnebago-built pop-top camper.","Uncommon.","Camper (Weekender or Full Camper).","2.5L i5 / 2.8L VR6","109–201 hp","≈13 s","≈14 L/100 km",3,"Complex and pricey to fix; check records.","High","Low","Transmission, cooling, rust.","eurovanclub.com",["volkswagen eurovan"],("volkswagen","eurovan"),"van")
n("beetle-classic","Volkswagen",r"beetle|\bbug\b|type ?1",(1950,1979),"icon","coupe","Volkswagen Beetle (air-cooled)","Type 1","The original people's car. Simple, charming, and a whole culture around it.","Common-ish; clean ones get pricey.","Rust-free with the 1600 dual-port engine.","1.2–1.6L air-cooled flat-4","40–60 hp","slow (≈18 s)","≈8 L/100 km",3,"Simple to fix; heat and rust are the enemies.","Low","Low","Floor pan and heater channel rust.","thesamba.com",["volkswagen beetle classic","vw bug"],("volkswagen","beetle"),"coupe convertible")
n("cabrio-mk3","Volkswagen",r"cabrio",(1995,2002),"fun","convertible","Volkswagen Cabrio (Mk3)","1E","A cheap four-seat convertible with a built-in roll bar. Simple top-down fun.","Common.","5-speed with a good top.","2.0L i4","115 hp","≈11 s","≈9 L/100 km",3,"OK; electrics and top wear.","Low","Low","Top condition, electrics, rust.","vwvortex.com",["volkswagen cabrio"],("volkswagen","cabrio"),"convertible")
n("a4-b5","Audi",r"\ba4\b",(1997,2001),"fun","sedan","Audi A4 1.8T quattro (B5)","B5","A tunable turbo with AWD and a manual, and quality that still feels good.","Common.","1.8T quattro 5-speed, or an Avant.","1.8L turbo i4 / 2.8L V6","150–190 hp","≈7.5 s","≈10 L/100 km",3,"Timing belt, oil sludge on 1.8T and suspension bushings.","Med","Med","Timing belt, oil sludge, control arms.","audiworld.com",["audi a4 1.8t quattro"],("audi","a4"),"sedan wagon")
n("a4-avant","Audi",r"\ba4\b",(2002,2008),"fun","wagon","Audi A4 Avant (B6/B7)","B6 / B7","A handsome quattro wagon, available with a 6-speed. Cheap Euro practicality.","Common.","2.0T quattro 6-speed Avant.","1.8T / 2.0T / 3.0–3.2L V6","170–255 hp","≈7 s","≈10.5 L/100 km",3,"Timing chain/belt and oil consumption checks.","Med","Med","Timing belt/chain, PCV, oil use.","audiworld.com",["audi a4 avant"],("audi","a4"),"wagon",trim=r"avant|wagon")
n("e34","BMW",r"5 ?series|5[23]\d ?i|540i",(1989,1995),"gem","sedan","BMW 5 Series (E34)","E34","Many people's favourite 5 Series: hewn from solid, with a manual available.","Uncommon clean.","535i/540i with the manual, or a Touring.","2.5–4.0L i6/V8","189–282 hp","≈7.5 s","≈12 L/100 km",3,"Durable if maintained; cooling and electrics age.","High","Med","Cooling system, rust, records.","e34.de",["bmw e34","bmw 525i 1991"],("bmw","5 series"),"sedan wagon")
n("e39-528","BMW",r"5 ?series|52[58] ?i|530 ?i",(1997,2003),"fun","sedan","BMW 528i / 530i (E39)","E39","The six-cylinder E39: a great-driving, comfortable sedan, often with a manual.","Common.","530i 5-speed with records.","2.8–3.0L i6","190–225 hp","≈7 s","≈11 L/100 km",3,"Cooling system and VANOS are the common jobs.","High","Med","Cooling system, VANOS, rust.","bimmerforums.com",["bmw 530i","bmw 528i"],("bmw","5 series"),"sedan wagon")
n("e46-wagon","BMW",r"3 ?series|32[35] ?x?i",(2001,2005),"gem","wagon","BMW 3 Series wagon (E46)","E46 Touring","A small, sharp RWD/AWD wagon. Rare, and wagon people love them.","Rare.","325xi Touring with records.","2.5L i6","184 hp","≈8 s","≈10.5 L/100 km",3,"Cooling system and subframe (on sedans/coupes) checks.","Med","Med","Cooling system, rust, transfer case (xi).","bimmerforums.com",["bmw 325xi wagon"],("bmw","3 series"),"wagon",trim=r"touring|wagon")
n("e91","BMW",r"3 ?series|32[58] ?x?i",(2006,2012),"gem","wagon","BMW 3 Series wagon (E91)","E91","A rare sporty wagon with BMW's smooth six, a few even with a manual.","Rare.","328xi Touring with records.","3.0L i6","215–230 hp","≈7 s","≈11 L/100 km",3,"Oil leaks and water pump are the usual BMW jobs.","Med","Med","Oil leaks, water pump, transfer case.","e90post.com",["bmw 328i wagon","bmw 328xi touring"],("bmw","3 series"),"wagon",trim=r"touring|wagon")
n("w201","Mercedes-Benz",r"190 ?[ed]\b|190e|190d|w201|\b190\b",(1984,1993),"fun","sedan","Mercedes-Benz 190E (W201)","W201","The 'baby Benz': overbuilt, simple and handsome. Some even came with a manual.","Uncommon clean.","2.6 six, or a 2.3-16 if you're lucky.","2.3–2.6L i4/i6","120–158 hp","≈9 s","≈10 L/100 km",4,"Tough; wiring harnesses and rust are the checks.","Low","Low","Rust, engine wiring harness.","mbworld.org",["mercedes 190e"],("mercedes-benz","190"),"sedan")
n("r170","Mercedes-Benz",r"slk",(1998,2004),"fun","convertible","Mercedes-Benz SLK (R170)","R170","A pioneering folding-hardtop roadster, now very cheap.","Common.","SLK320 or SLK32 AMG.","2.3L SC i4 / 3.2L V6","185–349 hp","≈7 s","≈10 L/100 km",3,"Roof hydraulics and electrics are the checks.","Med","Med","Roof function, rust.","mbworld.org",["mercedes slk 2002"],("mercedes-benz","slk"),"convertible")
n("w140","Mercedes-Benz",r"s ?-?class|s ?[3-6]\d0\b|w140",(1992,1999),"gem","sedan","Mercedes-Benz S-Class (W140)","W140","An over-engineered bank vault, the most expensive car in the world to develop when new. Cheap now, but repairs aren't.","Uncommon.","S320 for reliability, S500 for presence.","3.2L i6 / 4.2–6.0L V8/V12","228–389 hp","≈7 s","≈14 L/100 km",2,"Complex. Wiring and suspension are expensive.","High","Med","Wiring harness, climate control, records.","benzworld.org",["mercedes s500 1997"],("mercedes-benz","s-class"),"sedan coupe")
n("volvo-940","Volvo",r"\b[79][46]0\b|\b[79]45\b",(1985,1998),"fun","wagon","Volvo 740 / 940","7/9 series","The boxy Volvo wagon: indestructible redblock engine, rear-drive and room for everything.","Common-ish.","Turbo wagon.","2.3L i4 (turbo available)","114–162 hp","≈10 s","≈10 L/100 km",4,"Redblock engines are legendary.","Low","Low","Rust, rear main seal, electrics.","turbobricks.com",["volvo 940 wagon","volvo 740 wagon"],("volvo","940"),"wagon sedan")
n("s60r","Volvo",r"s60",(2004,2007),"gem","sedan","Volvo S60 R","P2 R","A 300 hp AWD Volvo sedan with a 6-speed. Brick-tough meets fast.","Rare.","6-speed manual.","2.5L turbo i5","300 hp","≈5.5 s","≈12 L/100 km",3,"Angle gear and auto trans are the weak points.","Med","Med","Angle gear, auto trans, 4C suspension.","volvospeed.com",["volvo s60r"],("volvo","s60"),"sedan",trim=r"s60 ?r\b|\br\b")
n("v50-t5","Volvo",r"v50",(2005,2011),"fun","wagon","Volvo V50 T5","MW","A small turbo wagon, available with AWD and a 6-speed. Cute, quick and rare.","Uncommon.","T5 6-speed.","2.5L turbo i5","218–227 hp","≈6.5 s","≈10 L/100 km",3,"Reliable engine; PCV and electrics.","Med","Low","PCV, timing belt.","swedespeed.com",["volvo v50 t5"],("volvo","v50"),"wagon",trim=r"t5")
n("c70-1","Volvo",r"c70",(1998,2004),"fun","convertible","Volvo C70 (1st gen)","C70","A handsome, comfy four-seat convertible (and coupe) with a turbo five.","Common.","T5 high-pressure turbo.","2.4L turbo i5","190–236 hp","≈7.5 s","≈11 L/100 km",3,"Top hydraulics and turbo need care.","Med","Low","Top function, auto trans.","volvoforums.com",["volvo c70 2003"],("volvo","c70"),"convertible coupe")
n("saab93-2","Saab",r"9-?3",(2003,2011),"fun","sedan","Saab 9-3 (2nd gen)","YS3F","Quirky Swedish turbo with the ignition between the seats. The Aero V6 and SportCombi wagon are the picks.","Common.","Aero (V6 or Turbo X) or a SportCombi.","2.0L turbo i4 / 2.8L turbo V6","175–280 hp","≈6.5 s","≈11 L/100 km",3,"OK; parts supply is the long-term question.","Med","Low","Timing chain (V6), PCV, electrics.","saabcentral.com",["saab 9-3 aero","saab 9-3 sportcombi"],("saab","9-3"),"sedan wagon convertible")
n("saab92x","Saab",r"9-?2 ?x",(2005,2006),"gem","wagon","Saab 9-2X (Saabaru)","GG","A rebadged Impreza WRX wagon, a 'Saabaru'. Rare and odd.","Rare.","Aero with the 5-speed.","2.0L turbo / 2.5L flat-4","165–230 hp","≈6 s (Aero)","≈11 L/100 km",3,"Subaru mechanicals.","Med","Med","Turbo, rust, head gaskets.","saabcentral.com",["saab 9-2x"],("saab","9-2x"),"wagon")
n("ls400","Lexus",r"ls ?400",(1990,2000),"gem","sedan","Lexus LS 400","UCF10 / UCF20","The car that scared Mercedes. Silky V8, and some have done a million kilometres.","Uncommon clean.","Well-kept UCF20 (1995-2000).","4.0L V8","250–290 hp","≈7 s","≈13 L/100 km",5,"Legendary.","Low","Low","Timing belt, steering rack, LCD pixels.","clublexus.com",["lexus ls400"],("lexus","ls"),"sedan")
n("g20","Infiniti",r"\bg20\b",(1991,2002),"fun","sedan","Infiniti G20","P10 / P11","A Euro-tuned compact sedan (a Nissan Primera) with the SR20DE and a manual.","Uncommon.","5-speed.","2.0L SR20DE i4","140–145 hp","≈8.5 s","≈9 L/100 km",4,"SR20s are tough.","Low","Low","Rust, oil use.","g20.net",["infiniti g20"],("infiniti","g20"),"sedan")
n("fx","Infiniti",r"fx ?3[57]|fx ?45|\bfx\b",(2003,2008),"fun","suv","Infiniti FX35 / FX45","S50","A bat-mobile crossover, rear-drive-based with a VQ V6 or V8.","Common.","FX45 or a clean FX35 AWD.","3.5L V6 / 4.5L V8","280–315 hp","≈6.5 s","≈14 L/100 km",3,"Okay; dash cracks and transfer cases.","Med","Med","Dash, transfer case, rust.","myg35.com",["infiniti fx35"],("infiniti","fx"),"suv")
n("tiburon","Hyundai",r"tiburon",(2003,2008),"fun","coupe","Hyundai Tiburon GT V6","GK","A cheap, sharp-looking coupe with a V6 and a 6-speed.","Common.","GT V6 6-speed.","2.0L i4 / 2.7L V6","138–172 hp","≈7.5 s","≈10 L/100 km",3,"OK; timing belt is critical.","Low","Med","Timing belt, rust.","newtiburon.com",["hyundai tiburon"],("hyundai","tiburon"),"coupe")
n("mini-r56","MINI",r"cooper",(2007,2013),"fun","hatch","MINI Cooper S (R56)","R56","Go-kart handling and a turbo. Charming, but the engine needs care.","Common.","JCW or a Cooper S with records.","1.6L turbo i4","172–208 hp","≈6.5 s","≈8 L/100 km",2,"Timing chain, carbon build-up and oil leaks on early turbo engines.","Med","Med","Timing chain rattle, oil use, records.","northamericanmotoring.com",["mini cooper s 2010"],("mini","cooper"),"hatch convertible wagon",trim=r"\bs\b|cooper s|jcw|john cooper")
n("abarth500","Fiat",r"\b500\b",(2012,2019),"fun","hatch","Fiat 500 Abarth","312","Tiny, loud and hilarious, with a turbo and a manual.","Uncommon.","Manual with the stock exhaust.","1.4L turbo i4","160 hp","≈7 s","≈7.5 L/100 km",3,"OK; electrics.","Low","Med","Clutch, electrics.","fiat500usaforum.com",["fiat 500 abarth"],("fiat","500"),"hatch convertible",trim=r"abarth")
n("vehicross","Isuzu",r"vehicross",(1999,2001),"gem","suv","Isuzu VehiCROSS","UGS25","A concept car you could buy: wild styling, real 4x4 hardware. A cult classic.","Very rare.","Any clean one.","3.5L V6","215 hp","≈9 s","≈14 L/100 km",3,"Parts are scarce.","Med","Low","Rust, shocks, parts availability.","vehicross.org",["isuzu vehicross"],("isuzu","vehicross"),"suv")
n("trooper","Isuzu",r"trooper",(1992,2002),"fun","suv","Isuzu Trooper","UBS","A tall, boxy, capable 4x4 that's cheap to buy.","Uncommon.","4x4 with a manual.","3.2–3.5L V6","175–215 hp","≈10 s","≈15 L/100 km",3,"Tough; rust and parts are the issues.","Low","Low","Rust, oil use.","isuzuforums.com",["isuzu trooper"],("isuzu","trooper"),"suv")
n("x90","Suzuki",r"x-?90",(1996,1998),"gem","suv","Suzuki X-90","LB","A two-seat, T-top, trunked mini 4x4. Gloriously weird.","Rare.","4x4 with a manual.","1.6L i4","95 hp","≈12 s","≈9 L/100 km",4,"Simple Suzuki bits.","Low","Low","Rust, T-top leaks.","x90club.com",["suzuki x-90"],("suzuki","x-90"),"suv")
n("swift-gt","Suzuki",r"swift",(1989,1994),"gem","hatch","Suzuki Swift GT","AA","A featherweight hot hatch with a twin-cam engine. 'Pocket rocket' fun.","Rare.","GT with the 5-speed.","1.3L DOHC i4","100 hp","≈8.5 s","≈7 L/100 km",3,"Simple; rust.","Low","Low","Rust.","suzukiforums.com",["suzuki swift gt"],("suzuki","swift"),"hatch",trim=r"\bgt\b|gti")
n("capri-91","Mercury",r"capri",(1991,1994),"fun","convertible","Mercury Capri (1991-94)","SA30","A small Australian-built convertible with Mazda mechanicals, and a turbo XR2.","Rare.","XR2 turbo.","1.6L i4 (turbo available)","100–132 hp","≈9 s","≈8 L/100 km",3,"Mazda bits are fine; top and rust.","Low","Low","Top, rust.","mercurycapri.org",["mercury capri"],("mercury","capri"),"convertible")
n("mark8","Lincoln",r"mark ?viii|mark ?8",(1993,1998),"fun","coupe","Lincoln Mark VIII","FN10","A big, smooth V8 personal coupe with a DOHC engine.","Uncommon.","LSC.","4.6L DOHC V8","280–290 hp","≈7 s","≈13 L/100 km",3,"Air suspension needs work.","Med","Low","Air suspension, intake manifold.","lincolnmark8.org",["lincoln mark viii"],("lincoln","mark viii"),"coupe")
n("lincoln-ls","Lincoln",r"\bls\b",(2000,2006),"fun","sedan","Lincoln LS V8","DEW98","A rear-drive sport sedan sharing bones with the Jaguar S-Type; early V6s came with a manual.","Common.","LS V8 Sport.","3.0L V6 / 3.9L V8","210–280 hp","≈7 s","≈12 L/100 km",3,"Cooling and coils.","Med","Low","Cooling, coil packs.","lincolnvs.com",["lincoln ls"],("lincoln","ls"),"sedan")
n("towncar","Lincoln",r"town ?car",(1998,2011),"fun","sedan","Lincoln Town Car","Panther","The last body-on-frame American land yacht. Bulletproof, floaty, and very cheap.","Common.","Low-km Signature.","4.6L V8","200–239 hp","≈8.5 s","≈13 L/100 km",4,"Panther cars run forever.","Low","Low","Air suspension, intake manifold.","lincolnvs.com",["lincoln town car"],("lincoln","town car"),"sedan")
n("rr-classic","Land Rover",r"range ?rover|county",(1987,1995),"gem","suv","Range Rover Classic","LH","The original luxury 4x4: boxy, upright and properly capable.","Rare clean.","County LWB.","3.9–4.2L V8","178–200 hp","≈11 s","≈18 L/100 km",2,"Rust and electrics.","High","Med","Rust, air suspension, head gaskets.","rrclassic.org",["range rover classic"],("land rover","range rover"),"suv")
n("lr3","Land Rover",r"lr3",(2005,2009),"fun","suv","Land Rover LR3","L319","A hugely capable, roomy 4x4 that's now cheap; budget for repairs.","Common.","V8 HSE with records.","4.0L V6 / 4.4L V8","216–300 hp","≈8.5 s","≈16 L/100 km",2,"Air suspension and electrics.","High","Med","Air suspension, electrics.","lr4x4.com",["land rover lr3"],("land rover","lr3"),"suv")
n("aztek","Pontiac",r"aztek",(2001,2005),"fun","suv","Pontiac Aztek","GMT250","Famously ugly, secretly clever (tent and cooler options), and a Breaking Bad icon.","Uncommon.","AWD with the camping package.","3.4L V6","185 hp","≈9 s","≈12 L/100 km",3,"GM 3.4 intake gaskets.","Low","Low","Intake gaskets, rust.","aztekfanclub.com",["pontiac aztek"],("pontiac","aztek"),"suv")
n("roadmaster","Buick",r"roadmaster",(1991,1996),"gem","wagon","Buick Roadmaster (1991-96)","B-body","A wood-paneled LT1 V8 wagon. The ultimate road-trip barge.","Uncommon.","Estate Wagon with the LT1.","5.7L V8","180–260 hp","≈8 s","≈15 L/100 km",4,"Tough.","Med","Low","Rust, Optispark.","stationwagonforums.com",["buick roadmaster"],("buick","roadmaster"),"wagon sedan")
n("syclone","GMC",r"syclone|typhoon",(1991,1993),"gem","truck","GMC Syclone / Typhoon","GMT325","A turbo-AWD pickup (Syclone) or SUV (Typhoon) that embarrassed Ferraris in 1991.","Very rare.","Original, unmodified.","4.3L turbo V6","280 hp","≈5 s","≈16 L/100 km",3,"Specialist parts.","High","High","Originality, rust, records.","syty.net",["gmc syclone","gmc typhoon"],("gmc","syclone"),"truck suv")
n("datsun-z","Datsun",r"240 ?z|260 ?z|280 ?zx?",(1970,1983),"icon","coupe","Datsun 240Z / 260Z / 280Z","S30 / S130","The affordable Japanese sports car that took on Europe.","Uncommon.","Rust-free.","2.4–2.8L i6","151–170 hp","≈8 s","≈11 L/100 km",3,"Rust is everything.","Med","Med","Rust (floors, frame rails).","classiczcars.com",["datsun 280z","datsun 240z"],None,"coupe")

# Body styles each generation was actually sold in (first = most common). "sports" stays a separate vibe tag on the gen.
BODIES = {
 "e90-330i":"sedan","e82-128i":"coupe convertible","e46-330":"sedan coupe convertible","e46-m3":"coupe convertible","e39-540":"sedan wagon",
 "e36":"coupe sedan convertible hatch","e30":"coupe sedan convertible","f150-dentside":"truck","f150-bullnose":"truck","f150-87":"truck","f150-92":"truck",
 "bronco-1":"suv truck convertible","bronco-2":"suv","bronco-3":"suv","bronco-4":"suv","bronco-5":"suv","lc70":"suv truck","lc80":"suv","lc100":"suv","lx450":"suv",
 "4r-1":"suv","4r-2":"suv","4r-3":"suv","4r-4":"suv","gx470":"suv","fjc":"suv",
 "miata-na":"convertible","miata-nb":"convertible","miata-nc":"convertible","miata-nd":"convertible","s2000":"convertible","mr2-sw20":"coupe",
 "boxster-986":"convertible","boxster-987":"convertible","350z":"coupe convertible","rx7-fd":"coupe","rx7-fc":"coupe convertible","rx8":"coupe",
 "240sx":"coupe hatch convertible","ep3-sir":"hatch","csx-types":"sedan","fg2-si":"coupe sedan","integra-dc2":"coupe hatch sedan","rsx-types":"coupe hatch",
 "tsx-cl9":"sedan","tl-types":"sedan","prelude-5":"coupe","element":"suv","corolla-xrs":"sedan","matrix-xrs":"hatch wagon","celica-7":"coupe hatch",
 "is300":"sedan wagon","sc300":"coupe","supra-mk3":"coupe hatch","supra-mk4":"coupe hatch","legacy-specb":"sedan wagon","forester-xt":"suv wagon",
 "wrx-gd":"sedan wagon","ms6":"sedan","ms3":"hatch","viggen":"hatch convertible","saab900":"hatch sedan convertible","v70r":"wagon",
 "volvo240":"sedan wagon coupe","w124":"sedan wagon coupe convertible","w210-wagon":"wagon","allroad":"wagon","gti-mk5":"hatch","mini-r53":"hatch convertible",
 "fiero":"coupe","chevy-ss":"sedan","g8":"sedan","crownvic":"sedan","jeep-xj":"suv","jeep-tj":"suv","jeep-yj":"suv","tacoma-1":"truck","toyota-pickup":"truck",
 "ranger-3":"truck","xterra-1":"suv","defender":"suv truck","westy":"van","delica":"van","kei":"truck van","baja":"truck","evo":"sedan","skyline":"coupe sedan",
 "p964":"coupe convertible","p993":"coupe convertible","p996":"coupe convertible","p997":"coupe convertible","cayman-987":"coupe","p944":"coupe convertible",
 "c4":"coupe convertible","c5":"coupe convertible","c6":"coupe convertible","camaro4":"coupe convertible","chevy-obs":"truck","k5":"suv","gto":"coupe",
 "solstice":"convertible coupe","cobalt-ss":"coupe sedan","cts-v":"sedan coupe wagon","grand-national":"coupe","fox":"coupe hatch convertible",
 "sn95":"coupe convertible","s197":"coupe convertible","focus-st":"hatch","fiesta-st":"hatch","sd-73":"truck","ranger-1":"truck","marauder":"sedan","srt4":"sedan",
 "ram-cummins":"truck","zj59":"suv","crx":"hatch","civic-ek":"hatch coupe sedan","delsol":"convertible","ctr-fk8":"hatch","gt86":"coupe","ae86":"coupe hatch",
 "mr2-spyder":"convertible","gs300":"sedan","tundra-1":"truck","300zx":"coupe convertible","370z":"coupe convertible","g35":"coupe convertible sedan",
 "specv":"sedan","msp":"sedan","wrx-va":"sedan","svx":"coupe","golf-r7":"hatch","gti-mk7":"hatch","r32-mk4":"hatch","corrado":"coupe",
 "s4-b5":"sedan wagon","s4-b6":"sedan wagon convertible","tt-mk1":"coupe convertible","z3":"convertible hatch","z4-e85":"convertible coupe","e39-m5":"sedan",
 "e9x-335":"coupe sedan convertible","e92-m3":"coupe sedan convertible","w123":"sedan wagon coupe","r129":"convertible","c30":"hatch","850r":"wagon sedan",
 "saab95":"sedan wagon","elise":"convertible coupe","fiat124":"convertible","disco":"suv","montero":"suv","samurai":"suv","jimny":"suv",
 "genesis-coupe":"coupe","veloster-n":"hatch",
}
BODIES.update(BODIES2)
for g in G:
    assert g["id"] in BODIES, "no bodies for " + g["id"]
    g["bodies"] = BODIES[g["id"]].split()
json.dump(G, open(sys.argv[1] if len(sys.argv) > 1 else "data/gens.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(G), "generations")
