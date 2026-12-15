#!/usr/bin/env python3
"""Static site generator for the Sunshine Tree & Stump demo site (writes into ./sunshinetree)."""
import json, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BASE = "https://denvasweb.github.io/sunshinetree"
BRAND = "Sunshine Tree &amp; Stump"
PHONE_DISPLAY = "(305) 555-0147"
PHONE_TEL = "+13055550147"
CLOUD = "https://res.cloudinary.com/kat6qihq/image/upload"
VERS = {
    "hero": 1797313388, "service-removal": 1797313390, "service-trimming": 1797313393,
    "service-stump": 1797313396, "city-coral-gables": 1797313409, "city-miami-beach": 1797313411,
    "city-hialeah": 1797313414, "city-homestead": 1797313416,
}
MAXW = {"hero": 2048}


def curl(name, w):
    return f"{CLOUD}/f_auto,q_auto,w_{w}/v{VERS[name]}/sunshinetree/{name}.jpg"


def img(name, alt, sizes="100vw", lazy=True, cls=""):
    mx = MAXW.get(name, 1024)
    ws = [w for w in (480, 768, 1024, 1400, 2000) if w <= mx]
    srcset = ", ".join(f"{curl(name, w)} {w}w" for w in ws)
    h = {"hero": (2048, 1152)}.get(name, (1024, 768) if name.startswith("service") else (1024, 576))
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{curl(name, ws[min(2, len(ws)-1)])}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{h[0]}" height="{h[1]}" alt="{alt}" {load}>')


I = {
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 3v6c0 4.5-3.2 8-8 9-4.8-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></svg>',
    "leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 4C9 4 4 9 4 15a5 5 0 0 0 5 5c6 0 11-5 11-16z"/><path d="M4 20c3-6 7-9 12-11"/></svg>',
}

SERVICES = {
    "tree-removal": {
        "name": "Tree Removal", "h1": "Tree Removal in [[Miami]], done safely", "img": "service-removal",
        "title": "Tree Removal in Miami, FL | Sunshine Tree & Stump",
        "desc": "Safe, fully cleaned-up tree removal across Miami-Dade. Dead, leaning or storm-damaged trees handled by insured crews. Get a free estimate.",
        "blurb": "Dead, leaning or storm-damaged? Our crews take trees down in controlled sections, then haul everything away.",
        "lead": "Large, dead, diseased or leaning trees near a home are a real risk in South Florida. We remove them in controlled sections, protect your roof, fence and landscaping, and leave the yard clean.",
        "alt": "Arborist crew safely removing a large tree from a sunny Miami backyard",
        "includes": [
            ("On-site assessment", "We look at species, lean, root condition and access before we quote, so there are no surprises on the day."),
            ("Sectional rigging", "Limbs and trunk are lowered in pieces with ropes and rigging, which protects roofs, pools, fences and neighboring property."),
            ("Complete haul-away", "Branches, logs and sawdust leave with us. Want the firewood or wood chips? Just say so."),
            ("Stump options", "Pair removal with stump grinding so the spot is ready for lawn, pavers or a replacement tree."),
        ],
        "when": ["The tree is dead, hollow or shedding large limbs", "Trunk or roots are lifting walkways, pools or foundations", "A storm left it leaning, split or partly uprooted", "It is too close to the house, power lines or a structure", "Disease or pests have spread past saving the tree"],
        "faqs": [
            ("Do I need a permit to remove a tree in Miami-Dade?", "It depends on the city, the species and the size of the tree. Many Miami-Dade municipalities regulate removal of certain trees, so we help you check the local requirements before any work is scheduled."),
            ("How much does tree removal cost?", "Price depends on size, height, condition and how hard the tree is to reach. We give a free on-site estimate so the number you hear is based on your actual tree, not a guess."),
            ("Do you clean up after the job?", "Yes. Cleanup and haul-away are part of the job, not an add-on. We rake, blow and leave the area tidy."),
            ("Can you remove a tree that is close to power lines?", "Our crews assess every job for overhead hazards first. Work near energized lines can require coordination with the utility, and we tell you up front if that applies."),
        ],
    },
    "tree-trimming": {
        "name": "Tree Trimming", "h1": "Tree Trimming &amp; Pruning in [[Miami]]", "img": "service-trimming",
        "title": "Tree Trimming in Miami, FL | Pruning & Palm Care",
        "desc": "Expert tree trimming, pruning and palm care in Miami. Healthier trees, safer roofs and hurricane-season prep. Free estimates, insured crews.",
        "blurb": "Shape, thin and clear your trees for health, curb appeal and hurricane season, palms included.",
        "lead": "Good pruning keeps trees healthy, keeps branches off your roof, and lets wind pass through the canopy instead of snapping it. We trim to the tree’s natural shape, not just to make it smaller.",
        "alt": "Arborist pruning a lush green tree canopy in a Miami yard",
        "includes": [
            ("Crown thinning", "Selective thinning lets wind move through the canopy, which lowers the chance of limbs failing in a storm."),
            ("Roof &amp; structure clearance", "We lift and trim branches away from roofs, gutters, screens and walls before they cause damage."),
            ("Deadwooding", "Dead and weak branches come out, which reduces the risk to people, cars and property below."),
            ("Palm tree care", "Clean, correct palm trimming that removes dead fronds and seed pods without over-pruning the tree."),
        ],
        "when": ["Branches touch the roof, gutters or power service", "The canopy is dense, heavy or one-sided", "Hurricane season is coming and you want it prepared", "Dead fronds or seed pods hang over a walkway or pool", "You want a cleaner, healthier look for the whole yard"],
        "faqs": [
            ("How often should trees be trimmed in Miami?", "Most mature trees benefit from a check every year or two, and fast-growing species may need it more often. We tell you honestly if a tree can wait."),
            ("When is the best time to trim before hurricane season?", "Hurricane season starts June 1, so late winter and spring are a smart time to thin canopies and remove weak limbs. Trimming earlier is better than a rush in the days before a storm."),
            ("Is it bad to cut palm trees back hard?", "Yes. Heavy cuts that strip a palm down to a few fronds, often called a hurricane cut, can stress the tree. We remove only dead and hanging material."),
            ("Will you haul away the branches?", "Always. Cleanup is included, and we leave the yard as tidy as we found it."),
        ],
    },
    "stump-grinding": {
        "name": "Stump Grinding", "h1": "Stump Grinding in [[Miami]], gone for good", "img": "service-stump",
        "title": "Stump Grinding in Miami, FL | Stump Removal",
        "desc": "Professional stump grinding and stump removal in Miami. Reclaim your yard with fast, low-mess grinding. Free estimates across Miami-Dade.",
        "blurb": "Grind stumps below grade so you can replant, lay sod or build, without the trip hazard.",
        "lead": "A leftover stump is a trip hazard, a pest magnet and an eyesore. Our grinders take it below grade fast, so the spot is ready for grass, pavers or a new tree.",
        "alt": "Stump grinder removing a tree stump from a green lawn in Florida",
        "includes": [
            ("Grinding below grade", "We grind the stump and the main surface roots well below ground level, so mowing and replanting are easy."),
            ("Tight-access machines", "Compact grinders fit through standard gates, so backyards and narrow side yards are no problem."),
            ("Chips your way", "Keep the wood chips as mulch or have us haul them off. Either way, the area is leveled."),
            ("Ready to replant", "We can fill and level the hole so you are ready for sod, soil or a new tree."),
        ],
        "when": ["A stump is a trip hazard or blocks the mower", "You want to plant a replacement tree or lay sod", "Old stumps are attracting ants, termites or fungus", "You are building a patio, fence or walkway", "Stump sprouts keep coming back"],
        "faqs": [
            ("How deep do you grind a stump?", "We grind well below the surface, typically deep enough for sod or fresh planting. If you plan to build on the spot, tell us and we adjust the depth."),
            ("Can I plant a new tree where the stump was?", "Usually yes. We recommend planting a few feet away from the old root zone or mixing in fresh soil, and we can advise based on what you want to plant."),
            ("What happens to the wood chips?", "You choose. Leave them as mulch for garden beds, or we haul them away."),
            ("Is grinding better than pulling the stump out?", "For most yards, yes. Grinding is faster, less destructive to your lawn and does not leave a large hole to fill."),
        ],
    },
}

