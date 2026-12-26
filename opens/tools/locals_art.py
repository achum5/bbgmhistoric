# THE LOCAL NBA BROADCASTS' openings, their art (see locals.py): each off
# stills of last season's own (project files threads/broadcast-opens, L1 to
# L4.jpg). The teams' marks stood up as things: medal.py.
#   py locals_art.py [part ...]
import base64, io, math, random, sys
from glow import *
from medal import hexa, mark, medal
from olib import *

PEA = f"file://{BB}/bugs/b9dbde8538e0f060.png"
FONTS = "".join([face("Script", "Kaushan Script"), face("Sans", "Montserrat:ital,wght@1,700"), face("Mon", "Montserrat:wght@800"), face("Cond", "Barlow Condensed:wght@700"), face("LG", "League Gothic"), face("Seg", "Barlow Condensed:wght@800"), face("Slab", "Zilla Slab:wght@700"), face("Neon", "Yellowtail"), face("Blk", "Archivo:wdth,wght@125,900"), face("Ital", "Barlow Condensed:ital,wght@1,800"), face("Fig", "Figtree:wght@700")])
PAGES = []
page = lambda name, css, body, **o: PAGES.append((name, o.pop("w", 1920), o.pop("h", 1080), FONTS + css, body, o))


def uri(im):
    b = io.BytesIO(); im.save(b, "PNG"); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def stand(name, t, size=660, q=84, **k):
    keep(medal(mark(t, size), **k), name, q)


