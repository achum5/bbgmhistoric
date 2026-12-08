# The 2026 SEC men's tournament floor (Bridgestone Arena, Nashville).
# Measured on Alex's photos (sec-1 = the 2024 Kentucky-Texas A&M overhead,
# here from its 4000 px original on secsports.com; sec-2 = the 2023 final
# tip-off; sec-3 = an empty-arena fisheye), each rectified on the court
# lines (homography + radial distortion). Same floor both years.
#
# As played: pale maple; the inside of each three-point line stained gold
# except the lane and the free-throw circle; navy lines; no center circle,
# the half-court line stopping at the logo. Center: the SEC letters (the
# conference logo's own, 0.0576 ft per logo px, letters reaching 12 ft out)
# in gold with a gold ring 13.57-14.47 ft. Lanes: lane blocks in the border
# blue, an SEC disc (4.5 ft, border blue/white/gold) 15.6 ft out, top toward
# the baseline. Border all round in royal blue, the court outlined by the
# navy boundary and a thin white keyline. Far border: "IT JUST MEANS MORE."
# in each corner box, NASHVILLE at center with a white X in front of the
# table, white ticks at 0/28/38/56/66/94 (3.1 / 2.1 ft), navy coaching-box
# lines 3 ft onto the floor at 28 and 66. Ends, tops outward: SOUTHEASTERN
# (near half on the left, far half on the right) and CONFERENCE either side
# of an SEC disc (4.6 ft); dashed photographers' line 6.35 ft out (2.5 ft
# dashes every 5 ft) with ticks out 1.6 ft at 19.5 and 30.5. Near border:
# BRIDGESTONE ARENA at center (sec-3 rectified with a fitted stereographic
# camera, 1.4 px rms on 10 court points: cap 1.8 ft, 25.6 ft long).
# Under the scorer's table (y < -5, x 32.5-61.5) the floor is hidden in the
# game and drawn plain. sec-3 also shows a big SEC mark with wings (~19 ft
# wide) in the near border about 19 ft in from each end, mostly past this
# frame's edge and too blurred to draw: left plain until a clearer view.
import sys, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/tmp/tools')
import floorkit as K
HERE = __import__('os').path.dirname(__import__('os').path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE + '/../../courts/neutral/sec-2026.jpg'
LOGO = HERE + '/../../conferences/sec.png'
MONT = '/tmp/fonts/Montserrat[wght].ttf'
SAIRA = '/tmp/fonts/Saira[wdth,wght].ttf'
def bgr(r, g, b): return (b, g, r)
WOOD = bgr(241, 235, 226)
STAIN = bgr(242, 218, 178)
GOLD = bgr(234, 199, 148)
NAVY = bgr(20, 52, 118)
BLUE = bgr(2, 90, 212)
WHITE = (247, 247, 247)
DGOLD = bgr(250, 200, 70)
F = K.F
hw = K.LW / 2

def P(x, y):
    p = K.P(x, y); return int(round(p[0])), int(round(p[1]))
img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = BLUE
wd = K.wood(WOOD, seed=2026, var=0.018, grain=0.012).astype(np.float32)

# --- stains on the wood (keep its grain): three-point areas, then the logo
def poly_mask(polys, holes=()):
    m = np.zeros((K.H, K.W), np.uint8)
    for pts in polys:
        cv2.fillPoly(m, [K.to_px(pts)], 255, cv2.LINE_AA, shift=3)
    for pts in holes:
        cv2.fillPoly(m, [K.to_px(pts)], 0, cv2.LINE_AA, shift=3)
    return m.astype(np.float32) / 255
three_area, holes = [], []
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    three_area.append(K.three(e))
    holes.append([(x0, 19), (x0 + s * 19, 19), (x0 + s * 19, 31), (x0, 31)])
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    holes.append(K.poly_arc(x0 + s * 19, 25, 6, a0, a1))
m3 = poly_mask(three_area, holes)
X = (np.arange(K.W) + 0.5) / F - K.END
Y = (np.arange(K.H) + 0.5) / F - K.SIDE
XX, YY = np.meshgrid(X, Y)
RR = np.hypot(XX - 47, YY - 25)
# the SEC letters: the logo's white, 0.0576 ft per logo px, centered
L = cv2.imread(LOGO, cv2.IMREAD_UNCHANGED).astype(np.float32)
white = ((L[..., :3].min(-1) > 200) & (L[..., 3] > 200)).astype(np.float32)
white = cv2.GaussianBlur(white, (0, 0), 0.6)
S_LOGO = 0.0576
mx = ((XX - 47) / S_LOGO + 249.5).astype(np.float32)
my = ((YY - 25) / S_LOGO + 249.5).astype(np.float32)
letters = cv2.remap(white, mx, my, cv2.INTER_LINEAR, borderValue=0)
ring = np.clip((RR - 13.57) * F + 0.5, 0, 1) * np.clip((14.47 - RR) * F + 0.5, 0, 1)
mg = np.maximum(letters, ring)
def stain(w, m, col):
    ratio = np.array(col, np.float32) / np.array(WOOD, np.float32)
    return w * (1 + m[..., None] * (ratio[None, None, :] - 1))
wd = stain(wd, m3, STAIN)
wd = stain(wd, mg, GOLD)
(a, b), (c, d) = P(0, 0), P(94, 50)
img[b:d, a:c] = np.clip(wd[b:d, a:c], 0, 255).astype(np.uint8)

def ln(p, q, col, w=K.LW): K.line(img, p, q, col, w)
def rect(x0, y0, x1, y1, col):
    m = poly_mask([[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]])
    img[:] = (img * (1 - m[..., None]) + np.array(col, np.float32) * m[..., None]).astype(np.uint8)

# --- lines
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    ln((x0, 19 + hw), (x0 + s * (19 - hw), 19 + hw), NAVY)
    ln((x0, 31 - hw), (x0 + s * (19 - hw), 31 - hw), NAVY)
    ln((x0 + s * (19 - hw), 19), (x0 + s * (19 - hw), 31), NAVY)
    for y, o in ((19, -1), (31, 1)):
        rect(x0 + s * 7, y, x0 + s * 8, y + o * 0.667, BLUE)          # the block, border blue
        for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
            rect(x0 + s * hx, y, x0 + s * (hx + 2 / 12), y + o * 0.667, NAVY)
    bx = K.RIM if e == 0 else 94 - K.RIM
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), NAVY)
    x4 = 4 if e == 0 else 90
    ln((x4, 21), (bx, 21), NAVY); ln((x4, 29), (bx, 29), NAVY)
    K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6 - hw, a0, a1), NAVY)
    K.polyline(img, K.three(e), NAVY)
    for y in (16, 34):                                                  # throw-in marks, 1 ft
        ln((x0, y), (x0 + s * 1.0, y), NAVY)
