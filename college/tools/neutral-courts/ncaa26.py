# The 2026 NCAA tournament site floors on the NCAA's 2026 floor system (Alex's
# templates, 12-08: Spokane = first/second-round sites, Boston = regionals),
# each 2026 site's own colors, city and hosts from the CBS/TNT footage.
#   first/second round: black + site accent + NCAA blue bands; FIRST ROUND on the
#     ends for the first game day, SECOND ROUND for the second (floor -2.jpg)
#   regionals: black bands, city block (site color), SWEET SIXTEEN / ELITE EIGHT
# python3 ncaa26.py [ids] -> $OUT/ncaa-2026-<id>.jpg and ncaa-2026-<id>-2.jpg
# Feet: court x 0..94 (left baseline 0), y 0..50 (far sideline 0 = table side).
import os, sys, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.environ.get('TOOLS', '/tmp/tools')); sys.path.insert(0, '/tmp/ncaa')
import floorkit as K
ROOT = os.environ.get('COLLEGE', '/home/user/bbgmhistoric/college')        # School Info art
ART = os.environ.get('ART', '/mnt/project-files/college/neutral-courts/ncaa26/hosts')
OUT = os.environ.get('OUT', '/tmp/ncaa/out')
FONT = '/tmp/fonts/Saira.ttf'
MMLOGO = '/tmp/ncaa/mmlogo.png'     # mmlogo.py make()
SH = 0.18                           # lettering lean

def bgr(rgb): return (rgb[2], rgb[1], rgb[0])
BLACK = bgr((20, 20, 22)); WHITE = bgr((246, 246, 246)); LINE = bgr((22, 22, 24))
LB = bgr((4, 108, 204))             # NCAA blue as painted (TV, wood-matched)
OUTSIDE = bgr((34, 34, 36))         # arena floor past the painted floor
WOOD = bgr((217, 188, 136)); STAIN = np.array([0.70, 0.77, 0.82], np.float32)  # BGR factor, 2-pt areas
GOLD = bgr((196, 164, 112))
ACCENT = dict(green=bgr((22, 148, 85)), red=bgr((166, 42, 32)), plum=bgr((78, 44, 80)), orange=bgr((207, 95, 14)))

def poly(img, pts, c):
    cv2.fillPoly(img, [np.array([[round(K.P(x, y)[0] * 8), round(K.P(x, y)[1] * 8)] for x, y in pts], np.int32)],
                 c, cv2.LINE_AA, shift=3)
def rect(img, x0, y0, x1, y1, c): poly(img, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], c)
def sym(pts): return [(94 - x, 50 - y) for x, y in pts]

# ---- lettering ---------------------------------------------------------------
def glyphs(t, wdth=75, wght=900, sh=SH):
    f = ImageFont.truetype(FONT, 400); f.set_variation_by_axes([wght, wdth])
    g = Image.new('L', (int(330 * len(t)) + 400, 700)); ImageDraw.Draw(g).text((60, 60), t, font=f, fill=255)
    g = g.crop(g.getbbox())
    if sh:
        g = g.transform((g.width + int(sh * g.height) + 2, g.height), Image.AFFINE, (1, sh, -sh * g.height, 0, 1, 0), Image.BICUBIC)
        g = g.crop(g.getbbox())
    return g
def colored(g, c):
    r = Image.new('RGBA', g.size, (c[2], c[1], c[0], 255)); r.putalpha(g); return r
def put_box(img, g, x0, y0, x1, y1, c=WHITE, rot=0):
    """lettering g (L) fitted into a box (ft): height = box height (rot 0) or
    width = box width (rot +-90); returns img"""
    if rot == 0:
        return K.paste_rgba(img, colored(g, c), (x0 + x1) / 2, (y0 + y1) / 2, h_ft=y1 - y0)
    # turned: its cap height spans the box width
    w_len = g.width / g.height * (x1 - x0)
    return K.paste_rgba(img, colored(g, c), (x0 + x1) / 2, (y0 + y1) / 2, w_ft=w_len, rot=rot)
def word_len(g, cap): return g.width / g.height * cap

# ---- art ---------------------------------------------------------------------
def logo(name):
    p = name if os.path.isabs(name) else (os.path.join(ART, name) if os.path.exists(os.path.join(ART, name)) else os.path.join(ROOT, name))
    im = Image.open(p).convert('RGBA')
    return im.crop(im.getbbox())
