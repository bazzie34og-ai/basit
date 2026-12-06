"""Area pages: one unique page per town, each targeting 'ceramic coating [town]'."""
from lib import *

AREA_DATA = [
 dict(slug="thurrock", name="Thurrock", pc="RM15–RM20, SS17", time="anywhere in Thurrock is usually 10–20 minutes away",
  title="Ceramic Coating Thurrock | Adonai Studio in Grays, Essex",
  desc="Ceramic coating in Thurrock from our studio in Grays: 1, 3 and 5-year coatings, paint correction and detailing. Open 7 days. WhatsApp 07979 152568.",
  intro=("Our studio is in Grays, right in the middle of Thurrock, so drivers from Tilbury, Chadwell St Mary, Stanford-le-Hope, "
         "Corringham, South Ockendon, Chafford Hundred, Purfleet, Aveley, West Thurrock and Orsett can drop their car with Fabio "
         "without a long trip. Most of Thurrock is a short run along the A13 or A1089."),
  local=("Thurrock's roads take a lot out of paint. Lorries running to Tilbury Docks and London Gateway, the A13 and the "
         "M25 by the Dartford Crossing kick up grit and traffic film that dulls a car quickly, and a ceramic coating makes "
         "that grime far easier to wash off. Cars parked around Lakeside or at the stations also "
         "collect bird lime and tree sap. A coating gives the paint a hard, slick layer so those marks lift off instead of etching in."),
  towns=["Grays", "Tilbury", "Chadwell St Mary", "Stanford-le-Hope", "Corringham", "South Ockendon", "Chafford Hundred", "Purfleet", "Aveley", "West Thurrock", "Orsett"],
  photo="27"),
 dict(slug="chadwell-st-mary", name="Chadwell St Mary", pc="RM16 4", time="a few minutes",
  title="Ceramic Coating Chadwell St Mary | Adonai, Grays RM16",
  desc="Ceramic coating near Chadwell St Mary: our Grays studio shares your RM16 4 postcode. Paint correction, 3 and 5-year coatings. WhatsApp Fabio on 07979 152568.",
  intro=("If you live in Chadwell St Mary, our studio is about as close as a detailer gets. We share the RM16 4 postcode, so "
         "dropping the car off and walking or getting a lift home is easy. Fabio confirms drop-off and collection "
         "times when you book, so you can plan around work."),
  local=("Chadwell sits between the marshes and the A1089 Dock Road, so cars pick up a mix of road grit from port traffic and "
         "sap and bird lime from the green around the village. Darker cars show this the most. Our usual advice for Chadwell drivers "
         "is a paint enhancement to remove wash swirls, then a 3-year ceramic coating so weekly washing takes a few minutes."),
  towns=["Chadwell St Mary", "Linford", "West Tilbury", "Orsett"],
  photo="26"),
 dict(slug="tilbury", name="Tilbury", pc="RM18", time="around 10 minutes up the A1089",
  title="Ceramic Coating Tilbury | Paint Protection Near Tilbury Docks",
  desc="Ceramic coating for Tilbury drivers at our Grays studio, around 10 minutes away. Protect your paint from port dust and road grime. 1, 3 & 5-year coatings.",
  intro=("Tilbury drivers reach our Grays studio in around 10 minutes, straight up the A1089 Dock Road. It's an easy "
         "drop-off if you work at the port or the logistics sites nearby."),
  local=("Around Tilbury Docks and the riverside, cars collect fine dust, industrial fallout and road film from heavy traffic. "
         "That fallout bonds to the paint and makes it feel rough. Before any coating we use an iron remover and a clay bar to pull "
         "it out; the coating then makes the next lot much easier to wash away. If you park near the river, salt in the air is "
         "another reason to protect the paint."),
  towns=["Tilbury", "East Tilbury", "West Tilbury", "Chadwell St Mary"],
  photo="20"),
 dict(slug="stanford-le-hope", name="Stanford-le-Hope", pc="SS17", time="around 15 minutes along the A13",
  title="Ceramic Coating Stanford-le-Hope & Corringham | Adonai Grays",
  desc="Ceramic coating for Stanford-le-Hope and Corringham drivers at our Grays studio, about 15 minutes via the A13. Paint correction and 3 or 5-year coatings.",
  intro=("From Stanford-le-Hope and Corringham, our studio in Grays is around 15 minutes west along the A13. You can combine a coating "
         "with an interior treatment so the whole car is done in one visit."),
  local=("With DP World London Gateway on the doorstep, the A13 around Stanford carries a lot of heavy traffic, and the spray "
         "behind lorries leaves a grey film on the paint, especially in winter. A ceramic coating stops that film sticking as "
         "hard, so a normal hand wash shifts it. For family SUVs that do the school run and the A13 every day, a 3-year coating "
         "is the popular choice."),
  towns=["Stanford-le-Hope", "Corringham", "Horndon-on-the-Hill", "Fobbing", "East Tilbury"],
  photo="15"),
 dict(slug="south-ockendon", name="South Ockendon & Chafford Hundred", pc="RM15, RM16 6", time="around 15 minutes",
  title="Ceramic Coating South Ockendon & Chafford Hundred | Adonai Grays",
  desc="Ceramic coating for South Ockendon, Chafford Hundred and Aveley drivers at our Grays studio, about 15 minutes away. Paint correction and detailing too.",
  intro=("South Ockendon, Aveley and Chafford Hundred are on the west side of Thurrock, roughly 15 minutes from the studio. "
         "It's a short, easy run if you "
         "want your car looked after properly without driving into London."),
  local=("Cars that spend the day in big car parks, like those around Lakeside or the stations at Chafford Hundred and Ockendon, "
         "pick up swirl marks from frequent washing, plus bird lime and sap that can etch the clear coat if left. Paint correction "
         "removes the swirls, and a ceramic coating protects the finish so those marks wipe off instead of staining."),
  towns=["South Ockendon", "Chafford Hundred", "Aveley", "West Thurrock", "Purfleet"],
  photo="21"),
 dict(slug="basildon", name="Basildon", pc="SS13–SS16", time="around 20–25 minutes along the A13",
  title="Ceramic Coating Basildon | Studio Coating 20 Minutes Away | Adonai",
  desc="Ceramic coating for Basildon, Pitsea and Laindon drivers at our studio in Grays, around 20–25 minutes via the A13. 1, 3 and 5-year coatings from £700.",
  intro=("Basildon is around 20–25 minutes from our Grays studio along the A13, depending on traffic. If you're in Pitsea, "
         "Laindon, Langdon Hills or Billericay, it's a short trip to an owner-led studio where the same person "
         "inspects, polishes and coats the car."),
  local=("A ceramic coating is a bigger job than a valet, so it's worth a short drive to get it done properly indoors. "
         "Dark prestige SUVs and performance cars show swirls straight away under "
         "street lights. We correct the paint first, then coat it, so what gets locked in is a clean, glossy finish."),
  towns=["Basildon", "Pitsea", "Laindon", "Langdon Hills", "Billericay", "Wickford"],
  photo="02"),
 dict(slug="brentwood", name="Brentwood", pc="CM13–CM15", time="around 25 minutes via the A128",
  title="Ceramic Coating Brentwood | Prestige Car Coating Near Brentwood | Adonai",
  desc="Ceramic coating for Brentwood, Shenfield and Ingatestone drivers at our Grays studio, around 25 minutes via the A128. Paint correction for prestige cars.",
  intro=("From Brentwood, our studio is roughly 25 minutes south down the A128 through Orsett. The studio's portfolio "
         "includes Bentley, Porsche, Aston Martin and Range Rover models, the kind of cars that deserve careful work."),
  local=("Prestige paint is often softer and shows every wash mark, so preparation matters more than the coating brand. "
         "Fabio's process is inspect, decontaminate, correct, then coat, with you kept in the loop at each step. That is the "
         "part his long-standing clients mention most in their reviews."),
  towns=["Brentwood", "Shenfield", "Hutton", "Ingatestone", "Herongate", "West Horndon"],
  photo="01"),
 dict(slug="romford", name="Romford & Hornchurch", pc="RM1–RM14", time="around 25–30 minutes",
  title="Ceramic Coating Romford, Hornchurch & Upminster | Adonai Grays",
  desc="Ceramic coating for Romford, Hornchurch and Upminster drivers at our Grays studio, around 25–30 minutes away. Owner-led paint correction and coatings.",
  intro=("Romford, Hornchurch and Upminster are around 25–30 minutes from the studio via the A13 or the M25, traffic depending. "
         "At Adonai you deal "
         "with the person actually doing the work, from the first message to collection."),
  local=("City and suburban driving means more washing, more car parks and more swirls. If your car looks great in the shade "
         "but covered in fine circles under sunlight or street lights, that's wash marring, and it's exactly what paint "
         "correction removes. A ceramic coating afterwards keeps it looking that way for 1, 3 or 5 years with the right care."),
  towns=["Romford", "Hornchurch", "Upminster", "Rainham", "Gidea Park", "Harold Wood"],
  photo="03"),
]