for x in (28, 66):                                                      # coaching boxes
    ln((x, 0), (x, 3), NAVY)
ln((47, 0), (47, 25 - 14.47), NAVY)                                     # half line, stops at the logo
ln((47, 25 + 14.47), (47, 50), NAVY)
K.polyline(img, [(0, 0), (94, 0), (94, 50), (0, 50)], NAVY, closed=True)
o = hw + 0.042                                                          # white keyline, 1 in, just outside
K.polyline(img, [(-o, -o), (94 + o, -o), (94 + o, 50 + o), (-o, 50 + o)], WHITE, w=0.083, closed=True)
# far border ticks (white): baselines extended and 28/66 to -3.25, 38/56 to -2.25
for x, y1 in ((0, -3.2), (94, -3.2), (28, -3.27), (66, -3.27), (38, -2.24), (56, -2.24)):
    ln((x, -hw - 0.083), (x, y1), WHITE, w=0.15)
for sg in (-1, 1):                                                      # the X in front of the table
    ln((47 - 0.47, -1.12 - 0.47 * sg), (47 + 0.47, -1.12 + 0.47 * sg), WHITE, w=0.15)
# photographers' lines, 6.35 ft out: 2.5 ft dashes centered every 5 ft; ticks out 1.6 ft at 19.5/30.5
for xo, out in ((-6.35, -1), (100.35, 1)):
    for k in range(-5, 6):
        ln((xo, 25 + 5 * k - 1.25), (xo, 25 + 5 * k + 1.25), WHITE)
    for y in (19.5, 30.5):
        ln((xo, y), (xo + out * 1.6, y), WHITE)

# --- art
def paste(rgba, cx, cy, w_ft=None, h_ft=None, rot=0):
    global img
    img = K.paste_rgba(img, rgba, cx, cy, w_ft=w_ft, h_ft=h_ft, rot=rot)
def font(path, axes, size=400):
    f = ImageFont.truetype(path, size); f.set_variation_by_axes(axes); return f
def render(text, f, tr_px=0, fill=(247, 247, 247, 255)):
    W = int(sum(f.getlength(ch) for ch in text) + max(0, tr_px) * len(text) + 400)
    im = Image.new('RGBA', (W, int(f.size * 1.8)), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); x = 100
    for ch in text:
        dr.text((x, 60), ch, font=f, fill=fill); x += f.getlength(ch) + tr_px
    return im
