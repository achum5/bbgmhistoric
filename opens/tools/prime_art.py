# PRIME VIDEO'S NBA OPENING, its art (see prime.py): off Alex's recording of the
# Warriors at the Raptors (project files prime.webm) and a still of its title.
# The mark is the one the score bug already has.
import base64, io, math, random
from glow import *
from olib import *

M = Image.open(f"{BB}/bugs/04b914ca3239a62a.png").convert("RGBA")
q = np.asarray(M).astype("f4") / 255
# (its "prime" by itself, white on nothing)
wh = np.clip((q[..., 0] - .25) / .6, 0, 1); wh[:, :372] = 0; wh[:14] = wh[-14:] = 0; wh[:, -20:] = 0
ys, xs = np.nonzero(wh > .5); wh = wh[ys.min() - 2:ys.max() + 3, xs.min() - 2:xs.max() + 3]
pr = np.ones((*wh.shape, 4), "f4"); pr[..., 3] = wh; PR = Image.fromarray((pr * 255).astype("u1"), "RGBA")


def data(im):
    b = io.BytesIO(); im.save(b, "PNG"); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


P_, M_ = data(PR), data(M)


def tufts(w, h, s, line="rgba(0,8,40,.75)", stud="#0a1c4e"):
    """Tufted cloth: stitched in diamonds, a stud at every crossing."""
    return f'''<svg style="position:absolute;inset:0" width="{w}" height="{h}"><defs>
<pattern id="d{s}" width="{s}" height="{s}" patternUnits="userSpaceOnUse"><g fill="none"><path d="M0 0L{s} {s}M{s} 0L0 {s}" stroke="{line}" stroke-width="{s*.035}"/><path d="M0 {s*.03}L{s} {s*1.03}M{s} {s*.03}L0 {s*1.03}" stroke="rgba(255,255,255,.13)" stroke-width="{s*.018}"/></g>
<path d="M{s/2} {s*.08}L{s*.92} {s/2}L{s/2} {s*.92}L{s*.08} {s/2}Z" fill="url(#g{s})"/><circle cx="{s/2}" cy="{s/2}" r="{s*.035}" fill="{stud}"/><circle cx="0" cy="0" r="{s*.035}" fill="{stud}"/><circle cx="{s}" cy="0" r="{s*.035}" fill="{stud}"/><circle cx="0" cy="{s}" r="{s*.035}" fill="{stud}"/><circle cx="{s}" cy="{s}" r="{s*.035}" fill="{stud}"/></pattern>
<linearGradient id="g{s}" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".12"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient></defs><rect width="100%" height="100%" fill="url(#d{s})"/></svg>'''


def marks(w, h, s, n=0):
    o = ""
    for j in range(int(h / s) + 1):
        for i in range(int(w / s) + 1):
            x, y = (i + .5 * (j % 2)) * s + s * .1, j * s * .8 + s * .12
            o += f'<img src="{P_ if (i + j) % 2 else M_}" style="position:absolute;left:{x}px;top:{y}px;width:{s*(.42 if (i+j)%2 else .3)}px">'
            o += f'<div style="position:absolute;left:{x+s*.52}px;top:{y+s*.3}px;width:{s*.22}px;height:3px;background:#dfe9ff;opacity:.8;transform:rotate({35 if i%2 else -35}deg)"></div>'
    return o