# ---- A flag of the team's, in folds, for the seven DAZN makes alike
def cloth(name, t, c0, c1, seed=1, big=1.5, turn=-8, tone=1.0):
    W_, H_ = 1280, 720; r = np.random.default_rng(seed); yy, xx = np.mgrid[0:H_, 0:W_].astype("f4")
    f = np.zeros((H_, W_), "f4")
    for lam, amp in ((760, 1), (430, .62), (240, .22)):
        a = math.radians(-62 + r.uniform(-24, 24)); u = xx * math.cos(a) + yy * math.sin(a); v = -xx * math.sin(a) + yy * math.cos(a)
        f += amp * np.sin(u / lam * math.tau + r.uniform(0, 6) + 1.5 * np.sin(v / (lam * 1.9) * math.tau + r.uniform(0, 6)))
    gy, gx = np.gradient(f)
    m = mark(t, int(W_ * big / 1.6)); m = m.rotate(turn, resample=Image.BICUBIC, expand=True); pad = Image.new("RGBA", (W_, H_)); pad.paste(m, ((W_ - m.width) // 2 - 90, (H_ - m.height) // 2), m)
    a = np.asarray(pad).astype("f4") / 255; X = np.clip(xx + gx * 1500, 0, W_ - 1).astype(int); Y = np.clip(yy + gy * 1500, 0, H_ - 1).astype(int); a = a[Y, X]
    lum = (a[..., :3] @ np.array([.3, .55, .15], "f4")); al = a[..., 3]
    base = hexa(c0)[None, None] * np.ones((H_, W_, 1), "f4"); ink = hexa(c0) * .42 * (1 - lum[..., None]) + hexa(c1) * lum[..., None]
    col = base * (1 - al[..., None]) + ink * al[..., None]
    n = np.clip(.95 + f * .16 - (gx * .75 + gy * .65) * 58, .22, 1.9); weave = 1 + .05 * np.sin(xx * 2.1) * np.sin(yy * 2.1)
    o = col * (n * weave * tone)[..., None] + (np.clip(n - 1.3, 0, 1) * .55)[..., None]
    v = 1 - .45 * np.clip(((xx / W_ - .5) ** 2 * 2.2 + (yy / H_ - .5) ** 2 * 2), 0, 1); keep(Image.fromarray(((o * v[..., None]).clip(0, 1) * 255).astype("u1")), name, 74)


DZ = {"CHO": ("#0b6f76", "#c9d6da"), "MEM": ("#20345f", "#c3cbd6"), "MIN": ("#1b3f86", "#cfd6dc"), "OKC": ("#14698f", "#d2d8dc"), "ORL": ("#1445a6", "#c8ced6"), "IND": ("#0b2c66", "#d3b257"), "LAC": ("#9c1428", "#ccd2da"), "MIL": ("#0c5a2c", "#e2d8b8"), "SAS": ("#2b2d31", "#cfd3d7")}


def flag(k):
    i, (t, (a, b)) = k
    cloth(f"dz-{t.lower()}-cloth", t, a, b, seed=i + 3); stand(f"dz-{t.lower()}", t, 640, side="#8b9198")


def dazn():
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as p:
        list(p.map(flag, enumerate(DZ.items())))
    ring = '''<svg width="1200" height="1200"><defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".3" stop-color="#8f979f" stop-opacity=".8"/><stop offset=".55" stop-color="#eef1f4" stop-opacity=".9"/><stop offset="1" stop-color="#5a626b" stop-opacity=".85"/></linearGradient></defs>
<g fill="none"><circle cx="600" cy="600" r="545" stroke="rgba(0,0,0,.35)" stroke-width="84"/><circle cx="600" cy="600" r="548" stroke="url(#a)" stroke-width="62"/><circle cx="600" cy="600" r="514" stroke="#fff" stroke-opacity=".8" stroke-width="4"/><circle cx="600" cy="600" r="580" stroke="#fff" stroke-opacity=".55" stroke-width="3"/><circle cx="600" cy="600" r="548" stroke="#101317" stroke-opacity=".5" stroke-width="3"/></g></svg>'''
    page("dz-ring", "", ring, w=1200, h=1200, clear=1, k=2 / 3, q=78)
    plate = '<div style="position:absolute;inset:20px;border-radius:50%;background:radial-gradient(circle at 38% 28%,#fff,#d5dade 38%,#8d959d 78%,#5b626a);box-shadow:0 26px 50px rgba(0,0,0,.6),inset 0 -14px 30px rgba(0,0,0,.4),inset 0 8px 14px #fff"></div>'
    page("dz-plate", "", plate, w=700, h=700, clear=1, k=.8, q=78)
    page("dz-lines", "", '<svg width="960" height="1080" style="background:#050607"><g fill="none" stroke="#e9edf0" stroke-width="9"><path d="M-10 180H420V820H-10M-10 300H420M-10 700H420"/><path d="M420 340A170 170 0 0 1 420 680"/><path d="M420 340A170 170 0 0 0 420 680" stroke-dasharray="26 20"/><path d="M-10 60H190Q820 160 820 500T190 960H-10"/><path d="M940 0V1080"/></g></svg>', w=960, k=.6, q=72)


# ---- NBC Sports' four: a wall of the team's things in its colors
def wall(name, t, main, dark, alt, tan, town, nick, box, champs, pic):
    r = random.Random(len(t) * 7 + ord(t[0]))
    sh = "box-shadow:0 12px 20px rgba(0,0,0,.5),inset 0 2px 0 rgba(255,255,255,.25)"
    cab = lambda x, y, w, h, c, inner="": f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};{sh}">{inner}</div>'
    jersey = lambda c, n, s=1: f'<svg viewBox="0 0 100 130" style="position:absolute;left:12%;top:9%;width:76%;height:82%"><path d="M22 6Q30 32 14 40V126H86V40Q70 32 78 6L64 6Q50 26 36 6Z" fill="{c}" stroke="rgba(0,0,0,.35)" stroke-width="2"/><text x="50" y="58" font-family="Cond" font-size="16" text-anchor="middle" fill="{main if c=="#f4f4f2" else "#fff"}">{nick[:8]}</text><text x="50" y="98" font-family="Cond" font-size="42" text-anchor="middle" fill="{main if c=="#f4f4f2" else "#fff"}">{n}</text></svg>'
    pen = "".join(f'<div style="position:absolute;left:14px;top:{12+i*62}px;width:210px;height:52px;clip-path:polygon(0 0,100% 50%,0 100%);background:{c};font:24px/52px Cond;color:#fff;padding-left:14px">{nick}</div>' for i, c in enumerate((main, alt, main, alt)))
    hoops = "".join(f'<div style="position:absolute;left:{x}px;top:560px;width:130px;height:26px;border:9px solid #d8dadd;border-radius:50%"></div><div style="position:absolute;left:{x+16}px;top:584px;width:98px;height:74px;background:repeating-linear-gradient(60deg,transparent 0 11px,#eee 11px 13px),repeating-linear-gradient(-60deg,transparent 0 11px,#eee 11px 13px);clip-path:polygon(0 0,100% 0,78% 100%,22% 100%)"></div>' for x in (20, 190))
    seg = lambda s, z, c="#ff4632": f'<span style="font:{z}px/1 Seg;color:{c};text-shadow:0 0 14px {c}">{s}</span>'
    board = f'<div style="position:absolute;left:18px;top:16px;background:#0a0b0d;padding:6px 14px">{seg("7:56",92,"#fff2d8")}</div><div style="position:absolute;right:18px;top:16px;background:#0a0b0d;padding:6px 14px">{seg("97",92,"#fff2d8")}</div><div style="position:absolute;left:24px;bottom:12px;font:30px Cond;color:#fff">T.O.L 0 &nbsp; POSS &nbsp; BONUS</div><div style="position:absolute;right:24px;top:122px;font:30px Cond;color:#fff">{nick}</div>'
    boxes = "".join(cab(26, 900 + i * 58, 350, 44, main if i % 2 else dark, f'<div style="font:22px/44px Cond;color:#fff;opacity:.8;padding-left:40px">{nick}</div>') for i in range(3))
    ball = lambda x, y, s, c: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:radial-gradient(circle at 35% 28%,#fff8,transparent 30%),radial-gradient(circle at 40% 35%,{c},color-mix(in srgb,{c} 50%,#000));box-shadow:0 14px 18px rgba(0,0,0,.5)"><svg viewBox="0 0 100 100"><g fill="none" stroke="#1a1410" stroke-width="2.6"><path d="M50 1V99M1 50H99M16 14Q44 50 16 86M84 14Q56 50 84 86"/></g></svg></div>'
    flag = f'<div style="position:absolute;left:0;top:0;width:100%;height:100%;clip-path:polygon(0 0,100% 0,100% 88%,50% 100%,0 88%);background:{main};color:#fff;text-align:center;font:34px/1.15 Cond;padding-top:30px"><div style="font-size:26px">{town}</div><div style="font-size:26px">{nick}</div><div style="font:96px/1.1 LG;margin-top:10px">{champs}</div>CHAMPIONS</div>'
    court = f'<svg viewBox="0 0 100 130" style="position:absolute;inset:0;width:100%;height:100%"><rect width="100" height="130" fill="#d3a469"/><g fill="none" stroke="{main}" stroke-width="3"><path d="M4 4H96V126H4ZM34 126V86H66V126M12 126V96Q12 50 50 50T88 96V126"/><circle cx="50" cy="86" r="14"/></g></svg>'
    stars = "".join(f'<div style="position:absolute;left:{i*74}px;top:0;font:80px/1 Mon;color:#f1efe8;text-shadow:0 6px 8px rgba(0,0,0,.5)">★</div>' for i in range(3))
    shoe = f'<svg viewBox="0 0 120 70" style="width:100%"><path d="M6 20Q18 26 30 14L46 8L62 30Q84 40 110 44Q118 50 114 60H8Q2 40 6 20Z" fill="{main}" stroke="#fff" stroke-width="3"/><path d="M8 60H114V66H8Z" fill="#fff"/></svg>'
    body = f'''<div style="position:absolute;inset:0;background:linear-gradient(90deg,{tan},color-mix(in srgb,{tan} 82%,#000))"></div>
<div style="position:absolute;left:0;top:0;width:440px;height:1080px;background:{dark}"></div>
{cab(18,-30,190,330,tan,jersey("#f4f4f2",r.choice((3,11,30)))+'<div style="position:absolute;inset:10px;border:4px solid rgba(255,255,255,.5)"></div>')}{cab(224,20,240,270,tan,pen)}{hoops}{cab(-6,690,440,196,"#1c2f52" if pic!="purple" else "#2d2350",board)}{boxes}
<div style="position:absolute;left:446px;top:-20px;width:1000px;height:1130px;background:radial-gradient(70% 60% at 50% 32%,color-mix(in srgb,{main} 86%,#fff),{main} 60%,color-mix(in srgb,{main} 72%,#000));box-shadow:0 0 50px rgba(0,0,0,.65)"><div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.035) 0 2px,transparent 2px 5px)"></div><div style="position:absolute;left:0;right:0;top:20px;height:46px;background:radial-gradient(circle,rgba(255,255,255,.85) 0 7px,transparent 8px) 0 0/36px 46px"></div></div>
<div style="position:absolute;left:1446px;top:0;width:474px;height:1080px;background:linear-gradient(180deg,{alt},color-mix(in srgb,{alt} 60%,#000))"></div>
{cab(1470,40,206,330,tan,court)}{cab(1700,60,190,320,dark,jersey(main,r.choice((8,23,34))))}<div style="position:absolute;left:1484px;top:410px">{stars}</div>{ball(1470,530,150,box)}{cab(1660,500,216,330,"transparent",flag)}<div style="position:absolute;left:1464px;top:720px;width:170px">{shoe}</div>{ball(1500,890,130,"#c8702c")}{cab(1680,880,200,150,main,f'<div style="font:60px/150px LG;color:#fff;text-align:center">{t}</div>')}
<div style="position:absolute;inset:0;background:radial-gradient(75% 80% at 50% 42%,rgba(255,244,220,.10),transparent 50%,rgba(0,0,0,.5))"></div>'''
    page(name, "", body, k=2 / 3, q=80)


def nbcs_mark(name, where):
    page(name, "", f'<div style="display:flex;align-items:center;justify-content:center;gap:12px;height:150px;filter:drop-shadow(0 6px 8px rgba(0,0,0,.6))"><img src="{PEA}" style="height:118px"><span style="font:128px/150px Script;color:#ffd45a;-webkit-text-stroke:2px #fff2c4;text-shadow:0 5px 0 #b4831b">Sports</span></div><div style="text-align:center;font:64px/72px Sans;letter-spacing:12px;color:#fff;text-shadow:0 4px 0 #6b7480,0 8px 10px rgba(0,0,0,.6)">{where}</div>', w=980, h=240, clear=1, k=.8, q=84)


def nbcs():
    wall("ns-bos", "BOS", "#0a7a45", "#0b5a35", "#0c6a3e", "#c79a62", "BOSTON", "CELTICS", "#1f8a4c", "18", "")
    wall("ns-gsw", "GSW", "#1b3f94", "#142c66", "#e5a51c", "#eab231", "GOLDEN STATE", "WARRIORS", "#f0cf3a", "7", "")
    wall("ns-phi", "PHI", "#1a3f9a", "#b01e33", "#b3202f", "#c99c66", "PHILADELPHIA", "76ERS", "#d5243f", "3", "")
    wall("ns-sac", "SAC", "#552c8f", "#47505a", "#5d6670", "#8b929b", "SACRAMENTO", "KINGS", "#5a2d91", "1951", "purple")
    for a, b in (("bos", "BOSTON"), ("gsw", "BAY AREA"), ("phi", "PHILADELPHIA"), ("sac", "CALIFORNIA")):
        nbcs_mark(f"ns-{a}-mark", b)
    for t in ("BOS", "GSW", "PHI", "SAC"):
        stand(f"ns-{t.lower()}-logo", t, 640, side="#c3a467" if t == "GSW" else "#4a5058")
    neon = lambda s, c, z: f'<div style="position:absolute;left:0;right:0;top:40px;text-align:center;font:{z}px/1.1 Neon;color:#fffbe6;-webkit-text-stroke:6px {c};text-shadow:0 0 24px {c},0 0 60px {c},0 12px 0 rgba(0,0,0,.35)">{s}</div>'
    sky = "M0 420V330H70V260H100V200L130 120L160 200V330H230V290H330V340H420V240H500V330H600L700 130L720 330L900 190L1080 330L1100 130L1200 330H1280V250H1370V340H1500V280H1600V420Z"
    page("ns-bos-neon", "", f'<div style="position:absolute;inset:0;background:radial-gradient(60% 80% at 50% 40%,#13955a,#07573a 60%,#033823)"></div><svg viewBox="0 0 1600 900" style="position:absolute;inset:0;width:100%;height:100%"><circle cx="800" cy="400" r="330" fill="none" stroke="#0a6b43" stroke-width="50"/><g transform="translate(0 500)"><path d="{sky}" fill="#7a5a34" transform="translate(10 14)"/><path d="{sky}" fill="#c39761"/></g></svg>{neon("Boston","#ffdf9a",430)}', w=1600, h=900, k=.6, q=78)
    page("ns-gsw-neon", "", f'<div style="position:absolute;inset:0;background:radial-gradient(60% 80% at 50% 40%,#2a56b8,#173a86 60%,#0b1f4d)"></div><svg viewBox="0 0 1600 900" style="position:absolute;inset:0;width:100%;height:100%"><circle cx="800" cy="400" r="280" fill="#e9b423"/><g fill="none" stroke="#1b3f94" stroke-width="12"><path d="M520 400H1080M800 120V680M620 190Q760 400 620 610M980 190Q840 400 980 610"/></g><g fill="none" stroke="#f3c22c" stroke-width="22"><path d="M-20 820H1620M420 860V560M1180 860V560"/><path d="M-20 640Q200 800 420 570Q800 900 1180 570Q1400 800 1620 640" stroke-width="16"/></g><g stroke="#f3c22c" stroke-width="6">{"".join(f"<path d=\'M{x} 820V{820-abs(((x-420)%760)/380-1)**2*230:.0f}\'/>" for x in range(20,1600,40))}</g><path d="M90 860L150 420L210 860Z" fill="#e0a21b"/></svg>{neon("The Bay","#ffd23a",380)}', w=1600, h=900, k=.6, q=78)
    plates = [("10-9-8-76", 0), ("DCTR J", 1), ("FO-FI-FO", 0), ("VS ERYBODY", 1), ("PROCESS", 1), ("PHILA", 0), ("HERE THEY COME", 0), ("SIXERS", 1), ("1-2-3-4-5", 0)]
    page("ns-phi-plates", "", '<div style="position:absolute;inset:0;background:linear-gradient(135deg,#1c3f9b,#0f2869)"></div>' + "".join(f'<div style="position:absolute;left:{60+i%3*500+(i//3%2)*20}px;top:{60+i//3*275}px;width:460px;height:230px;border-radius:22px;background:linear-gradient(160deg,{a},color-mix(in srgb,{a} 70%,#000));border:7px solid #e9edf3;box-shadow:0 18px 26px rgba(0,0,0,.5);color:#fff;text-align:center;font:26px/40px Cond;transform:rotate({(-1.5,1,.6)[i%3]}deg)">PENNSYLVANIA<div style="font:104px/112px Cond;text-shadow:0 5px 0 rgba(0,0,0,.35)"><span data-w="400">{s}</span></div>BICENTENNIAL STATE \'76</div>' for i, (s, rd) in enumerate(plates) for a in [("#c5213a" if rd else "#2350b8")]), w=1600, h=900, k=.6, q=78)
    page("ns-sac-letters", "", '<div style="position:absolute;inset:0;background:linear-gradient(180deg,#f1f1f3,#b9bcc4)"></div>' + f'<div style="position:absolute;left:60px;top:40px;white-space:nowrap;font:900px/820px Blk;color:#5b2d96;text-shadow:{",".join(f"{i*2}px {i*2}px 0 {chr(35)}{"3b1c66" if i%5 else "43207a"}" for i in range(1,20))},60px 70px 40px rgba(0,0,0,.35);-webkit-text-stroke:4px #7a45c0"><span data-w="2700">KINGS</span></div>', w=2820, h=900, k=.4, q=76)


# ---- Gray's two: a brushed set, big plates of the team's colors at its sides
def gray():
    def gset(name, floor, l, r, top, small, sc, streak):
        rr = random.Random(5)
        br = "".join(f'<rect x="{rr.uniform(-100,1900):.0f}" y="{rr.uniform(0,760):.0f}" width="{rr.uniform(60,420):.0f}" height="{rr.choice((2,2,3,5))}" fill="{rr.choice(("#fff","#fff","#4d5258"))}" opacity="{rr.uniform(.15,.6):.2f}"/>' for _ in range(420))
        disc = lambda x, y, R, a, b, rim: f'<div style="position:absolute;left:{x-R}px;top:{y-R}px;width:{2*R}px;height:{2*R}px;border-radius:50%;background:{a};border:12px solid {rim};box-shadow:0 26px 50px rgba(0,0,0,.6)"></div><div style="position:absolute;left:{x-R*.56}px;top:{y-R*.56}px;width:{R*1.12}px;height:{R*1.12}px;border-radius:50%;background:radial-gradient(circle,rgba(0,0,0,.35) 0 5px,transparent 6px) 0 0/22px 22px,{b};border:9px solid {rim};box-shadow:0 14px 26px rgba(0,0,0,.55)"></div>'
        page(name, "", f'''<div style="position:absolute;inset:0;background:{floor}"></div><svg width="1920" height="1080" style="position:absolute;inset:0">{br if streak else ""}</svg><div style="position:absolute;inset:0;background:radial-gradient(60% 50% at 50% 100%,#fff,rgba(255,255,255,.6) 45%,transparent 80%)"></div>{top}
{disc(-60,540,360,*l)}{disc(1980,540,360,*r)}<div style="position:absolute;left:170px;bottom:46px;font:34px/40px Slab;letter-spacing:2px;color:#8a8f96">{small[0]}</div><div style="position:absolute;right:120px;bottom:46px;text-align:right;font:34px/40px Slab;letter-spacing:2px">{small[1]}</div>''', k=2 / 3, q=80)
    gset("gr-atl", "linear-gradient(165deg,#d9dcdf,#8f959b 40%,#c9cdd1 58%,#f3f4f5)", ("#101114", "#c8102e", "#e8eaec"), ("#101114", "#c8102e", "#e8eaec"), '<div style="position:absolute;left:300px;top:-420px;width:1320px;height:560px;border-radius:50%;background:#0d0e11;box-shadow:0 20px 40px rgba(0,0,0,.6)"></div>', ('<span style="color:#9aa0a6">ATLANTA</span><br><span style="color:#d9a514">ATLANTA</span><br><span style="color:#c8102e">ATLANTA</span>', '<span style="color:#c8102e">HAWKS</span><br><span style="color:#111">HAWKS</span><br><span style="color:#d9a514">HAWKS</span>'), "#c8102e", 1)
    gset("gr-nop", "linear-gradient(165deg,#efece6,#cfc9bd 40%,#eceae4 60%,#fff)", ("linear-gradient(160deg,#cda85c,#7d5f28)", "#0c2340", "#efe6cf"), ("#c8102e", "linear-gradient(160deg,#e2c480,#9a7a3c)", "#efe6cf"), '<div style="position:absolute;left:520px;top:-60px;width:880px;height:130px;background:#c8102e;clip-path:polygon(0 0,100% 0,88% 100%,12% 100%)"></div><div style="position:absolute;left:680px;top:-60px;width:560px;height:100px;background:#0c2340;clip-path:polygon(0 0,100% 0,90% 100%,10% 100%)"></div>', ("", '<span style="color:#0c2340">PELICANS<br>PELICANS<br>PELICANS</span>'), "", 0)
    stand("gr-atl-logo", "ATL", 720, side="#b9bec4", deep=34); stand("gr-nop-logo", "NOP", 1000, side="#c0a263", deep=26, rim="#c9a75e", rimw=3)
    page("gr-atl-word", "", '<div style="text-align:center;font:104px/110px Slab;color:#0f1013;-webkit-text-stroke:3px #0f1013;text-shadow:0 2px 0 #fff"><span data-w="780">ATLANTA HAWKS</span></div>', w=860, h=130, clear=1, k=.8, q=84)
    page("gr-nop-word", "", '<div style="text-align:center;font:126px/126px Fig;font-weight:900;color:#0c2340;-webkit-text-stroke:5px #0c2340"><span data-w="860">GULF C<span style="display:inline-block;width:.9em;height:.62em;border-radius:50% 50% 46% 46%;background:linear-gradient(180deg,#c8102e 52%,#fff 52% 60%,#0c2340 60%);margin:0 .03em"></span>AST</span></div><div style="text-align:center;font:46px/56px Fig;letter-spacing:1px;color:#a31b32"><span data-w="850">SPORTS &amp; ENTERTAINMENT NETWORK</span></div>', w=940, h=200, clear=1, k=.8, q=84)
    page("gr-nop-floor", "", '<div style="position:absolute;inset:0;background:repeating-linear-gradient(92deg,rgba(255,255,255,.05) 0 60px,rgba(0,0,0,.05) 60px 121px),linear-gradient(97deg,#caa65c 0 55%,#12294b 55%)"></div><svg width="1920" height="1080" style="position:absolute;inset:0"><g stroke="#f3e9d2" stroke-width="7"><circle cx="70" cy="540" r="400" fill="#c1122f"/><circle cx="1880" cy="640" r="430" fill="#c1122f"/><path d="M-10 330H300V760H-10Z" fill="#12294b"/><path d="M1940 480H1580V860H1940Z" fill="#c9a55b"/></g></svg>' + "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{z}px;height:{z}px;border-radius:50%;background:radial-gradient(circle,rgba(120,90,30,.5) 0 4px,transparent 5px) 0 0/18px 18px,linear-gradient(150deg,#ecd08c,#a98841);box-shadow:26px 34px 30px rgba(0,0,0,.55),10px 14px 0 #7d6229"></div>' for x, y, z in ((60, 360, 350), (1440, 460, 330))) + '<div style="position:absolute;left:720px;top:330px;width:460px;height:460px;border-radius:50%;background:radial-gradient(circle,#ded9cf 60%,#f7f5f0 62%);box-shadow:26px 34px 30px rgba(0,0,0,.5)"></div>', k=.6, q=76)


# ---- The rest, one at a time
B_ = lambda f: f"file://{BB}/bugs/{f}.svg"
YES, CHSN, TSN, SCRIPPS, MNMT, MSG = B_("c1f65814170d0154"), B_("eb9205b5d561c9e0"), B_("848282f4a692a3d3"), B_("9e4b19d21bb18f33"), B_("80f223fc3bd333aa"), f"file://{HERE}/src/wv-msg.svg"


def svg_mark(svg, w, h):
    import cairosvg
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=w, output_height=h))).convert("RGBA")


