"""Service pages for Adonai Ceramic Coating Grays. Each page owns ONE keyword."""
from lib import *
import re

SERVICES = [
 dict(
  path="/paint-correction-grays/", nav="Paint correction", kw="paint correction Grays",
  title="Paint Correction Grays | Swirl & Scratch Removal | Adonai",
  desc="Paint correction in Grays, Essex. Machine polishing that removes swirls, hologram marks and light scratches, from £300 with protection. Book with Fabio on WhatsApp.",
  h1="Paint Correction in Grays", eyebrow="Swirl & scratch removal · Grays studio",
  answer=("<strong>Paint correction</strong> is machine polishing that levels the clear coat to remove swirl marks, hologram "
          "marks, water spots and light scratches. At our Grays studio a 1-stage correction with 1-year protection starts at "
          "<strong>£300</strong>, and a 2-stage correction with 3-year protection is around <strong>£800</strong>. Deep defects need "
          "more stages, so Fabio inspects the paint first and tells you what is realistic."),
  pains=["Spider-web swirls that show under petrol-station and street lights", "Dull, flat paint on darker colours (black, grey, blue)",
         "Marks left by automatic car washes and dirty wash mitts", "A poor polish or paint job from another shop that needs putting right",
         "You want ceramic coating, but don't want to lock the swirls under it"],
  steps=["Paint inspection under studio lighting, with you if you like, so you see the defects before any work starts",
         "Deep wash, chemical decontamination and clay bar to remove bonded dirt",
         "Masking of trims, rubbers and badges",
         "Machine polishing in one or more stages: a cutting stage for defects, then refining for gloss",
         "Panel wipe and protection: 1-year protection, 3-year protection or an upgrade to ceramic coating"],
  photos=["06", "05", "28", "04"],
  prices=[("1-stage correction + 1-year protection (paint enhancement)", "£300"), ("2-stage correction + 3-year protection", "around £800"),
          ("Correction + 5-year ceramic coating", "ask for a quote")],
  review=4,
  faqs=[("Will paint correction remove every scratch?", "It removes swirls and light scratches that sit in the clear coat. A scratch you can catch with a fingernail is usually too deep to polish out safely; Fabio will tell you honestly before he starts."),
        ("What is the difference between 1-stage and 2-stage correction?", "A 1-stage correction is a single polish that removes most light swirls and adds a lot of gloss. A 2-stage correction adds a heavier cutting stage first, for cars with deeper defects, then refines the finish."),
        ("Does paint correction thin my paint?", "Polishing removes a very small amount of clear coat, which is why it is done carefully, with the paint inspected first. That is also why you protect the result with a coating afterwards, so you don't need to polish again soon."),
        ("Can you fix a bad paint job or bad polish from another shop?", "Often, yes. One of Fabio's clients left a Google review saying he removed all the marks from a poorly done paint job elsewhere. Send photos on WhatsApp for an honest view first."),
        ("How much is paint correction in Grays?", "From £300 for a 1-stage correction with 1-year protection, and around £800 for a 2-stage correction with 3-year protection. Large SUVs or very damaged paint can cost more.")],
  related=["/", "/ceramic-coating-prices-grays/", "/car-detailing-grays/"],
  quote_service="Paint enhancement – 1-stage correction + 1-year protection",
 ),
 dict(
  path="/car-detailing-grays/", nav="Car detailing", kw="car detailing Grays",
  title="Car Detailing Grays | Studio Detailing & Paint Enhancement | Adonai",
  desc="Studio car detailing in Grays, Essex: paint enhancement, clay bar, interior treatment and protection, done by Fabio himself. Open 7 days. WhatsApp 07979 152568.",
  h1="Car Detailing in Grays", eyebrow="Indoor studio detailing · Grays, Essex",
  answer=("<strong>Car detailing</strong> at Adonai is studio work, not a quick valet: a deep decontamination wash, clay bar, "
          "machine polishing to bring back gloss, and protection that lasts. Our most popular detail is the <strong>paint "
          "enhancement</strong> (1-stage correction plus 1-year protection) from <strong>£300</strong>. Interior treatments start at "
          "£300 too. Everything is done indoors at our studio in Grays, RM16."),
  pains=["The car is clean but looks tired and flat", "You're selling the car and want it to look its best in the photos",
         "Water no longer beads and the paint feels rough to the touch", "The interior smells, is stained or the leather looks dry",
         "You want a detailer who explains the options and keeps you updated"],
  steps=["Walk-round with Fabio to agree what the car needs and what it doesn't",
         "Snow foam, two-bucket hand wash, wheels and arches", "Iron fallout remover and clay bar treatment",
         "Machine polish for gloss (paint enhancement)", "Protection: sealant, 1-year protection or ceramic coating",
         "Interior, glass and finishing checks before you collect"],
  photos=["07", "13", "12", "25"],
  prices=[("Paint enhancement (1-stage correction + 1-year protection)", "from £300"), ("Interior treatment", "from £300"),
          ("Full detail + 3-year ceramic coating", "£700–£1,000")],
  review=6,
  faqs=[("What is the difference between car valeting and car detailing?", "A valet is a clean. Detailing goes further: decontamination, machine polishing to remove light defects and bring back gloss, and longer-lasting protection. Adonai is a detailing studio."),
        ("Do you do mobile detailing?", "Our work is done at the studio in Grays, where there is proper lighting, power and a controlled space for polishing and coatings. Book a slot and drop the car with Fabio."),
        ("Do you detail supercars and prestige cars?", "Yes. The studio has looked after Bentley, Ferrari, Aston Martin, Porsche, Audi R8, Mercedes-AMG G63, Maserati and Range Rover models. Have a look at <a href=\"/our-work/\">our work</a>."),
        ("How do I book a detail in Grays?", "Send Fabio a WhatsApp with your car and what you'd like done, or use the quote form on this page. He'll reply with options and a price range.")],
  related=["/", "/paint-correction-grays/", "/interior-detailing-grays/"],
  quote_service="Paint enhancement – 1-stage correction + 1-year protection",
 ),
 dict(
  path="/new-car-ceramic-coating-essex/", nav="New car protection", kw="new car ceramic coating Essex",
  title="New Car Ceramic Coating Essex | Protect From Day One | Adonai Grays",
  desc="New car ceramic coating in Essex. Have your new car prepared and ceramic coated before swirls start: 1, 3 or 5-year coatings at our Grays studio.",
  h1="New Car Ceramic Coating in Essex", eyebrow="New car protection · Grays studio",
  answer=("The best time to <strong>ceramic coat a new car</strong> is in the first weeks, before washing marks and road fallout "
          "build up. New cars still need preparation: dealer-applied marks, polishing residue and transport fallout are common. "
          "Fabio decontaminates the paint, gives it a light polish where needed, then applies a 3-year (£700–£1,000) or "
          "5-year (£1,100–£1,200) coating at our studio in Grays."),
  pains=["Dealer wash marks and light swirls on a brand-new car", "Wanting the car to stay showroom-glossy with less effort",
         "Worry about bird lime, tree sap and road salt on fresh paint", "Paying for a dealer 'paint protection' add-on you can't verify"],
  steps=["Inspection of the new paint under studio lights", "Decontamination wash, iron remover and clay bar",
         "Light polish (enhancement) to remove any delivery or dealer marks", "Panel wipe so the coating bonds to clean paint",
         "Ceramic coating applied panel by panel and left to cure", "Aftercare advice so the coating lasts"],
  photos=["30", "29", "24", "11"],
  prices=[("New car prep + 3-year ceramic coating", "£700–£1,000"), ("New car prep + 5-year ceramic coating", "£1,100–£1,200")],
  review=3,
  faqs=[("Does a brand-new car really need polishing before coating?", "Often a light polish, yes. New cars are washed and moved several times before you collect them, and small marks get sealed in if you coat over them. Fabio checks first and only polishes what needs it."),
        ("How soon after delivery should I get a coating?", "As soon as you can, ideally before the car has been through many washes. The fewer marks there are, the less preparation is needed."),
        ("Is ceramic coating better than the dealer's paint protection?", "Dealer packages vary a lot. A professionally applied coating is applied after proper preparation, and you can see the work being done. Ask the dealer exactly what product and warranty you are paying for, then compare.")],
  related=["/", "/ceramic-coating-prices-grays/", "/paint-correction-grays/"],
  quote_service="Ceramic coating – 3 years",
 ),
 dict(
  path="/interior-detailing-grays/", nav="Interior treatment", kw="interior detailing Grays",
  title="Interior Detailing Grays | Leather & Interior Treatment | Adonai",
  desc="Interior detailing in Grays, Essex: deep clean, leather cleaning and conditioning, fabric and carpet treatment, from £300. Studio work by Fabio. WhatsApp 07979 152568.",
  h1="Interior Detailing in Grays", eyebrow="Interior treatment · leather · fabric",
  answer=("Our <strong>interior treatment</strong> deep cleans and protects the inside of your car: vacuum and air purge, "
          "leather cleaning and conditioning, fabric and carpet cleaning, plastics, glass and door shuts. It starts at "
          "<strong>£300</strong> at our studio in Grays. Seats and wheel are covered during other work so the interior stays clean."),
  pains=["Grubby, shiny or dry-looking leather seats", "Stains on seats or carpets, and lingering smells",
         "Dusty vents, cup holders and door pockets you can't reach", "Getting a car ready to sell or hand back"],
  steps=["Remove loose items and air-purge the vents, seams and rails", "Deep vacuum of seats, carpets and boot",
         "Leather cleaned and conditioned; fabric and carpets treated", "Plastics, trims and glass cleaned and protected",
         "Final check with you on collection"],
  photos=["16", "23", "31", "33"],
  prices=[("Interior treatment", "from £300"), ("Interior colour change (seats, trims)", "quote after inspection")],
  review=1,
  faqs=[("Can you restore the colour of worn leather seats?", "Yes. As well as cleaning and conditioning, the studio refinishes seats and trims. See <a href=\"/interior-colour-change-essex/\">interior colour change</a>."),
        ("Can I combine an interior treatment with a ceramic coating?", "Yes, and it's the best time to do it, since the car is already booked in at the studio. Ask Fabio for a combined price on WhatsApp.")],
  related=["/interior-colour-change-essex/", "/car-detailing-grays/", "/"],
  quote_service="Interior treatment",
 ),
 dict(
  path="/car-ambient-lighting-essex/", nav="Ambient lighting", kw="car ambient lighting Essex",
  title="Car Ambient Lighting Essex | Interior Ambient Light Fitting | Adonai Grays",
  desc="Car ambient lighting fitted in Essex at our Grays studio. Neat, hidden wiring and colour-controlled interior lighting, from £350. WhatsApp Fabio for a quote.",
  h1="Car Ambient Lighting in Essex", eyebrow="Interior lighting upgrades · Grays studio",
  answer=("<strong>Ambient lighting</strong> adds soft, colour-controlled light to your car's interior, usually along the dash, "
          "doors and footwells, with wiring hidden behind the trim. We fit it at our studio in Grays, Essex, from "
          "<strong>£350</strong>. The exact price depends on the car and how many zones you want lit."),
  pains=["A dark, plain interior at night compared with newer models", "Cheap stick-on strips that look DIY and fall off",
         "Worry about wires on show or rattling trims after fitting", "Wanting a premium upgrade without changing the car"],
  steps=["Agree the zones and colours you want, and check what your car allows", "Interior protected; trims carefully removed",
         "Lighting fitted and wiring routed out of sight", "Connected so it works with the car's power and switches off properly",
         "Trims refitted, tested and shown to you"],
  photos=["17", "16", "13"],
  prices=[("Ambient lighting", "from £350")],
  review=0,
  faqs=[("How much is car ambient lighting in Essex?", "From £350 at our Grays studio. Bigger cars, more zones or harder-to-reach trims cost more, so send the make and model on WhatsApp for a range."),
        ("Will the wiring show?", "No. Wiring is routed behind the trims, and the trims are refitted as they came off."),
        ("Can ambient lighting be fitted to any car?", "Most cars, but trims differ a lot between models. Fabio will tell you what is realistic for yours before you book.")],
  related=["/brake-caliper-painting-essex/", "/interior-colour-change-essex/", "/"],
  quote_service="Ambient lighting",
 ),
 dict(
  path="/brake-caliper-painting-essex/", nav="Brake caliper painting", kw="brake caliper painting Essex",
  title="Brake Caliper Painting Essex | Caliper Colour Change | Adonai Grays",
  desc="Brake caliper painting in Essex: change your caliper colour (red, yellow, orange, blue and more) at our Grays studio, from £230. WhatsApp Fabio for a quote.",
  h1="Brake Caliper Painting in Essex", eyebrow="Caliper colour change · Grays studio",
  answer=("A <strong>brake caliper colour change</strong> is one of the quickest ways to make a car look sportier. We clean, "
          "degrease and mask the calipers, then refinish them in the colour you choose. It starts at <strong>£230</strong> at our "
          "studio in Grays, Essex."),
  pains=["Dull, rusty or brake-dust-stained calipers behind expensive wheels", "Wanting a performance look (red, yellow, orange, blue)",
         "Not wanting a messy DIY spray job on your car"],
  steps=["Choose your colour", "Wheels removed and calipers cleaned and degreased", "Surrounding parts masked",
         "Calipers painted in thin, even coats and left to cure", "Wheels refitted and torqued, final check"],
  photos=["18", "14"],
  prices=[("Brake caliper colour change", "from £230")],
  review=5,
  faqs=[("What colours can I choose?", "Popular choices are red, yellow, orange and blue, but ask about any colour. The grey Range Rover in our gallery went orange."),
        ("Can I combine caliper painting with a ceramic coating?", "Yes. With the wheels already off, it's a good time to have the wheels and calipers coated too. Ask for a combined quote.")],
  related=["/car-ambient-lighting-essex/", "/", "/car-detailing-grays/"],
  quote_service="Brake caliper colour change",
 ),
 dict(
  path="/interior-colour-change-essex/", nav="Interior colour change", kw="car interior colour change Essex",
  title="Car Interior Colour Change Essex | Seat & Trim Refinishing | Adonai",
  desc="Car interior colour change in Essex: seats, leather and trims refinished in a new colour at our Grays studio. Priced after inspection. WhatsApp photos to Fabio.",
  h1="Car Interior Colour Change in Essex", eyebrow="Seats · leather · trims",
  answer=("An <strong>interior colour change</strong> refinishes seats, leather and trim pieces in a new colour, or brings a faded "
          "colour back. Each piece is cleaned, prepared and masked before it is coloured. Because every interior is different, "
          "it is <strong>priced after inspection</strong> at our studio in Grays, Essex. Send photos on WhatsApp to start."),
  pains=["Faded, worn or scuffed seat bolsters", "Wanting a custom look, like coloured trims or accents",
         "Interior colour that no longer suits the car"],
  steps=["Inspection and colour choice", "Seats and trims cleaned, prepared and masked", "Colour applied in layers",
         "Sealed and left to cure", "Refitted and checked"],
  photos=["31", "32", "34", "33"],
  prices=[("Interior colour change", "quote after inspection")],
  review=1,
  faqs=[("How do I get a price for an interior colour change?", "Send clear photos of the seats or trims and the colour you want to Fabio on WhatsApp. He'll give a range, then confirm after seeing the car."),
        ("Can you match the original colour?", "Yes, faded original colours can often be brought back, as well as changed.")],
  related=["/interior-detailing-grays/", "/car-ambient-lighting-essex/", "/"],
  quote_service="Interior / seat colour change",
 ),
 dict(
  path="/swirl-mark-removal-grays/", nav="Swirl mark removal", kw="swirl mark removal Grays",
  title="Swirl Mark Removal Grays | Remove Car Wash Swirls | Adonai",
  desc="Swirl mark removal in Grays, Essex. Machine polishing removes car-wash swirls and hologram marks from £300, then protects the gloss. WhatsApp photos to Fabio.",
  h1="Swirl Mark Removal in Grays", eyebrow="Car-wash swirls · hologram marks · Grays studio",
  answer=("<strong>Swirl marks</strong> are the fine circular scratches that show on paint under street lights and sunshine, "
          "mostly caused by car washes and dirty wash mitts. At our studio in Grays they're removed by machine polishing: a "
          "1-stage enhancement with 1-year protection is <strong>£300</strong>, and heavy swirls on dark paint get a 2-stage "
          "correction (around <strong>£800</strong> with 3-year protection)."),
  pains=["Spider-web circles that jump out under petrol-station lights", "Swirls that came back after a 'polish' at a hand car wash",
         "Hologram marks (buffer trails) left by a rotary machine", "Black, grey and dark-blue paint that never looks clean"],
  steps=["Inspection under studio lights to judge how deep the swirls go", "Wash, iron remover and clay bar",
         "Test section to find the right pad and polish for your paint", "Machine polish panel by panel until the swirls are gone",
         "Protection so the finish stays swirl-free longer, or upgrade to ceramic coating"],
  photos=["05", "28", "06", "12"],
  prices=[("Swirl removal: 1-stage + 1-year protection", "£300"), ("Heavy swirls: 2-stage + 3-year protection", "around £800"),
          ("Swirl removal + 3-year ceramic coating", "£700–£1,000")],
  review=4,
  faqs=[("What causes swirl marks on a car?", "Mostly washing: automatic brush washes, dirty sponges or mitts, and drying with old towels drag grit across the clear coat in circles."),
        ("Can swirl marks be removed permanently?", "Polishing removes them; how long the paint stays swirl-free depends on how it's washed afterwards. A ceramic coating and a gentle hand-wash routine help most."),
        ("Why do swirls show more on black cars?", "Dark paint reflects light more sharply, so every fine scratch catches the light. The same swirls are there on light colours, they're just harder to see.")],
  related=["/paint-correction-grays/", "/", "/ceramic-coating-prices-grays/"],
  quote_service="Paint enhancement – 1-stage correction + 1-year protection",
 ),
 dict(
  path="/suv-ceramic-coating-essex/", nav="SUV ceramic coating", kw="SUV ceramic coating Essex",
  title="SUV Ceramic Coating Essex | Range Rover, G-Class & 4x4 | Adonai Grays",
  desc="SUV ceramic coating in Essex for Range Rover, Mercedes G-Class, Bentley Bentayga and family 4x4s. 3 and 5-year coatings at our Grays studio.",
  h1="SUV Ceramic Coating in Essex", eyebrow="Range Rover · G-Class · Bentayga · family 4x4s",
  answer=("A <strong>ceramic coating on an SUV</strong> protects a lot of paint that takes a beating: big flat bonnets, roofs "
          "that catch bird lime and tree sap, and lower panels covered in road grime. At our Grays studio, SUVs sit at the top of "
          "each range: <strong>£700–£1,000</strong> for a 3-year coating and <strong>£1,100–£1,200</strong> for 5 years, including "
          "decontamination and polishing."),
  pains=["Huge black panels that show every swirl", "Roofs you can't reach to clean properly", "Road film on lower doors after A13 and M25 runs",
         "School-run and family SUVs that need washing to be quick"],
  steps=["Inspection, including the roof and lower panels", "Full decontamination, iron remover and clay bar",
         "Machine polishing to suit the paint", "Ceramic coating panel by panel, roof included", "Curing, then aftercare advice"],
  photos=["02", "15", "20", "19"],
  prices=[("SUV 3-year ceramic coating", "£700–£1,000"), ("SUV 5-year ceramic coating", "£1,100–£1,200")],
  review=2,
  faqs=[("Which SUVs do you coat?", "Any. The studio's work includes Range Rover Sport, SVR and Velar, Mercedes-AMG G63, Bentley Bentayga and Maserati Levante, as well as family SUVs."),
        ("Why does an SUV cost more to coat?", "There's more paint to decontaminate, polish and coat, especially the roof, so large SUVs usually sit at the top of each price range."),
        ("Is a 5-year coating worth it on an SUV I'm keeping?", "If you plan to keep the car for years, the 5-year coating means fewer re-applications. For a car you may change sooner, the 3-year coating is the usual choice.")],
  related=["/", "/ceramic-coating-prices-grays/", "/new-car-ceramic-coating-essex/"],
  quote_service="Ceramic coating – 3 years",
 ),
 dict(
  path="/supercar-detailing-essex/", nav="Supercar detailing", kw="supercar detailing Essex",
  title="Supercar Detailing Essex | Prestige Car Paint Correction & Coating | Adonai",
  desc="Supercar and prestige car detailing in Essex: Ferrari, Aston Martin, Porsche, Bentley, Audi R8. Paint correction and ceramic coating by the owner, Grays studio.",
  h1="Supercar Detailing in Essex", eyebrow="Ferrari · Aston Martin · Porsche · Bentley · Audi R8",
  answer=("<strong>Supercar and prestige car detailing</strong> needs patience more than products: soft paint, delicate trims "
          "and expensive mistakes. At our indoor studio in Grays, Fabio does the work himself: inspection, decontamination, "
          "paint correction and a 3-year (£700–£1,000) or 5-year (£1,100–£1,200) ceramic coating. You're kept in the loop at every step."),
  pains=["Soft, easily marked paint on high-end cars", "Not wanting junior staff or a busy car wash touching the car",
         "Wash marks and holograms that ruin the reflections", "Wanting to see the options and be kept updated"],
  steps=["Walk-round and paint inspection with you", "Gentle wash, decontamination and clay", "Trims, badges and sensors masked",
         "Paint correction to the level the paint allows", "Ceramic coating and curing indoors", "Handover with aftercare advice"],
  photos=["04", "03", "05", "27"],
  prices=[("Prestige paint enhancement + 1-year protection", "from £300"), ("Correction + 3-year ceramic coating", "£700–£1,000"),
          ("Correction + 5-year ceramic coating", "£1,100–£1,200")],
  review=0,
  faqs=[("Which prestige cars has the studio detailed?", "The portfolio includes a Ferrari 612, Aston Martin DB11 Volante, Porsche 911, Cayman GT4 and Panamera, Audi R8, Bentley Bentayga and Continental, Lotus Evora and Jaguar F-Type. See <a href=\"/our-work/\">our work</a>."),
        ("Who works on my car?", "Fabio, the owner. His long-standing clients mention his attention to detail and that he keeps them informed."),
        ("Is the car kept indoors?", "Yes, the work is done inside the studio at Unit 2, Direct Properties, Grays.")],
  related=["/paint-correction-grays/", "/", "/car-detailing-grays/"],
  quote_service="Ceramic coating – 5 years",
 ),
]

