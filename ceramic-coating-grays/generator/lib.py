"""Shared layout + helpers for the Adonai Ceramic Coating Grays static site."""
import json, html, os

SITE = "https://www.ceramiccoatinggrays.co.uk"   # change in one place if the domain differs
NAME = "Adonai Ceramic Coating Grays"
TEL = "+447979152568"
TEL_SHOW = "07979 152568"
WA = "https://wa.me/447979152568"
STREET = "Unit 2, Direct Properties"
TOWN = "Grays"
COUNTY = "Essex"
PC = "RM16 4LL"
ADDR_ONE = f"{STREET}, {TOWN}, {COUNTY} {PC}"
MAPS_Q = "https://www.google.com/maps/search/?api=1&query=Unit+2+Direct+Properties+Grays+RM16+4LL"
MAP_EMBED = "https://www.google.com/maps?q=Unit+2+Direct+Properties,+Grays+RM16+4LL&output=embed"
DIRECTIONS = "https://www.google.com/maps/dir/?api=1&destination=Unit+2+Direct+Properties+Grays+RM16+4LL"
FIRST_SENTENCE = ("Adonai Ceramic Coating Grays is a car detailing studio in Grays, Essex that specialises in "
                  "ceramic coating and paint correction.")
HOURS = [("Monday", "08:30", "18:30"), ("Tuesday", "08:30", "18:30"), ("Wednesday", "15:00", "18:30"),
         ("Thursday", "15:00", "18:30"), ("Friday", "09:00", "18:00"), ("Saturday", "09:00", "18:00"),
         ("Sunday", "08:30", "18:30")]

from config import *

PHOTOS = json.load(open(os.path.join(os.path.dirname(__file__), "photos.json")))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "website")  # build output folder
PAGES = []  # (path, priority) for the sitemap

e = html.escape

ICON_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.8 2z"/></svg>'
ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.4-1.5-.9-.8-1.5-1.8-1.6-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.5.2-.7.2-1.3.2-1.5-.1-.1-.3-.2-.6-.3zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>'
ICON_QUOTE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 4h16v12H8l-4 4z"/><path d="M8 9h8M8 12h5"/></svg>'

NAV = [("/", "Ceramic Coating"), ("/ceramic-coating-prices-grays/", "Prices"), ("/services/", "Services"),
       ("/areas/", "Areas"), ("/our-work/", "Our Work"), ("/reviews/", "Reviews"), ("/faq/", "FAQ"),
       ("/blog/", "Blog"), ("/contact/", "Contact")]
AREA_PC = {"Grays": "RM16, RM17, RM20", "Thurrock": "RM15–RM20, SS17", "Chadwell St Mary": "RM16 4", "Tilbury": "RM18",
           "Stanford-le-Hope": "SS17", "Corringham": "SS17", "South Ockendon": "RM15", "Chafford Hundred": "RM16 6",
           "Purfleet": "RM19", "Orsett": "RM16 3", "Basildon": "SS13–SS16", "Brentwood": "CM13–CM15",
           "Romford": "RM1–RM7", "Hornchurch": "RM11–RM12", "Upminster": "RM14"}


def img(pid, cls="", eager=False, sizes="(max-width: 860px) 100vw, 50vw", alt=None):
    p = PHOTOS[pid]
    a = e(alt or p["alt"])
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="/img/{p["slug"]}.webp" srcset="/img/{p["slug"]}-640.webp {p["tw"]}w, /img/{p["slug"]}.webp {p["w"]}w" '
            f'sizes="{sizes}" width="{p["w"]}" height="{p["h"]}" alt="{a}" {load}{(" class=" + chr(34) + cls + chr(34)) if cls else ""}>')


def wa_link(msg="Hi Fabio, I'd like a quote for ceramic coating in Grays."):
    from urllib.parse import quote
    return f"{WA}?text={quote(msg)}"