from areas_extra import EXTRA


def area_body(a):
    x = EXTRA[a["slug"]]
    towns = ", ".join(a["towns"])
    others = "".join(f'<li><a href="{p}">Ceramic coating {e(n)}</a></li>' for p, n in AREAS if n != a["name"])
    roads = "".join(f"<li>{e(r)}</li>" for r in x["roads"])
    marks = "".join(f"<li>{e(m)}</li>" for m in x["landmarks"])
    jobs = [j for j in JOBS if j.get("area") == a["slug"]]
    jobs_html = ""
    if jobs:
        jobs_html = '<section class="block"><div class="wrap"><span class="eyebrow">Job log</span><h2>Recent jobs from ' + e(a["name"]) + '</h2>' + "".join(
            f'<div class="joblog"><strong>{e(j["date"])} · {e(j["car"])}</strong><br>{e(j["work"])}</div>' for j in jobs) + '</div></section>'
    faqs = [
        (f"How far is the studio from {a['name']}?", f"Our studio at {ADDR_ONE} is {a['time']}, depending on traffic."),
        (f"How much is ceramic coating for a car from {a['name']}?", "The same price for everyone: 3-year coatings are £700–£1,000 and 5-year coatings £1,100–£1,200, including preparation. Large SUVs and heavily marked paint sit at the top of the range."),
        x["faq"],
        ("Do I need to leave the car with you?", "Yes. Coatings and paint correction are done indoors at the studio, and the coating needs time to cure. Fabio confirms the drop-off and collection times when you book."),
        ("Can I message in Portuguese?", "Sim. Fabio is originally from Brazil, so you can WhatsApp him in Portuguese or English."),
    ]
    HERO_PRELOAD[f"/ceramic-coating-{a['slug']}/"] = "/img/" + PHOTOS[a["photo"]]["slug"] + "-640.webp"
    mymap = f'<div class="map" style="margin-top:16px"><iframe src="{MY_MAP_EMBED}" title="Areas served by {NAME}" loading="lazy"></iframe></div>' if MY_MAP_EMBED else ""
    return f"""
<section class="hero form-hero"><div class="wrap">
<div><span class="eyebrow">Serving {e(a["name"])} · {e(a["pc"])} · {e(x["tagline"])}</span><h1>Ceramic Coating {e(a["name"])} {e(x["pc_title"])}</h1>
<p class="lead">Adonai Ceramic Coating Grays is a car detailing studio in Grays, Essex, {e(a["time"])} from {e(a["name"])}. We specialise in ceramic coating and paint correction.</p>
<p>{e(a["intro"])}</p>
{btns(f"Hi Fabio, I'm in {a['name']} and I'd like a ceramic coating quote.", quote=False)}
<div class="hero-strip"><picture><source media="(max-width: 900px)" srcset="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==">{img(a["photo"], eager=True)}</picture></div></div>
<div>{quote_form(f"Your ceramic coating quote, {a['name']}")}</div>
</div></section>
<section class="block alt"><div class="wrap grid-2">
<div><span class="eyebrow">Local driving</span><h2>Protecting paint around {e(a["name"])}</h2><p>{e(a["local"])}</p>
<p>We see cars from {e(towns)}.</p>
<h2>Which service suits {e(a["name"])} drivers?</h2><p>{x["advice"]}</p></div>
<div><span class="eyebrow">Getting here</span><h2>Driving to our Grays studio from {e(a["name"])}</h2><p>{e(x["route"])}</p>
<div class="grid-2" style="gap:18px"><div><h3>Main roads</h3><ul class="ticks">{roads}</ul></div><div><h3>Nearby landmarks</h3><ul class="ticks">{marks}</ul></div></div>
{nap_block()}</div>
</div></section>
<section class="block"><div class="wrap grid-2">
<div class="qa-block"><span class="eyebrow">Prices</span><h2 style="margin-top:0">How much is ceramic coating near {e(a["name"])}?</h2>
<p>At our studio in Grays, a 3-year ceramic coating costs £700–£1,000 and a 5-year coating £1,100–£1,200, including decontamination and machine polishing. A paint enhancement with 1-year protection is £300.</p>
<div class="table-wrap"><table class="prices"><thead><tr><th>Package</th><th>Price</th></tr></thead><tbody>
<tr><td>Paint enhancement: 1-stage correction + 1-year protection</td><td class=p>£300</td></tr>
<tr><td>3-year ceramic coating</td><td class=p>£700–£1,000</td></tr>
<tr><td>5-year ceramic coating</td><td class=p>£1,100–£1,200</td></tr></tbody></table></div>
<p class="note" style="margin-top:10px">Typical ranges. <a href="/ceramic-coating-prices-grays/">See what's included</a>.</p>
<h3 style="margin-top:24px">Services for {e(a["name"])} customers</h3>
<ul class="ticks"><li><a href="/">Ceramic coating Grays</a>: 1, 3 and 5-year coatings</li><li><a href="/paint-correction-grays/">Paint correction</a> and <a href="/swirl-mark-removal-grays/">swirl mark removal</a></li><li><a href="/suv-ceramic-coating-essex/">SUV ceramic coating</a> and <a href="/new-car-ceramic-coating-essex/">new car protection</a></li><li><a href="/interior-detailing-grays/">Interior treatment</a>, <a href="/car-ambient-lighting-essex/">ambient lighting</a> and <a href="/brake-caliper-painting-essex/">caliper colour change</a></li></ul></div>
<div>{reviews_html(2, "Why clients keep coming back")}</div>
</div></section>
{jobs_html}
<section class="block alt"><div class="wrap grid-2">
<div>{faq_html(faqs, "Ceramic coating " + a["name"] + ": questions")}</div>
<div><h2>Other areas we cover</h2><ul class="ticks">{others}</ul>{map_block()}{mymap}</div>
</div></section>""", faqs


def build_areas():
    for a in AREA_DATA:
        AREAS.append((f"/ceramic-coating-{a['slug']}/", a["name"]))


def write_areas():
    for a in AREA_DATA:
        path = f"/ceramic-coating-{a['slug']}/"
        x = EXTRA[a["slug"]]
        body, faqs = area_body(a)
        title = f"Ceramic Coating {a['name']} {x['pc_title']} | {x['tagline']} | Adonai"
        schema = [faq_schema(faqs, path),
                  {"@type": "Service", "@id": SITE + path + "#service", "name": f"Ceramic coating {a['name']}", "serviceType": "Ceramic coating",
                   "provider": {"@id": SITE + "/#business"}, "url": SITE + path,
                   "areaServed": {"@type": "Place", "name": a["name"], "address": {"@type": "PostalAddress", "addressLocality": a["name"],
                                  "postalCode": a["pc"], "addressRegion": "Essex", "addressCountry": "GB"}}}]
        page(path, title, a["desc"], body, crumbs=[("/areas/", "Areas"), (path, a["name"])], schema=schema, priority="0.8",
             nav_key="/areas/", place=a["name"])