CITIES = {
    "coral-gables": {
        "name": "Coral Gables", "img": "city-coral-gables", "h1": "Tree Service in [[Coral Gables]], FL",
        "title": "Tree Service in Coral Gables, FL | Sunshine Tree & Stump",
        "desc": "Tree removal, trimming and stump grinding in Coral Gables. Careful crews who respect the canopy. Free estimates for Gables homeowners.",
        "blurb": "Careful work that respects one of Miami’s most treasured tree canopies.",
        "lead": "Coral Gables is known for its leafy streets and mature canopy. Our crews trim and remove trees with care, so your property stays beautiful and safe.",
        "alt": "Tree-lined street with banyan and oak canopy in Coral Gables, Florida",
        "intro": [
            "Few places in Miami-Dade are as shaped by trees as Coral Gables. Giant banyans, live oaks and mahoganies arch over the streets, and homeowners here care about keeping that canopy healthy.",
            "That is why our Coral Gables work leans toward preservation: thoughtful pruning, deadwood removal and clearance first, and removal only when a tree is truly a hazard. When a tree has to come down, we help you check local permit rules before the crew arrives.",
        ],
        "trees": ["Banyan and strangler fig", "Live oak", "Mahogany", "Royal palm", "Ficus hedges"],
        "areas": ["The Riviera", "Cocoplum", "Hammock Lakes", "Gables by the Sea", "Biltmore area", "Miracle Mile area"],
        "local": "Older lots in the Gables often have large trees close to historic homes, tile roofs and tight driveways. We plan rigging carefully to protect roofs and landscaping, and we can work around narrow access.",
        "faqs": [
            ("Do I need approval to remove or heavily trim a tree in Coral Gables?", "Coral Gables has rules protecting many trees, and large or specimen trees often need approval first. We help you understand what applies to your tree before we schedule work."),
            ("Can you trim large oaks and banyans near a tile roof?", "Yes. We use controlled rigging and clean cuts to bring weight down without damaging tile, gutters or screens."),
            ("Do you work on narrow streets and tight driveways?", "We do. We size the equipment and plan the staging for the lot, so we keep your street open and your neighbors happy."),
        ],
    },
    "miami-beach": {
        "name": "Miami Beach", "img": "city-miami-beach", "h1": "Tree Service in [[Miami Beach]], FL",
        "title": "Tree Service in Miami Beach, FL | Palm &amp; Tree Care".replace("&amp;", "&"),
        "desc": "Palm trimming, tree removal and storm-ready pruning in Miami Beach. Crews experienced with coastal wind and tight lots. Free estimates.",
        "blurb": "Palm trimming and storm-ready pruning built for coastal wind and island living.",
        "lead": "Salt air, strong wind and tight lots make tree care on the Beach different. We trim palms and shade trees for the conditions you actually live with.",
        "alt": "Tall palm trees lining a sunny Miami Beach street with art deco buildings",
        "intro": [
            "Miami Beach is palm country. Coconut palms, sabals and sea grapes define the look of the island, and they also take the brunt of coastal wind and salt spray.",
            "Our Beach crews focus on clean palm care, removing dead fronds and seed pods without over-pruning, and on thinning shade trees so strong gusts pass through the canopy. For condos, townhomes and single-family homes alike, we plan around parking, access and neighbors.",
        ],
        "trees": ["Coconut palm", "Sabal palm", "Sea grape", "Gumbo limbo", "Black olive"],
        "areas": ["South Beach", "Mid-Beach", "North Beach", "Sunset Islands", "Venetian Islands", "Normandy Isle"],
        "local": "Many Beach properties have limited street access and neighbors close by. We stage equipment carefully, protect pools and pavers, and keep cleanup tight so the job disrupts as little as possible.",
        "faqs": [
            ("Do you trim coconut palms?", "Yes. We remove dead fronds, coconuts and seed pods safely and avoid cutting healthy fronds, which can weaken a palm."),
            ("Can you work at a condo or HOA property?", "Yes. We coordinate access with property managers and boards, and we can provide the details they typically ask for before work begins."),
            ("Is pruning before hurricane season worth it?", "Yes. Thinning the canopy and removing weak limbs lets wind pass through, which reduces the chance of damage to your home and your neighbors."),
        ],
    },
    "hialeah": {
        "name": "Hialeah", "img": "city-hialeah", "h1": "Tree Service in [[Hialeah]], FL",
        "title": "Tree Service in Hialeah, FL | Tree Removal &amp; Trimming".replace("&amp;", "&"),
        "desc": "Affordable-minded tree removal, trimming and stump grinding in Hialeah. Fast estimates and clean, careful crews. Call or request a quote online.",
        "blurb": "Fast estimates and tidy work for Hialeah’s busy residential streets.",
        "lead": "From mango and avocado trees to overgrown ficus and royal poincianas, we keep Hialeah yards safe, tidy and easy to enjoy.",
        "alt": "Residential street in Hialeah, Florida with mature mango and poinciana trees",
        "intro": [
            "Hialeah’s neighborhoods are full of fruit trees, shade trees and hedges that have had years to grow. A mango that was small when it was planted can now shade the whole yard and lean toward the house.",
            "We help Hialeah homeowners keep that growth under control with practical trimming, careful removals and stump grinding, all with clear pricing and a straightforward estimate. Homes sit close together here, so we plan every job to protect fences, sheds and neighboring yards.",
        ],
        "trees": ["Mango", "Avocado", "Royal poinciana", "Ficus", "Queen palm"],
        "areas": ["Hialeah Gardens", "Palm Springs North", "Miami Lakes area", "Westland", "Amelia Earhart Park area"],
        "local": "Closely spaced lots and shared fences mean careful planning matters. We use controlled lowering, protect nearby structures, and clean the whole work area when we are done.",
        "faqs": [
            ("Can you remove a tree that is close to my fence or shed?", "Yes. We take trees down in sections and lower each piece with rigging, so fences, sheds and neighbors’ yards stay protected."),
            ("Will you trim a fruit tree without hurting production?", "We can prune mango, avocado and other fruit trees for shape and safety while keeping the tree productive. Tell us what matters most to you."),
            ("How fast can I get an estimate?", "Send your name, phone and service through the form and we follow up quickly to schedule your free on-site estimate."),
        ],
    },
    "homestead": {
        "name": "Homestead", "img": "city-homestead", "h1": "Tree Service in [[Homestead]], FL",
        "title": "Tree Service in Homestead, FL | Removal, Trimming & Stumps",
        "desc": "Tree removal, trimming and stump grinding for Homestead, Florida City and South Dade properties. Large-lot experience and free estimates.",
        "blurb": "Big lots, mature trees and hurricane-ready pruning for South Miami-Dade.",
        "lead": "South Dade properties are bigger and wilder. We handle large trees, fruit groves and overgrown lots with equipment built for the job.",
        "alt": "Spacious Homestead, Florida property with tall palms and mature shade trees",
        "intro": [
            "Homestead and the South Dade area have larger lots, working groves and mature trees that have stood through years of storms. That means bigger trees, longer driveways and more ground to cover.",
            "Our South Dade work often includes large removals, heavy limb work, stump grinding on multiple trees at once and post-storm cleanup. We bring the right equipment for open properties and plan the day so you see a finished yard, not a half-finished one.",
        ],
        "trees": ["Mango", "Lychee", "Avocado", "Live oak", "Royal palm"],
        "areas": ["Florida City", "Naranja", "Leisure City", "Redland", "Cutler Bay edge"],
        "local": "Large properties can mean multiple trees in one visit. We quote the whole property up front and can schedule removals, trimming and stump grinding together to save you time.",
        "faqs": [
            ("Do you handle multiple trees on one large property?", "Yes. We walk the whole property, quote everything together and can schedule removals, trimming and stump grinding in one visit."),
            ("Can you trim tall trees and palms on acreage?", "Yes. We have the climbing and lift equipment for tall trees, and we assess every job for access and overhead hazards first."),
            ("Do you help after storms?", "Yes. Storm-damaged trees and fallen limbs are a priority, and we work to make the property safe quickly."),
        ],
    },
}

