"""Extra unique local content per area (playbook #10, #96, #114). Keep it true: roads, landmarks, routes, local driving."""
EXTRA = {
"thurrock": dict(
  pc_title="RM15–RM20", tagline="Studio in the middle of Thurrock",
  route=("Thurrock is a compact borough, and Grays sits near its centre. From the west (Purfleet, Aveley, West Thurrock) "
         "most drivers come along the A1306 or the A13; from the east (Stanford-le-Hope, Corringham, East Tilbury) the A13 "
         "and the A1013 are the quickest; and from Tilbury it's a short run up the A1089 Dock Road."),
  roads=["A13", "A1089 Dock Road", "A1306", "A1013", "M25 at the Dartford Crossing"],
  landmarks=["Lakeside Shopping Centre", "Tilbury Fort and Tilbury Docks", "DP World London Gateway", "Grays Beach Riverside Park", "Thurrock Thameside Nature Park"],
  advice=("For a borough with this much commuting and port traffic, the most practical choice for most drivers is a 3-year "
          "ceramic coating after a paint enhancement. It keeps weekly washing quick, and road film and bird lime come off without "
          "scrubbing. Drivers who keep their cars for longer, or have a dark prestige car, usually go for the 5-year coating."),
  faq=("Do you cover all of Thurrock?", "Yes. The studio is in Grays, so everywhere in Thurrock is a short drive. You bring the car to us; coatings are done indoors.")),
"chadwell-st-mary": dict(
  pc_title="RM16", tagline="Your nearest ceramic coating studio",
  route=("From the village centre around Brentwood Road and Linford Road, the studio is only a few minutes' drive. The "
         "postcode lookup for RM16 4LL places Unit 2 in the Chadwell St Mary ward of Thurrock, so you won't need to plan "
         "around motorway traffic to drop the car off."),
  roads=["Brentwood Road", "Linford Road", "A1089 Dock Road", "A1013"],
  landmarks=["St Mary's Church", "Chadwell St Mary village centre", "Linford", "West Tilbury marshes"],
  advice=("Because the studio is so close, Chadwell drivers can make the most of it: drop the car for a paint enhancement, "
          "come back for a top-up decontamination when water stops beading, and ask Fabio to check the coating during the year. "
          "A 3-year ceramic coating is the usual choice; a 5-year coating suits cars you plan to keep."),
  faq=("Can I walk home after dropping the car off?", "From much of Chadwell St Mary it's a short trip home. Fabio confirms drop-off and collection times when you book.")),
"tilbury": dict(
  pc_title="RM18", tagline="Around 10 minutes up the Dock Road",
  route=("From Tilbury town centre, head north on the A1089 Dock Road towards the A13 and Chadwell St Mary; the studio in "
         "Grays is around 10 minutes away in normal traffic. From East Tilbury and West Tilbury, the back roads through "
         "Linford and Chadwell are just as quick."),
  roads=["A1089 Dock Road", "St Andrew's Road", "Calcutta Road", "A13 junction at Orsett"],
  landmarks=["Port of Tilbury", "Tilbury Fort", "London Cruise Terminal", "Tilbury Town station", "Coalhouse Fort (East Tilbury)"],
  advice=("Cars parked near the port and the riverside are the ones that benefit most from proper decontamination. Fallout "
          "and industrial dust bond to the clear coat, and a wash alone won't shift them. Fabio's usual plan for Tilbury cars is "
          "iron remover and clay bar, a 1-stage polish, then a 3-year ceramic coating so the next layer of grime rinses off."),
  faq=("Does port dust damage car paint?", "Fine metallic fallout can bond to paint and make it feel rough, and it can stain light colours. Decontamination removes it, and a coating makes it far easier to wash off next time.")),
"stanford-le-hope": dict(
  pc_title="SS17", tagline="Around 15 minutes along the A13",
  route=("From Stanford-le-Hope and Corringham, join the A13 westbound and come off towards Orsett and Chadwell St Mary; the "
         "studio is around 15 minutes away in normal traffic. From Horndon-on-the-Hill and Fobbing, the B1007 and the A13 are "
         "the usual route."),
  roads=["A13", "A1013 Stanford Road", "B1007", "Corringham Road", "Southend Road"],
  landmarks=["DP World London Gateway", "Stanford-le-Hope station", "Corringham town centre", "Langdon Hills Country Park", "Horndon-on-the-Hill village"],
  advice=("The A13 between Stanford and Grays carries heavy freight, so winter spray and traffic film are the main enemies. "
          "A ceramic coating doesn't stop the spray, but it stops it bonding so hard. With a pH-neutral shampoo and a rinse, "
          "the grey film comes off instead of building up. Family SUVs on the school run are a good fit for the 3-year coating."),
  faq=("Is it worth driving to Grays from Stanford-le-Hope for a coating?", "A coating is done once every few years and needs proper indoor conditions, so a 15-minute drive to a dedicated studio is usually worth it.")),
"south-ockendon": dict(
  pc_title="RM15", tagline="Around 15 minutes from the west of Thurrock",
  route=("From South Ockendon and Aveley, come east along the A1306 or join the A13 towards Grays; from Chafford Hundred, "
         "the route past Lakeside and through Grays town is quickest. Either way the studio is around 15 minutes away, "
         "traffic depending."),
  roads=["A1306 Arterial Road", "A13", "Stifford Road"],
  landmarks=["Lakeside Shopping Centre", "Chafford Gorges Nature Park", "Ockendon station", "Chafford Hundred station", "Belhus Woods Country Park"],
  advice=("Cars that spend long days in big car parks pick up bird lime, tree sap and wash swirls quickly. Paint correction "
          "removes the swirls; a ceramic coating then makes bird lime and sap far easier to lift before they etch. If your car "
          "lives under trees near Chafford Gorges or Belhus Woods, coating the roof and bonnet properly matters most."),
  faq=("How do I stop tree sap marking my car?", "Wash sap off as soon as you can. A ceramic coating gives it less grip, so it lifts off with a normal wash instead of bonding to the paint.")),
"basildon": dict(
  pc_title="SS14", tagline="Around 20–25 minutes along the A13",
  route=("From Basildon, Pitsea and Laindon, take the A13 west towards Grays and leave at the Orsett junction for Chadwell "
         "St Mary; the studio is around 20–25 minutes away. From Billericay and Wickford, the A176 down to the A13 is the "
         "usual route."),
  roads=["A13", "A127 Southend Arterial Road", "A176", "A132", "A1235"],
  landmarks=["Basildon town centre (Eastgate)", "Festival Leisure Park", "Gloucester Park", "Pitsea station", "Wat Tyler Country Park"],
  advice=("If you're coming from Basildon, it makes sense to get everything done in one visit: correction, coating, and any "
          "extras like a brake caliper colour change or an interior treatment. Ask for a combined price, and Fabio will plan "
          "the drop-off so the coating has time to cure before you collect."),
  faq=("Can I get several services done in one visit from Basildon?", "Yes. Combining a coating with an interior treatment, caliper colour or ambient lighting saves trips. Tick the extras in the estimate and Fabio will plan the time needed.")),
"brentwood": dict(
  pc_title="CM14", tagline="Around 25 minutes via the A128",
  route=("From Brentwood, head south on the A128 through Herongate and Bulphan to Orsett, then on to Chadwell St Mary and "
         "Grays; the studio is around 25 minutes away. From Shenfield and Hutton, add a few minutes; from West Horndon, the "
         "A128 is the direct route."),
  roads=["A128 Ongar Road / Brentwood Road", "A127", "A12", "M25 junction 28 and 29"],
  landmarks=["Brentwood High Street", "Shenfield station", "Thorndon Country Park", "Weald Country Park", "Orsett village"],
  advice=("Prestige paint is often soft and marks easily, so preparation matters more than the coating brand. Fabio inspects "
          "the paint with you, corrects it to the level it allows, then applies a 3-year or 5-year coating. Supercar and "
          "prestige owners can read more on our <a href=\"/supercar-detailing-essex/\">supercar detailing</a> page."),
  faq=("Do you coat prestige cars from Brentwood?", "Yes. The studio's portfolio includes Bentley, Porsche, Aston Martin, Ferrari and Range Rover models, all worked on indoors by Fabio.")),
"romford": dict(
  pc_title="RM1", tagline="Around 25–30 minutes from Havering",
  route=("From Romford and Hornchurch, the usual route is the A13 east via Rainham, or the M25 south to the A13; from "
         "Upminster, the A1306 or B186 down to the A13 is quick. The studio in Grays is around 25–30 minutes away, "
         "traffic depending."),
  roads=["A13", "A127", "A12", "A1306", "M25 junction 29 and 30"],
  landmarks=["Romford town centre", "The Liberty shopping centre", "Hornchurch Country Park", "Upminster station", "Rainham Marshes"],
  advice=("Busy roads, frequent car-park parking and lots of washing are why so many cars from this side of London show "
          "fine swirls in sunshine. Paint correction removes them; a ceramic coating keeps the finish looking that way for 1, "
          "3 or 5 years with gentle washing. See <a href=\"/swirl-mark-removal-grays/\">swirl mark removal</a>."),
  faq=("Is Grays far from Romford for a ceramic coating?", "Around 25–30 minutes by car, traffic depending. A coating lasts years, so most people find the trip worthwhile for an owner-led studio.")),
}
