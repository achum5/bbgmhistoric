# The 2026 Big Ten men's tournament floor (United Center, Chicago).
# Measured on Alex's frames of the 2026 final (Purdue-Michigan, CBS: b1g-1
# wide center, b1g-2 right half, b1g-3 left half), each rectified on the
# court lines (homography + radial distortion, 0.03-0.06 ft rms), plus a
# 2026 UCLA-Michigan State baseline photo (colors, center pieces up close).
#
# As played: maple, the three-point areas whitewashed except the lane and
# the free-throw half circle (natural wood); white lines. Lanes black, a
# Chicago flag in black and gray: two gray stripes (1.2 ft) and four gray
# six-pointed stars 1.7/4.8/7.9/11.0 ft from the baseline, the B1G logo
# (white B, blue 1G, 3.35 ft) 15.7 ft out, tops toward the baseline.
# Center (TIAA's): the TIAA logo over the B1G logo (14.4 ft), a pair of
# Chicago flags each side, MEN'S BASKETBALL TOURNAMENT, two blue truss
# bridges either side of a gray 2026 disc, CHICAGO arched below. DISCOVER
# twice (turned the same way, point-symmetric). Ends black, BIG TEN
# CONFERENCE (cap 2.4 ft, tops outward) between two little flag marks
# (blue bars, red stars). Far side: black with a white TIAA in each corner,
# a white panel in front of the table (29.7-64.3) with two blue blocks and
# "Chicago" in red script; white ticks at 0/28/66/94.
# The near border is behind the press row in every picture: the bit that
# shows is white with marks too small to read, so it is drawn plain white.
# Under the scorer's table (y < -5, x 32.5-61.5) the floor is hidden in the
# game. Logos: TIAA and Discover from their own sites (tiaa.org,
# discover.com), B1G from conferences/big-ten.png.
import sys, math, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/tmp/tools')
import floorkit as K
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE + '/../../courts/neutral/b1g-2026.jpg'
ART = os.environ.get('B1G26_ART', '/tmp/b1g/art')
LOGO = HERE + '/../../conferences/big-ten.png'
SAIRA = '/tmp/fonts/Saira[wdth,wght].ttf'
SCRIPT = '/tmp/fonts2/Yellowtail.ttf'
def bgr(r, g, b): return (b, g, r)
WOOD = bgr(214, 172, 124)
WASH = bgr(232, 214, 198)
BLACK = bgr(22, 22, 25)
GRAY = bgr(76, 78, 88)
WHITE = (245, 245, 245)
BLUE = bgr(45, 136, 214)
LBLUE = bgr(43, 150, 228)
RED = bgr(196, 38, 64)
ORANGE = bgr(206, 86, 50)
INK = bgr(30, 22, 22)
DISC = bgr(198, 193, 198)
DISC2 = bgr(172, 167, 175)
FLAGB = bgr(70, 140, 200)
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
    fill(poly_mask([[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]]), col)
def ln(p, q, col, w=K.LW): K.line(img, p, q, col, w)
def star_pts(cx, cy, r, n=6, inner=0.5, a0=-math.pi / 2):
    pts = []
    for i in range(2 * n):
        rr = r if i % 2 == 0 else r * inner
        a = a0 + i * math.pi / n
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts

# --- base: black border, wood court with the whitewash
img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = BLACK
wd = K.wood(WOOD, seed=2026, var=0.03, grain=0.02).astype(np.float32)
three_area, holes = [], []
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    three_area.append(K.three(e))
    holes.append([(x0, 19), (x0 + s * 19, 19), (x0 + s * 19, 31), (x0, 31)])
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    holes.append(K.poly_arc(x0 + s * 19, 25, 6, a0, a1))
m3 = poly_mask(three_area, holes)
ratio = np.array(WASH, np.float32) / np.array(WOOD, np.float32)
wd = wd * (1 + m3[..., None] * (ratio[None, None, :] - 1))
(a, b), (c, d) = [tuple(int(round(v)) for v in K.P(*p)) for p in ((0, 0), (94, 50))]
img[b:d, a:c] = np.clip(wd[b:d, a:c], 0, 255).astype(np.uint8)
rect(0, 50, 94, 58.5, WHITE)                                              # near border

