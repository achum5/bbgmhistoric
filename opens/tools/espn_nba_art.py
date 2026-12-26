# ESPN'S AND ABC'S NBA OPENING, its art (see espn_nba.py): the room and the
# steel ball off Blender (blender/espn.py), the rest drawn here.
from glow import *
from olib import *

g = np.asarray(Image.open(f"{TMP}/r_room.png").convert("L")).astype("f4") / 255
mid = .30
yy, xx = np.mgrid[0:720, 0:1280].astype("f4")
dark = np.clip(1 - g / mid, 0, 1) ** .95; light = np.clip((g - mid) / (1 - mid), 0, 1) * .42
# (deeper down the walls' far ends and up out of the light)
dark = np.maximum(dark, np.clip(.62 - np.abs(xx - 640) / 640 * .75, 0, 1) * .8); dark = np.maximum(dark, np.clip((200 - yy) / 420, 0, 1))
# (the column, black whatever the color: only what shines on it)
col = np.clip((178 - np.abs(xx - 640)) / 5, 0, 1) * np.clip((545 + 14 * np.sqrt(np.clip(1 - ((xx - 640) / 176) ** 2, 0, 1)) - yy) / 4, 0, 1)
o = np.zeros((*g.shape, 4), "f4"); white = light > dark
o[..., :3] = np.where(white, 1, 0)[..., None]; o[..., 3] = np.maximum(dark, light)
o[..., :3] = o[..., :3] * (1 - col[..., None]) + col[..., None] * (g * .8)[..., None]; o[..., 3] = np.maximum(o[..., 3] * (1 - col), col)
keep(Image.fromarray((o * 255).astype("u1"), "RGBA"), "esn-room", 78)
a = Image.open(f"{TMP}/r_chrome.png").convert("RGBA").resize((420, 420), Image.LANCZOS); keep(a, "esn-ball", 82)

