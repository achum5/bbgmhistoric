# NBC'S AND PEACOCK'S NBA OPENING, its art (see nbc.py).
from glow import *
from olib import *

rng = random.Random(8)
BLUE, PINK, RED = (.16, .22, 1.0), (1.0, .12, .55), (1.0, .10, .16)

# Bands of light on the slant, as through a lens held against them.
L = Light()
for k, (x, w, c, g) in enumerate([(360, 80, (.95, .25, .9), .8), (520, 18, (1, .7, .95), .9), (760, 210, (1.0, .1, .22), .55), (930, 40, (.9, .1, .5), .5), (1080, 16, (.3, .35, 1), .8), (170, 120, (.2, .15, .8), .45), (1190, 60, (.12, .1, .5), .5)]):
    m = Image.new("L", (1280, 720)); ImageDraw.Draw(m).polygon([(x - w / 2 - 330, -20), (x + w / 2 - 330, -20), (x + w / 2 + 330, 740), (x - w / 2 + 330, 740)], fill=255)
    m = gaussian_filter(np.asarray(m).astype("f4") / 255, 5 + w * .10)
    if w > 100:  # fine threads in the wide ones
        y, xx = np.mgrid[0:720, 0:1280]; t = xx - y * .868
        m = m * (.45 + .55 * np.interp(t % 97, np.arange(97), gaussian_filter(np.random.default_rng(k).random(97), .8, mode="wrap") ** 2 * 2.4)).astype("f4")
    L.mask(m.astype("f4"), c, ((40, .25),), g)
L.lines([[(x, -10), (x + 90 + 60 * math.sin(k), 300), (x - 60, 740)] for k, x in enumerate(range(960, 1290, 26))], (.55, .5, 1), 1.4, gain=.35)
L.lines([[(-20, 430), (150, 380), (300, 240), (330, -20)]], (.1, .8, .5), 8, ((8, .8), (30, .4)), .35, 3)
keep(L.img(), "nbc-bands", 80)

# Down the tunnel: threads from its far end, red on the left, blue on the right.
L = Light(); cx, cy = 640, 350
L.radial(cx, cy, (.5, .08, .6), 420, .35); L.radial(300, 330, (.7, .02, .2), 520, .35); L.radial(990, 330, (.12, .12, .8), 520, .4); L.radial(cx, cy, (.9, .6, 1), 34, .8)
for side in (0, 1):
    for b in range(3):
        ls, ws = [], []
        for k in range(46):
            a = rng.uniform(math.pi / 2, 3 * math.pi / 2) if side == 0 else rng.uniform(-math.pi / 2, math.pi / 2)
            r0 = rng.uniform(40, 500); r1 = r0 + rng.uniform(60, 420)
            ls.append([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a))]); ws.append(rng.uniform(.8, 1 + r0 / 160))
        L.lines(ls, mix(PINK, RED, b / 2) if side == 0 else mix((.45, .2, 1), BLUE, b / 2), ws, ((4, .5), (18, .3)), .5, 1.2)
# rows of lamps round it, a ring behind a ring, shaped as the league's badge
for i, s in enumerate((.18, .27, .40, .60, .90, 1.35)):
    pts = []
    for k in range(int(70 + 60 * s)):
        t = k / int(70 + 60 * s) * 4 * 1.0
        w, h, r = 230 * s, 470 * s, 120 * s; P0 = 2 * (w + h)
        q = t / 4 * P0
        if q < w: x, y = -w / 2 + q, -h / 2
        elif q < w + h: x, y = w / 2, -h / 2 + q - w
        elif q < 2 * w + h: x, y = w / 2 - (q - w - h), h / 2
        else: x, y = -w / 2, h / 2 - (q - 2 * w - h)
        if abs(x) > w / 2 - r and abs(y) > h / 2 - r:
            ox, oy = math.copysign(w / 2 - r, x), math.copysign(h / 2 - r, y); d = math.hypot(x - ox, y - oy) or 1; x, y = ox + (x - ox) / d * r, oy + (y - oy) / d * r
        pts.append((cx + x * 1.5, cy + y * 1.05))
    e = 1.2 + 2.2 * s
    for sd in (0, 1):
        L.lines([[(x - e, y), (x + e, y)] for x, y in pts if (x > cx) == bool(sd)], (.6, .7, 1) if sd else (1, .45, .6), 2 * e, ((5, .7), (16, .3)), .75)
keep(L.img(), "nbc-tunnel", 78)