def brk():
    r = random.Random(3); o = ""
    # a street of brick going away to a low sun: each side's faces laid in by hand
    def side(s, xs, top0, top1, tone, bot0=870, bot1=800):
        nonlocal o
        X = lambda x: x if s < 0 else 1920 - x
        xa, xb = xs
        n, m = 7, 11
        def at(u_, v_):
            k = 1 - (1 - u_) ** 1.5; t0, b0 = top0 + (top1 - top0) * k, bot0 + (bot1 - bot0) * k; return X(xa + (xb - xa) * k), t0 + (b0 - t0) * v_
        q = lambda a, b, c, d: " ".join(f"{x:.1f},{y:.1f}" for x, y in (at(a, b), at(c, b), at(c, d), at(a, d)))
        o += f'<polygon points="{q(0, 0, 1, 1)}" fill="{tone}"/>'
        for k in range(26):
            v_ = k / 26; o += f'<polygon points="{q(0, v_, 1, v_ + .003)}" fill="#000" opacity=".25"/>'
        for a in range(n):
            for b in range(m):
                lit = r.random() < .06; ua, ub, va, vb = (a + .24) / n, (a + .76) / n, (b + .22) / m, (b + .78) / m
                o += f'<polygon points="{q(ua - .012, va - .012, ub + .012, vb + .016)}" fill="#6d5048" opacity=".55"/><polygon points="{q(ua, va, ub, vb)}" fill="{"#d79a55" if lit else ("#241c20" if r.random() < .6 else "#5a4038")}"/>'
        for b in range(1, m):
            o += f'<polygon points="{q(.30, b / m, .72, b / m + .008)}" fill="#0c090a"/><polygon points="{q(.30, b / m - .04, .72, b / m - .037)}" fill="#0c090a"/>'
            (x0, y0), (x1, y1) = at(.32 if b % 2 else .70, b / m), at(.70 if b % 2 else .32, (b + 1) / m); o += f'<path d="M{x0:.0f} {y0:.0f}L{x1:.0f} {y1:.0f}" stroke="#0c090a" stroke-width="6"/>'
        o += f'<polygon points="{q(-.01, -.025, 1, .012)}" fill="#2c2022"/>'
    far = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{760-y}" fill="{c}"/>' + "".join(f'<rect x="{x+8+a*17}" y="{y+14+b*25}" width="9" height="15" fill="#000" opacity="{.16+.2*r.random():.2f}"/>' for a in range((w - 10) // 17) for b in range((745 - y) // 25)) for x, y, w, c in ((610, 120, 190, "#b98f80"), (786, 330, 90, "#8d665c"), (1130, 250, 120, "#7b5650"), (1226, 90, 170, "#8f6a60"), (862, 520, 50, "#a8735c"), (1030, 500, 110, "#94624f")))
    tank = lambda x, y, z: f'<g transform="translate({x} {y}) scale({z})"><path d="M4 26L36 6L68 26V62H4ZM10 62V100M62 62V100M10 100L62 62M10 62L62 100M36 62V100" fill="#3b2826" stroke="#3b2826" stroke-width="4"/><path d="M4 34H68M4 44H68M4 54H68" stroke="#5c4038" stroke-width="2"/></g>'
    side(-1, (380, 790), 60, 420, "#46322f"); side(1, (400, 800), 40, 420, "#33252a"); side(-1, (-120, 520), -420, 130, "#2a1d1f", 1080, 850); side(1, (-120, 540), -420, 120, "#1c1519", 1080, 850)
    plank = "".join(f'<path d="M{960+x*.16:.0f} 800L{960+x*2.6:.0f} 1090" stroke="#ffd9a6" stroke-width="{1.4+abs(x)/900:.1f}" opacity=".16"/>' for x in range(-1100, 1101, 44)) + "".join(f'<path d="M-20 {800+3*k**1.75:.0f}H1940" stroke="#000" stroke-width="{1+k*.35:.1f}" opacity=".35"/>' for k in range(1, 15))
    page("brk-street", "", f'''<svg width="1920" height="1080"><defs><linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a4650"/><stop offset=".45" stop-color="#a86a5c"/><stop offset=".7" stop-color="#e8955a"/><stop offset=".76" stop-color="#ffc67c"/></linearGradient><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8a25f"/><stop offset=".25" stop-color="#5b4a58"/><stop offset=".6" stop-color="#1b2740"/><stop offset="1" stop-color="#0a0e1a"/></linearGradient><radialGradient id="s"><stop offset="0" stop-color="#fff0c8"/><stop offset=".25" stop-color="#ffc070" stop-opacity=".8"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#k)"/>{far}{tank(660, 26, .95)}{tank(1250, 8, .8)}<rect y="796" width="1920" height="290" fill="url(#w)"/>{plank}<ellipse cx="960" cy="792" rx="560" ry="230" fill="url(#s)" opacity=".85"/><ellipse cx="960" cy="905" rx="150" ry="190" fill="url(#s)" opacity=".5"/>{o}</svg><div style="position:absolute;inset:0;background:radial-gradient(56% 70% at 50% 52%,transparent 30%,rgba(12,6,10,.62))"></div>''', k=2 / 3, q=80)
    ball = svg_mark('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"><circle cx="200" cy="200" r="196" fill="#0c0d0f"/><circle cx="200" cy="200" r="184" fill="#c9cbcf"/><g fill="none" stroke="#0c0d0f" stroke-width="12"><path d="M10 170Q110 110 140 60M392 170Q300 110 262 26M10 236Q130 230 146 380M392 236Q280 230 262 380M200 8V80M200 330V396M16 200H120M284 200H384"/></g><path d="M112 78H226Q290 82 290 142Q290 182 256 196Q300 210 300 262Q300 326 228 330H112V292H132V116H112Z" fill="#0c0d0f"/><path d="M174 116H214Q244 118 244 148Q244 178 214 180H174ZM174 214H220Q254 216 254 252Q254 290 220 292H174Z" fill="#c9cbcf"/></svg>''', 700, 700)
    keep(medal(ball, side="#33363b", deep=40, rim="#24262a", way=(.7, .7)), "brk-ball", 82)
    page("brk-yes", "", f'<div style="position:absolute;inset:8px;border-radius:26px;background:linear-gradient(180deg,#f3f0ea,#b7b2aa);box-shadow:0 10px 18px rgba(0,0,0,.6)"></div><div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><img src="{YES}" style="height:96px"></div>', w=300, h=150, clear=1, q=84)