# --- art helpers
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
def cap_px(f): bb = f.getbbox('H'); return bb[3] - bb[1], bb[1]
def word(text, f, cap_ft, length_ft=None, fill=(255, 255, 255, 255), shear=0.0):
    """Caps cropped from cap top to baseline: (image, ft per px)."""
    capH, top = cap_px(f)
    def crop(im):
        a = np.array(im)[..., 3]; xs = np.nonzero(a.max(0) > 0)[0]
        return im.crop((xs.min(), 60 + top, xs.max() + 1, 60 + top + capH))
    im = crop(render(text, f, 0, fill))
    if length_ft is not None:
        target = length_ft / cap_ft * capH
        tr = (target - im.width) / (len(text) - 1)
        im = crop(render(text, f, tr, fill))
    if shear:
        sh = int(abs(shear) * im.height) + 2
        im2 = Image.new('RGBA', (im.width + sh, im.height), (0, 0, 0, 0)); im2.alpha_composite(im, (0, 0))
        im = im2.transform(im2.size, Image.AFFINE, (1, shear, -shear * im.height if shear > 0 else 0, 0, 1, 0), Image.BICUBIC)
        im = im.crop(im.getbbox())
    return im, cap_ft / capH
def tint(rgba, col):
    a = np.array(rgba); a[..., :3] = col[::-1]; return Image.fromarray(a, 'RGBA')
def svg_png(name):
    im = Image.open(f'{ART}/{name}.png').convert('RGBA'); return im.crop(im.getbbox())
def paste_quad(rgba, quad):
    """rgba (PIL) mapped onto the court quad [(x,y) TL, TR, BR, BL] (ft)."""
    global img
    a = np.array(rgba).astype(np.float32)
    h, w = a.shape[:2]
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    dst = np.float32([K.P(x, y) for x, y in quad])
    M = cv2.getPerspectiveTransform(src, dst)
    warped = cv2.warpPerspective(a, M, (K.W, K.H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    al = warped[..., 3:] / 255
    img = (img * (1 - al) + warped[..., [2, 1, 0]] * al).astype(np.uint8)

saira = font(SAIRA, [900, 100])
saira_w = font(SAIRA, [760, 125])
saira_c = font(SAIRA, [860, 115])

# --- lanes: black Chicago flag (gray stripes and stars), B1G
L = Image.open(LOGO).convert('RGBA')
L = L.resize((L.width * 6, L.height * 6), Image.LANCZOS)
La = np.array(L)
La[..., 3] = np.where(La[..., 3] > 128, 255, 0)
isB = La[..., :3].max(-1) < 90
def b1g(bcol, gcol):
    a = La.copy()
    a[isB, :3] = bcol[::-1]; a[~isB, :3] = gcol[::-1]
    return Image.fromarray(a, 'RGBA')
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    rect(min(x0, x0 + s * 19), 19, max(x0, x0 + s * 19), 31, BLACK)
    for ya, yb in ((21.3, 22.5), (27.5, 28.7)):
        rect(min(x0, x0 + s * 19), ya, max(x0, x0 + s * 19), yb, GRAY)
    for dx in (1.7, 4.8, 7.9, 11.0):
        fill(poly_mask([star_pts(x0 + s * dx, 25, 1.15, inner=0.52, a0=0)]), GRAY)
    paste(b1g(WHITE, LBLUE), x0 + s * 15.7, 25, h_ft=None, w_ft=8.77, rot=90 if e == 0 else -90)

# --- lines (white)
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    ln((x0, 19 + hw), (x0 + s * (19 - hw), 19 + hw), WHITE)
    ln((x0, 31 - hw), (x0 + s * (19 - hw), 31 - hw), WHITE)
    ln((x0 + s * (19 - hw), 19), (x0 + s * (19 - hw), 31), WHITE)
    for y, o in ((19, -1), (31, 1)):
        rect(min(x0 + s * 7, x0 + s * 8), min(y, y + o * 0.667), max(x0 + s * 7, x0 + s * 8), max(y, y + o * 0.667), WHITE)
        for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
            rect(min(x0 + s * hx, x0 + s * (hx + 2 / 12)), min(y, y + o * 0.667), max(x0 + s * hx, x0 + s * (hx + 2 / 12)), max(y, y + o * 0.667), WHITE)
    bx = K.RIM if e == 0 else 94 - K.RIM
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), WHITE)
    x4 = 4 if e == 0 else 90
    ln((x4, 21), (bx, 21), WHITE); ln((x4, 29), (bx, 29), WHITE)
    K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6 - hw, a0, a1), WHITE)
    K.polyline(img, K.three(e), WHITE)
