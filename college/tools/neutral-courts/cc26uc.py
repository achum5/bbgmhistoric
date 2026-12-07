# The 2026 State Farm Champions Classic floor (United Center, Chicago,
# Nov 10 2026), from ESPN's broadcast of Michigan State-Duke (Alex's clip):
# main-camera frames rectified on the lanes and the half-court line, the
# baseline/rim cameras for the ends. The logo is the event's own (ESPN's
# open, a flat white card); the State Farm marks are the 2025 design's (same
# marks, ESPN Events' own floor art); lettering typeset to match.
#
# As played: pinkish maple; red lanes outlined in black with black lane
# marks and a black restricted arc; red three-point lines and free-throw
# circles; black half-court line (light where it runs over the logo); a
# black border all round: far side "Where CHAMPIONS Meet" (red script, white
# block) at center, each end CHAMPIONS CLASSIC in white with a red State Farm
# panel toward the near corner (left, reading up) / far corner (right,
# reading down) and a dashed white line outside it. Logo 20.4 ft wide at
# center; State Farm (11.6 ft) and ESPN EVENTS (11 ft) marks 6.5 ft in from
# each sideline, State Farm near-left/far-right, EVENTS near-right/far-left,
# all reading from the camera side.
import sys, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/tmp/tools')
import floorkit as K
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ccw/cc-2026-uc.jpg'
LOGO = '/tmp/uc/logo26.png'
DESIGN = '/tmp/ccw/msg25-design.jpg'
MONT = '/tmp/fonts/Montserrat[wght].ttf'
SCRIPT = '/tmp/fonts/KaushanScript-Regular.ttf'
BAND = (16, 15, 18)
WOOD = (150, 188, 230)
RED = (32, 30, 214)
LINE_RED = (34, 36, 206)
BLACK = (14, 12, 12)
WHITE = (245, 245, 245)

img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = BAND
wd = K.wood(WOOD, seed=1110, var=0.05, grain=0.01)
a, b = K.P(0, 0); c, d = K.P(94, 50)
a, b, c, d = int(round(a)), int(round(b)), int(round(c)), int(round(d))
img[b:d, a:c] = wd[b:d, a:c]

def P(x, y):
    p = K.P(x, y); return int(round(p[0])), int(round(p[1]))
# lanes
for e in (0, 1):
    xa, xb = (0, 19) if e == 0 else (75, 94)
    (x0, y0), (x1, y1) = P(xa, 19), P(xb, 31)
    img[y0:y1, x0:x1] = RED
def ln(p, q, col): K.line(img, p, q, col)
K.college_arcs(img, LINE_RED)
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    bx = K.RIM if e == 0 else 94 - K.RIM
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6, a0, a1), LINE_RED)     # FT half circle
    K.polyline(img, [(x0, 19), (x0 + s * 19, 19), (x0 + s * 19, 31), (x0, 31)], BLACK)
    K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), BLACK)                 # restricted arc
    x4 = 4 if e == 0 else 90
    ln((x4, 21), (bx, 21), BLACK); ln((x4, 29), (bx, 29), BLACK)
    for y, o in ((19, -1), (31, 1)):
        p, q = K.P(x0 + s * 7, y), K.P(x0 + s * 8, y + o * 0.667)
        cv2.rectangle(img, (int(min(p[0], q[0])), int(min(p[1], q[1]))), (int(max(p[0], q[0])), int(max(p[1], q[1]))), BLACK, -1)
        for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
            ln((x0 + s * hx, y), (x0 + s * hx, y + o * 0.667), BLACK)
ln((47, 0), (47, 50), BLACK)

def paste(rgba, cx, cy, w_ft=None, h_ft=None, rot=0):
    global img
    img = K.paste_rgba(img, rgba, cx, cy, w_ft=w_ft, h_ft=h_ft, rot=rot)

def word(text, font, px, fill, var=None, track=0.0, stroke=0, stroke_fill=None):
    f = ImageFont.truetype(font, px)
    if var: f.set_variation_by_name(var)
    return K.text_rgba(text, font if not var else font, px, fill, tracking=track) if False else _word(f, text, px, fill, track)

def _word(f, text, px, fill, track):
    w = int(sum(f.getlength(ch) for ch in text) + track * px * len(text) + px)
    im = Image.new('RGBA', (w, int(px * 1.6)), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im); x = px * 0.2
    for ch in text:
        dr.text((x, px * 0.2), ch, font=f, fill=fill)
        x += f.getlength(ch) + track * px
    return im.crop(im.getbbox())

# the logo, the half-court line light over it
logo = Image.open(LOGO).convert('RGBA')
LW_FT = 20.4
paste(logo, 47, 25, w_ft=LW_FT)
lh = LW_FT * logo.height / logo.width
ov = img.copy()
K.line(ov, (47, 25 - lh / 2 + 0.2), (47, 25 + lh / 2 - 0.2), (205, 205, 205))
img = cv2.addWeighted(ov, 0.55, img, 0.45, 0)

