# Charleston, TD Arena (John Kresse Court). Measured from TV frames of 2025-26 and 2026-27 home games.
import sys; sys.path.insert(0, "/tmp/caa")
from caam import *
MA = (56, 34, 104); GR = (78, 150, 62)
img = K.wood((154, 205, 230), seed=2311, var=.025, grain=.014)
frame(img, MA, 8.5, fb=4.2, nb=4.2)
for e in (0, 1):
    img[lane_mask(e)] = MA; K.line(img, (e * 94, -4.2), (e * 94, 0), WH, .1); K.line(img, (e * 94, 50), (e * 94, 54.2), WH, .1)
lines(img, (52, 32, 92), ra=WH, circle=False)
# Center since 2026-27: the block C under the script (measured from stills of Nov-Dec 2026).
GD = (120, 167, 181); GY = (208, 214, 212); WT = (240, 244, 244); MC = (58, 44, 98)
def cmark():
    c = np.array(Image.open(ART + 'x/chs-c.png').convert('RGBA'))
    c[205:296] = c[200]  # the logo's CHARLESTON strip isn't on the floor: carry the stem through
    c = cv2.resize(c, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); q = c[..., :3].astype(int)
    pal = np.array([(255, 255, 255), (224, 223, 219), (122, 37, 49), (158, 137, 89)]); to = np.float32([WT, GY, MC, GD])
    i = ((q[:, :, None] - pal) ** 2).sum(-1).argmin(-1); i = cv2.medianBlur(i.astype(np.uint8), 7)
    return Image.fromarray(np.dstack([cv2.GaussianBlur(to[i], (0, 0), 1.2)[..., ::-1], c[..., 3].astype(np.float32)]).astype(np.uint8))
halfline(img, (52, 32, 92)); ticks28(img, WT)
K.polyline(img, [(47 + 6 * math.cos(t), 25 + 6 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 200)], (52, 32, 92), .17)
c = cmark(); K.line(img, (47, 14), (47, 36), (52, 32, 92), .17); img = put(img, c.crop(c.getbbox()), 39.4, 13.7, 54.1, 36.2)
s = art('x/chs-script'); q = np.array(s); w = (q[..., :3].min(-1) > 150) & (q[..., 3] > 128)
w = cv2.dilate(w.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))
w = Image.fromarray(np.dstack([np.full(q.shape[:2] + (3,), 255, np.uint8), cv2.GaussianBlur(w.astype(np.uint8) * 255, (0, 0), 1.0)]))
s = edged(ink(w, MC), (12, WT), (20, GD)); 
img = put(img, s, 34.6, 21.0, 60.5, 29.8)
def word(n, gap): return spread(letters(part(n, ['8B0A03'], 90, drop=.12)), gap, WH)
img = put(img, word('chs-63794052013.png', 78), -3.75, 4.0, -.45, 46.0, 90); img = put(img, word('chs-63745312013.png', 78), 94.6, 10.2, 98.0, 39.8, -90)
k = lift('kresse', (72, 46, 100)); k = k.crop(k.getbbox())
for b in ((57.7, 42.2), (23.8, 4.1))[:1 if os.environ.get('EVENT') else 2]: img = put(img, k, b[0], b[1], b[0] + 12.4, b[1] + 3.8)
td = Image.new('RGBA', (300, 260), T(GR)); t = wt('D', AR, WH, 800, 110); q = wt('T', AR, WH, 800, 110)
for g, x0, x1 in ((q, 40, 150), (t, 128, 262)): td.alpha_composite(g.resize((x1 - x0, 150), Image.LANCZOS), (x0, 55))
ar = wt('Arena', 'Montserrat[wght].ttf', (70, 74, 76), 700)
EVENT = os.environ.get('EVENT')
for x, y in ((58.0, 9.4), (23.6, 37.7))[1 if EVENT else 0:]:
    img = put(img, td, x, y, x + 3.2, y + 2.9); img = put(img, ar, x + 4.3, y + .1, x + 12.4, y + 2.4)
if EVENT:  # Shriners Children's Charleston Classic: the sponsor's plates cover both far marks
    m = np.array(art('x/shriners')); m = m[:, :int(m.shape[1] * .362)]; r = (m[..., 0] > 90) & (m[..., 1] < 90) & (m[..., 3] > 100)
    m = Image.fromarray(np.dstack([np.full(m.shape[:2] + (3,), 255, np.uint8), cv2.GaussianBlur(r.astype(np.uint8) * 255, (0, 0), 1.0)]))
    for x in (21.7, 56.6):
        rect(img, x, 3.0, x + 15.7, 8.3, MA)
        img = put(img, m.crop(m.getbbox()), x + .35, 3.35, x + 4.65, 7.95)
        img = put(img, wt('Shriners', AR, WH, 800, 118), x + 5.15, 3.6, x + 13.5, 5.35); img = put(img, wt("Children's", AR, WH, 800, 118), x + 5.15, 5.75, x + 15.1, 7.55)
img = put(img, wt('Triad', 'Montserrat[wght].ttf', WH, 800), 58.8, -2.5, 64.4, -.4)
img = lanes(img, 76.6, 79.9, pmark(WH), WH)
cv2.imwrite('/tmp/floors/CHS-ss.png', img)