def btns(msg=None, quote=True):
    q = '<a class="btn btn-line" href="#quote">Get a quote</a>' if quote else ""
    return (f'<div class="btn-row"><a class="btn btn-wa" href="{wa_link(msg) if msg else wa_link()}">{ICON_WA} WhatsApp Fabio</a>'
            f'<a class="btn btn-gold" href="tel:{TEL}">{ICON_PHONE} Call {TEL_SHOW}</a>{q}</div>')


def biz_schema():
    days = {"Monday": "Mo", "Tuesday": "Tu", "Wednesday": "We", "Thursday": "Th", "Friday": "Fr", "Saturday": "Sa", "Sunday": "Su"}
    return {
        "@type": ["AutomotiveBusiness", "LocalBusiness"],
        "@id": SITE + "/#business",
        "name": NAME,
        "description": FIRST_SENTENCE + " Studio at " + ADDR_ONE + ". 1, 3 and 5-year ceramic coatings, paint correction, interior treatment, ambient lighting and brake caliper colour change.",
        "url": SITE + "/",
        "telephone": TEL,
        "logo": SITE + "/icon-512.png",
        "image": [SITE + "/img/" + PHOTOS["01"]["slug"] + ".webp", SITE + "/img/" + PHOTOS["26"]["slug"] + ".webp",
                  SITE + "/img/brand/og-adonai-ceramic-coating-grays.jpg"],
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": TOWN, "addressRegion": COUNTY,
                    "postalCode": PC, "addressCountry": "GB"},
        "hasMap": GBP_MAPS_URL or MAPS_Q,
        "geo": {"@type": "GeoCoordinates", "latitude": GEO_LAT, "longitude": GEO_LNG},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": o, "closes": c} for d, o, c in HOURS],
        "priceRange": "£230–£1,200",
        "currenciesAccepted": "GBP",
        "knowsLanguage": ["en-GB", "pt-BR"],
        "areaServed": [{"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates", "latitude": GEO_LAT, "longitude": GEO_LNG},
                        "geoRadius": SERVICE_RADIUS_M}] + [{"@type": "City", "name": n} for n in
                       ["Grays", "Thurrock", "Chadwell St Mary", "Tilbury", "Stanford-le-Hope", "Corringham", "South Ockendon",
                        "Chafford Hundred", "Purfleet", "Orsett", "Basildon", "Brentwood", "Romford", "Hornchurch", "Upminster"]],
        "knowsAbout": [{"@type": "Thing", "name": "Ceramic coating", "sameAs": "https://en.wikipedia.org/wiki/Ceramic_coating"},
                       {"@type": "Thing", "name": "Auto detailing", "sameAs": "https://en.wikipedia.org/wiki/Auto_detailing"},
                       "Paint correction", "Machine polishing", "Car interior detailing", "Car ambient lighting", "Brake caliper painting",
                       {"@type": "Place", "name": "Grays, Essex", "sameAs": "https://en.wikipedia.org/wiki/Grays"},
                       {"@type": "Place", "name": "Thurrock", "sameAs": "https://en.wikipedia.org/wiki/Thurrock"}],
        "founder": {"@type": "Person", "name": "Fabio"},
        "makesOffer": [
            offer("1-year paint enhancement (1-stage correction + 1-year protection)", 300, 300, "/paint-correction-grays/"),
            offer("3-year ceramic coating", 700, 1000, "/ceramic-coating-prices-grays/"),
            offer("5-year ceramic coating", 1100, 1200, "/ceramic-coating-prices-grays/"),
            offer("2-stage paint correction + 3-year protection", 800, 800, "/paint-correction-grays/"),
            offer("Interior treatment", 300, None, "/interior-detailing-grays/"),
            offer("Car ambient lighting", 350, None, "/car-ambient-lighting-essex/"),
            offer("Brake caliper colour change", 230, None, "/brake-caliper-painting-essex/"),
        ],
        **({"sameAs": [u for _, u in SOCIALS]} if SOCIALS else {}),
    }


