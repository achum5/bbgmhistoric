# FOX'S, CBS'S, BIG TEN NETWORK'S, NBC'S, TNT'S and MARCH MADNESS'S college
# openings, their art (see college.py): off stills of last season's (project
# files threads/broadcast-opens, C1.jpg and C2.jpg).
import base64, math, random, re
from olib import *

N = f"{BB}/college/networks/art"
b64 = lambda f: f"data:image/{'svg+xml' if f.endswith('svg') else 'png'};base64," + base64.b64encode(open(f, "rb").read()).decode()
F = "".join([face("Grad", "Graduate"), face("Mont", "Montserrat:wght@800"), face("Mont6", "Montserrat:wght@600"), face("BigS", "Big Shoulders Display:wght@900"), face("Wide", "Archivo:wdth,wght@112,800"), face("Fig", "Figtree:wght@800")])
random.seed(11)

# ---- FOX: white boards laid slant, bands of blue and orange round it
FX = open(f"{HERE}/src/fox-sports-1.svg").read()
# (its FOX by itself: the parts of the drawing over its SPORTS)
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.svgLib.path import parse_path
rec = RecordingPen(); parse_path(re.findall(r'<path d="([^"]+)"', FX)[1], rec); parse_path(re.findall(r'<path d="([^"]+)"', FX)[2], rec)
subs, cur = [], []
for op in rec.value:
    if op[0] == "moveTo" and cur:
        subs.append(cur); cur = []
    cur.append(op)
subs.append(cur); pen = SVGPathPen(None); box = BoundsPen(None)
for v in subs:
    r = RecordingPen(); r.value = v; b_ = BoundsPen(None); r.replay(b_)
    if b_.bounds and 66 < b_.bounds[1] < 104 and b_.bounds[0] > 40 and b_.bounds[2] < 150 and b_.bounds[3] < 113 and b_.bounds[3] - b_.bounds[1] > 6:
        r.replay(pen); r.replay(box)
FOX, FB = pen.getCommands(), box.bounds; print("FOX", FB)
boards = ""
for r in range(-4, 34):
    x = -400 + random.uniform(-200, 0)
    while x < 2300:
        w = random.uniform(150, 330); g = random.randint(206, 246); boards += f'<rect x="{x:.0f}" y="{r*46}" width="{w:.0f}" height="45" fill="rgb({g-6},{g-2},{g+3})"/>'; x += w + 1.5
line = "#1c3a5c"
foxwall = f'''<svg width="1920" height="1080" style="background:#c3cad2"><g transform="rotate(-12 960 540)">{boards}</g><g fill="none" stroke="{line}" stroke-width="7"><path d="M930 -20L1010 1100"/><circle cx="1960" cy="330" r="250"/><circle cx="1990" cy="560" r="430"/><circle cx="-60" cy="640" r="330"/><path d="M-20 1010H70V700"/></g><rect width="1920" height="1080" fill="url(#v)"/><defs><radialGradient id="v" cx=".5" cy=".45" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#23405f" stop-opacity=".45"/></radialGradient><linearGradient id="l" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#e9fbff"/><stop offset=".5" stop-color="#9be4ff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><rect width="1920" height="110" fill="url(#l)"/></svg>'''


def arcs(seed, lo, hi, n, fat):
    random.seed(seed); o = ""
    for _ in range(n):
        r = random.uniform(lo, hi); a = random.uniform(0, 360); ln = random.uniform(18, 110); c = random.choice(["#0f5b8f", "#0f5b8f", "#0d2c4a", "#1583d8", "#f79a2c", "#f79a2c", "#ffffff", "#2fb7e8", "#e9743a"])
        w = random.choice(fat) if c in ("#0f5b8f", "#0d2c4a", "#1583d8") else random.choice((3, 5, 9))
        p = [(600 + r * math.cos(math.radians(a + t)), 600 + r * math.sin(math.radians(a + t))) for t in (0, ln)]
        d = f"M{p[0][0]:.1f} {p[0][1]:.1f}A{r:.1f} {r:.1f} 0 {int(ln>180)} 1 {p[1][0]:.1f} {p[1][1]:.1f}"
        o += f'<path d="{d}" stroke="rgba(10,25,45,.28)" stroke-width="{w}" transform="translate(9 14)"/><path d="{d}" stroke="{c}" stroke-width="{w}"/>'
    return f'<svg width="1200" height="1200"><g fill="none">{o}</g></svg>'


