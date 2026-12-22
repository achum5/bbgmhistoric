# Final Four floors of the seasons whose real floor isn't out yet, on the 2026
# floor's layout (ff26.py): 2027 with Detroit's own logo (unveiled 2025-12-19)
# and its charcoal, copper and mint; later cities, with no logo yet, in the
# tournament's black and blue with the March Madness mark.
#   python3 ff27.py -> $OUT/ncaa-<season>-final.jpg ; LOGO27 = the 2560 px logo on white
import os, sys, math, numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/tmp/tools'); sys.path.insert(0, '/tmp/ncaa')
import floorkit as K
import ncaa26 as N
from ft import word
FONT = '/tmp/fonts/Unbounded.ttf'; OUT = os.environ.get('OUT', '/tmp/ncaa/out')
def logo27():
    im = cv2.imread(os.environ.get('LOGO27', '/tmp/nr/ff27/sq.jpg'))
    # the white round the badge dropped, the white inside kept
    w = (im.min(-1) > 235).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(w, connectivity=4)
    a = np.where(l == l[2, 2], 0, 255).astype(np.uint8); a = cv2.GaussianBlur(cv2.erode(a, np.ones((5, 5), np.uint8)), (0, 0), 1.2)
    o = Image.fromarray(np.dstack([im[..., ::-1], a])); return o.crop(o.getbbox())
def tint(im, c):
    o = Image.new('RGBA', im.size, (c[2], c[1], c[0], 255)); o.putalpha(im.split()[-1]); return o
