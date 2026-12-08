# The network marks on the ESPN family's lead-in bars (espn_leadin.py) and
# on SEC Network's and ACC Network's score bugs (espn_family.py).
#   espn-li-mark.png: ESPN's "ESPN / COLLEGE / BASKETBALL" lockup with its
#     red half ball, drawn again over the Baylor-Texas frame (refs/
#     espn-matchup-avg.png, the mark 126 x 98 frame px at (626, 630)): the
#     ESPN wordmark (Wikimedia Commons), the words in Saira Black (wdth 68,
#     60) stretched to the frame's width, a dark keyline and shadow, the
#     ball a disc with its seams cut in.
#   secn-li-mark.png, accn-li-mark.png: the networks' logos (Wikimedia
#     Commons) in their own colors, as SEC Network's bar has its own
#     (Alex's William & Mary at Ole Miss frame).
#   secn-bug-mark.png, accn-bug-mark.png: the same in white, as under the
#     clock on SEC Network's bug (Alex's Chicago State at Texas frames).
# Each lead-in mark on one canvas: 300 x 210 bar units (2 to a frame px)
# from (898, 62) of the titled bar - the middle between the panels, down to
# the strip, where it rises from - drawn 1.5 to a unit.
# Sources (project files college/lead-in/espn-family/src/): ESPN_wordmark.svg,
# SEC_Network_(2024).svg, ACC_Network_ESPN_logo.svg, Saira[wdth,wght].ttf.
#   python3 espn_leadin_marks.py <src dir>
import io, os, re, sys
import cairosvg
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
SRC = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SAIRA = os.path.join(SRC, 'Saira[wdth,wght].ttf')
# The canvas, bar units; frame px are 2 of them from (164, 599).
CX, CY, CW, CH = 898, 62, 300, 210
PX = 1.5
u = lambda x: (x - 164) * 2 - CX
v = lambda y: (y - 599) * 2 - CY

def textpath(axes, text, x, base, cap, width):
    f = instantiateVariableFont(TTFont(SAIRA), axes, inplace=False)
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); hmtx = f['hmtx']
    bp = BoundsPen(gs); gs['H'].draw(bp); s = cap / bp.bounds[3]
    pen = 0; at = []; lo = hi = None
    for ch in text:
        g = cmap[ord(ch)]; b = BoundsPen(gs); gs[g].draw(b)
        l, _, r, _ = b.bounds
        lo = pen + l if lo is None else min(lo, pen + l); hi = max(hi or 0, pen + r)
        at.append((pen, g)); pen += hmtx[g][0]
    sx = width / ((hi - lo) * s)
    out = []
    for p, g in at:
        sp = SVGPathPen(gs)
        gs[g].draw(TransformPen(sp, (s * sx, 0, 0, -s, x + (p - lo) * s * sx, base)))
        out.append(sp.getCommands())
    return ' '.join(out)

def png(svg, name):
    raw = cairosvg.svg2png(bytestring=svg.encode())
    im = Image.open(io.BytesIO(raw)).convert('RGBA')
    im.save(os.path.join(HERE, name), optimize=True)
    print(name, im.size, os.path.getsize(os.path.join(HERE, name)))

def canvas(body, defs=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{CW * PX:.0f}" height="{CH * PX:.0f}" '
            f'viewBox="0 0 {CW} {CH}"><defs>{defs}</defs>{body}</svg>')

