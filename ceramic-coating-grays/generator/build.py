"""Build the whole static site into /home/claude/site."""
import sys, os, json, datetime
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
from build_services import build_services, SERVICES
from build_areas import build_areas, write_areas, AREA_DATA
from build_blog import build_blog, POSTS

TODAY = MODIFIED
import shutil
shutil.copytree(os.path.join(os.path.dirname(__file__), "static"), OUT, dirs_exist_ok=True)
build_areas()

# ---------- HOME: owns "ceramic coating Grays" ----------
HOME_FAQ = [
 ("Where is your ceramic coating studio?", f"Our studio is at {ADDR_ONE}, in the Chadwell St Mary ward of Thurrock. We're open 7 days; see the hours below. Customers come from across Thurrock and south Essex."),
 ("Does ceramic coating stop scratches and stone chips?", "No coating makes paint scratch-proof or chip-proof. A ceramic coating resists very light marring and chemical etching, and makes dirt easier to remove, but careful washing still matters most."),
 ("Do you offer PPF (paint protection film)?", "Not at the moment. Adonai specialises in ceramic coating, paint correction and detailing."),
 ("Can I wash my car after a ceramic coating?", "Yes, after the curing period Fabio tells you about at collection. Then a gentle hand wash is all it needs. See our guide on <a href=\"/blog/how-to-wash-a-ceramic-coated-car/\">washing a ceramic coated car</a>."),
 ("Do you coat SUVs and supercars?", "Yes. See <a href=\"/suv-ceramic-coating-essex/\">SUV ceramic coating</a> and <a href=\"/supercar-detailing-essex/\">supercar detailing</a>."),
 ("How do I book a ceramic coating in Grays?", "Tap Get your instant quote at the top of this page to build your price, or WhatsApp a few photos to 07979 152568. Fabio replies with a price range and available dates."),
 ("Do you speak Portuguese?", "Sim, falamos Português. Fabio is originally from Brazil, so you can message him in Portuguese or English."),
]
P0 = [
 ("How much does ceramic coating cost in Grays?",
  "At Adonai Ceramic Coating Grays, a 3-year ceramic coating costs £700–£1,000 and a 5-year coating £1,100–£1,200, including decontamination and machine polishing. A paint enhancement with 1-year protection is £300. Large SUVs and paint with heavier swirls sit at the top of each range.",
  [("Protection", "Price"), ("1 year (paint enhancement)", "£300"), ("3-year ceramic coating", "£700–£1,000"), ("5-year ceramic coating", "£1,100–£1,200")]),
 ("How long does ceramic coating last?",
  "We offer 1, 3 and 5-year protection. Real-world life depends on care: hand washing with a pH-neutral shampoo, avoiding brush car washes and rinsing off bird lime quickly help a coating last its full term. If water stops beading, the surface usually just needs decontaminating.",
  [("Option", "Typical life"), ("Paint enhancement + protection", "1 year"), ("Ceramic coating", "3 years"), ("Ceramic coating", "5 years")]),
 ("Is ceramic coating worth it?",
  "For most drivers who want their car to stay glossy and be quick to wash, yes. A coating keeps the gloss for years instead of weeks, and dirt, bird lime and road film rinse off more easily. It won't stop stone chips or deep scratches, so set expectations honestly.",
  [("Ceramic coating does", "It doesn't"), ("Keep gloss for years", "Stop stone chips"), ("Make washing quicker", "Make paint scratch-proof"), ("Resist bird lime and sap", "Replace careful washing")]),
 ("Do you need paint correction before ceramic coating?",
  "Almost always. A coating is clear and hard, so it locks in whatever is underneath, swirls included. Fabio inspects the paint first: a newer car may only need a light 1-stage polish, while years of wash marks need a 2-stage correction before coating.",
  [("Paint condition", "Usual prep"), ("New or nearly new", "Light polish"), ("Light swirls", "1-stage correction"), ("Heavy swirls / scratches", "2-stage correction")]),
 ("Ceramic coating vs wax: which is better?",
  "Wax gives a warm shine but wears off in weeks to a few months. A ceramic coating bonds to the paint and lasts years, with stronger chemical resistance and easier washing. Wax is cheaper per application; a coating is cheaper per year of protection if you keep the car.",
  [("", "Wax · Ceramic coating"), ("Lasts", "Weeks–months · 1–5 years"), ("Washing", "Dirt clings · Rinses off"), ("Cost", "Low, repeated · Higher, once")]),
]


