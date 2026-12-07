# The 2025 State Farm Champions Classic floor (Madison Square Garden,
# Nov 18 2025, the 15th edition), from ESPN's own top-down court design
# (ESPN Press Room, "MSG court design for 15th edition", CC3.jpg).
# The design's art (bands, logo, sponsor marks) is carried over; the wood is
# redrawn as maple and the lines/lanes redrawn crisp on NCAA measurements.
import sys, math, numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/tmp/tools')
import floorkit as K
SRC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ccw/msg25-design.jpg'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/tmp/ccw/cc-2025-msg.jpg'
REF = cv2.imread(SRC)
# the court's boundary lines in the design (line centers, px)
L, R, T, B = 166.0, 1756.0, 119.0, 966.0
sx, sy = (R - L) / 94, (B - T) / 50
BLACK = (8, 7, 5)
LANE = (11, 8, 4)
GOLD = (72, 148, 186)
WOOD = (168, 202, 224)

def to_ref(x, y):
    return L + x * sx, T + y * sy

# 1. the design laid on the wide frame; past its edges the floor is black
xs = (np.arange(K.W) + 0.5) / K.F - K.END
ys = (np.arange(K.H) + 0.5) / K.F - K.SIDE
mapx = np.tile((L + xs * sx - 0.5).astype(np.float32), (K.H, 1))
mapy = np.tile((T + ys * sy - 0.5).astype(np.float32)[:, None], (1, K.W))
img = cv2.remap(REF, mapx, mapy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=BLACK)
# the design's own background (tan) shows above/below its bands: black
inside_ref = (mapx >= 0) & (mapx < REF.shape[1]) & (mapy >= 61) & (mapy < 1017)
img[~inside_ref] = BLACK

# 2. maple inside the court
wd = K.wood(WOOD, seed=2025, var=0.045, grain=0.008)
a, b = K.P(0, 0); c, d = K.P(94, 50)
a, b, c, d = int(round(a)), int(round(b)), int(round(c)), int(round(d))
img[b:d, a:c] = wd[b:d, a:c]

# 3. lanes, black, and the gold restricted arcs
for e in (0, 1):
    xa, xb = (0, 19) if e == 0 else (75, 94)
    p0 = K.P(xa, 19); p1 = K.P(xb, 31)
    img[int(round(p0[1])):int(round(p1[1])), int(round(p0[0])):int(round(p1[0]))] = LANE

# 4. lines, black (NCAA)
def ln(p, q, col=BLACK): K.line(img, p, q, col)
ln((0, 0), (94, 0)); ln((94, 0), (94, 50)); ln((94, 50), (0, 50)); ln((0, 50), (0, 0))
ln((47, 0), (47, 50))
K.college_arcs(img, BLACK)
for e in (0, 1):
    s = 1 if e == 0 else -1
    x0 = 0 if e == 0 else 94
    bx = K.RIM if e == 0 else 94 - K.RIM
    a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
    K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6, a0, a1), BLACK)    # FT half circle
    K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), GOLD)               # restricted arc
    x4 = 4 if e == 0 else 90
    ln((x4, 21), (bx, 21), GOLD); ln((x4, 29), (bx, 29), GOLD)
    for y, o in ((19, -1), (31, 1)):
        p, q = K.P(x0 + s * 7, y), K.P(x0 + s * 8, y + o * 0.667)
        cv2.rectangle(img, (int(min(p[0], q[0])), int(min(p[1], q[1]))), (int(max(p[0], q[0])), int(max(p[1], q[1]))), BLACK, -1)
        for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
            ln((x0 + s * hx, y), (x0 + s * hx, y + o * 0.667))
        ln((x0, y + o * 3), (x0 + s * 0.75, y + o * 3))
# 28-ft marks: 3 ft onto the court on the far (table) side, as drawn
for x in (28, 66):
    ln((x, 0), (x, 3))

