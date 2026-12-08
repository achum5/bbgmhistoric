# The Big East tournament floor at Madison Square Garden, 2022 (its 40th year
# there): the newest one photographed whole. Measured on Alex's photos: the
# 2022 final's overhead (Villanova-Creighton, rectified on the court lines,
# 0.08 ft rms), with shapes from his close-ups of the same design family
# (the 2021 center at 1200 px: the Jeep wordmark traced from it; a lane
# mark; the SoFi mark).
#
# As played: honey maple all over, near-black lines, 22'1.75" arcs. Center:
# the official 2022 tournament logo (be22_logo.py: Alex's screenshot of it,
# unmixed into navy, red, white and the Garden's light blue; the white parts
# are wood): basketball over the New York skyline, the Garden with a red 40
# YEARS AT MSG banner, BIG (red) EAST (navy) with a red swoosh, 2022
# TOURNAMENT / PRESENTED BY and the Jeep badge on a navy disc (r 10). The
# overhead lines it up within a few inches. No center circle shows; the half
# line stops at the logo. Lanes: BIG / EAST stacked over a swoosh, black,
# tops toward the baseline. Far side: GEICO in each corner, coaching lines
# 3 ft out and in at 28/66, short ones at 38/56, an X in front of the table.
# Madison Square Garden (small caps) / CHASE and Jeep on the far half, SoFi
# and Madison Square Garden / CHASE on the near half (point-symmetric), all
# black but Chase's octagon. Ends: Hackensack Meridian Health (left), Rothman
# Orthopaedics (right). The near border is plain wood (what shows of it
# before the press row).
# Logos: BIG EAST letters + swoosh from conferences/big-east.png, Chase from
# chase.com; Jeep traced from the 2021 close-up (jeep.com refuses robots),
# SoFi's dot grid as photographed. Fonts: Barlow Condensed 500, Saira,
# Montserrat, Libre Baskerville (fonts.google.com).
import sys, math, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/tmp/tools')
import floorkit as K
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE + '/../../courts/neutral/be-2022.jpg'
ART = os.environ.get('BE22_ART', '/tmp/be/art')
LOGO = HERE + '/../../conferences/big-east.png'
SAIRA = '/tmp/fonts/Saira[wdth,wght].ttf'
BARLOW = '/tmp/be/fonts/BarlowCond-500.ttf'
SERIF = '/tmp/fonts2/LibreBaskerville.ttf'
MONT = '/tmp/fonts/Montserrat[wght].ttf'
def bgr(r, g, b): return (b, g, r)
WOOD = bgr(216, 172, 120)
LINE = bgr(30, 32, 48)
NAVY = bgr(28, 40, 96)
RED = bgr(222, 46, 56)
WHITE = (246, 246, 246)
F = K.F
hw = K.LW / 2
X = (np.arange(K.W) + 0.5) / F - K.END
Y = (np.arange(K.H) + 0.5) / F - K.SIDE
XX, YY = np.meshgrid(X, Y)

def poly_mask(polys, holes=()):
    m = np.zeros((K.H, K.W), np.uint8)
    for pts in polys:
        cv2.fillPoly(m, [K.to_px(pts)], 255, cv2.LINE_AA, shift=3)
    for pts in holes:
        cv2.fillPoly(m, [K.to_px(pts)], 0, cv2.LINE_AA, shift=3)
    return m.astype(np.float32) / 255
def fill(m, col):
    global img
    img = (img * (1 - m[..., None]) + np.array(col, np.float32) * m[..., None]).astype(np.uint8)
def rect(x0, y0, x1, y1, col):
    fill(poly_mask([[(min(x0, x1), min(y0, y1)), (max(x0, x1), min(y0, y1)), (max(x0, x1), max(y0, y1)), (min(x0, x1), max(y0, y1))]]), col)
def ln(p, q, col, w=K.LW): K.line(img, p, q, col, w)
def soft(m, s=0.6): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)

img = K.wood(WOOD, seed=2022, var=0.035, grain=0.022)