# The set behind the marks: red to the left and below, blue up on the right.
L = Light(); L.radial(80, 520, (.5, .02, .14), 640, .55); L.radial(1230, 60, (.05, .2, .62), 620, .65); L.radial(700, 640, (.32, .02, .25), 500, .4)
L.lines([[(640 + r * math.cos(a), 330 + r * .8 * math.sin(a)), (640 + (r + w) * math.cos(a), 330 + (r + w) * .8 * math.sin(a))] for a, r, w in ((rng.uniform(0, math.tau), rng.uniform(320, 760), rng.uniform(20, 130)) for _ in range(150))], (.75, .15, .5), 2, ((4, .5),), .16, 2.2)
keep(L.img(), "nbc-set", 80)

# Sunday's: beams of blue light on a dark floor.
L = Light(); L.radial(640, 250, (.03, .14, .5), 620, .7); L.radial(640, 380, (.1, .35, .9), 330, .3, sy=.35)
for k in range(-9, 10):
    a = k * .15
    L.lines([[(640 + k * 40, 430), (640 + k * 40 + math.sin(a) * 1500, 430 + 420)]], (.12, .4, 1), 2.2, ((6, .6), (26, .3)), .42)
    if k % 2 == 0:
        L.lines([[(640 + k * 58, 330), (640 + k * 130, -40)]], (.1, .35, 1), 5, ((14, .7), (50, .35)), .22, 4)
L.lines([[(60 + 1160 * i, 30), (60 + 1160 * i, 690)] for i in (0, 1)] + [[(0, 430), (1280, 430)]], (.2, .55, 1), 2, ((5, .6), (22, .4)), .4)
for r in (140, 300, 480):
    L.lines([[(640 + r * 1.6 * math.cos(t / 60 * math.tau), 560 + r * .36 * math.sin(t / 60 * math.tau)) for t in range(61)]], (.12, .45, 1), 1.6, gain=.3)
keep(L.img(vignette=.45), "nbc-sunday", 80)

# The home of a game with no picture of its city: a town's lights at night.
L = Light(); L.radial(640, 460, (.10, .10, .22), 900, .9, sy=.5); r2 = random.Random(3)
for _ in range(330):
    x = r2.uniform(0, 1280); y = 440 + abs(r2.gauss(0, 95)); c = r2.choice([(1, .62, .25), (1, .75, .45), (.75, .85, 1), (1, .25, .2)]); s = r2.uniform(.6, 1.7) * (1 + (y - 440) / 160)
    L.lines([[(x - s, y), (x + s, y)]], c, 2 * s, ((5, .6), (18, .3)), 1.5 * r2.random(), .8)
for _ in range(26):
    x = r2.uniform(60, 1220); w = r2.uniform(22, 62); h = r2.uniform(50, 270) * math.exp(-((x - 640) / 420) ** 2)
    pts = [(x + i * 7 - w / 2, 440 - j * 9) for i in range(int(w / 7)) for j in range(int(h / 9)) if r2.random() < .42]
    if pts: L.lines([[(a - 1, b), (a + 1, b)] for a, b in pts], r2.choice([(1, .8, .5), (.8, .9, 1)]), 2.4, ((4, .4),), .95)
keep(L.img(vignette=.4), "nbc-night", 78)

