import json, sys
from PIL import Image, ImageOps
SRC='/home/claude/pack/Adonai_Business_Pack/photos/'; OUT='/home/claude/site/img/'
M = [
("01-bentley-bentayga-studio-hex-lights.jpg","ceramic-coating-grays-bentley-bentayga-studio","Black Bentley Bentayga after ceramic coating in our Grays detailing studio"),
("02-mercedes-amg-g63-studio.jpg","ceramic-coating-mercedes-amg-g63-grays","Mercedes-AMG G63 with a gloss ceramic coating finish, Grays, Essex"),
("03-audi-r8-spyder-black.jpg","ceramic-coating-audi-r8-spyder-essex","Black Audi R8 Spyder showing ceramic coating gloss under hexagon lights"),
("04-ferrari-612-grey.jpg","paint-correction-ferrari-612-grays","Grey Ferrari 612 bonnet after paint correction, mirror reflections"),
("05-aston-martin-db11-volante-finished.jpg","paint-correction-aston-martin-db11-essex","Aston Martin DB11 Volante after machine polishing and paint correction"),
("06-aston-martin-db11-polishing-compound-stage.jpg","paint-correction-compound-stage-aston-martin","Aston Martin DB11 bonnet mid paint correction with polishing compound"),
("07-lotus-evora-black-studio-logo-wall.jpg","car-detailing-studio-grays-lotus-evora","Black Lotus Evora in the Adonai car detailing studio in Grays"),
("08-jaguar-f-type-white-front-logo-wall.jpg","ceramic-coating-jaguar-f-type-white-grays","White Jaguar F-Type after ceramic coating, Grays studio"),
("09-jaguar-f-type-white-rear.jpg","jaguar-f-type-rear-gloss-detail-thurrock","Rear of a white Jaguar F-Type after a full gloss detail"),
("10-jaguar-f-type-r-silver.jpg","ceramic-coating-jaguar-f-type-r-silver-essex","Silver Jaguar F-Type R with ceramic protection"),
("11-porsche-cayman-gt4-yellow.jpg","ceramic-coating-porsche-cayman-gt4-grays","Yellow Porsche Cayman GT4 detailed and protected in Grays"),
("12-porsche-911-brown.jpg","paint-enhancement-porsche-911-thurrock","Brown Porsche 911 after a paint enhancement detail"),
("13-porsche-panamera-work-in-progress.jpg","car-detailing-grays-porsche-panamera-in-progress","Detailer working on a blue Porsche Panamera in the studio"),
("14-porsche-panamera-outside-customer-rhalf.jpg","porsche-panamera-after-detail-customer-photo","Customer's blue Porsche Panamera after detailing"),
("15-maserati-levante-black.jpg","ceramic-coating-maserati-levante-suv-essex","Black Maserati Levante SUV after ceramic coating"),
("16-maserati-levante-red-leather-interior.jpg","interior-detailing-grays-maserati-red-leather","Maserati red leather interior after an interior treatment"),
("17-maserati-digital-dash-cluster-fitting.jpg","car-electronics-upgrade-digital-dash-essex","Digital instrument cluster being fitted to a Maserati"),
("18-range-rover-grey-orange-calipers.jpg","brake-caliper-painting-grays-range-rover-orange","Grey Range Rover with orange painted brake calipers"),
("19-range-rover-sport-svr-blue.jpg","range-rover-sport-svr-blue-gloss-detail","Blue Range Rover Sport SVR rear after a gloss detail"),
("20-range-rover-sport-black.jpg","ceramic-coating-range-rover-sport-black-thurrock","Black Range Rover Sport with ceramic coating reflections"),
("21-range-rover-sport-white.jpg","range-rover-sport-white-detail-essex","White Range Rover Sport after detailing"),
("22-range-rover-velar-grey.jpg","range-rover-velar-grey-paint-correction","Grey Range Rover Velar rear after paint correction"),
("23-range-rover-interior-protected.jpg","interior-protection-during-detailing-range-rover","Range Rover interior with seat and wheel covered during work"),
("24-audi-a6-masked-for-coating.jpg","ceramic-coating-prep-audi-a6-masked-grays","Black Audi A6 masked and prepared for ceramic coating"),
("25-fabio-working-adonai-hoodie.jpg","fabio-adonai-ceramic-coating-grays-owner","Fabio, owner of Adonai, finishing a black Audi"),
("26-shop-exterior-unit-2.jpg","adonai-ceramic-coating-grays-unit-2-direct-properties","Outside Unit 2, Direct Properties, Grays RM16 4LL"),
("27-bentley-continental-studio.jpg","ceramic-coating-bentley-continental-grays","Silver Bentley Continental in the Grays ceramic coating studio"),
("28-machine-polishing-in-progress.jpg","machine-polishing-paint-correction-grays","Machine polishing a car during paint correction"),
("29-fabio-with-white-audi-r8.jpg","fabio-with-audi-r8-adonai-grays","Fabio with a white Audi R8 after detailing"),
("30-audi-r8-white-front.jpg","ceramic-coating-audi-r8-white-grays","White Audi R8 front after ceramic coating"),
("31-seat-masked-for-colour-work-1.jpg","interior-colour-change-seat-masked-essex","Car seat masked ready for interior colour change"),
("32-seat-masked-for-colour-work-2.jpg","interior-colour-change-seat-prep-grays","Leather seat prepared for colour work"),
("33-interior-trim-work-tools.jpg","interior-trim-colour-change-tools-grays","Interior trim pieces being refinished"),
("34-interior-trim-yellow-colour.jpg","interior-trim-colour-change-yellow-essex","Interior trim refinished in yellow"),
]
meta={}
for src,slug,alt in M:
    im=ImageOps.exif_transpose(Image.open(SRC+src)).convert('RGB')
    im.thumbnail((1400,1400)); im.save(OUT+slug+'.webp','WEBP',quality=80,method=6)
    t=im.copy(); t.thumbnail((640,640)); t.save(OUT+slug+'-640.webp','WEBP',quality=76,method=6)
    meta[src[:2]]={'slug':slug,'alt':alt,'w':im.width,'h':im.height,'tw':t.width,'th':t.height}
json.dump(meta,open('/home/claude/tools/photos.json','w'),indent=1)
print(len(meta))