slab = "font-family:Grad;text-transform:uppercase;line-height:.92"
sign = f'''<div style="position:absolute;inset:20px;border:26px solid;border-image:linear-gradient(200deg,#0a3f93,#1a8be8 45%,#0b4fae) 1;background:linear-gradient(180deg,#f4f7fa,#d8dee6);box-shadow:0 18px 40px rgba(8,25,50,.55)"></div>
<svg style="position:absolute;left:80px;top:84px" width="600" height="228" viewBox="{{VB}}" preserveAspectRatio="none"><defs><linearGradient id="g" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#1fa0ff"/><stop offset="1" stop-color="#0a4db0"/></linearGradient></defs><path d="{FOX}" fill="url(#g)"/></svg>
<div style="position:absolute;left:80px;top:344px;width:600px;height:9px;background:#0f56b5"></div>
<div style="position:absolute;left:80px;top:366px;width:600px;{slab};font-size:142px;color:#0b4ba6;-webkit-text-stroke:9px #0b4ba6"><span data-w="590">College</span></div>
<div style="position:absolute;left:80px;top:492px;width:600px;{slab};font-size:176px;color:#0a3f93;-webkit-text-stroke:12px #0a3f93"><span data-w="588">Hoops</span></div>'''
hoops = f'<div style="position:absolute;left:30px;top:30px;{slab};font-size:560px;color:#fff;-webkit-text-stroke:34px #fff"><span data-w="1680">Hoops</span></div><div style="position:absolute;left:30px;top:30px;{slab};font-size:560px;color:#04305a;-webkit-text-stroke:14px #04305a"><span data-w="1680">Hoops</span></div>'

# ---- CBS: the arena's board, and its plate
eye = f'<img src="{b64(N + "/mm-cbs-mark.png")}" style="height:1em;filter:brightness(0) saturate(100%) invert(19%) sepia(88%) saturate(2700%) hue-rotate(210deg)">'
cbsplate = f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,#fff,#e2e6ec 70%,#c4cad3);border:3px solid #9aa3b0"></div><div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:14px;font:70px Mont6;color:#1547b0;-webkit-text-stroke:1.6px #1547b0">{eye}<span>CBS SPORTS</span></div>'
cbstag = f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:12px;font:76px Mont;color:#fff"><img src="{b64(N + "/mm-cbs-mark.png")}" style="height:80px"><span>CBS</span></div>'
planks = "".join(f'<rect x="0" y="{y}" width="900" height="2.5" fill="#000" opacity=".28"/><rect x="0" y="{y+3}" width="900" height="1.5" fill="#fff" opacity=".12"/>' for y in range(48, 500, 50)) + "".join(f'<rect x="{random.uniform(40,860):.0f}" y="{y}" width="2.5" height="50" fill="#000" opacity=".28"/>' for y in range(0, 500, 50) for _ in range(2))
cbswood = f'<svg width="900" height="500"><rect width="900" height="500" fill="url(#w)"/><defs><linearGradient id="w" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></linearGradient></defs>{planks}</svg>'

# ---- Big Ten Network: ragged planks (dark between, lit at their tops)
btn = ""
for i in range(6):
    y = 8 + i * 56
    btn += f'<rect x="0" y="{y+48}" width="700" height="9" fill="#050a18" opacity=".85"/><rect x="0" y="{y}" width="700" height="3" fill="#fff" opacity=".3"/><rect x="0" y="{y}" width="700" height="48" fill="url(#p)"/>'