def p0_html():
    out = []
    for q, a, t in P0:
        head, *rows = t
        rws = "".join(f"<tr><td>{e(x)}</td><td class=p>{e(y)}</td></tr>" for x, y in rows)
        out.append(f'<div class="qa-block"><h2>{e(q)}</h2><p>{e(a)}</p><div class="table-wrap"><table class="prices"><thead><tr><th>{e(head[0])}</th><th>{e(head[1])}</th></tr></thead><tbody>{rws}</tbody></table></div></div>')
    return out


BLURB = {
 "/paint-correction-grays/": "Machine polishing that removes swirls, hologram marks and light scratches.",
 "/car-detailing-grays/": "Studio detailing: decontamination, clay bar, gloss polish and protection.",
 "/new-car-ceramic-coating-essex/": "Prep and coat a new car before wash marks build up.",
 "/interior-detailing-grays/": "Deep clean, leather and fabric treatment for a fresh interior.",
 "/car-ambient-lighting-essex/": "Colour-controlled interior lighting with wiring hidden behind trims.",
 "/brake-caliper-painting-essex/": "Calipers cleaned, masked and painted in the colour you choose.",
 "/interior-colour-change-essex/": "Seats and trims refinished in a new colour, or restored.",
 "/swirl-mark-removal-grays/": "Removes car-wash swirls and hologram marks that show under lights.",
 "/suv-ceramic-coating-essex/": "Coatings for Range Rover, G-Class, Bentayga and family 4x4s.",
 "/supercar-detailing-essex/": "Owner-only work on Ferrari, Aston Martin, Porsche and Bentley paint.",
}
gallery_ids = ["01", "03", "05", "08", "11", "15", "27", "30"]
home_gallery = "".join(f'<figure>{img(p, sizes="(max-width:900px) 50vw, 25vw")}<figcaption>{e(PHOTOS[p]["alt"])}</figcaption></figure>' for p in gallery_ids)
svc_cards = "".join(f'''<article class="card"><h3><a href="{s["path"]}" style="color:inherit;text-decoration:none">{e(s["h1"])}</a></h3>
<p class="price">{e(s["prices"][0][1][0].upper() + s["prices"][0][1][1:])}</p><p>{e(BLURB[s["path"]])}</p><a class="more" href="{s["path"]}">{e(s["nav"])} →</a></article>''' for s in SERVICES)

HERO_PRELOAD["/"] = "/img/" + PHOTOS["01"]["slug"] + "-640.webp"
p0 = p0_html()
playlist = (f'<section class="block"><div class="wrap"><span class="eyebrow">Before &amp; after</span><h2>Ceramic Coating Grays: before and after videos</h2>'
            f'<div class="video" style="max-width:420px"><iframe src="https://www.youtube-nocookie.com/embed/videoseries?list={YOUTUBE_PLAYLIST}" title="Ceramic Coating Grays before and after playlist" loading="lazy" allowfullscreen></iframe></div></div></section>') if YOUTUBE_PLAYLIST else ""