def floor(season, name, city, bg, ink, line, stripes, logo, w_logo, wood=(165, 198, 232), stain=(0.57, 0.79, 0.85), lane=None):
    img = np.zeros((K.H, K.W, 3), np.uint8); img[:] = bg
    # stripes: far right and near left corners, leaning like the letters
    for k, c in enumerate(stripes):
        x = 76.5 + 5.6 * k
        q = [(x, 0.2), (x + 5.7, 0.2), (x + 5.7 + 5.4, -5.6), (x + 5.4, -5.6)]
        N.poly(img, q, c); N.poly(img, N.sym(q), c)
    wd = K.wood(wood, seed=sum(map(ord, name)) % 97, var=0.06, grain=0.012)
    m = np.zeros((K.H, K.W), np.uint8); N.rect(m, 0, 0, 94, 50, 255); img[m > 127] = wd[m > 127]
    yy, xx = np.mgrid[0:K.H, 0:K.W]; fx = (xx + .5) / K.F - K.END; fy = (yy + .5) / K.F - K.SIDE
    ins = np.zeros((K.H, K.W), bool)
    for e in (0, 1):
        t = np.zeros((K.H, K.W), np.uint8); cv2.fillPoly(t, [np.array([K.P(x, y) for x, y in K.three(e)], np.int32)], 1)
        x0 = 0 if e == 0 else 94; s = 1 if e == 0 else -1
        ins |= (t > 0) & ~(((fx - (x0 + s * 19)) ** 2 + (fy - 25) ** 2 < 36) & (s * (fx - (x0 + s * 19)) >= 0))
    ins &= (fx > 0) & (fx < 94); img[ins] = np.clip(img[ins].astype(np.float32) * np.float32(stain), 0, 255).astype(np.uint8)
    for a, b in ((0, 19), (75, 94)): N.rect(img, a, 19, b, 31, lane or bg)
    def put(t, x0, y0, x1, y1):
        im = tint(word(t, FONT, [900], 0.3, 200), ink); w = min(x1 - x0, im.width / im.height * (y1 - y0))
        return K.paste_rgba(img, im, (x0 + x1) / 2, (y0 + y1) / 2, w_ft=w)
    img = put(city, 22, -5.05, 72, -3.01); img = put('THE ROAD ENDS HERE', 21.07, 52.05, 73.69, 54.1)
    small = [word(t, FONT, [900], 0.3, 200) for t in ([str(season)] if season else []) + ['NCAA', "MEN'S"]]; big = word('FINAL FOUR', FONT, [900], 0.3, 400)
    H = 400; big = big.resize((int(big.width * H / big.height), H), Image.LANCZOS); lh = int(H * .3); n = len(small); lh = lh if n == 3 else int(H * .46); gap = (H - n * lh) // (n - 1)
    small = [s.resize((int(s.width * lh / s.height), lh), Image.LANCZOS) for s in small]; sw = max(s.width for s in small)
    blk = Image.new('RGBA', (sw + 30 + big.width, H))
    for i, s in enumerate(small): blk.alpha_composite(s, (sw - s.width, i * (lh + gap)))
    blk.alpha_composite(big, (sw + 30, 0)); blk = tint(blk, ink)
    for rot, xc in ((-90, 97.19), (90, -3.19)): img = K.paste_rgba(img, blk.rotate(rot, expand=True, resample=Image.BICUBIC), xc, 25, h_ft=49.4)
    ln = lambda a, b: K.line(img, a, b, line)
    for a, b in (((0, 0), (94, 0)), ((94, 0), (94, 50)), ((94, 50), (0, 50)), ((0, 50), (0, 0)), ((47, 0), (47, 50))): ln(a, b)
    K.college_arcs(img, line)
    for e in (0, 1):
        s = 1 if e == 0 else -1; x0 = 0 if e == 0 else 94; bx = K.RIM if e == 0 else 94 - K.RIM
        K.polyline(img, [(x0, 19), (x0 + s * 19, 19), (x0 + s * 19, 31), (x0, 31)], line)
        a0, a1 = (-math.pi / 2, math.pi / 2) if e == 0 else (math.pi / 2, 3 * math.pi / 2)
        K.polyline(img, K.poly_arc(x0 + s * 19, 25, 6, a0, a1), line); K.polyline(img, K.poly_arc(bx, 25, 4, a0, a1), line)
        x4 = 4 if e == 0 else 90; ln((x4, 21), (bx, 21)); ln((x4, 29), (bx, 29))
        for y, o in ((19, -1), (31, 1)):
            a, b = K.P(x0 + s * 7, y); c, d = K.P(x0 + s * 8, y + o * .667)
            cv2.rectangle(img, (int(min(a, c)), int(min(b, d))), (int(max(a, c)), int(max(b, d))), line, -1)
            for hx in (11, 14 + 2 / 12, 17 + 4 / 12): ln((x0 + s * hx, y), (x0 + s * hx, y + o * .667))
            ln((x0, y + o * 3), (x0 + s * .75, y + o * 3))
    for x in (0, 28, 38, 56, 66, 94): ln((x, 0), (x, -2.4))
    img = K.paste_rgba(img, logo, 47, 25.0, w_ft=w_logo)
    K.finish(img, '%s/%s.jpg' % (OUT, name)); print(name)
b = N.bgr
if __name__ == '__main__':
    CH, CU, MINT, TAUPE = b((49, 46, 47)), b((200, 130, 66)), b((111, 205, 184)), b((116, 104, 98))
    floor(2027, 'ncaa-2027-final', 'DETROIT', CH, N.WHITE, CU, [TAUPE, CU, MINT], logo27(), 19.0)
    mm = Image.open('/tmp/ncaa/mmlogo.png').convert('RGBA')
    # (no year on them: any later season's)
    CITY = dict(allegiant='LAS VEGAS', lucasoil='INDIANAPOLIS', att='NORTH TEXAS', mercedesbenz='ATLANTA', nrg='HOUSTON', alamodome='SAN ANTONIO',
                statefarmstadium='PHOENIX', superdome='NEW ORLEANS', usbank='MINNEAPOLIS', fordfield='DETROIT')
    for k, c in CITY.items():
        if not sys.argv[1:] or k in sys.argv[1:]:
            floor(0, 'ncaa-final-' + k, c, N.BLACK, N.WHITE, N.BLACK, [N.RBLUE, N.LB, N.RGRAY], mm, 31.0, wood=N.WOOD, stain=N.STAIN)