PAGES_ALL = []  # (url path) for sitemap


def logo():
    return ('<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="24" fill="#E7F6EA"/>'
            '<circle cx="35" cy="13" r="6" fill="#FFB627"/><g stroke="#FFB627" stroke-width="2" stroke-linecap="round"><path d="M35 3v2M35 21v2M25 13h2M43 13h2M28 6l1.4 1.4M40.6 18.6L42 20M42 6l-1.4 1.4M29.4 18.6L28 20"/></g>'
            '<path d="M22 40V27" stroke="#0B5E29" stroke-width="3.2" stroke-linecap="round"/>'
            '<path d="M22 31c-5 0-9-3-9-8 0-4 2-6 5-7 0-4 3-7 7-7s7 3 7 7c3 1 5 3 5 7 0 5-4 8-9 8z" fill="#14833B"/>'
            '<path d="M22 26l-4-4M22 29l5-5" stroke="#CBF36B" stroke-width="2" stroke-linecap="round"/></svg>')


def words(text):
    html, in_hl = [], False
    for n, tok in enumerate(text.split(" ")):
        if tok.startswith("[["):
            in_hl = True
            tok = tok[2:]
        hl = in_hl
        if "]]" in tok:
            tok = tok.replace("]]", "")
            in_hl = False
        cls = ' class="hl"' if hl else ""
        html.append(f'<span class="w"><span{cls} style="--i:{n}">{tok}</span></span>')
    return " ".join(html)