home = f'''
<section class="hero form-hero"><div class="wrap">
<div><span class="eyebrow">Ceramic coating studio · Grays, Essex RM16</span>
<h1>Ceramic Coating in Grays, Essex</h1><span class="area-line" data-area-line hidden></span>
<p class="lead">{e(FIRST_SENTENCE)} Fabio prepares, corrects and coats every car himself at our indoor studio in Grays, with 1, 3 and 5-year coatings.</p>
<ul class="trust"><li>1, 3 &amp; 5-year coatings</li><li>Owner-led: Fabio does the work</li><li>Open 7 days</li><li>Falamos Português</li></ul>
{btns(quote=False)}
<div class="hero-strip"><picture><source media="(max-width: 900px)" srcset="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==">{img("01", eager=True, alt="Black Bentley Bentayga after ceramic coating at Adonai Ceramic Coating Grays")}</picture></div></div>
<div>{quote_form()}</div>
</div></section>

<section class="block alt"><div class="wrap">
<span class="eyebrow">Areas we cover</span><h2>Ceramic coating across Thurrock and south Essex</h2>
<p>Our studio is in Grays, so drivers from across Thurrock and south Essex can drop their car with Fabio easily.</p>
{areas_pills()}
</div></section>

<section class="block"><div class="wrap grid-2">
<div><span class="eyebrow">Ceramic coating Grays: the short answer</span>
<h2>What our ceramic coating gives your car</h2>
<p class="answer">A <strong>ceramic coating</strong> is a liquid layer that bonds to your car's paint and hardens into a slick, glossy shell. In Grays, our coatings cost <strong>£700–£1,000 for 3 years</strong> and <strong>£1,100–£1,200 for 5 years</strong>, including decontamination and machine polishing. Dirt, bird lime and road film wash off more easily, and the gloss lasts years, not weeks.</p>
<ul class="ticks"><li>Deeper gloss and colour, especially on black, grey and blue paint</li><li>Water and dirt slide off, so washing takes minutes</li><li>Protection from bird lime, tree sap, road salt and traffic film</li><li>Swirls polished out first, so they're not sealed under the coating</li></ul>
{p0[0]}</div>
<div class="print-target">{paint_check()}</div>
</div></section>

<section class="block alt"><div class="wrap">
<span class="eyebrow">Packages</span><h2>Ceramic coating packages in Grays</h2>
<div class="grid-3" style="margin-top:22px">
<article class="card"><h3>Paint enhancement</h3><p class="price">£300</p><p>1-stage machine polish plus 1-year protection. The fastest way to bring tired paint back to life.</p><a class="more" href="/paint-correction-grays/">Paint enhancement →</a></article>
<article class="card" style="border:2px solid var(--gold)"><h3>3-year ceramic coating</h3><p class="price">£700–£1,000 · most popular</p><p>Full decontamination, correction to suit your paint, and a 3-year ceramic coating.</p><a class="more" href="/ceramic-coating-prices-grays/">What's included →</a></article>
<article class="card"><h3>5-year ceramic coating</h3><p class="price">£1,100–£1,200</p><p>Our longest-lasting protection for cars you plan to keep, with full preparation first.</p><a class="more" href="/ceramic-coating-prices-grays/">What's included →</a></article>
</div>
<p class="note" style="margin-top:14px">Typical ranges. Fabio confirms the exact price once he has seen the car.</p>
</div></section>

<section class="block dark"><div class="wrap grid-2">
<div><span class="eyebrow">How we coat a car</span><h2>Our ceramic coating process</h2>
<ol class="steps" style="color:var(--ink)">
<li><strong>Inspection.</strong> Fabio checks the paint under studio lights and shows you what he sees.</li>
<li><strong>Decontamination.</strong> Snow foam, hand wash, iron remover and clay bar.</li>
<li><strong>Paint correction.</strong> Machine polishing to remove swirls and bring out the gloss.</li>
<li><strong>Prep and masking.</strong> Panel wipe so the coating bonds to bare, clean paint.</li>
<li><strong>Coating and curing.</strong> Applied panel by panel, then left to cure before you collect.</li>
<li><strong>Aftercare.</strong> Simple washing advice so the coating lasts.</li></ol></div>
<div style="display:grid;gap:14px"><div class="card-img">{img("24", alt="Audi A6 masked for ceramic coating preparation in Grays")}</div><div class="card-img">{img("06", alt="Paint correction compound stage on an Aston Martin before ceramic coating")}</div></div>
</div></section>

<section class="block"><div class="wrap grid-2">
<div>{p0[1]}{p0[2]}</div><div>{p0[3]}{p0[4]}</div>
</div></section>

<section class="block alt"><div class="wrap">
<span class="eyebrow">Our work</span><h2>Ceramic coating results from our Grays studio</h2>
<div class="gallery" style="margin-top:18px">{home_gallery}</div>
<p style="margin-top:16px"><a class="btn btn-line" href="/our-work/">See all our work</a></p>
</div></section>
{playlist}
<section class="block"><div class="wrap meet">
<div class="meet-img"><img src="/img/fabio-adonai-avatar.webp" alt="Fabio, owner of Adonai Ceramic Coating Grays" width="606" height="800" loading="lazy" decoding="async"></div>
<div><span class="eyebrow">Meet the owner</span><h2>One detailer. Every car. Start to finish.</h2>
<p class="lead">At Adonai you deal with Fabio from the first message to collection. He inspects the paint with you, does the correction and the ceramic coating himself, and keeps you updated while he works.</p>
<ul class="ticks"><li>Owner-led studio in Grays, RM16</li><li>Clean · Protect · Enhance: the Adonai way</li><li>Falamos Português: message Fabio in Portuguese or English</li></ul>
{btns(quote=False)}<p style="margin-top:14px"><a href="/about/">More about Fabio and the studio</a></p></div>
</div></section>
<section class="block alt"><div class="wrap">{reviews_html(3)}</div></section>

<section class="block alt"><div class="wrap">
<span class="eyebrow">More from the studio</span><h2>Detailing services in Grays</h2>
<div class="grid-3" style="margin-top:22px">{svc_cards}</div>
</div></section>

<section class="block"><div class="wrap grid-2">
<div>{faq_html(HOME_FAQ, "Ceramic coating Grays: more questions")}</div>
<div><span class="eyebrow">Visit the studio</span><h2>Find us in Grays</h2>{nap_block()}{hours_table()}<div style="margin-top:16px">{map_block()}</div></div>
</div></section>'''
page("/", "Ceramic Coating Grays, Essex | From £700 | Adonai",
     "Ceramic coating in Grays, Essex. 1, 3 & 5-year coatings from £700, paint correction and detailing at our Grays studio, RM16. Open 7 days. WhatsApp 07979 152568.",
     home, schema=[faq_schema(HOME_FAQ + [(q, a) for q, a, _ in P0], "/"),
                   {"@type": "Service", "@id": SITE + "/#service", "name": "Ceramic coating in Grays", "serviceType": "Ceramic coating",
                    "provider": {"@id": SITE + "/#business"}, "areaServed": [{"@type": "City", "name": n} for n in ["Grays", "Thurrock", "Essex"]],
                    "offers": [offer("3-year ceramic coating", 700, 1000, "/"), offer("5-year ceramic coating", 1100, 1200, "/")]}],
     priority="1.0")

