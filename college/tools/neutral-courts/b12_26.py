# The 2026 Big 12 men's tournament floor (T-Mobile Center, Kansas City,
# March 2026): the hardwood laid for the semifinals and the final (the
# early rounds played on the LED glass floor). From the broadcast of the
# final (Arizona-Houston, Alex's frames b12-1..4): each frame rectified on
# the court lines (lines-only homography with radial distortion), the
# overhead registered to the main camera's for the center logo.
#
# As played: gray wood all over with rows of light gray "XII" (24 in a
# XII, rows 19.5 in apart, a row on the center line, every other row
# shifted 9.6 in); black borders and black lanes; white lane lines, lane
# marks, restricted arc and free-throw half circle toward half court;
# black three-point lines and half-court line; over the center logo the
# half-court line is two thin gray edges and the center circle a thin gray
# line. In each lane the Big 12 logo in white, top toward the baseline.
# Center: the Phillips 66 Big 12 Championship crest (center logo built in
# b12_26_logo_a.py + b12_26_logo_b.py: crest, banner and keylines measured on
# the overhead, frame and letters from the Big 12's own logo, the shield
# from phillips66.com). Phillips 66 shields on the wood far-left and
# near-right, upright for the main camera. Far border: BuseyBANK at each
# end (Busey from busey.com, BANK set in a Roman), white ticks at 28/38/56/
# 66, black coaching-box lines 3 ft onto the floor at 28 and 66, a white X
# in front of the table. Ends, tops outward (left reading up, right reading
# down): Allstate (both logos from allstate.com) on the far half, KANSAS
# CITY (left) and T-MOBILE CENTER (right) on the near half; a dashed white
# photographers' line 6.25 ft out with a bracket out to 10.75 ft at each
# lane line extended. Near border plain black where seen (x 18-60).
import sys, io, math, numpy as np, cv2, cairosvg
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/tmp/tools'); sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import floorkit as K
import xii
D = '/tmp/b12/build/'
OUT = sys.argv[1] if len(sys.argv) > 1 else D + 'b12-2026.jpg'
FONT_COND = '/tmp/fonts/BarlowCondensed-ExtraBold.ttf'
FONT_ROMAN = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
BLACK = (32, 30, 30)           # BGR
WHITE = (246, 246, 246)
WOOD = (132, 136, 142)          # gray wood (BGR)
GLYPH = (186, 190, 196)         # the XII glyphs
LINEGRAY = (128, 128, 128)
F = K.F

def P(x, y):
    p = K.P(x, y); return int(round(p[0])), int(round(p[1]))
img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = BLACK
wd = K.wood(WOOD, seed=1212, var=0.018, grain=0.012).astype(np.float32)
# the XII pattern, painted on the wood (keeps the wood's tone variation)
m = xii.mask(K.W, K.H, lambda x, y: K.P(x, y), 0, 94, 0, 50, 0.2, 1.0)
ratio = np.array(GLYPH, np.float32) / np.array(WOOD, np.float32)
wd = wd * (1 + m[..., None] * (ratio[None, None, :] - 1))
(a, b), (c, d) = P(0, 0), P(94, 50)
img[b:d, a:c] = np.clip(wd[b:d, a:c], 0, 255).astype(np.uint8)

def ln(p, q, col, w=K.LW): K.line(img, p, q, col, w)
def rect(x0, y0, x1, y1, col):
    (u0, v0), (u1, v1) = P(min(x0, x1), min(y0, y1)), P(max(x0, x1), max(y0, y1))
    cv2.rectangle(img, (u0, v0), (u1 - 1, v1 - 1), col, -1)