ln((47, 0), (47, 50), WHITE)
K.circle(img, (47, 25), 6 - hw, WHITE)
K.polyline(img, [(0, hw), (94, hw), (94 - hw, 0), (94 - hw, 50), (94, 50 - hw), (0, 50 - hw), (hw, 50), (hw, 0)], WHITE, closed=True)

# --- far side: white panel, blue blocks, Chicago script, TIAA corners, ticks
rect(29.7, -4.6, 64.3, 0, WHITE)
for sg in (-1, 1):
    xa, xb = 47 + sg * 8.07, 47 + sg * 12.43
    rect(min(xa, xb), -4.54, max(xa, xb), -0.26, BLUE)
    xa, xb = 47 + sg * 8.68, 47 + sg * 9.07
    rect(min(xa, xb), -2.25, max(xa, xb), -0.26, WHITE)
scr = font(SCRIPT, None, 600)
im = render('Chicago', scr, 0, (RED[2], RED[1], RED[0], 255)); im = im.crop(im.getbbox())
paste(im, 46.9, -2.28, w_ft=9.2)
for sg in (-1, 1):
    ln((47 - 0.3, -0.75 - 0.3 * sg), (47 + 0.3, -0.75 + 0.3 * sg), INK, w=0.1)
for x in (0, 28, 66, 94):
    ln((x, -hw), (x, -3.5), WHITE, w=0.17)
tiaa = svg_png('tiaa')
ta = np.array(tiaa); navy = (ta[..., 2].astype(int) < 120) & (ta[..., 0].astype(int) < 40)
ta[navy, :3] = 255
tiaa_w = Image.fromarray(ta, 'RGBA')
for cx in (5.5, 88.5):
    paste(tiaa_w, cx, -2.0, w_ft=9.4)

# --- ends: BIG TEN CONFERENCE between two flag marks, tops outward
bt, fpp = word('BIG TEN CONFERENCE', saira, 2.4, 31.75)
def flag_mark():
    w, h = 400, 290                                    # 3.2 x 2.32 ft at 125 px/ft
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 62), fill=FLAGB[::-1] + (255,))
    d.rectangle((0, h - 62, w, h), fill=FLAGB[::-1] + (255,))
    for cx in (w / 2 - 75, w / 2 + 75):
        pts = [((cx + 38 * (1 if i % 2 == 0 else 0.48) * math.cos(-math.pi / 2 + i * math.pi / 6)),
                (h / 2 + 38 * (1 if i % 2 == 0 else 0.48) * math.sin(-math.pi / 2 + i * math.pi / 6))) for i in range(12)]
        d.polygon(pts, fill=RED[::-1] + (255,))
    return im
fm = flag_mark()
for e in (0, 1):
    cx = 96.9 if e == 1 else -2.9
    cy = 25.17 if e == 1 else 24.83
    rot = -90 if e == 1 else 90
    paste(bt, cx, cy, w_ft=31.75, rot=rot)
    for off in (-18.5, 18.5):
        paste(fm, 96.78 if e == 1 else -2.78, cy + off, w_ft=3.2, rot=rot)

# --- center
paste(svg_png('tiaa'), 47, 17.2, w_ft=9.4)
paste(b1g(INK, BLUE), 47, 22.2, w_ft=14.4)
def chicago_flag():
    w, h = 300, 360
    im = Image.new('RGBA', (w, h), (250, 250, 250, 255)); d = ImageDraw.Draw(im)
    for y0, y1 in ((0.15, 0.28), (0.72, 0.85)):
        d.rectangle((0, int(y0 * h), w, int(y1 * h)), fill=FLAGB[::-1] + (255,))
    for cx in (0.3 * w, 0.7 * w):
        pts = [((cx + 30 * (1 if i % 2 == 0 else 0.45) * math.cos(-math.pi / 2 + i * math.pi / 6)),
                (0.5 * h + 30 * (1 if i % 2 == 0 else 0.45) * math.sin(-math.pi / 2 + i * math.pi / 6))) for i in range(12)]
        d.polygon(pts, fill=RED[::-1] + (255,))
    return im