def offer(name, lo, hi, path):
    ps = {"@type": "PriceSpecification", "priceCurrency": "GBP", "minPrice": lo}
    if hi and hi != lo:
        ps["maxPrice"] = hi
    elif hi == lo:
        ps = {"@type": "PriceSpecification", "priceCurrency": "GBP", "price": lo}
    return {"@type": "Offer", "itemOffered": {"@type": "Service", "name": name, "url": SITE + path},
            "priceSpecification": ps, "areaServed": "Grays, Thurrock, Essex"}


def crumbs_html(crumbs):
    if not crumbs:
        return ""
    items = '<li><a href="/">Home</a></li>' + "".join(
        f'<li><a href="{p}">{e(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{e(n)}</li>'
        for i, (p, n) in enumerate(crumbs))
    return f'<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>{items}</ol></nav>'


def crumbs_schema(crumbs, path):
    lst = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    for i, (p, n) in enumerate(crumbs or []):
        lst.append({"@type": "ListItem", "position": i + 2, "name": n, "item": SITE + p})
    return {"@type": "BreadcrumbList", "@id": SITE + path + "#breadcrumb", "itemListElement": lst}


def faq_html(faqs, title="Questions people ask"):
    items = "".join(f'<details><summary>{e(q)}</summary><div class="a"><p>{a}</p></div></details>' for q, a in faqs)
    return f'<div class="faq"><h2>{e(title)}</h2>{items}</div>'