# 5. the design's art on the wood: State Farm, MSG / Chase, the center logo
def art(x0, y0, x1, y1, fill_holes=False, paste=True):
    p = REF[y0:y1, x0:x1].copy()
    if fill_holes:
        # the design's thin center line drawn over the logo: painted out
        lm = np.zeros(p.shape[:2], np.uint8)
        cx = int(round(L + 47 * sx)) - x0
        lm[:, cx - 4:cx + 4] = 255
        cy = int(round(T + 25 * sy)) - y0
        cv2.circle(lm, (cx, cy), int(round(6 * sx)), 255, 5)
        p = cv2.inpaint(p, lm, 3, cv2.INPAINT_TELEA)
    p = p.astype(np.float32)
    bb, gg, rr = p[..., 0], p[..., 1], p[..., 2]
    # how far from the design's tan wood (R > G > B, warm, light)
    tan = np.clip(np.minimum.reduce([(rr - 150) / 30, (rr - bb - 25) / 15, (110 - (rr - bb)) / 15,
                                    (rr - gg) / 6 + 0.5, (50 - (rr - gg)) / 10]), 0, 1)
    a = 1 - tan
    if fill_holes:
        m = (a > 0.5).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        # background = the wood connected to the crop's edges
        n, lab = cv2.connectedComponents((m == 0).astype(np.uint8), connectivity=4)
        edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
        hole = (m == 0) & ~np.isin(lab, list(edge))
        a[hole] = 1
        a = np.maximum(a, cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.6) * (m > 0))
    a = cv2.GaussianBlur(a, (0, 0), 0.5)
    if not paste:
        return a
    rgba = np.dstack([p[..., 2], p[..., 1], p[..., 0], a * 255]).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(rgba, 'RGBA')
    fx0, fy0 = (x0 - L) / sx, (y0 - T) / sy
    fx1, fy1 = (x1 - L) / sx, (y1 - T) / sy
    big = im.resize((int(round((fx1 - fx0) * K.F)), int(round((fy1 - fy0) * K.F))), Image.BICUBIC)
    global img
    img = K.paste_rgba(img, big, (fx0 + fx1) / 2, (fy0 + fy1) / 2, w_ft=fx1 - fx0)

art(606, 182, 914, 279)        # MADISON SQUARE GARDEN / CHASE, far left
art(1012, 810, 1320, 906)      # the same, near right
art(1036, 206, 1260, 260)      # State Farm, far right
art(664, 834, 888, 888)        # State Farm, near left
# the logo: its shape from the design, its pixels from ESPN's sharper
# event graphic (same logo, no court line over it), matched by SIFT
PROMO = cv2.imread(sys.argv[3] if len(sys.argv) > 3 else '/tmp/ccw/cc-logo-promo.png')
Hm = np.load(sys.argv[4] if len(sys.argv) > 4 else '/tmp/ccw/H_promo2design.npy')
def logo(x0, y0, x1, y1, px0=700, py0=30):
    a = art(x0, y0, x1, y1, fill_holes=True, paste=False)       # alpha, design px
    fx0, fy0 = (x0 - L) / sx, (y0 - T) / sy
    fx1, fy1 = (x1 - L) / sx, (y1 - T) / sy
    w, h = int(round((fx1 - fx0) * K.F)), int(round((fy1 - fy0) * K.F))
    gx, gy = np.meshgrid((np.arange(w) + 0.5) / w * (x1 - x0), (np.arange(h) + 0.5) / h * (y1 - y0))
    Hi = np.linalg.inv(Hm)
    q = np.stack([gx, gy, np.ones_like(gx)], -1) @ Hi.T
    mx = (q[..., 0] / q[..., 2] + px0 - 0.5).astype(np.float32)
    my = (q[..., 1] / q[..., 2] + py0 - 0.5).astype(np.float32)
    col = cv2.remap(PROMO, mx, my, cv2.INTER_CUBIC)
    al = cv2.resize(a, (w, h), interpolation=cv2.INTER_LINEAR)
    # the shape's edge pixels keep the design's (the graphic's own edge has
    # its background in it): shrink the alpha a touch
    inner = cv2.erode(al, np.ones((9, 9), np.uint8))
    inner = cv2.GaussianBlur(inner, (0, 0), 1.5)[..., None]
    dz = cv2.resize(REF[y0:y1, x0:x1], (w, h), interpolation=cv2.INTER_CUBIC)
    col = (col.astype(np.float32) * inner + dz.astype(np.float32) * (1 - inner)).clip(0, 255)
    rgba = np.dstack([col[..., 2], col[..., 1], col[..., 0], (al * 255).clip(0, 255)]).astype(np.uint8)
    global img
    img = K.paste_rgba(img, Image.fromarray(rgba, 'RGBA'), (fx0 + fx1) / 2, (fy0 + fy1) / 2, w_ft=fx1 - fx0)
logo(772, 352, 1152, 734)
# the half-court line is painted on over the logo too, thin and dark (as
# played: ESPN Events' photo from the far end, and the design)
ov = img.copy()
K.line(ov, (47, 0), (47, 50), BLACK)
img = cv2.addWeighted(ov, 0.65, img, 0.35, 0)
cv2.imwrite(OUT.replace('.jpg', '-ss.png'), img)
K.finish(img, OUT)
print('wrote', OUT)