# ---------- PRICES ----------
PRICE_FAQ = [
 ("Why is ceramic coating priced as a range?", "Most of the work is preparation. A small, well-kept car needs less polishing than a large SUV with heavy swirls. Fabio gives a range from photos, then confirms after seeing the car."),
 ("What's included in the price?", "Wash, decontamination (iron remover and clay bar), machine polishing to suit your paint, panel wipe, the coating itself, curing time and aftercare advice."),
 ("Is there a cheaper option than a full ceramic coating?", "Yes: the paint enhancement at £300, a 1-stage machine polish with 1-year protection. It's a good choice if you want gloss and protection now and might coat later."),
 ("Do you charge more for SUVs?", "Large SUVs and 4x4s have more paint, so they usually sit at the top of each range."),
 ("How do I get an exact price?", "Tap Get your instant quote to build your price in 30 seconds, or send the make, model and a few photos of the paint on WhatsApp to 07979 152568."),
]
prices_body = f'''
<section class="hero"><div class="wrap">
<div><span class="eyebrow">Prices · Grays, Essex</span><h1>Ceramic Coating Prices in Grays</h1>
<p class="answer">Ceramic coating at Adonai in Grays costs <strong>£700–£1,000 for 3 years</strong> and <strong>£1,100–£1,200 for 5 years</strong>. Both include decontamination and machine polishing. A <strong>1-year paint enhancement is £300</strong>. Larger cars and paint with deeper swirls sit at the top of the range.</p>
{btns("Hi Fabio, can I get a ceramic coating price for my car?")}</div>
<div class="hero-photo">{img("08", eager=True)}</div></div></section>
<section class="block alt"><div class="wrap">
<h2>Ceramic coating and detailing price list</h2>
<div class="table-wrap"><table class="prices"><thead><tr><th>Service</th><th>What it includes</th><th>Price</th></tr></thead><tbody>
<tr><td><a href="/paint-correction-grays/">Paint enhancement</a></td><td>1-stage correction + 1-year protection</td><td class=p>£300</td></tr>
<tr><td><a href="/">3-year ceramic coating</a></td><td>Decontamination, correction to suit, 3-year coating</td><td class=p>£700–£1,000</td></tr>
<tr><td><a href="/paint-correction-grays/">2-stage paint correction</a></td><td>2-stage correction + 3-year protection</td><td class=p>around £800</td></tr>
<tr><td><a href="/">5-year ceramic coating</a></td><td>Decontamination, correction to suit, 5-year coating</td><td class=p>£1,100–£1,200</td></tr>
<tr><td><a href="/interior-detailing-grays/">Interior treatment</a></td><td>Deep clean, leather and fabric treatment</td><td class=p>from £300</td></tr>
<tr><td><a href="/car-ambient-lighting-essex/">Ambient lighting</a></td><td>Interior ambient light fitting</td><td class=p>from £350</td></tr>
<tr><td><a href="/brake-caliper-painting-essex/">Brake caliper colour change</a></td><td>Calipers cleaned, masked and painted</td><td class=p>from £230</td></tr>
<tr><td><a href="/interior-colour-change-essex/">Interior colour change</a></td><td>Seats and trims refinished</td><td class=p>quote after inspection</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:10px">Prices are typical ranges and are confirmed after Fabio inspects the car.</p>
</div></section>
<section class="block"><div class="wrap grid-2"><div>{faq_html(PRICE_FAQ, "Ceramic coating price questions")}</div><div>{quote_form("Get your exact price")}</div></div></section>
<section class="block alt"><div class="wrap">{reviews_html(3, "Clients on price and quality")}</div></section>'''
page("/ceramic-coating-prices-grays/", "Ceramic Coating Prices Grays | 3 & 5-Year Coatings | Adonai",
     "Ceramic coating prices in Grays, Essex: 3-year £700–£1,000, 5-year £1,100–£1,200, paint enhancement £300. Prep and polishing included. Get your price on WhatsApp.",
     prices_body, crumbs=[("/ceramic-coating-prices-grays/", "Prices")], schema=[faq_schema(PRICE_FAQ, "/ceramic-coating-prices-grays/")],
     priority="0.9", nav_key="/ceramic-coating-prices-grays/")