def faq_schema(faqs, path):
    import re
    return {"@type": "FAQPage", "@id": SITE + path + "#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faqs]}


# Quote estimator (playbook #20, #31, #76, #82, #102, #104, #105, #107, #115, #122)
SERVICE_OPTIONS = [
    # (value, range shown, paint service?)
    ("Ceramic coating – 3 years", "£700–£1,000", True),
    ("Ceramic coating – 5 years", "£1,100–£1,200", True),
    ("Paint enhancement – 1-stage correction + 1-year protection", "£300", True),
    ("Paint correction – 2-stage + 3-year protection", "around £800", True),
    ("Interior treatment", "from £300", False),
    ("Ambient lighting", "from £350", False),
    ("Brake caliper colour change", "from £230", False),
    ("Interior / seat colour change", "quote after inspection", False),
    ("Not sure – advise me", "", False),
]
ADDONS = [("Interior treatment", "from £300"), ("Brake caliper colour change", "from £230"), ("Ambient lighting", "from £350")]


def quote_form(title="Instant ceramic coating estimate", area="", service="", fid="quote"):
    opts = '<option value="">Choose a service…</option>' + "".join(
        f'<option value="{e(n)}" data-range="{e(r)}" data-paint="{1 if p else 0}"{" selected" if n == service else ""}>{e(n)}</option>'
        for n, r, p in SERVICE_OPTIONS)
    adds = "".join(f'<label class="chk"><input type="checkbox" name="addon" value="{e(n)} ({e(r)})"> {e(n)} <span class="muted">{e(r)}</span></label>' for n, r in ADDONS)
    offers = "".join(f'<li>{e(o)}</li>' for o in CONFIRMED_OFFERS)
    return f'''<form class="quote" id="{fid}" action="{WA}" method="get" aria-label="Quote estimator">
<span class="eyebrow">Free estimate · 2 quick steps · reply on WhatsApp</span>
<h2 class="qh">{e(title)}</h2>
<div class="step1">
<label for="{fid}-service">1. What do you need?</label>
<select id="{fid}-service" name="service" required>{opts}</select>
<fieldset class="seg"><legend>2. Car size</legend>
<label><input type="radio" name="size" value="Small / hatchback"><span>Small</span></label>
<label><input type="radio" name="size" value="Saloon / estate / coupe" checked><span>Medium</span></label>
<label><input type="radio" name="size" value="Large SUV / 4x4"><span>SUV / 4x4</span></label></fieldset>
<fieldset class="seg paint-only"><legend>3. Paint condition</legend>
<label><input type="radio" name="condition" value="Good / new"><span>Good / new</span></label>
<label><input type="radio" name="condition" value="Light swirls" checked><span>Light swirls</span></label>
<label><input type="radio" name="condition" value="Heavy swirls / scratches"><span>Heavy marks</span></label></fieldset>
<details class="addons"><summary>Add extras (optional)</summary>{adds}</details>
<p class="estimate" aria-live="polite"></p>
<button type="button" class="btn btn-gold to-step2" style="width:100%">See my estimate on WhatsApp →</button>
</div>
<div class="step2">
<p class="estimate est2" aria-live="polite"></p>
<div class="row">
<div><label for="{fid}-name">Your name</label><input id="{fid}-name" name="name" autocomplete="name" required></div>
<div><label for="{fid}-phone">Mobile number</label><input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
</div>
<div class="row">
<div><label for="{fid}-car">Make and model</label><input id="{fid}-car" name="car" placeholder="e.g. BMW X5" autocomplete="off"></div>
<div><label for="{fid}-area">Your area</label><input id="{fid}-area" name="area" value="{e(area)}" placeholder="e.g. Tilbury" data-area-input></div>
</div>
<label for="{fid}-date">Preferred drop-off</label>
<div class="row"><input id="{fid}-date" name="date" type="date">
<fieldset class="seg slim"><legend class="sr">Drop-off time</legend>
<label><input type="radio" name="slot" value="Morning drop-off" checked><span>Morning</span></label>
<label><input type="radio" name="slot" value="Afternoon drop-off"><span>Afternoon</span></label></fieldset></div>
<button type="submit" class="btn btn-wa" style="width:100%;margin-top:14px">{ICON_WA} Send to Fabio on WhatsApp</button>
<button type="button" class="btn btn-line to-step1" style="width:100%;margin-top:8px">Back</button>
</div>
<ul class="promise"><li>Price confirmed from your photos before any work starts</li><li>Nothing added without your OK</li>{offers}</ul>
<p class="fine">Too busy for a form? <a href="{wa_link("Hi Fabio, here are 3 photos of my car for a ceramic coating price:")}">WhatsApp 3 photos of your paint</a> for a price range. Got a quote from another studio? Send it over and Fabio will tell you honestly what's included. Or call <a href="tel:{TEL}">{TEL_SHOW}</a>.</p>
</form>'''


PAINT_CHECK = [
    ("swirls", "Fine circles or 'spider webs' show under street lights or sunshine"),
    ("dull", "Dark paint looks flat, cloudy or faded"),
    ("rough", "Paint feels rough to the touch after a wash"),
    ("beading", "Water no longer beads or slides off"),
    ("etch", "Bird lime or water spots have left marks"),
    ("light", "Light scratches you can't catch with a fingernail"),
    ("deep", "Scratches you CAN catch with a fingernail, or chips to the primer"),
    ("new", "The car is new or nearly new"),
]


def paint_check():
    items = "".join(f'<label class="chk"><input type="checkbox" value="{k}"> {e(t)}</label>' for k, t in PAINT_CHECK)
    return f'''<div class="paintcheck card" id="paint-check"><span class="eyebrow">Free 30-second paint check</span>
<h2>Does my car need paint correction before ceramic coating?</h2>
<p>Tick what you can see on your car. You'll get Fabio's usual recommendation instantly.</p>
<div class="pc-list">{items}</div>
<p class="pc-out" aria-live="polite"><strong>Tick anything above to see a recommendation.</strong></p>
<div class="btn-row"><a class="btn btn-wa pc-wa" href="{wa_link("Hi Fabio, I did the paint check on your website.")}">{ICON_WA} Send my result to Fabio</a><button type="button" class="btn btn-line pc-print">Print checklist</button></div>
</div>'''


REVIEWS = [
    ("Ricardo Chaves", "Really good service. I've been a client for a few years now and definitely will not swap for another company. The prices are amazing and they definitely understand what I always want. Always shows me all the best options to pick and keep me in the loop with everything that will be done. Impeccable work. I recommend Adonai to everyone!", ""),
    ("Eduardo Picoli", "Excellent services, Fabio pay attention to every single detail. Have been using him for a good few years now. Very happy.", ""),
    ("Roberto Adamo", "Done an amazing job of paint correcting and ceramic coating my BMW. Thanks so much for all the hard work!!", "Local Guide"),
    ("Rhalf Lo Turco", "Amazing work thank you for that my car looks a lot better.", "Porsche Panamera"),
    ("Luan Furtado", "Excellent professional who removed all the details from a poorly done paint job elsewhere.", "Translated from Portuguese"),
    ("Andre Ricardo Ferreira", "Excellent work, the guys are professional, I recommend them and highly recommend them.", ""),
    ("Fausto Souza", "My car looks new again.", "Clay bar treatment"),
    ("João Adorno", "Great price…", ""),
]
REVIEW_NOTE = ("Real Google reviews left by Fabio's clients under the studio's previous name, Adonai Auto Spa. "
               "Same owner, same studio, same hands on your car.")


def reviews_html(n=3, title="What Fabio's clients say"):
    cards = "".join(f'''<article class="review"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div>
<blockquote>“{e(t)}”</blockquote><cite>{e(nm)}{(' · <span class="muted">' + e(tag) + '</span>') if tag else ''}</cite></article>''' for nm, t, tag in REVIEWS[:n])
    return f'''<span class="eyebrow">Google reviews</span><h2>{e(title)}</h2>
<div class="grid-3" style="margin-top:22px">{cards}</div>
<p class="note" style="margin-top:14px">{e(REVIEW_NOTE)} <a href="/reviews/">Read all reviews</a>.</p>'''


AREAS = []  # filled by build: (path, name)


def areas_pills():
    return '<ul class="pills">' + "".join(f'<li><a href="{p}">Ceramic coating {e(n)}</a></li>' for p, n in AREAS) + "</ul>"


def hours_table():
    rows = "".join(f"<tr><td>{d}</td><td>{o}–{c}</td></tr>" for d, o, c in HOURS)
    return f'<div class="table-wrap"><table class="prices" style="min-width:0"><tbody>{rows}</tbody></table></div>'


def nap_block():
    return f'''<p><strong>{NAME}</strong><br>{e(STREET)}<br>{TOWN}, {COUNTY}<br>{PC}<br>
<a href="tel:{TEL}">{TEL_SHOW}</a> · <a href="{wa_link()}">WhatsApp</a><br><a href="{DIRECTIONS}" rel="noopener">Get driving directions to the studio</a></p>'''


def map_block():
    return f'<div class="map"><iframe src="{GBP_MAP_EMBED or MAP_EMBED}" title="Map to {NAME}, {ADDR_ONE}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>'


SOCIAL_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'


def image_objects(body, place):
    """ImageObject JSON-LD for every studio photo used on the page (playbook #32)."""
    import re
    seen, out = set(), []
    by_slug = {v["slug"]: v for v in PHOTOS.values()}
    for slug in re.findall(r'/img/([a-z0-9-]+?)(?:-640)?\.webp', body):
        if slug in seen or slug not in by_slug:
            continue
        seen.add(slug)
        v = by_slug[slug]
        out.append({"@type": "ImageObject", "contentUrl": SITE + "/img/" + slug + ".webp", "caption": v["alt"], "name": v["alt"],
                    "width": v["w"], "height": v["h"], "creditText": NAME, "copyrightHolder": {"@id": SITE + "/#business"},
                    "contentLocation": {"@type": "Place", "name": place,
                                        "address": {"@type": "PostalAddress", "addressLocality": place, "addressRegion": COUNTY,
                                                    "postalCode": AREA_PC.get(place, PC), "addressCountry": "GB"}}})
    return out[:12]


def videos_html(path):
    vids = VIDEOS.get(path, [])
    if not vids:
        return "", []
    html_ = "".join(f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{v}" title="{e(t)}" loading="lazy" allowfullscreen></iframe><p class="note">{e(t)}</p></div>' for v, t, d in vids)
    schema = [{"@type": "VideoObject", "name": t, "description": t + f" – {NAME}", "thumbnailUrl": f"https://i.ytimg.com/vi/{v}/hqdefault.jpg",
               "uploadDate": d, "embedUrl": f"https://www.youtube.com/embed/{v}", "contentUrl": f"https://www.youtube.com/watch?v={v}"} for v, t, d in vids]
    return f'<section class="block"><div class="wrap"><span class="eyebrow">Video</span><h2>Watch the work</h2><div class="grid-2">{html_}</div></div></section>', schema


def page(path, title, desc, body, crumbs=None, schema=None, og_img=None, priority="0.7", nav_key=None, robots="index,follow", place="Grays"):
    url = SITE + path
    vhtml, vschema = videos_html(path)
    body = body + vhtml
    graph = [
        biz_schema(),
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": NAME, "publisher": {"@id": SITE + "/#business"}, "inLanguage": "en-GB"},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "isPartOf": {"@id": SITE + "/#website"},
         "about": {"@id": SITE + "/#business"}, "inLanguage": "en-GB", "datePublished": PUBLISHED, "dateModified": MODIFIED,
         **({"breadcrumb": {"@id": url + "#breadcrumb"}} if crumbs else {})},
    ]
    if crumbs:
        graph.append(crumbs_schema(crumbs, path))
    graph += schema or []
    graph += image_objects(body, place)
    graph += vschema
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=None).replace("</", "<\\/")
    og = og_img or (SITE + "/img/brand/og-adonai-ceramic-coating-grays.jpg")
    navkey = nav_key or path
    navhtml = "".join(f'<li><a href="{p}"{" aria-current=" + chr(34) + "page" + chr(34) if p == navkey else ""}>{n}</a></li>' for p, n in NAV)
    navhtml += '<li><a class="nav-cta" href="/instant-quote/">Instant quote</a></li>'
    svc = "".join(f'<li><a href="{p}">{e(n)}</a></li>' for p, n in FOOTER_SERVICES)
    areas = "".join(f'<li><a href="{p}">Ceramic coating {e(n)}</a></li>' for p, n in AREAS)
    hours = "".join(f"<li>{d[:3]} {o}–{c}</li>" for d, o, c in HOURS)
    socials = ""
    if SOCIALS:
        socials = '<div class="follow"><h3>Follow us</h3><ul>' + "".join(
            f'<li><a href="{e(u)}" target="_blank" rel="noopener">{SOCIAL_ICON}<span>{e(n)}</span></a></li>' for n, u in SOCIALS) + "</ul></div>"
    ga = ""
    if GA4_ID:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>'
              f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA4_ID}');</script>")
    stamp = f'<p class="stamp wrap">Updated {UPDATED_LABEL} · Prices and hours checked with Fabio</p>' if path not in ("/404.html",) else ""
    PAGES.append((path, priority))
    quote_href = "#quote" if 'id="quote"' in body else "/instant-quote/"
    doc = f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{og}"><meta property="og:locale" content="en_GB">
