# The 2025 CBS Sports Classic floor (State Farm Arena, Atlanta, Dec 20 2025),
# from CBS's broadcast of Kentucky-St. John's (Alex's clip): main-camera
# frames rectified on the lanes, the half-court line and the far sideline.
# The shield and the four school marks are the event's own logo file
# (cbssportsclassic.com, 2025_CBS_Sports_Classic_Atlanta.png); the end
# lettering is CBS Sports' own eye + wordmark (cbssports.com header SVG).
#
# As played: light maple; royal blue inside each three-point line and all
# round the court (ends + sides), the lanes left wood, the outer half of
# each free-throw circle navy. White lane lines, free-throw line/half circle
# and lane marks; navy three-point lines, baselines, sidelines and
# half-court line; a pale cream restricted arc. No center circle: the event
# shield (16.6 ft wide) sits on the half-court line with the four schools'
# marks in a row on its far side (St. John's, Kentucky, North Carolina,
# Ohio State, left to right from the camera). Each end band carries the CBS
# eye + CBS SPORTS in white, 25.5 ft long, letter tops toward the end
# (left reads up, right reads down). Near band plain blue (hidden under the
# courtside seats on TV).
import sys, math, numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/tmp/tools')
import floorkit as K
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/atl/out/cbs-2025-atl.jpg'
LOGO = '/tmp/atl/cbs-classic-atl-2025.png'
WORD = '/tmp/atl/cbs-sports-wordmark.png'
BLUE = (151, 58, 22)
NAVY = (78, 32, 24)
LINE = (64, 28, 22)
WOOD = (155, 189, 228)
WHITE = (246, 246, 246)
CREAM = (222, 238, 250)

img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = BLUE
wd = K.wood(WOOD, seed=2025, var=0.04, grain=0.01)
def P(x, y):
    p = K.P(x, y); return int(round(p[0])), int(round(p[1]))
(a, b), (c, d) = P(0, 0), P(94, 50)
img[b:d, a:c] = wd[b:d, a:c]
# blue inside each three-point line, the lane wood, the outer FT half navy
for e in (0, 1):
    pts = K.three(e)
    x0 = 0 if e == 0 else 94
    poly = [P(*p) for p in pts] + [P(x0, 50), P(x0, 0)] if False else [P(*p) for p in pts]
    cv2.fillPoly(img, [np.array(poly, np.int32)], BLUE)
    xa, xb = (0, 19) if e == 0 else (75, 94)
    (u0, v0), (u1, v1) = P(xa, 19), P(xb, 31)
    img[v0:v1, u0:u1] = wd[v0:v1, u0:u1]
    s = 1 if e == 0 else -1
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    semi = [P(*p) for p in K.poly_arc(x0 + s * 19, 25, 6, a0, a1)]
    cv2.fillPoly(img, [np.array(semi, np.int32)], NAVY)

def ln(p, q, col): K.line(img, p, q, col)
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    bx = K.RIM if e == 0 else 94 - K.RIM
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    K.polyline(img, K.three(e), LINE)
    K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6, a0, a1), WHITE)
    K.polyline(img, [(x0, 19), (x0 + s * 19, 19), (x0 + s * 19, 31), (x0, 31)], WHITE)
    K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), CREAM)
    x4 = 4 if e == 0 else 90
    ln((x4, 21), (bx, 21), CREAM); ln((x4, 29), (bx, 29), CREAM)
    for y, o in ((19, -1), (31, 1)):
        p, q = K.P(x0 + s * 7, y), K.P(x0 + s * 8, y + o * 0.667)
        cv2.rectangle(img, (int(min(p[0], q[0])), int(min(p[1], q[1]))), (int(max(p[0], q[0])), int(max(p[1], q[1]))), WHITE, -1)
        for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
            ln((x0 + s * hx, y), (x0 + s * hx, y + o * 0.667), WHITE)
    for y in (16, 34):   # end-line marks 3 ft outside the lane
        ln((x0, y), (x0 + s * 0.5, y), WHITE)
K.polyline(img, [(0, 0), (94, 0), (94, 50), (0, 50), (0, 0)], LINE)
ln((47, 0), (47, 50), LINE)

def paste(rgba, cx, cy, w_ft=None, h_ft=None, rot=0):
    global img
    img = K.paste_rgba(img, rgba, cx, cy, w_ft=w_ft, h_ft=h_ft, rot=rot)

# the event logo file: white background -> alpha, shield and marks cut apart
L = np.array(Image.open(LOGO).convert('RGB')).astype(np.float32)
mn = L.min(2)
def cut(x0, y0, x1, y1):
    sub = L[y0:y1, x0:x1]; m = (mn[y0:y1, x0:x1] < 225).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    bg = np.zeros_like(m); inv = (1 - m)
    n, lab = cv2.connectedComponents(inv)
    edge = set(lab[0, :]) | set(lab[-1, :]) | set(lab[:, 0]) | set(lab[:, -1])
    out = np.isin(lab, list(edge - {0})) & (inv > 0)
    hard = (~out).astype(np.float32)
    soft = np.clip((255 - mn[y0:y1, x0:x1]) / 40, 0, 1)
    ring = cv2.dilate(out.astype(np.uint8), np.ones((3, 3), np.uint8)) & (~out)
    al = np.where(ring > 0, np.maximum(soft, 0) * hard + soft * (1 - hard), hard)
    al = np.where(out, 0, al)
    rgba = np.dstack([sub, al * 255]).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(rgba, 'RGBA'); return im.crop(im.getbbox())
PXFT = 494 / 16.6            # logo file px per ft (shield 494 px = 16.6 ft)
shield = cut(126, 119, 632, 630)
# file layout: shield top at y 125, marks centered ~y 68 (57 px above)
sh_h = shield.height / PXFT
top_marks = (125 - 25) / PXFT                    # marks' top above the shield
group_h = sh_h + top_marks
y_top = 25 - group_h / 2 + 0.15
paste(shield, 47, y_top + top_marks + sh_h / 2, w_ft=shield.width / PXFT)
marks = {'UNC': (135, 25, 240, 112), 'OSU': (281, 23, 369, 113), 'UK': (407, 24, 512, 114), 'SJU': (546, 23, 609, 114)}
for k, xc in (('SJU', 40.0), ('UK', 44.65), ('UNC', 49.35), ('OSU', 54.0)):
    x0, y0, x1, y1 = marks[k]
    im = cut(x0 - 2, y0, x1 + 2, y1)
    paste(im, xc, y_top + (68 - 25) / PXFT, w_ft=im.width / PXFT)

# the ends: CBS eye + CBS SPORTS, white, tops toward the end
wm = Image.open(WORD).convert('RGBA'); wm = wm.crop(wm.getbbox())
WM_L = 25.5
for e in (0, 1):
    r = wm.rotate(90 if e == 0 else -90, expand=True, resample=Image.BICUBIC)
    hft = WM_L * wm.height / wm.width
    xc = -(1.3 + hft / 2) if e == 0 else 94 + 1.3 + hft / 2
    paste(r, xc, 24.4 if e == 0 else 50 - 24.4, h_ft=WM_L)

cv2.imwrite(OUT.replace('.jpg', '-ss.png'), img)
K.finish(img, OUT)
print('wrote', OUT)
