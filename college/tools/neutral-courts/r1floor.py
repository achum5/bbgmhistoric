# NCAA tournament site floors on the NCAA's first-round floor layout (Alex's
# 2024 layout picture: ref-first-round-template-2024.png), 2026 sites.
# python3 r1floor.py  -> /tmp/ncaa/out/ncaa-2026-<id>.jpg
import sys, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/tmp/tools'); sys.path.insert(0, '/tmp/ncaa')
import floorkit as K, mmlogo
FONT = '/tmp/fonts/Saira.ttf'
SH = 0.18
BLUE = (191, 114, 4)          # BGR, the layout's light blue
BLACK = (28, 24, 22)
GRAY = (196, 194, 194)
OUT = (38, 36, 34)            # arena floor past the border
WOOD = (133, 180, 208)
LINE = (52, 58, 66)
WHITE = (246, 246, 246)
END_W, SIDE_W, NOTCH = 6.2, 5.5, 2.7   # band depths (ft); corner blocks' blue depth
def rect(img, x0, y0, x1, y1, c):
    a, b = K.P(x0, y0); cc, d = K.P(x1, y1)
    cv2.rectangle(img, (int(round(a)), int(round(b))), (int(round(cc)) - 1, int(round(d)) - 1), c, -1)
def poly(img, pts, c):
    cv2.fillPoly(img, [np.array([[int(round(K.P(x, y)[0] * 8)), int(round(K.P(x, y)[1] * 8))] for x, y in pts], np.int32)], c, cv2.LINE_AA, shift=3)
def word(t, wdth=75, wght=900):
    f = ImageFont.truetype(FONT, 400); f.set_variation_by_axes([wght, wdth])
    g = Image.new('L', (int(330 * len(t)) + 200, 700)); ImageDraw.Draw(g).text((60, 60), t, font=f, fill=255)
    g = g.crop(g.getbbox())
    g = g.transform((g.width + int(SH * g.height) + 2, g.height), Image.AFFINE, (1, SH, -SH * g.height, 0, 1, 0), Image.BICUBIC)
    return g
def put(img, g, cx, cy, h_ft, rot=0, color=WHITE, max_w=None):
    w_ft = g.width / g.height * h_ft
    if max_w and w_ft > max_w:
        h_ft *= max_w / w_ft; w_ft = max_w
    rgba = Image.new('RGBA', g.size, (color[2], color[1], color[0], 255)); rgba.putalpha(g)
    return K.paste_rgba(img, rgba, cx, cy, h_ft=h_ft if rot == 0 else None, w_ft=None if rot == 0 else None, rot=rot) if rot == 0 else \
        K.paste_rgba(img, rgba, cx, cy, h_ft=None, w_ft=w_ft, rot=rot)
def stripes(img, x0, y0, y1, color, n=7, step=1.9, w=0.55):
    # "/" stripes leaning right at the top
    lean = (y1 - y0) * 0.35
    for i in range(n):
        x = x0 + i * step
        poly(img, [(x, y1), (x + w, y1), (x + w + lean, y0), (x + lean, y0)], color)