COMMON_FAQS = [
    ("Where is the studio?", f"Unit 2, Direct Properties, Grays, Essex RM16 4LL. It's open 7 days; hours are shown at the bottom of every page."),
    ("How do I get a price?", "Tap Get your instant quote on this page to build your price, or WhatsApp a few photos of the car to 07979 152568. Fabio replies with a price range and available dates."),
    ("Do you speak Portuguese?", "Sim. Fabio is originally from Brazil, so you can message in Portuguese or English."),
]


REL_NAMES = {"/": "Ceramic coating Grays", "/ceramic-coating-prices-grays/": "Ceramic coating prices Grays", "/paint-correction-grays/": "Paint correction Grays",
             "/car-detailing-grays/": "Car detailing Grays", "/interior-detailing-grays/": "Interior detailing Grays",
             "/interior-colour-change-essex/": "Interior colour change Essex", "/car-ambient-lighting-essex/": "Car ambient lighting Essex",
             "/brake-caliper-painting-essex/": "Brake caliper painting Essex", "/new-car-ceramic-coating-essex/": "New car ceramic coating Essex",
             "/swirl-mark-removal-grays/": "Swirl mark removal Grays", "/suv-ceramic-coating-essex/": "SUV ceramic coating Essex",
             "/supercar-detailing-essex/": "Supercar detailing Essex"}