def inner(svg):
    # an SVG's insides and its viewBox
    vb = [float(n) for n in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
    body = re.sub(r'^.*?<svg[^>]*>', '', svg, flags=re.S)
    body = re.sub(r'</svg>\s*$', '', body.strip())
    # (not its metadata - a signature in a namespace of its own)
    body = re.sub(r'<metadata.*?</metadata>', '', body, flags=re.S)
    return body, vb

def placed(svg, cx, cy, w):
    body, (x0, y0, vw, vh) = inner(svg)
    k = w / vw
    return f'<g transform="translate({cx - w / 2} {cy - vh * k / 2}) scale({k}) translate({-x0} {-y0})">{body}</g>', vh * k

RED = '#ee1229'
# ESPN COLLEGE BASKETBALL (frame px: the wordmark 660-718 x 636-650, COLLEGE
# 632-745 x 655-676.6, BASKETBALL 632-745 x 679-695.6, the ball 658-721 x
# 700-725).
espn = open(os.path.join(SRC, 'ESPN_wordmark.svg')).read()
wd = ' '.join(re.findall(r' d="([^"]+)"', espn))
ws = 58 * 2 / 554
col = textpath({'wght': 900, 'wdth': 68}, 'COLLEGE', u(632), v(676.6), 21.6 * 2, 113.5 * 2)
bas = textpath({'wght': 900, 'wdth': 60}, 'BASKETBALL', u(632), v(695.6), 16.6 * 2, 113.5 * 2)
bx, by, br = u(689.6), v(693.5), 32.2 * 2
top = v(700.2)
seams = [f"M {bx - br - 4} {top + 21.6} Q {bx - 12} {top + 29} {bx + 38} {top + 23.2}",
         f"M {bx - br} {top + 33.6} Q {bx - 16} {top + 44} {bx + 26} {top + 42.4}",
         f"M {bx + 26} {top - 2} Q {bx + 40} {top + 22} {bx + 6} {top + 54}",
         f"M {bx + 52} {top - 2} Q {bx + 56} {top + 24} {bx + 30} {top + 54}"]
shadow = '<filter id="sh" x="-5%" y="-5%" width="110%" height="120%"><feDropShadow dx="0" dy="1.2" stdDeviation="1" flood-color="#000" flood-opacity="0.8"/></filter>'
png(canvas(f'''<g filter="url(#sh)">
<g clip-path="url(#cut)"><circle cx="{bx}" cy="{by}" r="{br}" fill="{RED}"/>
<g clip-path="url(#disc)">{''.join(f'<path d="{d}" fill="none" stroke="#140202" stroke-width="4.6" stroke-linecap="round"/>' for d in seams)}</g></g>
<path transform="translate({u(660)} {v(636)}) scale({ws})" d="{wd}" fill="{RED}"/>
<path d="{col}" fill="#ececea" stroke="#0a0a0a" stroke-width="1" paint-order="stroke"/>
<path d="{bas}" fill="#f6f6f4" stroke="#0a0a0a" stroke-width="1" paint-order="stroke"/></g>''',
    shadow + f'<clipPath id="cut"><rect x="0" y="{top}" width="{CW}" height="{CH}"/></clipPath>'
             f'<clipPath id="disc"><circle cx="{bx}" cy="{by}" r="{br}"/></clipPath>'), 'espn-li-mark.png')

# SEC Network's and ACC Network's: in the middle of the panels (bar units 160
# down the titled bar), SEC Network's 250 wide as on its bar.
secn = open(os.path.join(SRC, 'SEC_Network_(2024).svg')).read()
accn = open(os.path.join(SRC, 'ACC_Network_ESPN_logo.svg')).read()
MID_X, MID_Y = 1048 - CX, 160 - CY
g, _ = placed(secn, MID_X, MID_Y, 250)
png(canvas(g), 'secn-li-mark.png')
g, _ = placed(accn, MID_X, MID_Y, 236)
png(canvas(g), 'accn-li-mark.png')

# White, for the score bugs: what's light in them white, the navy gone
# (SEC Network's ring, letters and box lines; all of ACC Network's).
import numpy as np
def whitened(svg, name, cut):
    body, (x0, y0, vw, vh) = inner(svg)
    k = 600 / vw
    raw = cairosvg.svg2png(bytestring=(
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="600" '
        f'height="{vh * k:.0f}" viewBox="{x0} {y0} {vw} {vh}">{body}</svg>').encode())
    a = np.asarray(Image.open(io.BytesIO(raw)).convert('RGBA')).astype(float)
    lum = (a[..., :3] / 255) @ np.array([0.299, 0.587, 0.114])
    alpha = a[..., 3] * (np.clip((lum - cut) / (0.55 - cut), 0, 1) if cut else 1)
    out = np.dstack([np.full(lum.shape, 255.0)] * 3 + [alpha]).round().astype(np.uint8)
    Image.fromarray(out).save(os.path.join(HERE, name), optimize=True)
    print(name, out.shape, os.path.getsize(os.path.join(HERE, name)))
whitened(secn, 'secn-bug-mark.png', 0.3)
whitened(accn, 'accn-bug-mark.png', 0)
