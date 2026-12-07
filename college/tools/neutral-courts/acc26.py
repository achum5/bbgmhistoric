# The 2026 ACC men's tournament floor (Spectrum Center, Charlotte, March
# 10-14 2026), from ESPN's broadcast of the final (Duke-Virginia, Alex's
# frames): the overhead rectified on the court lines, the main camera's for
# the center logo (two frames, the players taken out of each with the
# other), the baseline camera's for the end bands.
#
# As played: light maple; blue borders all round; blue lanes with no
# outline, blue lane marks, a white restricted arc; navy three-point lines,
# navy free-throw half circles toward half court, none inside the lane;
# white half-court line - over the logo two thin white keylines, and the
# center circle a thin white line over it; navy coaching-box lines 3 ft onto
# the floor at 28 ft. Center: the T. Rowe Price ACC Men's Tournament shield
# (28.4 ft). T. Rowe Price marks (12.4 ft) on the wood, far-left and
# near-right, both reading from the camera side. Far border: T. Rowe Price
# at each end, CHARLOTTE, NC at center, white ticks at 28/38/56/66 and the
# two teams' logos in front of their benches (left 32.8, right 61 - the
# game's, CourtTeamSlot: not drawn here). Each end: ACCOMPLISH GREATNESS,
# tops outward (left reading up, right reading down), the ACC ball at the
# near corner (left) / far corner (right) behind a white dash, and a dashed
# white photographers' line 6.5 ft out. Near border plain, ticks at 28/66.
import sys, math, json, io, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/tmp/tools')
import floorkit as K
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/acc/build/acc-2026.jpg'
LOGO = '/tmp/acc/build/acc26-logo.png'
BALL = '/tmp/acc/build/acc-ball-white.png'
RAM_SVG = '/tmp/dl/trp/fav.svg'
TRP = '/tmp/dl/trp/full.png'
FONT = '/tmp/fonts/BarlowCondensed-ExtraBold.ttf'
BLUE = (156, 72, 31)          # BGR
NAVY = (78, 30, 40)
WHITE = (250, 250, 250)
WOOD = (200, 226, 246)
F = K.F

img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = BLUE
wd = K.wood(WOOD, seed=2026, var=0.03, grain=0.015)
def P(x, y):
    p = K.P(x, y); return int(round(p[0])), int(round(p[1]))
(a, b), (c, d) = P(0, 0), P(94, 50)
img[b:d, a:c] = wd[b:d, a:c]
def ln(p, q, col, w=K.LW): K.line(img, p, q, col, w)
def rect(x0, y0, x1, y1, col):
    (u0, v0), (u1, v1) = P(min(x0, x1), min(y0, y1)), P(max(x0, x1), max(y0, y1))
    cv2.rectangle(img, (u0, v0), (u1 - 1, v1 - 1), col, -1)

# lanes and their marks
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    rect(x0, 19, x0 + s * 19, 31, BLUE)
    for y, o in ((19, -1), (31, 1)):
        rect(x0 + s * 7, y, x0 + s * 8, y + o * 0.667, BLUE)
        for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
            rect(x0 + s * (hx - 1 / 12), y, x0 + s * (hx + 1 / 12), y + o * 0.667, BLUE)
    # restricted arc
    bx = K.RIM if e == 0 else 94 - K.RIM
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), WHITE)
    x4 = 4 if e == 0 else 90
    ln((x4, 21), (bx, 21), WHITE); ln((x4, 29), (bx, 29), WHITE)
    # three, free-throw half circle toward half court
    K.polyline(img, K.three(e), NAVY)
    K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6, a0, a1), NAVY)
    # throw-in marks on the baseline, 3 ft outside the lane
    for y in (16, 34):
        ln((x0, y), (x0 + s * 0.67, y), NAVY)
# coaching boxes, 3 ft onto the floor from the far sideline
for x in (28, 66):
    ln((x, 0), (x, 3), NAVY)
# half-court line (white on the wood; the logo has its own keylines)
ln((47, 0), (47, 50), WHITE)
# boundary lines, and the baselines on into the far border
K.polyline(img, [(0, 0), (94, 0), (94, 50), (0, 50)], WHITE, closed=True)
ln((0, 0), (0, -2.75), WHITE); ln((94, 0), (94, -2.75), WHITE)
# border ticks: far 28/38/56/66, near 28/66
for x in (28, 38, 56, 66):
    ln((x, 0), (x, -3), WHITE)
for x in (28, 66):
    ln((x, 50), (x, 53), WHITE)
# the small x at the table, on the half-court line
for dx in (-1, 1):
    ln((47 - 0.3, -0.35 - 0.3 * dx), (47 + 0.3, -0.35 + 0.3 * dx), WHITE, w=1.5 / 12)
# photographers' lines: dashed, 6.5 ft out past each baseline
for x in (-6.5, 100.5):
    y = -8.0
    while y < 58:
        ln((x, y), (x, min(y + 2.5, 58)), WHITE); y += 4.5

