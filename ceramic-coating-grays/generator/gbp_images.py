"""GBP product images (1200x1200, playbook #127) and a price infographic (1200x1500, #143)."""
from PIL import Image, ImageDraw, ImageFont, ImageOps
import json, os
F='/usr/share/fonts/truetype/google-fonts/ofl/'
cardo=lambda s: ImageFont.truetype(F+'cardo/Cardo-Bold.ttf', s)
mont=lambda s,w=600: ImageFont.truetype(F+'montserrat/Montserrat[wght].ttf', s) if False else _mont(s,w)
def _mont(s,w):
    f=ImageFont.truetype(F+'montserrat/Montserrat[wght].ttf', s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
SRC='/home/claude/pack/Adonai_Business_Pack/photos/'
OUT='/home/claude/out/gbp/'
icon=Image.open('/home/claude/out/Adonai_Ceramic_Coating_Grays_Pack/brand/png/adonai-icon-gold-1024.png').convert('RGBA')
INK=(14,14,16); GOLD=(201,169,110); IVORY=(247,243,236); CREAM=(244,239,230)
src={f[:2]:f for f in os.listdir(SRC)}
P=[("01","3-Year Ceramic Coating","£700–£1,000","ceramic-coating-grays-3-year"),
   ("03","5-Year Ceramic Coating","£1,100–£1,200","ceramic-coating-grays-5-year"),
   ("05","Paint Enhancement + 1-Year Protection","£300","paint-enhancement-grays"),
   ("06","2-Stage Paint Correction + 3-Year Protection","around £800","paint-correction-grays-2-stage"),
   ("16","Interior Treatment","from £300","interior-treatment-grays"),
   ("18","Brake Caliper Colour Change","from £230","brake-caliper-colour-change-grays"),
   ("17","Car Ambient Lighting","from £350","car-ambient-lighting-grays"),
   ("02","SUV Ceramic Coating","£700–£1,200","suv-ceramic-coating-essex")]
def wrap(d,text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
for pid,name,price,slug in P:
    im=ImageOps.exif_transpose(Image.open(SRC+src[pid])).convert('RGB')
    im=ImageOps.fit(im,(1200,1200),centering=(0.5,0.45))
    d=ImageDraw.Draw(im)
    bar=Image.new('RGBA',(1200,300),(14,14,16,235)); im.paste(bar,(0,900),bar)
    ic=icon.resize((110,110)); im.paste(ic,(50,945),ic)
    f1=cardo(54); lines=wrap(d,name,f1,900)
    y=930 if len(lines)>1 else 960
    for l in lines: d.text((190,y),l,font=f1,fill=CREAM); y+=62
    d.text((190,y+8),price.upper()+"  ·  ADONAI CERAMIC COATING GRAYS",font=_mont(24,600),fill=GOLD)
    im.save(OUT+f'gbp-product-{slug}.jpg',quality=88)
# infographic
W,H=1200,1500; c=Image.new('RGB',(W,H),IVORY); d=ImageDraw.Draw(c)
c.paste(icon.resize((120,120)),(80,70),icon.resize((120,120)))
d.text((225,78),"CERAMIC COATING PRICES",font=_mont(26,700),fill=(138,106,47))
d.text((225,112),"in Grays, Essex · 2027",font=cardo(64),fill=(20,20,20))
ph=ImageOps.fit(ImageOps.exif_transpose(Image.open(SRC+src['01'])).convert('RGB'),(1040,420),centering=(0.5,0.5))
c.paste(ph,(80,240))
y=700
rows=[("Paint enhancement (1-stage + 1-year protection)","£300"),("3-year ceramic coating","£700–£1,000"),("5-year ceramic coating","£1,100–£1,200"),("2-stage correction + 3-year protection","around £800")]
d.text((80,y),"Typical prices (prep included)",font=cardo(44),fill=(20,20,20)); y+=70
for a,b in rows:
    d.line((80,y,1120,y),fill=(221,211,195),width=2); y+=18
    d.text((80,y),a,font=_mont(28,600),fill=(59,56,51)); tw=d.textlength(b,font=_mont(30,700)); d.text((1120-tw,y),b,font=_mont(30,700),fill=(20,20,20)); y+=52
d.line((80,y,1120,y),fill=(221,211,195),width=2); y+=40
d.text((80,y),"What changes the price",font=cardo(40),fill=(20,20,20)); y+=60
for t in ["Car size: large SUVs sit at the top of each range","Paint condition: heavier swirls need more polishing","How long you want it to last: 1, 3 or 5 years"]:
    d.text((100,y),"◆  "+t,font=_mont(26,500),fill=(59,56,51)); y+=44
y+=24
d.rectangle((0,H-170,W,H),fill=INK)
d.text((80,H-140),"Adonai Ceramic Coating Grays",font=cardo(44),fill=CREAM)
d.text((80,H-84),"Unit 2, Direct Properties, Grays RM16 4LL  ·  07979 152568  ·  ceramiccoatinggrays.co.uk",font=_mont(22,600),fill=GOLD)
d.text((80,y),"Source: Adonai Ceramic Coating Grays price list, December 2026. Final price confirmed after inspection.",font=_mont(19,500),fill=(94,88,79))
c.save(OUT+'infographic-ceramic-coating-prices-grays-2027.jpg',quality=90)
print(sorted(os.listdir(OUT)))