hw = K.LW / 2
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    rect(x0, 19, x0 + s * 19, 31, BLACK)
    # lane lines (inside the 12 ft) and the free-throw line
    ln((x0, 19 + hw), (x0 + s * (19 - hw), 19 + hw), WHITE)
    ln((x0, 31 - hw), (x0 + s * (19 - hw), 31 - hw), WHITE)
    ln((x0 + s * (19 - hw), 19), (x0 + s * (19 - hw), 31), WHITE)
    # lane marks: the block 7-8 ft, then 2 in marks at 11, 14'2", 17'4" (8 in deep)
    for y, o in ((19, -1), (31, 1)):
        rect(x0 + s * 7, y, x0 + s * 8, y + o * 0.667, WHITE)
        for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
            rect(x0 + s * hx, y, x0 + s * (hx + 2 / 12), y + o * 0.667, WHITE)
    # restricted arc
    bx = K.RIM if e == 0 else 94 - K.RIM
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), WHITE)
    x4 = 4 if e == 0 else 90
    ln((x4, 21), (bx, 21), WHITE); ln((x4, 29), (bx, 29), WHITE)
    # free-throw half circle toward half court; three-point line
    K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6 - hw, a0, a1), WHITE)
    K.polyline(img, K.three(e), BLACK)
    # throw-in marks on the baseline, 3 ft outside the lane
    for y in (16, 34):
        ln((x0, y), (x0 + s * 0.67, y), BLACK)
# coaching boxes: black, 3 ft onto the floor at 28 and 66
for x in (28, 66):
    ln((x, 0), (x, 3), BLACK)
# half-court line and center circle (under the logo: see the gray lines below)
ln((47, 0), (47, 50), BLACK)
K.circle(img, (47, 25), 6 - hw, BLACK)
# boundary lines, the baselines on into the far border
K.polyline(img, [(0, 0), (94, 0), (94, 50), (0, 50)], WHITE, closed=True)
# far border ticks: 28/66 3.15 ft, 38/56 2.35 ft
for x, L in ((28, 3.15), (66, 3.15), (38, 2.35), (56, 2.35)):
    ln((x, 0), (x, -L), WHITE)
# the X in front of the table
for sgn in (-1, 1):
    ln((47 - 0.45, -0.85 - 0.55 * sgn), (47 + 0.45, -0.85 + 0.55 * sgn), WHITE, w=0.17)
# photographers' lines, 6.25 ft out: 2.3 ft dashes every 4.05 ft, symmetric
# about the center line; the dash by each lane line ends in a bracket out to 10.75 ft
for xo, out in ((-6.25, -1), (100.25, 1)):
    for k in range(-8, 9):
        for sg in (-1, 1):
            c_ = 25 + sg * (2.1 + 4.05 * k) if k >= 0 else None
            if c_ is None: continue
            if k == 1:
                y_in = 25 + sg * 5.45
                ln((xo, y_in), (xo, y_in + sg * 2.05), WHITE)
                ln((xo, y_in), (xo + out * 4.5, y_in), WHITE)
            else:
                ln((xo, c_ - 1.15), (xo, c_ + 1.15), WHITE)

def paste(rgba, cx, cy, w_ft=None, h_ft=None, rot=0):
    global img
    img = K.paste_rgba(img, rgba, cx, cy, w_ft=w_ft, h_ft=h_ft, rot=rot)
def svg(path, width, fix=lambda s: s):
    s = fix(open(path).read())
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=width))).convert('RGBA')
def ink(im, rgb=(246, 246, 246)):
    a = np.array(im)[..., 3]
    out = np.zeros(a.shape + (4,), np.uint8); out[..., :3] = rgb; out[..., 3] = a
    out = Image.fromarray(out, 'RGBA'); return out.crop(out.getbbox())

# center logo (canvas: origin 36.6, 15.2 ft, 120 px/ft)
cl = Image.open(D + 'b12-center-logo.png').convert('RGBA')
paste(cl, 36.6 + cl.width / 240, 15.2 + cl.height / 240, w_ft=cl.width / 120)
# over the logo: the half-court line's two edges and the center circle, thin gray
ov = np.zeros((K.H, K.W), np.uint8)
def thin(pts, w=0.045):
    K.polyline(ov_img, pts, (255, 255, 255), w=w)
ov_img = np.zeros((K.H, K.W, 3), np.uint8)
for dx in (-0.083, 0.083):
    thin([(47 + dx, 15.6), (47 + dx, 34.3)])