def white(im):
    a = im.split()[-1]; r = Image.new('RGBA', im.size, (246, 246, 246, 255)); r.putalpha(a); return r
def outlined(im, frac=0.035):
    """a dark mark given a thin white keyline so it reads on the black band"""
    a = np.array(im.split()[-1]); k = max(3, int(max(im.size) * frac)) | 1
    big = cv2.dilate((a > 40).astype(np.uint8) * 255, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    pad = k
    base = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    wl = Image.new('RGBA', im.size, (246, 246, 246, 255)); wl.putalpha(Image.fromarray(big))
    base.alpha_composite(wl, (pad, pad)); base.alpha_composite(im, (pad, pad))
    return base
def fit_logo(img, im, cx, cy, w_max, h_max):
    s = min(w_max / im.width, h_max / im.height)
    return K.paste_rgba(img, im, cx, cy, w_ft=im.width * s)

def hosted(img, hosts, cx, y_top, w_max, logo_h, gap=0.3, cap=0.72, up=False):
    """HOSTED BY: and the host marks under it (stacked along the end), the block
    starting at y_top (or ending there when up)"""
    g = glyphs('HOSTED BY:', wdth=75, wght=800, sh=0.12)
    tw = word_len(g, cap)
    hs = []
    for h in hosts:
        im = logo(h['file'])
        if h.get('white'): im = white(im)
        if h.get('outline'): im = outlined(im)
        s = min(w_max / im.width, h.get('h', logo_h) / im.height)
        hs.append((im, im.width * s, im.height * s))
    total = cap + sum(gap + hh for _, _, hh in hs)
    y = y_top - total if up else y_top
    img = put_box(img, g, cx - tw / 2, y, cx + tw / 2, y + cap)
    y += cap
    for im, ww, hh in hs:
        y += gap
        img = K.paste_rgba(img, im, cx, y + hh / 2, w_ft=ww)
        y += hh
    return img

# ---- the court -----------------------------------------------------------------
def court(img, seed, near_ticks=True, far_tick=4.75):
    wd = K.wood(WOOD, seed=seed, var=0.045, grain=0.012)
    m = np.zeros((K.H, K.W), np.uint8); rect(m, -0.12, -0.12, 94.12, 50.12, 255)
    img[m > 127] = wd[m > 127]
    yy, xx = np.mgrid[0:K.H, 0:K.W]
    fx = (xx + 0.5) / K.F - K.END; fy = (yy + 0.5) / K.F - K.SIDE
    inside = np.zeros((K.H, K.W), bool)
    for e in (0, 1):
        t = np.zeros((K.H, K.W), np.uint8)
        cv2.fillPoly(t, [np.array([K.P(x, y) for x, y in K.three(e)], np.int32)], 1)
        x0 = 0 if e == 0 else 94; s = 1 if e == 0 else -1
        lane = (s * (fx - x0) < 19) & (fy > 19) & (fy < 31)
        semi = ((fx - (x0 + s * 19)) ** 2 + (fy - 25) ** 2 < 36) & (s * (fx - (x0 + s * 19)) >= 0)
        inside |= (t > 0) & ~lane & ~semi
    inside &= (fx > 0) & (fx < 94)
    img[inside] = np.clip(img[inside].astype(np.float32) * STAIN, 0, 255).astype(np.uint8)
    def ln(p, q, col=LINE): K.line(img, p, q, col)
    i = K.LW / 2
    K.polyline(img, [(i, i), (94 - i, i), (94 - i, 50 - i), (i, 50 - i), (i, i)], LINE)
    ln((47, 0), (47, 50))
    K.college_arcs(img, LINE)
    for e in (0, 1):
        s = 1 if e == 0 else -1; x0 = 0 if e == 0 else 94; bx = K.RIM if e == 0 else 94 - K.RIM
        K.polyline(img, [(x0, 19), (x0 + s * 19, 19), (x0 + s * 19, 31), (x0, 31)], LINE)
        a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
        K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6, a0, a1), LINE)
        K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), LINE)
        x4 = 4 if e == 0 else 90
        ln((x4, 21), (bx, 21)); ln((x4, 29), (bx, 29))
        for y, o in ((19, -1), (31, 1)):
            a, b = K.P(x0 + s * 7, y); c, d = K.P(x0 + s * 8, y + o * 0.667)
            cv2.rectangle(img, (int(min(a, c)), int(min(b, d))), (int(max(a, c)), int(max(b, d))), LINE, -1)
            for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
                ln((x0 + s * hx, y), (x0 + s * hx, y + o * 0.667))
            ln((x0, y + o * 3), (x0 + s * 0.75, y + o * 3))
        # coaching box lines, 28 ft out, from each sideline
        xc = x0 + s * 28
        ln((xc, 0), (xc, far_tick))
        if near_ticks: ln((xc, 45.25), (xc, 50))
    return img