# The league's ball in ribs of that cloth, white at their edges.
R = 480
ribs = [f"M{500-R} 500H{500+R}", f"M500 {500-R}V{500+R}", f"M{500-R*.72} {500-R*.70}Q{500-R*.1} 500 {500-R*.72} {500+R*.70}", f"M{500+R*.72} {500-R*.70}Q{500+R*.1} 500 {500+R*.72} {500+R*.70}"]
circle = f"M{500-R+34} 500A{R-34} {R-34} 0 1 0 {500+R-34} 500A{R-34} {R-34} 0 1 0 {500-R+34} 500"
allr = "".join(f'<path d="{p}"/>' for p in ribs + [circle])
hoop = f'''<svg width="1000" height="1000" viewBox="0 0 1000 1000"><defs><clipPath id="c"><circle cx="500" cy="500" r="{R}"/></clipPath><mask id="m"><g fill="none" stroke="#fff" stroke-width="62" clip-path="url(#c)">{allr}</g></mask>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b63d8"/><stop offset="1" stop-color="#0c2a84"/></linearGradient></defs>
<g transform="translate(10 16)" fill="none" stroke="#071238" stroke-width="80" clip-path="url(#c)">{allr}</g>
<g fill="none" stroke="#f3f6fc" stroke-width="80" clip-path="url(#c)">{allr}</g><g mask="url(#m)"><rect width="1000" height="1000" fill="url(#b)"/>
{"".join(f'<image href="{P_ if i%3 else M_}" x="{500+math.cos(a)*(R-34)-34}" y="{500+math.sin(a)*(R-34)-20}" width="68" transform="rotate({math.degrees(a)+90} {500+math.cos(a)*(R-34)} {500+math.sin(a)*(R-34)})"/>' for i in range(14) for a in [i*math.tau/14+.2])}
{"".join(f'<image href="{P_}" x="{x}" y="480" width="66"/><image href="{P_}" x="467" y="{x}" width="66"/>' for x in (190, 330, 600, 740))}</g></svg>'''

panel = f'<div style="position:absolute;left:14px;top:14px;width:900px;height:600px;border-radius:54px;background:#081a55"></div><div style="position:absolute;left:0;top:0;width:900px;height:600px;border-radius:54px;overflow:hidden;background:linear-gradient(150deg,#1f51c2,#0d2f92 55%,#0a2270);border:16px solid #f3f6fc;box-shadow:inset 0 0 60px rgba(0,0,30,.6)">{marks(900,600,300)}</div>'

FL = "".join(f'<div style="position:absolute;left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;border:{b}px solid {c};box-shadow:0 0 {g}px {c}, inset 0 0 {g}px {c}"></div>' for x, y, r, b, c, g in ((1400, 480, 330, 26, "#dbe9ff", 40), (1400, 480, 250, 8, "#78a8ff", 60), (1400, 480, 400, 4, "#4a7cff", 50), (2200, 500, 260, 14, "#c9dcff", 40), (560, 560, 230, 12, "#9fc0ff", 40)))
room = f'''<div style="position:absolute;inset:0;background:linear-gradient(180deg,#0b0c10,#17181d 60%,#0a0b0e)"></div>
<svg style="position:absolute;inset:0" viewBox="0 0 1600 900"><defs><filter id="s"><feDropShadow dx="0" dy="10" stdDeviation="16" flood-opacity=".7"/></filter><linearGradient id="r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d5143a"/><stop offset="1" stop-color="#7e0922"/></linearGradient><linearGradient id="bl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a5be0"/><stop offset="1" stop-color="#081c62"/></linearGradient><linearGradient id="w" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#aeb6c6"/></linearGradient></defs>
<g filter="url(#s)"><circle cx="-60" cy="560" r="620" fill="url(#w)"/><circle cx="180" cy="430" r="560" fill="#14151a"/><circle cx="90" cy="120" r="330" fill="url(#r)"/><circle cx="1180" cy="190" r="560" fill="#16171d"/><path d="M740 -40A560 560 0 0 0 700 420L1120 130Z" fill="url(#bl)"/><path d="M1120 130L1420 -260A560 560 0 0 1 1730 240Z" fill="url(#r)"/><path d="M1120 130L1730 240A560 560 0 0 1 1290 740Z" fill="url(#bl)"/><circle cx="1120" cy="130" r="210" fill="#0f1015"/><circle cx="1690" cy="640" r="260" fill="url(#w)" opacity=".85"/><path d="M-20 200A620 620 0 0 0 470 900H-20Z" fill="url(#w)"/></g></svg>
<div style="position:absolute;left:0;top:560px;width:1600px;height:340px;overflow:hidden;background:#07080b"><div style="position:absolute;left:-600px;top:0;width:2800px;height:900px;transform-origin:50% 0;transform:perspective(700px) rotateX(66deg);background:radial-gradient(circle,#2b2e37 0 3px,transparent 3.6px) 0 0/16px 16px,linear-gradient(180deg,#20242e,#08090c 60%)">{FL}</div><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(190,215,255,.55),rgba(80,120,220,.12) 10%,rgba(0,0,0,0) 30%,rgba(0,0,0,.55))"></div></div>
<div style="position:absolute;left:-60px;top:546px;width:1720px;height:16px;background:linear-gradient(90deg,#8fb4ff,#f4f8ff 40%,#5d86dd);box-shadow:0 0 50px 8px rgba(110,160,255,.7)"></div>
<div style="position:absolute;inset:0;background:radial-gradient(70% 70% at 50% 45%,transparent 50%,rgba(0,0,0,.65))"></div>'''