thin(K.poly_arc(47, 25, 6 - hw, 0, 2 * math.pi))
cl_a = np.zeros((K.H, K.W), np.float32)
cl_alpha = K.paste_rgba(np.zeros((K.H, K.W, 3), np.uint8), Image.fromarray(np.dstack([np.full(cl.size[::-1] + (3,), 255, np.uint8), np.array(cl)[..., 3]]), 'RGBA'),
                        36.6 + cl.width / 240, 15.2 + cl.height / 240, w_ft=cl.width / 120)[..., 0].astype(np.float32) / 255
la = (ov_img[..., 0].astype(np.float32) / 255) * cl_alpha
img = (img * (1 - la[..., None]) + np.array(LINEGRAY, np.float32) * la[..., None]).astype(np.uint8)

# the Big 12 logo in each lane: frame + letters white (the logo's red), field black
a_ = np.array(Image.open(D + 'big-12.png').convert('RGBA')).astype(float)
al = a_[..., 3] / 255.0; Cm = a_[..., :3] * al[..., None]
M = np.array([[254.9, 255, 193.0], [68.3, 255, 196.9], [56.3, 255, 199.9]])
Minv = np.linalg.pinv(np.vstack([M, np.ones((1, 3)) * 255]))
fr = np.clip(np.concatenate([Cm.reshape(-1, 3), (al * 255).reshape(-1, 1)], 1) @ Minv.T, 0, 1).reshape(a_.shape[0], a_.shape[1], 3)
lane = np.zeros(a_.shape[:2] + (4,), np.uint8)
lane[..., :3] = 246; lane[..., 3] = np.clip(fr[..., 0] * 255, 0, 255).astype(np.uint8)
lane = Image.fromarray(lane, 'RGBA'); lane = lane.crop(lane.getbbox())
lane = lane.resize((lane.width * 4, lane.height * 4), Image.LANCZOS)
paste(lane, 14.45, 25, w_ft=8.55, rot=90)       # white frame 8.55 x 5.1 ft (b12-1)
paste(lane, 79.55, 25, w_ft=8.55, rot=-90)

# Phillips 66 shields on the wood
p66 = Image.open(D + 'p66.png').convert('RGBA')
paste(p66, 36.36, 7.55, w_ft=5.7)
paste(p66, 57.41, 42.29, w_ft=5.7)