def head(rel, title, desc, path, og_img, schemas):
    canon = f"{BASE}/{path}"
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    t = title.replace("&amp;", "&")
    return f"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow, noarchive">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#14833B">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sunshine Tree &amp; Stump (demo)">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{rel}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://res.cloudinary.com" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&amp;family=DM+Sans:wght@400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="{rel}assets/css/style.css">
{ld}
</head>"""


def header(rel, active):
    home = rel or "./"
    def cur(k):
        return ' aria-current="page"' if active == k else ""
    svc = "".join(f'<a href="{rel}services/{k}/">{v["name"]}</a>' for k, v in SERVICES.items())
    cit = "".join(f'<a href="{rel}areas/{k}/">{v["name"]}</a>' for k, v in CITIES.items())
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
<div class="demo-bar"><b>Demo website.</b> Sunshine Tree &amp; Stump is a fictional company, built by Denvasweb to showcase web design.</div>
<header class="site-header">
<div class="container nav">
<a class="brand" href="{home}" aria-label="Sunshine Tree &amp; Stump home">{logo()}<span>Sunshine Tree &amp; Stump<small>Miami, Florida</small></span></a>
<nav aria-label="Main">
<ul class="menu" id="menu">
<li><a class="nl" href="{home}"{cur("home")}>Home</a></li>
<li class="has-dd"><a class="nl" href="{rel}services/tree-removal/"{cur("services")}>Services</a><div class="dd">{svc}</div></li>
<li class="has-dd"><a class="nl" href="{rel}areas/coral-gables/"{cur("areas")}>Areas We Serve</a><div class="dd">{cit}</div></li>
<li><a class="nl" href="{rel}contact/"{cur("contact")}>Contact</a></li>
</ul>
</nav>
<div class="nav-cta">
<a class="btn btn-sun btn-sm" href="tel:{PHONE_TEL}">{I["phone"]} {PHONE_DISPLAY}</a>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span></button>
</div>
</div>
</header>"""


def footer(rel):
    home = rel or "./"
    svc = "".join(f'<li><a href="{rel}services/{k}/">{v["name"]}</a></li>' for k, v in SERVICES.items())
    cit = "".join(f'<li><a href="{rel}areas/{k}/">{v["name"]}</a></li>' for k, v in CITIES.items())
    return f"""<footer class="site-footer">
<div class="container">
<div class="fgrid">
<div><a class="brand" href="{home}">{logo()}<span>Sunshine Tree &amp; Stump<small>Miami, Florida</small></span></a>
<p style="margin-top:16px;max-width:34ch">Tree removal, trimming and stump grinding for homes across Miami-Dade County.</p></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Areas</h4><ul>{cit}</ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li><li>Mon–Sat 7am–6pm</li><li>Storm emergencies 24/7</li><li><a href="{rel}contact/">Free estimate</a></li></ul></div>
</div>
<p class="legal">© 2026 Sunshine Tree &amp; Stump. This is a fictional company and a demo website created by <a href="https://denvasweb.com">Denvasweb</a> to show what a well-built tree service site looks like. No real services are offered, the phone number is a placeholder and sample reviews are not from real customers.</p>
</div>
</footer>
<div class="mbar"><a class="btn btn-ghost" href="tel:{PHONE_TEL}">{I["phone"]} Call</a><a class="btn btn-sun" href="#estimate">Free Estimate</a></div>
<script src="{rel}assets/js/main.js" defer></script>
</body>
</html>"""


def form(selected=""):
    opts = ["Tree Removal", "Tree Trimming", "Stump Grinding", "Palm Tree Care", "Storm Cleanup", "Something else"]
    o = '<option value="" disabled selected hidden></option>' if not selected else '<option value="" disabled hidden></option>'
    for x in opts:
        o += f'<option{" selected" if x == selected else ""}>{x}</option>'
    return f"""<div class="estimate" id="estimate">
<form data-estimate novalidate>
<h2>Get your free estimate</h2>
<p class="sub">Tell us what you need. We’ll call you back quickly.</p>
<div class="frow">
<div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required><span class="msg">Please enter your name.</span></div>
<div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="(305) 555-0123" required><span class="msg">Enter a 10-digit phone number.</span></div>
</div>
<div class="field"><label for="f-service">Service needed</label><select id="f-service" name="service" required>{o}</select><span class="msg">Choose a service.</span></div>
<button class="btn btn-sun" type="submit">Get My Free Estimate {I["arrow"]}</button>
<p class="fine">Demo form: nothing is sent or stored.</p>
</form>
<div class="success" role="status" aria-live="polite">
<svg class="tick" viewBox="0 0 68 68" aria-hidden="true"><circle cx="34" cy="34" r="25"/><path d="M23 35l8 8 15-17"/></svg>
<h2>Thanks, <span class="who-name">friend</span>!</h2>
<p class="sub">In a real site, we’d call you back within minutes. This is a demo, so nothing was sent.</p>
</div>
</div>"""