<meta property="article:modified_time" content="{MODIFIED}">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="GB-THR"><meta name="geo.placename" content="Grays, Essex"><meta name="geo.position" content="{GEO_LAT};{GEO_LNG}"><meta name="ICBM" content="{GEO_LAT}, {GEO_LNG}">
<meta name="theme-color" content="#0E0E10">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preload" as="image" href="{HERO_PRELOAD.get(path, '')}" fetchpriority="high">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cardo:wght@400;700&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
{ga}
<script type="speculationrules">{{"prerender":[{{"where":{{"href_matches":["/instant-quote/","/contact/","/ceramic-coating-prices-grays/"]}},"eagerness":"moderate"}}],"prefetch":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>Ceramic coating studio in Grays, Essex · Open 7 days · Falamos Português</span><span><a href="tel:{TEL}">{TEL_SHOW}</a> · <a href="{wa_link()}">WhatsApp</a></span></div></div>
<header class="site"><div class="wrap">
<a class="brand" href="/" aria-label="{NAME} home"><img src="/img/brand/adonai-logo-horizontal-dark-text.svg" alt="{NAME} logo" width="828" height="200"></a>
<button class="menu-btn" aria-expanded="false" aria-controls="mainnav">Menu</button>
<nav class="main" id="mainnav" aria-label="Main"><ul>{navhtml}</ul></nav>
</div></header>
{crumbs_html(crumbs)}
<main id="main">
{body}
</main>
{stamp}
<footer class="site"><div class="wrap">
<div class="cols">
<div><img src="/img/brand/adonai-logo-horizontal-light-text.svg" alt="{NAME}" width="828" height="200" loading="lazy" style="height:54px;width:auto;margin-bottom:14px">
<p>{e(FIRST_SENTENCE)}</p>
<p><strong>{NAME}</strong><br>{e(STREET)}, {TOWN}, {COUNTY} {PC}<br><a href="tel:{TEL}">{TEL_SHOW}</a> · <a href="{wa_link()}">WhatsApp</a><br><a href="{DIRECTIONS}" rel="noopener">Get directions to our Grays studio</a></p>{socials}</div>
<div><h3>Services</h3><ul>{svc}</ul></div>
<div><h3>Areas</h3><ul>{areas}</ul></div>
<div><h3>Opening hours</h3><ul>{hours}</ul><h3 style="margin-top:18px">Studio</h3><ul><li><a href="/our-work/">Our work</a></li><li><a href="/reviews/">Reviews</a></li><li><a href="/about/">About Fabio</a></li><li><a href="/dealer-trade-partners/">Trade partners</a></li><li><a href="/blog/">Blog</a></li><li><a href="/contact/">Contact</a></li></ul></div>
</div>
<div class="legal">© 2026 {NAME}. Prices shown are typical ranges; Fabio confirms the exact price after inspecting the car. <a href="/privacy/">Privacy</a></div>
</div></footer>
<nav class="mbar" aria-label="Quick contact"><a href="tel:{TEL}">{ICON_PHONE}Call now</a><a class="wa" href="{wa_link()}">{ICON_WA}WhatsApp</a><a class="q" href="{quote_href}">{ICON_QUOTE}Instant quote</a></nav>
<a class="wa-float" href="{wa_link()}" aria-label="Chat with {NAME} on WhatsApp" style="color:#fff">{ICON_WA}</a>
<script src="/assets/main.js" defer></script>
</body>
</html>
"""
    doc = doc.replace('<link rel="preload" as="image" href="" fetchpriority="high">\n', "")
    if path.endswith(".html"):
        fn = os.path.join(OUT, path.strip("/"))
    else:
        d = os.path.join(OUT, path.strip("/")); os.makedirs(d, exist_ok=True); fn = os.path.join(d, "index.html")
    open(fn, "w").write(doc)


FOOTER_SERVICES = [("/", "Ceramic coating Grays"), ("/ceramic-coating-prices-grays/", "Ceramic coating prices"),
                   ("/paint-correction-grays/", "Paint correction"), ("/swirl-mark-removal-grays/", "Swirl mark removal"),
                   ("/car-detailing-grays/", "Car detailing"), ("/suv-ceramic-coating-essex/", "SUV ceramic coating"),
                   ("/supercar-detailing-essex/", "Supercar detailing"), ("/new-car-ceramic-coating-essex/", "New car protection"),
                   ("/interior-detailing-grays/", "Interior treatment"), ("/car-ambient-lighting-essex/", "Ambient lighting"),
                   ("/brake-caliper-painting-essex/", "Brake caliper painting"), ("/interior-colour-change-essex/", "Interior colour change")]
HERO_PRELOAD = {}  # path -> hero image url, filled by builders