# State Farm marks (the 2025 design's)
D = cv2.imread(DESIGN)
def design_cut(x0, y0, x1, y1, white_on_red=False):
    p = D[y0:y1, x0:x1].astype(np.float32)
    bb, gg, rr = p[..., 0], p[..., 1], p[..., 2]
    if white_on_red:
        a = np.ones(p.shape[:2], np.float32)
    else:
        tan = np.clip(np.minimum.reduce([(rr - 150) / 30, (rr - bb - 25) / 15, (110 - (rr - bb)) / 15,
                                        (rr - gg) / 6 + 0.5, (50 - (rr - gg)) / 10]), 0, 1)
        a = cv2.GaussianBlur(1 - tan, (0, 0), 0.5)
    return Image.fromarray(np.dstack([rr, gg, bb, a * 255]).clip(0, 255).astype(np.uint8), 'RGBA')
sf = design_cut(1036, 206, 1260, 260)
sf = sf.crop(sf.getbbox())
SF_W = 11.6
paste(sf, 36.3, 43.4, w_ft=SF_W)
paste(sf, 94 - 36.3, 50 - 43.4, w_ft=SF_W)

# ESPN EVENTS marks: red ESPN E, thin rule, EVENTS
def events_mark():
    px = 400
    ev = _word(ImageFont.truetype(MONT, px), 'EVENTS', px, (22, 20, 20, 255), 0.02) if False else None
    f = ImageFont.truetype(MONT, px); f.set_variation_by_name('Black')
    ev = _word(f, 'EVENTS', px, (24, 22, 22, 255), 0.04)
    H = ev.height
    eh = int(H * 0.94); ew = int(eh * 0.80)
    E = Image.new('RGBA', (ew, eh), (0, 0, 0, 0)); de = ImageDraw.Draw(E)
    # ESPN's E: a slanted red block with two slots from the right
    sh = 0.12 * eh
    de.polygon([(sh, 0), (ew, 0), (ew - sh, eh), (0, eh)], fill=(214, 30, 32, 255))
    slot = int(eh * 0.17)
    for yy in (int(eh * 0.25), int(eh * 0.58)):
        x_at = lambda y: sh * (1 - y / eh)
        de.polygon([(ew * 0.42 + x_at(yy), yy), (ew + 2, yy), (ew + 2, yy + slot), (ew * 0.42 + x_at(yy + slot), yy + slot)], fill=(0, 0, 0, 0))
    gap = int(H * 0.55)
    rule_h = int(H * 1.6); rw = max(4, int(H * 0.05))
    W = ew + gap + rw + gap + ev.width
    out = Image.new('RGBA', (W, rule_h), (0, 0, 0, 0))
    out.alpha_composite(E, (0, (rule_h - eh) // 2))
    ImageDraw.Draw(out).rectangle([ew + gap, 0, ew + gap + rw, rule_h], fill=(70, 62, 58, 255))
    out.alpha_composite(ev, (ew + gap + rw + gap, (rule_h - ev.height) // 2))
    return out
ev = events_mark()
EV_W = 11.0
paste(ev, 57.45, 43.9, w_ft=EV_W)
paste(ev, 94 - 57.45, 50 - 43.9, w_ft=EV_W)

# the far border: Where CHAMPIONS Meet
fs = ImageFont.truetype(SCRIPT, 300)
fb = ImageFont.truetype(MONT, 300); fb.set_variation_by_name('ExtraBold')
w1 = _word(fs, 'Where', 300, (214, 30, 32, 255), 0.0)
w2 = _word(fb, 'CHAMPIONS', 300, (245, 245, 245, 255), 0.02)
w3 = _word(fs, 'Meet', 300, (214, 30, 32, 255), 0.0)
capH = w2.height
def fit(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
w1 = fit(w1, int(capH * 1.6)); w3 = fit(w3, int(capH * 1.45))
g = int(capH * 0.25)
band = Image.new('RGBA', (w1.width + g + w2.width + g + w3.width, int(capH * 1.9)), (0, 0, 0, 0))
band.alpha_composite(w1, (0, band.height - w1.height - int(capH * 0.05)))
band.alpha_composite(w2, (w1.width + g, band.height - capH - int(capH * 0.2)))
band.alpha_composite(w3, (w1.width + g + w2.width + g, band.height - w3.height - int(capH * 0.08)))
paste(band, 47.1, -3.1, w_ft=19.5)

# the ends: CHAMPIONS CLASSIC in white, the red State Farm panel, dashes
fe = ImageFont.truetype(MONT, 300); fe.set_variation_by_name('ExtraBold')
cc = _word(fe, 'CHAMPIONS CLASSIC', 300, (245, 245, 245, 255), 0.03)
box = design_cut(96, 658, 141, 871, white_on_red=True)   # reads up
for e in (0, 1):
    if e == 0:
        paste(cc, -2.75, 17.85, h_ft=26.7 * 1.0 if False else None, w_ft=26.7, rot=90) if False else None
    rot = 90 if e == 0 else -90
    xc = -2.75 if e == 0 else 96.75
    ccr = cc.rotate(rot, expand=True, resample=Image.BICUBIC)
    paste(ccr, xc, 17.9 if e == 0 else 50 - 17.9, h_ft=26.7)
    bx = box if e == 0 else box.rotate(180, expand=True)
    paste(bx, xc, 38.85 if e == 0 else 50 - 38.85, h_ft=12.9)
    xd = -6.6 if e == 0 else 100.6
    y = 0.5
    while y < 49.5:
        ln((xd, y), (xd, min(y + 1.67, 49.5)), WHITE)
        y += 3.33

cv2.imwrite(OUT.replace('.jpg', '-ss.png'), img)
K.finish(img, OUT)
print('wrote', OUT)