# The league's man, white, for the marks and the tunnel.
n = Image.open(f"{BB}/leagues/nba.png").convert("RGBA"); q = np.asarray(n).astype("f4") / 255
from scipy.ndimage import label
wh = ((q[..., :3].max(-1) - q[..., :3].min(-1)) < .3) & (q[..., 3] > .6); wh[:13] = wh[-13:] = False; wh[:, :13] = wh[:, -13:] = False
lab, k = label(wh); big = np.bincount(lab.ravel())[1:].argmax() + 1
man = (lab == big).astype("f4"); ys, xs = np.nonzero(man); man = man[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
MAN = Image.fromarray((np.asarray(Image.fromarray(man).resize((man.shape[1] * 2, man.shape[0] * 2), Image.BICUBIC)) * 255).clip(0, 255).astype("u1"))
w = Image.new("RGBA", MAN.size, (255, 255, 255, 0)); w.putalpha(MAN); w.save(f"{TMP}/man.png"); w = Image.new("RGBA", MAN.size, (226, 24, 48, 0)); w.putalpha(MAN); w.save(f"{TMP}/man-red.png"); print("man", MAN.size)

CRIM = (1.0, .06, .26)


def badge_mask(s):
    # the man before a ring, open where he stands
    im = Image.new("L", (s, s)); d = ImageDraw.Draw(im); d.ellipse([s * .12, s * .16, s * .88, s * .92], outline=255, width=max(2, int(s * .035)))
    h = int(s * .98); m = MAN.resize((int(h * MAN.width / MAN.height), h), Image.LANCZOS)
    clear = m.filter(__import__("PIL.ImageFilter", fromlist=["x"]).MaxFilter(3)); x = int(s * .5 - m.width * .52)
    im.paste(0, (x, 0), clear); im.paste(255, (x, 0), m); return im


# Down the tunnel: rings of steel, the badge on each side of it, over and over.
L = Light(1280, 720); cx, cy = 640, 360
for r, wd, k in ((470, 7, .5), (440, 2, .8), (300, 5, .45), (180, 3, .5), (92, 3, .9)):
    im = Image.new("L", (2560, 1440)); ImageDraw.Draw(im).ellipse([(cx - r) * 2, (cy - r) * 2, (cx + r) * 2, (cy + r) * 2], outline=255, width=wd * 2)
    m = np.asarray(im.resize((1280, 720), Image.BOX)).astype("f4") / 255; yy, xx = np.mgrid[0:720, 0:1280]; t = np.arctan2(yy - cy, xx - cx)
    L.mask((m * (.35 + .65 * np.clip(np.sin(t * 3 + r), 0, 1))).astype("f4"), CRIM, ((5, .6), (22, .4)), k)
for r, s, kk in ((590, 190, .55), (390, 128, .8), (245, 74, .7), (138, 40, .55)):
    b = badge_mask(s * 2).resize((s, s), Image.LANCZOS)
    for i in range(12):
        an = i * math.tau / 12 + (r % 7) * .1
        m = np.zeros((720, 1280), "f4"); t = Image.new("L", (1280, 720)); p = b.rotate(-math.degrees(an) - 90, resample=Image.BICUBIC, expand=True); t.paste(p, (int(cx + r * math.cos(an) - p.width / 2), int(cy + r * math.sin(an) - p.height / 2)), p)
        L.mask(np.asarray(t).astype("f4") / 255, CRIM, ((6, .5), (26, .35)), kk)
for i in range(24):
    an = (i + .5) * math.tau / 24
    L.lines([[(cx + 110 * math.cos(an), cy + 110 * math.sin(an)), (cx + 900 * math.cos(an), cy + 900 * math.sin(an))]], (.9, .75, .85) if i % 4 == 0 else CRIM, 2.4 if i % 4 == 0 else 1.2, ((6, .5), (24, .3)), .4 if i % 4 == 0 else .3, .6)
L.radial(cx, cy, (.5, .02, .12), 700, .3)
m = np.zeros((720, 1280), "f4"); b = badge_mask(150).resize((86, 86), Image.LANCZOS); m[317:403, 597:683] = np.asarray(b).astype("f4") / 255
yy, xx = np.mgrid[0:720, 0:1280]; L.a *= np.clip((np.hypot(xx - cx, yy - cy) - 70) / 30, 0, 1)[..., None].astype("f4"); L.mask(m, CRIM, ((6, .6), (22, .4)), 1)
keep(L.img(), "esn-tunnel", 80)


def smoke(w, h, seed, oct=6):
    r = np.random.default_rng(seed); o = np.zeros((h, w), "f4"); am = 0
    for i in range(oct):
        c = 2 ** (i + 2); g = Image.fromarray(r.random((max(2, c * h // w + 2), c + 2)).astype("f4")).resize((w, h), Image.BICUBIC); o += np.asarray(g) * .55 ** i; am += .55 ** i
    return o / am


# The black set the night's sign stands in: red smoke low on either side, the
# floor wet under it, a rim of steel round behind.
S = smoke(1280, 720, 6); S2 = smoke(1280, 720, 9); yy, xx = np.mgrid[0:720, 0:1280].astype("f4")
T1 = np.asarray(Image.fromarray(S).resize((1280, 720)))
def cloud(x, y, rx, ry, n):
    # (billows: the noise folded on itself, thinning out away from its middle)
    m = np.exp(-((xx - x) / rx) ** 2 - ((yy - y) / ry) ** 2)
    v = (n - n.mean()) / n.std(); b = 1 - np.abs(np.clip(v * .55, -1, 1))
    return np.clip(m * 1.25 - .28 - .42 * (1 - b) + v * .10, 0, 1)
c = cloud(120, 590, 290, 150, S) + cloud(1170, 520, 300, 220, S2)
c[606:] *= .25; r = c[606 - 114:606][::-1]; c[606:720] += gaussian_filter(r, (3, 1)) * np.linspace(.6, .05, 114)[:, None]
sh = np.clip(np.gradient(gaussian_filter(c, 3))[0] * -26 + .75, .25, 1.5)
L = Light(); L.a += (c * sh)[..., None] * np.array([.95, .05, .10], "f4")
L.lines([[(640 + 600 * math.cos(t / 80 * math.tau), 330 + 420 * math.sin(t / 80 * math.tau)) for t in range(22, 58)]], (.75, .75, .8), 4, ((4, .5), (20, .2)), .5, .5)
L.lines([[(640 + 588 * math.cos(t / 80 * math.tau), 330 + 410 * math.sin(t / 80 * math.tau)) for t in range(25, 50)]], (.4, .4, .45), 1.4, gain=.5)
L.lines([[(0, 606), (1280, 606)]], (.4, .06, .09), 1, ((10, .5),), .35)
for k in range(18): L.lines([[(k * 80 - 80, 720), (300 + k * 40, 606)]], (.12, .12, .13), 1, gain=.25)
keep(L.img(), "esn-set", 80)

F = face("Tall", "League Gothic:wdth@75") + face("LG", "League Gothic:wdth@88") + face("Ar", "Archivo:wdth,wght@112,800") + face("Mn", "JetBrains Mono:wght@700")
ESPN = open(f"{HERE}/src/ESPN_wordmark.svg").read(); ESPN = re.sub(r"<\?xml[^>]*>", "", ESPN)
wm = lambda w, col: f'<img src="file://{HERE}/src/ESPN_wordmark.svg" style="width:{w}px;{col}">'
ABC = f"file://{BB}/bugs/7fe4c1de18a306e7.png"
GL = "color:#fff;text-shadow:0 0 5px #fff,0 0 16px rgba(255,255,255,.85),0 0 46px rgba(255,255,255,.45)"
css = F + f".g{{{GL}}}.a{{position:absolute;white-space:nowrap}}.t{{color:#7fd6cf;text-shadow:0 0 8px rgba(110,220,210,.8)}}"
manimg = lambda h, f="", r="": f'<img src="file://{TMP}/man{r}.png" style="height:{h}px;{f}">'
SV = "background:linear-gradient(180deg,#f0f1f1,#b9bdbd 55%,#7f8585);-webkit-background-clip:text;color:transparent"
up = lambda s, x, y, sz, step, cls: "".join(f'<div class="a {cls}" style="left:{x}px;width:60px;text-align:center;top:{y+i*step}px;font:700 {sz}px/{sz}px Mn">{c}</div>' for i, c in enumerate(s))
LOGO = lambda abc, w: (f'<img src="{ABC}" style="width:{w*.52:.0f}px;filter:invert(0)">' if abc else wm(w, "filter:drop-shadow(0 0 10px rgba(255,20,50,.7))"))


def sign(top, a, b, foot=""):
    # words as tall as they can be drawn, a word on the other, lit
    return f"""<div class=a style="left:0;right:0;top:20px;text-align:center">{top}</div><div class="a g" style="left:0;right:0;text-align:center;top:112px;font:400 150px/130px LG">{a}</div><div class="a g" style="left:0;right:0;text-align:center;top:{112+140 if a else 112}px;font:400 330px/280px Tall">{b}</div>{foot}"""


ring_man = lambda s, c="#e3e5e5", r="": f'<span style="position:relative;display:inline-block;width:{s*.95:.0f}px;height:{s}px;vertical-align:-{s*.08:.0f}px"><svg style="position:absolute;inset:0" width={s*.95:.0f} height={s} viewBox="0 0 95 100"><circle cx=48 cy=54 r=37 fill=none stroke="{c}" stroke-width=4 /></svg>{manimg(s, "position:absolute;left:24%;top:0;filter:drop-shadow(0 0 2px #17191a) drop-shadow(0 0 2px #17191a)", r)}</span>'
emb = lambda abc: f"""<div class=a style="left:86px;top:86px;width:428px;height:428px;border-radius:50%;background:radial-gradient(circle at 40% 30%,rgba(120,160,165,.55),rgba(14,20,22,.9) 62%);box-shadow:0 0 0 12px #aeb9ba,0 0 0 15px #4d5859,0 18px 34px rgba(0,0,0,.8),inset 0 0 40px rgba(0,0,0,.8)"></div>
{manimg(560, "position:absolute;left:44px;top:6px;filter:brightness(.92) drop-shadow(0 6px 10px rgba(0,0,0,.7))")}<div class=a style="right:96px;top:236px;font:400 104px/90px LG;color:#e8eeee;letter-spacing:2px">NBA</div><div class=a style="right:{96 if not abc else 108}px;top:338px">{wm(178, 'filter:grayscale(1) brightness(3)') if not abc else f'<img src="{ABC}" width=96>'}</div>"""
if __name__ == "__main__":
    draw([
        ("esn-court", 900, 620, css, f"""<div class=a style="left:0;right:0;top:8px;text-align:center">{wm(190, 'filter:drop-shadow(0 0 10px rgba(255,20,50,.8))')}</div>
<div class="a g" style="left:120px;top:78px;width:660px;text-align:center;font:400 520px/470px Tall"><span data-w=640>COURT</span></div>{up('NBA', 56, 170, 62, 96, 't')}{up('SIDE', 790, 110, 70, 104, 'g')}<div class=a style="left:42px;top:470px">{manimg(110, 'filter:drop-shadow(0 0 8px #fff)')}</div>""", {"clear": 1, "q": 85}),
        ("esn-sat", 900, 620, css, f'<div class=a style="left:0;right:0;top:0;text-align:center;font:800 40px/90px Ar;color:#fff">{wm(190, "vertical-align:-12px;filter:drop-shadow(0 0 10px rgba(255,20,50,.8))")}<span style="margin:0 22px;font-size:30px">ON</span><img src="{ABC}" width=84 style="vertical-align:-24px"></div><div class="a g" style="left:36px;top:110px;font:400 128px/120px LG"><span style="letter-spacing:9px">SATURDAY</span></div><div class="a g" style="left:0;top:228px;font:400 420px/360px Tall"><span data-w=430>PRIME</span></div><div class=a style="left:436px;top:262px">{manimg(300, "filter:drop-shadow(0 0 10px rgba(255,30,60,.9))", "-red")}</div><div class="a g" style="left:584px;top:228px;font:400 420px/360px Tall"><span data-w=300>TIME</span></div>', {"clear": 1, "q": 85}),
        ("esn-xmas", 900, 620, css, f'<div class=a style="left:0;right:0;top:8px;text-align:center">{wm(190, "filter:drop-shadow(0 0 10px rgba(255,20,50,.8))")}</div><div class="a g" style="left:0;right:0;text-align:center;top:92px;font:400 250px/220px LG">NBA <span style="display:inline-block;width:120px;vertical-align:-30px">{manimg(210, "filter:drop-shadow(0 0 10px rgba(255,30,60,.9))", "-red")}</span></div><div class="a g" style="left:0;right:0;text-align:center;top:320px;font:400 330px/280px Tall"><span data-w=860>CHRISTMAS</span></div>', {"clear": 1, "q": 85}),
        ("esn-emblem", 600, 600, css, emb(0), {"clear": 1, "q": 88, "k": .8}),
        ("esn-emblem-abc", 600, 600, css, emb(1), {"clear": 1, "q": 88, "k": .8}),
        ("esn-bar-xmas", 1266, 258, css, f'<div style="display:flex;align-items:center;justify-content:center;height:258px;gap:22px;font:400 250px/200px Tall"><span data-w=380 style="{SV}">NBA</span><span>{ring_man(190, "#e21830", "-red")}</span><span data-w=640 style="{SV}">CHRISTMAS</span></div>', {"clear": 1, "q": 90, "k": .7}),
        ("esn-bar-nba", 1266, 258, css, f'<div style="display:flex;align-items:center;justify-content:center;height:258px;gap:26px;font:400 250px/200px Tall"><span data-w=380 style="{SV}">NBA</span><span>{ring_man(190)}</span>{wm(430, "filter:grayscale(1) brightness(2.6)")}</div>', {"clear": 1, "q": 90, "k": .7}),
        ("esn-bar-sat", 1266, 340, css, f'<div class=a style="left:250px;top:0;font:700 66px/76px Mn;color:#c3c6c6;letter-spacing:3px">SATURDAY</div><div style="position:absolute;top:74px;left:0;right:0;display:flex;align-items:center;justify-content:center;height:266px;gap:14px;font:400 290px/240px Tall"><span data-w=390 style="{SV}">PRIME</span><span>{ring_man(200)}</span><span data-w=290 style="{SV}">TIME</span></div>', {"clear": 1, "q": 90, "k": .7}),
    ])
