# The 2025- NCAA "March Madness" logo as drawn on the 2026 tournament floors:
# geometry from the TV bug (flat), measured in bug px (u); floor plate has no
# network notch. Lettering = Saira Black, width 75, sheared like the logo.
import math, numpy as np
from PIL import Image, ImageDraw, ImageFont
SH = 0.18                     # italic lean (x per y, up = right)
K = 24                        # px per u
X0, Y0 = 1110, 18             # canvas origin (u)
CW, CH = 140, 74
BLACK = (17, 20, 24, 255); RIM = (214, 220, 224, 255); WHITE = (246, 246, 246, 255)
GRAY = (128, 134, 140, 255); DISC = (64, 160, 222, 255); BLUE = (35, 112, 214, 255)
FONT = '/tmp/fonts/Saira.ttf'
def px(x, y): return ((x - X0) * K, (y - Y0) * K)
def lean(x, y, y_ref=75.5): return (x + SH * (y_ref - y), y)
def build():
    im = Image.new('RGBA', (CW * K, CH * K), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # plate: right bracket block (top 31.6), MARCH block (top 33.2), disc ring,
    # left bracket block down to the bottom (75.5); right edge leans
    def plate(o):
        pts = [(1130.6 - o, 75.5 + o), (1130.6 - o, 55 - o), (1135 - o, 55 - o), (1135 - o, 44),
               (1146, 33.2 - o), (1209, 33.2 - o), (1209, 31.6 - o), lean(1233.5 + o, 31.6 - o),
               lean(1233.5 + o, 75.5 + o)]
        d.polygon([px(*p) for p in pts], fill=RIM if o else BLACK)
        r = 8.6 + o
        cx, cy = px(1144.2, 43.8)
        d.ellipse([cx - r * K, cy - r * K, cx + r * K, cy + r * K], fill=RIM if o else BLACK)
    plate(1.0); plate(0)
    # NCAA disc
    cx, cy = px(1144.2, 43.8); r = 7.0 * K
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=DISC)
    return im, d
def text(im, t, x, top, cap, wdth=75):
    f = ImageFont.truetype(FONT, 400); f.set_variation_by_axes([900, wdth])
    g = Image.new('L', (int(400 * len(t)), 700)); ImageDraw.Draw(g).text((40, 40), t, font=f, fill=255)
    g = g.crop(g.getbbox())
    s = cap * K / g.height
    g = g.resize((max(1, round(g.width * s)), round(g.height * s)), Image.LANCZOS)
    sh = SH
    g = g.transform((g.width + int(sh * g.height) + 2, g.height), Image.AFFINE, (1, sh, -sh * g.height, 0, 1, 0), Image.BICUBIC)
    col = Image.new('RGBA', g.size, WHITE); col.putalpha(g)
    X, Y = px(x, top)
    im.alpha_composite(col, (int(X), int(Y)))
def ncaa_word(im):
    f = ImageFont.truetype(FONT, 400); f.set_variation_by_axes([900, 100])
    g = Image.new('L', (2000, 700)); ImageDraw.Draw(g).text((40, 40), 'NCAA', font=f, fill=255); g = g.crop(g.getbbox())
    w = 11.0 * K; s = w / g.width
    g = g.resize((round(g.width * s), round(g.height * s)), Image.LANCZOS)
    g = g.transform((g.width + int(0.3 * g.height) + 2, g.height), Image.AFFINE, (1, 0.3, -0.3 * g.height, 0, 1, 0), Image.BICUBIC)
    g = g.rotate(12, expand=True, resample=Image.BICUBIC)
    col = Image.new('RGBA', g.size, WHITE); col.putalpha(g)
    cx, cy = px(1144.2, 43.8)
    im.alpha_composite(col, (int(cx - g.width / 2), int(cy - g.height / 2)))
def bracket(d, entries_x, out_x, ys, face):
    # face -1: entries on the right, winner to the left; +1 the other way
    w = 1.05 * K
    def L(a, b): d.line([px(*lean(*a)), px(*lean(*b))], fill=BLUE, width=int(w), joint='curve')
    ex, mx, jx = entries_x
    for (y1, y2) in (ys[0:2], ys[2:4]):
        ym = (y1 + y2) / 2
        L((ex, y1), (mx, y1)); L((ex, y2), (mx, y2)); L((mx, y1), (mx, y2))
        L((mx, ym), (jx, ym))
    ya, yb = (ys[0] + ys[1]) / 2, (ys[2] + ys[3]) / 2
    L((jx, ya), (jx, yb)); L((jx, (ya + yb) / 2), (out_x, (ya + yb) / 2))
def dashes(d):
    xs = [(1162, 1167.5), (1169, 1174.5), (1176, 1181.5), (1183, 1188.5), (1190, 1195.5), (1197, 1202.5),
          (1204.5, 1208), (1210.5, 1213.5), (1216, 1218.5), (1221, 1223.5), (1226, 1228.5)]
    for a, b in xs:
        q = [lean(a, 73.2), lean(b, 73.2), lean(b, 71.0), lean(a, 71.0)]
        d.polygon([px(*p) for p in q], fill=GRAY)
    for a in (1148.5, 1152.0):   # the // before MADNESS
        q = [lean(a, 57.3), lean(a + 1.6, 57.3), lean(a + 1.6, 51.6), lean(a, 51.6)]
        q = [(x + (y - 57.3) * -0.55, y) for x, y in q]
        d.polygon([px(*p) for p in q], fill=GRAY)
def make(out=None):
    im, d = build()
    bracket(d, (1229.5, 1222, 1212), 1207, [34.6, 38.8, 45.2, 49.4], -1)
    bracket(d, (1132.5, 1140.5, 1152.5), 1157.5, [59.0, 63.5, 68.0, 72.5], 1)
    dashes(d)
    text(im, 'MARCH', 1153.3, 37.1, 14.4)
    text(im, 'MADNESS', 1160.0, 54.0, 14.4)
    ncaa_word(im)
    im = im.crop(im.getbbox())
    if out: im.save(out)
    return im
if __name__ == '__main__':
    import sys
    make(sys.argv[1] if len(sys.argv) > 1 else '/tmp/ncaa/mmlogo.png')