def paste(rgba, cx, cy, w_ft=None, h_ft=None, rot=0):
    global img
    img = K.paste_rgba(img, rgba, cx, cy, w_ft=w_ft, h_ft=h_ft, rot=rot)

# center logo
paste(Image.open(LOGO).convert('RGBA'), 47, 24.875, w_ft=28.4)

# the ACC wordmark in each lane, tops toward the basket
WORD = '/tmp/acc/build/acc-word-white.png'
word_img = Image.open(WORD).convert('RGBA')
paste(word_img, 77.2, 25.03, w_ft=9.35, rot=-90)
paste(word_img, 16.8, 24.97, w_ft=9.35, rot=90)

# T. Rowe Price: the ram's box (svg) and the wordmark (official art)
import cairosvg
def ram(box_rgb, ram_rgb, px=400):
    svg = open(RAM_SVG).read().replace('fill="white"', 'fill="#%02x%02x%02x"' % ram_rgb).replace('#00CFEC', '#%02x%02x%02x' % box_rgb)
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px))).convert('RGBA')
trp = Image.open(TRP).convert('RGBA')
word_a = np.array(trp.crop((268, 0, trp.width, trp.height)))[..., 3]
ys, xs = np.nonzero(word_a > 10)
word_a = word_a[:, xs.min():xs.max() + 1]
def word(rgb):
    out = np.zeros(word_a.shape + (4,), np.uint8); out[..., :3] = rgb; out[..., 3] = word_a
    return Image.fromarray(out, 'RGBA')
def trp_mark(box_rgb, ram_rgb, word_rgb, gap):
    # box 215 px high (the official logo's), the wordmark in its place, `gap` (box widths) between
    H = trp.height; bw = H
    wm = word(word_rgb)
    W = int(bw + gap * bw + wm.width)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    im.alpha_composite(ram(box_rgb, ram_rgb, px=bw), (0, 0))
    im.alpha_composite(wm, (int(bw + gap * bw), 0))
    return im
navy_rgb = tuple(int(v) for v in np.array(trp)[..., :3][word_a.shape[0] // 2, 268 + xs.min() + 5]) if False else (11, 29, 58)
wood_mark = trp_mark(navy_rgb, (255, 255, 255), navy_rgb, 0.25)
paste(wood_mark, 34.4, 6.4, w_ft=12.4)
paste(wood_mark, 59.6, 43.6, w_ft=12.4)
blue_rgb = (BLUE[2], BLUE[1], BLUE[0])
band_mark = trp_mark((250, 250, 250), blue_rgb, (250, 250, 250), 0.5)
bh = 2.45 * band_mark.width / band_mark.height   # box 2.45 ft
paste(band_mark, 7.85 + bh / 2, -2.6, w_ft=bh)
paste(band_mark, 73.7 + bh / 2, -2.6, w_ft=bh)

# lettering: Barlow Condensed ExtraBold, its cap height as measured, pressed
# to the measured length
def text(t, cap_ft, length_ft, fill=(250, 250, 250, 255)):
    px = 400
    f = ImageFont.truetype(FONT, px)
    capH = f.getbbox('H')[3] - f.getbbox('H')[1]
    im = Image.new('RGBA', (int(f.getlength(t) + px), int(px * 1.5)), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((px * 0.25, px * 0.2), t, font=f, fill=fill)
    im = im.crop(im.getbbox())
    h_ft = cap_ft * im.height / capH
    k = (length_ft / h_ft) / (im.width / im.height)
    print(t, 'pressed to', round(k, 3))
    return im.resize((max(1, round(im.width * k)), im.height), Image.LANCZOS), length_ft, h_ft
cn, cw, ch_ = text('CHARLOTTE, NC', 2.2, 15.3)
paste(cn, 46.95, -2.5, w_ft=cw)
ag, agw, agh = text('ACCOMPLISH GREATNESS', 3.5, 43.4)
# right end: reading down, tops outward; from y 6.5 on
paste(ag, 94 + 3.25, 6.5 + agw / 2, w_ft=agw, rot=-90)
# left end: reading up, tops outward; from y 43.5 back
paste(ag, -3.25, 43.5 - agw / 2, w_ft=agw, rot=90)
# the ACC ball and the dash
ball = Image.open(BALL).convert('RGBA')
paste(ball, 97.1, 2.05, w_ft=4.2, rot=-90)
paste(ball, -3.1, 47.95, w_ft=4.2, rot=90)
for x0, y in ((95.1, 5.25), (-7.2, 44.75)):
    a_, b_ = P(x0, y - 0.15); c_, d_ = P(x0 + 4.2, y + 0.15)
    cv2.rectangle(img, (a_, b_), (c_, d_), WHITE, -1)

small = K.finish(img, OUT)
print(OUT, small.shape)
json.dump({'teamSlots': [
    {'bench': 'left', 'x': 32.8, 'y': -2.55, 'w': 2.6, 'h': 1.9, 'ink': '#ffffff'},
    {'bench': 'right', 'x': 61.0, 'y': -2.5, 'w': 2.6, 'h': 1.9, 'ink': '#ffffff'},
]}, open(OUT.replace('.jpg', '.json'), 'w'), indent=1)