# The league's mark: the player white, its two fields in the colors of the set.
n = Image.open(f"{BB}/leagues/nba.png").convert("RGBA").resize((450, 1024), Image.LANCZOS); a = np.asarray(n).astype("f4") / 255
sat = a[..., :3].max(-1) - a[..., :3].min(-1); y, x = np.mgrid[0:1:1024j, 0:1:450j]
field = np.clip((sat - .12) / .35, 0, 1)
c1 = np.stack([.06 + .10 * y, .42 - .30 * y, .75 - .18 * y], -1); c2 = np.stack([.86 + .06 * y, .52 - .42 * y, .42 - .02 * y], -1); lb = np.stack([.80 * y ** 2 + .04, .45 - .38 * y, .74 - .36 * y], -1)
t = np.clip((x - .35) / .3, 0, 1)[..., None]; col = lb * (1 - t) + c2 * t
im = col * field[..., None] + 1 * (1 - field[..., None])
# (its white rim off: what is white and reached from the edge)
from scipy.ndimage import label, binary_dilation, sobel
wh = (field < .5) & (a[..., 3] > .5); lab, k = label(wh)
rim = np.isin(lab, np.unique(np.r_[lab[512, :14], lab[512, -14:]])[1:]) if True else wh
rim[60:-60, 30:-30] &= False
alpha = a[..., 3] * (1 - gaussian_filter(rim.astype("f4"), .8))
keep(Image.fromarray((np.concatenate([im, alpha[..., None]], -1) * 255).clip(0, 255).astype("u1"), "RGBA").resize((300, 683), Image.LANCZOS), "nbc-nba", 88)
# Drawn in lamps, before it is lit.
man = np.where(wh & ~rim, 1.0, 0).astype("f4"); man = np.asarray(Image.fromarray(man).resize((300, 683), Image.BILINEAR)); e = np.clip(np.hypot(sobel(gaussian_filter(man, 1.2), 0), sobel(gaussian_filter(man, 1.2), 1)) / 2.4, 0, 1)
L = Light(700, 860); m = np.zeros((860, 700), "f4"); m[88:88 + 683, 200:500] = e
xs = np.linspace(0, 1, 700)[None, :, None]
L.mask(m, (1, 1, 1), ((4, .8), (16, .5)), .9)
for gx, g in ((60, .5), (120, .35)):
    im2 = Image.new("L", (1400, 1720)); ImageDraw.Draw(im2).rounded_rectangle([(200 - gx) * 2, (88 - gx * .5) * 2, (500 + gx) * 2, (771 + gx * .5) * 2], radius=(110 + gx) * 2, outline=255, width=5); L.mask(np.asarray(im2.resize((700, 860), Image.BOX)).astype("f4") / 255, (1, 1, 1), ((4, .8), (16, .5)), g)
L.a *= (1 - xs) * np.array([1.2, .25, .5]) + xs * np.array([.35, .5, 1.3])
keep(L.clear(), "nbc-lamps", 80)

F = face("LG", "League Gothic:wdth@100") + face("LGC", "League Gothic:wdth@80") + face("Mon", "Montserrat:wght@700") + face("Wide", "Archivo:wdth,wght@112,900")
PEA = f"file://{BB}/bugs/b9dbde8538e0f060.png"; PCK = f"file://{BB}/bugs/f1ea564d445c5588.png"; NBA = f"file://{BB}/leagues/nba.png"
css = F + ".r{display:flex;align-items:center;justify-content:center}.w{color:#fff;text-transform:uppercase;line-height:.86;filter:drop-shadow(0 4px 14px rgba(0,0,0,.55))}"
SN = "background:linear-gradient(180deg,#fff 30%,#a9c3e8 70%,#5f83bd);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 2px 0 #8fb0dd) drop-shadow(0 6px 0 #15336b) drop-shadow(0 0 24px rgba(40,120,255,.55))"
if __name__ == "__main__":
    draw([
        ("nbc-lockup", 760, 110, css, f'<div class=r style="height:110px;gap:18px"><img src="{PEA}" height=66><span style="font:700 78px/78px Mon;color:#fff;letter-spacing:-2px">NBC</span><i style="width:3px;height:74px;background:#fff;margin:0 8px"></i><img src="{PCK}" height=76 style="margin-top:12px"></div>', {"clear": 1, "q": 88}),
        ("nbc-coast", 900, 640, css, f'<div class=r style="height:150px"><img src="{PEA}" height=140></div><div class="r w" style="font:400 272px/214px LG;margin-top:22px"><span data-w=890>COAST 2 COAST</span></div><div class="r w" style="font:400 272px/214px LG;margin-top:14px;gap:26px"><span data-w=590>TUESDAY</span><img src="{NBA}" height=196 style="margin-top:-6px"></div>', {"clear": 1, "q": 88}),
        ("nbc-monday", 1000, 420, css, f'<div class=r style="height:150px"><img src="{PCK}" height=128></div><div class="r w" style="font:400 262px/214px LG;margin-top:22px;gap:24px;white-space:nowrap"><img src="{NBA}" height=200><span data-w=850>NBA MONDAY</span></div>', {"clear": 1, "q": 88}),
        ("nbc-snb", 1240, 640, css, f'<div class=r style="height:150px"><img src="{PEA}" height=142></div><div class=r style="font:900 178px/160px Wide;letter-spacing:-6px;white-space:nowrap;margin-top:12px"><span data-w=1180 style="{SN}">SUNDAY NIGHT</span></div><div class=r style="font:900 122px/112px Wide;letter-spacing:-1px;margin-top:6px"><span data-w=900 style="{SN}">BASKETBALL</span></div><div class=r style="margin-top:22px"><img src="{NBA}" height=150></div>', {"clear": 1, "q": 88}),
    ])