# ---------- SERVICES HUB + pages ----------
cards = '<article class="card"><h3><a href="/" style="color:inherit;text-decoration:none">Ceramic Coating in Grays</a></h3><p class="price">£700–£1,200</p><p>1, 3 and 5-year ceramic coatings with full preparation.</p><a class="more" href="/">Ceramic coating →</a></article>' + svc_cards
page("/services/", "Car Detailing Services Grays | Ceramic Coating & More | Adonai",
     "All services at Adonai Ceramic Coating Grays: ceramic coating, paint correction, detailing, interior treatment, ambient lighting and caliper painting.",
     f'<section class="block"><div class="wrap"><span class="eyebrow">Services</span><h1>Detailing Services in Grays</h1><p class="lead">{e(FIRST_SENTENCE)}</p><div class="grid-3" style="margin-top:24px">{cards}</div></div></section>'
     f'<section class="block alt"><div class="wrap grid-2"><div>{reviews_html(2)}</div><div>{quote_form()}</div></div></section>',
     crumbs=[("/services/", "Services")], priority="0.8")
build_services()

# ---------- AREAS ----------
area_cards = "".join(f'<article class="card"><h3><a href="/ceramic-coating-{a["slug"]}/" style="color:inherit;text-decoration:none">Ceramic coating {e(a["name"])}</a></h3><p class="muted">{e(a["pc"])} · {e(a["time"])}</p><a class="more" href="/ceramic-coating-{a["slug"]}/">{e(a["name"])} →</a></article>' for a in AREA_DATA)
page("/areas/", "Areas We Cover | Ceramic Coating Thurrock & Essex | Adonai Grays",
     "Ceramic coating for Grays, Thurrock, Tilbury, Chadwell St Mary, Stanford-le-Hope, Basildon, Brentwood and Romford from our studio in Grays, Essex.",
     f'<section class="block"><div class="wrap"><span class="eyebrow">Areas</span><h1>Areas We Cover from Grays</h1><p class="lead">Our studio is at {e(ADDR_ONE)}. These are the towns our customers drive in from.</p><div class="grid-3" style="margin-top:24px">{area_cards}</div><div style="margin-top:30px">{map_block()}</div></div></section>',
     crumbs=[("/areas/", "Areas")], priority="0.8")
write_areas()

# ---------- OUR WORK ----------
allg = "".join(f'<figure>{img(k, sizes="(max-width:900px) 50vw, 25vw")}<figcaption>{e(v["alt"])}</figcaption></figure>' for k, v in sorted(PHOTOS.items()) if k not in ("26",))
img_schema = [{"@type": "ImageGallery", "@id": SITE + "/our-work/#gallery", "name": "Ceramic coating and detailing work, Grays",
               "image": [{"@type": "ImageObject", "contentUrl": SITE + "/img/" + v["slug"] + ".webp", "caption": v["alt"],
                          "contentLocation": {"@type": "Place", "name": "Grays, Essex"}, "creditText": NAME} for k, v in sorted(PHOTOS.items())]}]
page("/our-work/", "Our Work | Ceramic Coating & Detailing Gallery | Adonai Grays",
     "Ceramic coating, paint correction and detailing work from our Grays studio: Bentley, Ferrari, Aston Martin, Porsche, Audi R8, Range Rover and more.",
     f'<section class="block"><div class="wrap"><span class="eyebrow">Gallery</span><h1>Our Ceramic Coating Work in Grays</h1><p class="lead">Real cars, real work, all done by Fabio at the studio in Grays. No stock photos.</p><div class="gallery" style="margin-top:22px">{allg}</div></div></section>' +
(('<section class="block"><div class="wrap"><span class="eyebrow">Job log</span><h2>Latest jobs</h2>' + "".join(f'<div class="joblog"><strong>{e(j["date"])} · {e(j["car"])} · <a href="/ceramic-coating-{j["area"]}/">{e(j["area"].replace("-", " ").title())}</a></strong><br>{e(j["work"])}</div>' for j in JOBS[::-1]) + '</div></section>') if JOBS else '') +
     f'<section class="block alt"><div class="wrap grid-2"><div>{reviews_html(2)}</div><div>{quote_form()}</div></div></section>',
     crumbs=[("/our-work/", "Our Work")], schema=img_schema, priority="0.7")