def paste(rgba, cx, cy, w_ft=None, h_ft=None, rot=0):
    global img
    img = K.paste_rgba(img, rgba, cx, cy, w_ft=w_ft, h_ft=h_ft, rot=rot)
def font(path, axes=None, size=400):
    f = ImageFont.truetype(path, size)
    if axes: f.set_variation_by_axes(axes)
    return f
def render(text, f, tr_px=0, fill=(255, 255, 255, 255)):
    W = int(sum(f.getlength(ch) for ch in text) + max(0, tr_px) * len(text) + 400)
    im = Image.new('RGBA', (W, int(f.size * 1.8)), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); x = 100
    for ch in text:
        dr.text((x, 60), ch, font=f, fill=fill); x += f.getlength(ch) + tr_px
    return im
def word(text, f, length_ft, h_ft, fill=(255, 255, 255, 255), shear=0.0, caps=True):
    """Text squeezed or stretched into length_ft x h_ft (caps: cap top to
    baseline; else the ink box)."""
    im = render(text, f, 0, fill)
    if caps:
        bb = f.getbbox('H'); a = np.array(im)[..., 3]; xs = np.nonzero(a.max(0) > 0)[0]
        im = im.crop((xs.min(), 60 + bb[1], xs.max() + 1, 60 + bb[3]))
    else:
        im = im.crop(im.getbbox())
    if shear:
        sh = int(abs(shear) * im.height) + 2
        im2 = Image.new('RGBA', (im.width + sh, im.height), (0, 0, 0, 0)); im2.alpha_composite(im, (sh if shear > 0 else 0, 0))
        im = im2.transform(im2.size, Image.AFFINE, (1, shear, -shear * im.height if shear > 0 else 0, 0, 1, 0), Image.BICUBIC)
        im = im.crop(im.getbbox())
    px = 125
    return im.resize((max(1, round(length_ft * px)), max(1, round(h_ft * px))), Image.LANCZOS)
def place(im, x0, y0, x1, y1, rot=0):
    paste(im, (x0 + x1) / 2, (y0 + y1) / 2, w_ft=(x1 - x0) if rot % 180 == 0 else (y1 - y0), rot=rot)
def mask_rgba(m, col):
    a = np.zeros(m.shape + (4,), np.uint8); a[..., :3] = col[::-1]; a[..., 3] = m
    return Image.fromarray(a, 'RGBA')

# --- the center logo: the 2022 tournament logo as painted (be22_logo.py)
c22 = cv2.imread(f'{ART}/center22.png', cv2.IMREAD_UNCHANGED).astype(np.float32)
cx0, cy0 = int(round((30 + K.END) * F)), int(round((8 + K.SIDE) * F))
hh, ww = c22.shape[:2]
al = c22[..., 3:] / 255
img[cy0:cy0 + hh, cx0:cx0 + ww] = (img[cy0:cy0 + hh, cx0:cx0 + ww] * (1 - al) + c22[..., :3] * al).astype(np.uint8)
# half line stops at the logo (2022 overhead: no line or circle through it)
logo_m = np.zeros((K.H, K.W), np.uint8)
logo_m[cy0:cy0 + hh, cx0:cx0 + ww] = (al[..., 0] > 0.05).astype(np.uint8) * 255
logo_m = cv2.morphologyEx(logo_m, cv2.MORPH_CLOSE, np.ones((61, 61), np.uint8))
logo_m = cv2.dilate(logo_m, np.ones((13, 13), np.uint8))
lines = np.zeros((K.H, K.W), np.uint8)
cv2.polylines(lines, [K.to_px([(47, -1), (47, 51)])], False, 255, max(1, int(round(K.LW * F))), cv2.LINE_AA, shift=3)
fill(lines.astype(np.float32) / 255 * (logo_m == 0), LINE)