PAINT_PAGES = {"/paint-correction-grays/", "/swirl-mark-removal-grays/", "/car-detailing-grays/", "/supercar-detailing-essex/", "/new-car-ceramic-coating-essex/"}


def service_body(s):
    pains = "".join(f"<li>{e(p)}</li>" for p in s["pains"])
    steps = "".join(f"<li>{e(p)}</li>" for p in s["steps"])
    gal = "".join(f'<figure>{img(p, sizes="(max-width:900px) 50vw, 25vw")}<figcaption>{e(PHOTOS[p]["alt"])}</figcaption></figure>' for p in s["photos"][1:])
    rows = "".join(f"<tr><td>{e(a)}</td><td class=p>{e(b)}</td></tr>" for a, b in s["prices"])
    nm, txt, tag = REVIEWS[s["review"]]
    rel = "".join(f'<li><a href="{p}">{REL_NAMES[p]}</a></li>' for p in s["related"])
    faqs = s["faqs"] + COMMON_FAQS
    q1 = f"How much does {s['nav'].lower()} cost in Grays?"
    a1 = re.sub("<[^>]+>", "", s["answer"]).split(". ")
    check = f'<section class="block print-target"><div class="wrap">{paint_check()}</div></section>' if s["path"] in PAINT_PAGES else ""
    HERO_PRELOAD[s["path"]] = "/img/" + PHOTOS[s["photos"][0]]["slug"] + "-640.webp"
    return f"""
<section class="hero form-hero"><div class="wrap">
<div><span class="eyebrow">{e(s["eyebrow"])}</span><h1>{e(s["h1"])}</h1><span class="area-line" data-area-line hidden></span>
<p class="answer">{s["answer"]}</p>
<ul class="trust"><li>Owner-led: Fabio works on every car</li><li>Indoor studio, Grays RM16</li><li>Open 7 days</li></ul>
{btns(f"Hi Fabio, I'd like a quote for {s['nav'].lower()}.", quote=False)}
<div class="hero-strip"><picture><source media="(max-width: 900px)" srcset="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==">{img(s["photos"][0], eager=True)}</picture></div></div>
<div>{quote_form(f"Your instant {s['nav'].lower()} quote")}</div>
</div></section>
<section class="block alt"><div class="wrap grid-2">
<div><span class="eyebrow">Problems we fix</span><h2>Why people book {e(s["nav"].lower())} in Grays</h2><ul class="ticks">{pains}</ul></div>
<div class="qa-block"><span class="eyebrow">Prices</span><h2 style="margin-top:0">{e(q1)}</h2>
<p>{e(". ".join(a1[1:3]).strip())}{"." if not ". ".join(a1[1:3]).strip().endswith(".") else ""}</p>
<div class="table-wrap"><table class="prices"><thead><tr><th>Service</th><th>Price</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note" style="margin-top:10px">Typical ranges. Fabio confirms the exact price after seeing the car.</p></div>
</div></section>
<section class="block"><div class="wrap grid-2">
<div><span class="eyebrow">How it works</span><h2>Our {e(s["nav"].lower())} process</h2><ol class="steps">{steps}</ol></div>
<div><span class="eyebrow">Recent work</span><h2>{e(s["nav"])} work from the studio</h2>
<div class="gallery" style="grid-template-columns:repeat(2,minmax(0,1fr));margin-top:14px">{gal}</div>
<figure class="review" style="margin:20px 0 0"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“{e(txt)}”</blockquote><figcaption><cite>{e(nm)}</cite> <span class="note">· Google review</span></figcaption></figure></div>
</div></section>
{check}
<section class="block alt"><div class="wrap grid-2">
<div>{faq_html(faqs, s["nav"] + " questions")}</div>
<div><span class="eyebrow">Where we work</span><h2>Areas we cover from Grays</h2>
<p>Drivers come to the studio from across Thurrock and south Essex. <a href="/">Ceramic coating Grays</a> is our main service.</p>{areas_pills()}
<h3 style="margin-top:28px">Related services</h3><ul class="ticks">{rel}</ul>
<h3 style="margin-top:28px">Find the studio</h3>{nap_block()}</div>
</div></section>"""


def build_services():
    for s in SERVICES:
        faqs = s["faqs"] + COMMON_FAQS
        schema = [faq_schema(faqs, s["path"]),
                  {"@type": "Service", "@id": SITE + s["path"] + "#service", "name": s["h1"], "serviceType": s["nav"],
                   "provider": {"@id": SITE + "/#business"}, "areaServed": [{"@type": "City", "name": n} for n in ["Grays", "Thurrock", "Essex"]],
                   "url": SITE + s["path"], "description": s["desc"],
                   "image": SITE + "/img/" + PHOTOS[s["photos"][0]]["slug"] + ".webp",
                   "offers": [{"@type": "Offer", "name": a, "priceCurrency": "GBP", "description": b} for a, b in s["prices"]]}]
        page(s["path"], s["title"], s["desc"], service_body(s), crumbs=[("/services/", "Services"), (s["path"], s["nav"])],
             schema=schema, priority="0.9", nav_key="/services/")