def hero(h1, lead, image_html, chip, selected="", crumbs="", fc=("Free estimates", "No pressure, no obligation"), fc2=("Fully cleaned up", "Debris hauled away")):
    return f"""<section class="hero">
<span class="blob b1"></span><span class="blob b2"></span><span class="blob b3"></span>
<div class="container hero-grid">
<div>
{crumbs}
<span class="chip"><i></i>{chip}</span>
<h1>{words(h1)}</h1>
<p class="lead">{lead}</p>
{form(selected)}
<div class="mini-trust"><span>{I["shield"]} Insured crews</span><span>{I["clock"]} Same-day estimates</span><span>{I["leaf"]} Tidy cleanup</span></div>
</div>
<div class="hero-visual">
<div class="spin-badge" aria-hidden="true"><svg class="ring" viewBox="0 0 120 120"><defs><path id="c" d="M60 60m-44 0a44 44 0 1 1 88 0a44 44 0 1 1-88 0"/></defs><text font-family="DM Sans,sans-serif" font-size="10.5" font-weight="700" letter-spacing="2.4" fill="#0E2A1C"><textPath href="#c">LOCAL • INSURED • TRUSTED •</textPath></text></svg><svg class="core" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l2.6 6.4 6.9.5-5.3 4.5 1.7 6.7L12 16.4 6.1 20.1l1.7-6.7L2.5 8.9l6.9-.5z"/></svg></div>
<div class="arch">{image_html}</div>
<div class="float-card fc1"><span class="ic">{I["shield"]}</span><div>{fc[0]}<small>{fc[1]}</small></div></div>
<div class="float-card fc2"><span class="ic">{I["bolt"]}</span><div>{fc2[0]}<small>{fc2[1]}</small></div></div>
</div>
</div>
</section>"""


def wave(fill="#FBFDF8", flip=False):
    t = ' style="transform:scaleY(-1)"' if flip else ""
    return f'<svg class="wave" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true"{t}><path fill="{fill}" d="M0 40c240 50 480 50 720 20S1200 0 1440 30v50H0z"/></svg>'


def faq_html(faqs):
    items = "".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)
    return f'<div class="faq">{items}</div>'


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q.replace("&amp;", "&"), "acceptedAnswer": {"@type": "Answer", "text": a.replace("&amp;", "&")}} for q, a in faqs]}


def crumb_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{BASE}/{p}"} for i, (n, p) in enumerate(items)]}


def crumbs_html(rel, trail):
    lis = f'<li><a href="{rel or "./"}">Home</a></li>'
    for n, href in trail[:-1]:
        lis += f'<li><a href="{rel}{href}">{n}</a></li>'
    lis += f'<li aria-current="page">{trail[-1][0]}</li>'
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'


def business_schema(area=None):
    s = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Sunshine Tree & Stump (fictional demo)",
         "url": BASE + "/", "telephone": "+1-305-555-0147", "image": curl("hero", 1400),
         "description": "Fictional demo company: tree removal, trimming and stump grinding in Miami, FL.",
         "address": {"@type": "PostalAddress", "addressLocality": "Miami", "addressRegion": "FL", "addressCountry": "US"},
         "areaServed": [{"@type": "City", "name": c["name"]} for c in CITIES.values()] if not area else {"@type": "City", "name": area},
         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "07:00", "closes": "18:00"}]}
    return s


def write(path, html):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)


def cta_block(title="Ready for a healthier, safer yard?"):
    return f"""<section class="sec" style="padding-top:0"><div class="container"><div class="cta rv">
<h2>{title}</h2><p>Request your free estimate and we’ll call you back quickly. No pressure, no obligation.</p>
<div class="row"><a class="btn btn-sun" href="#estimate">Get a Free Estimate {I["arrow"]}</a><a class="btn btn-ghost" href="tel:{PHONE_TEL}">{I["phone"]} {PHONE_DISPLAY}</a></div>
</div></div></section>"""


def city_cards(rel, only=None, small=False):
    out = ""
    for n, (k, c) in enumerate(CITIES.items()):
        if only and k not in only:
            continue
        out += f"""<a class="card area-card glow rv" style="--d:{n}" href="{rel}areas/{k}/"><div class="ph">{img(c["img"], c["alt"], "(max-width:640px) 100vw, 25vw")}</div>
<div class="tx"><h3>{c["name"]}</h3><p>{c["blurb"]}</p><span class="more">Tree service in {c["name"]} {I["arrow"]}</span></div></a>"""
    return out


def svc_cards(rel, note=""):
    out = ""
    cls = ["c-wide", "c-a", "c-b"]
    for n, (k, s) in enumerate(SERVICES.items()):
        out += f"""<a class="card svc glow rv {cls[n]}" style="--d:{n}" href="{rel}services/{k}/"><div class="ph">{img(s["img"], s["alt"], "(max-width:640px) 100vw, 50vw")}</div>
<div class="tx"><h3>{s["name"]}</h3><p>{s["blurb"]}</p><span class="more">Learn more {I["arrow"]}</span></div></a>"""
        if n == 0:
            out += note
    return out


# ---------------------------------------------------------------- pages
NOTE = '''<div class="card c-note rv" style="--d:3"><div><h3>Also on the truck</h3><p>Palm tree care, storm and hurricane cleanup, lot clearing and arborist advice.</p></div><div class="pills"><span>Palm care</span><span>Storm cleanup</span><span>Lot clearing</span><span>Hurricane prep</span></div></div>'''


