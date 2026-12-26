# The ESPN family's college opening, its art (see espn_college.py): the
# balls, the cloth and the wall off Blender (blender/espn.py, into TMP), the
# rest drawn here.
import random, math
import numpy as np
from olib import *


def crop(name, out, size, q=82, dim=1.0, turn=0):
    a = Image.open(f"{TMP}/r_{name}.png")
    a = a.convert("RGBA" if a.mode == "RGBA" else "RGB")
    if turn:
        a = a.rotate(turn, resample=Image.BICUBIC)
    a = a.resize(size, Image.LANCZOS)
    if dim != 1:
        b = np.asarray(a).astype("f4"); b[..., :3] = np.clip(b[..., :3] * dim, 0, 255); a = Image.fromarray(b.astype("u1"), a.mode)
    keep(a, out, q)


crop("white", "esp-ball-white", (720, 720), turn=90)
crop("black", "esp-ball-black", (800, 800), dim=.92)
crop("cloth", "esp-cloth", (1280, 720), 80)
crop("wall", "esp-wall", (1280, 720), 82, .66)
# (The ball's light and seams alone, over a team's color: what is darker than
# its own gray as black, lighter as white.)
g = np.asarray(Image.open(f"{TMP}/r_gray.png").convert("RGBA").resize((640, 640), Image.LANCZOS)).astype("f4") / 255
y = g[..., :3].mean(-1); a = g[..., 3]; mid = .66
dark = np.clip(1 - y / mid, 0, 1) ** .9; light = np.clip((y - mid) / (1 - mid), 0, 1) * .55
o = np.zeros(g.shape, "f4"); o[..., :3] = (light > dark)[..., None]; o[..., 3] = np.maximum(dark, light) * a
keep(Image.fromarray((o * 255).astype("u1"), "RGBA"), "esp-ball-shade", 84)

rng = random.Random(5)


def zig(cx, cy, a, L, n, wd):
    pts = []
    for i in range(n):
        q = (i / (n - 1) - .5) * L * 1.5; o = (1 if i % 2 else -1) * L * rng.uniform(.3, .5)
        pts.append((cx + q * math.cos(a) - o * math.sin(a), cy + q * math.sin(a) + o * math.cos(a)))
    d = ""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        l = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / l * wd, (x1 - x0) / l * wd
        d += f"M{x0+nx:.0f} {y0+ny:.0f}L{x1+nx*.15:.0f} {y1+ny*.15:.0f}L{x1-nx*.5:.0f} {y1-ny*.5:.0f}L{x0-nx:.0f} {y0-ny:.0f}Z"
    return d


zs = "".join(zig(rng.uniform(0, 1280), rng.uniform(0, 720), rng.choice([.5, 2.4, .8, 2.7]) + rng.uniform(-.2, .2), rng.uniform(150, 260), rng.randint(5, 8), rng.uniform(7, 15)) for _ in range(26))
red = f"""<svg width=1280 height=720 style="position:absolute;inset:0"><defs>
<filter id=n x=0 y=0 width=1 height=1><feTurbulence baseFrequency=.8 numOctaves=2 seed=4 /><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  .9 0 0 0 -.42"/></filter>
<radialGradient id=g cx=.42 cy=.35 r=.8><stop offset=0 stop-color="#f4183c"/><stop offset=.55 stop-color="#e80d33"/><stop offset=1 stop-color="#c8052a"/></radialGradient></defs>
<rect width=1280 height=720 fill="url(#g)"/>
<path d="{zs}" fill="#8d001a" opacity=.38 transform="translate(2.4,2.8)"/><path d="{zs}" fill="#ff8a98" opacity=.36 transform="translate(-1.4,-1.8)"/><path d="{zs}" fill="#ef1c3f"/>
<rect width=1280 height=720 filter="url(#n)" opacity=.35 /></svg>"""
# Half the ring drawn, half dashes.
C = 2 * math.pi * 400 / 2
dash = C / 13
ring = f"""<svg width=900 height=900 viewBox="-450 -450 900 900" fill=none stroke="#101012" stroke-width=26><path d="M0 -400A400 400 0 0 0 0 400"/><path d="M0 -400A400 400 0 0 1 0 400" stroke-dasharray="{dash*.52:.1f} {dash*.48:.1f}" stroke-dashoffset="{-dash*.24:.1f}"/></svg>"""