# --- lines (dark)
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    ln((x0, 19 + hw), (x0 + s * (19 - hw), 19 + hw), LINE)
    ln((x0, 31 - hw), (x0 + s * (19 - hw), 31 - hw), LINE)
    ln((x0 + s * (19 - hw), 19), (x0 + s * (19 - hw), 31), LINE)
    for y, o in ((19, -1), (31, 1)):
        rect(x0 + s * 7, y, x0 + s * 8, y + o * 0.667, LINE)
        for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
            rect(x0 + s * hx, y, x0 + s * (hx + 2 / 12), y + o * 0.667, LINE)
    bx = K.RIM if e == 0 else 94 - K.RIM
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), LINE)
    x4 = 4 if e == 0 else 90
    ln((x4, 21), (bx, 21), LINE); ln((x4, 29), (bx, 29), LINE)
    K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6 - hw, a0, a1), LINE)
    K.polyline(img, K.three(e), LINE)
K.polyline(img, [(hw, hw), (94 - hw, hw), (94 - hw, 50 - hw), (hw, 50 - hw)], LINE, closed=True)
for x in (28, 66):
    ln((x, -3.0), (x, 3.0), LINE)
for x in (38, 56):
    ln((x, -2.1), (x, 0), LINE)
for sg in (-1, 1):
    ln((47 - 0.35, -1.0 - 0.35 * sg), (47 + 0.35, -1.0 + 0.35 * sg), LINE, w=0.12)

# --- lanes: BIG / EAST stacked over the swoosh, black like the lines, tops toward the baseline.
# Laid out from the 2022 overhead at 60 px/ft: BIG 5.67 x 1.33 ft, EAST 8 x 1.25,
# swoosh 7.9 ft long; mark 8.83 x 4 ft, from 14 to 18 ft off the baseline.
L = cv2.imread(LOGO, cv2.IMREAD_UNCHANGED)
L = cv2.resize(L, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)
la = L[..., 3].astype(np.float32)
rr, bb_ = L[..., 2].astype(int), L[..., 0].astype(int)
lt = la.copy(); lt[54 * 4:] = 0
sw = la.copy(); sw[:54 * 4] = 0; sw[80 * 4:] = 0; sw = np.where(rr > bb_, sw, 0)
big = np.where(rr > bb_, lt, 0).astype(np.uint8); east = np.where(rr <= bb_, lt, 0).astype(np.uint8)
def crop_m(m):
    ys, xs = np.nonzero(m > 40); return m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
big, east, sw = crop_m(big), crop_m(east), crop_m(sw.astype(np.uint8))
def lane_mark():
    S = 4  # canvas px per overhead px (240 px/ft)
    im = Image.new('RGBA', (530 * S, 240 * S), (0, 0, 0, 0))
    def put(m, x0, y0, w, h):
        a = Image.fromarray(m).resize((w * S, h * S), Image.LANCZOS)
        col = Image.new('RGBA', a.size, LINE[::-1] + (255,)); col.putalpha(a)
        im.alpha_composite(col, (x0 * S, y0 * S))
    put(big, 105, 0, 340, 80)
    put(east, 50, 100, 480, 75)
    put(sw, 0, 195, 475, 40)
    return im.crop(im.getbbox())
lm_ = lane_mark()
paste(lm_, 16.0, 25.0, w_ft=8.83, rot=90)
paste(lm_, 78.0, 25.0, w_ft=8.83, rot=-90)

# --- sponsor marks
geico = word('GEICO', font(SAIRA, [900, 112], 400), 10.6, 1.45, fill=LINE[::-1] + (255,), shear=0.0)
for x0 in (8.5, 74.9):
    place(geico, x0, -2.3, x0 + 10.6, -0.85)
def small_caps(text, path, big_ft, small_ft, length_ft, col):
    """Each word's first letter big_ft tall, the rest small_ft, on one
    baseline, letter-spaced out to length_ft."""
    S = 100  # px per ft
    probe = ImageFont.truetype(path, 400); bb = probe.getbbox('H'); cap = (bb[3] - bb[1]) / 400
    fb = ImageFont.truetype(path, round(big_ft * S / cap)); fs = ImageFont.truetype(path, round(small_ft * S / cap))
    glyphs = []
    for w_ in text.split(' '):
        for i, ch in enumerate(w_):
            glyphs.append((ch, fb if i == 0 else fs))
        glyphs.append((' ', fs))
    glyphs.pop()
    ink = sum(f.getlength(ch) for ch, f in glyphs)
    tr = (length_ft * S - ink) / (len(glyphs) - 1)
    im = Image.new('RGBA', (round(length_ft * S) + 200, round(big_ft * S * 2) + 100), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); x = 100; base = round(big_ft * S * 1.6)
    for ch, f in glyphs:
        d.text((x, base), ch, font=f, fill=col[::-1] + (255,), anchor='ls'); x += f.getlength(ch) + tr
    return im.crop(im.getbbox())