btn = f'<svg width="700" height="340"><defs><linearGradient id="p" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></linearGradient></defs>{btn}</svg>'
B1G = re.sub(r'(<svg[^>]*?) height="[^"]*"', r"\1", open(f"{HERE}/src/Big_Ten_Conference_logo.svg").read())
btnplate = f'''<div style="position:absolute;inset:0;background:linear-gradient(145deg,#5c86a8,#1d3d5c 40%,#0e2438 70%,#6f9dbd);box-shadow:inset 0 0 0 4px rgba(255,255,255,.35)"></div><div style="position:absolute;inset:24px;background:radial-gradient(80% 80% at 50% 35%,#fff,#dfe5ea 70%,#b9c3cc)"></div>
<div style="position:absolute;left:62px;top:112px;width:396px">{B1G.replace("<svg", '<svg style="width:396px;height:auto;display:block"')}</div><div style="position:absolute;left:62px;top:276px;width:396px;font:84px Fig;color:#55606b;line-height:1"><span data-w="396">NETWORK</span></div>'''
btnfloor = '<div style="position:absolute;left:0;top:60px;width:1920px;height:240px;background:radial-gradient(38% 60% at 50% 55%,#fff,rgba(220,235,250,.75) 45%,rgba(120,170,220,0) 80%)"></div>' + "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};box-shadow:0 0 14px {c}"></div>' for x, y, w, h, c in [(random.uniform(-100, 520) if i % 2 else random.uniform(1200, 1900), random.uniform(4, 290), random.uniform(120, 460), random.choice((2, 3, 5, 8)), random.choice(("#4fb4ff", "#4fb4ff", "#ff9a2e", "#dff2ff"))) for i in range(44)])

# ---- NBC: a drum on its side, its head to us
drum = '''<svg width="560" height="560" viewBox="0 0 560 560"><defs><linearGradient id="r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#9ba1a8"/><stop offset=".6" stop-color="#eef0f2"/><stop offset="1" stop-color="#5d636a"/></linearGradient><radialGradient id="h" cx=".42" cy=".36" r=".75"><stop offset="0" stop-color="#fbfbf8"/><stop offset=".7" stop-color="#e2e1dc"/><stop offset="1" stop-color="#a9a8a3"/></radialGradient></defs>
<ellipse cx="256" cy="280" rx="236" ry="262" fill="url(#r)"/><ellipse cx="254" cy="280" rx="222" ry="248" fill="#33373c"/><ellipse cx="252" cy="280" rx="217" ry="243" fill="url(#h)"/>LUGS</svg>'''.replace("LUGS", "".join(f'<rect x="-9" y="-20" width="18" height="40" rx="6" fill="#d9dde1" stroke="#555" stroke-width="2" transform="translate({256+243*math.cos(a):.0f} {280+268*math.sin(a):.0f}) rotate({math.degrees(a):.0f})"/>' for a in [i * math.tau / 10 + .3 for i in range(10)]))
shell = '<svg width="560" height="560"><defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".2" stop-color="#fff" stop-opacity=".05"/><stop offset=".55" stop-color="#000" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></linearGradient></defs><path d="M256 18C390 18 540 60 540 280S390 542 256 542Z" fill="url(#s)"/><path d="M330 26Q470 280 330 534" fill="none" stroke="#dfe3e8" stroke-width="7" opacity=".8"/></svg>'
bolt = '<svg width="160" height="160"><path d="M10 10L92 62L70 78L150 150L52 96L76 80Z" fill="#ffc81f"/></svg>'

# ---- TNT Sports: the arena out of focus, and its silver plate
blobs = ""
for band, y0, y1, n in (("seat", 200, 640, 90), ("rail", 560, 720, 26)):
    for _ in range(n):
        x, y = random.uniform(-80, 1920), random.uniform(y0, y1); c = random.choice(["#c4162c", "#e8c14b", "#2458b0", "#7aa7d8", "#f3f3f3", "#8d1330", "#143a7a", "#d8872f", "#5b2a86"])
        w, h = (random.uniform(60, 170), random.uniform(40, 80)) if band == "seat" else (random.uniform(200, 380), 74)
        blobs += f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;background:{c};opacity:.8;transform:rotate({random.uniform(-14,14) if band=="seat" else 0:.0f}deg)"></div>'