def center(img, ring=None):
    lg = Image.open(MMLOGO).convert('RGBA')
    if ring:
        img = ring(img)
    img = K.paste_rgba(img, lg, 47.0, 24.95 if ring else 24.97, w_ft=26.0 if ring else 33.0)
    if not ring:
        for r in (4.30, 4.13):
            K.circle(img, (47, 25), r, GOLD, w=0.06)
    return img

# ---- first / second round (Spokane template) -------------------------------------
TX0, TX1, TY0, TY1 = -7.6, 101.67, -5.04, 54.98
def first_round(site, round_word, seed):
    acc = ACCENT[site['accent']]
    img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = OUTSIDE
    rect(img, TX0, TY0, TX1, TY1, LB)
    # far band: black (city) | accent | blue | black strip at the right end's outer edge
    xb = lambda y: 53.23 - 0.64 * y; xa = lambda y: 90.55 - 0.53 * y
    poly(img, [(TX0, TY0), (xb(TY0), TY0), (xb(1), 1), (TX0, 1)], BLACK)
    poly(img, [(xb(TY0), TY0), (xa(TY0), TY0), (xa(1), 1), (xb(1), 1)], acc)
    rect(img, 100.2, TY0, TX1, 1, BLACK)
    # left end: black, outer strip blue below 22.2-22.8 ft, blue band behind the lower bars
    rect(img, -6.21, TY0, 0.5, TY1, BLACK)
    poly(img, [(TX0, TY0), (-6.21, TY0), (-6.21, 22.8), (-7.0, 22.8), (TX0, 22.2)], BLACK)
    t = lambda x: 19.57 + 0.196 * (x + 0.6)
    poly(img, [(-6.21, t(-6.21)), (0.5, t(0.5)), (0.5, t(0.5) + 4.56), (-6.21, t(-6.21) + 4.56)], LB)
    for k in range(7):
        tp = lambda x: 15.55 + 1.711 * k + 0.196 * (x + 6.03)
        poly(img, [(-6.03, tp(-6.03)), (-1.69, tp(-1.69)), (-1.69, tp(-1.69) + 0.57), (-6.03, tp(-6.03) + 0.57)], WHITE)
    # near band: black | accent | blue (THE ROAD TO THE FINAL FOUR)
    xn = lambda y: 2.75 - 0.525 * (y - 50); xc = lambda y: 29.74 - 0.495 * (y - 50)
    poly(img, [(-6.21, 49), (xn(49), 49), (xn(TY1), TY1), (-6.21, TY1)], BLACK)
    poly(img, [(xn(49), 49), (xc(49), 49), (xc(TY1), TY1), (xn(TY1), TY1)], acc)
    # right end (the left end turned round, black <-> blue): outer strip black above, black band behind the upper bars
    poly(img, sym([(TX0, 22.2), (-7.0, 22.8), (-6.21, 22.8), (-6.21, TY1 + 0.1), (TX0 - 0.1, TY1 + 0.1)]), BLACK)
    poly(img, sym([(-6.21, t(-6.21)), (0.5, t(0.5)), (0.5, t(0.5) + 4.56), (-6.21, t(-6.21) + 4.56)]), BLACK)
    for k in range(7):
        tp = lambda x: 33.01 - 1.711 * k + 0.196 * (x - 95.93)
        poly(img, [(95.93, tp(95.93)), (100.28, tp(100.28)), (100.28, tp(100.28) + 0.57), (95.93, tp(95.93) + 0.57)], WHITE)
    img = court(img, seed)
    # lettering
    g = glyphs(site['city']); cap = 1.74; L = word_len(g, cap)
    cx = min(47.0, xb(-2.55) - 1.0 - L / 2)
    img = put_box(img, g, cx - L / 2, -3.42, cx + L / 2, -1.68)
    g = glyphs(round_word); L = word_len(g, 1.93)
    img = put_box(img, g, -3.62, 0.30, -1.69, 0.30 + L, rot=90)
    img = put_box(img, g, 95.93, 49.40 - L, 97.92, 49.40, rot=-90)
    img = road(img)
    img = hosted(img, site['hosts'], -3.35, 48.6, 4.6, site.get('logo_h', 2.0), up=True)
    img = hosted(img, site['hosts'], 96.87, 0.42, 4.6, site.get('logo_h', 2.0))
    img = center(img)
    return img