def chi():
    # the city's blocks in red, a star risen out of them
    W_, H_ = 1280, 720; r = np.random.default_rng(6); h = np.zeros((900, 1500), "f4"); y = 0
    while y < 900:
        bh = int(r.integers(16, 44)); x = 0
        while x < 1500:
            bw = int(r.integers(14, 70)); g = r.random()
            if g > .1: h[y:y + bh - 4, x:x + bw - 4] = r.uniform(.15, 1) ** 1.6 * (2.4 if r.random() < .07 else 1)
            x += bw
        y += bh
    from PIL import ImageDraw
    for c in (240, 610, 980, 1300): h[:, c:c + 10] = 0
    im = Image.fromarray(h).rotate(-17, resample=Image.BILINEAR, center=(750, 450)); h = np.asarray(im)[90:810, 110:1390]
    sh = np.zeros_like(h); hh = h * 26
    for k in range(1, 17): sh = np.maximum(sh, np.clip((np.roll(np.roll(hh, k, 1), k // 2, 0) - hh - k * 1.1) / 8, 0, 1))
    gy, gx = np.gradient(gaussian_filter(h, .6)); lit = np.clip(.52 + h * .3 - (gx + gy) * 1.0, .1, 1.5) * (1 - .62 * sh)
    red = lit[..., None] * hexa("#d3123f") + np.clip(lit - 1.05, 0, 1)[..., None] * .4
    yy, xx = np.mgrid[0:H_, 0:W_]; star = Image.new("L", (W_ * 2, H_ * 2)); d = ImageDraw.Draw(star)
    pts = [(W_ + (720 if i % 2 == 0 else 300) * .92 * math.sin(i * math.pi / 5), H_ + 40 - (720 if i % 2 == 0 else 300) * .92 * math.cos(i * math.pi / 5)) for i in range(10)]; d.polygon(pts, fill=255)
    st = np.asarray(star.resize((W_, H_), Image.BOX)).astype("f4") / 255; ed = np.asarray(star.resize((W_, H_)).filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(9))).astype("f4") / 255
    an = np.arctan2(xx - W_ / 2, -(yy - H_ / 2 - 20)); fac = ((np.floor(an / (math.pi / 5)) % 2) * .45 + .5)
    red = red * (1 - .55 * ed[..., None] * (1 - st[..., None])); red = red * (1 - st[..., None]) + (hexa("#a50d31") * fac[..., None] * 1.15) * st[..., None]
    for s in (-1, 1):
        # (gray plates coming in at both sides)
        q = np.clip((np.abs(yy - H_ / 2) * .8 + (s * (xx - W_ / 2)) * 1.0 - 640 + 200 - np.abs(yy - H_ / 2) * 1.6 + 60) / 2, 0, 1) * (s * (xx - W_ / 2) > 380); red = red * (1 - q[..., None]) + (hexa("#4a4350") * (.6 + .5 * (yy / H_))[..., None]) * q[..., None]
    v = 1 - .5 * np.clip((xx / W_ - .5) ** 2 * 2 + (yy / H_ - .5) ** 2 * 2.2, 0, 1); keep(Image.fromarray(((red * v[..., None]).clip(0, 1) * 255).astype("u1")), "chi-city", 74)
    stand("chi-bull", "CHI", 700, side="#7d0f29", deep=30, rim="#14060a", rimw=7)
    boards = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="54" fill="rgb({g},{int(g*.80)},{int(g*.58)})"/>' for y in range(0, 1080, 55) for x, w, g in [(k * 330 - (y * 7) % 330, 329, random.Random(y * 31 + k).randint(196, 228)) for k in range(8)])
    page("chi-wood", "", f'<svg width="1920" height="1080">{boards}<g fill="none" stroke="#c2203f" stroke-width="8"><path d="M-20 60L420 60L640 330L320 330L60 640M-20 900L380 1010L700 760L560 560M1940 90L1500 60L1280 330L1620 330L1860 620M1940 960L1530 1010L1220 760L1360 560M700 -20L860 160H1060L1220 -20M700 1100L860 920H1060L1220 1100"/></g><g fill="#c2203f"><path d="M330 330L380 390L300 400ZM1590 720L1640 780L1560 790ZM560 560L470 610L590 640ZM1360 560L1450 610L1330 640ZM820 180L700 300L790 330Z"/></g></svg><div style="position:absolute;inset:0;background:radial-gradient(70% 70% at 50% 45%,rgba(255,240,210,.18),transparent 50%,rgba(60,30,10,.45))"></div>', k=.6, q=78)
    six = lambda x, y, r_=21: "".join(f"{x+(r_ if k%2==0 else r_*.45)*math.sin(k*math.pi/6):.1f},{y-(r_ if k%2==0 else r_*.45)*math.cos(k*math.pi/6):.1f} " for k in range(12))
    page("chi-mark", "", f'''<svg width="520" height="640" viewBox="0 0 520 640"><defs><linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1f2f4"/><stop offset=".5" stop-color="#a9adb4"/><stop offset="1" stop-color="#e3e5e8"/></linearGradient><filter id="d" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="12" stdDeviation="12" flood-color="#280f05" flood-opacity=".6"/></filter></defs><rect x="22" y="18" width="476" height="594" fill="url(#f)" filter="url(#d)"/><rect x="40" y="36" width="440" height="436" fill="#a80c24"/><path d="M196 96H380L436 152V236H336V190H252V322H336V276H436V360L380 416H196L140 360V152Z" fill="#fff"/><g fill="#a80c24" stroke="#fff" stroke-width="0">{"".join(f'<polygon points="{six(97, 128+k*86)}" fill="#fff"/>' for k in range(4))}</g><rect x="40" y="472" width="440" height="122" fill="#d9dbdf"/></svg><div style="position:absolute;left:40px;top:478px;width:440px;text-align:center;font:104px/112px Blk;color:#1c2b52"><span data-w="380">CHSN</span></div>''', w=520, h=640, clear=1, k=.9, q=84)


def cle():
    r = random.Random(2); L = Light(1280, 720); cx, cy = 640, 400
    L.radial(cx, cy, (.42, .02, .12), 620, .9); L.radial(cx, cy, (.6, .05, .16), 260, .5)
    ls, ws = [], []
    for _ in range(900):
        a = r.uniform(0, math.tau); d = 110 + 760 * r.random() ** .8; n = r.uniform(5, 34) * d / 280; ls.append([(cx + d * math.cos(a), cy + d * math.sin(a) * .8), (cx + (d + n) * math.cos(a), cy + (d + n) * math.sin(a) * .8)]); ws.append(max(1, d / 320))
    L.lines(ls, (1, .74, .36), ws, ((3, .7), (12, .4)), 1.15)
    L.radial(cx, 640, (.75, .35, .16), 330, .5); fl = [[(cx + R * math.cos(t * math.tau / 80), 612 + R * .2 * math.sin(t * math.tau / 80)) for t in range(81)] for R in (170, 250, 420, 700)]
    L.lines(fl + [[(cx - 900, 640), (cx + 900, 590)], [(cx - 700, 720), (cx + 200, 560)]], (1, .72, .32), 2, ((5, .8), (20, .5)), .8)
    yy, xx = np.mgrid[0:720, 0:1280]; L.a *= (1 - .75 * np.exp(-(((xx - cx) / 250) ** 2 + ((yy - cy + 60) / 200) ** 2)))[..., None].astype("f4")
    keep(L.img(vignette=.6), "cle-burst", 76)
    stand("cle-c", "CLE", 760, side="#d09a45", deep=40, rim="#f0c27a", rimw=4, way=(.35, 1))


def den():
    r = random.Random(9); o = ""
    for i, (p, c) in enumerate([("0,0 620,0 760,250 0,420", "#0d2444"), ("620,0 1100,0 960,330 760,250", "#14315c"), ("1100,0 1920,0 1920,360 960,330", "#0b1f3c"), ("0,420 760,250 900,640 0,860", "#102a50"), ("760,250 960,330 1920,360 1920,700 900,640", "#0f2748"), ("0,860 900,640 1010,1080 0,1080", "#0a1b35"), ("900,640 1920,700 1920,1080 1010,1080", "#0c2141")]):
        o += f'<polygon points="{p}" fill="{c}"/><polygon points="{p}" fill="url(#dg)" opacity=".5"/>'
    gold = "".join(f'<path d="{d}" fill="none" stroke="#6e5410" stroke-width="{w}" transform="translate(10 16)"/><path d="{d}" fill="none" stroke="#e4ad1f" stroke-width="{w}"/><path d="{d}" fill="none" stroke="#ffe08a" stroke-width="3" transform="translate(-{w*.3:.0f} -{w*.3:.0f})"/>' for d, w in (("M-20 60H560L720 300L640 720L300 1100", 34), ("M1010 -20L880 250L1000 560", 30), ("M-20 930H420L520 1100", 34), ("M1300 1100L1420 960H1940", 34)))
    mesh = "".join(f'<path d="M{x} 0L{x+700} 420" stroke="#dba51d" stroke-width="5" opacity=".55"/><path d="M{x+700} 0L{x} 420" stroke="#dba51d" stroke-width="5" opacity=".35"/>' for x in range(1000, 2200, 74))
    page("den-set", "", f'<svg width="1920" height="1080" style="background:#0c2141"><defs><linearGradient id="dg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></linearGradient><clipPath id="mc"><path d="M1180 -10H1930V430L1500 300Z"/></clipPath></defs>{o}<g clip-path="url(#mc)">{mesh}</g>{gold}</svg><div style="position:absolute;inset:0;background:radial-gradient(75% 80% at 50% 45%,transparent 45%,rgba(0,0,0,.6))"></div>', k=2 / 3, q=78)
    stand("den-logo", "DEN", 660, side="#b98a1c", deep=30)
    page("den-word", "", '<div style="position:absolute;left:20px;top:0;transform:skewX(-9deg);font-family:Ital;color:#fff"><div style="font:150px/150px Neon;color:#f5b81d;text-shadow:0 5px 0 rgba(0,0,0,.35);padding-left:20px"><span data-w="380">DENVER</span></div><div style="font:210px/180px Ital;text-shadow:0 7px 0 #5f6d80,0 14px 18px rgba(0,0,0,.5)"><span data-w="720">NUGGETS</span></div><div style="height:8px;width:700px;background:#f5b81d;margin:12px 0 8px"></div><div style="font:104px/104px LG;padding-left:90px;letter-spacing:3px">BASKETBALL</div></div>', w=800, h=500, clear=1, k=.8, q=84)


def det():
    pan = ""
    for i, (x, w, top, hh, ry, red) in enumerate([(-40, 210, 60, 760, 34, 1), (190, 210, 40, 760, 26, 0), (420, 230, 90, 660, 16, 0), (670, 580, 120, 600, 0, 0), (1270, 230, 90, 660, -16, 0), (1520, 210, 40, 760, -26, 0), (1750, 210, 60, 760, -34, 1)]):
        pan += f'<div style="position:absolute;left:{x}px;top:{top}px;width:{w}px;height:{hh}px;transform:perspective(1100px) rotateY({ry}deg);background:linear-gradient(180deg,{"#e01b38,#8f0f22" if red else "#1a3fd0,#0c1d74"});box-shadow:0 0 0 5px #0a1030,0 0 34px rgba(70,110,255,.7);overflow:hidden"><div style="position:absolute;left:{420-x}px;top:{330-top}px;font:270px/270px Blk;color:#e01b38;white-space:nowrap"><span data-w="1080">DETROIT</span></div><div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.16) 0 2px,transparent 2px 7px)"></div></div>'
    arcs_ = "".join(f'<path d="{d}" fill="none" stroke="#eaf1ff" stroke-width="{w}" filter="url(#g)"/>' for d, w in (("M300 160Q230 480 330 800", 14), ("M1620 160Q1690 480 1590 800", 14), ("M480 850Q960 910 1440 850", 18), ("M-20 160L420 30M-20 260L300 110M1940 160L1500 30M1940 260L1620 110", 6), ("M560 960Q960 880 1360 960T560 960M-20 900L620 1000M1940 900L1300 1000", 7)))
    page("det-set", "", f'<div style="position:absolute;inset:0;background:radial-gradient(70% 60% at 50% 40%,#1b2d86,#060a26 75%)"></div>{pan}<div style="position:absolute;left:0;top:800px;width:1920px;height:280px;background:linear-gradient(180deg,#2a4bff,#4a1fb0 30%,#101a5c 70%,#070b2c)"></div><svg width="1920" height="1080" style="position:absolute;inset:0"><defs><filter id="g" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="12" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>{arcs_}</svg>', k=2 / 3, q=80)
    page("det-hall", "", f'<div style="position:absolute;inset:0;background:radial-gradient(60% 50% at 50% 52%,#12474f,#05161b 60%,#010406)"></div><svg width="1920" height="1080" style="position:absolute;inset:0"><g fill="none" stroke="#3f8f99" stroke-width="5" opacity=".6"><path d="M-20 60Q400 60 420 260T-20 420M1940 60Q1520 60 1500 260T1940 420M-20 520H420M1940 520H1500"/></g>{"".join(f"<rect x='{x}' y='160' width='8' height='560' fill='#0d3b42'/>" for x in range(480,1460,44))}</svg><div style="position:absolute;left:0;top:760px;width:1920px;height:320px;background:linear-gradient(180deg,#2bb6c4,#0c4650 20%,#04181c)"></div>', k=.5, q=74)
    page("det-scripps", "", '<div style="transform:skewX(-12deg);margin-left:40px;text-align:center"><div style="font:180px/170px Blk;color:#f4fbff;text-shadow:0 0 26px rgba(120,230,255,.7),6px 8px 0 #46707c"><span data-w="980">SCRIPPS</span></div><div style="font:210px/200px Blk;color:#6fe9ff;text-shadow:0 0 30px #35d6f5,0 0 80px #1aa9cc,6px 8px 0 #146072"><span data-w="1240">SPORTS</span></div></div>', w=1400, h=420, clear=1, k=.8, q=82)
    stand("det-logo", "DET", 700, side="#2346b8", deep=36)


def hou():
    r = np.random.default_rng(4); m = mark("HOU", 1500)
    big = Image.new("RGB", (1280, 720), (92, 92, 96)); d = __import__("PIL.ImageDraw", fromlist=["x"]).Draw(big)
    for x, y, w, h, c in ((60, 60, 380, 260, 128), (820, 60, 330, 380, 70), (430, 430, 420, 240, 118), (930, 470, 400, 240, 134)): d.rounded_rectangle([x, y, x + w, y + h], 40, fill=(c, c, c + 4), outline=(190, 190, 194), width=6)
    d.polygon([(0, 380), (260, 300), (360, 720), (0, 720)], fill=(150, 18, 40)); d.polygon([(1000, 0), (1280, 0), (1280, 260), (1120, 200)], fill=(170, 20, 44))
    a = gaussian_filter(np.asarray(big).astype("f4"), (13, 13, 0)); yy, xx = np.mgrid[0:720, 0:1280]; a *= (1.06 - .75 * ((xx / 1280 - .5) ** 2 * 1.8 + (yy / 720 - .5) ** 2 * 2))[..., None]
    keep(Image.fromarray((a + r.normal(0, 4, a.shape[:2])[..., None]).clip(0, 255).astype("u1")), "hou-steel", 74)
    keep(medal(mark("HOU", 900), side="#c9ccd2", deep=34, rim="#f3f4f6", rimw=7, way=(.9, .5)), "hou-r", 82)
    page("hou-word", "", '<div style="white-space:nowrap;font-family:Ital;font-style:italic;color:#fff;text-shadow:-5px 0 0 #ff2d4f,5px 0 0 #36c6ff,0 0 24px rgba(255,255,255,.35);display:flex;align-items:baseline;gap:22px;justify-content:center"><span style="font:170px/180px Ital" data-w="640">SPACE CITY</span><span style="font:120px/180px Ital;font-weight:500;opacity:.95" data-w="640">HOME NETWORK</span></div>', w=1400, h=200, clear=1, k=.8, q=84)


def mia():
    L = Light(1280, 720)
    for i, (a, b, c, d, col, w) in enumerate([(-50, 250, 700, -60, (1, .72, .1), 9), (-50, 300, 760, -40, (1, .6, .05), 3), (900, -20, 1000, 740, (1, .6, .1), 12), (940, -20, 1060, 740, (1, .8, .3), 3), (420, 480, 380, 740, (1, .75, .2), 7), (450, 480, 420, 740, (1, .15, .05), 5), (1100, 760, 1320, 300, (1, .35, .05), 10)]):
        L.lines([[(a, b), (c, d)]], col, w, ((8, .8), (40, .6)), .8, .6)
    L.radial(1150, 640, (.8, .25, .02), 420, .7); L.radial(120, 80, (.7, .45, .05), 380, .5); L.radial(560, 300, (.5, .03, .03), 340, .5)
    r = random.Random(1); L.lines([[(x, y), (x + 1, y + 1)] for x, y in ((r.uniform(900, 1280), r.uniform(200, 720)) for _ in range(90))], (1, .7, .3), 2, ((3, .6),), .7); keep(L.img(), "mia-night", 76)
    page("mia-ten", "", '<div style="position:absolute;inset:30px;font-family:Blk;text-align:center;filter:drop-shadow(0 0 22px #ff2a1c)"><div style="background:#fff;color:#e0261b;font:74px/92px Fig;font-weight:800;border:8px solid #ff4a35">Local</div><div style="background:linear-gradient(180deg,#f0301f,#a8120c);color:#fff;font:270px/270px Blk;border:8px solid #ff4a35;border-top:0"><span data-w="300">10</span></div><div style="background:#fff;color:#e0261b;font:80px/92px Blk;border:8px solid #ff4a35;border-top:0"><span data-w="320">WPLG</span></div></div>', w=500, h=560, clear=1, k=.9, q=84)
    # the flame and ball in tube light
    m = np.asarray(mark("MIA", 640)).astype("f4") / 255; P_ = 70; h_, w_ = m.shape[:2]; c = np.zeros((h_ + 2 * P_, w_ + 2 * P_, 4), "f4"); c[P_:P_ + h_, P_:P_ + w_] = m
    lum = gaussian_filter(c[..., :3].mean(-1) * c[..., 3] + .0, 1.6); gy, gx = np.gradient(lum); e = np.clip(np.hypot(gx, gy) * 14 - .25, 0, 1); al = gaussian_filter(c[..., 3], 1.2); ys, xs = np.gradient(al); rimm = np.clip(np.hypot(ys, xs) * 8, 0, 1)
    e = np.clip(e * (al > .8) + 0 * rimm, 0, 1); G = Light(w_ + 2 * P_, h_ + 2 * P_); G.w, G.h = (w_ + 2 * P_) // 4 * 4, (h_ + 2 * P_) // 4 * 4; G.a = np.zeros((G.h, G.w, 3), "f4"); e = e[:G.h, :G.w].astype("f4")
    G.mask(e, (1, .12, .06), ((6, .9), (26, .6)), 1.1); G.mask(gaussian_filter(e, .5) ** 2, (.9, .8, .7), (), .6); keep(G.clear(), "mia-neon", 82)


def nyk():
    def words(name, *ws):
        # (each at its place across, as wide as told: solid, or in outline)
        page(name, "", "".join(f'<div style="position:absolute;left:{x+640}px;top:-32px;font:560px/530px LG;color:{"#07080c" if k else "transparent"};{"" if k else "-webkit-text-stroke:5px #07080c"}"><span style="display:inline-block;transform-origin:0 50%;transform:scaleX({sx})">{w}</span></div>' for w, x, sx, k in ws), w=3200, h=470, clear=1, k=.4, q=80)
    words("nyk-new", ("NICKS", -720, .8, 0), ("NEW", -14, .8, 1), ("NEW", 500, .8, 0), ("KNICKS", 1390, .8, 1))
    words("nyk-york", ("NEW", -390, .8, 0), ("YORK", 150, .8, 1), ("KNICKS", 1140, .8, 1), ("NEW", 2000, .8, 0))
    page("nyk-bits", "", f'<div style="position:absolute;left:0;top:10px;font:42px/50px Cond;letter-spacing:7px;color:#07080c">NEW YORK KNICKS</div><div style="position:absolute;right:0;top:0;width:230px;height:76px;overflow:hidden"><img src="{MSG}" style="position:absolute;left:-12px;top:-84px;width:250px"></div>', w=1560, h=80, clear=1, q=82)
    stand("nyk-logo", "NYK", 660, side="#6a7078", deep=26)


def tor():
    r = np.random.default_rng(8); W_, H_ = 1280, 720; yy, xx = np.mgrid[0:H_, 0:W_].astype("f4")

    def noise(sc, k): return gaussian_filter(r.normal(0, 1, (H_, W_)), sc).astype("f4") * k
    crease = np.zeros((H_, W_), "f4")
    for _ in range(9):
        a = r.uniform(0, math.pi); c = r.uniform(-500, 500); d = (xx - 640) * math.cos(a) + (yy - 360) * math.sin(a) - c + noise(30, 160); crease += np.exp(-(d / 2.2) ** 2) * .16 - np.exp(-((d - 5) / 4) ** 2) * .10
    base = .125 + noise(22, .55) + noise(1.2, .03) + crease; img_ = np.repeat(base[..., None], 3, -1)
    spat = (gaussian_filter(r.random((H_, W_)), 1.1) > .565) & (noise(60, 60) + (xx / W_ - .5) * .9 > .35); img_[spat] = img_[spat] * .5 + hexa("#a5101f") * .5

    def torn(edge, col, sh=10):
        n = noise(5, 45) + noise(1.5, 10); m = edge + n; a = np.clip(m / 2, 0, 1)[..., None]; w = np.clip((m + 11) / 2, 0, 1)[..., None]; s = np.clip((m + 11 + sh) / sh, 0, 1)[..., None]
        nonlocal img_; img_ = img_ * (1 - .55 * s); img_ = img_ * (1 - w) + (hexa("#d9d9d8") * (.92 + noise(1.5, .3))[..., None]) * w; img_ = img_ * (1 - a) + (hexa(col) * (.95 + noise(2, .35) + crease)[..., None]) * a
    torn(150 - xx - yy * .8, "#e8e8e6"); torn((yy - 610) - xx * .55 + 40, "#dededc"); torn((xx - 1130) * .9 + (yy - 560) * 1.1, "#b3121f")
    v = 1 - .5 * ((xx / W_ - .5) ** 2 + (yy / H_ - .5) ** 2) * 2; keep(Image.fromarray(((img_ * v[..., None]).clip(0, 1) * 255).astype("u1")), "tor-paper", 74)
    c_ = np.asarray(mark("TOR", 400)).copy(); red = np.clip((c_[..., 0].astype("f4") - 40) / 150, 0, 1); c_[..., :3] = (22 + red * 200)[..., None].astype("u1"); claw = Image.fromarray(c_)
    page("tor-emblem", "", f'''<svg width="820" height="700" viewBox="0 0 820 700"><defs><linearGradient id="r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f03036"/><stop offset="1" stop-color="#a80d18"/></linearGradient><linearGradient id="s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f5f6"/><stop offset=".5" stop-color="#7e8389"/><stop offset="1" stop-color="#d9dcdf"/></linearGradient><filter id="d"><feDropShadow dx="0" dy="16" stdDeviation="14" flood-opacity=".8"/></filter></defs><g filter="url(#d)"><ellipse cx="410" cy="340" rx="350" ry="300" fill="url(#s)"/><ellipse cx="410" cy="340" rx="328" ry="279" fill="#17181b"/><ellipse cx="410" cy="340" rx="314" ry="266" fill="url(#r)"/></g><g fill="none" stroke="#17181b" stroke-width="13"><path d="M118 250Q250 330 250 560M702 250Q570 330 570 560M100 380Q180 420 196 520M720 380Q640 420 624 520"/></g><circle cx="410" cy="250" r="176" fill="#17181b"/><circle cx="410" cy="250" r="166" fill="#d3d6d9"/></svg><img src="{uri(claw)}" style="position:absolute;left:246px;top:86px;width:328px"><div style="position:absolute;left:210px;top:438px;width:400px;height:130px;display:flex;align-items:center;justify-content:center"><div style="width:290px;height:112px;overflow:hidden;position:relative;filter:drop-shadow(0 4px 3px rgba(0,0,0,.5))"><img src="{TSN}" style="height:112px;position:absolute;left:-94px;top:0"></div></div>''', w=820, h=700, clear=1, k=.85, q=84)


def was():
    r = np.random.default_rng(12); W_, H_ = 1280, 720; yy, xx = np.mgrid[0:H_, 0:W_].astype("f4")
    # blue stone, cracked (cells round scattered points)
    from scipy.spatial import cKDTree
    pts = r.uniform((-40, -40), (W_ + 40, H_ + 40), (230, 2)); wx = xx + gaussian_filter(r.normal(0, 1, (H_, W_)), 6) * 90; wy = yy + gaussian_filter(r.normal(0, 1, (H_, W_)), 6) * 90
    d, i = cKDTree(pts).query(np.stack([wx.ravel(), wy.ravel()], -1), k=2, workers=2); gap = (d[:, 1] - d[:, 0]).reshape(H_, W_); cell = r.uniform(.75, 1.2, 230)[i[:, 0]].reshape(H_, W_)
    st = cell * np.clip(gap / 7, .12, 1) * (1 + gaussian_filter(r.normal(0, 1, (H_, W_)), 1.2) * .16); a = st[..., None] * hexa("#23449c"); a += (np.clip(1 - np.abs(gap - 9) / 3, 0, 1) * .10)[..., None]
    # the white lane up the middle, ribbed in rings, bolted down its sides
    l = 640 + (yy - 720) * .42 * 0; half = 250 + (yy / H_) * 230; dx = np.abs(xx - 640); lane = np.clip((half - dx) / 2, 0, 1); edge = np.clip((half - dx) / 2, 0, 1) - np.clip((half - 34 - dx) / 2, 0, 1); red = np.clip((half - 34 - dx) / 2, 0, 1) - np.clip((half - 42 - dx) / 2, 0, 1)
    R = np.hypot(xx - 640, (yy - 330) * 1.18); rib = .80 + .10 * np.sin(R / 15 * math.tau / 1.6) ** 9 * 1.0 + .06 * np.sin(np.arctan2(yy - 330, xx - 640) * 3) + gaussian_filter(r.normal(0, 1, (H_, W_)), 1) * .02
    w = np.repeat((rib * (1.08 - .3 * np.abs(yy / H_ - .4)))[..., None], 3, -1) * hexa("#eef0f7"); sh = np.clip(1 - (dx - half) / 40, 0, 1) * (dx > half); a *= (1 - .6 * sh)[..., None]; a = a * (1 - lane[..., None]) + w * lane[..., None]
    bolts = ((yy % 40) < 9) & (np.abs(dx - half + 17) < 5); a = a * (1 - edge[..., None]) + hexa("#aeb6cc") * edge[..., None] * (.85 + .3 * (yy / H_))[..., None]; a[bolts] *= .55; a = a * (1 - red[..., None]) + hexa("#c31632") * red[..., None]
    v = 1 - .55 * ((xx / W_ - .5) ** 2 * 2 + (yy / H_ - .45) ** 2 * 1.6); keep(Image.fromarray(((a * v[..., None]).clip(0, 1) * 255).astype("u1")), "was-floor", 74)
    stand("was-logo", "WAS", 640, side="#aab2c6", deep=26)


PARTS = {"dazn": dazn, "nbcs": nbcs, "gray": gray, "brk": brk, "chi": chi, "cle": cle, "den": den, "det": det, "hou": hou, "mia": mia, "nyk": nyk, "tor": tor, "was": was}
if __name__ == "__main__":
    for p in sys.argv[1:] or PARTS:
        PARTS[p]()
    draw(PAGES)