# ---------- REVIEWS ----------
page("/reviews/", "Reviews | Adonai Ceramic Coating Grays",
     "Google reviews from Fabio's ceramic coating and detailing clients in Grays, Essex. Read what customers say, then leave your own review.",
     f'''<section class="block"><div class="wrap"><span class="eyebrow">Reviews</span><h1>Ceramic Coating Reviews, Grays</h1>
<p class="lead">{e(REVIEW_NOTE)}</p>
<div class="grid-3" style="margin-top:24px">{"".join(f'<article class="review"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“{e(t)}”</blockquote><cite>{e(n)}{(" · <span class=muted>" + e(g) + "</span>") if g else ""}</cite></article>' for n, t, g in REVIEWS)}</div>
<div class="card" style="margin-top:30px"><h2>Had work done by Fabio?</h2><p>A short Google review that says what we did and where you're from helps other drivers in Grays find us.</p>
<p><a class="btn btn-gold" href="{GBP_REVIEW_URL or 'https://www.google.com/search?q=Adonai+Ceramic+Coating+Grays'}" rel="noopener">Leave a Google review</a></p></div>
</div></section>
<section class="block alt"><div class="wrap grid-2"><div><h2>Ready to book?</h2><p>Message Fabio with your car and what you'd like done.</p>{btns(quote=False)}</div><div>{quote_form()}</div></div></section>''',
     crumbs=[("/reviews/", "Reviews")], priority="0.7")

# ---------- ABOUT ----------
page("/about/", "About Fabio | Adonai Ceramic Coating Grays",
     "Meet Fabio, owner of Adonai Ceramic Coating Grays. Originally from Brazil, he prepares, corrects and coats every car himself at the studio in Grays, Essex.",
     f'''<section class="hero"><div class="wrap"><div><span class="eyebrow">About</span><h1>Meet Fabio, Owner of Adonai</h1>
<p class="lead">{e(FIRST_SENTENCE)} It is run by Fabio, who does the work on every car himself.</p>
<!-- TODO: add Fabio's own story in his words: when he started, Brazil to the UK, why detailing -->
<p>Fabio is originally from Brazil and has been detailing cars in Grays for several years. Many of his clients have come back to him for years, and in their reviews they say the same things: he pays attention to every detail, shows them the options first and keeps them in the loop while he works.</p>
<p>The studio has looked after Bentley Bentayga and Continental, Mercedes-AMG G63, Audi R8, Ferrari 612, Aston Martin DB11, Porsche 911, Cayman GT4 and Panamera, Range Rover SVR, Maserati Levante, Jaguar F-Type and Lotus Evora, as well as everyday cars that deserve the same care.</p>
<p><strong>Falamos Português.</strong> You can message Fabio in Portuguese or English.</p>
{btns(quote=False)}</div><div class="hero-photo avatar"><img src="/img/fabio-adonai-avatar.webp" alt="Fabio, owner of Adonai Ceramic Coating Grays" width="606" height="800" fetchpriority="high"></div></div></section>
<section class="block alt"><div class="wrap grid-2"><div style="display:grid;gap:14px"><div class="card-img">{img("29")}</div><div class="card-img">{img("25")}</div></div><div>{reviews_html(2, "In his clients' words")}</div></div></section>''',
     crumbs=[("/about/", "About")], schema=[{"@type": "AboutPage", "@id": SITE + "/about/#about", "about": {"@id": SITE + "/#business"}, "mainEntity": {"@id": SITE + "/about/#fabio"}}], priority="0.6")

# ---------- CONTACT ----------
page("/contact/", "Contact | Ceramic Coating Studio Grays | Adonai",
     f"Contact Adonai Ceramic Coating Grays: {ADDR_ONE}. Call or WhatsApp 07979 152568. Open 7 days. Get a ceramic coating quote.",
     f'''<section class="block"><div class="wrap grid-2"><div><span class="eyebrow">Contact</span><h1>Contact Our Grays Studio</h1>
<p class="lead">The fastest way to reach Fabio is WhatsApp. Send your car's make and model and a few photos for a quick price range.</p>{btns(quote=False)}
<h2 style="margin-top:30px">Address</h2>{nap_block()}<h2>Opening hours</h2>{hours_table()}</div>
<div>{quote_form()}<div style="margin-top:22px">{map_block()}</div><div class="card-img" style="margin-top:16px">{img("26")}</div></div></div></section>''',
     crumbs=[("/contact/", "Contact")], schema=[{"@type": "ContactPage", "@id": SITE + "/contact/#contact", "about": {"@id": SITE + "/#business"}}], priority="0.8")

