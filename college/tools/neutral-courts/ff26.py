# The 2026 men's Final Four floor (Lucas Oil Stadium, Indianapolis), from
# the NCAA's reveal (@MFinalFour 2026-03-16: top-down layout + the logo).
import sys, math, numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/tmp/tools'); sys.path.insert(0, '/tmp/ffwork')
import floorkit as K
from ft import word
REF = cv2.imread('/tmp/refs/ff26-HDiLuHcXIAE773S.jpg')
X0, X1, Y0, Y1 = 103, 973, 577, 1042           # the court in the layout
NAVY = (43, 31, 13)
OR = (42, 106, 238)
WOOD = (165, 198, 232)
FONT = '/tmp/fonts/Unbounded.ttf'
img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = NAVY
# wood inside the court
wd = K.wood(WOOD, seed=26, var=0.065, grain=0.012)
a, b = K.P(0, 0); c, d = K.P(94, 50)
img[int(b):int(d), int(a):int(c)] = wd[int(b):int(d), int(a):int(c)]
# the two-point area stained amber (as played: the NCAA's TV overhead,
# 2026-04-04), the free-throw half circle left light
yy, xx = np.mgrid[0:K.H, 0:K.W]
fx = (xx + 0.5) / K.F - K.END; fy = (yy + 0.5) / K.F - K.SIDE
inside = np.zeros((K.H, K.W), bool)
for e in (0, 1):
    pts = K.three(e)
    poly = np.array([K.P(x, y) for x, y in pts], np.int32)
    m = np.zeros((K.H, K.W), np.uint8)
    cv2.fillPoly(m, [poly], 1)
    inside |= m > 0
    x0 = 0 if e == 0 else 94; s = 1 if e == 0 else -1
    semi = ((fx - (x0 + s * 19)) ** 2 + (fy - 25) ** 2 < 36) & (s * (fx - (x0 + s * 19)) >= 0)
    inside &= ~semi
inside &= (fx > 0) & (fx < 94)
STAIN = np.array([0.57, 0.79, 0.85], np.float32)
img[inside] = np.clip(img[inside].astype(np.float32) * STAIN, 0, 255).astype(np.uint8)
# lanes
for e in (0, 1):
    xa, xb = (0, 19) if e == 0 else (75, 94)
    a, b = K.P(xa, 19); c, d = K.P(xb, 31)
    img[int(b):int(d), int(a):int(c)] = NAVY
# the corner stripes, from the layout (far right, near left), scaled on
def ref_patch(x0, y0, x1, y1):
    fx = lambda x: (x - X0) / (X1 - X0) * 94
    fy = lambda y: (y - Y0) / (Y1 - Y0) * 50
    p = REF[y0:y1, x0:x1]
    a, b = K.P(fx(x0), fy(y0)); c, d = K.P(fx(x1), fy(y1))
    a, b, c, d = int(round(a)), int(round(b)), int(round(c)), int(round(d))
    a2, b2, c2, d2 = max(a, 0), max(b, 0), min(c, K.W), min(d, K.H)
    big = cv2.resize(p, (c - a, d - b), interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), 1.5)
    img[b2:d2, a2:c2] = big[b2 - b:d2 - b, a2 - a:c2 - a]
ref_patch(718, 512, 1062, 575)
ref_patch(20, 1044, 294, 1104)
# lettering
def put(text, x0, y0, x1, y1, rot=0, px=200):
    im = word(text, FONT, [900], 0.3, px)
    w_ft, h_ft = (x1 - x0, y1 - y0) if rot == 0 else (y1 - y0, x1 - x0)
    im = im.resize((int(w_ft * K.F), int(h_ft * K.F)), Image.LANCZOS)
    global img
    img = K.paste_rgba(img, im, (x0 + x1) / 2, (y0 + y1) / 2, w_ft=w_ft, rot=rot)
put('INDIANAPOLIS', 29.6, -5.05, 64.94, -3.01)
put('THE ROAD ENDS HERE', 21.07, 52.05, 73.69, 54.1)
def end_block(rot):
    # "2026 / NCAA / MEN'S" stacked, then FINAL FOUR, as read
    small = [word(t, FONT, [900], 0.3, 200) for t in ('2026', 'NCAA', "MEN'S")]
    big = word('FINAL FOUR', FONT, [900], 0.3, 400)
    H = 400
    big = big.resize((int(big.width * H / big.height), H), Image.LANCZOS)
    lh = int(H * 0.30); gap = (H - 3 * lh) // 2
    small = [s.resize((int(s.width * lh / s.height), lh), Image.LANCZOS) for s in small]
    sw = max(s.width for s in small)
    blk = Image.new('RGBA', (sw + 30 + big.width, H), (0, 0, 0, 0))
    for i, s in enumerate(small):
        blk.alpha_composite(s, (sw - s.width, i * (lh + gap)))
    blk.alpha_composite(big, (sw + 30, 0))
    return blk.rotate(rot, expand=True, resample=Image.BICUBIC)
for rot, xc in ((-90, 97.19), (90, -3.19)):
    blk = end_block(rot)
    img = K.paste_rgba(img, blk, xc, 25, h_ft=49.4)
# lines
L = K.LW
def ln(a, b): K.line(img, a, b, OR)
ln((0, 0), (94, 0)); ln((94, 0), (94, 50)); ln((94, 50), (0, 50)); ln((0, 50), (0, 0))
ln((47, 0), (47, 50))
K.college_arcs(img, OR)
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    bx = K.RIM if e == 0 else 94 - K.RIM
    K.polyline(img, [(x0, 19), (x0 + s * 19, 19), (x0 + s * 19, 31), (x0, 31)], OR)
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6, a0, a1), OR)          # FT circle, outside the lane
    K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), OR)                    # restricted arc
    x4 = 4 if e == 0 else 90
    ln((x4, 21), (bx, 21)); ln((x4, 29), (bx, 29))
    for y, o in ((19, -1), (31, 1)):
        # block 7-8 ft, hashes 11 / 14.17 / 17.33 (8 in out)
        a, b = K.P(x0 + s * 7, y); c, d = K.P(x0 + s * 8, y + o * 0.667)
        cv2.rectangle(img, (int(min(a, c)), int(min(b, d))), (int(max(a, c)), int(max(b, d))), OR, -1)
        for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
            ln((x0 + s * hx, y), (x0 + s * hx, y + o * 0.667))
        # the mark on the baseline 3 ft past the lane
        ln((x0, y + o * 3), (x0 + s * 0.75, y + o * 3))
# coaching box / bench marks on the far side, into the border
for x in (0, 28, 38, 56, 66, 94):
    ln((x, 0), (x, -3.44))
# center logo
logo = Image.open('/tmp/ffwork/logo.png')
al = np.array(logo)[..., 3]
logo = Image.fromarray(np.dstack([np.array(logo)[..., :3], al]))
img = K.paste_rgba(img, logo, 47, 25.05, w_ft=19.4)
cv2.imwrite('/tmp/ffwork/FF2026-ss.png', img)
K.finish(img, '/tmp/ffwork/ncaa-2026-final.jpg')