# BuseyBANK: Busey (busey.com's wordmark, its (R) moved after BANK), BANK in a Roman
bz = svg(D + 'busey-bank.svg', 3200)
ba = np.array(bz); H_, W_ = ba.shape[:2]
ba[: int(H_ * 0.45), int(W_ * 0.955):, 3] = 0          # the (R) at top right
bz = Image.fromarray(ba, 'RGBA'); bz = bz.crop(bz.getbbox())
busey_px_per_ft = bz.width / 8.5       # the y descender where b12-1 has it (B ~2.25 ft)
ys_ = np.nonzero(np.array(bz)[..., 3][:, int(bz.width * 0.03)] > 128)[0]
fnt = ImageFont.truetype(FONT_ROMAN, 600)
capH = fnt.getbbox('H')[3] - fnt.getbbox('H')[1]
def word_img(t, f, fill=(246, 246, 246, 255)):
    im = Image.new('RGBA', (int(f.getlength(t) + 200), 1000), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((50, 50), t, font=f, fill=fill)
    return im.crop(im.getbbox())
bank = word_img('BANK', fnt)
reg = word_img('®', ImageFont.truetype(FONT_ROMAN, 260))
def busey_bank():
    # in Busey pixels: BANK cap 1.67 ft, 6.05 ft long, its baseline
    # 0.12 ft above Busey's, 0.1 ft after the y; then a small (R)
    ppf = busey_px_per_ft
    B_h = bz.height * 401 / 536
    bk = bank.resize((int(6.05 * ppf), int(1.67 * ppf)), Image.LANCZOS)
    rh = 0.42 * ppf
    rg = reg.resize((int(reg.width * rh / reg.height), int(rh)), Image.LANCZOS)
    gap = int(0.1 * ppf)
    W = bz.width + gap + bk.width + rg.width + int(0.08 * ppf)
    im = Image.new('RGBA', (W, bz.height), (0, 0, 0, 0))
    im.alpha_composite(ink(bz), (0, 0))
    base = int(B_h)                       # Busey's baseline (bottom of the B)
    bb_ = base - int(0.12 * ppf)
    im.alpha_composite(bk, (bz.width + gap, bb_ - bk.height))
    im.alpha_composite(rg, (bz.width + gap + bk.width + int(0.08 * ppf), bb_ - bk.height))
    return im, base
bb, bbase = busey_bank()
bw_ft = bb.width / busey_px_per_ft; bh_ft = bb.height / busey_px_per_ft
for x0 in (6.5, 72.5):
    # Busey's baseline at y -1.0
    paste(bb, x0 + bw_ft / 2, -1.0 - bbase / busey_px_per_ft + bh_ft / 2, w_ft=bw_ft)

# Allstate: the hands (allstate.com) + the wordmark with its (R), white
hands = svg(D + 'svg_36.svg', 1060)
ha = np.array(hands); ha[int(ha.shape[0] * 0.76):, int(ha.shape[1] * 0.9):, 3] = 0
hands = ink(Image.fromarray(ha, 'RGBA'))
wm = ink(svg(D + 'logo152.svg', 3040))
def allstate():
    # upright lockup: oval 3.9 ft long, 0.6 ft gap, wordmark 8.8 ft (cap 1.85),
    # word's cap 0.18 ft nearer the court (lower) than the oval's center
    ppf = 200
    ov_ = hands.resize((int(3.9 * ppf), int(3.9 * ppf * hands.height / hands.width)), Image.LANCZOS)
    w_ = wm.resize((int(8.8 * ppf), int(8.8 * ppf * wm.height / wm.width)), Image.LANCZOS)
    H = max(ov_.height, w_.height) + int(0.6 * ppf)
    im = Image.new('RGBA', (ov_.width + int(0.6 * ppf) + w_.width, H), (0, 0, 0, 0))
    oy = (H - ov_.height) // 2
    im.alpha_composite(ov_, (0, oy))
    im.alpha_composite(w_, (ov_.width + int(0.6 * ppf), H // 2 - w_.height // 2 + int(0.18 * ppf)))
    return im, ppf
al_, ppf = allstate()
aw = al_.width / ppf
# left end: reading up from y 15.9 to 2.6, oval center at x -2.59
paste(al_, -2.59, (15.9 + 2.6) / 2, w_ft=aw, rot=90)
# right end: reading down from y 2.6 to 15.9
paste(al_, 96.59, (15.9 + 2.6) / 2, w_ft=aw, rot=-90)

# KANSAS CITY / T-MOBILE CENTER: condensed gothic, pressed to the measured length
def text(t, cap_ft, length_ft):
    f = ImageFont.truetype(FONT_COND, 400)
    cH = f.getbbox('H')[3] - f.getbbox('H')[1]
    im = word_img(t, f)
    h_ft = cap_ft * im.height / cH
    k = (length_ft / h_ft) / (im.width / im.height)
    print(t, 'pressed to', round(k, 3))
    return im.resize((max(1, round(im.width * k)), im.height), Image.LANCZOS), length_ft
tm, tml = text('T-MOBILE CENTER', 1.81, 14.41)
paste(tm, 96.6, 32.69 + tml / 2, w_ft=tml, rot=-90)
# KANSAS CITY: as pressed as T-MOBILE CENTER, its CITY ending at y 36.4
f = ImageFont.truetype(FONT_COND, 400)
k_tm = None
kc_full = word_img('KANSAS CITY', f); tm_full = word_img('T-MOBILE CENTER', f)
cH = f.getbbox('H')[3] - f.getbbox('H')[1]
press = (14.41 / (1.81 * tm_full.height / cH)) / (tm_full.width / tm_full.height)
kc_h = 1.75 * kc_full.height / cH
kc_len = kc_h * kc_full.width / kc_full.height * press
kc = kc_full.resize((round(kc_full.width * press), kc_full.height), Image.LANCZOS)
print('KANSAS CITY', round(kc_len, 2), 'ft long, y', 36.4, '-', round(36.4 + kc_len, 2))
paste(kc, -2.47, 36.4 + kc_len / 2, w_ft=kc_len, rot=90)

small = K.finish(img, OUT)
print(OUT, small.shape)
