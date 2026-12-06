import sys, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.varLib.instancer import instantiateVariableFont

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
cardo = TTFont('/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Bold.ttf')
mont = instantiateVariableFont(TTFont('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'), {'wght': 600})

def text_path(font, text, size, tracking_em):
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font['head'].unitsPerEm
    s = size / upm; x = 0; parts = []
    for i, ch in enumerate(text):
        gname = cmap[ord(ch)]; g = gs[gname]
        pen = SVGPathPen(gs); g.draw(pen)
        d = pen.getCommands()
        if d:
            parts.append(f'<path transform="translate({x:.2f},0) scale({s:.5f},{-s:.5f})" d="{d}"/>')
        x += g.width * s
        if i < len(text) - 1: x += tracking_em * size
    capH = font['OS/2'].sCapHeight * s if hasattr(font['OS/2'], 'sCapHeight') and font['OS/2'].sCapHeight else 0.7 * size
    return ''.join(parts), x, capH

def icon(color, accent, inner_opacity=0.55):
    return (f'<path d="M60 4 L116 60 L60 116 L4 60 Z" fill="none" stroke="{color}" stroke-width="2.2"/>'
            f'<path d="M60 14 L106 60 L60 106 L14 60 Z" fill="none" stroke="{color}" stroke-width="0.9" opacity="{inner_opacity}"/>'
            f'<path d="M36 86 L60 30 L84 86" fill="none" stroke="{color}" stroke-width="5.5" stroke-linejoin="miter"/>'
            f'<path d="M60 56 C60 56 51 67 51 73 A9 9 0 0 0 69 73 C69 67 60 56 60 56 Z" fill="{accent}"/>')

GOLD = '#C9A96E'; DGOLD = '#8A6A2F'; INK = '#141414'; IVORY = '#F7F3EC'; NIGHT = '#0E0E10'; CREAM = '#F4EFE6'

def svg(w, h, body, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Adonai Ceramic Coating Grays logo">{b}{body}</svg>\n'

word, ww, wcap = text_path(cardo, 'ADONAI', 100, 0.16)
sub, sw, scap = text_path(mont, 'CERAMIC COATING · GRAYS', 26, 0.30)

def stacked(fg, acc, subc, bg):
    W = 900; H = 640
    ic = f'<g transform="translate({W/2-90},50) scale(1.5)">{icon(acc if fg==CREAM else fg, acc)}</g>'
    wx = (W - ww) / 2; wy = 330 + wcap
    wd = f'<g fill="{fg}" transform="translate({wx:.1f},{wy:.1f})">{word}</g>'
    sx = (W - sw) / 2; sy = wy + 70 + scap
    line_y = sy - scap/2
    sd = f'<g fill="{subc}" transform="translate({sx:.1f},{sy:.1f})">{sub}</g>'
    lines = (f'<rect x="{sx-70:.1f}" y="{line_y:.1f}" width="46" height="2" fill="{subc}"/>'
             f'<rect x="{sx+sw+24:.1f}" y="{line_y:.1f}" width="46" height="2" fill="{subc}"/>')
    return svg(W, H, ic + wd + sd + lines, bg)

def horizontal(fg, acc, subc, bg):
    H = 200; s = 1.4
    ic = f'<g transform="translate(20,{(H-120*s)/2:.1f}) scale({s})">{icon(acc if fg==CREAM else fg, acc)}</g>'
    tx = 20 + 120*s + 40
    wd = f'<g fill="{fg}" transform="translate({tx:.1f},{88+wcap*0.0:.1f})">{word}</g>'
    sd = f'<g fill="{subc}" transform="translate({tx+4:.1f},{150:.1f})">{sub}</g>'
    W = int(tx + max(ww, sw) + 30)
    return svg(W, H, ic + wd + sd, bg)

files = {
 'adonai-logo-stacked-on-black.svg': stacked(CREAM, GOLD, GOLD, NIGHT),
 'adonai-logo-stacked-on-ivory.svg': stacked(INK, DGOLD, '#6E5323', IVORY),
 'adonai-logo-stacked-transparent-dark-text.svg': stacked(INK, DGOLD, '#6E5323', None),
 'adonai-logo-stacked-transparent-light-text.svg': stacked(CREAM, GOLD, GOLD, None),
 'adonai-logo-horizontal-dark-text.svg': horizontal(INK, DGOLD, '#6E5323', None),
 'adonai-logo-horizontal-light-text.svg': horizontal(CREAM, GOLD, GOLD, None),
 'adonai-icon-gold.svg': svg(120, 120, icon(GOLD, GOLD)),
 'adonai-icon-ink.svg': svg(120, 120, icon(INK, DGOLD, 0.45)),
 'adonai-icon-on-black-square.svg': svg(120, 120, f'<rect width="120" height="120" fill="{NIGHT}"/><g transform="translate(18,18) scale(0.7)">{icon(GOLD, GOLD)}</g>'),
}
for n, c in files.items():
    open(os.path.join(OUT, n), 'w').write(c)
print('ok', ww, sw)