def build_home():
    rel = ""
    title = "Sunshine Tree & Stump | Tree Service in Miami, FL"
    desc = "Tree removal, trimming and stump grinding in Miami. Insured crews, tidy cleanup and free estimates across Miami-Dade. (Fictional demo site.)"
    hero_img = img("hero", "Arborist in an orange helmet trimming a tall royal palm tree in a sunny Miami neighborhood", "(max-width:1020px) 90vw, 45vw", lazy=False)
    marquee = "".join(f"<span>{x}</span>" for x in ["Tree Removal", "Tree Trimming", "Stump Grinding", "Palm Care", "Storm Cleanup", "Free Estimates", "Coral Gables", "Miami Beach", "Hialeah", "Homestead"] * 2)
    body = header(rel, "home") + "<main id=\"main\">" + hero("Tree Service in Miami that’s [[done right]]", "Tree removal, trimming and stump grinding for Miami-Dade homes. Done safely, cleaned up completely and quoted free.", hero_img, "Now booking this week across Miami-Dade") + f"""
<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee}{marquee}</div></div>

<section class="sec"><div class="container">
<div class="sec-head"><span class="eyebrow">What we do</span><h2 class="rv">Tree care for every corner of your yard</h2><p class="lead rv">From a single dead palm to a full-lot cleanup, we have the crews and equipment to handle it safely.</p></div>
<div class="bento">{svc_cards(rel, NOTE)}
</div></div></section>

<section class="sec" style="background:var(--mint)">
<div class="container split">
<div class="photo tilt rv">{img("service-trimming", "Arborist shaping a healthy tree canopy", "(max-width:1020px) 90vw, 45vw")}</div>
<div>
<span class="eyebrow">Why Sunshine</span>
<h2 class="rv">The crew that treats your yard like their own</h2>
<ul class="checks">
<li class="rv"><span class="ck">{I["shield"]}</span><div><b>Safety first, every job</b><span class="d">Insured crews, proper rigging and a clear plan before the first cut.</span></div></li>
<li class="rv" style="--d:1"><span class="ck">{I["clock"]}</span><div><b>Fast, honest estimates</b><span class="d">Free on-site quotes, with the price explained before work starts.</span></div></li>
<li class="rv" style="--d:2"><span class="ck">{I["leaf"]}</span><div><b>We respect your trees</b><span class="d">We remove only when we should, and prune to keep trees healthy.</span></div></li>
<li class="rv" style="--d:3"><span class="ck">{I["bolt"]}</span><div><b>Storm-ready response</b><span class="d">Priority scheduling for fallen limbs and hurricane damage.</span></div></li>
</ul>
<a class="btn btn-dark" href="#estimate">Request an estimate {I["arrow"]}</a>
</div></div>
<div class="container"><div class="stats">
<div class="stat rv"><b data-count="15" data-suffix="+">15+</b><span>Years of experience</span></div>
<div class="stat rv" style="--d:1"><b data-count="4800" data-suffix="+">4,800+</b><span>Trees handled</span></div>
<div class="stat rv" style="--d:2"><b data-count="4" data-suffix="">4</b><span>Cities in this demo</span></div>
<div class="stat rv" style="--d:3"><b data-count="24" data-suffix="/7">24/7</b><span>Storm response</span></div>
</div>
<p class="demo-tag">Sample figures for demonstration only</p></div>
</section>

<section class="sec"><div class="container">
<div class="sec-head center"><span class="eyebrow">How it works</span><h2 class="rv">Simple from first call to final rake</h2></div>
<div class="steps">
<div class="step rv"><h3>Free estimate</h3><p>Tell us what you need and we’ll visit, look at the tree and give you a clear price.</p></div>
<div class="step rv" style="--d:1"><h3>Safety plan</h3><p>We map the drop zones, rigging and access so your property stays protected.</p></div>
<div class="step rv" style="--d:2"><h3>Careful work</h3><p>Our trained crew gets the job done efficiently, with the right equipment.</p></div>
<div class="step rv" style="--d:3"><h3>Full cleanup</h3><p>We haul away debris and leave your yard tidy, ready to enjoy.</p></div>
</div></div></section>

<section class="sec areas-bg" id="areas">
{wave("#FBFDF8", True).replace('class="wave"', 'class="wave" style="position:absolute;top:-1px;left:0;transform:scaleY(-1)"')}
<div class="container">
<div class="sec-head"><span class="eyebrow">Areas we serve</span><h2 class="rv">Local tree service across Miami-Dade</h2><p class="lead rv">Choose your city to see local tips, common trees and how we work in your neighborhood.</p></div>
<div class="areas-grid">{city_cards(rel)}</div>
<p class="also rv"><b>Also serving:</b> Doral, Kendall, Pinecrest, Aventura, North Miami, Miami Gardens, Cutler Bay and Miramar.</p>
</div></section>

<section class="sec"><div class="container">
<div class="sec-head center"><span class="eyebrow">Reviews</span><h2 class="rv">What neighbors say</h2></div>
<div class="reviews">
<div class="rev rv"><div class="stars">★★★★★</div><p>They showed up on time, explained the plan and left the yard cleaner than before. Easy from start to finish.</p><div class="who"><i>M</i><div>Maria G.<small>Coral Gables</small></div></div></div>
<div class="rev rv" style="--d:1"><div class="stars">★★★★★</div><p>Our palms look fantastic and the crew was careful around the pool. The estimate was clear and the price held.</p><div class="who"><i>D</i><div>Daniel R.<small>Miami Beach</small></div></div></div>
<div class="rev rv" style="--d:2"><div class="stars">★★★★★</div><p>A big mango was leaning toward the house. They took it down in sections and ground the stump the same day.</p><div class="who"><i>L</i><div>Luis P.<small>Hialeah</small></div></div></div>
</div>
<p class="demo-tag">Sample reviews written for this demo, not from real customers</p>
</div></section>

<section class="sec" style="padding-top:0"><div class="container">
<div class="sec-head center"><span class="eyebrow">FAQ</span><h2 class="rv">Questions we hear a lot</h2></div>
{faq_html([("Do you offer free estimates?", "Yes. Send your name, phone and the service you need, and we schedule a free on-site estimate."), ("Are your crews insured?", "Yes. Our crews carry insurance and follow safe rigging practices on every job."), ("Do you clean up after the work?", "Always. Branches, logs and debris are hauled away unless you want to keep the wood."), ("Can you help after a hurricane or storm?", "Yes. Storm damage and fallen trees get priority scheduling.")])}
</div></section>
{cta_block()}
</main>""" + footer(rel)
    schemas = [business_schema(), faq_schema([("Do you offer free estimates?", "Yes. Send your name, phone and the service you need, and we schedule a free on-site estimate."), ("Are your crews insured?", "Yes. Our crews carry insurance and follow safe rigging practices on every job."), ("Do you clean up after the work?", "Always. Branches, logs and debris are hauled away unless you want to keep the wood."), ("Can you help after a hurricane or storm?", "Yes. Storm damage and fallen trees get priority scheduling.")])]
    write("index.html", head(rel, title, desc, "", curl("hero", 1200), schemas) + "\n" + body)
    PAGES_ALL.append("")