ROAD_BOSTON = (('THE', (31.7, 51.1, 35.49, 52.99)), ('ROAD', (35.8, 51.1, 43.69, 53.93)),
               ('TO', (44.32, 51.57, 45.27, 52.36)), ('THE', (44.16, 52.67, 45.58, 53.46)),
               ('FINAL', (46.06, 51.1, 53.94, 53.93)), ('FOUR', (55.05, 51.1, 62.62, 53.93)))
def road(img, c=WHITE, boston=False):
    """THE ROAD (to the) FINAL FOUR on the near band, as on the template"""
    if boston:
        for t, box in ROAD_BOSTON:
            g = glyphs(t); x0, y0, x1, y1 = box; L = word_len(g, y1 - y0)
            img = put_box(img, g, (x0 + x1) / 2 - L / 2, y0, (x0 + x1) / 2 + L / 2, y1, c)
        poly(img, [(31.23, 53.93), (34.6, 53.93), (35.02, 53.46), (31.65, 53.46)], WHITE)
        return img
    for t, box in (('THE', (33.06, 51.14, 36.26, 52.70)), ('ROAD', (36.80, 51.20, 44.04, 53.60)),
                   ('TO', (44.71, 51.50, 45.67, 52.22)), ('THE', (44.53, 52.52, 46.04, 53.18)),
                   ('FINAL', (46.40, 51.20, 53.64, 53.60)), ('FOUR', (54.66, 51.20, 61.72, 53.60))):
        g = glyphs(t)
        x0, y0, x1, y1 = box
        L = word_len(g, y1 - y0)
        img = put_box(img, g, (x0 + x1) / 2 - L / 2, y0, (x0 + x1) / 2 + L / 2, y1, c)
    # the bar under THE (leaning like the letters)
    y0, y1 = 53.30, 53.66
    poly(img, [(32.58, y1), (35.60, y1), (36.02, y0), (33.0, y0)], c)
    return img


# ---- regionals (Boston template) --------------------------------------------------
RBLUE = bgr((12, 92, 165))          # regional blue: corner panels, slashes, end brackets, ring
RGRAY = bgr((200, 204, 206))        # light gray panels
RIM = bgr((214, 220, 224)); DASH = bgr((128, 128, 128)); TAN = bgr((200, 168, 120)); ENDTXT = bgr((228, 230, 232))
BX0, BX1, BY0, BY1 = -12.3, 106.3, -5.05, 55.05
def slashes(img, xs, yb, yt, w, lean, c):
    """parallelograms: bottom edge at yb from x to x+w, top at yt shifted by lean"""
    for x in xs:
        poly(img, [(x, yb), (x + w, yb), (x + w + lean, yt), (x + lean, yt)], c)