tntbg = f'<div style="position:absolute;inset:-60px;filter:blur(15px)"><div style="position:absolute;inset:0;background:linear-gradient(180deg,#15131a,#3a2f3d 22%,#6b4b4a 55%,#c08a5a 68%,#e6c9a0 78%,#d8a878)"></div>{blobs}{"".join(f"<div style=\'position:absolute;left:{x}px;top:{70+abs(x-960)*.09:.0f}px;width:150px;height:60px;border-radius:30px;background:#fff;box-shadow:0 0 70px 20px rgba(230,240,255,.8)\'></div>" for x in range(20,2000,260))}<div style="position:absolute;left:0;top:880px;width:2040px;height:320px;background:linear-gradient(180deg,#f5e2c4,#d9a56f)"></div></div><div style="position:absolute;inset:0;background:radial-gradient(75% 80% at 50% 45%,transparent 40%,rgba(10,5,20,.55))"></div>'
pill = lambda s: f'<div style="position:absolute;inset:6px;border-radius:200px;background:linear-gradient(180deg,#fff,#8d9097 30%,#efeff1 55%,#6b6e75)"></div><div style="position:absolute;inset:20px;border-radius:200px;background:#2a2b30"></div><div style="position:absolute;inset:26px;border-radius:200px;background:linear-gradient(180deg,#f3f3f4,#cfd0d4 60%,#a9abb1)"></div><div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:112px Wide;color:#17181c;letter-spacing:4px;text-shadow:0 2px 0 #fff">{s}</div>'
tntmark = f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:22px;font:84px Fig;color:#fff;text-shadow:0 3px 10px rgba(0,0,0,.6)"><img src="{b64(N + "/mm-tnt-mark.png")}" style="height:150px;filter:drop-shadow(0 3px 8px rgba(0,0,0,.5))"><span>SPORTS</span></div>'

# ---- March Madness: walls of what a crowd shouts, and the painted floor
WORDS = "LET'S GO!|MADNESS|DEFENSE|TEAMWORK!|GAME TIME|PASSION|BIG DANCE|OMG!|LOUD|FAST BREAK|BUCKETS|ONE SHINING|UPSET|SWISH|AUTOMATIC|GET LOUD|BRACKET|CLUTCH".split("|")


def crowd():
    o = ""; y = -10
    while y < 470:
        h = random.choice((44, 62, 84, 110)); x = random.uniform(-200, 0)
        while x < 1100:
            w = random.choice(WORDS); k = len(w) * h * .43; a = random.choice((.34, .22, .5, .16)); c = random.choice(("0,0,0", "0,0,0", "255,255,255"))
            o += f'<div style="position:absolute;left:{x:.0f}px;top:{y}px;font:{h}px/1 BigS;color:rgba({c},{a if c=="0,0,0" else a*.55});white-space:nowrap">{w}</div>'; x += k + 16
        y += h * .84
    return o + '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.12),transparent 30%,rgba(0,0,0,.35))"></div>'


mmfloor = '<div style="position:absolute;inset:0;background:linear-gradient(180deg,#cfe0ea,#f3f8fb 40%,#e3edf3)"></div><svg style="position:absolute;inset:0" width="1920" height="330"><g fill="none" stroke="#10151b" stroke-width="7"><path d="M-40 40Q960 -34 1960 40"/><ellipse cx="330" cy="215" rx="330" ry="70"/><path d="M330 146Q620 96 900 150" stroke-dasharray="26 20"/><path d="M960 6L1010 330"/><ellipse cx="1660" cy="190" rx="300" ry="60"/><path d="M1420 60L1780 330"/></g></svg>'
mmstar = f'<svg style="position:absolute;inset:0" width="1920" height="1080"><rect width="1920" height="1080" fill="#e9e9e8"/><path d="M1000 0H1920V1080H1240L700 600Z" fill="#f4f4f3"/><path d="M700 600L1240 1080H640L380 820Z" fill="#d3d4d4"/><path d="M820 0H1010L1050 200L760 420Z" fill="#c9cacb"/><path d="M1000 60L1400 520L720 1080" fill="none" stroke="#fff" stroke-width="26"/></svg>'