def build(site):
    border, corner, stripe_c = site.get('border', BLUE), site.get('corner', GRAY), site.get('stripes', BLACK)
    img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = OUT
    # border: ends, far + near bands (center blocks full depth, corner parts NOTCH deep + stripe blocks)
    rect(img, -END_W, -NOTCH, 0, 50 + NOTCH, border); rect(img, 94, -NOTCH, 94 + END_W, 50 + NOTCH, border)
    rect(img, -END_W, -NOTCH, 94 + END_W, 0, border); rect(img, -END_W, 50, 94 + END_W, 50 + NOTCH, border)
    for (xa, xb) in ((-END_W, 20.6), (72.8, 94 + END_W)):
        rect(img, xa, -SIDE_W, xb, -NOTCH, corner); rect(img, xa, 50 + NOTCH, xb, 50 + SIDE_W, corner)
    poly(img, [(20.6, -NOTCH), (20.6 + 0.9, -SIDE_W), (72.8 - 0.9, -SIDE_W), (72.8, -NOTCH)], border)
    poly(img, [(21.6, 50 + NOTCH), (21.6 + 0.9, 50 + SIDE_W), (72.8 - 0.9, 50 + SIDE_W), (72.8, 50 + NOTCH)], border)
    for x0, (ya, yb) in ((6.1, (-SIDE_W + 0.45, -NOTCH - 0.45)), (75.3, (-SIDE_W + 0.45, -NOTCH - 0.45)),
                         (6.4, (50 + NOTCH + 0.45, 50 + SIDE_W - 0.45)), (75.3, (50 + NOTCH + 0.45, 50 + SIDE_W - 0.45))):
        stripes(img, x0, ya, yb, stripe_c)
    # wood + the two-point areas stained (lane + free-throw half circle left light)
    wd = K.wood(WOOD, seed=site.get('seed', 26), var=0.05, grain=0.012)
    a, b = K.P(0, 0); c, d = K.P(94, 50)
    img[int(b):int(d), int(a):int(c)] = wd[int(b):int(d), int(a):int(c)]
    yy, xx = np.mgrid[0:K.H, 0:K.W]
    fx = (xx + 0.5) / K.F - K.END; fy = (yy + 0.5) / K.F - K.SIDE
    inside = np.zeros((K.H, K.W), bool)
    for e in (0, 1):
        m = np.zeros((K.H, K.W), np.uint8)
        cv2.fillPoly(m, [np.array([K.P(x, y) for x, y in K.three(e)], np.int32)], 1)
        x0 = 0 if e == 0 else 94; s = 1 if e == 0 else -1
        lane = (s * (fx - x0) < 19) & (fy > 19) & (fy < 31)
        semi = ((fx - (x0 + s * 19)) ** 2 + (fy - 25) ** 2 < 36) & (s * (fx - (x0 + s * 19)) >= 0)
        inside |= (m > 0) & ~lane & ~semi
    inside &= (fx > 0) & (fx < 94)
    st = np.array([0.83, 0.86, 0.90], np.float32)
    img[inside] = np.clip(img[inside].astype(np.float32) * st, 0, 255).astype(np.uint8)
    # lines
    def ln(p, q, col=LINE): K.line(img, p, q, col)
    ln((0, 0), (94, 0)); ln((94, 0), (94, 50)); ln((94, 50), (0, 50)); ln((0, 50), (0, 0)); ln((47, 0), (47, 50))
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
            cv2.rectangle(img, (int(min(a, c)), int(min(b, d))), (int(max(a, c)), int(max(b, d))), (24, 22, 20), -1)
            for hx in (11, 14 + 2 / 12, 17 + 4 / 12):
                ln((x0 + s * hx, y), (x0 + s * hx, y + o * 0.667))
            ln((x0, y + o * 3), (x0 + s * 0.75, y + o * 3))
    # coaching box / substitution marks: from the band onto the floor
    for x, y1 in ((28, 3), (38, 0), (56, 0), (66, 3)):
        ln((x, -3.2), (x, 0), (150, 150, 150)); 
        if y1: ln((x, 0), (x, y1))
    # lettering
    img = put(img, word(site['city']), 47, -2.2, 2.0, max_w=40)
    img = put(img, word(site['bottom']), 47, 53.05, 2.6, max_w=34)
    for e, txt in ((0, site['ends'][0]), (1, site['ends'][1])):
        g = word(txt)
        img = put(img, g, -3.25 if e == 0 else 97.25, 25, 3.9, rot=90 if e == 0 else -90, max_w=None) if False else \
            K.paste_rgba(img, _rgba(g), -3.25 if e == 0 else 97.25, 25, w_ft=min(21.8, g.width / g.height * 3.9), rot=90 if e == 0 else -90)
    # center logo
    logo = site.get('logo') or Image.open('/tmp/ncaa/mmlogo.png')
    img = K.paste_rgba(img, logo, 47, 25.1, w_ft=31.0)
    if site.get('regional'):
        img = K.paste_rgba(img, _rgba(word('SWEET 16'), BLACK), 47, 25.1 - 7.9, h_ft=2.2)
        img = K.paste_rgba(img, _rgba(word('ELITE 8'), BLACK), 47, 25.1 + 7.9, h_ft=2.2)
    return img
def _rgba(g, color=WHITE):
    r = Image.new('RGBA', g.size, (color[2], color[1], color[0], 255)); r.putalpha(g); return r
R12 = ('FIRST ROUND', 'SECOND ROUND'); ROAD = 'THE ROAD TO THE FINAL FOUR'
SITES = {
    'ud': dict(city='DAYTON', ends=('FIRST FOUR', 'FIRST FOUR'), bottom='THE ROAD STARTS HERE'),
    'intrust': dict(city='WICHITA', ends=('OPENING ROUND', 'OPENING ROUND'), bottom='THE ROAD STARTS HERE'),
    'keybank': dict(city='BUFFALO', ends=R12, bottom=ROAD),
    'bonsecours': dict(city='GREENVILLE', ends=R12, bottom=ROAD),
    'paycom': dict(city='OKLAHOMA CITY', ends=R12, bottom=ROAD),
    'moda': dict(city='PORTLAND', ends=R12, bottom=ROAD),
    'benchmark': dict(city='TAMPA', ends=R12, bottom=ROAD),
    'xfinitymobile': dict(city='PHILADELPHIA', ends=R12, bottom=ROAD),
    'viejas': dict(city='SAN DIEGO', ends=R12, bottom=ROAD),
    'enterprise': dict(city='ST. LOUIS', ends=R12, bottom=ROAD),
}
REG = dict(regional=True, ends=('SWEET SIXTEEN', 'ELITE EIGHT'), bottom=ROAD, border=BLACK, corner=BLUE, stripes=(240, 240, 240))
for k, c in (('capitalone', 'WASHINGTON, D.C.'), ('sap', 'SAN JOSE'), ('toyota', 'HOUSTON'), ('unitedcenter', 'CHICAGO')):
    SITES[k] = dict(REG, city=c)
if __name__ == '__main__':
    only = sys.argv[1:] or list(SITES)
    for i, k in enumerate(only):
        s = dict(SITES[k]); s['seed'] = 30 + i
        img = build(s)
        K.finish(img, '/tmp/ncaa/out/ncaa-2026-%s.jpg' % k)
        print(k)