def regional(site, round_word, seed):
    img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = OUTSIDE
    rect(img, BX0, BY0, BX1, BY1, BLACK)
    # far corners: blue panel + white slashes (left), gray panel + blue slashes (right); near corners the same turned round
    far_l = [(BX0, BY0 - 0.1), (21.9, BY0 - 0.1), (21.45, -2.54), (-9.54, -2.54), (BX0, -1.0)]
    far_r = [(72.75, BY0 - 0.1), (BX1, BY0 - 0.1), (BX1, -2.51), (72.26, -2.51)]
    ws = [6.94 + 2.18 * k for k in range(6)]; bs = [74.95 + 2.2 * k for k in range(6)]
    for pts, c in ((far_l, RBLUE), (far_r, RGRAY)):
        poly(img, pts, c); poly(img, sym(pts), c)
    for xs, c, w in ((ws, WHITE, 0.79), (bs, RBLUE, 0.70)):
        for x in xs:
            q = [(x, -1.94), (x + w, -1.94), (x + w + 0.56, BY0 - 0.1), (x + 0.56, BY0 - 0.1)]
            poly(img, q, c); poly(img, sym(q), c)
    # city block (far, under the table) and the near block
    blk, txt = site['block'], site['text']
    poly(img, [(33.57, BY0 - 0.1), (61.92, BY0 - 0.1), (61.13, 0.3), (32.83, 0.3)], blk)
    poly(img, [(27.4, 49.7), (67.24, 49.7), (66.4, BY1 + 0.1), (26.75, BY1 + 0.1)], blk)
    # ends: white bars at the outer edge, dashed line, bracket lines (right end = left turned round)
    for k in range(6):
        t0 = -1.1 + 4.17 * k
        q = [(BX0 - 0.2, t0 - 0.03), (-8.83, t0 + 0.70), (-8.83, t0 + 2.04), (BX0 - 0.2, t0 + 1.31)]
        poly(img, q, WHITE); poly(img, sym(q), WHITE)
    for k in range(11):
        y0 = -1.14 + 4.96 * k
        q = [(-6.01, y0), (-5.85, y0), (-5.85, y0 + 2.56), (-6.01, y0 + 2.56)]
        poly(img, q, DASH); poly(img, sym(q), DASH)
    A = [(BX0 - 0.3, 27.25), (-10.4, 27.5), (-10.4, 37.1), (-7.4, 37.7), (-7.4, 28.0), (-5.2, 28.45),
         (-5.2, 40.4), (-7.8, 39.85), (-7.8, 51.2), (BX0 - 0.3, 49.95)]
    B = [(BX0 - 0.3, 38.85), (-10.0, 39.3), (-10.0, 48.5), (BX0 - 0.3, 47.95)]
    for p in (A, B):
        K.polyline(img, p, RBLUE, w=0.45); K.polyline(img, sym(p), RBLUE, w=0.45)
    # template's marks: tan lines out of the court corners and the 28-ft lines into the band,
    # the 38-ft marks in the city block
    for x in (0.05, 28, 66, 93.95):
        K.line(img, (x, -3.25), (x, 0), TAN, w=0.14)
    for x in (37.93, 56.07):
        K.line(img, (x, -2.2), (x, -0.3), txt, w=0.14)
    img = court(img, seed, near_ticks=False, far_tick=2.75)
    # lettering
    g = glyphs(site['city']); cap = 2.2; L = word_len(g, cap)
    img = put_box(img, g, 47.2 - L / 2, -3.62, 47.2 + L / 2, -1.42, txt)
    g = glyphs(round_word); L = word_len(g, 2.37)
    img = put_box(img, g, -4.26, 0.0, -1.89, L, ENDTXT, rot=90)
    img = put_box(img, g, 95.74, 50.0 - L, 98.11, 50.0, ENDTXT, rot=-90)
    img = road(img, txt, boston=True)
    img = hosted(img, site['hosts'], -3.0, 46.54, 3.8, site.get('logo_h', 2.2), cap=0.63)
    img = hosted(img, site['hosts'], 97.0, 0.3, 3.8, site.get('logo_h', 2.2), cap=0.63)
    img = center(img, ring=ring)
    return img

def ring(img, cx=47.0, cy=24.95):
    """the regional ring: light rim, black, blue band (SWEET 16 / ELITE 8), black, gold line"""
    def disc(r, c):
        pts = K.poly_arc(cx, cy, r, 0, 2 * math.pi, 720); poly(img, pts, c)
    disc(9.5, RIM); disc(9.2, BLACK); disc(8.3, RBLUE)
    # thin black split through the band, except under the lettering
    for a0, a1 in ((-90 + 54, 90 - 36), (90 + 36, 270 - 54)):
        K.polyline(img, K.poly_arc(cx, cy, 7.3, math.radians(a0), math.radians(a1), 300), BLACK, w=0.17)
    disc(6.35, BLACK)
    K.circle(img, (cx, cy), 5.9, GOLD, w=0.12)
    img = arc_text(img, 'SWEET 16', cx, cy, 7.32, 1.15, top=True)
    img = arc_text(img, 'ELITE 8', cx, cy, 7.32, 1.15, top=False)
    return img