# ---------- FAQ ----------
ALL_FAQ = [(q, a) for q, a, _ in P0] + HOME_FAQ + PRICE_FAQ + [
 ("What is a ceramic coating?", "A liquid coating applied by hand that bonds to the clear coat and hardens into a thin, glossy, chemical-resistant layer. It makes paint easier to clean and keeps the gloss for years."),
 ("Can you remove swirl marks?", "Yes, that's what paint correction is for. See <a href=\"/swirl-mark-removal-grays/\">swirl mark removal</a> and <a href=\"/paint-correction-grays/\">paint correction in Grays</a>."),
 ("Should I coat a brand-new car?", "It's the best time, before wash marks build up. New cars usually need only a light polish first. See <a href=\"/new-car-ceramic-coating-essex/\">new car ceramic coating</a>."),
 ("Can I use an automatic car wash after coating?", "Brush car washes wear and scratch any finish, coated or not. A gentle hand wash with a pH-neutral shampoo keeps the coating working longest."),
 ("Do you fit ambient lighting and paint brake calipers?", "Yes. Ambient lighting from £350 and brake caliper colour change from £230, both at the Grays studio."),
]
page("/faq/", "Ceramic Coating FAQ | Adonai Ceramic Coating Grays",
     "Answers about ceramic coating in Grays: prices, how long it lasts, washing, paint correction, booking and more.",
     f'<section class="block"><div class="wrap grid-2"><div><span class="eyebrow">FAQ</span><h1>Ceramic Coating Questions</h1><p class="lead">{len(ALL_FAQ)} straight answers about ceramic coating in Grays, from Fabio.</p>{faq_html(ALL_FAQ, "Everything people ask us")}</div><div>{quote_form()}</div></div></section>',
     crumbs=[("/faq/", "FAQ")], schema=[faq_schema(ALL_FAQ, "/faq/")], priority="0.7")

# ---------- INSTANT QUOTE (GBP booking link target, playbook #41, #122) ----------
page("/instant-quote/", "Instant Ceramic Coating Quote Grays | Adonai",
     "Get your personal ceramic coating quote in 30 seconds: pick the finish, your car and its paint, see your price and choose a day. Studio in Grays, Essex. Open 7 days.",
     f"""<section class="hero form-hero"><div class="wrap">
<div><span class="eyebrow">Instant quote · 30 seconds</span><h1>Instant Ceramic Coating Quote, Grays</h1><span class="area-line" data-area-line hidden></span>
<p class="lead">Pick the finish, your car and the paint condition and watch your price build live. Then choose a day, and Fabio confirms everything with you on WhatsApp.</p>
<ul class="ticks"><li>3-year ceramic coating: £700–£1,000</li><li>5-year ceramic coating: £1,100–£1,200</li><li>Paint enhancement + 1-year protection: £300</li></ul>
{btns(quote=False)}
<div class="hero-strip"><picture><source media="(max-width: 900px)" srcset="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==">{img("30", eager=True)}</picture></div></div>
<div>{quote_form("Your personal quote is one tap away")}</div></div></section>
<section class="block alt"><div class="wrap grid-2"><div>{reviews_html(2)}</div><div><h2>Studio address</h2>{nap_block()}{hours_table()}</div></div></section>""",
     crumbs=[("/instant-quote/", "Instant quote")], priority="0.9")
HERO_PRELOAD["/instant-quote/"] = "/img/" + PHOTOS["30"]["slug"] + "-640.webp"