fl = chicago_flag()
for sg in (1, -1):                                     # left pair, then the right (mirrored)
    mx = (lambda x: x) if sg == 1 else (lambda x: 94 - x)
    ln((mx(38.0), 22.6), (mx(38.0), 25.0), bgr(206, 206, 212), w=0.2)
    outer = [(33.69, 20.69), (35.56, 20.19), (36.0, 23.31), (34.19, 23.88)]
    inner = [(35.56, 19.75), (37.69, 19.69), (38.0, 22.81), (35.94, 22.87)]
    for q in (outer, inner):
        q = [(mx(x), y) for x, y in q]
        if sg == -1: q = [q[1], q[0], q[3], q[2]]
        paste_quad(fl, q)
mb, fpp_mb = word("MEN'S BASKETBALL TOURNAMENT", font(SAIRA, [680, 108]), 1.05, 26.6, fill=INK[::-1] + (255,), shear=0.2)
paste(mb, 47, 26.0 + 0.525, w_ft=27.0)
# the 2026 disc: flat top, round bottom, a darker crescent near the tip
disc = (((XX >= 43.35) & (XX <= 50.65) & (YY >= 27.75) & (YY <= 28.6)) |
        ((np.hypot(XX - 47, YY - 28.6) <= 3.65) & (YY >= 28.6))).astype(np.float32)
disc = cv2.GaussianBlur(disc, (0, 0), 0.7)
fill(disc, DISC)
cres = ((np.hypot(XX - 47, YY - 28.6) <= 2.8) & (np.hypot(XX - 47, YY - 28.25) > 2.8)).astype(np.float32)
fill(cv2.GaussianBlur(cres, (0, 0), 0.7), DISC2)
ring = np.abs(np.hypot(XX - 47, YY - 25) - (6 - hw)) <= hw                # center circle over the disc
fill((ring & (disc > 0.5)).astype(np.float32), WHITE)
yr, fpp_yr = word('2026', saira, 1.17, 4.3, fill=INK[::-1] + (255,), shear=0.15)
paste(yr, 46.86, 28.835, w_ft=4.45)
# the bridges: right one measured, the left one its mirror
def bridge(mx):
    P_ = lambda pts: [(mx(x), y) for x, y in pts]
    outer = [(51.5, 27.9), (60.45, 27.9), (60.45, 30.1), (56.5, 30.15), (54.5, 30.38), (53.0, 30.72),
             (51.6, 31.35), (51.15, 31.55), (50.65, 31.05)]
    m = poly_mask([P_(outer)])
    hole = [(51.93, 28.25), (60.05, 28.25), (60.05, 29.85), (51.5, 29.85)]
    apron = [(51.6, 30.33), (53.3, 30.33), (51.6, 31.0)]
    h = poly_mask([P_(hole), P_(apron)])
    mm = np.zeros((K.H, K.W), np.uint8)
    for p, q, w in (((51.93, 28.25), (54.07, 29.85), 0.36), ((54.07, 28.25), (54.07, 29.85), 0.38),
                    ((54.07, 29.85), (56.55, 28.25), 0.36), ((56.6, 28.25), (56.6, 29.85), 0.4),
                    ((56.6, 28.25), (58.42, 29.85), 0.34), ((58.42, 28.25), (58.42, 29.85), 0.36),
                    ((58.42, 29.85), (60.05, 28.25), 0.34)):
        p, q = (mx(p[0]), p[1]), (mx(q[0]), q[1])
        cv2.polylines(mm, [K.to_px([p, q])], False, 255, max(1, int(round(w * F))), cv2.LINE_AA, shift=3)
    mem = mm.astype(np.float32) / 255
    return np.clip(m - h + mem * h, 0, 1)
fill(bridge(lambda x: x), BLUE)
fill(bridge(lambda x: 94 - x), BLUE)
# CHICAGO arched under the disc, tops toward the center
for i, ch in enumerate('CHICAGO'):
    ang = math.radians(-40 + i * 80 / 6)
    cx, cy = 47 + 5.15 * math.sin(ang), 28.3 + 5.15 * math.cos(ang)
    lw, fpl = word(ch, saira_c, 1.0, fill=ORANGE[::-1] + (255,))
    paste(lw, cx, cy, w_ft=lw.width * fpl, rot=math.degrees(ang))
# DISCOVER, point-symmetric, both read from the near side
dsc = svg_png('discover')
paste(dsc, 33.7, 9.72, w_ft=9.6)
paste(dsc, 60.3, 40.28, w_ft=9.6)

small = K.finish(img, OUT)
print(OUT, small.shape)