def arc_text(img, t, cx, cy, r, cap, top=True):
    f = ImageFont.truetype(FONT, 400); f.set_variation_by_axes([900, 75])
    asc = f.getbbox('H')
    chars = list(t) + ['®']
    sizes = [cap] * len(t) + [cap * 0.38]
    # advances in ft
    adv = [f.getlength(ch) / (asc[3] - asc[1]) * s for ch, s in zip(chars, sizes)]
    total = sum(adv[:-1]) + adv[-1]
    s = -total / 2
    for ch, sz, a in zip(chars, sizes, adv):
        mid = s + a / 2; s += a
        if ch == ' ':
            continue
        g = Image.new('L', (700, 700)); ImageDraw.Draw(g).text((150, 100), ch, font=f, fill=255)
        g = g.crop((150 + f.getbbox(ch)[0] - 4, 100 + asc[1] - 4, 150 + f.getbbox(ch)[2] + 4, 100 + asc[3] + 4))
        g = g.transform((g.width + int(SH * g.height) + 2, g.height), Image.AFFINE, (1, SH, -SH * g.height, 0, 1, 0), Image.BICUBIC)
        w_ft = g.width * sz / (asc[3] - asc[1])
        rr = r if ch != '®' else r + (cap * 0.31 if top else -cap * 0.31)
        if top:
            th = -90 + math.degrees(mid / r); rot = -(th + 90)
        else:
            th = 90 - math.degrees(mid / r); rot = 90 - th
        x = cx + rr * math.cos(math.radians(th)); y = cy + rr * math.sin(math.radians(th))
        img = K.paste_rgba(img, colored(g, WHITE), x, y, w_ft=w_ft, rot=rot)
    return img

FIRST = {
    'keybank': dict(city='BUFFALO', accent='red', logo_h=1.75,
                    hosts=[dict(file='maac-2026.png'), dict(file='logos/canisius.png'), dict(file='logos/niagara.png')]),
    'bonsecours': dict(city='GREENVILLE', accent='green', logo_h=1.4,
                       hosts=[dict(file='logos/furman.png', h=1.5), dict(file='conferences/socon.png', white=True, h=1.25)]),
    'paycom': dict(city='OKLAHOMA CITY', accent='orange', hosts=[dict(file='conferences/big-12.png')]),
    'moda': dict(city='PORTLAND', accent='plum', hosts=[dict(file='logos/oregon-state.png')]),
    'benchmark': dict(city='TAMPA', accent='green', hosts=[dict(file='logos/south-florida.png')]),
    'xfinitymobile': dict(city='PHILADELPHIA', accent='red', hosts=[dict(file='st-joes-script.png', white=True, h=1.6)]),
    'viejas': dict(city='SAN DIEGO', accent='plum', hosts=[dict(file='logos/san-diego-state.png')]),
    'enterprise': dict(city='ST. LOUIS', accent='orange', hosts=[dict(file='conferences/mvc.png')]),
}

REG = {
    'capitalone': dict(city='WASHINGTON DC', block=bgr((18, 87, 181)), text=WHITE, hosts=[dict(file='logos/georgetown.png')]),
    'toyota': dict(city='HOUSTON', block=bgr((25, 58, 146)), text=WHITE, hosts=[dict(file='logos/rice.png', outline=True)]),
    'sap': dict(city='SAN JOSE', block=bgr((208, 208, 204)), text=BLACK, hosts=[dict(file='logos/san-jose-state.png')]),
    'unitedcenter': dict(city='CHICAGO', block=bgr((208, 208, 204)), text=BLACK, hosts=[dict(file='conferences/big-ten.png', outline=True)]),
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[1:] or list(FIRST) + list(REG)
    for i, k in enumerate(only):
        if k in FIRST:
            for day, w in ((1, 'FIRST ROUND'), (2, 'SECOND ROUND')):
                img = first_round(FIRST[k], w, 40 + i)
                K.finish(img, os.path.join(OUT, 'ncaa-2026-%s%s.jpg' % (k, '' if day == 1 else '-2')))
        if k in REG:
            for day, w in ((1, 'SWEET SIXTEEN'), (2, 'ELITE EIGHT')):
                img = regional(REG[k], w, 60 + i)
                K.finish(img, os.path.join(OUT, 'ncaa-2026-%s%s.jpg' % (k, '' if day == 1 else '-2')))
        print(k)