def brush(d, w, k=9, col="#ee1230", seed=1):
    # a dry brush's stroke along a path: its hairs, side by side
    r = random.Random(seed); out = ""
    for i in range(k):
        o = (i - (k - 1) / 2) / k * w
        out += f'<path d="{d}" transform="translate({o*.8+r.uniform(-1,1):.1f},{o*.6+r.uniform(-1,1):.1f})" stroke="{col}" stroke-width="{w/k*r.uniform(1.0,1.9):.1f}" stroke-linecap=round pathLength=100 stroke-dasharray="{r.uniform(90,100):.0f} 100" stroke-dashoffset="{-r.uniform(0,6):.1f}" opacity="{r.uniform(.72,1):.2f}" fill=none />'
    return out


arrow = f"""<svg width=340 height=460 viewBox="0 0 340 460">{brush('M300 440C330 270 240 130 70 88', 34, 11, seed=2)}{brush('M128 24L60 86L150 176', 34, 9, seed=3)}</svg>"""
oval = f"""<svg width=260 height=120 viewBox="0 0 260 120" fill=none stroke="#ee1230" stroke-linecap=round><path stroke-width=6 d="M206 22C140 2 20 12 14 58C10 104 130 116 200 98C262 80 258 28 170 16C120 10 60 16 34 30"/><path stroke-width=3 opacity=.8 d="M30 36C8 66 40 100 120 106C180 110 240 92 246 62"/></svg>"""
# Out from the middle: strokes, most of them short, all bent a little.
st = ""
for k in range(150):
    a = rng.uniform(0, math.tau); r0 = rng.uniform(190, 640); L = rng.uniform(60, 330) * (1.5 if r0 < 400 else .9); b = rng.uniform(-.10, .10)
    x0, y0, x1, y1 = 640 + r0 * math.cos(a), 360 + r0 * math.sin(a), 640 + (r0 + L) * math.cos(a + b), 360 + (r0 + L) * math.sin(a + b)
    mx, my = (x0 + x1) / 2 - (y1 - y0) * b * 1.6, (y0 + y1) / 2 + (x1 - x0) * b * 1.6; w = rng.uniform(1.8, 5.2)
    nx, ny = -(y1 - y0) / L * w, (x1 - x0) / L * w
    st += f"M{x0:.0f} {y0:.0f}Q{mx+nx:.0f} {my+ny:.0f} {x1:.0f} {y1:.0f}Q{mx-nx:.0f} {my-ny:.0f} {x0:.0f} {y0:.0f}Z"
streaks = f'<svg width=1280 height=720><path d="{st}" fill="#e8102e"/></svg>'

SAIRA = face("Big", "Saira:wdth,wght@75,900")
mark = lambda f: re.sub(r"^.*?(<svg)", r"\1 class=mk", re.sub(r"<!--.*?-->", "", open(f"{HERE}/src/{f}").read(), flags=re.S), count=1, flags=re.S)


def badge(net, w, red=False):
    # the ring broken by the words' line, dashes round its foot
    return f"""<div style="position:relative;width:960px;height:680px">
<svg width=960 height=680 viewBox="-480 -330 960 680" fill=none stroke="url(#s)" style="position:absolute;inset:0;filter:drop-shadow(0 5px 0 #6d7075) drop-shadow(0 10px 16px rgba(0,0,0,.6))"><defs><linearGradient id=s gradientUnits=userSpaceOnUse x1=0 y1=-300 x2=0 y2=300><stop offset=0 stop-color="#fff"/><stop offset=1 stop-color="#c9ccd0"/></linearGradient></defs>
<path stroke-width=22 d="M-262 -86A276 276 0 0 1 262 -86"/><path stroke-width=22 d="M-470 104H-256A276 276 0 0 0 256 104H470"/>
<path stroke-width=20 stroke-dasharray="46 27" d="M-268 178A322 322 0 0 0 268 178"/></svg>
<div class=c style="top:128px;color:#ee1230;font:900 74px Big;letter-spacing:2px;transform:scaleX(1.12)">COLLEGE</div>
<div class=c style="top:223px;font:900 206px/200px Big;letter-spacing:-2px"><span id=b style="display:inline-block;background:linear-gradient(#fff 20%,#c6c9ce 85%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 3px 0 #75787d) drop-shadow(0 3px 0 #55585c) drop-shadow(0 8px 12px rgba(0,0,0,.7))">BASKETBALL</span></div>
<div class=c style="top:{452 if w > 250 else 440}px"><div style="width:{w}px;margin:auto">{net}</div></div></div>
<script>const b=document.getElementById('b');document.fonts.ready.then(()=>{{b.style.transform=`scaleX(${{936/b.offsetWidth}})`}})</script>"""