def msg_block(cx, y0):
    # small caps, 16.9 ft, caps 1.67 / 1.39 ft; CHASE 8.3 ft wide 2.72 ft lower; no rule
    t = small_caps('MADISON SQUARE GARDEN', BARLOW, 1.67, 1.39, 16.9, LINE)
    place(t, cx - 8.45, y0, cx + 8.45, y0 + 1.67 * t.width / t.width)
    ch = Image.open(f'{ART}/chase.png').convert('RGBA'); ch = ch.crop(ch.getbbox())
    a = np.array(ch); dark = a[..., 2] < 80; a[dark, :3] = LINE[::-1]; ch = Image.fromarray(a, 'RGBA')
    place(ch, cx - 4.15, y0 + 2.72, cx + 4.15, y0 + 2.72 + 8.3 * ch.height / ch.width)
msg_block(33.4, 6.0)
msg_block(60.65, 40.08)
jeep_far = (cv2.GaussianBlur(cv2.imread(f'{ART}/jeep_mask.png', 0).astype(np.float32), (0, 0), 9) > 127).astype(np.uint8) * 255
place(mask_rgba(cv2.GaussianBlur(jeep_far, (0, 0), 1.5), LINE), 56.3, 6.2, 64.8, 9.7)
sofi = word('SoFi', font(MONT, [600], 400), 6.3, 2.2, fill=LINE[::-1] + (255,), caps=False)
place(sofi, 28.1, 40.9, 34.4, 43.1)
for i in range(3):
    for j in range(3):
        cx, cy = 35.6 + j * 0.95, 41.1 + i * 0.95
        if i == j:
            K.circle(img, (cx, cy), 0.36, LINE, w=0.09)
        else:
            fill(soft(np.hypot(XX - cx, YY - cy) <= 0.4), LINE)
# ends: Hackensack Meridian Health (left), Rothman Orthopaedics (right)
sfnt = font(SERIF, None, 300)
h1 = word('Hackensack', sfnt, 7.4, 1.0, fill=LINE[::-1] + (255,), caps=False)
h2 = word('Meridian Health', sfnt, 10.0, 1.0, fill=LINE[::-1] + (255,), caps=False)
paste(h1, -3.05, 23.1, w_ft=7.4, rot=90)
paste(h2, -1.75, 24.4, w_ft=10.0, rot=90)
for k, (dx, dy) in enumerate([(0, 0), (0.45, 0.3), (-0.45, 0.3), (0, 0.6), (0.45, 0.9), (-0.45, 0.9), (0, 1.2), (0.9, 0.6), (-0.9, 0.6)]):
    col = (bgr(84, 110, 190), bgr(120, 90, 170), bgr(40, 60, 130))[k % 3]
    fill(soft(np.hypot(XX - (-2.4 + dx), YY - (29.6 + dy)) <= 0.18), col)
r1 = word('ROTHMAN', sfnt, 8.2, 1.05, fill=LINE[::-1] + (255,))
r2 = word('ORTHOPAEDICS', sfnt, 8.2, 0.45, fill=LINE[::-1] + (255,))
paste(r1, 100.2, 26.7, w_ft=8.2, rot=-90)
paste(r2, 99.25, 26.7, w_ft=8.2, rot=-90)
K.circle(img, (99.6, 20.6), 1.2, LINE, w=0.16)
K.circle(img, (99.6, 20.6), 0.9, LINE, w=0.06)
fill(soft(np.hypot(XX - 99.6, YY - 20.6) <= 0.6), LINE)

small = K.finish(img, OUT)
print(OUT, small.shape)