LITE = ("190,200,225", "240,225,200", "120,140,190")
arena = f'<div style="position:absolute;inset:-60px;filter:blur(11px)"><div style="position:absolute;inset:0;background:radial-gradient(75% 60% at 50% 78%,#c89b63,#4a4350 42%,#161a26 78%)"></div>{"".join(f"<div style=\'position:absolute;left:{random.uniform(0,2040):.0f}px;top:{random.uniform(150,700):.0f}px;width:{s}px;height:{s}px;border-radius:50%;background:rgba({random.choice(LITE)},{random.uniform(.2,.65):.2f})\'></div>" for s in [random.choice((8,12,18,26)) for _ in range(700)])}{"".join(f"<div style=\'position:absolute;left:{x}px;top:{60+abs(x-1020)*.06:.0f}px;width:90px;height:34px;border-radius:20px;background:#fff;box-shadow:0 0 60px 14px rgba(200,220,255,.7)\'></div>" for x in range(60,2000,220))}</div><div style="position:absolute;inset:0;background:radial-gradient(80% 80% at 50% 45%,transparent 40%,rgba(0,0,0,.6))"></div>'

if __name__ == "__main__":
    draw([
        ("col-arena", 1920, 1080, "", arena, {"k": .5, "q": 74}),
        ("fox-wall", 1920, 1080, "", foxwall, {"k": 2 / 3, "q": 78}),
        ("fox-arcs1", 1200, 1200, "", arcs(3, 330, 460, 34, (10, 18, 30)), {"clear": 1, "k": 2 / 3, "q": 78}),
        ("fox-arcs2", 1200, 1200, "", arcs(8, 440, 590, 40, (14, 26, 44)), {"clear": 1, "k": 2 / 3, "q": 78}),
        ("fox-sign", 760, 760, F, sign.replace("{VB}", f"{FB[0]} {FB[1]} {FB[2] - FB[0]} {FB[3] - FB[1]}"), {"clear": 1, "k": .8, "q": 84}),
        ("fox-hoops", 1760, 580, F, hoops, {"clear": 1, "k": .5, "q": 80}),
        ("cbs-plate", 640, 118, F, cbsplate, {"q": 86}),
        ("cbs-tag", 340, 110, F, cbstag, {"clear": 1, "q": 86}),
        ("cbs-wood", 900, 500, "", cbswood, {"clear": 1, "k": .8, "q": 78}),
        ("btn-planks", 700, 340, "", btn, {"clear": 1, "k": .8, "q": 80}),
        ("btn-plate", 520, 460, F, btnplate, {"q": 86}),
        ("btn-floor", 1920, 300, "", btnfloor, {"clear": 1, "k": .5, "q": 78}),
        ("nbc-drum", 560, 560, "", drum, {"clear": 1, "k": .9, "q": 84}),
        ("nbc-shell", 560, 560, "", shell, {"clear": 1, "k": .7, "q": 80}),
        ("nbc-bolt", 160, 160, "", bolt, {"clear": 1, "q": 84}),
        ("tnt-arena", 1920, 1080, "", tntbg, {"k": .5, "q": 78}),
        ("tnt-pregame", 980, 240, F, pill("PREGAME"), {"clear": 1, "k": .9, "q": 84}),
        ("tnt-sports", 640, 170, F, tntmark, {"clear": 1, "k": .9, "q": 84}),
        ("mm-crowd", 1000, 460, F, crowd(), {"clear": 1, "k": .8, "q": 78}),
        ("mm-floor", 1920, 330, "", mmfloor, {"k": 2 / 3, "q": 78}),
        ("mm-star", 1920, 1080, "", mmstar, {"k": .5, "q": 78}),
    ])