def seal(net, w):
    # the ball's print: a dark shield, all in grays
    return f"""<div style="position:relative;width:560px;height:560px;filter:grayscale(1)"><svg width=560 height=560 style="position:absolute"><path d="M150 40H410L436 92H520V300C520 420 400 480 280 520C160 480 40 420 40 300V92H124Z" fill="#46484c" stroke="#2c2e31" stroke-width=16 stroke-linejoin=round /><path d="M150 40H410L436 92H520V300C520 420 400 480 280 520C160 480 40 420 40 300V92H124Z" fill=none stroke="#8d9095" stroke-width=3 transform="translate(14,14) scale(.95)"/></svg>
<div class=c style="top:{96 if w > 200 else 62}px"><div style="width:{w}px;margin:auto;filter:brightness(4) saturate(0)">{net}</div></div>
<div class=c style="top:186px;font:900 104px/100px Big;color:#d9dbde"><span style="display:inline-block;transform:scaleX(1.18)">COLLEGE</span></div><div class=c style="top:286px;font:900 104px/100px Big;color:#d9dbde"><span style="display:inline-block;transform:scaleX(.98)">BASKETBALL</span></div></div>"""


BC = SAIRA + "body{font-family:Big}.c{position:absolute;left:0;right:0;text-align:center;white-space:nowrap}.mk{width:100%;height:auto;display:block}"
ESPN = mark("ESPN_wordmark.svg"); ESPN = ESPN if "viewBox" in ESPN else re.sub(r'width="([\d.]+)(?:px)?" height="([\d.]+)(?:px)?"', r'viewBox="0 0 \1 \2"', ESPN, count=1); SEC = mark("SEC_Network.svg"); ACC = re.sub(r"#(?!fff)[0-9a-fA-F]{6}", lambda m: "#ffffff" if m[0].lower() < "#5" else m[0], mark("ACC_Network_ESPN_logo.svg"))
if __name__ == "__main__":
    draw([("esp-red", 1280, 720, "", red, {"q": 80}),
          ("esp-ring", 900, 900, "", ring, {"clear": 1, "q": 85}),
          ("esp-arrow", 340, 460, "", arrow, {"clear": 1, "q": 82, "k": .8}),
          ("esp-oval", 260, 120, "", oval, {"clear": 1, "q": 85}),
          ("esp-seal", 560, 560, BC, seal(ESPN, 230), {"clear": 1, "q": 85, "k": .9}),
          ("esp-seal-sec", 560, 560, BC, seal(SEC, 190), {"clear": 1, "q": 85, "k": .9}),
          ("esp-seal-acc", 560, 560, BC, seal(ACC, 190), {"clear": 1, "q": 85, "k": .9}),
          ("esp-streaks", 1280, 720, "", streaks, {"clear": 1, "q": 70}),
          ("esp-badge", 960, 680, BC, badge(ESPN, 290), {"clear": 1, "q": 88}),
          ("esp-badge-sec", 960, 680, BC, badge(SEC, 190), {"clear": 1, "q": 88}),
          ("esp-badge-acc", 960, 680, BC, badge(ACC, 190), {"clear": 1, "q": 88}),
          ("esp-mark", 640, 170, BC, f'<div style="padding:8px">{ESPN}</div>', {"clear": 1, "q": 90}),
          ("esp-mark-sec", 640, 420, BC, f'<div style="padding:8px;width:440px;margin:auto">{SEC}</div>', {"clear": 1, "q": 90}),
          ("esp-mark-acc", 640, 420, BC, f'<div style="padding:8px;width:440px;margin:auto">{ACC}</div>', {"clear": 1, "q": 90})])