# The two teams' set: black cloth, tufted, a light on it, gold bits falling.
random.seed(4)
bits = "".join(f'<div style="position:absolute;left:{random.uniform(-40,1600):.0f}px;top:{random.uniform(-40,900):.0f}px;width:{s}px;height:{s*.8:.0f}px;border-radius:50%;background:radial-gradient(circle,rgba(255,214,140,{o:.2f}),rgba(180,120,50,{o*.6:.2f}) 60%,transparent 72%);filter:blur({s/14:.1f}px)"></div>' for _ in range(46) for s, o in [(random.choice((14, 20, 30, 46, 80)), random.uniform(.12, .55))])
cloth = f'''<div style="position:absolute;inset:0;background:radial-gradient(60% 70% at 50% 40%,#3a3c42,#17181b 60%,#08090a)"></div>{tufts(1600,900,150,"rgba(0,0,0,.85)","#c2a263")}{bits}<div style="position:absolute;inset:0;background:radial-gradient(75% 75% at 50% 45%,transparent 45%,rgba(0,0,0,.8))"></div>'''

# The wipe's: long ribs of it, lit, over the team's color.
rib = '<div style="position:absolute;left:-700px;top:-700px;width:3000px;height:2300px;transform:rotate(-32deg);background:repeating-linear-gradient(180deg,rgba(255,255,255,.62) 0 6px,rgba(255,255,255,.2) 20px,rgba(0,0,0,0) 44px,rgba(0,0,0,.45) 74px,rgba(0,0,0,.82) 88px 100px)"></div><div style="position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.3),transparent 40%,rgba(0,0,0,.45))"></div>'
# The card's: the arena's boards out of focus.
wood = '<div style="position:absolute;inset:-40px;filter:blur(9px)"><div style="position:absolute;inset:0;background:repeating-linear-gradient(96deg,#c89a5c 0 34px,#d9ae70 34px 70px,#cfa264 70px 108px,#ddb67c 108px 140px)"></div><div style="position:absolute;left:-300px;top:-900px;width:2300px;height:1500px;border-radius:50%;border:30px solid #26272b"></div><div style="position:absolute;left:0;top:0;width:100%;height:210px;background:#101115"></div></div><div style="position:absolute;inset:0;background:radial-gradient(80% 80% at 50% 50%,rgba(0,0,0,.05),rgba(0,0,0,.5))"></div>'

draw([
    ("prm-room", 1600, 900, "", room, {"q": 82}),
    ("prm-hoop", 1000, 1000, "", hoop, {"clear": 1, "k": .8, "q": 82}),
    ("prm-panel", 920, 620, "", panel, {"clear": 1, "k": .8, "q": 82}),
    ("prm-cloth", 1600, 900, "", cloth, {"k": .8, "q": 78}),
    ("prm-quilt", 960, 240, "", tufts(960, 240, 80, "rgba(0,0,0,.6)", "#0b0c10"), {"clear": 1, "q": 80}),
    ("prm-ribs", 1600, 900, "", rib, {"clear": 1, "k": .6, "q": 74}),
    ("prm-wood", 1280, 720, "", wood, {"k": .6, "q": 74}),
])
m = M.copy(); m.thumbnail((900, 900)); keep(m, "prm-mark", 86)