def build_service(key, s):
    rel = "../../"
    path = f"services/{key}/"
    trail = [("Services", f"services/{key}/"), (s["name"], path)]
    crumb = crumbs_html(rel, trail)
    hero_img = img(s["img"], s["alt"], "(max-width:1020px) 90vw, 45vw", lazy=False)
    inc = "".join(f'<li class="rv" style="--d:{n}"><span class="ck">{I["check"]}</span><div><b>{a}</b><span class="d">{b}</span></div></li>' for n, (a, b) in enumerate(s["includes"]))
    when = "".join(f"<li>{x}</li>" for x in s["when"])
    cities = "".join(f'<li><a href="{rel}areas/{k}/">{s["name"]} in {c["name"]} {I["arrow"]}</a></li>' for k, c in CITIES.items())
    others = "".join(f'<li><a href="{rel}services/{k}/">{v["name"]} {I["arrow"]}</a></li>' for k, v in SERVICES.items() if k != key)
    body = header(rel, "services") + '<main id="main">' + hero(s["h1"], s["lead"], hero_img, f"{s['name']} · Miami-Dade County", s["name"], crumb) + f"""
<section class="sec"><div class="container two">
<div class="prose">
<span class="eyebrow">What’s included</span>
<h2 class="rv" style="margin-top:0">{s["name"]} the right way</h2>
<ul class="checks">{inc}</ul>
<h2 class="rv">When to call us</h2>
<ul class="rv">{when}</ul>
<p class="rv">Not sure what your tree needs? Start with the free estimate. We’ll tell you honestly if it can wait, if trimming is enough or if removal is the safer call.</p>
<h2 class="rv">{s["name"]} across Miami-Dade</h2>
<p class="rv">We provide {s["name"].lower()} in Coral Gables, Miami Beach, Hialeah, Homestead and surrounding neighborhoods. Pick your city to see what we typically see locally.</p>
</div>
<aside class="aside">
<div class="panel rv"><h3>{s["name"]} by city</h3><ul class="linklist">{cities}</ul></div>
<div class="panel rv"><h3>Other services</h3><ul class="linklist">{others}</ul></div>
<div class="panel rv" style="background:var(--mint);border:0"><h3>Prefer to talk?</h3><p style="margin-bottom:14px">Call {PHONE_DISPLAY}. Mon–Sat 7am–6pm, storm emergencies 24/7.</p><a class="btn btn-dark btn-sm" href="tel:{PHONE_TEL}">{I["phone"]} Call now</a></div>
</aside></div></section>
<section class="sec" style="padding-top:0"><div class="container"><div class="sec-head center"><span class="eyebrow">FAQ</span><h2 class="rv">{s["name"]} questions answered</h2></div>{faq_html(s["faqs"])}</div></section>
{cta_block(f"Ready to schedule {s['name'].lower()}?")}
</main>""" + footer(rel)
    schemas = [
        {"@context": "https://schema.org", "@type": "Service", "name": s["name"] + " in Miami, FL", "serviceType": s["name"],
         "description": s["desc"], "provider": {"@type": "LocalBusiness", "name": "Sunshine Tree & Stump (fictional demo)", "telephone": "+1-305-555-0147"},
         "areaServed": [{"@type": "City", "name": c["name"]} for c in CITIES.values()]},
        crumb_schema([("Home", ""), ("Services", path), (s["name"], path)]),
        faq_schema(s["faqs"]),
    ]
    write(path + "index.html", head(rel, s["title"], s["desc"], path, curl(s["img"], 1024), schemas) + "\n" + body)
    PAGES_ALL.append(path)