# ---------- TRADE PARTNERS (playbook #26, #37, #150 adapted to detailing) ----------
page("/dealer-trade-partners/", "Car Dealer & Trade Partners | Ceramic Coating Grays | Adonai",
     "For car dealers, garages, body shops and tyre centres in Thurrock and Essex: refer customers who want ceramic coating, paint correction or pre-sale preparation.",
     f"""<section class="block"><div class="wrap grid-2"><div><span class="eyebrow">For the motor trade</span><h1>Trade Partners in Thurrock &amp; Essex</h1>
<p class="lead">{e(FIRST_SENTENCE)} If you run a car dealership, garage, body shop, tyre centre or car sales business near Grays, we'd like to work with you.</p>
<h2>Who we work with</h2><ul class="ticks"><li>Independent and franchised car dealers: new car protection and pre-sale preparation</li><li>Body shops: ceramic coating after repairs and resprays, once the paint has cured</li><li>Garages, MOT and tyre centres: customers asking about swirls, dull paint or calipers</li><li>Car sales and leasing: paint enhancement before photos and handover</li></ul>
<h2>How it works</h2><ol class="steps"><li>Call or WhatsApp Fabio to agree how referrals work for your business</li><li>Send your customer's details, or give them our number</li><li>Fabio quotes from photos and keeps you and your customer updated</li></ol>
<p class="note" style="margin-top:14px">Trade terms are agreed with Fabio directly.</p>
{btns("Hi Fabio, I run a motor trade business and would like to talk about referrals.", quote=False)}</div>
<div><div class="card-img">{img("05")}</div><div style="margin-top:20px">{reviews_html(1, "From a long-standing client")}</div></div></div></section>""",
     crumbs=[("/dealer-trade-partners/", "Trade partners")], priority="0.5")

# ---------- BLOG ----------
build_blog()

# ---------- PRIVACY + 404 ----------
page("/privacy/", "Privacy | Adonai Ceramic Coating Grays", "How Adonai Ceramic Coating Grays handles your details.",
     f'''<section class="block"><div class="wrap article"><h1>Privacy</h1>
<p>Quotes are built on our personal quote page. When you send your details or book there, they go to Fabio so he can reply about your booking, and he may receive a notification when the quote page is opened. If you message on WhatsApp, your message goes straight to Fabio. We use your details only to reply to you about your booking.</p>
<p>If analytics are switched on, this site uses Google Analytics to count visits and clicks. No other tracking is used.</p>
<p>To ask about your data, contact {NAME}, {e(ADDR_ONE)}, on <a href="tel:{TEL}">{TEL_SHOW}</a>.</p></div></section>''',
     crumbs=[("/privacy/", "Privacy")], priority="0.2", robots="noindex,follow")
page("/404.html", "Page not found | Adonai Ceramic Coating Grays", "Page not found.",
     f'<section class="block"><div class="wrap"><h1>Page not found</h1><p>Try <a href="/">ceramic coating Grays</a>, <a href="/ceramic-coating-prices-grays/">prices</a> or <a href="/contact/">contact Fabio</a>.</p>{btns(quote=False)}</div></section>',
     priority=None, robots="noindex,follow")

# ---------- sitemap / robots / llms / manifest / headers ----------
urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES if pr and p not in ("/privacy/",))
open(OUT + "/sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
open(OUT + "/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
svc_lines = "\n".join(f"- [{s['h1']}]({SITE}{s['path']}): {s['desc']}" for s in SERVICES)
area_lines = "\n".join(f"- [Ceramic coating {a['name']}]({SITE}/ceramic-coating-{a['slug']}/)" for a in AREA_DATA)
post_lines = "\n".join(f"- [{p['h1']}]({SITE}/blog/{p['slug']}/)" for p in POSTS)
open(OUT + "/llms.txt", "w").write(f"""# {NAME}

> {FIRST_SENTENCE} Owner: Fabio. Studio: {ADDR_ONE}, United Kingdom. Phone and WhatsApp: {TEL_SHOW} ({TEL}). Open 7 days. English and Portuguese spoken.

## Prices (typical ranges, confirmed after inspection)
- 3-year ceramic coating: £700–£1,000
- 5-year ceramic coating: £1,100–£1,200
- Paint enhancement (1-stage correction + 1-year protection): £300
- 2-stage paint correction + 3-year protection: around £800
- Interior treatment: from £300 · Ambient lighting: from £350 · Brake caliper colour change: from £230

## Opening hours
""" + "\n".join(f"- {d}: {o}–{c}" for d, o, c in HOURS) + f"""

## Main pages
- [Ceramic coating Grays]({SITE}/)
- [Ceramic coating prices]({SITE}/ceramic-coating-prices-grays/)
{svc_lines}

## Areas served
{area_lines}

## Guides
{post_lines}
""")
open(OUT + "/site.webmanifest", "w").write(json.dumps({"name": NAME, "short_name": "Adonai", "start_url": "/", "display": "standalone",
    "background_color": "#F7F3EC", "theme_color": "#0E0E10", "icons": [{"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
open(OUT + "/_headers", "w").write("""/assets/*
  Cache-Control: public, max-age=31536000, immutable
/img/*
  Cache-Control: public, max-age=31536000, immutable
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
""")
open(OUT + "/_redirects", "w").write("/index.html / 301\n/prices /ceramic-coating-prices-grays/ 301\n/thurrock /ceramic-coating-thurrock/ 301\n")
print("pages:", len(PAGES))