def cap_px(f): bb = f.getbbox('H'); return bb[3] - bb[1], bb[1]
def word(text, f, cap_ft, length_ft=None, sx=1.0):
    """White caps: (image cropped from cap top to baseline, ft per px)."""
    capH, top = cap_px(f)
    def crop(im):
        a = np.array(im)[..., 3]; xs = np.nonzero(a.max(0) > 0)[0]
        return im.crop((xs.min(), 60 + top, xs.max() + 1, 60 + top + capH))
    im = crop(render(text, f))
    tr = 0
    if length_ft is not None:
        target = length_ft / cap_ft * capH                  # squeezed px
        tr = (target - im.width * sx) / sx / (len(text) - 1)
        im = crop(render(text, f, tr))
    im = im.resize((max(1, round(im.width * sx)), im.height), Image.LANCZOS)
    return im, cap_ft / capH
def place(im, fpp, x0=None, cx=None, top=None, cy=None, rot=0):
    w, h = im.width * fpp, im.height * fpp
    if cx is None: cx = x0 + w / 2
    if cy is None: cy = top + h / 2
    paste(im, cx, cy, w_ft=w, rot=rot)

mont = font(MONT, [800])
saira = font(SAIRA, [900, 92])
# far border
im, fpp = word('NASHVILLE', mont, 1.75, 12.85, sx=0.9)
place(im, fpp, cx=47, top=-3.55)
ij, fpp_ij = word('IT JUST MEANS MORE.', saira, 1.85)
tm, fpp_tm = word('TM', saira, 0.3)
tm = tm.resize((max(1, round(tm.width * fpp_tm / fpp_ij)), max(1, round(tm.height * fpp_tm / fpp_ij))), Image.LANCZOS)
gap = round(0.06 / fpp_ij)
both = Image.new('RGBA', (ij.width + gap + tm.width, ij.height), (0, 0, 0, 0))
both.alpha_composite(ij, (0, 0)); both.alpha_composite(tm, (ij.width + gap, 0))
fpp_b = 26.24 / both.width
hb = both.height * fpp_b
for x0 in (1.28, 66.53):
    paste(both, x0 + 13.12, -3.05 + hb / 2, w_ft=26.24)
# ends: SOUTHEASTERN / disc / CONFERENCE, tops outward
se, fpp_se = word('SOUTHEASTERN', mont, 1.8, 19.4, sx=0.9)
cf, fpp_cf = word('CONFERENCE', mont, 1.8, 18.7, sx=0.9)
paste(se, -3.0, 38.48, w_ft=19.4, rot=90)
paste(cf, -3.0, 11.87, w_ft=18.7, rot=90)
paste(se, 97.0, 50 - 38.48, w_ft=19.4, rot=-90)
paste(cf, 97.0, 50 - 11.87, w_ft=18.7, rot=-90)
# the SEC disc in floor colors: navy -> border blue, gold -> gold, white
a_ = L.copy(); al = a_[..., 3] / 255.0; Cm = a_[..., :3] * al[..., None]
M = np.array([[108, 54, 29], [64, 213, 253], [255, 255, 255]], np.float32).T     # BGR columns
A = np.vstack([M, np.ones((1, 3)) * 255])
wts = np.clip(np.concatenate([Cm.reshape(-1, 3), (al * 255).reshape(-1, 1)], 1) @ np.linalg.pinv(A).T, 0, 1)
newc = wts @ np.array([BLUE, DGOLD, WHITE], np.float32)
out = np.zeros(a_.shape, np.uint8)
out[..., :3] = np.clip(newc.reshape(a_.shape[0], a_.shape[1], 3) / np.maximum(al[..., None], 1e-3), 0, 255)[..., ::-1]
out[..., 3] = (al * 255).astype(np.uint8)
disc = Image.fromarray(out, 'RGBA').resize((1500, 1500), Image.LANCZOS)
paste(disc, -3.55, 25, w_ft=4.6, rot=90)
paste(disc, 97.55, 25, w_ft=4.6, rot=-90)
paste(disc, 15.6, 25, w_ft=4.5, rot=90)
paste(disc, 78.4, 25, w_ft=4.5, rot=-90)
# near border
br, fpp_br = word('BRIDGESTONE ARENA', mont, 1.8, 25.6, sx=0.9)
place(br, fpp_br, cx=47, top=51.35)

small = K.finish(img, OUT)
print(OUT, small.shape)