def build_city(key, c):
    rel = "../../"
    path = f"areas/{key}/"
    trail = [("Areas We Serve", f"areas/{key}/"), (c["name"], path)]
    crumb = crumbs_html(rel, trail)
    hero_img = img(c["img"], c["alt"], "(max-width:1020px) 90vw, 45vw", lazy=False)
    paras = "".join(f'<p class="rv">{p}</p>' for p in c["intro"])
    trees = "".join(f"<span>{t}</span>" for t in c["trees"])
    hoods = "".join(f"<span>{t}</span>" for t in c["areas"])
    svc = "".join(f'<li><a href="{rel}services/{k}/">{v["name"]} in {c["name"]} {I["arrow"]}</a></li>' for k, v in SERVICES.items())
    nearby = "".join(f'<li><a href="{rel}areas/{k}/">{v["name"]} {I["arrow"]}</a></li>' for k, v in CITIES.items() if k != key)
    cards = ""
    for n, (k, s) in enumerate(SERVICES.items()):
        cards += f"""<a class="card svc glow rv c-c" style="--d:{n};grid-column:span 2" href="{rel}services/{k}/"><div class="ph">{img(s["img"], s["alt"], "(max-width:640px) 100vw, 33vw")}</div>
<div class="tx"><h3>{s["name"]} in {c["name"]}</h3><p>{s["blurb"]}</p><span class="more">Learn more {I["arrow"]}</span></div></a>"""
    body = header(rel, "areas") + '<main id="main">' + hero(c["h1"], c["lead"], hero_img, f"Serving {c['name']} and nearby neighborhoods", "", crumb, ("Local crews", f"Serving {c['name']}")) + f"""
<section class="sec"><div class="container two">
<div class="prose">
<span class="eyebrow">Local tree care</span>
<h2 class="rv" style="margin-top:0">Tree service built for {c["name"]}</h2>
{paras}
<h2 class="rv">Trees we see most in {c["name"]}</h2>
<div class="tags rv">{trees}</div>
<h2 class="rv">Neighborhoods we cover</h2>
<div class="tags rv">{hoods}</div>
<h2 class="rv">How we work here</h2>
<p class="rv">{c["local"]}</p>
</div>
<aside class="aside">
<div class="panel rv"><h3>Services in {c["name"]}</h3><ul class="linklist">{svc}</ul></div>
<div class="panel rv"><h3>Nearby cities</h3><ul class="linklist">{nearby}</ul></div>
<div class="panel rv" style="background:var(--mint);border:0"><h3>Prefer to talk?</h3><p style="margin-bottom:14px">Call {PHONE_DISPLAY}. Mon–Sat 7am–6pm, storm emergencies 24/7.</p><a class="btn btn-dark btn-sm" href="tel:{PHONE_TEL}">{I["phone"]} Call now</a></div>
</aside></div></section>
<section class="sec areas-bg"><div class="container"><div class="sec-head"><span class="eyebrow">Our services</span><h2 class="rv">What we do in {c["name"]}</h2></div><div class="bento">{cards}</div></div></section>
<section class="sec"><div class="container"><div class="sec-head center"><span class="eyebrow">FAQ</span><h2 class="rv">{c["name"]} tree service questions</h2></div>{faq_html(c["faqs"])}</div></section>
{cta_block(f"Need a tree pro in {c['name']}?")}
</main>""" + footer(rel)
    schemas = [business_schema(c["name"]), crumb_schema([("Home", ""), ("Areas We Serve", path), (c["name"], path)]), faq_schema(c["faqs"])]
    write(path + "index.html", head(rel, c["title"], c["desc"], path, curl(c["img"], 1024), schemas) + "\n" + body)
    PAGES_ALL.append(path)


def build_contact():
    rel = "../"
    path = "contact/"
    crumb = crumbs_html(rel, [("Contact", path)])
    hero_img = img("hero", "Arborist trimming a palm tree in Miami", "(max-width:1020px) 90vw, 45vw", lazy=False)
    body = header(rel, "contact") + '<main id="main">' + hero("Get your free tree service [[estimate]]", "Tell us your name, phone and what you need. We’ll call you back to schedule a free on-site estimate.", hero_img, "Quick call-backs, Monday to Saturday", "", crumb) + f"""
<section class="sec"><div class="container">
<div class="contact-cards">
<div class="panel rv"><b>Call</b><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><p style="margin:6px 0 0;color:var(--ink-2)">Mon–Sat 7am–6pm. Storm emergencies 24/7.</p></div>
<div class="panel rv" style="--d:1"><b>Service area</b><p style="margin:0;color:var(--ink-2)">Miami-Dade County, including Coral Gables, Miami Beach, Hialeah, Homestead and nearby cities.</p></div>
<div class="panel rv" style="--d:2"><b>What to expect</b><p style="margin:0;color:var(--ink-2)">A quick call, a free on-site look at your trees and a clear written price before any work starts.</p></div>
</div></div></section>
{cta_block("Let’s talk about your trees")}
</main>""" + footer(rel)
    schemas = [business_schema(), crumb_schema([("Home", ""), ("Contact", path)])]
    write(path + "index.html", head(rel, "Contact Sunshine Tree & Stump | Free Tree Service Estimate", "Request a free tree service estimate in Miami. Share your name, phone and service and we will call you back. (Fictional demo site.)", path, curl("hero", 1200), schemas) + "\n" + body)
    PAGES_ALL.append(path)


build_home()
for k, v in SERVICES.items():
    build_service(k, v)
for k, v in CITIES.items():
    build_city(k, v)
build_contact()

write("assets/img/favicon.svg", logo().replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
write("robots.txt", "# Demo site: not for search engines.\nUser-agent: *\nDisallow: /\n")
urls = "".join(f"  <url><loc>{BASE}/{p}</loc></url>\n" for p in PAGES_ALL)
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
write(".nojekyll", "")
print("built", len(PAGES_ALL), "pages")
